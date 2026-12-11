"""
============================================================================
GEOMATH TECH v7.0 — APLICACIÓN DE APOYO EN AULA E INCLUSIÓN DUA
Estilo académico clásico · Logo institucional · Sesión persistente de 24 h
Lectura unificada desde courses/ (30 temas completos en 6° sin etapas ni prefijos).
============================================================================
"""

import importlib
import json
import os
import random
import re
import time
import flet as ft

from theme import (
    MOBILE_MAX_WIDTH,
    normalize_a11y,
    scaled,
    resolve_icon,
    pad_sym,
    border_all,
    border_only,
    align_center,
)
from sync_cloud import (
    get_active_user,
    get_or_create_user,
    save_user_profile,
    update_a11y_prefs,
    link_student_to_class,
    record_exercise_progress,
    export_portable_code,
    import_portable_code,
    fetch_class_students,
)
from audio_engine import toggle_speak_es, stop_speaking
from simulators import build_simulator
from courses import (
    GRADE_ROUTES,
    QUICK_TEST_BANK,
    get_grade_modules,
    get_module_exercises,
    gen_challenge,
    diagnose_error,
)

APP_VERSION = "7.0"
GRADES_LIST = ["6°", "7°", "8°", "9°", "10°", "11°"]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
LOGO_PATH = os.path.join(ASSETS_DIR, "logo.jpg")

# Paleta clásica institucional (combinada con assets/logo.jpg)
NAVY = "#13233C"
GOLD = "#C59B27"
FOREST = "#15803D"
AMBER_CLASSIC = "#B45309"
CRIMSON = "#B91C1C"

SESSION_DURATION_SECONDS = 24 * 60 * 60  # 24 horas (1 día)
SESSION_FILE = os.path.join(BASE_DIR, ".geomath_session.json")

_PREFIX_CLEAN_RE = re.compile(
    r"^\s*(?:concepto\s+previo|m[oó]dulo|gu[ií]a|etapa|unidad)\s*\d*\s*[·:\-–]\s*",
    flags=re.IGNORECASE,
)


def _clean_topic_title(raw_title: str) -> str:
    """Elimina prefijos como 'Concepto previo 1 ·' o 'Módulo 2 ·' dejando solo el tema."""
    txt = str(raw_title or "").strip()
    cleaned = _PREFIX_CLEAN_RE.sub("", txt).strip()
    return cleaned if cleaned else txt


def _fetch_modules_for_grade(grade: str) -> list[dict]:
    """Obtiene los temas del grado desde courses/ y limpia prefijos en los títulos."""
    raw_list = get_grade_modules(grade)
    result = []
    for item in raw_list:
        copy_item = dict(item)
        copy_item["title"] = _clean_topic_title(copy_item.get("title", ""))
        result.append(copy_item)
    return result


def _get_classic_tokens(cfg: dict) -> dict:
    """Devuelve tokens visuales clásicos (papel claro) o alto contraste DUA."""
    hc = bool(cfg.get("high_contrast", False))
    easy = bool(cfg.get("easy_read", False))
    line_h = 1.62 if easy else 1.42
    pad_c = 16 if easy else 13
    gap_s = 16 if easy else 12

    if hc:
        return {
            "bg_outer": "#000000",
            "bg_main": "#0B0F19",
            "bg_card": "#111827",
            "bg_card_alt": "#1F2937",
            "bg_header": "#000000",
            "border": "#FACC15",
            "border_subtle": "#4B5563",
            "border_width": 2.0,
            "text_primary": "#FFFFFF",
            "text_secondary": "#E5E7EB",
            "text_muted": "#9CA3AF",
            "accent": "#FACC15",
            "accent_fg": "#000000",
            "gold": "#FACC15",
            "success": "#4ADE80",
            "success_bg": "#052E16",
            "warn": "#FBBF24",
            "warn_bg": "#451A03",
            "danger": "#F87171",
            "line_height": line_h,
            "card_padding": pad_c,
            "section_gap": gap_s,
        }

    return {
        "bg_outer": "#DCE3EC",
        "bg_main": "#F8FAFC",
        "bg_card": "#FFFFFF",
        "bg_card_alt": "#F1F5F9",
        "bg_header": NAVY,
        "border": "#CBD5E1",
        "border_subtle": "#E2E8F0",
        "border_width": 1.0,
        "text_primary": "#0F172A",
        "text_secondary": "#334155",
        "text_muted": "#64748B",
        "accent": NAVY,
        "accent_fg": "#FFFFFF",
        "gold": GOLD,
        "success": FOREST,
        "success_bg": "#F0FDF4",
        "warn": AMBER_CLASSIC,
        "warn_bg": "#FFFBEB",
        "danger": CRIMSON,
        "line_height": line_h,
        "card_padding": pad_c,
        "section_gap": gap_s,
    }


def _logo_widget(size: int = 64, radius: int = 10) -> ft.Control:
    """Muestra assets/logo.jpg con respaldo limpio si el archivo no está presente."""
    if os.path.exists(LOGO_PATH):
        return ft.Container(
            width=size,
            height=size,
            border_radius=radius,
            bgcolor=NAVY,
            border=border_all(1.5, GOLD),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Image(
                src=LOGO_PATH,
                width=size,
                height=size,
            ),
        )
    return ft.Container(
        width=size,
        height=size,
        border_radius=radius,
        bgcolor=NAVY,
        border=border_all(1.5, GOLD),
        alignment=align_center(),
        content=ft.Text(
            "π",
            size=int(size * 0.5),
            weight=ft.FontWeight.W_700,
            color=GOLD,
        ),
    )


def _classic_card(
    content: ft.Control,
    tokens: dict,
    border_color: str | None = None,
    bg_color: str | None = None,
) -> ft.Container:
    return ft.Container(
        content=content,
        padding=tokens["card_padding"],
        border_radius=8,
        bgcolor=bg_color or tokens["bg_card"],
        border=border_all(tokens["border_width"], border_color or tokens["border"]),
    )


def _classic_notice(
    title: str,
    body: str,
    tokens: dict,
    cfg: dict,
    accent: str | None = None,
    bg_color: str | None = None,
) -> ft.Container:
    bar_col = accent or tokens["accent"]
    return ft.Container(
        padding=pad_sym(horizontal=12, vertical=10),
        border_radius=6,
        bgcolor=bg_color or tokens["bg_card_alt"],
        border=border_only(
            left=ft.BorderSide(4, bar_col),
            top=ft.BorderSide(1, tokens["border"]),
            right=ft.BorderSide(1, tokens["border"]),
            bottom=ft.BorderSide(1, tokens["border"]),
        ),
        content=ft.Column(
            [
                ft.Text(
                    title,
                    size=scaled(13, cfg),
                    weight=ft.FontWeight.W_700,
                    color=tokens["text_primary"],
                ),
                ft.Text(
                    body,
                    size=scaled(12.5, cfg),
                    color=tokens["text_secondary"],
                    style=ft.TextStyle(height=tokens["line_height"]),
                ),
            ],
            spacing=4,
            tight=True,
        ),
    )


def _classic_primary_btn(
    label: str,
    on_click,
    tokens: dict,
    cfg: dict,
    expand: bool = False,
) -> ft.Container:
    return ft.Container(
        content=ft.Text(
            label,
            size=scaled(13, cfg),
            weight=ft.FontWeight.W_600,
            color=tokens["accent_fg"],
            text_align=ft.TextAlign.CENTER,
        ),
        padding=pad_sym(horizontal=14, vertical=10),
        border_radius=6,
        bgcolor=tokens["accent"],
        border=border_all(1, tokens["accent"]),
        alignment=align_center() if expand else None,
        expand=expand,
        on_click=on_click,
    )


def _classic_secondary_btn(
    label: str,
    on_click,
    tokens: dict,
    cfg: dict,
    accent: str | None = None,
    expand: bool = False,
) -> ft.Container:
    txt_col = accent or tokens["text_primary"]
    brd_col = accent or tokens["border"]
    return ft.Container(
        content=ft.Text(
            label,
            size=scaled(12.5, cfg),
            weight=ft.FontWeight.W_600,
            color=txt_col,
            text_align=ft.TextAlign.CENTER,
        ),
        padding=pad_sym(horizontal=12, vertical=8),
        border_radius=6,
        bgcolor=tokens["bg_card"],
        border=border_all(1, brd_col),
        alignment=align_center() if expand else None,
        expand=expand,
        on_click=on_click,
    )


def _classic_input(
    tokens: dict,
    cfg: dict,
    label: str | None = None,
    value: str = "",
    hint_text: str | None = None,
    expand: bool = False,
    multiline: bool = False,
    min_lines: int = 1,
    max_lines: int = 1,
) -> ft.TextField:
    return ft.TextField(
        label=label,
        value=value,
        hint_text=hint_text,
        expand=expand,
        multiline=multiline,
        min_lines=min_lines,
        max_lines=max_lines,
        text_size=scaled(13, cfg),
        color=tokens["text_primary"],
        bgcolor=tokens["bg_card"],
        border_color=tokens["border"],
        focused_border_color=tokens["accent"],
        border_radius=6,
        label_style=ft.TextStyle(color=tokens["text_secondary"], size=scaled(12.5, cfg)),
        hint_style=ft.TextStyle(color=tokens["text_muted"], size=scaled(12.5, cfg)),
    )


def _load_valid_session() -> dict | None:
    """Devuelve la sesión guardada si aún no han pasado 24 horas; de lo contrario None."""
    try:
        if not os.path.exists(SESSION_FILE):
            return None
        with open(SESSION_FILE, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict):
            return None
        expires_at = float(data.get("expires_at", 0))
        if expires_at > time.time() and str(data.get("username", "")).strip():
            return data
    except Exception:
        pass
    return None


def _save_session(username: str, role: str, grade: str, class_code: str = "") -> dict:
    """Guarda o renueva la sesión local durante 24 horas."""
    now = time.time()
    payload = {
        "username": (username or "").strip() or "estudiante",
        "role": role if role in ("student", "teacher", "admin") else "student",
        "grade": grade if grade in GRADES_LIST else "6°",
        "class_code": (class_code or "").strip().upper(),
        "logged_in_at": now,
        "expires_at": now + SESSION_DURATION_SECONDS,
    }
    try:
        with open(SESSION_FILE, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=2)
    except Exception:
        pass
    return payload


def _clear_session():
    """Cierra la sesión activa eliminando el archivo de sesión de 24 horas."""
    try:
        if os.path.exists(SESSION_FILE):
            os.remove(SESSION_FILE)
    except Exception:
        pass


def _remaining_session_label() -> str:
    sess = _load_valid_session()
    if not sess:
        return "Sesión no iniciada"
    rem = max(0, int(float(sess.get("expires_at", 0)) - time.time()))
    hours = rem // 3600
    mins = (rem % 3600) // 60
    return f"Sesión abierta ({hours} h {mins} min restantes)"


