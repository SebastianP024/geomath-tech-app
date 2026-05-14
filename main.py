"""
============================================================================
GEOMATH TECH v3.4 — APP MÓVIL (ANDROID APK) Y ESCRITORIO EN PYTHON (FLET)
Autor: Jhojan Sebastian Pasachoa
Grados: 6.° a 11.° (Catálogo completo de 7 temas en 6.° y 7.°)
Incluye: Creador de Perfiles, Vista Estudiante, Panel Profesor/Creador y Zona Libre
============================================================================
"""

import json
import os
import random
import flet as ft
import flet.canvas as cv

# --------------------------------------------------------------------------
# 1. COMPATIBILIDAD CON FLET v1.1+ Y PALETA DE COLORES
# --------------------------------------------------------------------------
def pad_hv(h: int, v: int):
    if hasattr(ft, "Padding"):
        return ft.Padding.symmetric(horizontal=h, vertical=v)
    return ft.padding.symmetric(horizontal=h, vertical=v)


def center_align():
    if hasattr(ft, "Alignment"):
        return ft.Alignment.CENTER
    return ft.alignment.center


def make_btn(label: str, on_click, bgcolor="#0284c7", color="white", width=None, height=None, expand=False):
    btn_cls = getattr(ft, "Button", None) or getattr(ft, "ElevatedButton")
    kwargs = {
        "content": ft.Text(label, color=color, weight=ft.FontWeight.BOLD),
        "bgcolor": bgcolor,
        "on_click": on_click,
    }
    if width is not None:
        kwargs["width"] = width
    if height is not None:
        kwargs["height"] = height
    if expand:
        kwargs["expand"] = True
    return btn_cls(**kwargs)


def make_text_btn(label: str, on_click, color="#38bdf8"):
    return ft.TextButton(content=ft.Text(label, color=color), on_click=on_click)


BG_DARK = "#0b1324"
BG_CARD = "#0f172a"
BG_PANEL = "#1e293b"
BORDER_COL = "#334155"
TEXT_MAIN = "#f8fafc"
TEXT_SUB = "#94a3b8"
ACCENT_BLUE = "#38bdf8"
ACCENT_PRIMARY = "#0284c7"
ACCENT_GREEN = "#10b981"
ACCENT_GREEN_BG = "#064e3b"
ACCENT_AMBER = "#fbbf24"
ACCENT_RED = "#ef4444"
ACCENT_PURPLE = "#a855f7"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "geomath_mobile_data.json")

# --------------------------------------------------------------------------
# 2. RUTAS POR GRADO (6.° Y 7.° CON 7 MÓDULOS CADA UNO)
# --------------------------------------------------------------------------
GRADE_ROUTES = {
    "6°": {
        "badge": "Números, Figuras y Medidas",
        "title": "Ruta 6.°: Proporciones, Figuras y Primeras Ecuaciones",
        "purpose": "Domina porcentajes, descubre por qué el área no cambia al inclinar un triángulo y resuelve incógnitas.",
        "module_ids": [
            "g6_prop_01",
            "g6_frac_dec_02",
            "g6_tri_01",
            "g6_rect_01",
            "g6_scale_05",
            "g6_stat_06",
            "g6_eq_07",
        ],
    },
    "7°": {
        "badge": "Relaciones, Álgebra y Datos",
        "title": "Ruta 7.°: Proporcionalidad, Ecuaciones, Rectas y Azar",
        "purpose": "Conecta proporcionalidad directa e inversa con ecuaciones, gráficas de rectas y probabilidad.",
        "module_ids": [
            "g7_prop_dir_01",
            "g7_eq_01",
            "g7_lin_01",
            "g7_prop_graph_04",
            "g7_area_var_05",
            "g7_tri_comp_06",
            "g7_stat_01",
        ],
    },
    "8°": {
        "badge": "Álgebra y Gráficas",
        "title": "Ruta 8.°: Pendiente de la Recta y Paréntesis",
        "purpose": "Calcula inclinaciones de rectas y despeja ecuaciones con paréntesis.",
        "module_ids": ["g8_lin_01", "g8_eq_02"],
    },
    "9°": {
        "badge": "Sistemas y Datos",
        "title": "Ruta 9.°: Cruce de Dos Rectas y Dispersión",
        "purpose": "Encuentra dónde se cruzan dos rectas y mide la amplitud de los datos.",
        "module_ids": ["g9_sys_01", "g9_stat_02"],
    },
    "10°": {
        "badge": "Triángulos y Rectas",
        "title": "Ruta 10.°: Teorema de Pitágoras y Recta",
        "purpose": "Calcula lados de triángulos rectángulos y evalúa rectas.",
        "module_ids": ["g10_trig_01", "g10_lin_02"],
    },
    "11°": {
        "badge": "Optimización y Azar",
        "title": "Ruta 11.°: Área Máxima y Probabilidad",
        "purpose": "Aprovecha un borde fijo para lograr la mayor área y calcula probabilidades.",
        "module_ids": ["g11_opt_01", "g11_prob_02"],
    },
}

