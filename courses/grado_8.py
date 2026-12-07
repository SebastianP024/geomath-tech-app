"""
============================================================================
GEOMATH TECH v6.0 — GRADO 8.° (MÓDULOS Y BATERÍA PROGRESIVA)
Alineado con los Derechos Básicos de Aprendizaje (DBA 1–9), MEN 2016.
============================================================================
"""

import math
import random

MODULES_G8 = [
    {
        "id": "g8_pit_01",
        "grade": "8°",
        "tag": "Módulo 1 · Pensamiento Espacial y Métrico",
        "dba_ref": "DBA 6 y 7 · Grado 8.° (MEN, 2016)",
        "topic": "Teorema de Pitágoras",
        "title": "Teorema de Pitágoras: Relación de Áreas en Triángulos Rectángulos",
        "xp": 40,
        "sim_type": "pythagoras_trig",
        "params": {"a": 3, "b": 4},
        "presets": [
            {"label": "Terna 3-4-5", "params": {"a": 3, "b": 4}},
            {"label": "Terna 6-8-10", "params": {"a": 6, "b": 8}},
            {"label": "Terna 5-12-13", "params": {"a": 5, "b": 12}},
        ],
        "explore": "Ajusta los catetos a = 6 y b = 8 para comprobar que la hipotenusa c vale 10.",
        "mission_check": lambda p: p.get("a") == 6 and p.get("b") == 8,
        "context": "En todo triángulo rectángulo, la suma de las áreas de los cuadrados construidos sobre los catetos es igual al área del cuadrado construido sobre la hipotenusa.",
        "steps": [
            {"title": "Identificar hipotenusa y catetos", "detail": "La hipotenusa (c) es siempre el lado más largo y está frente al ángulo recto de 90°. Los otros dos lados (a y b) son los catetos."},
            {"title": "Hallar la hipotenusa", "detail": "c = √(a² + b²). Por ejemplo, si a = 3 y b = 4, c = √(9 + 16) = √25 = 5."},
            {"title": "Hallar un cateto faltante", "detail": "a = √(c² - b²). Restamos al cuadrado de la hipotenusa el cuadrado del cateto conocido."},
        ],
        "rule": "c² = a² + b²   ·   c = √(a² + b²)   ·   a = √(c² - b²).",
        "mistake": "Para hallar un cateto se RESTA c² - b²; nunca sumes la hipotenusa al cuadrado con un cateto.",
        "warmups": [
            {"q": "Si los catetos miden 5 cm y 12 cm, ¿cuánto mide la hipotenusa?", "opts": ["17 cm", "13 cm", "15 cm", "60 cm"], "ok": 1, "fb": "Correcto: √(25 + 144) = √169 = 13 cm."},
            {"q": "Si la hipotenusa mide 10 m y un cateto 8 m, el otro cateto mide:", "opts": ["2 m", "6 m", "18 m", "12 m"], "ok": 1, "fb": "Exacto: √(100 - 64) = √36 = 6 m."},
        ],
        "exercises": [
            {"level": "Básico 1/8", "prompt": "Calcula la hipotenusa de un triángulo rectángulo con catetos 3 cm y 4 cm:", "answer": 5, "unit": "cm", "hint": "√(3² + 4²).", "explanation": "√(9 + 16) = 5 cm."},
            {"level": "Básico 2/8", "prompt": "Calcula la hipotenusa con catetos 6 m y 8 m:", "answer": 10, "unit": "m", "hint": "√(36 + 64).", "explanation": "√100 = 10 m."},
            {"level": "Básico 3/8", "prompt": "Calcula la hipotenusa con catetos 8 cm y 15 cm:", "answer": 17, "unit": "cm", "hint": "√(64 + 225) = √289.", "explanation": "√289 = 17 cm."},
            {"level": "Intermedio 4/8", "prompt": "La hipotenusa mide 13 cm y un cateto mide 5 cm. ¿Cuánto mide el otro cateto?", "answer": 12, "unit": "cm", "hint": "√(13² - 5²).", "explanation": "√(169 - 25) = √144 = 12 cm."},
            {"level": "Intermedio 5/8", "prompt": "La hipotenusa mide 25 m y un cateto mide 24 m. ¿Cuánto mide el otro cateto?", "answer": 7, "unit": "m", "hint": "√(625 - 576) = √49.", "explanation": "√49 = 7 m."},
            {"level": "Aplicación 6/8", "prompt": "Una escalera de 10 m se apoya a 6 m de la base de una pared. ¿A qué altura llega sobre la pared?", "answer": 8, "unit": "m", "hint": "√(10² - 6²).", "explanation": "√(100 - 36) = √64 = 8 m."},
            {"level": "Aplicación 7/8", "prompt": "Calcula la diagonal de un rectángulo de 9 cm de base por 12 cm de altura:", "answer": 15, "unit": "cm", "hint": "√(9² + 12²).", "explanation": "√(81 + 144) = √225 = 15 cm."},
            {"level": "Aplicación 8/8", "prompt": "Un bote navega 12 km al este y luego 16 km al norte. ¿A qué distancia en línea recta está del punto de partida?", "answer": 20, "unit": "km", "hint": "√(12² + 16²).", "explanation": "√(144 + 256) = √400 = 20 km."},
        ],
    },
    {
        "id": "g8_alg_02",
        "grade": "8°",
        "tag": "Módulo 2 · Pensamiento Variacional",
        "dba_ref": "DBA 3 y 9 · Grado 8.° (MEN, 2016)",
        "topic": "Productos notables y álgebra geométrica",
        "title": "Binomio al Cuadrado (a + b)² y Diferencia de Cuadrados",
        "xp": 40,
        "sim_type": "grid_area",
        "params": {"w": 6, "h": 6, "skew": 0},
        "presets": [
            {"label": "Cuadrado (4+2)²", "params": {"w": 6, "h": 6, "skew": 0}},
            {"label": "Cuadrado (5+3)²", "params": {"w": 8, "h": 8, "skew": 0}},
        ],
        "explore": "Forma un cuadrado de lado 7 (4 + 3) para visualizar su área total de 49 u².",
        "mission_check": lambda p: p.get("w") == 7 and p.get("h") == 7,
        "context": "Geométricamente, un cuadrado de lado (a + b) se divide en cuatro regiones: un cuadrado a², dos rectángulos ab y un cuadrado b².",
        "steps": [
            {"title": "Cuadrado de una suma", "detail": "(a + b)² = a² + 2ab + b²."},
            {"title": "Cuadrado de una diferencia", "detail": "(a - b)² = a² - 2ab + b²."},
            {"title": "Suma por diferencia (diferencia de cuadrados)", "detail": "(a + b)(a - b) = a² - b²."},
        ],
        "rule": "(a ± b)² = a² ± 2ab + b²   ·   (a + b)(a - b) = a² - b².",
        "mistake": "(a + b)² NO es igual a a² + b²; siempre incluye el doble producto 2ab.",
        "warmups": [
            {"q": "Al desarrollar (x + 4)², el término independiente es:", "opts": ["4", "8", "16", "2"], "ok": 2, "fb": "Correcto: 4² = 16."},
            {"q": "El producto (x + 6)(x - 6) equivale a:", "opts": ["x² - 12", "x² + 36", "x² - 36", "x² - 12x + 36"], "ok": 2, "fb": "Exacto: diferencia de cuadrados x² - 36."},
        ],
        "exercises": [
            {"level": "Básico 1/8", "prompt": "Evalúa (5 + 3)² usando a² + 2ab + b²:", "answer": 64, "unit": "", "hint": "25 + 30 + 9.", "explanation": "25 + 30 + 9 = 64."},
            {"level": "Básico 2/8", "prompt": "Evalúa (10 - 3)² usando a² - 2ab + b²:", "answer": 49, "unit": "", "hint": "100 - 60 + 9.", "explanation": "100 - 60 + 9 = 49."},
            {"level": "Básico 3/8", "prompt": "Calcula rápidamente 21² - 19² usando (21 + 19)(21 - 19):", "answer": 80, "unit": "", "hint": "40 × 2.", "explanation": "40 × 2 = 80."},
            {"level": "Intermedio 4/8", "prompt": "Si (x + 5)² = x² + kx + 25, ¿cuál es el valor del coeficiente k?", "answer": 10, "unit": "", "hint": "2 × 5 = 10.", "explanation": "k = 2(5) = 10."},
            {"level": "Intermedio 5/8", "prompt": "Si a + b = 10 y ab = 21, calcula el valor de a² + b²:", "answer": 58, "unit": "", "hint": "(a + b)² - 2ab = 100 - 42.", "explanation": "100 - 42 = 58."},
            {"level": "Intermedio 6/8", "prompt": "Si a - b = 4 y a + b = 9, calcula el valor de a² - b²:", "answer": 36, "unit": "", "hint": "Multiplica (a + b)(a - b).", "explanation": "9 × 4 = 36."},
            {"level": "Aplicación 7/8", "prompt": "Calcula mentalmente 52 × 48 usando (50 + 2)(50 - 2):", "answer": 2496, "unit": "", "hint": "2500 - 4.", "explanation": "50² - 2² = 2.500 - 4 = 2.496."},
            {"level": "Aplicación 8/8", "prompt": "Un terreno cuadrado de lado x aumenta 3 m por cada lado. Si su área crece en 39 m² [(x+3)² - x² = 39], ¿cuánto medía el lado x?", "answer": 5, "unit": "m", "hint": "6x + 9 = 39 → 6x = 30.", "explanation": "6x = 30 → x = 5 m."},
        ],
    },
    {
        "id": "g8_lin_03",
        "grade": "8°",
        "tag": "Módulo 3 · Pensamiento Variacional",
        "dba_ref": "DBA 8 y 9 · Grado 8.° (MEN, 2016)",
        "topic": "Función lineal y pendiente",
        "title": "Función Lineal y = mx + b: Pendiente e Intercepto",
        "xp": 40,
        "sim_type": "proportion_graph",
        "params": {"k": 3, "x": 4, "inv": 0},
        "presets": [
            {"label": "Pendiente m = 2", "params": {"k": 2, "x": 5, "inv": 0}},
            {"label": "Pendiente m = 5", "params": {"k": 5, "x": 3, "inv": 0}},
        ],
        "explore": "Configura modo directo (inv = 0) con k = 4 y x = 5 para visualizar y = 20.",
        "mission_check": lambda p: p.get("inv", 0) == 0 and p.get("k") == 4 and p.get("x") == 5,
        "context": "Una función lineal o afín tiene la forma y = mx + b, donde m es la pendiente (tasa de cambio constante) y b es el corte con el eje vertical Y.",
        "steps": [
            {"title": "Cálculo de la pendiente m", "detail": "Dados dos puntos (x₁, y₁) y (x₂, y₂), la pendiente es m = (y₂ - y₁) ÷ (x₂ - x₁)."},
            {"title": "Evaluación de la función", "detail": "Para hallar y dado un valor x, sustituye x en y = mx + b y opera."},
        ],
        "rule": "y = mx + b   ·   m = (y₂ - y₁) ÷ (x₂ - x₁).",
        "mistake": "En y = mx + b, m multiplica a x (es la inclinación), mientras que b es el valor inicial cuando x = 0.",
        "warmups": [
            {"q": "En la recta y = -2x + 7, ¿cuál es el intercepto con el eje Y?", "opts": ["-2", "7", "2", "-7"], "ok": 1, "fb": "Correcto: cuando x = 0, y = 7."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "Dada la función f(x) = 3x + 2, calcula f(4):", "answer": 14, "unit": "", "hint": "3(4) + 2.", "explanation": "12 + 2 = 14."},
            {"level": "Básico 2/6", "prompt": "Calcula la pendiente m de la recta que pasa por (1, 2) y (4, 11):", "answer": 3, "unit": "", "hint": "(11 - 2) ÷ (4 - 1).", "explanation": "9 ÷ 3 = 3."},
            {"level": "Intermedio 3/6", "prompt": "Una recta tiene pendiente m = 2 y pasa por (0, 5). ¿Cuál es el valor de y cuando x = 6?", "answer": 17, "unit": "", "hint": "y = 2(6) + 5.", "explanation": "12 + 5 = 17."},
            {"level": "Intermedio 4/6", "prompt": "¿Para qué valor de x la función y = 4x - 12 corta al eje X (es decir, y = 0)?", "answer": 3, "unit": "", "hint": "4x - 12 = 0.", "explanation": "4x = 12 → x = 3."},
            {"level": "Aplicación 5/6", "prompt": "Un taxi cobra $4.000 de banderazo inicial más $1.500 por kilómetro. ¿Cuánto cuesta un viaje de 8 km?", "answer": 16000, "unit": "$", "hint": "4.000 + 1.500(8).", "explanation": "4.000 + 12.000 = $16.000."},
            {"level": "Aplicación 6/6", "prompt": "Un tanque con 200 L de agua se vacía a razón de 15 L por minuto. ¿Cuántos litros quedan tras 6 minutos?", "answer": 110, "unit": "L", "hint": "200 - 15(6).", "explanation": "200 - 90 = 110 litros."},
        ],
    },
    {
        "id": "g8_sol_04",
        "grade": "8°",
        "tag": "Módulo 4 · Pensamiento Métrico",
        "dba_ref": "DBA 4 y 5 · Grado 8.° (MEN, 2016)",
        "topic": "Área superficial y volumen de sólidos",
        "title": "Área Total y Volumen de Prismas y Cilindros",
        "xp": 40,
        "sim_type": "prism_3d",
        "params": {"l": 4, "w": 3, "h": 3},
        "presets": [
            {"label": "Cubo 4×4×4", "params": {"l": 4, "w": 4, "h": 4}},
            {"label": "Prisma 5×3×2", "params": {"l": 5, "w": 3, "h": 2}},
        ],
        "explore": "Configura un prisma de largo 5, ancho 4 y alto 2 para obtener un volumen de 40 u³.",
        "mission_check": lambda p: p.get("l") == 5 and p.get("w") == 4 and p.get("h") == 2,
        "context": "Todo sólido recto cumple que su volumen es el área de su base multiplicada por su altura, mientras que su área superficial suma las áreas de todas sus caras exteriores.",
        "steps": [
            {"title": "Área superficial de un cubo", "detail": "Un cubo tiene 6 caras cuadradas iguales de área a², por lo que A_total = 6 × a²."},
            {"title": "Volumen del cilindro (π ≈ 3.14)", "detail": "La base es un círculo de área π·r², así que V = π × r² × h."},
        ],
        "rule": "Cubo: A_sup = 6a², V = a³   ·   Cilindro: V = 3.14 × r² × h.",
        "mistake": "No confundas volumen (espacio interior en cm³) con área superficial (material exterior en cm²).",
        "warmups": [
            {"q": "¿Cuál es el área superficial total de un cubo de arista 3 cm?", "opts": ["27 cm²", "54 cm²", "18 cm²", "36 cm²"], "ok": 1, "fb": "Correcto: 6 × 3² = 6 × 9 = 54 cm²."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "Calcula el área superficial de un cubo cuya arista mide 5 cm:", "answer": 150, "unit": "cm²", "hint": "6 × 5².", "explanation": "6 × 25 = 150 cm²."},
            {"level": "Básico 2/6", "prompt": "Con π = 3.14, calcula el volumen de un cilindro de radio 2 cm y altura 5 cm:", "answer": 62.8, "unit": "cm³", "hint": "3.14 × 2² × 5.", "explanation": "3.14 × 4 × 5 = 62.8 cm³."},
            {"level": "Intermedio 3/6", "prompt": "Calcula el área superficial de una caja cerrada de 4 cm × 3 cm × 2 cm:", "answer": 52, "unit": "cm²", "hint": "2(4×3 + 4×2 + 3×2).", "explanation": "2(12 + 8 + 6) = 52 cm²."},
            {"level": "Intermedio 4/6", "prompt": "Un cubo tiene área superficial de 96 cm². ¿Cuánto mide cada arista?", "answer": 4, "unit": "cm", "hint": "96 ÷ 6 = 16 → √16.", "explanation": "a² = 16 → a = 4 cm."},
            {"level": "Aplicación 5/6", "prompt": "Con π = 3.14, ¿cuántos cm³ caben en una lata cilíndrica de diámetro 10 cm y altura 10 cm?", "answer": 785, "unit": "cm³", "hint": "Radio = 5 cm → 3.14 × 25 × 10.", "explanation": "3.14 × 250 = 785 cm³."},
            {"level": "Aplicación 6/6", "prompt": "Un prisma triangular tiene base de triángulo de área 12 cm² y altura del prisma 9 cm. Calcula su volumen:", "answer": 108, "unit": "cm³", "hint": "Área_base × altura.", "explanation": "12 × 9 = 108 cm³."},
        ],
    },
]


