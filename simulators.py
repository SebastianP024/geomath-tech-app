"""
============================================================================
GEOMATH TECH v7.0 — MOTOR GRÁFICO VECTORIAL MÓVIL, PREDICCIÓN Y DUVAL
Calibrado a pantalla móvil (350 × 205 px) + Voz ES + Sonificación DUA
+ Retos de Predicción + Coordinación de 3 Registros (Raymond Duval).
============================================================================
"""

import math
import flet as ft
import flet.canvas as cv

from theme import (
    CYAN,
    EMERALD,
    AMBER,
    ROSE,
    PURPLE,
    PRIMARY,
    PRIMARY_LIGHT,
    normalize_a11y,
    get_a11y_tokens,
    scaled,
    resolve_icon,
    pad_sym,
    border_all,
    border_only,
    align_center,
)
from audio_engine import toggle_speak_es, play_geo_tone


def _placed_label(
    text: str,
    x: float,
    y: float,
    color: str = "#F8FAFC",
    size: float = 11,
    bold: bool = True,
) -> ft.Container:
    return ft.Container(
        content=ft.Text(
            text,
            size=size,
            weight=ft.FontWeight.W_700 if bold else ft.FontWeight.W_500,
            color=color,
        ),
        left=max(2, min(315, x)),
        top=max(2, min(186, y)),
    )


def _triangle_angles_deg(a: float, b: float, c: float) -> tuple[float, float, float]:
    cos_a = max(-1.0, min(1.0, (b * b + c * c - a * a) / (2.0 * b * c)))
    cos_b = max(-1.0, min(1.0, (a * a + c * c - b * b) / (2.0 * a * c)))
    ang_a = math.degrees(math.acos(cos_a))
    ang_b = math.degrees(math.acos(cos_b))
    ang_c = max(0.0, 180.0 - ang_a - ang_b)
    return ang_a, ang_b, ang_c


def _classify_triangle_live(a: float, b: float, c: float) -> dict:
    sides = sorted([a, b, c])
    s1, s2, s3 = sides[0], sides[1], sides[2]

    if s1 + s2 <= s3 + 1e-6:
        faltante = round(s3 - (s1 + s2), 2)
        return {
            "valid": False,
            "badge": "NO CIERRA TRIÁNGULO",
            "accent": ROSE,
            "summary": (
                f"Con lados {a:g}, {b:g} y {c:g} los dos lados cortos suman {s1 + s2:g}, "
                f"que no supera al lado mayor ({s3:g}). Falta más de {faltante:g} para cerrar."
            ),
        }

    ang_a, ang_b, ang_c = _triangle_angles_deg(a, b, c)
    max_ang = max(ang_a, ang_b, ang_c)

    if abs(a - b) < 0.05 and abs(b - c) < 0.05:
        by_side = "Equilátero"
    elif abs(a - b) < 0.05 or abs(b - c) < 0.05 or abs(a - c) < 0.05:
        by_side = "Isósceles"
    else:
        by_side = "Escaleno"

    if abs(max_ang - 90.0) <= 0.6:
        by_angle = "Rectángulo"
        accent = EMERALD
    elif max_ang > 90.6:
        by_angle = "Obtusángulo"
        accent = AMBER
    else:
        by_angle = "Acutángulo"
        accent = CYAN

    s_semi = (a + b + c) / 2.0
    area = math.sqrt(max(0.0, s_semi * (s_semi - a) * (s_semi - b) * (s_semi - c)))
    ext_note = (
        " Al ser obtusángulo (> 90°), dos alturas caen por fuera de la base."
        if by_angle == "Obtusángulo"
        else ""
    )

    return {
        "valid": True,
        "badge": f"{by_side.upper()} · {by_angle.upper()}",
        "accent": accent,
        "angles": (ang_a, ang_b, ang_c),
        "area": area,
        "perimeter": a + b + c,
        "summary": (
            f"Triángulo {by_side} {by_angle}. Ángulos: "
            f"{ang_a:.1f}° + {ang_b:.1f}° + {ang_c:.1f}° = 180°. "
            f"Perímetro = {a + b + c:g} u · Área ≈ {area:.2f} u².{ext_note}"
        ),
    }


def _prediction_prompt_for(sim_type: str) -> dict | None:
    prompts = {
        "enteros_operaciones": {
            "q": "Predice antes de mover: si restas un número negativo (ej. 2 − (−4)), ¿el resultado queda a la derecha o a la izquierda de 2?",
            "options": ["A la derecha (+6)", "A la izquierda (−2)"],
            "ans": 0,
            "exp": "Exacto: restar un negativo invierte el sentido y avanza hacia la derecha. ¡Compruébalo con los botones!",
        },
        "homotecia": {
            "q": "Predice antes de mover: si duplicas los lados de un rectángulo (k = 2×), ¿qué ocurre con su área?",
            "options": ["Se duplica (2×)", "Se cuadruplica (4×)"],
            "ans": 1,
            "exp": "Correcto: crecen tanto el largo como el alto (2 × 2 = 4 veces). Mueve k = 2× para verificarlo.",
        },
        "triangulo_cierre": {
            "q": "Predice antes de mover: con varillas de 3 u, 4 u y base 8 u, ¿logran tocarse arriba?",
            "options": ["Sí, forman triángulo", "No alcanzan a cerrar"],
            "ans": 1,
            "exp": "Acertaste: 3 + 4 = 7 < 8. Sube las varillas en los controles hasta que su suma supere 8.",
        },
        "prop_directa_inversa": {
            "q": "Predice antes de mover: en proporcionalidad inversa (x · y = 24), si duplicas x, ¿qué le pasa a y?",
            "options": ["Se reduce a la mitad", "También se duplica"],
            "ans": 0,
            "exp": "Exacto: para mantener el producto constante (24), si una magnitud sube el doble, la otra baja a la mitad.",
        },
        "rampa_accesible": {
            "q": "Predice antes de mover: para subir un escalón de 24 cm con pendiente segura ≤ 8%, ¿cuánto largo horizontal mínimo necesitas?",
            "options": ["100 cm (1 m)", "300 cm (3 m)"],
            "ans": 1,
            "exp": "Correcto: 24 ÷ 300 = 0.08 (8%). Prueba en el simulador qué pasa si acortas la rampa.",
        },
    }
    return prompts.get(sim_type)


def _default_state_for(sim_type: str) -> dict:
    defaults = {
        "recta_numerica": {"a": -3, "b": 4},
        "enteros_operaciones": {"a": -3, "b": 5, "modo": 1},
        "fracciones": {"num": 5, "den": 4},
        "plano_cartesiano": {"x": -4, "y": 3},
        "proporcionalidad": {"unit_cost": 4, "cant": 5},
        "transformaciones_2d": {"dx": 3, "dy": 2, "refl": 0},
        "rotacion_2d": {"ang": 90},
        "homotecia": {"k": 2.0},
        "poligono_regular": {"n": 5, "lado": 4},
        "area_compuesta": {"ancho": 10, "alto": 6, "recorte": 4},
        "prop_directa_inversa": {"modo": 1, "x": 4},
        "angulo": {"deg": 50},
        "triangulo_anatomia": {"base": 8, "altura": 5, "desp": 3},
        "triangulo_vivo": {"a": 6, "b": 6, "c": 6},
        "triangulo_cierre": {"a": 3, "b": 4, "c": 8},
        "cuadrilatero": {"base": 7, "altura": 4, "incl": 0},
        "circulo": {"radio": 4},
        "prisma_3d": {"largo": 5, "ancho": 3, "alto": 4},
        "balanza": {"coef": 2, "const": 3, "total": 11},
        "estadistica": {"d1": 4, "d2": 6, "d3": 6, "d4": 8, "d5": 11},
        "pitagoras": {"a": 3, "b": 4},
        "funcion_lineal": {"m": 2, "b": -1},
        "funcion_cuadratica": {"a": 1, "b": 0, "c": -2},
        "circulo_unitario": {"deg": 30},
        "rampa_accesible": {"altura": 24, "largo": 300},
        "braille_patrones": {"p1": 1, "p2": 0, "p3": 0, "p4": 0, "p5": 0, "p6": 0, "letra": "A"},
    }
    return dict(defaults.get(sim_type, {"a": 5, "b": 4}))