PIAR_INTERVENTIONS = {
    "olvido_dividir_entre_2": "Calcula base × altura como rectángulo completo. Sugerencia PIAR: superponer dos triángulos iguales en el simulador para visualizar que el área es exactamente la mitad.",
    "signo_invertido": "Invierte el signo en operaciones con negativos. Sugerencia PIAR: usar la recta numérica paso a paso marcando primero el punto de partida y luego el sentido de desplazamiento.",
    "escala_lineal_en_area": "Multiplica el área por k en lugar de k². Sugerencia PIAR: activar k = 2× en Homotecias y contar cuántas copias del rectángulo original caben adentro.",
    "falta_multiplicar_100": "Obtiene la razón decimal correcta pero omite expresar en porcentaje. Sugerencia PIAR: asociar cada centésima con 1% usando el cuaderno de apuntes.",
    "confusion_radio_diametro": "Confunde radio (r) con diámetro (D = 2r). Sugerencia PIAR: señalar en el simulador que el radio va del centro al borde y el diámetro cruza de borde a borde.",
    "revision_conceptual": "Requiere acompañamiento guiado. Sugerencia PIAR: pedir al estudiante que explique los 3 pasos de apoyo antes de operar.",
}

SCHOOL_MISSIONS = {
    "recta_numerica": "Actividad en el aula: mide temperaturas o niveles respecto al piso 0 (sótano = negativo, pisos altos = positivo) y represéntalos en la recta.",
    "enteros_operaciones": "Actividad en el aula: simula un marcador de juego con puntos a favor (+) y penalizaciones (−) y comprueba la diferencia en el simulador.",
    "fracciones": "Actividad en el aula: divide una hoja rectangular en 4, 6 u 8 partes iguales, colorea una fracción propia o impropia y compárala en pantalla.",
    "plano_cartesiano": "Actividad en el aula: toma la baldosa central del salón como origen (0, 0) y registra las coordenadas (x, y) de 4 pupitres en distintos cuadrantes.",
    "proporcionalidad": "Actividad en el aula: averigua el precio de 1 cuaderno en la tienda escolar y calcula cuánto costarían 3, 5 y 8 cuadernos manteniendo k constante.",
    "transformaciones_2d": "Actividad en el aula: dibuja un triángulo en hoja cuadriculada, refléjalo respecto a una línea vertical y verifica que sus lados no cambian.",
    "rotacion_2d": "Actividad en el aula: gira tu cuaderno 90° y 180° sobre una esquina del pupitre y observa cómo cambian de cuadrante sus esquinas.",
    "homotecia": "Actividad en el aula: compara una hoja carta con una ficha pequeña y calcula cuántas fichas caben dentro de la hoja (efecto k²).",
    "poligono_regular": "Actividad en el aula: busca señales o baldosas poligonales en el colegio, cuenta sus lados (n) y calcula la suma (n − 2) × 180°.",
    "area_compuesta": "Actividad en el aula: mide el largo y ancho de tu mesa y calcula qué área quedaría si recortaras una esquina triangular.",
    "prop_directa_inversa": "Actividad en el aula: cronometra cuánto tarda 1 estudiante en repartir 24 guías frente a 2 o 3 estudiantes (proporcionalidad inversa).",
    "angulo": "Actividad en el aula: mide la abertura de la puerta del salón en tres posiciones (agudo, recto 90° y obtuso) y reprodúcelas en el simulador.",
    "triangulo_anatomia": "Actividad en el aula: recorta un triángulo obtusángulo en papel y traza con escuadra su altura exterior perpendicular a la prolongación de la base.",
    "triangulo_cierre": "Actividad en el aula: toma tres lápices o tiras de papel de distintas medidas y comprueba físicamente cuándo a + b > c permite cerrar un triángulo.",
    "rampa_accesible": "Actividad en el colegio: mide la altura (h) y el largo horizontal (L) de una rampa o escalón de la institución, ingrésalos en el simulador y verifica si cumple la norma NTC 4143 (≤ 8%).",
    "braille_patrones": "Actividad en el aula: construye una celda táctil 3×2 con botones o tapas y representa las iniciales de tu nombre en código Braille.",
}


def _load_pedagogy_data() -> dict:
    try:
        mod = importlib.import_module("pedagogy_dba")
        pillars = getattr(mod, "PEDAGOGICAL_PILLARS", [])
        dba_map = getattr(mod, "DBA_BY_GRADE", {})
        if pillars or dba_map:
            return {"pillars": pillars, "dba_by_grade": dba_map}
    except Exception:
        pass

    return {
        "pillars": [
            {
                "title": "Registros de Representación Semiótica (Raymond Duval)",
                "desc": "Coordina simultáneamente el registro figural, numérico y algebraico para evitar que el estudiante confunda el dibujo con el concepto.",
            },
            {
                "title": "Niveles de Van Hiele y Enfoque CPA",
                "desc": "Avanza desde la visualización y manipulación concreta hacia el análisis de invariantes geométricos antes de aplicar fórmulas.",
            },
            {
                "title": "Diseño Universal para el Aprendizaje (DUA) y PIAR",
                "desc": "Ofrece múltiples formas de representación (visual, textual, auditiva en español) y apoyo progresivo en 3 niveles.",
            },
            {
                "title": "Evaluación Formativa",
                "desc": "Traduce patrones de error conceptual en sugerencias concretas de intervención pedagógica para el aula.",
            },
        ],
        "dba_by_grade": {
            "6°": [
                "DBA 1–3: Números enteros, fracciones, decimales, porcentajes y proporcionalidad directa e inversa.",
                "DBA 4–5: Perímetros, áreas de polígonos, circunferencia, círculo, volumen 3D y pendientes accesibles.",
                "DBA 6–7: Ángulos, triángulos, cuadriláteros, polígonos regulares, plano cartesiano y transformaciones.",
                "DBA 8–9: Patrones numéricos, generalización y ecuaciones de primer grado.",
                "DBA 10–11: Frecuencias, media, mediana, moda y rango.",
            ],
            "7°": [
                "DBA 1–3: Operaciones con enteros y racionales, razones, proporciones y variación directa/inversa.",
                "DBA 4–6: Plano cartesiano, traslación, reflexión, rotación, homotecias, polígonos y áreas compuestas.",
            ],
            "8°": [
                "DBA 3–5: Expresiones algebraicas, polinomios y función lineal.",
                "DBA 6–7: Teorema de Pitágoras en contextos geométricos.",
            ],
            "9°": [
                "DBA 2–4: Sistemas lineales 2×2 y función cuadrática.",
                "DBA 5–6: Criterios de semejanza y congruencia.",
            ],
            "10°": [
                "DBA 4–6: Razones trigonométricas en el triángulo y círculo unitario.",
            ],
            "11°": [
                "DBA 3–5: Variación instantánea, derivadas, optimización y área bajo la curva.",
            ],
        },
    }


def _topic_number_badge(mod: dict, sequential_idx: int) -> str:
    if mod.get("code"):
        return str(mod["code"])
    return f"{sequential_idx:02d}"


def _build_scaffolding_levels(challenge: dict) -> list[tuple[str, str]]:
    prompt = challenge.get("prompt", "")
    unit = challenge.get("unit", "")
    hint3 = challenge.get("hint", "Observa los valores en el simulador.")
    sim_p = challenge.get("sim_params") or {}

    lvl1 = (
        f"Identifica qué magnitud te piden calcular{f' (en {unit})' if unit else ''} "
        f"y extrae los datos numéricos del enunciado: «{prompt}»."
    )
    if sim_p:
        params_txt = ", ".join(f"{k} = {v}" for k, v in sim_p.items())
        lvl2 = f"Ajusta el simulador con los valores del problema ({params_txt}) y revisa la lectura en pantalla."
    else:
        lvl2 = "Mueve los controles del simulador superior hasta reproducir la situación del problema."
    lvl3 = hint3
    return [
        ("Paso 1 · Comprensión del enunciado", lvl1),
        ("Paso 2 · Comprobación gráfica", lvl2),
        ("Paso 3 · Procedimiento", lvl3),
    ]


def _build_conceptual_choices(challenge: dict) -> list[tuple[str, float]]:
    ans = float(challenge.get("answer", 0))
    unit = challenge.get("unit", "")
    suffix = f" {unit}" if unit else ""

    if ans == 0:
        d1, d2 = 1.0, -1.0
    elif float(ans).is_integer():
        d1 = -ans if ans != 0 else 2.0
        d2 = ans * 2 if abs(ans) <= 25 else ans + 4
        if d1 == ans:
            d1 = ans + 3
        if d2 == ans or d2 == d1:
            d2 = ans - 2
    else:
        d1 = round(ans + 0.5, 2)
        d2 = round(ans * 2, 2)

    raw_opts = [
        (f"{ans:g}{suffix}", ans),
        (f"{d1:g}{suffix}", d1),
        (f"{d2:g}{suffix}", d2),
    ]
    random.Random(str(challenge.get("prompt", ""))).shuffle(raw_opts)
    return raw_opts


def _build_error_detective_case(mod_id: str, challenge: dict) -> dict:
    ans = float(challenge.get("answer", 0))
    unit = challenge.get("unit", "")
    prompt = challenge.get("prompt", "")

    if ("tri" in mod_id or "t23" in mod_id or "area" in mod_id) and ans > 0:
        wrong_val = ans * 2
        claim = f"En el problema «{prompt}», un estudiante escribió como resultado {wrong_val:g} {unit}."
        options = [
            "Multiplicó base × altura (rectángulo completo) y olvidó dividir entre 2.",
            "Sumó los lados en lugar de multiplicarlos.",
            "Confundió el perímetro con el área.",
        ]
        correct = 0
        exp = f"Correcto: {wrong_val:g} ÷ 2 = {ans:g} {unit}. El triángulo equivale a la mitad del rectángulo."
    elif ("recta" in mod_id or "t01" in mod_id or "t03" in mod_id or "g7_base_02" in mod_id) and ans != 0:
        wrong_val = -ans
        claim = f"En el problema «{prompt}», un estudiante obtuvo {wrong_val:g} {unit}."
        options = [
            "Calculó bien la distancia, pero invirtió el signo en el desplazamiento.",
            "Sumó 10 unidades adicionales al resultado.",
            "Dividió entre 2 por error.",
        ]
        correct = 0
        exp = f"Correcto: el sentido adecuado en la recta lleva a {ans:g} {unit}, no a {wrong_val:g}."
    elif ("t21" in mod_id or "g7_app_07" in mod_id) and ans > 0:
        wrong_val = round(ans / 2.0, 2)
        claim = f"En el problema «{prompt}», un estudiante respondió {wrong_val:g} {unit}."
        options = [
            "Multiplicó el área por k en lugar de k² (omitió el crecimiento en ambas dimensiones).",
            "Restó el factor de escala en vez de multiplicar.",
            "Calculó el perímetro en lugar del área.",
        ]
        correct = 0
        exp = f"Correcto: al ampliar en dos dimensiones, el área crece por k², dando {ans:g} {unit}."
    else:
        wrong_val = round(ans + 2, 2)
        claim = f"En el problema «{prompt}», un estudiante escribió {wrong_val:g} {unit}."
        options = [
            f"No verificó los datos con la figura; el resultado exacto es {ans:g} {unit}.",
            "Cambió las unidades de medida sin necesidad.",
            "Multiplicó el resultado por cero.",
        ]
        correct = 0
        exp = f"Correcto: al verificar paso a paso en el simulador se obtiene {ans:g} {unit}."

    return {"claim": claim, "options": options, "correct": correct, "exp": exp}


