"""
============================================================================
GEOMATH TECH v6.0 — GRADO 9.° (MÓDULOS Y BATERÍA PROGRESIVA)
Alineado con los Derechos Básicos de Aprendizaje (DBA 1–9), MEN 2016.
============================================================================
"""

import random

MODULES_G9 = [
    {
        "id": "g9_sis_01",
        "grade": "9°",
        "tag": "Módulo 1 · Pensamiento Variacional",
        "dba_ref": "DBA 3 y 8 · Grado 9.° (MEN, 2016)",
        "topic": "Sistemas de ecuaciones lineales 2×2",
        "title": "Sistemas de Ecuaciones 2×2: Punto de Corte de Dos Rectas",
        "xp": 45,
        "sim_type": "balance_scale",
        "params": {"coef": 2, "x_val": 6, "extra": 4},
        "presets": [
            {"label": "2x + 4 = 16", "params": {"coef": 2, "x_val": 6, "extra": 4}},
            {"label": "3x + 3 = 18", "params": {"coef": 3, "x_val": 5, "extra": 3}},
        ],
        "explore": "Ajusta la balanza para resolver 2x + 4 = 16 (coeficiente 2, constante 4, x = 6).",
        "mission_check": lambda p: p.get("coef") == 2 and p.get("x_val") == 6,
        "context": "Resolver un sistema de dos ecuaciones lineales con dos incógnitas equivale a encontrar las coordenadas (x, y) donde se intersecan dos rectas en el plano.",
        "steps": [
            {"title": "Método de reducción (eliminación)", "detail": "Suma o resta ambas ecuaciones para cancelar una de las variables."},
            {"title": "Sustitución", "detail": "Reemplaza el valor hallado en una de las ecuaciones originales para calcular la segunda incógnita."},
        ],
        "rule": "Si x + y = S y x - y = D  →  2x = S + D.",
        "mistake": "Verifica que los valores (x, y) satisfagan ambas ecuaciones, no solo una.",
        "warmups": [
            {"q": "Si x + y = 12 y x - y = 2, ¿cuánto vale x?", "opts": ["5", "7", "10", "14"], "ok": 1, "fb": "Correcto: 2x = 14 → x = 7."},
            {"q": "En el sistema anterior (x = 7, x + y = 12), ¿cuánto vale y?", "opts": ["5", "7", "19", "2"], "ok": 0, "fb": "Exacto: 7 + 5 = 12 → y = 5."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "En el sistema x + y = 14 y x - y = 6, halla el valor de x:", "answer": 10, "unit": "", "hint": "Suma ambas ecuaciones: 2x = 20.", "explanation": "20 ÷ 2 = 10."},
            {"level": "Básico 2/6", "prompt": "En el mismo sistema (x + y = 14, x - y = 6), halla el valor de y:", "answer": 4, "unit": "", "hint": "10 + y = 14.", "explanation": "y = 14 - 10 = 4."},
            {"level": "Intermedio 3/6", "prompt": "Si 2x + y = 17 y x + y = 11, halla el valor de x:", "answer": 6, "unit": "", "hint": "Resta la segunda ecuación de la primera.", "explanation": "x = 17 - 11 = 6."},
            {"level": "Intermedio 4/6", "prompt": "Si 3x + 2y = 24 y y = 3, ¿cuánto vale x?", "answer": 6, "unit": "", "hint": "3x + 6 = 24 → 3x = 18.", "explanation": "18 ÷ 3 = 6."},
            {"level": "Aplicación 5/6", "prompt": "Entre motos (2 llantas) y carros (4 llantas) hay 10 vehículos y 32 llantas. ¿Cuántos carros hay?", "answer": 6, "unit": "carros", "hint": "m + c = 10 y 2m + 4c = 32.", "explanation": "2c = 12 → c = 6 carros."},
            {"level": "Aplicación 6/6", "prompt": "Dos entradas de cine y un combo cuestan $35.000; una entrada y un combo cuestan $23.000. ¿Cuánto cuesta cada entrada?", "answer": 12000, "unit": "$", "hint": "Resta ambos totales: 35.000 - 23.000.", "explanation": "Entrada = $12.000."},
        ],
    },
    {
        "id": "g9_cuad_02",
        "grade": "9°",
        "tag": "Módulo 2 · Pensamiento Variacional",
        "dba_ref": "DBA 7 y 8 · Grado 9.° (MEN, 2016)",
        "topic": "Función cuadrática y parábola",
        "title": "Función Cuadrática y = ax² + bx + c: Vértice y Raíces",
        "xp": 45,
        "sim_type": "proportion_graph",
        "params": {"k": 2, "x": 4, "inv": 0},
        "presets": [{"label": "Crecimiento", "params": {"k": 2, "x": 4, "inv": 0}}],
        "explore": "Explora la variación creciente en el primer cuadrante ajustando x = 6.",
        "mission_check": lambda p: p.get("x") == 6,
        "context": "Toda función cuadrática f(x) = ax² + bx + c (con a ≠ 0) describe una parábola simétrica respecto a un eje vertical que pasa por su vértice.",
        "steps": [
            {"title": "Coordenada X del vértice", "detail": "Se calcula mediante x_v = -b ÷ (2a). Luego se evalúa f(x_v) para obtener y_v."},
            {"title": "Factorización de raíces", "detail": "Para resolver x² + bx + c = 0, busca dos números que sumados den b y multiplicados den c."},
        ],
        "rule": "Vértice: x_v = -b / (2a)   ·   Si a > 0 abre hacia arriba (mínimo); si a < 0 abre hacia abajo (máximo).",
        "mistake": "No olvides el signo menos en la fórmula del vértice: x_v = -b / (2a).",
        "warmups": [
            {"q": "¿Cuál es la coordenada X del vértice de y = x² - 6x + 5?", "opts": ["-6", "3", "-3", "6"], "ok": 1, "fb": "Correcto: -(-6) ÷ 2(1) = 6 ÷ 2 = 3."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "Dada f(x) = x² - 4x + 7, calcula f(3):", "answer": 4, "unit": "", "hint": "9 - 12 + 7.", "explanation": "9 - 12 + 7 = 4."},
            {"level": "Básico 2/6", "prompt": "Halla la coordenada X del vértice de la parábola y = x² - 8x + 10:", "answer": 4, "unit": "", "hint": "-(-8) ÷ 2.", "explanation": "8 ÷ 2 = 4."},
            {"level": "Intermedio 3/6", "prompt": "¿Cuál es la raíz positiva de la ecuación x² - 25 = 0?", "answer": 5, "unit": "", "hint": "x² = 25.", "explanation": "x = 5 (y x = -5)."},
            {"level": "Intermedio 4/6", "prompt": "¿Cuál es la mayor de las dos soluciones de x² - 7x + 12 = 0?", "answer": 4, "unit": "", "hint": "(x - 3)(x - 4) = 0.", "explanation": "Las raíces son 3 y 4; la mayor es 4."},
            {"level": "Aplicación 5/6", "prompt": "El ingreso de una tienda es I(x) = -2x² + 20x. ¿Con qué cantidad x se logra el ingreso máximo?", "answer": 5, "unit": "u", "hint": "x_v = -20 ÷ (2 × -2).", "explanation": "-20 ÷ -4 = 5 unidades."},
            {"level": "Aplicación 6/6", "prompt": "En el problema anterior I(x) = -2x² + 20x, ¿cuál es ese ingreso máximo cuando x = 5?", "answer": 50, "unit": "", "hint": "-2(25) + 20(5).", "explanation": "-50 + 100 = 50."},
        ],
    },
    {
        "id": "g9_tal_03",
        "grade": "9°",
        "tag": "Módulo 3 · Pensamiento Espacial y Métrico",
        "dba_ref": "DBA 4, 5 y 6 · Grado 9.° (MEN, 2016)",
        "topic": "Teorema de Tales y cuerpos redondos",
        "title": "Semejanza (Teorema de Tales) y Volumen de Cono y Esfera",
        "xp": 45,
        "sim_type": "circle_pi",
        "params": {"r": 3},
        "presets": [
            {"label": "Radio 3 cm", "params": {"r": 3}},
            {"label": "Radio 6 cm", "params": {"r": 6}},
        ],
        "explore": "Ajusta el radio r = 6 cm para verificar el área circular de 113.04 cm².",
        "mission_check": lambda p: p.get("r") == 6,
        "context": "El teorema de Tales establece que rectas paralelas cortan segmentos proporcionales, lo que permite medir alturas inaccesibles mediante sombras y relacionar volúmenes de conos y cilindros.",
        "steps": [
            {"title": "Proporción de Tales", "detail": "En triángulos semejantes, la razón entre alturas iguales es igual a la razón entre sus sombras: H / S = h / s."},
            {"title": "Volumen del cono (π ≈ 3.14)", "detail": "Un cono ocupa exactamente la tercera parte de un cilindro de igual base y altura: V_cono = (3.14 × r² × h) ÷ 3."},
        ],
        "rule": "Tales: H / S = h / s   ·   Cono: V = (π · r² · h) ÷ 3.",
        "mistake": "No olvides dividir entre 3 al calcular el volumen de un cono o pirámide.",
        "warmups": [
            {"q": "Un cilindro tiene volumen 90 cm³. ¿Cuál es el volumen de un cono con el mismo radio y altura?", "opts": ["270 cm³", "45 cm³", "30 cm³", "60 cm³"], "ok": 2, "fb": "Correcto: 90 ÷ 3 = 30 cm³."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "Un bastón de 1.5 m proyecta sombra de 2 m. A la misma hora, un árbol proyecta sombra de 10 m. ¿Cuánto mide el árbol?", "answer": 7.5, "unit": "m", "hint": "1.5 × (10 ÷ 2).", "explanation": "1.5 × 5 = 7.5 m."},
            {"level": "Básico 2/6", "prompt": "Con π = 3.14, calcula el volumen de un cono de radio 3 cm y altura 4 cm:", "answer": 37.68, "unit": "cm³", "hint": "(3.14 × 9 × 4) ÷ 3.", "explanation": "3.14 × 12 = 37.68 cm³."},
            {"level": "Intermedio 3/6", "prompt": "En dos triángulos semejantes, los lados correspondientes miden 4 cm y 12 cm. Si el perímetro del pequeño es 15 cm, ¿cuál es el del grande?", "answer": 45, "unit": "cm", "hint": "Factor de semejanza k = 3.", "explanation": "15 × 3 = 45 cm."},
            {"level": "Intermedio 4/6", "prompt": "Con π = 3.14, calcula el volumen de una esfera de radio 3 cm usando V = (4/3) × π × r³:", "answer": 113.04, "unit": "cm³", "hint": "(4 ÷ 3) × 3.14 × 27 = 36 × 3.14.", "explanation": "36 × 3.14 = 113.04 cm³."},
            {"level": "Aplicación 5/6", "prompt": "Un edificio proyecta una sombra de 24 m mientras una señal de 2 m proyecta sombra de 3 m. ¿Cuál es la altura del edificio?", "answer": 16, "unit": "m", "hint": "(2 × 24) ÷ 3.", "explanation": "48 ÷ 3 = 16 m."},
            {"level": "Aplicación 6/6", "prompt": "Un vaso cónico tiene radio 3 cm y altura 10 cm (π = 3.14). ¿Cuántos cm³ de líquido puede contener?", "answer": 94.2, "unit": "cm³", "hint": "(3.14 × 9 × 10) ÷ 3.", "explanation": "3.14 × 30 = 94.2 cm³."},
        ],
    },
]