# --------------------------------------------------------------------------
# 3. GENERADORES DE RETOS DINÁMICOS
# --------------------------------------------------------------------------
def gen_challenge(mod_id: str, custom_mod: dict = None):
    if custom_mod:
        base_val = random.randint(2, 12)
        mult = custom_mod.get("factor", 5)
        ans = base_val * mult
        return {
            "prompt": f"{custom_mod['challenge_tpl']} (Dato base = {base_val}, factor = {mult}):",
            "answer": float(ans),
            "unit": custom_mod.get("unit", ""),
            "hint": f"Multiplica {base_val} × {mult}.",
            "explanation": f"{base_val} × {mult} = {ans}.",
        }

    if mod_id == "g6_prop_01":
        total = random.choice([20, 40, 50, 80, 120, 200])
        pct = random.choice([15, 20, 25, 30, 40, 45, 60, 75])
        ans = round((total * pct) / 100, 2)
        return {
            "prompt": f"Se revisaron {total} datos y el {pct}% pasó la prueba. ¿Cuántos datos pasaron?",
            "answer": ans,
            "unit": "datos",
            "hint": f"Multiplica {total} × {pct} y divide entre 100.",
            "explanation": f"{total} × ({pct}/100) = {ans} datos.",
        }
    if mod_id == "g6_frac_dec_02":
        num, den, dec = random.choice([(3, 4, 0.75), (2, 5, 0.4), (3, 5, 0.6), (7, 10, 0.7), (9, 20, 0.45)])
        mult = random.choice([20, 40, 80, 100])
        ans = round(dec * mult, 3)
        return {
            "prompt": f"Una cinta mide {mult} cm. Si cortas {num}/{den} ({dec}) de su largo, ¿cuántos cm mide el corte?",
            "answer": ans,
            "unit": "cm",
            "hint": f"Multiplica {mult} por {dec}.",
            "explanation": f"{mult} × {dec} = {ans} cm.",
        }
    if mod_id == "g6_tri_01":
        b = random.randint(4, 14) * 2
        h = random.randint(4, 14)
        ans = (b * h) / 2
        return {
            "prompt": f"Calcula el área de un triángulo de base {b} cm y altura {h} cm.",
            "answer": ans,
            "unit": "cm²",
            "hint": "Usa Área = (base × altura) ÷ 2.",
            "explanation": f"({b} × {h}) ÷ 2 = {ans} cm².",
        }
    if mod_id == "g6_rect_01":
        b = random.randint(5, 16)
        h = random.randint(3, 11)
        ask_p = random.choice([True, False])
        ans = 2 * (b + h) if ask_p else b * h
        return {
            "prompt": f"Rectángulo de {b} m de largo por {h} m de ancho. ¿Cuál es su {'perímetro (borde)' if ask_p else 'área'}?",
            "answer": float(ans),
            "unit": "m" if ask_p else "m²",
            "hint": "Suma los 4 lados: 2(largo + ancho)" if ask_p else "Multiplica largo × ancho",
            "explanation": f"Resultado = {ans}.",
        }
    if mod_id == "g6_scale_05":
        base = random.randint(3, 10)
        k = random.choice([2, 3, 4, 5, 10])
        ans = base * k
        return {
            "prompt": f"Una pieza de {base} cm se amplía con escala k = {k}. ¿Cuánto mide ahora ese lado?",
            "answer": float(ans),
            "unit": "cm",
            "hint": f"Multiplica {base} × {k}.",
            "explanation": f"{base} × {k} = {ans} cm.",
        }
    if mod_id == "g6_stat_06":
        m = random.randint(10, 24)
        d1, d2 = random.randint(1, 4), random.randint(2, 6)
        vals = [m - d2, m - d1, m, m + d1, m + d2]
        return {
            "prompt": f"Calcula el promedio (media) de estos 5 puntajes: {', '.join(map(str, vals))}.",
            "answer": float(m),
            "unit": "pts",
            "hint": "Suma los 5 números y divide entre 5.",
            "explanation": f"Suma = {sum(vals)}; {sum(vals)} ÷ 5 = {m}.",
        }
    if mod_id == "g6_eq_07":
        a = random.randint(2, 5)
        x = random.randint(3, 13)
        b = random.randint(2, 14)
        c = a * x + b
        return {
            "prompt": f"Equilibra la balanza: {a}x + {b} = {c}. ¿Cuánto vale x?",
            "answer": float(x),
            "unit": "",
            "hint": f"Resta {b} de {c} y divide entre {a}.",
            "explanation": f"{a}x = {c - b} ⇒ x = {x}.",
        }
    if mod_id == "g7_prop_dir_01":
        k = random.randint(4, 15)
        x1 = random.randint(2, 5)
        y1 = k * x1
        x2 = x1 + random.randint(3, 7)
        ans = k * x2
        return {
            "prompt": f"En proporción directa, si x = {x1} entonces y = {y1}. ¿Cuánto vale y cuando x = {x2}?",
            "answer": float(ans),
            "unit": "",
            "hint": f"Divide {y1} ÷ {x1} para hallar el ritmo k y multiplica por {x2}.",
            "explanation": f"k = {k}; y = {k} × {x2} = {ans}.",
        }
    if mod_id == "g7_eq_01":
        c = random.randint(1, 3)
        diff = random.randint(2, 5)
        a = c + diff
        x = random.randint(2, 10)
        b = random.randint(1, 10)
        d = diff * x + b
        return {
            "prompt": f"Halla x en: {a}x + {b} = {c}x + {d}.",
            "answer": float(x),
            "unit": "",
            "hint": f"Junta las x: ({a} - {c})x = {d} - {b}.",
            "explanation": f"{diff}x = {diff * x} ⇒ x = {x}.",
        }
    if mod_id == "g7_lin_01":
        m = random.randint(2, 8)
        b = random.randint(3, 16)
        x = random.randint(2, 9)
        ans = m * x + b
        return {
            "prompt": f"Dada la función f(x) = {m}x + {b}, calcula f({x}).",
            "answer": float(ans),
            "unit": "",
            "hint": f"Cambia x por {x}: {m}({x}) + {b}.",
            "explanation": f"f({x}) = {m * x} + {b} = {ans}.",
        }
    if mod_id == "g7_prop_graph_04":
        k = random.choice([36, 48, 60, 72, 90, 120])
        divs = [d for d in [2, 3, 4, 6] if k % d == 0]
        x1 = random.choice(divs)
        y1 = k // x1
        x2 = random.choice([d for d in [3, 4, 5, 6, 8, 10, 12] if k % d == 0 and d != x1])
        ans = k // x2
        return {
            "prompt": f"En proporción inversa, {x1} equipos tardan {y1} horas. ¿Cuántas horas tardarán {x2} equipos?",
            "answer": float(ans),
            "unit": "horas",
            "hint": f"Multiplica {x1} × {y1} = {k} y divide entre {x2}.",
            "explanation": f"{k} ÷ {x2} = {ans} horas.",
        }
    if mod_id == "g7_area_var_05":
        area0 = random.choice([10, 12, 15, 20, 25, 30])
        k = random.choice([2, 3, 4])
        ans = area0 * k * k
        return {
            "prompt": f"Una tarjeta mide {area0} cm² de área. Si sus lados se multiplican por k = {k}, ¿cuál es su nueva área?",
            "answer": float(ans),
            "unit": "cm²",
            "hint": f"Multiplica {area0} × {k}².",
            "explanation": f"{area0} × {k * k} = {ans} cm².",
        }
    if mod_id == "g7_tri_comp_06":
        b = random.randint(3, 8) * 2
        hr = random.randint(4, 9)
        ht = random.randint(2, 6)
        ans = b * hr + (b * ht) / 2
        return {
            "prompt": f"Casa formada por rectángulo de {b}×{hr} m y techo triangular de base {b} m y altura {ht} m. ¿Área total?",
            "answer": float(ans),
            "unit": "m²",
            "hint": "Suma área del rectángulo más área del triángulo.",
            "explanation": f"{b * hr} + {(b * ht) / 2} = {ans} m².",
        }
    if mod_id == "g7_stat_01":
        total = random.choice([20, 25, 40, 50])
        fav = random.randint(2, total // 2)
        ans = round((fav / total) * 100, 2)
        return {
            "prompt": f"De {total} balotas, {fav} son ganadoras. ¿Cuál es la probabilidad porcentual (%) de sacar una ganadora?",
            "answer": ans,
            "unit": "%",
            "hint": f"Divide {fav} ÷ {total} y multiplica por 100.",
            "explanation": f"({fav} / {total}) × 100 = {ans}%.",
        }
    if mod_id == "g8_lin_01":
        m = random.randint(2, 7)
        y2 = 5 + m * 4
        return {
            "prompt": f"Pendiente m de la recta que pasa por (2, 5) y (6, {y2}):",
            "answer": float(m),
            "unit": "",
            "hint": f"({y2} - 5) ÷ (6 - 2).",
            "explanation": f"{y2 - 5} ÷ 4 = {m}.",
        }
    if mod_id == "g8_eq_02":
        a = random.randint(2, 5)
        k = random.randint(1, 5)
        x = random.randint(2, 9)
        tot = a * (x + k)
        return {
            "prompt": f"Resuelve: {a}(x + {k}) = {tot}.",
            "answer": float(x),
            "unit": "",
            "hint": f"Divide {tot} ÷ {a} y resta {k}.",
            "explanation": f"x + {k} = {tot // a} ⇒ x = {x}.",
        }
    if mod_id == "g9_sys_01":
        x = random.randint(2, 10)
        d = 3 * x + 3
        return {
            "prompt": f"Valor de x donde se cruzan y = 4x + 3 y y = x + {d}:",
            "answer": float(x),
            "unit": "",
            "hint": f"Resuelve 4x + 3 = x + {d}.",
            "explanation": f"3x = {d - 3} ⇒ x = {x}.",
        }
    if mod_id == "g9_stat_02":
        mn = random.randint(5, 14)
        rg = random.randint(8, 22)
        mx = mn + rg
        arr = [mn + 3, mx, mn, mn + 5, mx - 2]
        return {
            "prompt": f"Diferencia entre el mayor y el menor (rango) de {{{', '.join(map(str, arr))}}}:",
            "answer": float(rg),
            "unit": "",
            "hint": "Resta el menor al mayor.",
            "explanation": f"{mx} - {mn} = {rg}.",
        }
    if mod_id == "g10_trig_01":
        a, b, c = random.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17)])
        return {
            "prompt": f"Triángulo rectángulo con lados cortos {a} cm y {b} cm. ¿Cuánto mide el lado largo (hipotenusa)?",
            "answer": float(c),
            "unit": "cm",
            "hint": f"√({a}² + {b}²).",
            "explanation": f"√({a*a} + {b*b}) = {c} cm.",
        }
    if mod_id == "g10_lin_02":
        x = random.randint(2, 8)
        ans = 4 * x + 7
        return {
            "prompt": f"Evalúa y = 4x + 7 cuando x = {x}:",
            "answer": float(ans),
            "unit": "",
            "hint": f"4({x}) + 7.",
            "explanation": f"{4 * x} + 7 = {ans}.",
        }
    if mod_id == "g11_opt_01":
        s = random.randint(4, 12)
        p = s * 4
        ans = s * s
        return {
            "prompt": f"Con {p} m de malla para un corral rectangular, ¿cuál es la mayor área posible?",
            "answer": float(ans),
            "unit": "m²",
            "hint": f"Arma un cuadrado de lado {p} ÷ 4.",
            "explanation": f"Lado = {s} m ⇒ Área = {ans} m².",
        }
    fav = random.randint(2, 9) * 5
    ans = (fav / 50) * 100
    return {
        "prompt": f"De 50 intentos, {fav} salieron bien. ¿Probabilidad porcentual (%) de éxito?",
        "answer": float(ans),
        "unit": "%",
        "hint": f"({fav} ÷ 50) × 100.",
        "explanation": f"{ans}%.",
    }