def main(page: ft.Page):
    page.title = f"GeoMath Tech {APP_VERSION} · Inicio de Sesión"
    page.padding = 0

    try:
        if hasattr(page, "window") and page.window is not None:
            page.window.width = 430
            page.window.height = 860
            page.window.min_width = 360
            page.window.min_height = 640
            if os.path.exists(LOGO_PATH):
                page.window.icon = LOGO_PATH
    except Exception:
        pass

    saved_session = _load_valid_session()
    if saved_session:
        user = get_or_create_user(
            saved_session["username"],
            role=saved_session.get("role", "student"),
            grade=saved_session.get("grade", "6°"),
            class_code=saved_session.get("class_code", ""),
        )
        initial_view = "teacher" if user.get("role") == "teacher" else "grade"
    else:
        user = get_active_user()
        initial_view = "login"

    pedagogy_info = _load_pedagogy_data()

    app_state = {
        "view": initial_view,          # login | grade | lesson | inclusion_dua | fundamentos | quick_test | teacher | pedagogy | account
        "grade": user.get("grade", "6°") if user.get("grade") in GRADES_LIST else "6°",
        "current_module": None,
        "return_view": "grade",
        "ex_index": 0,
        "dynamic_mode": False,
        "current_challenge": None,
        "workshop_tab": "practice",    # practice | detective
        "scaffold_level": 0,           # 0, 1, 2, 3
        "show_notebook": False,
        "show_keypad": True,
        "choice_mode": False,
        "metacog_done": {},
        "teacher_students": [],
        "teacher_loaded": False,
        "menu_open": False,
    }

    def _a11y() -> dict:
        return normalize_a11y(user.get("a11y_prefs"))

    def _notify(msg: str):
        sb = ft.SnackBar(content=ft.Text(msg, color="#FFFFFF"), bgcolor=NAVY)
        try:
            page.overlay.append(sb)
            sb.open = True
            page.update()
        except Exception:
            pass

    def _toggle_menu(_=None):
        app_state["menu_open"] = not app_state["menu_open"]
        render_app()

    def _go_to(view_name: str):
        stop_speaking()
        app_state["menu_open"] = False
        app_state["view"] = view_name
        render_app()

    def _logout(_=None):
        stop_speaking()
        _clear_session()
        app_state["menu_open"] = False
        app_state["teacher_loaded"] = False
        app_state["view"] = "login"
        render_app()

    def _open_module(mod: dict, return_view: str = "grade"):
        stop_speaking()
        clean_mod = dict(mod)
        clean_mod["title"] = _clean_topic_title(clean_mod.get("title", ""))
        app_state["menu_open"] = False
        app_state["current_module"] = clean_mod
        app_state["return_view"] = return_view
        app_state["ex_index"] = 0
        app_state["dynamic_mode"] = False
        app_state["workshop_tab"] = "practice"
        app_state["scaffold_level"] = 0
        app_state["current_challenge"] = gen_challenge(clean_mod["id"], 0, force_dynamic=False)
        app_state["view"] = "lesson"
        render_app()

    # ----------------------------------------------------------------------
    # PANTALLA CLÁSICA DE INICIO DE SESIÓN (CON assets/logo.jpg)
    # ----------------------------------------------------------------------
    def _build_login_screen() -> ft.Container:
        nonlocal user
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)

        selected_role = {"val": user.get("role", "student") if user.get("role") in ("student", "teacher") else "student"}
        selected_grade = {"val": app_state["grade"]}
        show_gmt_restore = {"val": False}

        prefill_name = "" if user.get("username", "") == "estudiante" else user.get("username", "")
        name_input = _classic_input(
            tokens,
            cfg,
            label="Usuario o nombre completo",
            value=prefill_name,
            hint_text="Ej. Camila Rojas",
        )
        class_input = _classic_input(
            tokens,
            cfg,
            label="Código de clase (opcional)",
            value=user.get("class_code", ""),
            hint_text="Ej. CLS-601",
        )
        gmt_input = _classic_input(
            tokens,
            cfg,
            label="Código portátil GMT-",
            multiline=True,
            min_lines=2,
            max_lines=3,
        )
        error_banner = ft.Text("", size=scaled(12, cfg), color=CRIMSON, visible=False)

        role_row = ft.Row(spacing=8)
        grade_row = ft.Row(wrap=True, spacing=6, run_spacing=6)

        def _refresh_login_chips():
            role_row.controls.clear()
            for r_key, r_lbl in [("student", "Estudiante"), ("teacher", "Docente")]:
                act = selected_role["val"] == r_key
                role_row.controls.append(
                    ft.Container(
                        content=ft.Text(
                            r_lbl,
                            size=scaled(13, cfg),
                            weight=ft.FontWeight.W_600,
                            color=tokens["accent_fg"] if act else tokens["text_primary"],
                            text_align=ft.TextAlign.CENTER,
                        ),
                        padding=pad_sym(horizontal=12, vertical=9),
                        border_radius=6,
                        bgcolor=tokens["accent"] if act else tokens["bg_card_alt"],
                        border=border_all(1.5 if act else 1, tokens["accent"] if act else tokens["border"]),
                        expand=True,
                        on_click=lambda _, rk=r_key: _set_role(rk),
                    )
                )

            grade_row.controls.clear()
            for gr in GRADES_LIST:
                act = selected_grade["val"] == gr
                grade_row.controls.append(
                    ft.Container(
                        content=ft.Text(
                            gr,
                            size=scaled(12.5, cfg),
                            weight=ft.FontWeight.W_600,
                            color=tokens["accent_fg"] if act else tokens["text_primary"],
                        ),
                        padding=pad_sym(horizontal=12, vertical=7),
                        border_radius=6,
                        bgcolor=tokens["accent"] if act else tokens["bg_card_alt"],
                        border=border_all(1.5 if act else 1, tokens["accent"] if act else tokens["border"]),
                        on_click=lambda _, g_target=gr: _set_grade(g_target),
                    )
                )

        def _set_role(rk: str):
            selected_role["val"] = rk
            _refresh_login_chips()
            page.update()

        def _set_grade(gr: str):
            selected_grade["val"] = gr
            _refresh_login_chips()
            page.update()

        _refresh_login_chips()

        def _submit_login(_=None):
            nonlocal user
            raw_name = (name_input.value or "").strip()
            if not raw_name:
                error_banner.value = "Por favor, escribe tu nombre o usuario para ingresar."
                error_banner.visible = True
                page.update()
                return

            clean_code = (class_input.value or "").strip().upper()
            rec = get_or_create_user(
                raw_name,
                role=selected_role["val"],
                grade=selected_grade["val"],
                class_code=clean_code,
            )
            rec["role"] = selected_role["val"]
            rec["grade"] = selected_grade["val"]
            rec["class_code"] = clean_code
            user = save_user_profile(rec, background_sync=True)

            _save_session(
                username=user["username"],
                role=selected_role["val"],
                grade=selected_grade["val"],
                class_code=clean_code,
            )

            app_state["grade"] = selected_grade["val"]
            app_state["teacher_loaded"] = False
            app_state["view"] = "teacher" if selected_role["val"] == "teacher" else "grade"
            render_app()

        name_input.on_submit = _submit_login

        gmt_panel = ft.Container(
            visible=False,
            padding=10,
            border_radius=6,
            bgcolor=tokens["bg_card_alt"],
            border=border_all(1, tokens["border"]),
            content=ft.Column(
                [
                    gmt_input,
                    _classic_secondary_btn(
                        "Restaurar avance GMT- e ingresar",
                        on_click=lambda _: _restore_gmt_and_login(),
                        tokens=tokens,
                        cfg=cfg,
                    ),
                ],
                spacing=8,
                tight=True,
            ),
        )

        def _toggle_gmt(_):
            show_gmt_restore["val"] = not show_gmt_restore["val"]
            gmt_panel.visible = show_gmt_restore["val"]
            page.update()

        def _restore_gmt_and_login():
            nonlocal user
            restored = import_portable_code(gmt_input.value or "")
            if not restored:
                error_banner.value = "El código GMT- ingresado no es válido."
                error_banner.visible = True
                page.update()
                return
            user = restored
            g_rest = user.get("grade", "6°") if user.get("grade") in GRADES_LIST else "6°"
            r_rest = user.get("role", "student")
            _save_session(user["username"], r_rest, g_rest, user.get("class_code", ""))
            app_state["grade"] = g_rest
            app_state["view"] = "teacher" if r_rest == "teacher" else "grade"
            render_app()

        login_header = ft.Container(
            bgcolor=NAVY,
            padding=pad_sym(horizontal=16, vertical=16),
            border=border_only(bottom=ft.BorderSide(3, GOLD)),
            content=ft.Column(
                [
                    _logo_widget(size=72, radius=12),
                    ft.Text(
                        "GeoMath Tech",
                        size=scaled(20, cfg),
                        weight=ft.FontWeight.W_700,
                        color="#FFFFFF",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Text(
                        f"Geometría y Matemáticas · Versión {APP_VERSION}",
                        size=scaled(12, cfg),
                        color="#E2E8F0",
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
                spacing=6,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                tight=True,
            ),
        )

        login_form = ft.Container(
            padding=pad_sym(horizontal=16, vertical=16),
            bgcolor=tokens["bg_card"],
            content=ft.Column(
                [
                    ft.Text(
                        "Inicio de sesión",
                        size=scaled(16, cfg),
                        weight=ft.FontWeight.W_700,
                        color=tokens["text_primary"],
                    ),
                    ft.Text("Perfil de acceso", size=scaled(12.5, cfg), weight=ft.FontWeight.W_600, color=tokens["text_secondary"]),
                    role_row,
                    name_input,
                    class_input,
                    ft.Text("Grado escolar", size=scaled(12.5, cfg), weight=ft.FontWeight.W_600, color=tokens["text_secondary"]),
                    grade_row,
                    error_banner,
                    _classic_primary_btn(
                        "Ingresar",
                        on_click=_submit_login,
                        tokens=tokens,
                        cfg=cfg,
                    ),
                    ft.Text(
                        "La sesión permanecerá abierta durante 24 horas en este equipo.",
                        size=scaled(11.5, cfg),
                        color=tokens["text_muted"],
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Divider(color=tokens["border_subtle"], height=8),
                    ft.Container(
                        content=ft.Text(
                            "Ingresar con código portátil GMT-",
                            size=scaled(12, cfg),
                            color=tokens["accent"],
                            weight=ft.FontWeight.W_600,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        padding=pad_sym(vertical=2),
                        alignment=align_center(),
                        on_click=_toggle_gmt,
                    ),
                    gmt_panel,
                ],
                spacing=10,
                tight=True,
            ),
        )

        login_box = ft.Container(
            border_radius=10,
            bgcolor=tokens["bg_card"],
            border=border_all(1, tokens["border"]),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Column(
                [login_header, login_form],
                spacing=0,
                tight=True,
            ),
        )

        return ft.Container(
            width=MOBILE_MAX_WIDTH,
            bgcolor=tokens["bg_main"],
            border=border_all(1, tokens["border"]),
            expand=True,
            padding=pad_sym(horizontal=16, vertical=16),
            content=ft.ListView(
                expand=True,
                controls=[
                    ft.Container(height=6),
                    login_box,
                ],
            ),
        )

    # ----------------------------------------------------------------------
    # VISTA 1: CATÁLOGO DE TEMAS POR GRADO (SIN ETAPAS NI PREFIJOS)
    # ----------------------------------------------------------------------
    def _build_grade_view() -> ft.Column:
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)
        g = app_state["grade"]
        route = GRADE_ROUTES.get(g, GRADE_ROUTES["6°"])
        topics = _fetch_modules_for_grade(g)
        completed_mods = set(user.get("completed_modules", []))
        completed_ex = user.get("completed_exercises", {})

        grade_chips = []
        for gr in GRADES_LIST:
            is_sel = gr == g
            grade_chips.append(
                ft.Container(
                    content=ft.Text(
                        gr,
                        size=scaled(12.5, cfg),
                        weight=ft.FontWeight.W_600,
                        color=tokens["accent_fg"] if is_sel else tokens["text_primary"],
                    ),
                    padding=pad_sym(horizontal=12, vertical=7),
                    border_radius=6,
                    bgcolor=tokens["accent"] if is_sel else tokens["bg_card"],
                    border=border_all(1.5 if is_sel else 1, tokens["accent"] if is_sel else tokens["border"]),
                    on_click=lambda _, target=gr: _select_grade(target),
                )
            )

        def _select_grade(target_grade: str):
            nonlocal user
            app_state["grade"] = target_grade
            user["grade"] = target_grade
            user = save_user_profile(user, background_sync=True)
            _save_session(user["username"], user.get("role", "student"), target_grade, user.get("class_code", ""))
            render_app()

        class_input = _classic_input(
            tokens,
            cfg,
            value=user.get("class_code", ""),
            hint_text="Código de clase (opcional)",
            expand=True,
        )

        def _on_link_class(_):
            nonlocal user
            code = (class_input.value or "").strip().upper()
            user = link_student_to_class(user["username"], code)
            _save_session(user["username"], user.get("role", "student"), app_state["grade"], code)
            _notify(f"Enlazado a la clase {code}" if code else "Modo individual activo.")
            render_app()

        def _make_topic_card(mod: dict, idx_num: int) -> ft.Container:
            mod_id = mod["id"]
            ex_list = get_module_exercises(mod_id)
            done_count = len(completed_ex.get(mod_id, []))
            total_ex = len(ex_list)
            is_done = mod_id in completed_mods or (total_ex > 0 and done_count >= total_ex)

            status_txt = (
                "Completado"
                if is_done
                else (f"{done_count} de {total_ex} ejercicios" if done_count else f"{total_ex} ejercicios")
            )
            status_col = tokens["success"] if is_done else tokens["text_muted"]

            badge_square = ft.Container(
                content=ft.Text(
                    _topic_number_badge(mod, idx_num),
                    size=scaled(12, cfg),
                    weight=ft.FontWeight.W_700,
                    color="#FFFFFF" if is_done else tokens["accent"],
                ),
                width=36,
                height=36,
                border_radius=6,
                alignment=align_center(),
                bgcolor=tokens["success"] if is_done else tokens["bg_card_alt"],
                border=border_all(1, tokens["success"] if is_done else tokens["border"]),
            )

            chev = resolve_icon("CHEVRON_RIGHT")
            row_items = [
                badge_square,
                ft.Column(
                    [
                        ft.Text(
                            _clean_topic_title(mod["title"]),
                            size=scaled(13.5, cfg),
                            weight=ft.FontWeight.W_600,
                            color=tokens["text_primary"],
                        ),
                        ft.Text(
                            f"{mod.get('dba', 'Estándar DBA')} · {status_txt}",
                            size=scaled(11.5, cfg),
                            color=status_col,
                        ),
                    ],
                    spacing=2,
                    expand=True,
                ),
            ]
            if chev:
                row_items.append(ft.Icon(chev, color=tokens["text_muted"], size=scaled(18, cfg)))

            return ft.Container(
                content=ft.Row(row_items, spacing=10, vertical_alignment=ft.CrossAxisAlignment.CENTER),
                padding=tokens["card_padding"],
                border_radius=8,
                bgcolor=tokens["bg_card"],
                border=border_all(tokens["border_width"], tokens["success"] if is_done else tokens["border"]),
                on_click=lambda _, m=mod: _open_module(m, return_view="grade"),
            )

        sections: list[ft.Control] = [
            ft.Row(
                [
                    ft.Text(
                        "Grado escolar",
                        size=scaled(13.5, cfg),
                        weight=ft.FontWeight.W_700,
                        color=tokens["text_primary"],
                        expand=True,
                    ),
                    ft.Container(
                        content=ft.Text(
                            "Saberes previos",
                            size=scaled(12.5, cfg),
                            color=tokens["accent"],
                            weight=ft.FontWeight.W_600,
                        ),
                        on_click=lambda _: _go_to("quick_test"),
                    ),
                ]
            ),
            ft.Row(grade_chips, wrap=True, spacing=6, run_spacing=6),
            ft.Row(
                [
                    class_input,
                    _classic_secondary_btn("Enlazar", on_click=_on_link_class, tokens=tokens, cfg=cfg),
                ],
                spacing=8,
            ),
            ft.Divider(color=tokens["border"], height=12),
            ft.Text(
                route.get("title", f"Matemáticas y Geometría · Grado {g}"),
                size=scaled(17.5, cfg),
                weight=ft.FontWeight.W_700,
                color=tokens["text_primary"],
            ),
            ft.Text(
                route.get("purpose", ""),
                size=scaled(13, cfg),
                color=tokens["text_secondary"],
                style=ft.TextStyle(height=tokens["line_height"]),
            ),
            _classic_card(
                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(
                                    "Inclusión y Apoyo DUA",
                                    size=scaled(13.5, cfg),
                                    weight=ft.FontWeight.W_700,
                                    color=tokens["text_primary"],
                                ),
                                ft.Text(
                                    "Ajusta tamaño de texto, contraste, lectura en español o actividades de accesibilidad.",
                                    size=scaled(12, cfg),
                                    color=tokens["text_secondary"],
                                ),
                            ],
                            spacing=3,
                            expand=True,
                        ),
                        _classic_secondary_btn(
                            "Configurar",
                            on_click=lambda _: _go_to("inclusion_dua"),
                            tokens=tokens,
                            cfg=cfg,
                        ),
                    ],
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                tokens=tokens,
            ),
            ft.Row(
                [
                    ft.Text(
                        f"Temas del programa ({len(topics)})",
                        size=scaled(14.5, cfg),
                        weight=ft.FontWeight.W_700,
                        color=tokens["text_primary"],
                        expand=True,
                    ),
                    ft.Text(
                        "DBA MEN",
                        size=scaled(12, cfg),
                        weight=ft.FontWeight.W_600,
                        color=tokens["text_muted"],
                    ),
                ],
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            *[_make_topic_card(m, i + 1) for i, m in enumerate(topics)],
        ]

        return ft.Column(sections, spacing=tokens["section_gap"])

    # ----------------------------------------------------------------------
    # VISTA 2: GUÍA INTERACTIVA (LECTURA + SIMULADOR + EJERCICIOS + ANÁLISIS)
    # ----------------------------------------------------------------------
    def _build_lesson_view() -> ft.Column:
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)
        mod = app_state["current_module"]
        if not mod:
            return _build_grade_view()

        mod_id = mod["id"]
        clean_title = _clean_topic_title(mod.get("title", ""))
        sim_type = mod.get("sim_type", "recta_numerica")
        sim_widget = build_simulator(sim_type, mod.get("sim_params"), a11y=cfg)

        raw_steps = mod.get("steps") or mod.get("sections") or mod.get("blocks") or []
        if isinstance(raw_steps, str):
            raw_steps = [{"title": "Explicación", "text": raw_steps}]

        speak_ic = resolve_icon("VOLUME_UP")
        stop_ic = resolve_icon("STOP_CIRCLE") or resolve_icon("VOLUME_OFF")

        editorial_blocks: list[ft.Control] = []
        for s_idx, step in enumerate(raw_steps):
            if not isinstance(step, dict):
                continue
            s_title = step.get("title", "")
            s_text = step.get("text") or step.get("body") or step.get("content") or ""
            step_btn = ft.IconButton(
                icon=speak_ic,
                icon_color=tokens["accent"],
                icon_size=scaled(18, cfg),
                tooltip="Escuchar o silenciar lectura en español",
            )

            def _make_step_speaker(btn_ctrl: ft.IconButton, txt: str, sid: str):
                def _on_state(playing: bool):
                    btn_ctrl.icon = (stop_ic if stop_ic else speak_ic) if playing else speak_ic
                    btn_ctrl.icon_color = CRIMSON if playing else tokens["accent"]
                    try:
                        btn_ctrl.update()
                    except Exception:
                        pass

                def _click(_):
                    toggle_speak_es(txt, source_id=sid, on_state_change=_on_state)

                return _click

            step_btn.on_click = _make_step_speaker(step_btn, f"{s_title}. {s_text}", f"step_{mod_id}_{s_idx}")

            step_controls: list[ft.Control] = [
                ft.Row(
                    [
                        ft.Text(
                            s_title,
                            size=scaled(14, cfg),
                            weight=ft.FontWeight.W_700,
                            color=tokens["text_primary"],
                            expand=True,
                        ),
                        step_btn,
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                ft.Text(
                    s_text,
                    size=scaled(13, cfg),
                    color=tokens["text_secondary"],
                    style=ft.TextStyle(height=tokens["line_height"]),
                ),
            ]

            trig = step.get("trigger")
            if isinstance(trig, dict):
                step_controls.append(
                    ft.Container(
                        content=ft.Text(
                            trig.get("label", "Mostrar este ejemplo en la figura"),
                            size=scaled(12.5, cfg),
                            weight=ft.FontWeight.W_600,
                            color=tokens["accent"],
                        ),
                        padding=pad_sym(vertical=4),
                        on_click=lambda _, p=trig.get("params", {}): sim_widget.set_params(p),
                    )
                )

            editorial_blocks.append(ft.Column(step_controls, spacing=4, tight=True))
            editorial_blocks.append(ft.Divider(color=tokens["border_subtle"], height=10))

        if editorial_blocks and isinstance(editorial_blocks[-1], ft.Divider):
            editorial_blocks.pop()

        ex_bank = get_module_exercises(mod_id)
        total_ex = len(ex_bank)
        cur_idx = app_state["ex_index"]
        challenge = app_state["current_challenge"] or gen_challenge(mod_id, cur_idx)
        done_list = user.get("completed_exercises", {}).get(mod_id, [])
        all_done = total_ex > 0 and len(done_list) >= total_ex

        ex_pills = []
        for idx in range(total_ex):
            is_cur = idx == cur_idx and not app_state["dynamic_mode"]
            is_ok = idx in done_list
            ex_pills.append(
                ft.Container(
                    content=ft.Text(
                        f"{idx + 1}",
                        size=scaled(12, cfg),
                        weight=ft.FontWeight.W_600,
                        color="#FFFFFF" if (is_cur or is_ok) else tokens["text_primary"],
                    ),
                    width=34,
                    height=34,
                    border_radius=6,
                    alignment=align_center(),
                    bgcolor=tokens["accent"] if is_cur else (tokens["success"] if is_ok else tokens["bg_card_alt"]),
                    border=border_all(1, tokens["accent"] if is_cur else (tokens["success"] if is_ok else tokens["border"])),
                    on_click=lambda _, i=idx: _select_exercise(i),
                )
            )

        def _select_exercise(idx: int):
            app_state["ex_index"] = idx
            app_state["dynamic_mode"] = False
            app_state["scaffold_level"] = 0
            ch = gen_challenge(mod_id, idx, force_dynamic=False)
            app_state["current_challenge"] = ch
            if isinstance(ch.get("sim_params"), dict):
                sim_widget.set_params(ch["sim_params"])
            render_app()

        def _new_variant(_):
            app_state["dynamic_mode"] = True
            app_state["scaffold_level"] = 0
            ch = gen_challenge(mod_id, cur_idx, force_dynamic=True)
            app_state["current_challenge"] = ch
            if isinstance(ch.get("sim_params"), dict):
                sim_widget.set_params(ch["sim_params"])
            render_app()

        ans_field = _classic_input(
            tokens,
            cfg,
            hint_text=f"Respuesta ({challenge.get('unit', 'valor numérico')})",
        )
        feedback_box = ft.Container(visible=False)

        def _evaluate_numeric_value(user_val: float):
            nonlocal user
            expected = float(challenge.get("answer", 0))
            tol = max(0.08, abs(expected) * 0.02)
            is_correct = abs(user_val - expected) <= tol

            if is_correct:
                user = record_exercise_progress(
                    user["username"],
                    mod_id,
                    cur_idx,
                    is_correct=True,
                    total_in_module=total_ex,
                )
                feedback_box.visible = True
                feedback_box.content = _classic_notice(
                    "Respuesta correcta",
                    f"El valor {expected:g} {challenge.get('unit', '')} corresponde al resultado esperado. "
                    "Puedes continuar con el siguiente ejercicio o practicar con otro ejemplo.",
                    tokens=tokens,
                    cfg=cfg,
                    accent=tokens["success"],
                    bg_color=tokens["success_bg"],
                )
            else:
                msg_err, err_tag = diagnose_error(mod_id, user_val, expected, challenge)
                user = record_exercise_progress(
                    user["username"],
                    mod_id,
                    cur_idx,
                    is_correct=False,
                    total_in_module=total_ex,
                    error_tag=err_tag,
                )
                feedback_box.visible = True
                feedback_box.content = _classic_notice(
                    "Revisión del procedimiento",
                    msg_err,
                    tokens=tokens,
                    cfg=cfg,
                    accent=tokens["warn"],
                    bg_color=tokens["warn_bg"],
                )
            page.update()

        def _check_answer(_=None):
            raw = (ans_field.value or "").strip().replace(",", ".")
            if not raw:
                feedback_box.visible = True
                feedback_box.content = _classic_notice(
                    "Campo vacío",
                    "Ingresa un valor numérico antes de verificar la respuesta.",
                    tokens=tokens,
                    cfg=cfg,
                    accent=tokens["warn"],
                    bg_color=tokens["warn_bg"],
                )
                page.update()
                return

            try:
                user_val = float(raw)
            except ValueError:
                feedback_box.visible = True
                feedback_box.content = _classic_notice(
                    "Formato numérico requerido",
                    "Escribe un número entero o decimal (por ejemplo: 12 o 3.5).",
                    tokens=tokens,
                    cfg=cfg,
                    accent=tokens["warn"],
                    bg_color=tokens["warn_bg"],
                )
                page.update()
                return

            _evaluate_numeric_value(user_val)

        ans_field.on_submit = _check_answer

        def _append_key(token_k: str):
            def _tap(_):
                cur_txt = ans_field.value or ""
                if token_k == "DEL":
                    ans_field.value = cur_txt[:-1]
                elif token_k == "CLR":
                    ans_field.value = ""
                elif token_k == "−":
                    ans_field.value = cur_txt[1:] if cur_txt.startswith("-") else f"-{cur_txt}"
                else:
                    ans_field.value = f"{cur_txt}{token_k}"
                page.update()
            return _tap

        keypad_rows = [
            ["7", "8", "9", "−", "DEL"],
            ["4", "5", "6", ".", "CLR"],
            ["1", "2", "3", "0", "OK"],
        ]
        keypad_controls = []
        for r_keys in keypad_rows:
            row_btns = []
            for k_lbl in r_keys:
                is_ok_k = k_lbl == "OK"
                is_spec = k_lbl in ("−", ".", "DEL", "CLR")
                row_btns.append(
                    ft.Container(
                        content=ft.Text(
                            k_lbl,
                            size=scaled(13, cfg),
                            weight=ft.FontWeight.W_600,
                            color="#FFFFFF" if is_ok_k else tokens["text_primary"],
                            text_align=ft.TextAlign.CENTER,
                        ),
                        padding=pad_sym(vertical=8),
                        border_radius=6,
                        bgcolor=tokens["accent"] if is_ok_k else (tokens["bg_card_alt"] if is_spec else tokens["bg_card"]),
                        border=border_all(1, tokens["accent"] if is_ok_k else tokens["border"]),
                        expand=True,
                        on_click=_check_answer if is_ok_k else _append_key(k_lbl),
                    )
                )
            keypad_controls.append(ft.Row(row_btns, spacing=6))

        keypad_box = ft.Container(
            visible=bool(app_state["show_keypad"]) and not bool(app_state["choice_mode"]),
            content=ft.Column(keypad_controls, spacing=6, tight=True),
        )

        choice_cards = []
        for opt_lbl, opt_val in _build_conceptual_choices(challenge):
            choice_cards.append(
                _classic_secondary_btn(
                    opt_lbl,
                    on_click=lambda _, v=opt_val: _evaluate_numeric_value(v),
                    tokens=tokens,
                    cfg=cfg,
                    expand=True,
                )
            )
        choice_box = ft.Container(
            visible=bool(app_state["choice_mode"]),
            content=ft.Column(
                [
                    ft.Text("Selecciona la respuesta correcta:", size=scaled(12.5, cfg), color=tokens["text_secondary"]),
                    ft.Row(choice_cards, spacing=8),
                ],
                spacing=6,
            ),
        )

        scaff_levels = _build_scaffolding_levels(challenge)
        scaff_box = ft.Container(visible=app_state["scaffold_level"] > 0)
        if app_state["scaffold_level"] > 0:
            lvl_idx = min(2, app_state["scaffold_level"] - 1)
            s_lbl, s_body = scaff_levels[lvl_idx]
            scaff_box.content = _classic_notice(
                s_lbl,
                s_body,
                tokens=tokens,
                cfg=cfg,
            )

        def _set_scaffold(lvl: int):
            app_state["scaffold_level"] = 0 if app_state["scaffold_level"] == lvl else lvl
            render_app()

        notebook_box = ft.Container(
            visible=bool(app_state["show_notebook"]),
            padding=10,
            border_radius=6,
            bgcolor=tokens["bg_card_alt"],
            border=border_all(1, tokens["border"]),
            content=ft.Column(
                [
                    ft.Text("Notas de apoyo paso a paso", size=scaled(12, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                    ft.Text(
                        f"1. Datos en el simulador: {challenge.get('sim_params', 'Ajusta los controles')}\n"
                        f"2. Unidad esperada: {challenge.get('unit') or 'número puro (verifica el signo + o −)'}\n"
                        f"3. Orientación: {challenge.get('hint', '')}",
                        size=scaled(12, cfg),
                        color=tokens["text_secondary"],
                        style=ft.TextStyle(height=tokens["line_height"]),
                    ),
                ],
                spacing=4,
                tight=True,
            ),
        )

        prompt_speak_btn = ft.IconButton(
            icon=speak_ic,
            icon_color=tokens["accent"],
            tooltip="Escuchar o silenciar enunciado",
        )

        def _on_prompt_tts(playing: bool):
            prompt_speak_btn.icon = (stop_ic if stop_ic else speak_ic) if playing else speak_ic
            prompt_speak_btn.icon_color = CRIMSON if playing else tokens["accent"]
            try:
                prompt_speak_btn.update()
            except Exception:
                pass

        prompt_speak_btn.on_click = lambda _: toggle_speak_es(
            challenge.get("prompt", ""),
            source_id=f"prompt_{mod_id}_{cur_idx}",
            on_state_change=_on_prompt_tts,
        )

        is_detective = app_state["workshop_tab"] == "detective"
        det_case = _build_error_detective_case(mod_id, challenge)
        det_feedback = ft.Text("", size=scaled(12.5, cfg), color=tokens["success"])

        def _pick_detective(opt_i: int):
            def _handler(_):
                if opt_i == det_case["correct"]:
                    det_feedback.value = det_case["exp"]
                    det_feedback.color = tokens["success"]
                else:
                    det_feedback.value = f"Vuelve a revisar con el simulador. {det_case['exp']}"
                    det_feedback.color = tokens["warn"]
                page.update()
            return _handler

        workshop_body: list[ft.Control] = [
            ft.Row(
                [
                    ft.Container(
                        content=ft.Text(
                            "Ejercicios prácticos",
                            size=scaled(12.5, cfg),
                            weight=ft.FontWeight.W_600,
                            color=tokens["accent_fg"] if not is_detective else tokens["text_primary"],
                            text_align=ft.TextAlign.CENTER,
                        ),
                        padding=pad_sym(horizontal=10, vertical=8),
                        border_radius=6,
                        bgcolor=tokens["accent"] if not is_detective else tokens["bg_card_alt"],
                        border=border_all(1, tokens["accent"] if not is_detective else tokens["border"]),
                        expand=True,
                        on_click=lambda _: _switch_workshop_tab("practice"),
                    ),
                    ft.Container(
                        content=ft.Text(
                            "Análisis de errores",
                            size=scaled(12.5, cfg),
                            weight=ft.FontWeight.W_600,
                            color=tokens["accent_fg"] if is_detective else tokens["text_primary"],
                            text_align=ft.TextAlign.CENTER,
                        ),
                        padding=pad_sym(horizontal=10, vertical=8),
                        border_radius=6,
                        bgcolor=tokens["accent"] if is_detective else tokens["bg_card_alt"],
                        border=border_all(1, tokens["accent"] if is_detective else tokens["border"]),
                        expand=True,
                        on_click=lambda _: _switch_workshop_tab("detective"),
                    ),
                ],
                spacing=8,
            )
        ]

        def _switch_workshop_tab(tab_name: str):
            app_state["workshop_tab"] = tab_name
            render_app()

        if is_detective:
            workshop_body.extend(
                [
                    ft.Text(
                        "Identificación de errores comunes",
                        size=scaled(14, cfg),
                        weight=ft.FontWeight.W_700,
                        color=tokens["text_primary"],
                    ),
                    ft.Text(
                        det_case["claim"],
                        size=scaled(13, cfg),
                        weight=ft.FontWeight.W_600,
                        color=tokens["text_primary"],
                        style=ft.TextStyle(height=tokens["line_height"]),
                    ),
                    ft.Text("Selecciona la explicación correcta del error:", size=scaled(12.5, cfg), color=tokens["text_secondary"]),
                    *[
                        _classic_secondary_btn(
                            opt_t,
                            on_click=_pick_detective(oi),
                            tokens=tokens,
                            cfg=cfg,
                        )
                        for oi, opt_t in enumerate(det_case["options"])
                    ],
                    det_feedback,
                ]
            )
        else:
            workshop_body.extend(
                [
                    ft.Row(
                        [
                            ft.Text(
                                f"Ejercicio {cur_idx + 1} de {max(1, total_ex)}",
                                size=scaled(13.5, cfg),
                                weight=ft.FontWeight.W_700,
                                color=tokens["text_primary"],
                                expand=True,
                            ),
                            _classic_secondary_btn("Nuevo ejemplo", on_click=_new_variant, tokens=tokens, cfg=cfg),
                        ]
                    ),
                    ft.Row(ex_pills, wrap=True, spacing=6),
                    ft.Row(
                        [
                            ft.Text(
                                challenge.get("prompt", ""),
                                size=scaled(13.5, cfg),
                                weight=ft.FontWeight.W_600,
                                color=tokens["text_primary"],
                                expand=True,
                                style=ft.TextStyle(height=tokens["line_height"]),
                            ),
                            prompt_speak_btn,
                        ]
                    ),
                    ft.Row(
                        [
                            _classic_secondary_btn(
                                "Cuaderno" if not app_state["show_notebook"] else "Ocultar cuaderno",
                                on_click=lambda _: _toggle_workshop_flag("show_notebook"),
                                tokens=tokens,
                                cfg=cfg,
                                expand=True,
                            ),
                            _classic_secondary_btn(
                                "Selección múltiple" if not app_state["choice_mode"] else "Entrada numérica",
                                on_click=lambda _: _toggle_workshop_flag("choice_mode"),
                                tokens=tokens,
                                cfg=cfg,
                                expand=True,
                            ),
                        ],
                        spacing=8,
                    ),
                    notebook_box,
                    choice_box,
                    ft.Container(
                        visible=not bool(app_state["choice_mode"]),
                        content=ft.Column(
                            [
                                ans_field,
                                keypad_box,
                                _classic_primary_btn("Verificar respuesta", on_click=_check_answer, tokens=tokens, cfg=cfg),
                            ],
                            spacing=8,
                            tight=True,
                        ),
                    ),
                    ft.Text("Apoyo paso a paso:", size=scaled(12, cfg), color=tokens["text_secondary"]),
                    ft.Row(
                        [
                            _classic_secondary_btn("1. Comprender", on_click=lambda _: _set_scaffold(1), tokens=tokens, cfg=cfg, expand=True),
                            _classic_secondary_btn("2. Explorar", on_click=lambda _: _set_scaffold(2), tokens=tokens, cfg=cfg, expand=True),
                            _classic_secondary_btn("3. Procedimiento", on_click=lambda _: _set_scaffold(3), tokens=tokens, cfg=cfg, expand=True),
                        ],
                        spacing=6,
                    ),
                    scaff_box,
                    feedback_box,
                ]
            )

        def _toggle_workshop_flag(flag_key: str):
            app_state[flag_key] = not app_state[flag_key]
            render_app()

        metacog_lbl = ft.Text(
            "Actividad de cierre registrada." if app_state["metacog_done"].get(mod_id) else "",
            size=scaled(12, cfg),
            color=tokens["success"],
        )
        metacog_card = _classic_card(
            ft.Column(
                [
                    ft.Text("Síntesis del tema", size=scaled(13.5, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                    ft.Text(
                        "¿Qué conclusión resume lo comprobado en este tema?",
                        size=scaled(12.5, cfg),
                        color=tokens["text_secondary"],
                    ),
                    _classic_secondary_btn(
                        "La representación gráfica y los cálculos mantienen una relación constante.",
                        on_click=lambda _: _complete_metacog(mod_id),
                        tokens=tokens,
                        cfg=cfg,
                    ),
                    metacog_lbl,
                ],
                spacing=8,
            ),
            tokens=tokens,
            border_color=tokens["success"] if all_done else tokens["border"],
        )

        def _complete_metacog(mid: str):
            app_state["metacog_done"][mid] = True
            _notify("Síntesis registrada.")
            render_app()

        mission_txt = SCHOOL_MISSIONS.get(
            sim_type,
            "Actividad en el aula: busca un objeto o situación en el colegio donde se aplique esta relación y compruébala en el simulador.",
        )

        items: list[ft.Control] = [
            ft.Row(
                [
                    _classic_secondary_btn(
                        "Volver",
                        on_click=lambda _: _go_to(app_state["return_view"]),
                        tokens=tokens,
                        cfg=cfg,
                    ),
                    ft.Container(expand=True),
                    ft.Text(
                        mod.get("dba", "Estándar DBA"),
                        size=scaled(12, cfg),
                        weight=ft.FontWeight.W_600,
                        color=tokens["text_secondary"],
                    ),
                ]
            ),
            ft.Text(
                clean_title,
                size=scaled(18, cfg),
                weight=ft.FontWeight.W_700,
                color=tokens["text_primary"],
            ),
            ft.Text(
                mod.get("summary", ""),
                size=scaled(13, cfg),
                color=tokens["text_secondary"],
            ),
        ]

        if mod.get("piar_guide"):
            items.append(
                _classic_notice(
                    "Orientación DUA / PIAR",
                    mod["piar_guide"],
                    tokens=tokens,
                    cfg=cfg,
                )
            )

        if editorial_blocks:
            items.append(_classic_card(ft.Column(editorial_blocks, spacing=8, tight=True), tokens=tokens))

        items.extend(
            [
                ft.Text(
                    "Simulador interactivo",
                    size=scaled(15, cfg),
                    weight=ft.FontWeight.W_700,
                    color=tokens["text_primary"],
                ),
                ft.Container(
                    content=sim_widget,
                    border_radius=8,
                    border=border_all(1, tokens["border"]),
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                ),
                _classic_card(ft.Column(workshop_body, spacing=10, tight=True), tokens=tokens),
                _classic_notice(
                    "Aplicación en el entorno escolar",
                    mission_txt,
                    tokens=tokens,
                    cfg=cfg,
                ),
                metacog_card,
            ]
        )
        return ft.Column(items, spacing=tokens["section_gap"])

    # ----------------------------------------------------------------------
    # VISTA 3: INCLUSIÓN Y APOYO DUA
    # ----------------------------------------------------------------------
    def _build_inclusion_dua_view() -> ft.Column:
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)

        def _toggle_pref(key: str, val):
            nonlocal user
            user = update_a11y_prefs(user["username"], {key: val})
            render_app()

        scale_buttons = []
        for lbl, sc_val in [("100%", 1.0), ("115%", 1.15), ("130%", 1.3)]:
            active = abs(float(cfg["font_scale"]) - sc_val) < 0.02
            scale_buttons.append(
                ft.Container(
                    content=ft.Text(
                        lbl,
                        size=scaled(12.5, cfg),
                        weight=ft.FontWeight.W_600,
                        color=tokens["accent_fg"] if active else tokens["text_primary"],
                        text_align=ft.TextAlign.CENTER,
                    ),
                    padding=pad_sym(horizontal=14, vertical=8),
                    border_radius=6,
                    bgcolor=tokens["accent"] if active else tokens["bg_card_alt"],
                    border=border_all(1, tokens["accent"] if active else tokens["border"]),
                    expand=True,
                    on_click=lambda _, v=sc_val: _toggle_pref("font_scale", v),
                )
            )

        def _a11y_switch_row(title: str, subtitle: str, key: str, default_val: bool = False) -> ft.Row:
            val = bool(cfg.get(key, default_val))
            return ft.Row(
                [
                    ft.Column(
                        [
                            ft.Text(title, size=scaled(13, cfg), weight=ft.FontWeight.W_600, color=tokens["text_primary"]),
                            ft.Text(subtitle, size=scaled(11.5, cfg), color=tokens["text_secondary"]),
                        ],
                        spacing=2,
                        expand=True,
                    ),
                    ft.Switch(
                        value=val,
                        active_color=tokens["accent"],
                        on_change=lambda e, k=key: _toggle_pref(k, e.control.value),
                    ),
                ],
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            )

        dua_voice_btn = _classic_secondary_btn(
            "Probar lectura en voz alta (español)",
            on_click=lambda _: toggle_speak_es(
                f"GeoMath Tech versión {APP_VERSION}. Lectura en español activada para el apoyo en aula.",
                source_id="dua_test_voice",
            ),
            tokens=tokens,
            cfg=cfg,
        )

        inc_modules = _fetch_modules_for_grade("inclusion")
        inc_cards = []
        for idx, mod in enumerate(inc_modules):
            inc_cards.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(
                                    f"{idx + 1:02d}",
                                    size=scaled(12, cfg),
                                    weight=ft.FontWeight.W_700,
                                    color=tokens["accent"],
                                ),
                                width=36,
                                height=36,
                                border_radius=6,
                                alignment=align_center(),
                                bgcolor=tokens["bg_card_alt"],
                                border=border_all(1, tokens["border"]),
                            ),
                            ft.Column(
                                [
                                    ft.Text(_clean_topic_title(mod["title"]), size=scaled(13.5, cfg), weight=ft.FontWeight.W_600, color=tokens["text_primary"]),
                                    ft.Text(mod["summary"], size=scaled(12, cfg), color=tokens["text_secondary"]),
                                ],
                                spacing=2,
                                expand=True,
                            ),
                            ft.Icon(resolve_icon("CHEVRON_RIGHT"), color=tokens["text_muted"], size=scaled(18, cfg)),
                        ],
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=tokens["card_padding"],
                    border_radius=8,
                    bgcolor=tokens["bg_card"],
                    border=border_all(tokens["border_width"], tokens["border"]),
                    on_click=lambda _, m=mod: _open_module(m, return_view="inclusion_dua"),
                )
            )

        return ft.Column(
            [
                ft.Text(
                    "Inclusión y Accesibilidad (DUA / PIAR)",
                    size=scaled(18, cfg),
                    weight=ft.FontWeight.W_700,
                    color=tokens["text_primary"],
                ),
                ft.Text(
                    "Configura la presentación visual, auditiva y de lectura según las necesidades del estudiante en el aula.",
                    size=scaled(13, cfg),
                    color=tokens["text_secondary"],
                    style=ft.TextStyle(height=tokens["line_height"]),
                ),
                _classic_card(
                    ft.Column(
                        [
                            ft.Text(
                                "Preferencias de visualización y lectura",
                                size=scaled(14, cfg),
                                weight=ft.FontWeight.W_700,
                                color=tokens["text_primary"],
                            ),
                            ft.Text("Tamaño de letra:", size=scaled(12.5, cfg), color=tokens["text_secondary"]),
                            ft.Row(scale_buttons, spacing=8),
                            ft.Divider(color=tokens["border_subtle"], height=8),
                            _a11y_switch_row(
                                "Lectura espaciada (Dislexia / TDAH)",
                                "Aumenta el interlineado y los márgenes internos.",
                                "easy_read",
                            ),
                            _a11y_switch_row(
                                "Alto contraste (Baja visión)",
                                "Cambia a fondo oscuro con bordes amarillos de alta visibilidad.",
                                "high_contrast",
                            ),
                            _a11y_switch_row(
                                "Lienzo simplificado",
                                "Reduce cuadrículas secundarias en los simuladores.",
                                "simple_canvas",
                            ),
                            _a11y_switch_row(
                                "Señales sonoras en figuras",
                                "Emite un tono suave al cerrar triángulos o alcanzar 90°.",
                                "sound_cues",
                                default_val=True,
                            ),
                            dua_voice_btn,
                        ],
                        spacing=10,
                        tight=True,
                    ),
                    tokens=tokens,
                ),
                ft.Text(
                    "Temas de Matemáticas Inclusivas",
                    size=scaled(15, cfg),
                    weight=ft.FontWeight.W_700,
                    color=tokens["text_primary"],
                ),
                *inc_cards,
                _classic_notice(
                    "Orientaciones PIAR para el aula",
                    "• Discalculia: Activa 'Lienzo simplificado', usa las notas paso a paso y trabaja en orden los temas.\n"
                    "• Baja visión: Usa letra al 130%, Alto contraste y lectura en voz alta en español.\n"
                    "• TDAH / Disgrafía: Utiliza el teclado numérico en pantalla o Selección múltiple.",
                    tokens=tokens,
                    cfg=cfg,
                ),
            ],
            spacing=tokens["section_gap"],
        )

    # ----------------------------------------------------------------------
    # VISTA 4: FUNDAMENTOS
    # ----------------------------------------------------------------------
    def _build_fundamentos_view() -> ft.Column:
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)
        return ft.Column(
            [
                ft.Text(
                    "Fundamentos de Aritmética y Álgebra",
                    size=scaled(18, cfg),
                    weight=ft.FontWeight.W_700,
                    color=tokens["text_primary"],
                ),
                ft.Text(
                    "Temas transversales de nivelación para reforzar operaciones básicas y razonamiento algebraico.",
                    size=scaled(13, cfg),
                    color=tokens["text_secondary"],
                ),
                _classic_card(
                    ft.Column(
                        [
                            ft.Text("Aritmética Base", size=scaled(14, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                            ft.Text(
                                "• Sentido numérico y operaciones con números enteros.\n"
                                "• Fracciones, equivalencias y porcentajes.\n"
                                "• Potencias, raíces y jerarquía de operaciones.",
                                size=scaled(12.5, cfg),
                                color=tokens["text_secondary"],
                            ),
                        ],
                        spacing=6,
                    ),
                    tokens=tokens,
                ),
                _classic_card(
                    ft.Column(
                        [
                            ft.Text("Álgebra Elemental", size=scaled(14, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                            ft.Text(
                                "• Equivalencia e igualdad numérica.\n"
                                "• Traducción del lenguaje verbal a expresiones algebraicas.\n"
                                "• Ecuaciones de primer grado y proporcionalidad.",
                                size=scaled(12.5, cfg),
                                color=tokens["text_secondary"],
                            ),
                        ],
                        spacing=6,
                    ),
                    tokens=tokens,
                ),
                _classic_primary_btn(
                    "Ver temas de Grado 6°",
                    on_click=lambda _: _go_to("grade"),
                    tokens=tokens,
                    cfg=cfg,
                ),
            ],
            spacing=tokens["section_gap"],
        )

    # ----------------------------------------------------------------------
    # VISTA 5: REPASO DE SABERES PREVIOS
    # ----------------------------------------------------------------------
    def _build_quick_test_view() -> ft.Column:
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)
        g = app_state["grade"]
        questions = QUICK_TEST_BANK.get(g) or [
            {
                "q": "Si un triángulo tiene lados de 3 cm, 4 cm y 8 cm, ¿logra cerrar?",
                "options": ["Sí, es escaleno", "No, porque 3 + 4 < 8", "Sí, es rectángulo"],
                "ans": 1,
                "exp": "La suma de los dos lados menores debe superar al mayor (3 + 4 = 7 < 8).",
            },
            {
                "q": "¿Cuánto mide el ángulo complementario de un ángulo de 35°?",
                "options": ["55°", "145°", "65°"],
                "ans": 0,
                "exp": "Dos ángulos complementarios suman 90°: 90° − 35° = 55°.",
            },
        ]

        q_cards = []
        for idx, item in enumerate(questions):
            res_lbl = ft.Text("", size=scaled(12.5, cfg), color=tokens["accent"])

            def _make_pick(opt_i: int, correct_i: int, exp_txt: str, lbl: ft.Text):
                def _pick(_):
                    if opt_i == correct_i:
                        lbl.value = f"Correcto: {exp_txt}"
                        lbl.color = tokens["success"]
                    else:
                        lbl.value = f"Revisa: {exp_txt}"
                        lbl.color = tokens["warn"]
                    page.update()
                return _pick

            opts_btns = [
                _classic_secondary_btn(
                    opt,
                    on_click=_make_pick(oi, int(item.get("ans", 0)), item.get("exp", ""), res_lbl),
                    tokens=tokens,
                    cfg=cfg,
                )
                for oi, opt in enumerate(item.get("options", []))
            ]
            q_cards.append(
                _classic_card(
                    ft.Column(
                        [
                            ft.Text(f"{idx + 1}. {item.get('q', '')}", size=scaled(13.5, cfg), weight=ft.FontWeight.W_600, color=tokens["text_primary"]),
                            ft.Row(opts_btns, wrap=True, spacing=6, run_spacing=6),
                            res_lbl,
                        ],
                        spacing=8,
                    ),
                    tokens=tokens,
                )
            )

        return ft.Column(
            [
                _classic_secondary_btn("Volver al grado", on_click=lambda _: _go_to("grade"), tokens=tokens, cfg=cfg),
                ft.Text(f"Repaso de saberes previos · Grado {g}", size=scaled(18, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                ft.Text(
                    "Cuestionario breve de diagnóstico inicial sin calificación.",
                    size=scaled(13, cfg),
                    color=tokens["text_secondary"],
                ),
                *q_cards,
            ],
            spacing=tokens["section_gap"],
        )

    # ----------------------------------------------------------------------
    # VISTA 6: SEGUIMIENTO DOCENTE EN AULA
    # ----------------------------------------------------------------------
    def _build_teacher_view() -> ft.Column:
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)

        code_field = _classic_input(
            tokens,
            cfg,
            value=user.get("class_code", ""),
            hint_text="Código de clase (ej. CLS-601)",
            expand=True,
        )

        def _load_students(_=None):
            app_state["teacher_students"] = fetch_class_students(code_field.value or "")
            app_state["teacher_loaded"] = True
            render_app()

        if not app_state["teacher_loaded"]:
            app_state["teacher_students"] = fetch_class_students(user.get("class_code", ""))
            app_state["teacher_loaded"] = True

        student_cards = []
        for st in app_state["teacher_students"]:
            done_mods = len(st.get("completed_modules", []))
            err_map = st.get("error_patterns", {})
            piar_notes = []
            for m_id, tags in err_map.items():
                if isinstance(tags, dict):
                    for t_name, cnt in tags.items():
                        human_advice = PIAR_INTERVENTIONS.get(
                            t_name,
                            f"Reforzar concepto ({t_name.replace('_', ' ')}) con el simulador.",
                        )
                        piar_notes.append(f"• ({cnt}x) {human_advice}")

            student_cards.append(
                _classic_card(
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Text(st.get("username", "Estudiante"), size=scaled(14, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"], expand=True),
                                    ft.Text(f"Grado {st.get('grade', '6°')}", size=scaled(12, cfg), weight=ft.FontWeight.W_600, color=tokens["accent"]),
                                ]
                            ),
                            ft.Text(
                                f"Temas completados: {done_mods} · Última actividad: {st.get('updated_at', '—')}",
                                size=scaled(12, cfg),
                                color=tokens["text_secondary"],
                            ),
                            ft.Text(
                                "\n".join(piar_notes) if piar_notes else "Sin dificultades reiteradas registradas.",
                                size=scaled(12, cfg),
                                color=tokens["warn"] if piar_notes else tokens["success"],
                                style=ft.TextStyle(height=tokens["line_height"]),
                            ),
                        ],
                        spacing=5,
                    ),
                    tokens=tokens,
                )
            )

        if not student_cards:
            student_cards.append(
                _classic_notice(
                    "Sin estudiantes registrados en este código",
                    "Indica a los estudiantes ingresar el mismo código de clase al iniciar sesión para visualizar aquí su progreso y recomendaciones PIAR.",
                    tokens=tokens,
                    cfg=cfg,
                )
            )

        return ft.Column(
            [
                ft.Text("Seguimiento Docente en Aula", size=scaled(18, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                ft.Row([code_field, _classic_primary_btn("Consultar", on_click=_load_students, tokens=tokens, cfg=cfg)], spacing=8),
                *student_cards,
            ],
            spacing=tokens["section_gap"],
        )

    # ----------------------------------------------------------------------
    # VISTA 7: REFERENTES PEDAGÓGICOS Y DBA
    # ----------------------------------------------------------------------
    def _build_pedagogy_view() -> ft.Column:
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)
        pillar_cards = [
            _classic_card(
                ft.Column(
                    [
                        ft.Text(p.get("title", ""), size=scaled(14, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                        ft.Text(p.get("desc", ""), size=scaled(12.5, cfg), color=tokens["text_secondary"], style=ft.TextStyle(height=tokens["line_height"])),
                    ],
                    spacing=5,
                ),
                tokens=tokens,
            )
            for p in pedagogy_info.get("pillars", [])
        ]

        dba_list = pedagogy_info.get("dba_by_grade", {}).get(app_state["grade"], [])
        dba_text = "\n".join(f"• {d}" for d in dba_list) if dba_list else "Consulta los DBA en cada tema del grado."

        return ft.Column(
            [
                ft.Text("Referentes Pedagógicos y Estándares", size=scaled(18, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                *pillar_cards,
                _classic_notice(
                    f"Derechos Básicos de Aprendizaje (DBA) · Grado {app_state['grade']}",
                    dba_text,
                    tokens=tokens,
                    cfg=cfg,
                ),
            ],
            spacing=tokens["section_gap"],
        )

    # ----------------------------------------------------------------------
    # VISTA 8: PERFIL, SESIÓN DE 24H Y RESPALDO PORTÁTIL GMT-
    # ----------------------------------------------------------------------
    def _build_account_view() -> ft.Column:
        nonlocal user
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)

        selected_role = {"val": user.get("role", "student")}
        name_field = _classic_input(tokens, cfg, label="Usuario o nombre completo", value=user.get("username", "estudiante"))
        class_field = _classic_input(tokens, cfg, label="Código de clase (opcional)", value=user.get("class_code", ""))

        role_row = ft.Row(spacing=8)

        def _render_roles():
            role_row.controls.clear()
            for r_key, r_lbl in [("student", "Estudiante"), ("teacher", "Docente")]:
                is_act = selected_role["val"] == r_key
                role_row.controls.append(
                    ft.Container(
                        content=ft.Text(
                            r_lbl,
                            size=scaled(12.5, cfg),
                            weight=ft.FontWeight.W_600,
                            color=tokens["accent_fg"] if is_act else tokens["text_primary"],
                            text_align=ft.TextAlign.CENTER,
                        ),
                        padding=pad_sym(horizontal=12, vertical=8),
                        border_radius=6,
                        bgcolor=tokens["accent"] if is_act else tokens["bg_card_alt"],
                        border=border_all(1, tokens["accent"] if is_act else tokens["border"]),
                        expand=True,
                        on_click=lambda _, rk=r_key: _pick_role(rk),
                    )
                )

        def _pick_role(rk: str):
            selected_role["val"] = rk
            _render_roles()
            page.update()

        _render_roles()

        def _save_profile(_):
            nonlocal user
            new_name = (name_field.value or "").strip() or "estudiante"
            clean_code = (class_field.value or "").strip().upper()
            rec = get_or_create_user(
                new_name,
                role=selected_role["val"],
                grade=app_state["grade"],
                class_code=clean_code,
            )
            rec["role"] = selected_role["val"]
            rec["class_code"] = clean_code
            user = save_user_profile(rec, background_sync=True)
            _save_session(user["username"], selected_role["val"], app_state["grade"], clean_code)
            _notify(f"Datos guardados para {user['username']}.")
            _go_to("teacher" if selected_role["val"] == "teacher" else "grade")

        gmt_field = _classic_input(
            tokens,
            cfg,
            label="Código portátil GMT-",
            multiline=True,
            min_lines=2,
            max_lines=3,
        )

        def _export_gmt(_):
            gmt_field.value = export_portable_code(user["username"])
            page.update()
            _notify("Código GMT- generado.")

        def _import_gmt(_):
            nonlocal user
            restored = import_portable_code(gmt_field.value or "")
            if restored:
                user = restored
                app_state["grade"] = user.get("grade", "6°")
                _save_session(user["username"], user.get("role", "student"), app_state["grade"], user.get("class_code", ""))
                _notify(f"Avance restaurado para {user['username']}.")
                render_app()
            else:
                _notify("El código GMT- no es válido.")

        return ft.Column(
            [
                ft.Text("Perfil y Sesión", size=scaled(18, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                _classic_card(
                    ft.Column(
                        [
                            ft.Text(
                                _remaining_session_label(),
                                size=scaled(12.5, cfg),
                                weight=ft.FontWeight.W_600,
                                color=tokens["success"],
                            ),
                            name_field,
                            ft.Text("Rol en clase:", size=scaled(12.5, cfg), color=tokens["text_secondary"]),
                            role_row,
                            class_field,
                            _classic_primary_btn("Guardar cambios y renovar 24 h", on_click=_save_profile, tokens=tokens, cfg=cfg),
                            _classic_secondary_btn(
                                "Cerrar sesión",
                                on_click=_logout,
                                tokens=tokens,
                                cfg=cfg,
                                accent=CRIMSON,
                            ),
                        ],
                        spacing=10,
                    ),
                    tokens=tokens,
                ),
                _classic_card(
                    ft.Column(
                        [
                            ft.Text("Respaldo portátil (GMT-)", size=scaled(14, cfg), weight=ft.FontWeight.W_700, color=tokens["text_primary"]),
                            gmt_field,
                            ft.Row(
                                [
                                    _classic_secondary_btn("Exportar", on_click=_export_gmt, tokens=tokens, cfg=cfg, expand=True),
                                    _classic_secondary_btn("Importar", on_click=_import_gmt, tokens=tokens, cfg=cfg, expand=True),
                                ],
                                spacing=8,
                            ),
                        ],
                        spacing=8,
                    ),
                    tokens=tokens,
                ),
            ],
            spacing=tokens["section_gap"],
        )

    # ----------------------------------------------------------------------
    # RENDERIZADO GENERAL (INICIO DE SESIÓN vs. APLICACIÓN PRINCIPAL CLÁSICA)
    # ----------------------------------------------------------------------
    def render_app():
        cfg = _a11y()
        tokens = _get_classic_tokens(cfg)
        page.bgcolor = tokens["bg_outer"]
        try:
            page.theme_mode = ft.ThemeMode.DARK if cfg.get("high_contrast") else ft.ThemeMode.LIGHT
        except Exception:
            pass

        if app_state["view"] == "login":
            page.controls.clear()
            page.add(
                ft.Container(
                    content=_build_login_screen(),
                    alignment=align_center(),
                    expand=True,
                )
            )
            page.update()
            return

        g = app_state["grade"]
        topics_in_grade = _fetch_modules_for_grade(g)
        done_in_grade = sum(1 for m in topics_in_grade if m["id"] in user.get("completed_modules", []))

        view_titles = {
            "grade": f"GeoMath Tech · Grado {g}",
            "lesson": _clean_topic_title((app_state["current_module"] or {}).get("title", f"Grado {g}")),
            "inclusion_dua": "Inclusión y Apoyo DUA",
            "fundamentos": "Fundamentos",
            "quick_test": f"Saberes Previos · {g}",
            "teacher": "Seguimiento Docente",
            "pedagogy": "Referentes Pedagógicos",
            "account": "Perfil y Sesión",
        }

        class_lbl = user.get("class_code") or ("Docente" if user.get("role") == "teacher" else "Aula")
        header_bar = ft.Container(
            bgcolor=tokens["bg_header"],
            padding=pad_sym(horizontal=10, vertical=8),
            border=border_only(bottom=ft.BorderSide(2, GOLD)),
            content=ft.Row(
                [
                    ft.IconButton(
                        icon=resolve_icon("CLOSE" if app_state["menu_open"] else "MENU"),
                        icon_color="#FFFFFF",
                        tooltip="Menú de secciones",
                        on_click=_toggle_menu,
                    ),
                    _logo_widget(size=32, radius=6),
                    ft.Column(
                        [
                            ft.Text(
                                view_titles.get(app_state["view"], f"Grado {g}"),
                                size=scaled(14, cfg),
                                weight=ft.FontWeight.W_700,
                                color="#FFFFFF",
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                f"{user.get('username', 'estudiante')} ({class_lbl}) · {done_in_grade}/{len(topics_in_grade)} temas",
                                size=scaled(11, cfg),
                                color="#CBD5E1",
                            ),
                        ],
                        spacing=1,
                        expand=True,
                    ),
                ],
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )

        menu_items = [
            ("grade", "Temas por Grado (6° a 11°)", "MENU_BOOK"),
            ("inclusion_dua", "Inclusión y Apoyo DUA", "ACCESSIBILITY_NEW"),
            ("fundamentos", "Fundamentos", "AUTO_STORIES"),
            ("quick_test", "Repaso de Saberes Previos", "QUIZ"),
            ("teacher", "Seguimiento Docente", "SCHOOL"),
            ("pedagogy", "Referentes Pedagógicos y DBA", "ACCOUNT_BALANCE"),
            ("account", "Perfil y Respaldo GMT-", "PERSON"),
        ]

        menu_controls = [
            ft.Container(
                content=ft.Row(
                    [
                        ft.Icon(
                            resolve_icon(v_icon),
                            size=scaled(17, cfg),
                            color=tokens["accent"] if app_state["view"] == v_key else tokens["text_secondary"],
                        ),
                        ft.Text(
                            v_label,
                            size=scaled(13, cfg),
                            weight=ft.FontWeight.W_700 if app_state["view"] == v_key else ft.FontWeight.W_500,
                            color=tokens["text_primary"] if app_state["view"] == v_key else tokens["text_secondary"],
                        ),
                    ],
                    spacing=10,
                ),
                padding=pad_sym(horizontal=10, vertical=9),
                border_radius=6,
                bgcolor=tokens["bg_card_alt"] if app_state["view"] == v_key else None,
                on_click=lambda _, target=v_key: _go_to(target),
            )
            for v_key, v_label, v_icon in menu_items
        ]
        menu_controls.append(ft.Divider(color=tokens["border_subtle"], height=6))
        menu_controls.append(
            ft.Container(
                content=ft.Row(
                    [
                        ft.Icon(resolve_icon("LOGOUT"), size=scaled(17, cfg), color=CRIMSON),
                        ft.Text(
                            "Cerrar sesión",
                            size=scaled(13, cfg),
                            weight=ft.FontWeight.W_600,
                            color=CRIMSON,
                        ),
                    ],
                    spacing=10,
                ),
                padding=pad_sym(horizontal=10, vertical=9),
                border_radius=6,
                on_click=_logout,
            )
        )

        menu_panel = ft.Container(
            visible=bool(app_state["menu_open"]),
            bgcolor=tokens["bg_card"],
            padding=pad_sym(horizontal=12, vertical=8),
            border=border_only(bottom=ft.BorderSide(1.5, tokens["border"])),
            content=ft.Column(menu_controls, spacing=2, tight=True),
        )

        view_builders = {
            "grade": _build_grade_view,
            "lesson": _build_lesson_view,
            "inclusion_dua": _build_inclusion_dua_view,
            "fundamentos": _build_fundamentos_view,
            "quick_test": _build_quick_test_view,
            "teacher": _build_teacher_view,
            "pedagogy": _build_pedagogy_view,
            "account": _build_account_view,
        }
        active_content = view_builders.get(app_state["view"], _build_grade_view)()

        body_scroll = ft.ListView(
            expand=True,
            padding=pad_sym(horizontal=14, vertical=14),
            controls=[active_content],
        )

        bottom_tabs = [
            ("grade", "Grados", "MENU_BOOK"),
            ("inclusion_dua", "Inclusión", "ACCESSIBILITY_NEW"),
            ("teacher", "Aula", "SCHOOL"),
            ("account", "Perfil", "PERSON"),
        ]
        bottom_bar = ft.Container(
            bgcolor=tokens["bg_card"],
            padding=pad_sym(horizontal=6, vertical=6),
            border=border_only(top=ft.BorderSide(1, tokens["border"])),
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Icon(
                                    resolve_icon(t_icon),
                                    size=scaled(19, cfg),
                                    color=tokens["accent"] if (app_state["view"] == t_key or (t_key == "grade" and app_state["view"] == "lesson")) else tokens["text_muted"],
                                ),
                                ft.Text(
                                    t_label,
                                    size=scaled(11, cfg),
                                    weight=ft.FontWeight.W_700 if (app_state["view"] == t_key or (t_key == "grade" and app_state["view"] == "lesson")) else ft.FontWeight.W_500,
                                    color=tokens["accent"] if (app_state["view"] == t_key or (t_key == "grade" and app_state["view"] == "lesson")) else tokens["text_muted"],
                                ),
                            ],
                            spacing=2,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            tight=True,
                        ),
                        padding=pad_sym(vertical=4),
                        border_radius=6,
                        bgcolor=tokens["bg_card_alt"] if (app_state["view"] == t_key or (t_key == "grade" and app_state["view"] == "lesson")) else None,
                        expand=True,
                        on_click=lambda _, target=t_key: _go_to(target),
                    )
                    for t_key, t_label, t_icon in bottom_tabs
                ],
                spacing=4,
            ),
        )

        mobile_shell = ft.Container(
            width=MOBILE_MAX_WIDTH,
            bgcolor=tokens["bg_main"],
            border=border_all(1, tokens["border"]),
            expand=True,
            content=ft.Column(
                [header_bar, menu_panel, body_scroll, bottom_bar],
                expand=True,
                spacing=0,
            ),
        )

        page.controls.clear()
        page.add(
            ft.Container(
                content=mobile_shell,
                alignment=align_center(),
                expand=True,
            )
        )
        page.update()

    render_app()


if __name__ == "__main__":
    assets_arg = ASSETS_DIR if os.path.isdir(ASSETS_DIR) else None
    if hasattr(ft, "run"):
        ft.run(main, assets_dir=assets_arg)
    else:
        ft.app(target=main, assets_dir=assets_arg)