def _slider_specs_for(sim_type: str) -> list[dict]:
    specs = {
        "recta_numerica": [
            {"key": "a", "label": "Punto A", "min": -8, "max": 8, "step": 1, "unit": ""},
            {"key": "b", "label": "Punto B", "min": -8, "max": 8, "step": 1, "unit": ""},
        ],
        "enteros_operaciones": [
            {"key": "a", "label": "Primer número (a)", "min": -7, "max": 7, "step": 1, "unit": ""},
            {"key": "b", "label": "Segundo número (b)", "min": -7, "max": 7, "step": 1, "unit": ""},
            {"key": "modo", "label": "Operación (1 = Sumar, 2 = Restar)", "min": 1, "max": 2, "step": 1, "unit": ""},
        ],
        "fracciones": [
            {"key": "num", "label": "Numerador (partes)", "min": 1, "max": 16, "step": 1, "unit": ""},
            {"key": "den", "label": "Denominador (divisiones)", "min": 2, "max": 12, "step": 1, "unit": ""},
        ],
        "plano_cartesiano": [
            {"key": "x", "label": "Coordenada X (horizontal)", "min": -6, "max": 6, "step": 1, "unit": ""},
            {"key": "y", "label": "Coordenada Y (vertical)", "min": -5, "max": 5, "step": 1, "unit": ""},
        ],
        "proporcionalidad": [
            {"key": "unit_cost", "label": "Valor por unidad (k)", "min": 2, "max": 10, "step": 1, "unit": ""},
            {"key": "cant", "label": "Cantidad de unidades (x)", "min": 1, "max": 8, "step": 1, "unit": ""},
        ],
        "transformaciones_2d": [
            {"key": "dx", "label": "Desplazamiento horizontal (dx)", "min": -4, "max": 4, "step": 1, "unit": ""},
            {"key": "dy", "label": "Desplazamiento vertical (dy)", "min": -3, "max": 3, "step": 1, "unit": ""},
            {"key": "refl", "label": "Modo (0 = Trasladar, 1 = Reflejar eje Y)", "min": 0, "max": 1, "step": 1, "unit": ""},
        ],
        "rotacion_2d": [
            {"key": "ang", "label": "Ángulo de giro antihorario", "min": 0, "max": 270, "step": 90, "unit": "°"},
        ],
        "homotecia": [
            {"key": "k", "label": "Factor de escala (k)", "min": 0.5, "max": 2.5, "step": 0.5, "unit": "×"},
        ],
        "poligono_regular": [
            {"key": "n", "label": "Número de lados (n)", "min": 3, "max": 8, "step": 1, "unit": ""},
            {"key": "lado", "label": "Longitud de cada lado", "min": 2, "max": 8, "step": 1, "unit": " u"},
        ],
        "area_compuesta": [
            {"key": "ancho", "label": "Ancho placa total", "min": 6, "max": 12, "step": 1, "unit": " u"},
            {"key": "alto", "label": "Alto placa total", "min": 4, "max": 8, "step": 1, "unit": " u"},
            {"key": "recorte", "label": "Base del recorte triangular", "min": 2, "max": 5, "step": 1, "unit": " u"},
        ],
        "prop_directa_inversa": [
            {"key": "modo", "label": "Tipo (1 = Directa y=2x, 2 = Inversa x·y=24)", "min": 1, "max": 2, "step": 1, "unit": ""},
            {"key": "x", "label": "Valor de x", "min": 1, "max": 8, "step": 1, "unit": ""},
        ],
        "angulo": [
            {"key": "deg", "label": "Abertura del ángulo α", "min": 0, "max": 180, "step": 5, "unit": "°"},
        ],
        "triangulo_anatomia": [
            {"key": "base", "label": "Base (b)", "min": 4, "max": 12, "step": 1, "unit": " u"},
            {"key": "altura", "label": "Altura (h)", "min": 2, "max": 8, "step": 1, "unit": " u"},
            {"key": "desp", "label": "Posición vértice superior", "min": -4, "max": 14, "step": 1, "unit": ""},
        ],
        "triangulo_vivo": [
            {"key": "a", "label": "Lado a", "min": 2, "max": 12, "step": 1, "unit": " u"},
            {"key": "b", "label": "Lado b", "min": 2, "max": 12, "step": 1, "unit": " u"},
            {"key": "c", "label": "Base c", "min": 2, "max": 12, "step": 1, "unit": " u"},
        ],
        "triangulo_cierre": [
            {"key": "a", "label": "Varilla izquierda (a)", "min": 1, "max": 10, "step": 1, "unit": " u"},
            {"key": "b", "label": "Varilla derecha (b)", "min": 1, "max": 10, "step": 1, "unit": " u"},
            {"key": "c", "label": "Base fija (c)", "min": 4, "max": 12, "step": 1, "unit": " u"},
        ],
        "cuadrilatero": [
            {"key": "base", "label": "Base (b)", "min": 3, "max": 10, "step": 1, "unit": " u"},
            {"key": "altura", "label": "Altura (h)", "min": 2, "max": 8, "step": 1, "unit": " u"},
            {"key": "incl", "label": "Inclinación", "min": 0, "max": 5, "step": 1, "unit": " u"},
        ],
        "circulo": [
            {"key": "radio", "label": "Radio (r)", "min": 1, "max": 8, "step": 1, "unit": " u"},
        ],
        "prisma_3d": [
            {"key": "largo", "label": "Largo (l)", "min": 2, "max": 8, "step": 1, "unit": " u"},
            {"key": "ancho", "label": "Ancho (w)", "min": 2, "max": 6, "step": 1, "unit": " u"},
            {"key": "alto", "label": "Alto (h)", "min": 2, "max": 7, "step": 1, "unit": " u"},
        ],
        "balanza": [
            {"key": "coef", "label": "Cajas x izquierda", "min": 1, "max": 5, "step": 1, "unit": "x"},
            {"key": "const", "label": "Pesas izquierda", "min": 0, "max": 10, "step": 1, "unit": ""},
            {"key": "total", "label": "Pesas derecha", "min": 2, "max": 25, "step": 1, "unit": ""},
        ],
        "estadistica": [
            {"key": "d1", "label": "Dato 1", "min": 1, "max": 15, "step": 1, "unit": ""},
            {"key": "d2", "label": "Dato 2", "min": 1, "max": 15, "step": 1, "unit": ""},
            {"key": "d3", "label": "Dato 3", "min": 1, "max": 15, "step": 1, "unit": ""},
            {"key": "d4", "label": "Dato 4", "min": 1, "max": 15, "step": 1, "unit": ""},
            {"key": "d5", "label": "Dato 5", "min": 1, "max": 15, "step": 1, "unit": ""},
        ],
        "pitagoras": [
            {"key": "a", "label": "Cateto vertical (a)", "min": 2, "max": 8, "step": 1, "unit": " u"},
            {"key": "b", "label": "Cateto horizontal (b)", "min": 2, "max": 8, "step": 1, "unit": " u"},
        ],
        "funcion_lineal": [
            {"key": "m", "label": "Pendiente (m)", "min": -4, "max": 4, "step": 1, "unit": ""},
            {"key": "b", "label": "Corte Y (b)", "min": -5, "max": 5, "step": 1, "unit": ""},
        ],
        "funcion_cuadratica": [
            {"key": "a", "label": "Abertura (a)", "min": -2, "max": 2, "step": 1, "unit": ""},
            {"key": "b", "label": "Término lineal (b)", "min": -4, "max": 4, "step": 1, "unit": ""},
            {"key": "c", "label": "Corte Y (c)", "min": -4, "max": 4, "step": 1, "unit": ""},
        ],
        "circulo_unitario": [
            {"key": "deg", "label": "Ángulo θ", "min": 0, "max": 360, "step": 15, "unit": "°"},
        ],
        "rampa_accesible": [
            {"key": "altura", "label": "Altura del escalón (h)", "min": 10, "max": 80, "step": 2, "unit": " cm"},
            {"key": "largo", "label": "Largo horizontal (L)", "min": 100, "max": 800, "step": 20, "unit": " cm"},
        ],
        "braille_patrones": [],
    }
    return specs.get(sim_type, specs["recta_numerica"])


def _normalize_and_clamp_state(sim_type: str, state: dict, incoming: dict | None):
    if not isinstance(incoming, dict):
        return
    p = dict(incoming)
    if sim_type == "proporcionalidad":
        if "k" in p and "unit_cost" not in p:
            p["unit_cost"] = p["k"]
        if "x" in p and "cant" not in p:
            p["cant"] = p["x"]
    elif sim_type == "angulo":
        if "angulo" in p and "deg" not in p:
            p["deg"] = p["angulo"]
    elif sim_type == "triangulo_anatomia":
        if "desplazamiento" in p and "desp" not in p:
            p["desp"] = p["desplazamiento"]
    elif sim_type == "area_compuesta":
        if "base" in p and "ancho" not in p:
            p["ancho"] = p["base"]
        if "altura" in p and "alto" not in p:
            p["alto"] = p["altura"]
        if "recorte_b" in p and "recorte" not in p:
            p["recorte"] = p["recorte_b"]
    elif sim_type == "circulo":
        if "r" in p and "radio" not in p:
            p["radio"] = p["r"]
    elif sim_type == "prisma_3d":
        if "l" in p and "largo" not in p:
            p["largo"] = p["l"]
        if "w" in p and "ancho" not in p:
            p["ancho"] = p["w"]
        if "h" in p and "alto" not in p:
            p["alto"] = p["h"]

    state.update(p)
    for spec in _slider_specs_for(sim_type):
        k = spec["key"]
        if k in state:
            try:
                val = float(state[k])
                val = max(float(spec["min"]), min(float(spec["max"]), val))
                state[k] = int(round(val)) if isinstance(spec["step"], int) else round(val, 2)
            except (TypeError, ValueError):
                pass


def _presets_for(sim_type: str) -> list[tuple[str, dict]]:
    presets = {
        "recta_numerica": [
            ("Opuestos (-4 y 4)", {"a": -4, "b": 4}),
            ("Negativos (-6 y -2)", {"a": -6, "b": -2}),
            ("Cero y +5", {"a": 0, "b": 5}),
        ],
        "enteros_operaciones": [
            ("Sumar (-3 + 5)", {"a": -3, "b": 5, "modo": 1}),
            ("Restar neg. (2 - (-4))", {"a": 2, "b": -4, "modo": 2}),
            ("Dos neg. (-4 + (-3))", {"a": -4, "b": -3, "modo": 1}),
        ],
        "fracciones": [
            ("Propia (3/4)", {"num": 3, "den": 4}),
            ("Unidad (4/4)", {"num": 4, "den": 4}),
            ("Impropia (7/4)", {"num": 7, "den": 4}),
            ("Reducible (6/8)", {"num": 6, "den": 8}),
        ],
        "plano_cartesiano": [
            ("Cuadrante I (+,+)", {"x": 4, "y": 3}),
            ("Cuadrante II (-,+)", {"x": -4, "y": 3}),
            ("Cuadrante III (-,-)", {"x": -3, "y": -4}),
            ("Cuadrante IV (+,-)", {"x": 5, "y": -2}),
        ],
        "proporcionalidad": [
            ("k = 4 (5 u)", {"unit_cost": 4, "cant": 5}),
            ("k = 6 (7 u)", {"unit_cost": 6, "cant": 7}),
        ],
        "transformaciones_2d": [
            ("Trasladar (+3,+2)", {"dx": 3, "dy": 2, "refl": 0}),
            ("Trasladar (-3,-1)", {"dx": -3, "dy": -1, "refl": 0}),
            ("Reflejar en eje Y", {"dx": 0, "dy": 0, "refl": 1}),
        ],
        "rotacion_2d": [
            ("Giro 90°", {"ang": 90}),
            ("Giro 180°", {"ang": 180}),
            ("Giro 270°", {"ang": 270}),
        ],
        "homotecia": [
            ("Mitad (k = 0.5×)", {"k": 0.5}),
            ("Original (k = 1×)", {"k": 1.0}),
            ("Doble (k = 2×)", {"k": 2.0}),
        ],
        "poligono_regular": [
            ("Triángulo (3)", {"n": 3, "lado": 4}),
            ("Pentágono (5)", {"n": 5, "lado": 4}),
            ("Hexágono (6)", {"n": 6, "lado": 4}),
            ("Octágono (8)", {"n": 8, "lado": 3}),
        ],
        "area_compuesta": [
            ("Placa 10×6 - 4", {"ancho": 10, "alto": 6, "recorte": 4}),
            ("Placa 8×5 - 2", {"ancho": 8, "alto": 5, "recorte": 2}),
        ],
        "prop_directa_inversa": [
            ("Directa (y = 2x)", {"modo": 1, "x": 4}),
            ("Inversa (x·y = 24)", {"modo": 2, "x": 4}),
        ],
        "angulo": [
            ("Agudo 45°", {"deg": 45}),
            ("Recto 90°", {"deg": 90}),
            ("Obtuso 135°", {"deg": 135}),
            ("Llano 180°", {"deg": 180}),
        ],
        "triangulo_anatomia": [
            ("Altura interior", {"base": 8, "altura": 5, "desp": 3}),
            ("Rectángulo", {"base": 8, "altura": 5, "desp": 0}),
            ("Altura exterior", {"base": 6, "altura": 5, "desp": 10}),
        ],
        "triangulo_vivo": [
            ("Equilátero", {"a": 6, "b": 6, "c": 6}),
            ("Rectángulo 3-4-5", {"a": 3, "b": 4, "c": 5}),
            ("Obtusángulo", {"a": 5, "b": 5, "c": 9}),
            ("No cierra", {"a": 2, "b": 3, "c": 8}),
        ],
        "triangulo_cierre": [
            ("No alcanza (3+4<8)", {"a": 3, "b": 4, "c": 8}),
            ("Límite (4+4=8)", {"a": 4, "b": 4, "c": 8}),
            ("Sí cierra (5+5>8)", {"a": 5, "b": 5, "c": 8}),
        ],
        "cuadrilatero": [
            ("Cuadrado 5×5", {"base": 5, "altura": 5, "incl": 0}),
            ("Rectángulo 7×4", {"base": 7, "altura": 4, "incl": 0}),
            ("Romboide", {"base": 7, "altura": 4, "incl": 3}),
        ],
        "circulo": [
            ("Radio 2", {"radio": 2}),
            ("Radio 4", {"radio": 4}),
            ("Radio 6", {"radio": 6}),
        ],
        "rampa_accesible": [
            ("Óptima (8%)", {"altura": 24, "largo": 300}),
            ("Tramo corto (10%)", {"altura": 20, "largo": 200}),
            ("Empinada (20%)", {"altura": 40, "largo": 200}),
        ],
        "braille_patrones": [
            ("Letra A (1/6)", {"p1": 1, "p2": 0, "p3": 0, "p4": 0, "p5": 0, "p6": 0, "letra": "A"}),
            ("Letra C (2/6)", {"p1": 1, "p2": 0, "p3": 0, "p4": 1, "p5": 0, "p6": 0, "letra": "C"}),
            ("Letra G (4/6)", {"p1": 1, "p2": 1, "p3": 0, "p4": 1, "p5": 1, "p6": 0, "letra": "G"}),
            ("Signo # (4/6)", {"p1": 0, "p2": 0, "p3": 1, "p4": 1, "p5": 1, "p6": 1, "letra": "#"}),
        ],
    }
    return presets.get(sim_type, [])