# --------------------------------------------------------------------------
# 4. CATÁLOGO BASE DE MÓDULOS (LENGUAJE AMIGABLE)
# --------------------------------------------------------------------------
BASE_MODULES = [
    # GRADO 6.° (7 MÓDULOS)
    {
        "id": "g6_prop_01", "grade": "6°", "tag": "Grado 6.° · Tema 1", "topic": "Porcentajes", "xp": 55,
        "title": "1. Razones, Proporciones y Porcentaje Visual", "sim_type": "proportion",
        "params": {"numerator": 3, "denominator": 4, "total": 80},
        "concept": "Una razón compara dos cantidades dividiéndolas (a/b). Cuando comparamos sobre 100 partes iguales, tenemos un porcentaje.",
        "views": {"num": "3/4 = 0.75 = 75%", "geo": "Cuadrícula de 100 cuadros con 75 pintados", "txt": "3 de cada 4 partes son el 75%"},
        "quick": {"q": "En un salón de 40 estudiantes el 35% usa el simulador. ¿Cuántos son?", "opts": ["12", "14", "16", "18"], "ok": 1, "fb": "35% de 40 = 0.35 × 40 = 14 estudiantes."},
    },
    {
        "id": "g6_frac_dec_02", "grade": "6°", "tag": "Grado 6.° · Tema 2", "topic": "Fracciones y Decimales", "xp": 55,
        "title": "2. Fracciones, Decimales y Puntos Intermedios", "sim_type": "proportion",
        "params": {"numerator": 2, "denominator": 5, "total": 100},
        "concept": "Una misma cantidad se escribe como fracción o decimal. Entre dos decimales siempre hay otro número justo en el medio.",
        "views": {"num": "2/5 = 4/10 = 0.40", "geo": "Barra de 10 partes con 4 pintadas", "txt": "Dos quintos vale lo mismo que 0.4"},
        "quick": {"q": "¿Qué número está justo en la mitad entre 1.4 y 1.9?", "opts": ["1.55", "1.60", "1.65", "1.75"], "ok": 2, "fb": "(1.4 + 1.9) ÷ 2 = 1.65."},
    },
    {
        "id": "g6_tri_01", "grade": "6°", "tag": "Grado 6.° · Tema 3", "topic": "Área de Triángulos", "xp": 60,
        "title": "3. Área del Triángulo: ¿Por qué no cambia al inclinarlo?", "sim_type": "triangle",
        "params": {"base": 10, "height": 6, "apex_offset": 0},
        "concept": "El área del triángulo es (base × altura) ÷ 2. Si mueves la punta superior hacia los lados sin cambiar la altura, el área sigue igual.",
        "views": {"num": "A = (10 × 6) ÷ 2 = 30 cm²", "geo": "Triángulo inclinado con la misma base y altura", "txt": "Misma base y misma altura = misma área"},
        "quick": {"q": "Triángulo de base 10 cm y altura 6 cm: si corres la punta 5 cm a la derecha, ¿cuál es su área?", "opts": ["15 cm²", "30 cm²", "35 cm²", "60 cm²"], "ok": 1, "fb": "La base y la altura no cambian: (10 × 6) ÷ 2 = 30 cm²."},
    },
    {
        "id": "g6_rect_01", "grade": "6°", "tag": "Grado 6.° · Tema 4", "topic": "Borde y Superficie", "xp": 65,
        "title": "4. Borde (Perímetro) vs. Superficie (Área)", "sim_type": "rectangle",
        "params": {"width": 8, "height": 4, "scale": 1},
        "concept": "El perímetro suma los 4 bordes y el área mide el espacio interior. Dos rectángulos con el mismo borde pueden tener áreas distintas.",
        "views": {"num": "Borde = 20 cm | Área = 16 cm²", "geo": "Rectángulo 8×2 frente a cuadrado 5×5", "txt": "Con igual borde, el cuadrado logra la mayor área"},
        "quick": {"q": "¿Cuál rectángulo tiene borde de 20 m y encierra la mayor área?", "opts": ["9×1 m", "8×2 m", "6×4 m", "5×5 m"], "ok": 3, "fb": "5 × 5 = 25 m², mayor que 24, 16 y 9 m²."},
    },
    {
        "id": "g6_scale_05", "grade": "6°", "tag": "Grado 6.° · Tema 5", "topic": "Escalas y Planos", "xp": 65,
        "title": "5. Escalas, Ampliaciones y Planos", "sim_type": "rectangle",
        "params": {"width": 4, "height": 3, "scale": 2},
        "concept": "Ampliar una figura con un factor k multiplica todos sus lados por k, manteniendo su forma original.",
        "views": {"num": "Escala k = 3: 4 cm → 12 cm", "geo": "Figura ampliada k veces en cuadrícula", "txt": "Ampliar al triple multiplica cada lado por 3"},
        "quick": {"q": "En un mapa a escala 1 : 50, una pared mide 6 cm. ¿Cuánto mide en la realidad?", "opts": ["56 cm", "150 cm", "300 cm", "600 cm"], "ok": 2, "fb": "6 × 50 = 300 cm (3 metros)."},
    },
    {
        "id": "g6_stat_06", "grade": "6°", "tag": "Grado 6.° · Tema 6", "topic": "Promedio y Datos", "xp": 70,
        "title": "6. Promedio (Media) y Dato Central (Mediana)", "sim_type": "statistics",
        "params": {"d1": 4, "d2": 6, "d3": 8, "d4": 10, "d5": 12},
        "concept": "El promedio reparte el total en partes iguales. La mediana es el dato que queda justo en el centro al ordenar de menor a mayor.",
        "views": {"num": "{4,6,8,10,12} → Promedio = 8", "geo": "Barras con línea verde de promedio", "txt": "El promedio nivela las barras a una misma altura"},
        "quick": {"q": "¿Cuál es la mediana (dato del centro) de {14, 9, 21, 11, 15}?", "opts": ["11", "14", "15", "21"], "ok": 1, "fb": "Ordenado: {9, 11, 14, 15, 21}. El centro es 14."},
    },
    {
        "id": "g6_eq_07", "grade": "6°", "tag": "Grado 6.° · Tema 7", "topic": "Balanza e Incógnitas", "xp": 75,
        "title": "7. Descubrir el Valor Oculto (x) con la Balanza", "sim_type": "equation",
        "params": {"a": 2, "b": 4, "c": 0, "d": 14, "x_test": 5},
        "concept": "Una ecuación es como una balanza: si quitas o divides lo mismo en ambos platillos, sigue nivelada y descubres cuánto vale x.",
        "views": {"num": "2x + 4 = 14 ⇒ x = 5", "geo": "Balanza nivelada horizontalmente", "txt": "Quita lo mismo de ambos lados para despejar x"},
        "quick": {"q": "En una balanza: 3x + 4 = 19. ¿Cuánto vale x?", "opts": ["3", "5", "7", "15"], "ok": 1, "fb": "3x = 19 - 4 = 15 ⇒ x = 5."},
    },

    # GRADO 7.° (7 MÓDULOS)
    {
        "id": "g7_prop_dir_01", "grade": "7°", "tag": "Grado 7.° · Tema 1", "topic": "Proporcionalidad Directa", "xp": 60,
        "title": "1. Proporcionalidad Directa y Ritmo Constante", "sim_type": "linear",
        "params": {"m": 2, "b": 0, "mode": "direct"},
        "concept": "Dos cantidades son directamente proporcionales si al duplicar una, la otra también se duplica. Su gráfica sale desde (0, 0).",
        "views": {"num": "y = k·x (si x=4, y=28 → k=7)", "geo": "Línea recta que arranca en (0, 0)", "txt": "Ambas cantidades crecen al mismo ritmo"},
        "quick": {"q": "Un carro recorre 135 km con 3 cargas. ¿Cuánto recorre con 7 cargas?", "opts": ["270 km", "315 km", "345 km", "405 km"], "ok": 1, "fb": "135 ÷ 3 = 45 km por carga. 45 × 7 = 315 km."},
    },
    {
        "id": "g7_eq_01", "grade": "7°", "tag": "Grado 7.° · Tema 2", "topic": "Ecuaciones", "xp": 65,
        "title": "2. Ecuaciones con Incógnitas en Ambos Lados", "sim_type": "equation",
        "params": {"a": 4, "b": 2, "c": 1, "d": 14, "x_test": 4},
        "concept": "Cuando hay x en ambos lados de la balanza (ax + b = cx + d), juntas las x en un platillo y los números sueltos en el otro.",
        "views": {"num": "4x + 2 = x + 14 ⇒ 3x = 12 ⇒ x = 4", "geo": "Balanza con cajas x en ambos lados", "txt": "Agrupa las x de un lado y los números del otro"},
        "quick": {"q": "¿Cuánto vale x en 4x - 7 = x + 11?", "opts": ["x = 4", "x = 6", "x = 9", "x = 18"], "ok": 1, "fb": "3x = 18 ⇒ x = 6."},
    },
    {
        "id": "g7_lin_01", "grade": "7°", "tag": "Grado 7.° · Tema 3", "topic": "Función Lineal", "xp": 70,
        "title": "3. Función Lineal: Inclinación y Punto de Inicio", "sim_type": "linear",
        "params": {"m": 2, "b": 3, "mode": "affine"},
        "concept": "En f(x) = mx + b, el número b indica dónde arranca la recta en el eje vertical y m indica cuánto sube por cada paso.",
        "views": {"num": "f(x) = 3x + 5 ⇒ f(4) = 17", "geo": "Recta que corta el eje vertical en (0, b)", "txt": "Valor inicial b más cobro m por cada unidad"},
        "quick": {"q": "En f(x) = 4x + 12, ¿qué indica el 12 en la gráfica?", "opts": ["Inclinación", "Corte en X", "Punto (0, 12) en Y", "Resultado"], "ok": 2, "fb": "Cuando x = 0, f(0) = 12, el corte con el eje Y."},
    },
    {
        "id": "g7_prop_graph_04", "grade": "7°", "tag": "Grado 7.° · Tema 4", "topic": "Proporcionalidad Inversa", "xp": 70,
        "title": "4. Proporcionalidad Inversa: Más Ayuda, Menos Tiempo", "sim_type": "linear",
        "params": {"m": 3, "b": 0, "mode": "inverse"},
        "concept": "En proporción inversa, al multiplicar las dos cantidades siempre da el mismo número (x · y = k). Si hay el doble de ayuda, tardan la mitad.",
        "views": {"num": "x · y = 60 ⇒ (3,20), (4,15), (6,10)", "geo": "Curva descendente en el plano", "txt": "A más equipos trabajando, menos tiempo tardan"},
        "quick": {"q": "6 impresoras 3D tardan 12 horas. ¿Cuántas horas tardan 9 impresoras?", "opts": ["6 h", "8 h", "15 h", "18 h"], "ok": 1, "fb": "6 × 12 = 72 horas-máquina. 72 ÷ 9 = 8 horas."},
    },
    {
        "id": "g7_area_var_05", "grade": "7°", "tag": "Grado 7.° · Tema 5", "topic": "Escala de Áreas", "xp": 75,
        "title": "5. Cómo Crece el Área al Ampliar una Figura", "sim_type": "rectangle",
        "params": {"width": 3, "height": 2, "scale": 3},
        "concept": "Si multiplicas los lados de una figura por k, su borde crece k veces, pero su área crece k² veces (por ejemplo, al duplicar lados el área se cuadruplica).",
        "views": {"num": "Si k = 3: Borde × 3, Área × 9", "geo": "Cuadrado 3×3 contiene 9 cuadros de 1×1", "txt": "Duplicar los lados cuadruplica el área"},
        "quick": {"q": "Un jardín mide 25 m² de área. Si duplicas largo y ancho (k = 2), ¿cuál es su nueva área?", "opts": ["50 m²", "75 m²", "100 m²", "200 m²"], "ok": 2, "fb": "25 × 2² = 25 × 4 = 100 m²."},
    },
    {
        "id": "g7_tri_comp_06", "grade": "7°", "tag": "Grado 7.° · Tema 6", "topic": "Figuras Compuestas", "xp": 75,
        "title": "6. Figuras Compuestas: Sumar Áreas por Partes", "sim_type": "triangle",
        "params": {"base": 8, "height": 4, "apex_offset": 2},
        "concept": "Cualquier figura compuesta se puede partir en rectángulos y triángulos sencillos para calcular cada área y sumarlas.",
        "views": {"num": "Área Total = Área Rectángulo + Área Triángulo", "geo": "Figura dividida en piezas simples", "txt": "Divide la figura en partes conocidas y suma"},
        "quick": {"q": "Pared rectangular de 8×5 m con techo triangular de base 8 m y altura 3 m. ¿Área total?", "opts": ["40 m²", "52 m²", "64 m²", "72 m²"], "ok": 1, "fb": "Rectángulo (40) + Triángulo (12) = 52 m²."},
    },
    {
        "id": "g7_stat_01", "grade": "7°", "tag": "Grado 7.° · Tema 7", "topic": "Probabilidad", "xp": 80,
        "title": "7. Promedio y Probabilidad Simple", "sim_type": "statistics",
        "params": {"d1": 6, "d2": 9, "d3": 5, "d4": 10, "d5": 10},
        "concept": "La probabilidad de que ocurra algo se calcula dividiendo los casos favorables entre el total de casos posibles.",
        "views": {"num": "P = 6 ÷ 24 = 0.25 = 25%", "geo": "Barras de frecuencia y espacio total", "txt": "Casos favorables dividido entre total de casos"},
        "quick": {"q": "En una bolsa hay 9 bolas verdes, 6 azules y 5 rojas. ¿Probabilidad % de sacar azul?", "opts": ["6%", "25%", "30%", "45%"], "ok": 2, "fb": "Total = 20. 6 ÷ 20 = 0.30 = 30%."},
    },

    # GRADOS 8.° A 11.° (BASE)
    {
        "id": "g8_lin_01", "grade": "8°", "tag": "Grado 8.° · Tema 1", "topic": "Pendiente", "xp": 75,
        "title": "1. Pendiente entre Dos Puntos", "sim_type": "linear", "params": {"m": 3, "b": -2, "mode": "affine"},
        "concept": "La pendiente m = (y₂ - y₁) ÷ (x₂ - x₁) mide qué tan inclinada está una recta.",
        "views": {"num": "m = (11 - 5) ÷ (4 - 2) = 3", "geo": "Escalón entre dos puntos de la recta", "txt": "Subida vertical dividida entre avance horizontal"},
        "quick": {"q": "Pendiente de la recta que pasa por (1, 3) y (4, 15):", "opts": ["3", "4", "5", "12"], "ok": 1, "fb": "(15 - 3) ÷ (4 - 1) = 4."},
    },
    {
        "id": "g8_eq_02", "grade": "8°", "tag": "Grado 8.° · Tema 2", "topic": "Paréntesis", "xp": 75,
        "title": "2. Ecuaciones con Paréntesis", "sim_type": "equation", "params": {"a": 3, "b": 6, "c": 0, "d": 21, "x_test": 5},
        "concept": "Multiplica el número de afuera por cada término dentro del paréntesis antes de despejar x.",
        "views": {"num": "3(x + 2) = 21 ⇒ 3x + 6 = 21 ⇒ x = 5", "geo": "Tres grupos iguales equilibran 21", "txt": "Expande el paréntesis y despeja x"},
        "quick": {"q": "Resuelve: 2(x + 4) = 18", "opts": ["4", "5", "7", "11"], "ok": 1, "fb": "x + 4 = 9 ⇒ x = 5."},
    },
    {
        "id": "g9_sys_01", "grade": "9°", "tag": "Grado 9.° · Tema 1", "topic": "Sistemas", "xp": 80,
        "title": "1. Punto donde se Cruzan Dos Rectas", "sim_type": "equation", "params": {"a": 5, "b": 4, "c": 2, "d": 19, "x_test": 5},
        "concept": "Iguala las dos expresiones lineales para descubrir el valor exacto de x donde coinciden.",
        "views": {"num": "5x + 4 = 2x + 19 ⇒ x = 5", "geo": "Cruce de dos rectas en el plano", "txt": "Momento exacto en que dos planes cuestan igual"},
        "quick": {"q": "¿Para qué x se igualan y = 3x + 2 y y = x + 10?", "opts": ["3", "4", "6", "8"], "ok": 1, "fb": "2x = 8 ⇒ x = 4."},
    },
    {
        "id": "g9_stat_02", "grade": "9°", "tag": "Grado 9.° · Tema 2", "topic": "Rango", "xp": 80,
        "title": "2. Dispersión y Rango de Datos", "sim_type": "statistics", "params": {"d1": 5, "d2": 8, "d3": 10, "d4": 12, "d5": 15},
        "concept": "El rango es la resta entre el dato más grande y el más pequeño.",
        "views": {"num": "Rango = 15 - 5 = 10", "geo": "Diferencia entre la barra más alta y la más baja", "txt": "Distancia entre extremos"},
        "quick": {"q": "Rango de {12, 28, 15, 9, 24}:", "opts": ["12", "16", "19", "28"], "ok": 2, "fb": "28 - 9 = 19."},
    },
    {
        "id": "g10_trig_01", "grade": "10°", "tag": "Grado 10.° · Tema 1", "topic": "Pitágoras", "xp": 85,
        "title": "1. Triángulo Rectángulo y Pitágoras", "sim_type": "triangle", "params": {"base": 8, "height": 6, "apex_offset": -4},
        "concept": "En un triángulo rectángulo, el cuadrado del lado largo (hipotenusa) es igual a la suma de los cuadrados de los otros dos lados.",
        "views": {"num": "c = √(6² + 8²) = 10", "geo": "Triángulo con esquina recta de 90°", "txt": "c² = a² + b²"},
        "quick": {"q": "Lados cortos de 5 cm y 12 cm. ¿Lado largo?", "opts": ["13 cm", "15 cm", "17 cm", "60 cm"], "ok": 0, "fb": "√(25 + 144) = 13 cm."},
    },
    {
        "id": "g10_lin_02", "grade": "10°", "tag": "Grado 10.° · Tema 2", "topic": "Recta", "xp": 85,
        "title": "2. Ecuación de la Recta", "sim_type": "linear", "params": {"m": 2, "b": 4, "mode": "affine"},
        "concept": "Toda recta inclinada se escribe como y = mx + b.",
        "views": {"num": "y = 2x + 4", "geo": "Recta en el plano", "txt": "Pendiente m e intercepto b"},
        "quick": {"q": "Si y = 5x - 3, ¿cuánto vale y si x = 4?", "opts": ["17", "20", "23", "12"], "ok": 0, "fb": "5(4) - 3 = 17."},
    },
    {
        "id": "g11_opt_01", "grade": "11°", "tag": "Grado 11.° · Tema 1", "topic": "Optimización", "xp": 90,
        "title": "1. Mayor Área con Borde Fijo", "sim_type": "rectangle", "params": {"width": 6, "height": 6, "scale": 1},
        "concept": "Con una cantidad fija de cerca, la forma rectangular que encierra más espacio siempre es un cuadrado.",
        "views": {"num": "Borde 24 → lado 6 → Área máx = 36", "geo": "Cuadrado de lado P/4", "txt": "La simetría logra la mayor área"},
        "quick": {"q": "Área máxima con 40 m de borde:", "opts": ["64 m²", "80 m²", "100 m²", "160 m²"], "ok": 2, "fb": "Lado = 10 m ⇒ Área = 100 m²."},
    },
    {
        "id": "g11_prob_02", "grade": "11°", "tag": "Grado 11.° · Tema 2", "topic": "Probabilidad", "xp": 90,
        "title": "2. Probabilidad y Porcentaje de Éxito", "sim_type": "proportion", "params": {"numerator": 3, "denominator": 10, "total": 100},
        "concept": "Divide los casos favorables entre el total de intentos y multiplica por 100.",
        "views": {"num": "18 ÷ 60 = 0.30 = 30%", "geo": "Cuadrícula de proporción", "txt": "Porcentaje esperado de aciertos"},
        "quick": {"q": "Si 18 de 60 pruebas salen bien, ¿porcentaje de éxito?", "opts": ["18%", "25%", "30%", "36%"], "ok": 2, "fb": "(18 ÷ 60) × 100 = 30%."},
    },
]