def gen_dynamic_g9(mod_id: str) -> dict:
    if mod_id == "g9_sis_01":
        x = random.randint(4, 12)
        y = random.randint(1, x - 1)
        return {
            "level": "Práctica dinámica",
            "prompt": f"Si x + y = {x + y} y x - y = {x - y}, ¿cuánto vale x?",
            "answer": x,
            "unit": "",
            "hint": "Suma ambas ecuaciones y divide entre 2.",
            "explanation": f"2x = {2 * x} → x = {x}.",
        }
    if mod_id == "g9_cuad_02":
        xv = random.randint(2, 7)
        b = 2 * xv
        return {
            "level": "Práctica dinámica",
            "prompt": f"Halla la coordenada X del vértice de la parábola y = x² - {b}x + 9:",
            "answer": xv,
            "unit": "",
            "hint": f"Calcula -(-{b}) ÷ 2.",
            "explanation": f"{b} ÷ 2 = {xv}.",
        }
    h = random.choice([3, 6, 9, 12])
    ans = round((3.14 * 4 * h) / 3, 2)
    return {
        "level": "Práctica dinámica",
        "prompt": f"Con π = 3.14, calcula el volumen de un cono de radio 2 cm y altura {h} cm:",
        "answer": ans,
        "unit": "cm³",
        "hint": f"(3.14 × 4 × {h}) ÷ 3.",
        "explanation": f"3.14 × 4 × {h // 3} = {ans} cm³.",
    }