def gen_dynamic_g8(mod_id: str) -> dict:
    if mod_id == "g8_pit_01":
        a, b = random.choice([(3, 4), (6, 8), (5, 12), (8, 15), (9, 12)])
        c = int(math.hypot(a, b))
        return {
            "level": "Práctica dinámica",
            "prompt": f"Calcula la hipotenusa de un triángulo rectángulo con catetos {a} cm y {b} cm:",
            "answer": c,
            "unit": "cm",
            "hint": f"Calcula √({a}² + {b}²).",
            "explanation": f"√({a**2} + {b**2}) = {c} cm.",
        }
    if mod_id == "g8_alg_02":
        a = random.randint(4, 9)
        b = random.randint(2, 5)
        ans = (a + b) ** 2
        return {
            "level": "Práctica dinámica",
            "prompt": f"Evalúa ({a} + {b})² usando a² + 2ab + b²:",
            "answer": ans,
            "unit": "",
            "hint": f"{a**2} + 2({a})({b}) + {b**2}.",
            "explanation": f"{a**2} + {2*a*b} + {b**2} = {ans}.",
        }
    if mod_id == "g8_lin_03":
        m = random.randint(2, 6)
        b = random.randint(1, 9)
        x = random.randint(2, 7)
        return {
            "level": "Práctica dinámica",
            "prompt": f"Dada la función lineal f(x) = {m}x + {b}, calcula f({x}):",
            "answer": m * x + b,
            "unit": "",
            "hint": f"Multiplica {m} × {x} y suma {b}.",
            "explanation": f"{m}({x}) + {b} = {m * x + b}.",
        }
    a = random.randint(2, 6)
    return {
        "level": "Práctica dinámica",
        "prompt": f"Calcula el área superficial total de un cubo de arista {a} cm:",
        "answer": 6 * (a**2),
        "unit": "cm²",
        "hint": f"6 × {a}².",
        "explanation": f"6 × {a**2} = {6 * (a**2)} cm².",
    }