QUICK_TEST_BANK = {
    "6°": [
        {"q": "¿Qué porcentaje es la fracción 3/4?", "opts": ["34%", "50%", "75%", "80%"], "ok": 2},
        {"q": "Área de triángulo con base 8 cm y altura 5 cm:", "opts": ["13 cm²", "20 cm²", "40 cm²", "80 cm²"], "ok": 1},
        {"q": "Si x + 7 = 19, ¿cuánto vale x?", "opts": ["10", "12", "14", "26"], "ok": 1},
    ],
    "7°": [
        {"q": "Si 4 cuadernos valen $12.000, ¿cuánto valen 7?", "opts": ["$18.000", "$21.000", "$24.000", "$28.000"], "ok": 1},
        {"q": "Resuelve: 3x - 5 = 16", "opts": ["5", "7", "11", "21"], "ok": 1},
        {"q": "En f(x) = 2x + 5, ¿cuánto vale f(4)?", "opts": ["9", "11", "13", "18"], "ok": 2},
    ],
}

# --------------------------------------------------------------------------
# 5. DIBUJO DE SIMULADORES EN FLET CANVAS
# --------------------------------------------------------------------------
def build_canvas_shapes(sim_type: str, p: dict, w: float = 360, h: float = 210):
    shapes = [cv.Rect(x=0, y=0, width=w, height=h, paint=ft.Paint(color=BG_DARK))]

    if sim_type == "proportion":
        num = max(1, int(p.get("numerator", 3)))
        den = max(num, int(p.get("denominator", 4)))
        total = max(10, int(p.get("total", 80)))
        ratio = num / den
        pct = round(ratio * 100)
        part = round(total * ratio, 2)

        g_size = 135
        cell = g_size / 10
        sx, sy = 14, 38
        for i in range(100):
            col, row = i % 10, i // 10
            c = ACCENT_GREEN if i < pct else BG_PANEL
            shapes.append(cv.Rect(x=sx + col * cell + 1, y=sy + row * cell + 1, width=cell - 2, height=cell - 2, paint=ft.Paint(color=c)))

        ix = sx + g_size + 16
        shapes.append(cv.Text(x=ix, y=42, text=f"Razón: {num}/{den}", style=ft.TextStyle(size=14, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)))
        shapes.append(cv.Text(x=ix, y=68, text=f"Decimal: {ratio:.2f}", style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE)))
        shapes.append(cv.Text(x=ix, y=92, text=f"Porcentaje: {pct}%", style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN)))
        shapes.append(cv.Text(x=ix, y=118, text=f"{pct}% de {total} = {part}", style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER)))

        bw = max(90, w - ix - 14)
        shapes.append(cv.Rect(x=ix, y=146, width=bw, height=18, paint=ft.Paint(color=BG_PANEL)))
        shapes.append(cv.Rect(x=ix, y=146, width=bw * ratio, height=18, paint=ft.Paint(color=ACCENT_PRIMARY)))

    elif sim_type == "triangle":
        b = float(p.get("base", 10))
        ht = float(p.get("height", 6))
        off = float(p.get("apex_offset", 0))
        area = (b * ht) / 2
        sc = min((w - 80) / 18, (h - 70) / 12)
        bp, hp, op = b * sc, ht * sc, off * sc
        x1, y1 = w / 2 - bp / 2, h - 24
        x2, y2 = x1 + bp, y1
        x3 = max(20, min(w - 20, x1 + bp / 2 + op))
        y3 = y1 - hp

        shapes.append(cv.Line(x1=14, y1=y3, x2=w - 14, y2=y3, paint=ft.Paint(color=ACCENT_AMBER, stroke_width=1)))
        shapes.append(
            cv.Path(
                elements=[cv.Path.MoveTo(x1, y1), cv.Path.LineTo(x2, y2), cv.Path.LineTo(x3, y3), cv.Path.Close()],
                paint=ft.Paint(color=ACCENT_GREEN_BG, style=ft.PaintingStyle.FILL),
            )
        )
        shapes.append(
            cv.Path(
                elements=[cv.Path.MoveTo(x1, y1), cv.Path.LineTo(x2, y2), cv.Path.LineTo(x3, y3), cv.Path.Close()],
                paint=ft.Paint(color=ACCENT_GREEN, style=ft.PaintingStyle.STROKE, stroke_width=2.5),
            )
        )
        shapes.append(cv.Line(x1=x3, y1=y3, x2=x3, y2=y1, paint=ft.Paint(color=ACCENT_BLUE, stroke_width=2)))
        shapes.append(cv.Circle(x=x3, y=y3, radius=5, paint=ft.Paint(color=ACCENT_AMBER)))
        shapes.append(cv.Text(x=14, y=10, text=f"Base={b:.0f} | Altura={ht:.0f} | Área={area:.1f} cm²", style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)))

    elif sim_type == "rectangle":
        wv = float(p.get("width", 6))
        hv = float(p.get("height", 4))
        k = int(p.get("scale", 1))
        ew, eh = wv * k, hv * k
        perim, area = 2 * (ew + eh), ew * eh
        sc = min((w - 70) / 24, (h - 70) / 16)
        rw, rh = min(w - 40, ew * sc), min(h - 65, eh * sc)
        rx, ry = (w - rw) / 2, (h - rh) / 2 + 12

        shapes.append(cv.Rect(x=rx, y=ry, width=rw, height=rh, paint=ft.Paint(color="#172554", style=ft.PaintingStyle.FILL)))
        shapes.append(cv.Rect(x=rx, y=ry, width=rw, height=rh, paint=ft.Paint(color=ACCENT_BLUE, style=ft.PaintingStyle.STROKE, stroke_width=2.5)))
        if k > 1:
            for i in range(1, k):
                vx = rx + (rw / k) * i
                shapes.append(cv.Line(x1=vx, y1=ry, x2=vx, y2=ry + rh, paint=ft.Paint(color=ACCENT_AMBER, stroke_width=1)))
                hy = ry + (rh / k) * i
                shapes.append(cv.Line(x1=rx, y1=hy, x2=rx + rw, y2=hy, paint=ft.Paint(color=ACCENT_AMBER, stroke_width=1)))
        shapes.append(cv.Text(x=14, y=10, text=f"{ew:.0f}×{eh:.0f} (k={k}) | Borde={perim:.0f} | Área={area:.0f}", style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)))

    elif sim_type == "linear":
        m = float(p.get("m", 2))
        b = float(p.get("b", 0))
        mode = p.get("mode", "affine")
        ox, oy, u = 42, h - 26, 15
        shapes.append(cv.Line(x1=ox, y1=16, x2=ox, y2=h - 14, paint=ft.Paint(color=TEXT_SUB, stroke_width=1.5)))
        shapes.append(cv.Line(x1=20, y1=oy, x2=w - 16, y2=oy, paint=ft.Paint(color=TEXT_SUB, stroke_width=1.5)))

        elems = []
        if mode == "inverse":
            k = max(4, abs(m) * 4)
            x = 0.5
            first = True
            while x <= 16:
                y = k / x
                py = oy - y * u
                if py >= 24:
                    px = ox + x * u
                    elems.append(cv.Path.MoveTo(px, py) if first else cv.Path.LineTo(px, py))
                    first = False
                x += 0.3
            if elems:
                shapes.append(cv.Path(elements=elems, paint=ft.Paint(color=ACCENT_AMBER, style=ft.PaintingStyle.STROKE, stroke_width=2.5)))
            shapes.append(cv.Text(x=52, y=10, text=f"Inversa: x · y = {k:.0f}  ⇒  y = {k:.0f}/x", style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)))
        else:
            for x in range(0, 17):
                px = ox + x * u
                py = oy - (m * x + b) * u
                elems.append(cv.Path.MoveTo(px, py) if x == 0 else cv.Path.LineTo(px, py))
            shapes.append(cv.Path(elements=elems, paint=ft.Paint(color=ACCENT_BLUE, style=ft.PaintingStyle.STROKE, stroke_width=2.5)))
            shapes.append(cv.Circle(x=ox, y=oy - b * u, radius=4.5, paint=ft.Paint(color=ACCENT_GREEN)))
            sign = f"+ {b:.0f}" if b >= 0 else f"- {abs(b):.0f}"
            shapes.append(cv.Text(x=52, y=10, text=f"f(x) = {m:.0f}x {sign}  |  Inicio Y: (0, {b:.0f})", style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)))

    elif sim_type == "equation":
        a, b = int(p.get("a", 2)), int(p.get("b", 4))
        c, d = int(p.get("c", 0)), int(p.get("d", 14))
        xt = int(p.get("x_test", 5))
        lv, rv = a * xt + b, c * xt + d
        diff = lv - rv
        bal = diff == 0
        tilt = max(-18, min(18, diff * 2.0))
        cx, cy = w / 2, h / 2 + 24
        col = ACCENT_GREEN if bal else ACCENT_AMBER

        shapes.append(
            cv.Path(
                elements=[cv.Path.MoveTo(cx - 20, h - 16), cv.Path.LineTo(cx + 20, h - 16), cv.Path.LineTo(cx, cy), cv.Path.Close()],
                paint=ft.Paint(color="#475569"),
            )
        )
        lx, ly = cx - 105, cy - tilt
        rx, ry = cx + 105, cy + tilt
        shapes.append(cv.Line(x1=lx, y1=ly, x2=rx, y2=ry, paint=ft.Paint(color=col, stroke_width=4)))

        shapes.append(cv.Rect(x=lx - 46, y=ly - 32, width=92, height=28, paint=ft.Paint(color=BG_PANEL)))
        shapes.append(cv.Text(x=lx - 40, y=ly - 24, text=f"{a}x+{b} = {lv}", style=ft.TextStyle(size=11, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)))

        r_txt = f"{c}x+{d}={rv}" if c > 0 else f"{d} = {rv}"
        shapes.append(cv.Rect(x=rx - 46, y=ry - 32, width=92, height=28, paint=ft.Paint(color=BG_PANEL)))
        shapes.append(cv.Text(x=rx - 40, y=ry - 24, text=r_txt, style=ft.TextStyle(size=11, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)))

        top_msg = f"¡EQUILIBRADA! x = {xt}" if bal else f"Con x = {xt}: Izq ({lv}) vs Der ({rv})"
        shapes.append(cv.Text(x=14, y=10, text=top_msg, style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=col)))

    elif sim_type == "statistics":
        vals = [int(p.get(f"d{i}", i * 2 + 2)) for i in range(1, 6)]
        s = sum(vals)
        mean = round(s / 5, 2)
        mx = max(15, max(vals))
        bottom, top = h - 24, 38
        ch = bottom - top
        bw = 34
        sx = (w - 5 * (bw + 14)) / 2

        for idx, v in enumerate(vals):
            bh = (v / mx) * ch
            bx = sx + idx * (bw + 14)
            by = bottom - bh
            shapes.append(cv.Rect(x=bx, y=by, width=bw, height=bh, paint=ft.Paint(color=ACCENT_PRIMARY)))
            shapes.append(cv.Text(x=bx + 10, y=by - 16, text=str(v), style=ft.TextStyle(size=11, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)))
            shapes.append(cv.Text(x=bx + 8, y=bottom + 4, text=f"D{idx+1}", style=ft.TextStyle(size=10, color=TEXT_SUB)))

        my = bottom - (mean / mx) * ch
        shapes.append(cv.Line(x1=18, y1=my, x2=w - 18, y2=my, paint=ft.Paint(color=ACCENT_GREEN, stroke_width=2)))
        shapes.append(cv.Text(x=14, y=10, text=f"Datos: {vals} | Promedio = {mean}", style=ft.TextStyle(size=13, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN)))

    return shapes