def build_simulator(
    sim_type: str,
    initial_params: dict | None = None,
    a11y: dict | None = None,
) -> ft.Container:
    cfg = normalize_a11y(a11y)
    tokens = get_a11y_tokens(cfg)
    simple_mode = bool(cfg["simple_canvas"])
    hc_mode = bool(cfg["high_contrast"])
    sound_cues_on = bool(cfg.get("sound_cues", True))

    state = _default_state_for(sim_type)
    _normalize_and_clamp_state(sim_type, state, initial_params)

    canvas_w = 350
    canvas_h = 205
    stroke_main = 3.0 if (simple_mode or hc_mode) else 2.2

    canvas_ctrl = cv.Canvas(shapes=[], width=canvas_w, height=canvas_h, left=0, top=0)
    labels_layer = ft.Stack(width=canvas_w, height=canvas_h, left=0, top=0)

    detector_badge = ft.Text(
        "DETECTOR EN VIVO",
        size=scaled(10.5, cfg),
        weight=ft.FontWeight.W_700,
        color=CYAN,
        expand=True,
    )
    detector_text = ft.Text(
        "",
        size=scaled(12.5, cfg),
        color=tokens["text_primary"],
        style=ft.TextStyle(height=tokens["line_height"]),
    )

    reg_num_txt = ft.Text("", size=scaled(11.5, cfg), color=tokens["text_primary"])
    reg_alg_txt = ft.Text("", size=scaled(11.5, cfg), color=CYAN, weight=ft.FontWeight.W_600)
    reg_box = ft.Container(
        padding=8,
        border_radius=8,
        bgcolor="#0B1324",
        border=border_all(1, tokens["border"]),
        content=ft.Column(
            [
                ft.Text(
                    "Registros sincronizados (Duval)",
                    size=scaled(10, cfg),
                    weight=ft.FontWeight.W_700,
                    color=tokens["text_muted"],
                ),
                reg_num_txt,
                reg_alg_txt,
            ],
            spacing=2,
            tight=True,
        ),
    )

    detector_box = ft.Container(
        padding=10,
        border_radius=10,
        bgcolor=tokens["bg_card_alt"],
        border=border_only(left=ft.BorderSide(4, CYAN)),
    )

    slider_widgets: dict[str, ft.Slider] = {}
    value_labels: dict[str, ft.Text] = {}
    braille_buttons: dict[str, ft.Container] = {}

    speak_ic = resolve_icon("VOLUME_UP")
    stop_ic = resolve_icon("STOP_CIRCLE") or resolve_icon("VOLUME_OFF")
    speak_btn = ft.IconButton(
        icon=speak_ic if speak_ic else None,
        tooltip="Escuchar o silenciar explicación en español",
        icon_color=CYAN,
        icon_size=scaled(20, cfg),
    )

    def _on_tts_state(playing: bool):
        speak_btn.icon = (stop_ic if stop_ic else speak_ic) if playing else speak_ic
        speak_btn.icon_color = ROSE if playing else CYAN
        speak_btn.tooltip = "Silenciar audio" if playing else "Escuchar explicación en español"
        try:
            speak_btn.update()
        except Exception:
            pass

    def _speak_current_detector(_=None):
        toggle_speak_es(
            f"{detector_badge.value}. {detector_text.value}",
            source_id=f"sim_{sim_type}",
            on_state_change=_on_tts_state,
        )

    speak_btn.on_click = _speak_current_detector

    detector_box.content = ft.Column(
        [
            ft.Row([detector_badge, speak_btn], vertical_alignment=ft.CrossAxisAlignment.CENTER),
            detector_text,
        ],
        spacing=2,
        tight=True,
    )

    last_cue_state = {"val": None}

    def _render(user_triggered: bool = False):
        shapes: list = []
        overlay: list[ft.Control] = []

        if not simple_mode:
            grid_paint = ft.Paint(color="#162238", stroke_width=1)
            for gx in range(25, canvas_w, 25):
                shapes.append(cv.Line(x1=gx, y1=8, x2=gx, y2=canvas_h - 8, paint=grid_paint))
            for gy in range(25, canvas_h, 25):
                shapes.append(cv.Line(x1=8, y1=gy, x2=canvas_w - 8, y2=gy, paint=grid_paint))

        badge_str = "EXPLORACIÓN EN VIVO"
        summary_str = ""
        reg_num = ""
        reg_alg = ""
        accent = CYAN
        cue_now = None

        if sim_type == "recta_numerica":
            a = int(state.get("a", -3))
            b = int(state.get("b", 4))
            cy = 110
            cx0 = canvas_w / 2
            step_px = 18.5

            shapes.append(cv.Line(x1=16, y1=cy, x2=canvas_w - 16, y2=cy, paint=ft.Paint(color="#64748B", stroke_width=2.2)))
            for n in range(-8, 9):
                px = cx0 + n * step_px
                tick_h = 10 if n == 0 else 6
                col = "#F8FAFC" if n == 0 else "#94A3B8"
                shapes.append(cv.Line(x1=px, y1=cy - tick_h, x2=px, y2=cy + tick_h, paint=ft.Paint(color=col, stroke_width=2 if n == 0 else 1.2)))
                if n in (-8, -4, 0, 4, 8) or (not simple_mode and n in (a, b)):
                    overlay.append(_placed_label(str(n), px - 6, cy + 13, color=col, size=scaled(10, cfg)))

            ax = cx0 + a * step_px
            bx = cx0 + b * step_px
            shapes.append(cv.Line(x1=ax, y1=cy - 28, x2=bx, y2=cy - 28, paint=ft.Paint(color=AMBER, stroke_width=2.2)))
            shapes.append(cv.Circle(x=ax, y=cy, radius=7, paint=ft.Paint(color=CYAN, style=ft.PaintingStyle.FILL)))
            shapes.append(cv.Circle(x=bx, y=cy, radius=7, paint=ft.Paint(color=EMERALD, style=ft.PaintingStyle.FILL)))
            overlay.append(_placed_label(f"A={a}", ax - 14, cy - 24, color=CYAN, size=scaled(10.5, cfg)))
            overlay.append(_placed_label(f"B={b}", bx - 14, cy - 48, color=EMERALD, size=scaled(10.5, cfg)))

            dist_ab = abs(b - a)
            if a + b == 0 and a != 0:
                badge_str, accent, cue_now = "NÚMEROS OPUESTOS", EMERALD, "valid"
                extra = f"{a} y {b} están a {abs(a)} u del cero en sentidos opuestos."
            elif a < b:
                badge_str, accent = f"ORDEN: {a} < {b}", CYAN
                extra = f"{b} está {dist_ab} u a la derecha de {a}."
            elif a > b:
                badge_str, accent = f"ORDEN: {a} > {b}", AMBER
                extra = f"{a} está {dist_ab} u a la derecha de {b}."
            else:
                badge_str, accent = f"IGUALDAD: {a} = {b}", EMERALD
                extra = "Ocupan la misma posición."
            summary_str = f"|{a}| = {abs(a)}, |{b}| = {abs(b)}. Distancia entre A y B = {dist_ab} u. {extra}"
            reg_num = f"Numérico: A = {a}, B = {b}, |B − A| = {dist_ab}"
            reg_alg = f"Algebraico: d(A, B) = |{b} − ({a})| = {dist_ab}"

        elif sim_type == "enteros_operaciones":
            a = int(state.get("a", -3))
            b = int(state.get("b", 5))
            modo = int(state.get("modo", 1))
            res = a + b if modo == 1 else a - b
            cy = 118
            cx0 = canvas_w / 2
            step_px = 14.5

            shapes.append(cv.Line(x1=14, y1=cy, x2=canvas_w - 14, y2=cy, paint=ft.Paint(color="#64748B", stroke_width=2)))
            for n in range(-10, 11):
                px = cx0 + n * step_px
                th = 9 if n == 0 else 5
                col = "#F8FAFC" if n == 0 else "#94A3B8"
                shapes.append(cv.Line(x1=px, y1=cy - th, x2=px, y2=cy + th, paint=ft.Paint(color=col, stroke_width=1.8 if n == 0 else 1.1)))
                if n in (-10, -5, 0, 5, 10):
                    overlay.append(_placed_label(str(n), px - 6, cy + 12, color=col, size=scaled(9.5, cfg)))

            a_clamped = max(-10, min(10, a))
            r_clamped = max(-10, min(10, res))
            ax = cx0 + a_clamped * step_px
            rx = cx0 + r_clamped * step_px
            move_col = EMERALD if res >= a else ROSE

            shapes.append(cv.Line(x1=ax, y1=cy - 34, x2=rx, y2=cy - 34, paint=ft.Paint(color=move_col, stroke_width=3)))
            shapes.append(cv.Circle(x=ax, y=cy, radius=6.5, paint=ft.Paint(color=CYAN, style=ft.PaintingStyle.FILL)))
            shapes.append(cv.Circle(x=rx, y=cy, radius=7.5, paint=ft.Paint(color=move_col, style=ft.PaintingStyle.FILL)))
            overlay.append(_placed_label(f"Inicio {a}", ax - 20, cy - 54, color=CYAN, size=scaled(10, cfg)))
            overlay.append(_placed_label(f"Fin {res}", rx - 16, cy - 26, color=move_col, size=scaled(10.5, cfg)))

            if modo == 1:
                badge_str = f"SUMA: ({a}) + ({b}) = {res}"
                accent = EMERALD if res >= 0 else AMBER
                summary_str = f"Partes de {a} y avanzas {b} unidades ({'derecha' if b >= 0 else 'izquierda'}) hasta llegar a {res}."
                reg_alg = f"Algebraico: a + b = ({a}) + ({b}) = {res}"
            else:
                badge_str = f"RESTA: ({a}) − ({b}) = {res}"
                accent = CYAN
                if b < 0:
                    summary_str = f"Restar un negativo invierte el sentido: ({a}) − ({b}) = {a} + {abs(b)} = {res}."
                    reg_alg = f"Algebraico: a − (−b) = {a} + {abs(b)} = {res}"
                else:
                    summary_str = f"Partes de {a} y retrocedes {b} unidades hacia la izquierda hasta llegar a {res}."
                    reg_alg = f"Algebraico: a − b = ({a}) − ({b}) = {res}"
            reg_num = f"Numérico: Inicio = {a} · Desplazamiento = {res - a:+d} · Llegada = {res}"

        elif sim_type == "plano_cartesiano":
            px_val = int(state.get("x", -4))
            py_val = int(state.get("y", 3))
            cx, cy = canvas_w / 2, canvas_h / 2
            sx, sy = 24.0, 17.5

            shapes.append(cv.Line(x1=18, y1=cy, x2=canvas_w - 18, y2=cy, paint=ft.Paint(color="#64748B", stroke_width=2)))
            shapes.append(cv.Line(x1=cx, y1=12, x2=cx, y2=canvas_h - 12, paint=ft.Paint(color="#64748B", stroke_width=2)))
            overlay.append(_placed_label("X", canvas_w - 22, cy + 4, color="#94A3B8", size=scaled(10, cfg)))
            overlay.append(_placed_label("Y", cx + 6, 10, color="#94A3B8", size=scaled(10, cfg)))

            tx = cx + px_val * sx
            ty = cy - py_val * sy
            shapes.append(cv.Line(x1=tx, y1=cy, x2=tx, y2=ty, paint=ft.Paint(color=AMBER, stroke_width=1.6)))
            shapes.append(cv.Line(x1=cx, y1=ty, x2=tx, y2=ty, paint=ft.Paint(color=AMBER, stroke_width=1.6)))
            shapes.append(cv.Circle(x=tx, y=ty, radius=7, paint=ft.Paint(color=CYAN, style=ft.PaintingStyle.FILL)))
            overlay.append(_placed_label(f"P({px_val}, {py_val})", tx + 8, ty - 14, color=CYAN, size=scaled(11, cfg)))

            if px_val > 0 and py_val > 0:
                quad, accent = "CUADRANTE I (+, +)", EMERALD
            elif px_val < 0 and py_val > 0:
                quad, accent = "CUADRANTE II (-, +)", CYAN
            elif px_val < 0 and py_val < 0:
                quad, accent = "CUADRANTE III (-, -)", AMBER
            elif px_val > 0 and py_val < 0:
                quad, accent = "CUADRANTE IV (+, -)", PURPLE
            else:
                quad, accent = "SOBRE LOS EJES / ORIGEN", CYAN

            badge_str = f"PUNTO P({px_val}, {py_val}) · {quad}"
            summary_str = f"Distancia al eje Y = |{px_val}| = {abs(px_val)} u · Distancia al eje X = |{py_val}| = {abs(py_val)} u."
            reg_num = f"Numérico: x = {px_val}, y = {py_val}"
            reg_alg = f"Algebraico: P(x, y) = ({px_val}, {py_val})"

        elif sim_type == "proporcionalidad":
            k = int(state.get("unit_cost", 4))
            cant = int(state.get("cant", 5))
            total = k * cant
            bar_w = min(32, (canvas_w - 50) / max(1, cant) - 6)
            sx, base_y = 26, 174
            for i in range(cant):
                bx = sx + i * (bar_w + 6)
                bh = k * 11
                shapes.append(cv.Rect(x=bx, y=base_y - bh, width=bar_w, height=bh, paint=ft.Paint(color=CYAN if i > 0 else AMBER, style=ft.PaintingStyle.FILL)))
                overlay.append(_placed_label(f"+{k}", bx + 4, base_y - bh - 16, color="#E2E8F0", size=scaled(9.5, cfg)))
                overlay.append(_placed_label(f"x={i+1}", bx + 2, base_y + 4, color="#94A3B8", size=scaled(9.5, cfg)))

            badge_str = f"PROPORCIÓN: {total} / {cant} = {k} (CONSTANTE k = {k})"
            accent = EMERALD
            summary_str = f"1 unidad vale {k} (barra naranja). Para x = {cant} unidades, el total acumulado es y = {k} × {cant} = {total}."
            reg_num = f"Tabla: (1→{k}), (2→{2*k}), ({cant}→{total})"
            reg_alg = f"Algebraico: y = {k}·x  (k = y/x = {k})"

        elif sim_type == "transformaciones_2d":
            dx = int(state.get("dx", 3))
            dy = int(state.get("dy", 2))
            refl = int(state.get("refl", 0))
            cx, cy = canvas_w / 2, canvas_h / 2 + 12
            sc = 15.5

            shapes.append(cv.Line(x1=20, y1=cy, x2=canvas_w - 20, y2=cy, paint=ft.Paint(color="#64748B", stroke_width=1.6)))
            shapes.append(cv.Line(x1=cx, y1=14, x2=cx, y2=canvas_h - 12, paint=ft.Paint(color=AMBER if refl == 1 else "#64748B", stroke_width=2.2 if refl == 1 else 1.6)))

            pts_orig = [(1, 1), (4, 1), (2, 4)]
            if refl == 1:
                pts_new = [(-x, y) for x, y in pts_orig]
                col_new = AMBER
                badge_str = "REFLEXIÓN EN EJE Y: (x, y) → (-x, y)"
                summary_str = "Simetría axial vertical: A(1,1) → A'(-1,1), B(4,1) → B'(-4,1), C(2,4) → C'(-2,4)."
                reg_num = "Numérico: A(1,1)→A'(-1,1) · B(4,1)→B'(-4,1)"
                reg_alg = "Regla: R_y(x, y) = (-x, y)"
            else:
                pts_new = [(x + dx, y + dy) for x, y in pts_orig]
                col_new = EMERALD
                badge_str = f"TRASLACIÓN POR VECTOR ({dx:+d}, {dy:+d})"
                summary_str = f"Cada vértice suma ({dx:+d}, {dy:+d}): A(1,1) → A'({1+dx},{1+dy}). Forma y tamaño intactos."
                reg_num = f"Numérico: A(1,1) → A'({1+dx}, {1+dy})"
                reg_alg = f"Regla: T(x, y) = (x {dx:+d}, y {dy:+d})"
            accent = col_new

            def _draw_tri(pts_list, col_stroke):
                pxs = [(cx + x * sc, cy - y * sc) for x, y in pts_list]
                for i in range(3):
                    p1, p2 = pxs[i], pxs[(i + 1) % 3]
                    shapes.append(cv.Line(x1=p1[0], y1=p1[1], x2=p2[0], y2=p2[1], paint=ft.Paint(color=col_stroke, stroke_width=stroke_main)))
                return pxs

            p_o = _draw_tri(pts_orig, CYAN)
            p_n = _draw_tri(pts_new, col_new)
            overlay.append(_placed_label("Original", p_o[0][0], p_o[0][1] + 4, color=CYAN, size=scaled(10, cfg)))
            overlay.append(_placed_label("Imagen", p_n[0][0], p_n[0][1] + 4, color=col_new, size=scaled(10, cfg)))

        elif sim_type == "rotacion_2d":
            ang = int(state.get("ang", 90))
            cx, cy = canvas_w / 2, canvas_h / 2
            sc = 17.0
            shapes.append(cv.Line(x1=24, y1=cy, x2=canvas_w - 24, y2=cy, paint=ft.Paint(color="#64748B", stroke_width=1.6)))
            shapes.append(cv.Line(x1=cx, y1=14, x2=cx, y2=canvas_h - 14, paint=ft.Paint(color="#64748B", stroke_width=1.6)))

            pts_orig = [(1, 1), (4, 1), (4, 3)]

            def _rot(x, y, deg):
                if deg == 90:
                    return (-y, x)
                if deg == 180:
                    return (-x, -y)
                if deg == 270:
                    return (y, -x)
                return (x, y)

            pts_rot = [_rot(x, y, ang) for x, y in pts_orig]
            for pts_l, col in [(pts_orig, CYAN), (pts_rot, AMBER)]:
                pxs = [(cx + x * sc, cy - y * sc) for x, y in pts_l]
                for i in range(3):
                    shapes.append(cv.Line(x1=pxs[i][0], y1=pxs[i][1], x2=pxs[(i+1)%3][0], y2=pxs[(i+1)%3][1], paint=ft.Paint(color=col, stroke_width=stroke_main)))

            rules = {
                0: "(x, y) → (x, y)",
                90: "(x, y) → (-y, x)",
                180: "(x, y) → (-x, -y)",
                270: "(x, y) → (y, -x)",
            }
            badge_str, accent = f"ROTACIÓN {ang}° · {rules.get(ang, '')}", AMBER
            bx, by = pts_rot[1]
            summary_str = f"El punto B(4, 1) gira {ang}° alrededor del origen y pasa a B'({bx}, {by})."
            reg_num = f"Numérico: B(4, 1) → B'({bx}, {by})"
            reg_alg = f"Algebraico ({ang}°): {rules.get(ang, '')}"

        elif sim_type == "homotecia":
            k = float(state.get("k", 2.0))
            sc = 13.5
            ox, oy = 48.0, 174.0
            w0, h0 = 4 * sc, 3 * sc
            w1, h1 = (4 * k) * sc, (3 * k) * sc

            shapes.append(cv.Rect(x=ox, y=oy - h1, width=w1, height=h1, paint=ft.Paint(color=EMERALD, stroke_width=stroke_main, style=ft.PaintingStyle.STROKE)))
            shapes.append(cv.Rect(x=ox, y=oy - h0, width=w0, height=h0, paint=ft.Paint(color=CYAN, stroke_width=stroke_main, style=ft.PaintingStyle.STROKE)))
            overlay.append(_placed_label("Base 4×3", ox + 4, oy - h0 - 16, color=CYAN, size=scaled(10, cfg)))
            overlay.append(_placed_label(f"Escala {4*k:g}×{3*k:g}", ox + w1 - 68, oy - h1 - 16, color=EMERALD, size=scaled(10, cfg)))

            badge_str = f"HOMOTECIA k = {k:g}× · ÁREA CRECE {k*k:g}×"
            accent = EMERALD
            summary_str = f"Lados: {4*k:g} × {3*k:g} (perímetro {14*k:g} u). Área = 12 × ({k:g})² = {12*k*k:g} u²."
            reg_num = f"Numérico: Perímetro = {14*k:g} u · Área = {12*k*k:g} u²"
            reg_alg = f"Algebraico: P' = k·P · A' = k²·A = ({k:g})²·12"

        elif sim_type == "poligono_regular":
            n = max(3, min(8, int(state.get("n", 5))))
            lado = float(state.get("lado", 4))
            cx, cy = canvas_w / 2, canvas_h / 2
            rad = 70.0
            verts = []
            for i in range(n):
                ang = -math.pi / 2 + (2 * math.pi * i) / n
                verts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))

            for i in range(n):
                p1, p2 = verts[i], verts[(i + 1) % n]
                shapes.append(cv.Line(x1=p1[0], y1=p1[1], x2=p2[0], y2=p2[1], paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            for i in range(2, n - 1):
                shapes.append(cv.Line(x1=verts[0][0], y1=verts[0][1], x2=verts[i][0], y2=verts[i][1], paint=ft.Paint(color=AMBER, stroke_width=1.6)))

            tris = n - 2
            suma_ang = tris * 180
            ang_int = suma_ang / n
            badge_str = f"POLÍGONO DE {n} LADOS ({tris} TRIÁNGULOS)"
            accent = CYAN
            summary_str = f"Diagonales desde 1 vértice = {n - 3}. Suma ángulos = {suma_ang}° (cada ángulo = {ang_int:.1f}°). Perímetro = {n * lado:g} u."
            reg_num = f"Numérico: {tris} triángulos × 180° = {suma_ang}°"
            reg_alg = f"Algebraico: S = (n − 2)·180° = ({n} − 2)·180°"

        elif sim_type == "area_compuesta":
            ancho = float(state.get("ancho", 10))
            alto = float(state.get("alto", 6))
            recorte = min(ancho - 1, float(state.get("recorte", 4)))
            sc = 18.0
            ox, oy = 65.0, 168.0
            w_px, h_px = ancho * sc, alto * sc
            r_px = recorte * sc

            shapes.append(cv.Rect(x=ox, y=oy - h_px, width=w_px, height=h_px, paint=ft.Paint(color=CYAN, stroke_width=stroke_main, style=ft.PaintingStyle.STROKE)))
            shapes.append(cv.Line(x1=ox + w_px - r_px, y1=oy, x2=ox + w_px, y2=oy - h_px, paint=ft.Paint(color=ROSE, stroke_width=stroke_main)))
            overlay.append(_placed_label(f"Ancho={ancho:g}", ox + 10, oy + 6, color=CYAN, size=scaled(10.5, cfg)))
            overlay.append(_placed_label(f"Alto={alto:g}", ox - 48, oy - h_px / 2 - 6, color=CYAN, size=scaled(10.5, cfg)))
            overlay.append(_placed_label(f"Recorte={recorte:g}", ox + w_px - r_px - 10, oy - 22, color=ROSE, size=scaled(10, cfg)))

            a_tot = ancho * alto
            a_rec = 0.5 * recorte * alto
            a_util = a_tot - a_rec
            badge_str, accent = f"ÁREA ÚTIL = {a_tot:g} − {a_rec:g} = {a_util:g} u²", EMERALD
            summary_str = f"Rectángulo completo = {a_tot:g} u². Recorte triangular = ({recorte:g}×{alto:g})/2 = {a_rec:g} u². Área restante = {a_util:g} u²."
            reg_num = f"Numérico: {a_tot:g} u² − {a_rec:g} u² = {a_util:g} u²"
            reg_alg = "Algebraico: A_útil = (b·h) − (b_rec·h)/2"

        elif sim_type == "prop_directa_inversa":
            modo = int(state.get("modo", 1))
            xv = int(state.get("x", 4))
            ox, oy = 42.0, 174.0
            sx, sy = 33.0, 5.4
            shapes.append(cv.Line(x1=ox, y1=oy, x2=canvas_w - 20, y2=oy, paint=ft.Paint(color="#64748B", stroke_width=1.8)))
            shapes.append(cv.Line(x1=ox, y1=16, x2=ox, y2=oy, paint=ft.Paint(color="#64748B", stroke_width=1.8)))

            if modo == 1:
                yv = 2 * xv
                pts_c = [(ox + i * sx, oy - (2 * i) * sy) for i in range(0, 9)]
                col_c = EMERALD
                badge_str = f"DIRECTA (y = 2x) · PARA x={xv}, y={yv}"
                summary_str = f"Cociente constante y/x = {yv}/{xv} = 2. Al aumentar x, y crece proporcionalmente."
                reg_num = f"Tabla directa: (2→4), ({xv}→{yv}), (8→16)"
                reg_alg = "Algebraico: y = 2x  (y/x = 2)"
            else:
                yv = round(24.0 / xv, 2)
                pts_c = [(ox + i * sx, oy - (24.0 / i) * sy) for i in range(1, 9)]
                col_c = AMBER
                badge_str = f"INVERSA (x · y = 24) · PARA x={xv}, y={yv:g}"
                summary_str = f"Producto constante x · y = {xv} × {yv:g} = 24. Al aumentar x, y disminuye."
                reg_num = f"Tabla inversa: (3→8), ({xv}→{yv:g}), (8→3)"
                reg_alg = "Algebraico: y = 24/x  (x·y = 24)"
            accent = col_c

            for i in range(len(pts_c) - 1):
                shapes.append(cv.Line(x1=pts_c[i][0], y1=pts_c[i][1], x2=pts_c[i+1][0], y2=pts_c[i+1][1], paint=ft.Paint(color=col_c, stroke_width=stroke_main)))
            px_pt, py_pt = ox + xv * sx, oy - yv * sy
            shapes.append(cv.Circle(x=px_pt, y=py_pt, radius=6.5, paint=ft.Paint(color=CYAN, style=ft.PaintingStyle.FILL)))
            overlay.append(_placed_label(f"({xv}, {yv:g})", px_pt + 6, py_pt - 14, color=CYAN, size=scaled(10.5, cfg)))

        elif sim_type == "fracciones":
            num = max(1, int(state.get("num", 5)))
            den = max(2, int(state.get("den", 4)))
            wholes = math.ceil(num / den)
            bar_w = min(98, (canvas_w - 36) / max(1, wholes) - 8)
            bar_h = 48
            start_x, start_y = 18, 72

            rem = num
            for w_idx in range(wholes):
                bx = start_x + w_idx * (bar_w + 8)
                part_w = bar_w / den
                for p in range(den):
                    filled = rem > 0
                    if filled:
                        rem -= 1
                    px = bx + p * part_w
                    if filled:
                        shapes.append(cv.Rect(x=px + 1, y=start_y + 1, width=max(2, part_w - 2), height=bar_h - 2, paint=ft.Paint(color=CYAN if num <= den else EMERALD, style=ft.PaintingStyle.FILL)))
                    shapes.append(cv.Rect(x=px, y=start_y, width=part_w, height=bar_h, paint=ft.Paint(color="#94A3B8", stroke_width=1.3, style=ft.PaintingStyle.STROKE)))
                overlay.append(_placed_label(f"U{w_idx + 1}", bx + 2, start_y + bar_h + 6, color="#94A3B8", size=scaled(10, cfg)))

            g = math.gcd(num, den)
            s_num, s_den = num // g, den // g
            if num < den:
                kind, accent, mix_txt = "FRACCIÓN PROPIA (< 1)", CYAN, "Menor que 1 entero."
            elif num == den:
                kind, accent, mix_txt = "IGUAL A LA UNIDAD (= 1)", EMERALD, "Equivale a 1 entero exacto."
            else:
                kind, accent = "FRACCIÓN IMPROPIA (> 1)", AMBER
                ent, res = num // den, num % den
                mix_txt = f"Mixto: {ent} entero(s)" + (f" y {res}/{den}." if res else ".")
            simp_txt = f"Simplificada (÷{g}): {s_num}/{s_den}." if g > 1 else "Irreducible."
            badge_str = kind
            summary_str = f"{num}/{den} = {num / den:.2f} ({(num / den) * 100:.0f}%). {mix_txt} {simp_txt}"
            reg_num = f"Decimal y %: {num / den:.2f} = {(num / den) * 100:.0f}%"
            reg_alg = f"Fracción: {num}/{den} = {s_num}/{s_den}"

        elif sim_type == "angulo":
            deg = max(0, min(180, int(state.get("deg", 50))))
            vx, vy = canvas_w / 2, 168
            radius = 112
            rad = math.radians(deg)
            if not simple_mode:
                shapes.append(cv.Circle(x=vx, y=vy, radius=radius, paint=ft.Paint(color="#1E293B", stroke_width=1.4, style=ft.PaintingStyle.STROKE)))
            shapes.append(cv.Line(x1=vx - radius, y1=vy, x2=vx + radius, y2=vy, paint=ft.Paint(color="#64748B", stroke_width=1.8)))
            shapes.append(cv.Line(x1=vx, y1=vy, x2=vx + radius, y2=vy, paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            shapes.append(cv.Line(x1=vx, y1=vy, x2=vx + radius * math.cos(rad), y2=vy - radius * math.sin(rad), paint=ft.Paint(color=AMBER, stroke_width=stroke_main)))
            overlay.append(_placed_label(f"α = {deg}°", vx + 12, vy - 32, color=AMBER, size=scaled(12, cfg)))

            if deg == 0:
                badge_str, accent = "ÁNGULO NULO (0°)", CYAN
            elif deg < 90:
                badge_str, accent = "ÁNGULO AGUDO (< 90°)", CYAN
            elif deg == 90:
                badge_str, accent, cue_now = "ÁNGULO RECTO (= 90°)", EMERALD, "right_angle"
            elif deg < 180:
                badge_str, accent = "ÁNGULO OBTUSO (90° < α < 180°)", AMBER
            else:
                badge_str, accent, cue_now = "ÁNGULO LLANO (= 180°)", PURPLE, "right_angle"
            comp = f"Complemento: {90 - deg}°." if deg <= 90 else "Sin complemento (< 90°)."
            summary_str = f"Abertura de {deg}°. {comp} Suplemento: {180 - deg}°."
            reg_num = f"Numérico: α = {deg}° · Suplemento = {180 - deg}°"
            reg_alg = f"Algebraico: α + β = 180° → β = 180° − {deg}°"

        elif sim_type == "triangulo_anatomia":
            base = float(state.get("base", 8))
            altura = float(state.get("altura", 5))
            desp = float(state.get("desp", 3))
            sc = 15.5
            bx1, by = 85.0, 168.0
            bx2, tx, ty = bx1 + base * sc, bx1 + desp * sc, by - altura * sc
            if tx < bx1 or tx > bx2:
                shapes.append(cv.Line(x1=bx1, y1=by, x2=min(tx, bx1) if tx < bx1 else max(tx, bx2), y2=by, paint=ft.Paint(color=ROSE, stroke_width=1.8)))
            shapes.append(cv.Line(x1=bx1, y1=by, x2=bx2, y2=by, paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            shapes.append(cv.Line(x1=bx1, y1=by, x2=tx, y2=ty, paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            shapes.append(cv.Line(x1=bx2, y1=by, x2=tx, y2=ty, paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            shapes.append(cv.Line(x1=tx, y1=ty, x2=tx, y2=by, paint=ft.Paint(color=AMBER, stroke_width=2.3)))
            overlay.append(_placed_label(f"b={base:g}", (bx1 + bx2) / 2 - 14, by + 6, color=CYAN, size=scaled(11, cfg)))
            overlay.append(_placed_label(f"h={altura:g}", tx + 6, (ty + by) / 2 - 6, color=AMBER, size=scaled(11, cfg)))

            area = 0.5 * base * altura
            if tx < bx1 or tx > bx2:
                badge_str, accent, pos_txt = "ALTURA EXTERIOR (OBTUSÁNGULO)", AMBER, "La altura cae por fuera de la base."
            elif abs(tx - bx1) < 2 or abs(tx - bx2) < 2:
                badge_str, accent, pos_txt = "ALTURA SOBRE CATETO (RECTÁNGULO)", EMERALD, "La altura coincide con un lado vertical."
            else:
                badge_str, accent, pos_txt = "ALTURA INTERIOR (ACUTÁNGULO)", CYAN, "La altura cae dentro de la base a 90°."
            summary_str = f"{pos_txt} Área = ({base:g} × {altura:g}) / 2 = {area:g} u²."
            reg_num = f"Numérico: b = {base:g} u, h = {altura:g} u → A = {area:g} u²"
            reg_alg = f"Algebraico: A = (b · h) / 2 = ({base:g} · {altura:g}) / 2"

        elif sim_type == "triangulo_vivo":
            a, b, c = float(state.get("a", 6)), float(state.get("b", 6)), float(state.get("c", 6))
            info = _classify_triangle_live(a, b, c)
            badge_str, accent, summary_str = info["badge"], info["accent"], info["summary"]
            cue_now = "valid" if info["valid"] else "invalid"
            sc, cx_mid, by = 15.0, canvas_w / 2, 170.0
            x1, x2 = cx_mid - (c * sc) / 2.0, cx_mid + (c * sc) / 2.0
            if info["valid"]:
                x_off = (b * b + c * c - a * a) / (2.0 * c)
                y_off = math.sqrt(max(0.0, b * b - x_off * x_off))
                vx, vy = x1 + x_off * sc, max(18.0, by - y_off * sc)
                shapes.append(cv.Line(x1=x1, y1=by, x2=x2, y2=by, paint=ft.Paint(color=accent, stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=x1, y1=by, x2=vx, y2=vy, paint=ft.Paint(color=accent, stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=x2, y1=by, x2=vx, y2=vy, paint=ft.Paint(color=accent, stroke_width=stroke_main)))
                reg_num = f"Numérico: P = {a+b+c:g} u · Área ≈ {info['area']:.2f} u²"
                reg_alg = "Algebraico: α + β + γ = 180°"
            else:
                shapes.append(cv.Line(x1=x1, y1=by, x2=x2, y2=by, paint=ft.Paint(color="#64748B", stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=x1, y1=by, x2=x1 + b * sc, y2=by - 22, paint=ft.Paint(color=ROSE, stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=x2, y1=by, x2=x2 - a * sc, y2=by - 22, paint=ft.Paint(color=AMBER, stroke_width=stroke_main)))
                reg_num = f"Desigualdad: {min(a,b):g} + {sorted([a,b,c])[1]:g} ≤ {max(a,b,c):g}"
                reg_alg = "Condición: a + b > c (no se cumple)"

        elif sim_type == "triangulo_cierre":
            a, b, c = float(state.get("a", 3)), float(state.get("b", 4)), float(state.get("c", 8))
            info = _classify_triangle_live(a, b, c)
            sc, cx_mid, by = 16.0, canvas_w / 2, 162.0
            x1, x2 = cx_mid - (c * sc) / 2.0, cx_mid + (c * sc) / 2.0
            shapes.append(cv.Line(x1=x1, y1=by, x2=x2, y2=by, paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            if a + b > c:
                badge_str, accent, cue_now = "SÍ CIERRA: a + b > c", EMERALD, "valid"
                x_off = (a * a + c * c - b * b) / (2.0 * c)
                y_off = math.sqrt(max(0.0, a * a - x_off * x_off))
                vx, vy = x1 + x_off * sc, max(20.0, by - y_off * sc)
                shapes.append(cv.Line(x1=x1, y1=by, x2=vx, y2=vy, paint=ft.Paint(color=EMERALD, stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=x2, y1=by, x2=vx, y2=vy, paint=ft.Paint(color=EMERALD, stroke_width=stroke_main)))
                summary_str = f"{a:g} + {b:g} = {a + b:g} > {c:g}: logra cerrar ({info['badge']})."
            elif abs((a + b) - c) < 1e-6:
                badge_str, accent, cue_now = "CASO LÍMITE: a + b = c", AMBER, "invalid"
                mx = x1 + a * sc
                shapes.append(cv.Line(x1=x1, y1=by - 5, x2=mx, y2=by - 5, paint=ft.Paint(color=AMBER, stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=mx, y1=by - 5, x2=x2, y2=by - 5, paint=ft.Paint(color=AMBER, stroke_width=stroke_main)))
                summary_str = f"{a:g} + {b:g} = {c:g}: quedan sobre la base sin altura."
            else:
                badge_str, accent, cue_now = "NO CIERRA: a + b < c", ROSE, "invalid"
                shapes.append(cv.Line(x1=x1, y1=by, x2=x1 + a * sc, y2=by - 26, paint=ft.Paint(color=ROSE, stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=x2, y1=by, x2=x2 - b * sc, y2=by - 26, paint=ft.Paint(color=AMBER, stroke_width=stroke_main)))
                summary_str = f"{a:g} + {b:g} = {a + b:g} < {c:g}: falta {round(c - (a + b), 2):g} u."
            reg_num = f"Numérico: a + b = {a + b:g} vs c = {c:g}"
            reg_alg = f"Desigualdad triangular: {a:g} + {b:g} {'>' if a+b>c else '≤'} {c:g}"

        elif sim_type == "cuadrilatero":
            base, altura, incl = float(state.get("base", 7)), float(state.get("altura", 4)), float(state.get("incl", 0))
            sc = 16.0
            x0, y0 = 65.0, 168.0
            dx, bw, bh = incl * sc, base * sc, altura * sc
            p1, p2, p3, p4 = (x0, y0), (x0 + bw, y0), (x0 + bw + dx, y0 - bh), (x0 + dx, y0 - bh)
            for s_pt, e_pt in [(p1, p2), (p2, p3), (p3, p4), (p4, p1)]:
                shapes.append(cv.Line(x1=s_pt[0], y1=s_pt[1], x2=e_pt[0], y2=e_pt[1], paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            if incl > 0:
                shapes.append(cv.Line(x1=p4[0], y1=p4[1], x2=p4[0], y2=y0, paint=ft.Paint(color=AMBER, stroke_width=1.8)))
            lado_lat = math.hypot(altura, incl)
            perim, area = 2 * (base + lado_lat), base * altura
            badge_str, accent = ("CUADRADO", EMERALD) if (incl == 0 and abs(base - altura) < 0.01) else (("RECTÁNGULO", CYAN) if incl == 0 else ("ROMBOIDE", AMBER))
            summary_str = f"Área = {area:g} u² · Perímetro = {perim:.2f} u (lado inclinado = {lado_lat:.2f} u)."
            reg_num = f"Numérico: Área = {area:g} u² · Perímetro = {perim:.2f} u"
            reg_alg = f"Algebraico: A = b · h = {base:g} · {altura:g}"

        elif sim_type == "circulo":
            r = float(state.get("radio", 4))
            cx, cy = canvas_w / 2, canvas_h / 2
            r_px = r * 10.5
            shapes.append(cv.Circle(x=cx, y=cy, radius=r_px, paint=ft.Paint(color=CYAN, stroke_width=stroke_main, style=ft.PaintingStyle.STROKE)))
            shapes.append(cv.Line(x1=cx, y1=cy, x2=cx + r_px, y2=cy, paint=ft.Paint(color=AMBER, stroke_width=2.3)))
            overlay.append(_placed_label(f"r={r:g}", cx + r_px / 2 - 10, cy - 18, color=AMBER, size=scaled(11, cfg)))
            badge_str, accent = f"CÍRCULO · RADIO {r:g} u (DIÁMETRO {2 * r:g} u)", CYAN
            summary_str = f"Circunferencia C ≈ {2 * math.pi * r:.2f} u · Área A ≈ {math.pi * r * r:.2f} u²."
            reg_num = f"Numérico: C ≈ {2 * math.pi * r:.2f} u · A ≈ {math.pi * r * r:.2f} u²"
            reg_alg = f"Algebraico: C = 2πr · A = πr² (r = {r:g})"

        elif sim_type == "prisma_3d":
            l, w, h = float(state.get("largo", 5)), float(state.get("ancho", 3)), float(state.get("alto", 4))
            sc = 14.0
            ox, oy = 115.0, 170.0
            dx, dy = w * sc * 0.55, -w * sc * 0.45
            lw, hh = l * sc, h * sc
            f1, f2, f3, f4 = (ox, oy), (ox + lw, oy), (ox + lw, oy - hh), (ox, oy - hh)
            b1, b2, b3, b4 = (ox + dx, oy + dy), (ox + lw + dx, oy + dy), (ox + lw + dx, oy - hh + dy), (ox + dx, oy - hh + dy)
            for p_a, p_b in [(f1, f2), (f2, f3), (f3, f4), (f4, f1), (b2, b3), (b3, b4), (f2, b2), (f3, b3), (f4, b4)]:
                shapes.append(cv.Line(x1=p_a[0], y1=p_a[1], x2=p_b[0], y2=p_b[1], paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            badge_str, accent = f"PRISMA {l:g} × {w:g} × {h:g}", PURPLE
            summary_str = f"Volumen V = {l * w * h:g} u³ · Área superficial = {2 * (l * w + l * h + w * h):g} u²."
            reg_num = f"Numérico: V = {l*w*h:g} u³ · Área sup = {2*(l*w+l*h+w*h):g} u²"
            reg_alg = f"Algebraico: V = l · w · h = {l:g} · {w:g} · {h:g}"

        elif sim_type == "balanza":
            coef, const, total = int(state.get("coef", 2)), int(state.get("const", 3)), int(state.get("total", 11))
            cx, cy = canvas_w / 2, 138
            shapes.append(cv.Line(x1=cx, y1=cy, x2=cx, y2=185, paint=ft.Paint(color="#94A3B8", stroke_width=3.5)))
            shapes.append(cv.Line(x1=cx - 135, y1=cy, x2=cx + 135, y2=cy, paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            shapes.append(cv.Rect(x=cx - 125, y=cy - 38, width=92, height=34, paint=ft.Paint(color=PRIMARY_LIGHT, style=ft.PaintingStyle.FILL)))
            shapes.append(cv.Rect(x=cx + 33, y=cy - 38, width=92, height=34, paint=ft.Paint(color=EMERALD, style=ft.PaintingStyle.FILL)))
            overlay.append(_placed_label(f"{coef}x + {const}", cx - 106, cy - 30, color="#FFFFFF", size=scaled(11.5, cfg)))
            overlay.append(_placed_label(f"{total}", cx + 70, cy - 30, color="#FFFFFF", size=scaled(11.5, cfg)))
            x_val = (total - const) / coef
            badge_str, accent = f"ECUACIÓN: {coef}x + {const} = {total}", EMERALD if float(x_val).is_integer() else AMBER
            summary_str = f"1) Resta {const}: {coef}x = {total - const}. 2) Divide entre {coef}: x = {x_val:g}."
            reg_num = f"Numérico: {coef}({x_val:g}) + {const} = {total}"
            reg_alg = f"Algebraico: {coef}x + {const} = {total} → x = {x_val:g}"

        elif sim_type == "estadistica":
            vals = [int(state.get(f"d{i}", 5)) for i in range(1, 6)]
            ordered = sorted(vals)
            mean_v, med_v, rng_v = sum(vals) / len(vals), ordered[2], ordered[-1] - ordered[0]
            bar_w, gap, sx, base_y = 36, 18, 48, 174
            for idx, v in enumerate(vals):
                bh = v * 9
                bx = sx + idx * (bar_w + gap)
                shapes.append(cv.Rect(x=bx, y=base_y - bh, width=bar_w, height=bh, paint=ft.Paint(color=CYAN, style=ft.PaintingStyle.FILL)))
                overlay.append(_placed_label(str(v), bx + 11, base_y - bh - 18, color="#F8FAFC", size=scaled(10.5, cfg)))
            mean_y = base_y - mean_v * 9
            shapes.append(cv.Line(x1=35, y1=mean_y, x2=canvas_w - 35, y2=mean_y, paint=ft.Paint(color=AMBER, stroke_width=2)))
            badge_str, accent = f"MEDIA={mean_v:.1f} · MEDIANA={med_v} · RANGO={rng_v}", CYAN
            summary_str = f"Ordenados: {ordered}. Centro (mediana) = {med_v}, promedio = {mean_v:.2f}, rango = {rng_v}."
            reg_num = f"Ordenados: {ordered}"
            reg_alg = f"Media = Σx / 5 = {sum(vals)}/5 = {mean_v:.2f}"

        elif sim_type == "rampa_accesible":
            h_cm, l_cm = float(state.get("altura", 24)), float(state.get("largo", 300))
            pendiente_pct = (h_cm / l_cm) * 100.0
            angulo_deg = math.degrees(math.atan2(h_cm, l_cm))
            hip_cm = math.hypot(h_cm, l_cm)
            x1, y1, x2 = 42.0, 168.0, 308.0
            vis_h = min(115.0, max(20.0, (h_cm / l_cm) * 420.0))
            y2 = y1 - vis_h
            if pendiente_pct <= 8.0:
                ramp_col, badge_str, estado_txt, cue_now = EMERALD, f"RAMPA ÓPTIMA ({pendiente_pct:.1f}% ≤ 8%)", "Cumple NTC 4143: desplazamiento seguro en silla de ruedas.", "valid"
            elif pendiente_pct <= 10.0:
                ramp_col, badge_str, estado_txt, cue_now = AMBER, f"TRAMO CORTO ({pendiente_pct:.1f}%)", "Pendiente exigente: requiere descanso o apoyo.", "step"
            else:
                min_largo = math.ceil(h_cm / 0.08)
                ramp_col, badge_str, estado_txt, cue_now = ROSE, f"NO ACCESIBLE ({pendiente_pct:.1f}% > 10%)", f"Muy empinada. Para 8% seguro con h={h_cm:g} cm necesitas L ≥ {min_largo} cm.", "invalid"
            accent = ramp_col
            shapes.append(cv.Line(x1=x1, y1=y1, x2=x2, y2=y1, paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
            shapes.append(cv.Line(x1=x2, y1=y1, x2=x2, y2=y2, paint=ft.Paint(color=AMBER, stroke_width=stroke_main)))
            shapes.append(cv.Line(x1=x1, y1=y1, x2=x2, y2=y2, paint=ft.Paint(color=ramp_col, stroke_width=stroke_main + 1)))
            summary_str = f"Pendiente = ({h_cm:g}/{l_cm:g})×100 = {pendiente_pct:.1f}% (ángulo {angulo_deg:.1f}°, rampa {hip_cm:.0f} cm). {estado_txt}"
            reg_num = f"Numérico: h = {h_cm:g} cm, L = {l_cm:g} cm → {pendiente_pct:.1f}%"
            reg_alg = f"Algebraico: m% = (h / L) × 100 = ({h_cm:g}/{l_cm:g}) × 100"

        elif sim_type == "braille_patrones":
            pts = [int(state.get(f"p{i}", 0)) for i in range(1, 7)]
            activos = sum(pts)
            g = math.gcd(activos, 6) if activos > 0 else 1
            s_num, s_den = activos // g, 6 // g
            pct = (activos / 6.0) * 100.0
            cell_x, cell_y = 218.0, 18.0
            shapes.append(cv.Rect(x=cell_x, y=cell_y, width=106, height=166, paint=ft.Paint(color="#162238", style=ft.PaintingStyle.FILL)))
            shapes.append(cv.Rect(x=cell_x, y=cell_y, width=106, height=166, paint=ft.Paint(color=CYAN, stroke_width=1.8, style=ft.PaintingStyle.STROKE)))
            coords = [
                (1, cell_x + 30, cell_y + 32),
                (2, cell_x + 30, cell_y + 83),
                (3, cell_x + 30, cell_y + 134),
                (4, cell_x + 76, cell_y + 32),
                (5, cell_x + 76, cell_y + 83),
                (6, cell_x + 76, cell_y + 134),
            ]
            active_ids = []
            for p_num, px, py in coords:
                is_on = pts[p_num - 1] == 1
                if is_on:
                    active_ids.append(str(p_num))
                shapes.append(cv.Circle(x=px, y=py, radius=15 if is_on else 10, paint=ft.Paint(color=AMBER if is_on else "#334155", style=ft.PaintingStyle.FILL if is_on else ft.PaintingStyle.STROKE, stroke_width=1.8)))
                overlay.append(_placed_label(str(p_num), px - 4, py - 7, color="#0B1120" if is_on else "#94A3B8", size=scaled(10, cfg)))
            overlay.append(_placed_label("Celda táctil 3×2", 18, 32, color=CYAN, size=scaled(12, cfg)))
            overlay.append(_placed_label("Col. izq: 1-2-3", 18, 60, color="#E2E8F0", size=scaled(11, cfg), bold=False))
            overlay.append(_placed_label("Col. der: 4-5-6", 18, 82, color="#E2E8F0", size=scaled(11, cfg), bold=False))
            overlay.append(_placed_label("2⁶ = 64 signos", 18, 114, color=EMERALD, size=scaled(11, cfg)))
            frac_txt = f"{activos}/6" + (f" = {s_num}/{s_den}" if g > 1 and activos > 0 else "")
            pts_list = ", ".join(active_ids) if active_ids else "ninguno"
            badge_str, accent = f"BRAILLE · {activos}/6 PUNTOS ({frac_txt})", EMERALD if activos > 0 else CYAN
            summary_str = f"Puntos activos: [{pts_list}] ({pct:.0f}% de la celda). Total posible: 2⁶ = 64 combinaciones."
            reg_num = f"Numérico: {activos} de 6 puntos ({pct:.0f}%)"
            reg_alg = "Combinatoria: 2⁶ = 64 patrones posibles"

        else:
            a = float(state.get("a", state.get("m", state.get("deg", 3))))
            b = float(state.get("b", state.get("c", 4)))
            cx, cy = canvas_w / 2, canvas_h / 2
            shapes.append(cv.Line(x1=24, y1=cy, x2=canvas_w - 24, y2=cy, paint=ft.Paint(color="#64748B", stroke_width=1.8)))
            shapes.append(cv.Line(x1=cx, y1=16, x2=cx, y2=canvas_h - 16, paint=ft.Paint(color="#64748B", stroke_width=1.8)))
            if sim_type == "pitagoras":
                sc, x0, y0 = 14.0, 120.0, 165.0
                bw, ah = b * sc, a * sc
                shapes.append(cv.Line(x1=x0, y1=y0, x2=x0 + bw, y2=y0, paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=x0, y1=y0, x2=x0, y2=y0 - ah, paint=ft.Paint(color=EMERALD, stroke_width=stroke_main)))
                shapes.append(cv.Line(x1=x0, y1=y0 - ah, x2=x0 + bw, y2=y0, paint=ft.Paint(color=AMBER, stroke_width=stroke_main)))
                hip = math.hypot(a, b)
                badge_str = f"PITÁGORAS · HIPOTENUSA c = {hip:.2f}"
                summary_str = f"a² + b² = {a:g}² + {b:g}² = {a*a + b*b:g} → c ≈ {hip:.2f}."
                reg_num = f"Numérico: a = {a:g}, b = {b:g}, c ≈ {hip:.2f}"
                reg_alg = f"Algebraico: c = √({a:g}² + {b:g}²)"
            else:
                pts_line = []
                for px_off in range(-140, 141, 12):
                    xv = px_off / 24.0
                    yv = (a * xv * xv + b * xv + float(state.get("c", -2))) if sim_type == "funcion_cuadratica" else (a * xv + b)
                    py = cy - yv * 15.0
                    if 12 <= py <= canvas_h - 12:
                        pts_line.append((cx + px_off, py))
                for i in range(len(pts_line) - 1):
                    shapes.append(cv.Line(x1=pts_line[i][0], y1=pts_line[i][1], x2=pts_line[i + 1][0], y2=pts_line[i + 1][1], paint=ft.Paint(color=CYAN, stroke_width=stroke_main)))
                badge_str = f"GRÁFICA ({sim_type.replace('_', ' ').upper()})"
                summary_str = f"Parámetros: {state}."
                reg_num = f"Parámetros: {state}"
                reg_alg = f"Modelo: {sim_type}"

        canvas_ctrl.shapes = shapes
        labels_layer.controls = overlay
        detector_badge.value = badge_str
        detector_badge.color = accent
        detector_text.value = summary_str
        detector_box.border = border_only(left=ft.BorderSide(4, accent))
        reg_num_txt.value = reg_num
        reg_alg_txt.value = reg_alg

        if user_triggered and sound_cues_on and cue_now and cue_now != last_cue_state["val"]:
            play_geo_tone(cue_now)
        last_cue_state["val"] = cue_now

    def _update_ui_controls():
        for k, sl in slider_widgets.items():
            if k in state:
                val = max(float(sl.min), min(float(sl.max), float(state[k])))
                state[k] = val
                sl.value = val
        for k, lbl in value_labels.items():
            if k in state:
                unit = lbl.data or ""
                lbl.value = f"{state[k]:g}{unit}"
        for idx in range(1, 7):
            pk = f"p{idx}"
            if pk in braille_buttons:
                is_on = int(state.get(pk, 0)) == 1
                braille_buttons[pk].bgcolor = AMBER if is_on else "#1E293B"
                braille_buttons[pk].border = border_all(1.5, AMBER if is_on else "#475569")

    def apply_preset(new_params: dict):
        _normalize_and_clamp_state(sim_type, state, new_params)
        _update_ui_controls()
        _render(user_triggered=True)
        try:
            wrapper.update()
        except Exception:
            pass

    pred_data = _prediction_prompt_for(sim_type)
    pred_card = ft.Container(visible=False)
    if pred_data:
        pred_feedback = ft.Text("", size=scaled(11.5, cfg), color=EMERALD)

        def _pick_pred(opt_i: int):
            def _handler(_):
                if opt_i == int(pred_data["ans"]):
                    pred_feedback.value = pred_data["exp"]
                    pred_feedback.color = EMERALD
                else:
                    pred_feedback.value = f"¡Buena hipótesis! {pred_data['exp']}"
                    pred_feedback.color = AMBER
                try:
                    pred_card.update()
                except Exception:
                    pass
            return _handler

        pred_btns = [
            ft.Container(
                content=ft.Text(opt, size=scaled(11.5, cfg), weight=ft.FontWeight.W_600, color="#FFFFFF"),
                padding=pad_sym(horizontal=10, vertical=6),
                border_radius=8,
                bgcolor=PRIMARY,
                border=border_all(1, CYAN),
                on_click=_pick_pred(oi),
            )
            for oi, opt in enumerate(pred_data["options"])
        ]
        pred_card = ft.Container(
            visible=True,
            padding=10,
            border_radius=10,
            bgcolor="#132238",
            border=border_all(1, AMBER),
            content=ft.Column(
                [
                    ft.Text("RETO DE PREDICCIÓN ANTES DE MOVER", size=scaled(10, cfg), weight=ft.FontWeight.W_700, color=AMBER),
                    ft.Text(pred_data["q"], size=scaled(12, cfg), color=tokens["text_primary"]),
                    ft.Row(pred_btns, wrap=True, spacing=6),
                    pred_feedback,
                ],
                spacing=6,
                tight=True,
            ),
        )

    controls_col = ft.Column(spacing=8, tight=True)

    if sim_type == "braille_patrones":
        def _toggle_dot(dot_key: str):
            def _handler(_):
                state[dot_key] = 0 if int(state.get(dot_key, 0)) == 1 else 1
                _update_ui_controls()
                _render(user_triggered=True)
                try:
                    wrapper.update()
                except Exception:
                    pass
            return _handler

        rows_braille = []
        for r_idx in range(3):
            row_btns = []
            for p_num in (r_idx + 1, r_idx + 4):
                pk = f"p{p_num}"
                is_on = int(state.get(pk, 0)) == 1
                btn = ft.Container(
                    content=ft.Text(
                        f"Punto {p_num}",
                        size=scaled(12.5, cfg),
                        weight=ft.FontWeight.W_600,
                        color="#FFFFFF",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    padding=pad_sym(horizontal=12, vertical=9),
                    border_radius=8,
                    bgcolor=AMBER if is_on else "#1E293B",
                    border=border_all(1.5, AMBER if is_on else "#475569"),
                    expand=True,
                    on_click=_toggle_dot(pk),
                )
                braille_buttons[pk] = btn
                row_btns.append(btn)
            rows_braille.append(ft.Row(row_btns, spacing=10))
        controls_col.controls.append(
            ft.Column(
                [
                    ft.Text("Toca los puntos para activar o desactivar el relieve:", size=scaled(12, cfg), color=tokens["text_secondary"]),
                    *rows_braille,
                ],
                spacing=6,
            )
        )
    else:
        for spec in _slider_specs_for(sim_type):
            key = spec["key"]
            unit = spec.get("unit", "")
            step = spec.get("step", 1)
            min_v, max_v = spec["min"], spec["max"]

            val_lbl = ft.Text(
                f"{state[key]:g}{unit}",
                size=scaled(12.5, cfg),
                weight=ft.FontWeight.W_700,
                color=CYAN,
                data=unit,
            )
            value_labels[key] = val_lbl

            def _make_on_change(k: str):
                def _on_change(e):
                    state[k] = round(float(e.control.value), 2)
                    _update_ui_controls()
                    _render(user_triggered=True)
                    try:
                        wrapper.update()
                    except Exception:
                        pass
                return _on_change

            def _make_step(k: str, delta: float, lo: float, hi: float):
                def _on_step(_):
                    nxt = max(lo, min(hi, round(float(state[k]) + delta, 2)))
                    state[k] = nxt
                    _update_ui_controls()
                    _render(user_triggered=True)
                    try:
                        wrapper.update()
                    except Exception:
                        pass
                return _on_step

            sl = ft.Slider(
                min=min_v,
                max=max_v,
                divisions=max(1, int(round((max_v - min_v) / step))),
                value=max(float(min_v), min(float(max_v), float(state[key]))),
                active_color=CYAN,
                expand=True,
                on_change=_make_on_change(key),
            )
            slider_widgets[key] = sl

            minus_btn = ft.Container(
                content=ft.Text("−", size=scaled(15, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                width=34,
                height=34,
                border_radius=8,
                alignment=align_center(),
                bgcolor=tokens["bg_card_alt"],
                border=border_all(1, tokens["border"]),
                on_click=_make_step(key, -step, min_v, max_v),
            )
            plus_btn = ft.Container(
                content=ft.Text("+", size=scaled(15, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                width=34,
                height=34,
                border_radius=8,
                alignment=align_center(),
                bgcolor=tokens["bg_card_alt"],
                border=border_all(1, tokens["border"]),
                on_click=_make_step(key, step, min_v, max_v),
            )

            controls_col.controls.append(
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Text(spec["label"], size=scaled(12, cfg), color=tokens["text_primary"], expand=True),
                                val_lbl,
                            ]
                        ),
                        ft.Row([minus_btn, sl, plus_btn], spacing=4, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                    ],
                    spacing=2,
                    tight=True,
                )
            )

    preset_chips = []
    for p_label, p_dict in _presets_for(sim_type):
        preset_chips.append(
            ft.Container(
                content=ft.Text(p_label, size=scaled(11.5, cfg), color=CYAN, weight=ft.FontWeight.W_600),
                padding=pad_sym(horizontal=10, vertical=6),
                border_radius=8,
                bgcolor=tokens["bg_card_alt"],
                border=border_all(1, tokens["border"]),
                on_click=lambda _, d=p_dict: apply_preset(d),
            )
        )

    _render(user_triggered=False)

    stack_area = ft.Container(
        content=ft.Stack([canvas_ctrl, labels_layer], width=canvas_w, height=canvas_h),
        width=canvas_w,
        height=canvas_h,
        bgcolor="#070D19" if hc_mode else "#0B1324",
        border_radius=10,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        alignment=align_center(),
    )

    body_items: list[ft.Control] = []
    if pred_data:
        body_items.append(pred_card)
    body_items.extend([stack_area, detector_box, reg_box])
    if preset_chips:
        body_items.append(ft.Row(preset_chips, wrap=True, spacing=6, run_spacing=6))
    body_items.append(controls_col)

    wrapper = ft.Container(
        content=ft.Column(body_items, spacing=10, tight=True),
        padding=tokens["card_padding"],
        border_radius=12,
        bgcolor=tokens["bg_card"],
        border=border_all(tokens["border_width"], tokens["border"]),
    )
    wrapper.set_params = apply_preset
    return wrapper