def get_sliders_spec(sim_type: str, p: dict):
    return {
        "proportion": [
            ("numerator", "Parte (arriba)", 1, 20, p.get("numerator", 3)),
            ("denominator", "Total partes (abajo)", 1, 20, p.get("denominator", 4)),
            ("total", "Cantidad total", 20, 200, p.get("total", 80)),
        ],
        "triangle": [
            ("base", "Base (cm)", 4, 16, p.get("base", 10)),
            ("height", "Altura (cm)", 2, 10, p.get("height", 6)),
            ("apex_offset", "Inclinar punta", -6, 6, p.get("apex_offset", 0)),
        ],
        "rectangle": [
            ("width", "Largo", 2, 12, p.get("width", 6)),
            ("height", "Ancho", 2, 10, p.get("height", 4)),
            ("scale", "Ampliación (k)", 1, 3, p.get("scale", 1)),
        ],
        "linear": [
            ("m", "Ritmo / Inclinación (m)", 1, 8, p.get("m", 2)),
            ("b", "Punto de inicio (b)", -4, 8, p.get("b", 0)),
        ],
        "equation": [
            ("x_test", "Probar valor de x", 0, 15, p.get("x_test", 5)),
        ],
        "statistics": [
            ("d1", "Dato 1", 1, 20, p.get("d1", 4)),
            ("d2", "Dato 2", 1, 20, p.get("d2", 6)),
            ("d3", "Dato 3", 1, 20, p.get("d3", 8)),
            ("d4", "Dato 4", 1, 20, p.get("d4", 10)),
            ("d5", "Dato 5", 1, 20, p.get("d5", 12)),
        ],
    }.get(sim_type, [])


# --------------------------------------------------------------------------
# 6. APLICACIÓN PRINCIPAL FLET (MÓVIL ANDROID FIRST + PC)
# --------------------------------------------------------------------------
def main(page: ft.Page):
    page.title = "GeoMath Tech · Matemáticas y Geometría"
    page.bgcolor = BG_DARK
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 14
    page.window.width = 440
    page.window.height = 840

    state = {
        "profiles": {},
        "active_user": None,
        "custom_modules": [],
        "disabled_modules": [],
    }

    def load_data():
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                state.update(saved)
            except Exception:
                pass

    def save_data():
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(state, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    load_data()

    def get_all_modules():
        return BASE_MODULES + state.get("custom_modules", [])

    def get_grade_modules(grade: str, include_disabled: bool = False):
        all_m = get_all_modules()
        base_ids = GRADE_ROUTES.get(grade, GRADE_ROUTES["6°"])["module_ids"]
        custom_ids = [m["id"] for m in state.get("custom_modules", []) if m["grade"] == grade]
        ordered = [m for mid in (base_ids + custom_ids) for m in all_m if m["id"] == mid]
        if include_disabled:
            return ordered
        return [m for m in ordered if m["id"] not in state.get("disabled_modules", [])]

    def current_profile():
        uname = state.get("active_user")
        return state["profiles"].get(uname) if uname else None

    # ======================================================================
    # PANTALLA 1: CREADOR Y SELECTOR DE PERFILES
    # ======================================================================
    def show_profiles_screen():
        page.controls.clear()

        saved_cards = []
        for pname, pdata in state["profiles"].items():
            role_col = ACCENT_PURPLE if pdata["role"] in ("Profesor", "Creador") else ACCENT_GREEN

            def enter_prof(e, name=pname):
                state["active_user"] = name
                save_data()
                if state["profiles"][name]["role"] in ("Profesor", "Creador"):
                    show_teacher_panel()
                else:
                    show_student_home()

            def del_prof(e, name=pname):
                state["profiles"].pop(name, None)
                if state["active_user"] == name:
                    state["active_user"] = None
                save_data()
                show_profiles_screen()

            saved_cards.append(
                ft.Container(
                    bgcolor=BG_PANEL,
                    border_radius=12,
                    padding=12,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=2,
                                expand=True,
                                controls=[
                                    ft.Text(pdata["name"], size=15, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                    ft.Text(
                                        f"{pdata['role']} · Grado {pdata['grade']} · {pdata['group']} · ⚡ {pdata.get('xp', 0)}",
                                        size=12,
                                        color=role_col,
                                    ),
                                ],
                            ),
                            ft.Row(
                                spacing=6,
                                controls=[
                                    make_btn("Entrar", enter_prof, bgcolor=ACCENT_PRIMARY, color="white"),
                                    ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color=ACCENT_RED, on_click=del_prof),
                                ],
                            ),
                        ],
                    ),
                )
            )

        name_field = ft.TextField(label="Tu nombre", value="jhojan pasachoa", bgcolor=BG_PANEL, border_radius=10)
        role_dd = ft.Dropdown(
            label="¿Cómo vas a ingresar?",
            value="Estudiante",
            bgcolor=BG_PANEL,
            border_radius=10,
            options=[
                ft.dropdown.Option(key="Estudiante", text="Estudiante"),
                ft.dropdown.Option(key="Profesor", text="Profesor"),
                ft.dropdown.Option(key="Creador", text="Creador"),
            ],
        )
        grade_dd = ft.Dropdown(
            label="Grado",
            value="6°",
            bgcolor=BG_PANEL,
            border_radius=10,
            options=[ft.dropdown.Option(key=g, text=g) for g in ["6°", "7°", "8°", "9°", "10°", "11°"]],
        )
        group_field = ft.TextField(label="Grupo o curso", value="Grupo General", bgcolor=BG_PANEL, border_radius=10)

        def create_profile(e):
            n = (name_field.value or "Estudiante").strip()
            r = role_dd.value or "Estudiante"
            g = grade_dd.value or "6°"
            grp = (group_field.value or "Grupo General").strip()
            if n not in state["profiles"]:
                state["profiles"][n] = {
                    "name": n,
                    "role": r,
                    "grade": g,
                    "group": grp,
                    "xp": 0,
                    "mastered": [],
                    "failed": [],
                    "quick_done": False,
                    "quick_score": 0,
                }
            else:
                state["profiles"][n]["role"] = r
                state["profiles"][n]["grade"] = g
                state["profiles"][n]["group"] = grp
            state["active_user"] = n
            save_data()
            if r in ("Profesor", "Creador"):
                show_teacher_panel()
            else:
                show_student_home()

        sections = [
            ft.Container(
                bgcolor=BG_CARD,
                border_radius=16,
                padding=18,
                content=ft.Column(
                    spacing=10,
                    controls=[
                        ft.Row(
                            controls=[
                                ft.Container(
                                    bgcolor=ACCENT_PRIMARY,
                                    border_radius=10,
                                    padding=pad_hv(12, 6),
                                    content=ft.Text("Σ", size=20, weight=ft.FontWeight.BOLD, color="white"),
                                ),
                                ft.Column(
                                    spacing=0,
                                    controls=[
                                        ft.Text("GeoMath Tech", size=20, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                        ft.Text("Perfiles · Estudiantes, Profesores y Creador", size=12, color=TEXT_SUB),
                                    ],
                                ),
                            ]
                        ),
                        ft.Divider(color=BORDER_COL),
                        ft.Text("Crear o actualizar perfil", size=15, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                        name_field,
                        role_dd,
                        grade_dd,
                        group_field,
                        make_btn(
                            "Guardar perfil y entrar →",
                            create_profile,
                            bgcolor=ACCENT_GREEN,
                            color="#042f2e",
                            width=400,
                            height=44,
                        ),
                    ],
                ),
            )
        ]

        if saved_cards:
            sections.append(
                ft.Container(
                    bgcolor=BG_CARD,
                    border_radius=16,
                    padding=16,
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            ft.Text("Perfiles guardados en este dispositivo", size=14, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                            *saved_cards,
                        ],
                    ),
                )
            )

        page.add(ft.Column(spacing=14, controls=sections))
        page.update()

    # ======================================================================
    # PANTALLA 2: INICIO DEL ESTUDIANTE
    # ======================================================================
    def show_student_home():
        prof = current_profile()
        if not prof:
            show_profiles_screen()
            return

        page.controls.clear()
        grade = prof["grade"]
        route = GRADE_ROUTES.get(grade, GRADE_ROUTES["6°"])
        mods = get_grade_modules(grade)
        mastered_count = sum(1 for m in mods if m["id"] in prof["mastered"])

        def cycle_grade(e):
            order = ["6°", "7°", "8°", "9°", "10°", "11°"]
            idx = order.index(grade) if grade in order else 0
            prof["grade"] = order[(idx + 1) % len(order)]
            save_data()
            show_student_home()

        def logout(e):
            state["active_user"] = None
            save_data()
            show_profiles_screen()

        top_bar = ft.Container(
            bgcolor=BG_CARD,
            border_radius=14,
            padding=12,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Container(
                                bgcolor=ACCENT_PRIMARY,
                                border_radius=8,
                                padding=pad_hv(10, 4),
                                content=ft.Text("Σ", size=16, weight=ft.FontWeight.BOLD, color="white"),
                            ),
                            ft.Column(
                                spacing=0,
                                controls=[
                                    ft.Text("GeoMath Tech", size=15, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                    ft.Text(f"{prof['name']} · {prof['role']}", size=11, color=TEXT_SUB),
                                ],
                            ),
                        ],
                    ),
                    ft.Row(
                        spacing=4,
                        controls=[
                            ft.Container(
                                bgcolor=BG_PANEL,
                                border_radius=8,
                                padding=pad_hv(8, 6),
                                content=ft.Text(f"⚡ {prof['xp']}", size=12, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                            ),
                            make_btn(grade, cycle_grade, bgcolor=ACCENT_PRIMARY, color="white"),
                            ft.IconButton(icon=ft.Icons.LOGOUT, icon_color=ACCENT_RED, tooltip="Cambiar perfil", on_click=logout),
                        ],
                    ),
                ],
            ),
        )

        role_banner = []
        if prof["role"] in ("Profesor", "Creador"):
            role_banner.append(
                make_btn(
                    "← Volver al Panel de Profesor / Creador",
                    lambda e: show_teacher_panel(),
                    bgcolor=ACCENT_PURPLE,
                    color="white",
                    width=420,
                )
            )

        welcome_card = ft.Container(
            bgcolor=BG_CARD,
            border_radius=14,
            padding=14,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column(
                        spacing=2,
                        expand=True,
                        controls=[
                            ft.Text(f"Hola, {prof['name']}", size=17, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                            ft.Text(f"Grado {grade} · {prof['group']}", size=12, color=TEXT_SUB),
                        ],
                    ),
                    ft.Row(
                        spacing=6,
                        controls=[
                            ft.Container(
                                bgcolor=BG_PANEL,
                                border_radius=8,
                                padding=pad_hv(8, 6),
                                content=ft.Text(f"🏆 {mastered_count}/{len(mods)}", size=12, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                            ),
                            make_btn("🧪 Zona Libre", lambda e: show_free_zone(), bgcolor=ACCENT_PRIMARY, color="white"),
                        ],
                    ),
                ],
            ),
        )

        quick_msg = (
            f"Tu nivel inicial: {prof['quick_score']}/3 aciertos. Sigue avanzando en tu ruta."
            if prof.get("quick_done")
            else f"¿Quieres saber por dónde empezar en Grado {grade}? Haz una prueba rápida de 3 preguntas."
        )
        quick_card = ft.Container(
            bgcolor="#052e16",
            border_radius=12,
            padding=12,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text(quick_msg, size=12, color="#a7f3d0", expand=True),
                    make_btn("Medir mi nivel", lambda e: show_quick_level(), bgcolor=BG_PANEL, color="white"),
                ],
            ),
        )

        mod_widgets = []
        for idx, m in enumerate(mods, start=1):
            done = m["id"] in prof["mastered"]
            card_bg = ACCENT_GREEN_BG if done else BG_PANEL
            badge_bg = ACCENT_GREEN if done else ACCENT_PRIMARY
            badge_txt = "✓" if done else str(idx)

            mod_widgets.append(
                ft.Container(
                    bgcolor=card_bg,
                    border_radius=12,
                    padding=12,
                    on_click=lambda e, mod=m: show_module_detail(mod),
                    content=ft.Row(
                        spacing=12,
                        controls=[
                            ft.Container(
                                width=34,
                                height=34,
                                border_radius=17,
                                bgcolor=badge_bg,
                                alignment=center_align(),
                                content=ft.Text(badge_txt, size=14, weight=ft.FontWeight.BOLD, color="#042f2e" if done else "white"),
                            ),
                            ft.Column(
                                spacing=2,
                                expand=True,
                                controls=[
                                    ft.Text(f"{m['tag']} · {m['topic']} · +{m['xp']} pts", size=11, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN if done else ACCENT_BLUE),
                                    ft.Text(m["title"], size=14, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                    ft.Text("Completado · Toca para practicar otra variante" if done else "Disponible · Toca para abrir", size=11, color=TEXT_SUB),
                                ],
                            ),
                        ],
                    ),
                )
            )

        route_card = ft.Container(
            bgcolor=BG_CARD,
            border_radius=16,
            padding=16,
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Row(
                        spacing=6,
                        controls=[
                            ft.Container(
                                bgcolor=ACCENT_PRIMARY,
                                border_radius=6,
                                padding=pad_hv(8, 3),
                                content=ft.Text(f"Grado {grade}", size=11, weight=ft.FontWeight.BOLD, color="white"),
                            ),
                            ft.Container(
                                bgcolor=BG_PANEL,
                                border_radius=6,
                                padding=pad_hv(8, 3),
                                content=ft.Text(route["badge"], size=11, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                            ),
                        ],
                    ),
                    ft.Text(route["title"], size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                    ft.Text(route["purpose"], size=12, color=TEXT_SUB),
                    *mod_widgets,
                ],
            ),
        )

        page.add(ft.Column(spacing=12, controls=[top_bar, *role_banner, welcome_card, quick_card, route_card]))
        page.update()

    # ======================================================================
    # PANTALLA 3: DETALLE DE MÓDULO
    # ======================================================================
    def show_module_detail(mod: dict):
        prof = current_profile()
        page.controls.clear()

        sim_params = dict(mod["params"])
        ch_state = {"data": gen_challenge(mod["id"], mod if mod.get("is_custom") else None)}

        canvas_ctrl = cv.Canvas(
            shapes=build_canvas_shapes(mod["sim_type"], sim_params),
            width=float("inf"),
            height=210,
        )

        sliders = []
        for key, lbl, mn, mx, val in get_sliders_spec(mod["sim_type"], sim_params):
            val_txt = ft.Text(f"{lbl}: {val}", size=12, color=ACCENT_BLUE, weight=ft.FontWeight.BOLD)

            def on_slide(e, k=key, label_str=lbl, t_ctrl=val_txt):
                v = round(e.control.value)
                sim_params[k] = v
                t_ctrl.value = f"{label_str}: {v}"
                canvas_ctrl.shapes = build_canvas_shapes(mod["sim_type"], sim_params)
                page.update()

            sliders.append(
                ft.Column(
                    spacing=0,
                    controls=[
                        val_txt,
                        ft.Slider(min=mn, max=mx, divisions=int(mx - mn), value=val, on_change=on_slide),
                    ],
                )
            )

        quick_fb = ft.Text("", size=12, weight=ft.FontWeight.BOLD)
        quick_btns = []
        for idx, opt in enumerate(mod["quick"]["opts"]):
            def answer_quick(e, chosen=idx):
                if chosen == mod["quick"]["ok"]:
                    quick_fb.value = f"✓ ¡Bien! {mod['quick']['fb']}"
                    quick_fb.color = ACCENT_GREEN
                else:
                    quick_fb.value = "✕ Mira de nuevo el ejemplo de arriba e intenta otra opción."
                    quick_fb.color = ACCENT_RED
                page.update()

            quick_btns.append(
                make_btn(opt, answer_quick, bgcolor=BG_DARK, color=TEXT_MAIN)
            )

        prompt_txt = ft.Text(ch_state["data"]["prompt"], size=13, color=TEXT_MAIN)
        ans_input = ft.TextField(label=f"Tu respuesta ({ch_state['data']['unit'] or 'número'})", bgcolor=BG_DARK, border_radius=8)
        challenge_fb = ft.Text("", size=12, weight=ft.FontWeight.BOLD)

        def new_variant(e):
            ch_state["data"] = gen_challenge(mod["id"], mod if mod.get("is_custom") else None)
            prompt_txt.value = ch_state["data"]["prompt"]
            ans_input.label = f"Tu respuesta ({ch_state['data']['unit'] or 'número'})"
            ans_input.value = ""
            challenge_fb.value = ""
            page.update()

        def check_challenge(e):
            raw = (ans_input.value or "").strip().replace(",", ".")
            try:
                val = float(raw)
            except ValueError:
                challenge_fb.value = "Escribe un número válido para revisar."
                challenge_fb.color = ACCENT_AMBER
                page.update()
                return

            ch = ch_state["data"]
            if abs(val - ch["answer"]) <= 0.05:
                first = mod["id"] not in prof["mastered"]
                if first:
                    prof["mastered"].append(mod["id"])
                    prof["xp"] += mod["xp"]
                else:
                    prof["xp"] += 10
                if mod["id"] in prof["failed"]:
                    prof["failed"].remove(mod["id"])
                save_data()
                gain = mod["xp"] if first else 10
                challenge_fb.value = f"✓ ¡Excelente! (+{gain} pts) · {ch['explanation']}"
                challenge_fb.color = ACCENT_GREEN
            else:
                if mod["id"] not in prof["failed"]:
                    prof["failed"].append(mod["id"])
                    save_data()
                challenge_fb.value = f"✕ Aún no. Pista: {ch['hint']}"
                challenge_fb.color = ACCENT_RED
            page.update()

        page.add(
            ft.Column(
                spacing=12,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            make_btn("← Volver a mi ruta", lambda e: show_student_home(), bgcolor=BG_PANEL, color="white"),
                            ft.Text(f"+{mod['xp']} pts", size=13, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                        ],
                    ),
                    ft.Container(
                        bgcolor=BG_CARD,
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            spacing=8,
                            controls=[
                                ft.Text(f"{mod['tag']} · {mod['topic']}", size=11, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                ft.Text(mod["title"], size=17, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                ft.Text(mod["concept"], size=13, color=TEXT_SUB),
                                ft.Divider(color=BORDER_COL),
                                ft.Text("3 formas de entenderlo:", size=13, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                                ft.Container(bgcolor=BG_PANEL, border_radius=8, padding=8, content=ft.Text(f"• Con números: {mod['views']['num']}", size=12, color=TEXT_MAIN)),
                                ft.Container(bgcolor=BG_PANEL, border_radius=8, padding=8, content=ft.Text(f"• Con dibujo: {mod['views']['geo']}", size=12, color=TEXT_MAIN)),
                                ft.Container(bgcolor=BG_PANEL, border_radius=8, padding=8, content=ft.Text(f"• Con palabras: {mod['views']['txt']}", size=12, color=TEXT_MAIN)),
                            ],
                        ),
                    ),
                    ft.Container(
                        bgcolor=BG_CARD,
                        border_radius=14,
                        padding=12,
                        content=ft.Column(spacing=6, controls=[canvas_ctrl, *sliders]),
                    ),
                    ft.Container(
                        bgcolor=BG_PANEL,
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            spacing=8,
                            controls=[
                                ft.Text("Pregunta rápida", size=14, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                                ft.Text(mod["quick"]["q"], size=13, color=TEXT_MAIN),
                                ft.Row(wrap=True, spacing=6, controls=quick_btns),
                                quick_fb,
                            ],
                        ),
                    ),
                    ft.Container(
                        bgcolor=BG_PANEL,
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            spacing=8,
                            controls=[
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.Text("¡Tu turno! Reto final", size=14, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                        make_text_btn("↻ Otro ejemplo", new_variant),
                                    ],
                                ),
                                prompt_txt,
                                ans_input,
                                ft.Row(
                                    spacing=8,
                                    controls=[
                                        make_btn("Revisar", check_challenge, bgcolor=ACCENT_GREEN, color="#042f2e", expand=True),
                                        make_btn(
                                            "💡 Pista",
                                            lambda e: (setattr(challenge_fb, "value", f"💡 {ch_state['data']['hint']}"), setattr(challenge_fb, "color", ACCENT_AMBER), page.update()),
                                            bgcolor=BG_DARK,
                                            color="white",
                                        ),
                                    ],
                                ),
                                challenge_fb,
                            ],
                        ),
                    ),
                ],
            )
        )
        page.update()

    # ======================================================================
    # PANTALLA 4: ZONA LIBRE
    # ======================================================================
    def show_free_zone():
        page.controls.clear()
        labs = [
            ("proportion", "Porcentajes", {"numerator": 3, "denominator": 4, "total": 100}),
            ("triangle", "Triángulo", {"base": 10, "height": 6, "apex_offset": 0}),
            ("rectangle", "Rectángulo", {"width": 6, "height": 4, "scale": 1}),
            ("linear", "Rectas", {"m": 2, "b": 1, "mode": "affine"}),
            ("equation", "Balanza", {"a": 2, "b": 4, "c": 0, "d": 14, "x_test": 5}),
            ("statistics", "Barras", {"d1": 5, "d2": 8, "d3": 10, "d4": 12, "d5": 15}),
        ]

        canvas_ctrl = cv.Canvas(shapes=build_canvas_shapes("proportion", labs[0][2]), width=float("inf"), height=220)
        sliders_col = ft.Column(spacing=4)

        def load_sim(sim_type, defaults):
            p = dict(defaults)
            canvas_ctrl.shapes = build_canvas_shapes(sim_type, p)
            sliders_col.controls.clear()
            for key, lbl, mn, mx, val in get_sliders_spec(sim_type, p):
                t = ft.Text(f"{lbl}: {val}", size=12, color=ACCENT_BLUE, weight=ft.FontWeight.BOLD)

                def on_ch(e, k=key, l_str=lbl, txt=t):
                    v = round(e.control.value)
                    p[k] = v
                    txt.value = f"{l_str}: {v}"
                    canvas_ctrl.shapes = build_canvas_shapes(sim_type, p)
                    page.update()

                sliders_col.controls.append(
                    ft.Column(spacing=0, controls=[t, ft.Slider(min=mn, max=mx, divisions=int(mx - mn), value=val, on_change=on_ch)])
                )
            page.update()

        tab_btns = [
            make_btn(name, lambda e, st=stype, df=sdef: load_sim(st, df), bgcolor=BG_PANEL, color="white")
            for stype, name, sdef in labs
        ]

        page.add(
            ft.Column(
                spacing=12,
                controls=[
                    make_btn("← Volver", lambda e: show_student_home(), bgcolor=BG_PANEL, color="white"),
                    ft.Text("🧪 Zona Libre de Experimentos", size=18, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                    ft.Row(wrap=True, spacing=6, controls=tab_btns),
                    ft.Container(bgcolor=BG_CARD, border_radius=14, padding=12, content=ft.Column(controls=[canvas_ctrl, sliders_col])),
                ],
            )
        )
        load_sim("proportion", labs[0][2])

    # ======================================================================
    # PANTALLA 5: MEDIR MI NIVEL
    # ======================================================================
    def show_quick_level():
        prof = current_profile()
        grade = prof["grade"]
        qs = QUICK_TEST_BANK.get(grade, QUICK_TEST_BANK["6°"])
        page.controls.clear()

        groups = []
        q_cards = []
        for idx, item in enumerate(qs):
            rg = ft.RadioGroup(
                content=ft.Column(
                    spacing=4,
                    controls=[ft.Radio(value=str(i), label=opt) for i, opt in enumerate(item["opts"])],
                )
            )
            groups.append(rg)
            q_cards.append(
                ft.Container(
                    bgcolor=BG_PANEL,
                    border_radius=12,
                    padding=12,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Text(f"{idx + 1}. {item['q']}", size=13, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                            rg,
                        ],
                    ),
                )
            )

        def finish_quick(e):
            score = sum(1 for i, item in enumerate(qs) if groups[i].value == str(item["ok"]))
            prof["quick_done"] = True
            prof["quick_score"] = score
            save_data()
            show_student_home()

        page.add(
            ft.Column(
                spacing=12,
                controls=[
                    make_btn("← Volver", lambda e: show_student_home(), bgcolor=BG_PANEL, color="white"),
                    ft.Text(f"🧭 Medir mi nivel · Grado {grade}", size=18, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                    *q_cards,
                    make_btn("Guardar resultado", finish_quick, bgcolor=ACCENT_GREEN, color="#042f2e", width=400, height=44),
                ],
            )
        )
        page.update()

    # ======================================================================
    # PANTALLA 6: PANEL DE PROFESOR Y CREADOR
    # ======================================================================
    def show_teacher_panel():
        prof = current_profile()
        page.controls.clear()

        student_rows = []
        for pname, pdata in state["profiles"].items():
            if pdata["role"] == "Estudiante":
                failed_names = [m["title"] for m in get_all_modules() if m["id"] in pdata.get("failed", [])]
                warn_txt = f"Reforzar: {', '.join(failed_names)}" if failed_names else "Sin dificultades registradas"
                student_rows.append(
                    ft.Container(
                        bgcolor=BG_PANEL,
                        border_radius=10,
                        padding=10,
                        content=ft.Column(
                            spacing=2,
                            controls=[
                                ft.Text(f"{pdata['name']} · Grado {pdata['grade']} ({pdata['group']})", size=13, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                ft.Text(f"⚡ {pdata.get('xp', 0)} pts · Temas logrados: {len(pdata.get('mastered', []))}", size=12, color=ACCENT_GREEN),
                                ft.Text(warn_txt, size=11, color=ACCENT_AMBER if failed_names else TEXT_SUB),
                            ],
                        ),
                    )
                )
        if not student_rows:
            student_rows.append(ft.Text("Aún no hay perfiles de estudiantes registrados.", size=12, color=TEXT_SUB))

        c_grade = ft.Dropdown(
            label="Grado destino",
            value="6°",
            bgcolor=BG_PANEL,
            options=[ft.dropdown.Option(key=g, text=g) for g in ["6°", "7°", "8°", "9°", "10°", "11°"]],
        )
        c_title = ft.TextField(label="Título del nuevo tema", bgcolor=BG_PANEL)
        c_concept = ft.TextField(label="Explicación sencilla", multiline=True, min_lines=2, bgcolor=BG_PANEL)
        c_sim = ft.Dropdown(
            label="Simulador visual",
            value="proportion",
            bgcolor=BG_PANEL,
            options=[
                ft.dropdown.Option(key="proportion", text="Porcentajes y cuadrícula"),
                ft.dropdown.Option(key="triangle", text="Triángulo dinámico"),
                ft.dropdown.Option(key="rectangle", text="Rectángulo y área"),
                ft.dropdown.Option(key="linear", text="Gráfica de recta"),
                ft.dropdown.Option(key="equation", text="Balanza de ecuaciones"),
                ft.dropdown.Option(key="statistics", text="Gráfica de barras"),
            ],
        )
        c_prompt = ft.TextField(label="Enunciado del reto (se multiplicará dato × factor)", value="Calcula el resultado de aplicar la proporción", bgcolor=BG_PANEL)
        c_factor = ft.TextField(label="Factor multiplicador del reto", value="5", bgcolor=BG_PANEL)
        creator_msg = ft.Text("", size=12, weight=ft.FontWeight.BOLD)

        def save_custom_topic(e):
            title = (c_title.value or "").strip()
            if not title:
                creator_msg.value = "Escribe un título para el tema."
                creator_msg.color = ACCENT_RED
                page.update()
                return
            try:
                fac = int(c_factor.value or 5)
            except ValueError:
                fac = 5

            new_id = f"custom_{random.randint(1000, 9999)}"
            new_mod = {
                "id": new_id,
                "is_custom": True,
                "grade": c_grade.value or "6°",
                "tag": f"Grado {c_grade.value} · Tema Creado",
                "topic": "Actividad Docente",
                "xp": 70,
                "title": title,
                "sim_type": c_sim.value or "proportion",
                "params": {"numerator": 3, "denominator": 5, "total": 100, "base": 8, "height": 6, "width": 6, "height": 4, "scale": 1, "m": 2, "b": 1, "a": 2, "c": 0, "d": 14, "x_test": 5, "d1": 4, "d2": 6, "d3": 8, "d4": 10, "d5": 12},
                "concept": (c_concept.value or "Explora el simulador y resuelve el reto.").strip(),
                "views": {
                    "num": f"Factor aplicado = {fac}",
                    "geo": "Simulador interactivo en pantalla",
                    "txt": "Multiplica el dato base por el factor indicado",
                },
                "quick": {
                    "q": f"Si el dato base es 4 y el factor es {fac}, ¿cuál es el resultado?",
                    "opts": [str(4 + fac), str(4 * fac), str(4 * fac + 2), str(fac)],
                    "ok": 1,
                    "fb": f"4 × {fac} = {4 * fac}.",
                },
                "challenge_tpl": (c_prompt.value or "Calcula el valor final").strip(),
                "factor": fac,
                "unit": "",
            }
            state["custom_modules"].append(new_mod)
            save_data()
            c_title.value = ""
            c_concept.value = ""
            creator_msg.value = f"✓ Tema '{title}' agregado a Grado {c_grade.value}."
            creator_msg.color = ACCENT_GREEN
            page.update()

        toggle_items = []
        for g_check in ["6°", "7°"]:
            for m in get_grade_modules(g_check, include_disabled=True):
                active = m["id"] not in state.get("disabled_modules", [])

                def on_toggle(e, mid=m["id"]):
                    if e.control.value:
                        if mid in state["disabled_modules"]:
                            state["disabled_modules"].remove(mid)
                    else:
                        if mid not in state["disabled_modules"]:
                            state["disabled_modules"].append(mid)
                    save_data()

                toggle_items.append(
                    ft.Switch(label=f"[{g_check}] {m['title']}", value=active, on_change=on_toggle)
                )

        page.add(
            ft.Column(
                spacing=12,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(f"Panel {prof['role']}: {prof['name']}", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                            ft.Row(
                                spacing=6,
                                controls=[
                                    make_btn("Ver como Alumno", lambda e: show_student_home(), bgcolor=ACCENT_PRIMARY, color="white"),
                                    ft.IconButton(icon=ft.Icons.LOGOUT, icon_color=ACCENT_RED, on_click=lambda e: show_profiles_screen()),
                                ],
                            ),
                        ],
                    ),
                    ft.Container(
                        bgcolor=BG_CARD,
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            spacing=8,
                            controls=[
                                ft.Text("📊 Avance y dificultades de estudiantes", size=14, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                *student_rows,
                            ],
                        ),
                    ),
                    ft.Container(
                        bgcolor=BG_CARD,
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            spacing=8,
                            controls=[
                                ft.Text("➕ Creador de nuevos temas y retos", size=14, weight=ft.FontWeight.BOLD, color=ACCENT_GREEN),
                                c_grade,
                                c_title,
                                c_concept,
                                c_sim,
                                c_prompt,
                                c_factor,
                                make_btn("Publicar tema en la ruta", save_custom_topic, bgcolor=ACCENT_GREEN, color="#042f2e", width=400),
                                creator_msg,
                            ],
                        ),
                    ),
                    ft.Container(
                        bgcolor=BG_CARD,
                        border_radius=14,
                        padding=14,
                        content=ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text("🎛️ Activar o desactivar temas (6.° y 7.°)", size=14, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                                *toggle_items,
                            ],
                        ),
                    ),
                ],
            )
        )
        page.update()

    if current_profile():
        if current_profile()["role"] in ("Profesor", "Creador"):
            show_teacher_panel()
        else:
            show_student_home()
    else:
        show_profiles_screen()


if __name__ == "__main__":
    if hasattr(ft, "run"):
        ft.run(main)
    else:
        ft.app(main)