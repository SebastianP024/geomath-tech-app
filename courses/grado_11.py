"""
============================================================================
GEOMATH TECH v6.0 — GRADO 11.° (MÓDULOS Y BATERÍA PROGRESIVA)
Alineado con los Derechos Básicos de Aprendizaje (DBA 1–9), MEN 2016.
============================================================================
"""

import random

MODULES_G11 = [
    {
        "id": "g11_opt_01",
        "grade": "11°",
        "tag": "Módulo 1 · Pensamiento Variacional",
        "dba_ref": "DBA 4 y 5 · Grado 11.° (MEN, 2016)",
        "topic": "Derivada, razón de cambio y optimización",
        "title": "Razón de Cambio Instantánea y Optimización Geométrica",
        "xp": 50,
        "sim_type": "grid_area",
        "params": {"w": 5, "h": 5, "skew": 0},
        "presets": [
            {"label": "Cuadrado óptimo 5×5", "params": {"w": 5, "h": 5, "skew": 0}},
            {"label": "Cuadrado óptimo 6×6", "params": {"w": 6, "h": 6, "skew": 0}},
        ],
        "explore": "Forma un cuadrado de 6 × 6 (perímetro 24) para maximizar el área en 36 u².",
        "mission_check": lambda p: p.get("w") == 6 and p.get("h") == 6,
        "context": "La derivada mide la pendiente de la recta tangente en cada punto de una curva y permite hallar valores máximos y mínimos donde f'(x) = 0.",
        "steps": [
            {"title": "Regla de la potencia", "detail": "Si f(x) = a·xⁿ, su derivada es f'(x) = a·n·xⁿ⁻¹."},
            {"title": "Optimización de área con perímetro fijo", "detail": "Entre todos los rectángulos de igual perímetro P, el que encierra mayor área es siempre un cuadrado de lado L = P ÷ 4."},
        ],
        "rule": "d/dx (xⁿ) = n·xⁿ⁻¹   ·   Área máxima con perímetro P: Lado = P ÷ 4.",
        "mistake": "Para hallar el lado del cuadrado óptimo divide el perímetro entre 4, no entre 2.",
        "warmups": [
            {"q": "Si f(x) = x³, ¿cuánto vale f'(2)?", "opts": ["6", "8", "12", "4"], "ok": 2, "fb": "Correcto: f'(x) = 3x² → 3(4) = 12."},
            {"q": "Para maximizar el área rectangular con 60 m de cerca, cada lado debe medir:", "opts": ["30 m", "15 m", "20 m", "10 m"], "ok": 1, "fb": "Exacto: 60 ÷ 4 = 15 m."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "Dada f(x) = 4x², calcula el valor de su derivada f'(3):", "answer": 24, "unit": "", "hint": "f'(x) = 8x; evalúa en x = 3.", "explanation": "8 × 3 = 24."},
            {"level": "Básico 2/6", "prompt": "Con 48 m de malla se cerca un corral rectangular de área máxima. ¿Cuánto mide cada lado?", "answer": 12, "unit": "m", "hint": "Divide 48 ÷ 4.", "explanation": "48 ÷ 4 = 12 m."},
            {"level": "Intermedio 3/6", "prompt": "¿Cuál es el área máxima (en m²) que puede encerrarse con 40 m de cerca?", "answer": 100, "unit": "m²", "hint": "Lado = 10 m; Área = 10 × 10.", "explanation": "10 × 10 = 100 m²."},
            {"level": "Intermedio 4/6", "prompt": "Dada f(x) = 2x³ - 5x + 1, calcula f'(2):", "answer": 19, "unit": "", "hint": "f'(x) = 6x² - 5; evalúa en x = 2.", "explanation": "6(4) - 5 = 24 - 5 = 19."},
            {"level": "Aplicación 5/6", "prompt": "La altura de un proyectil es h(t) = 20t - 5t². ¿En qué segundo t alcanza su altura máxima (donde h'(t) = 0)?", "answer": 2, "unit": "s", "hint": "h'(t) = 20 - 10t = 0.", "explanation": "10t = 20 → t = 2 segundos."},
            {"level": "Aplicación 6/6", "prompt": "La posición de un móvil es s(t) = 3t² + 4t (metros). ¿Cuál es su velocidad instantánea v(t) = s'(t) a los 5 segundos?", "answer": 34, "unit": "m/s", "hint": "v(t) = 6t + 4; evalúa en t = 5.", "explanation": "6(5) + 4 = 34 m/s."},
        ],
    },
    {
        "id": "g11_lim_02",
        "grade": "11°",
        "tag": "Módulo 2 · Pensamiento Numérico y Variacional",
        "dba_ref": "DBA 1, 2 y 3 · Grado 11.° (MEN, 2016)",
        "topic": "Límites y área bajo la curva",
        "title": "Límites Indeterminados 0/0 e Integral como Área",
        "xp": 50,
        "sim_type": "composite_polygon",
        "params": {"base": 6, "h_rect": 4, "h_tri": 4},
        "presets": [
            {"label": "Trapecio 6×4 + 4", "params": {"base": 6, "h_rect": 4, "h_tri": 4}},
        ],
        "explore": "Ajusta base = 8, rectángulo = 3 y triángulo = 4 para sumar un área bajo la curva de 40 u².",
        "mission_check": lambda p: p.get("base") == 8 and p.get("h_rect") == 3 and p.get("h_tri") == 4,
        "context": "Cuando un límite produce la forma indeterminada 0/0, factorizamos para simplificar la discontinuidad removible; por otro lado, la integral definida mide el área exacta bajo una función.",
        "steps": [
            {"title": "Factorización en límites 0/0", "detail": "Por ejemplo, (x² - 9) ÷ (x - 3) = (x + 3)(x - 3) ÷ (x - 3) = x + 3. Al tender x → 3, el límite es 6."},
            {"title": "Área bajo una recta", "detail": "El área entre x = 0 y x = b bajo f(x) = mx es el área de un triángulo de base b y altura m·b."},
        ],
        "rule": "lím(x→a) (x² - a²)/(x - a) = 2a   ·   ∫₀ᵇ k dx = k · b.",
        "mistake": "0/0 no significa que el límite sea cero ni que no exista: indica que debes simplificar algebraicamente.",
        "warmups": [
            {"q": "Calcula el límite cuando x → 4 de (x² - 16) ÷ (x - 4):", "opts": ["0", "4", "8", "16"], "ok": 2, "fb": "Correcto: simplifica a (x + 4) → 4 + 4 = 8."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "Calcula el límite cuando x → 5 de (x² - 25) ÷ (x - 5):", "answer": 10, "unit": "", "hint": "Factoriza (x + 5)(x - 5) ÷ (x - 5).", "explanation": "5 + 5 = 10."},
            {"level": "Básico 2/6", "prompt": "Calcula el área bajo la función constante y = 6 entre x = 1 y x = 5:", "answer": 24, "unit": "u²", "hint": "Base = 4, altura = 6.", "explanation": "4 × 6 = 24 u²."},
            {"level": "Intermedio 3/6", "prompt": "Calcula el límite cuando x → 2 de (x² + 3x - 10) ÷ (x - 2):", "answer": 7, "unit": "", "hint": "(x + 5)(x - 2) ÷ (x - 2) = x + 5.", "explanation": "2 + 5 = 7."},
            {"level": "Intermedio 4/6", "prompt": "Calcula el área bajo la recta y = 2x desde x = 0 hasta x = 4:", "answer": 16, "unit": "u²", "hint": "Triángulo de base 4 y altura 8: (4 × 8) ÷ 2.", "explanation": "32 ÷ 2 = 16 u²."},
            {"level": "Aplicación 5/6", "prompt": "Un móvil avanza a velocidad constante v = 12 m/s entre t = 2 s y t = 7 s. Calcula la distancia (área bajo la gráfica v-t):", "answer": 60, "unit": "m", "hint": "12 × (7 - 2).", "explanation": "12 × 5 = 60 metros."},
            {"level": "Aplicación 6/6", "prompt": "Calcula el límite cuando x → 6 de (x² - 36) ÷ (x - 6):", "answer": 12, "unit": "", "hint": "2 × 6.", "explanation": "6 + 6 = 12."},
        ],
    },
]


def gen_dynamic_g11(mod_id: str) -> dict:
    if mod_id == "g11_opt_01":
        lado = random.randint(6, 15)
        perim = lado * 4
        return {
            "level": "Práctica dinámica",
            "prompt": f"Con {perim} m de cerca se forma un rectángulo de área máxima. ¿Cuánto mide cada lado?",
            "answer": lado,
            "unit": "m",
            "hint": f"Divide {perim} ÷ 4.",
            "explanation": f"{perim} ÷ 4 = {lado} m.",
        }
    a = random.randint(3, 9)
    return {
        "level": "Práctica dinámica",
        "prompt": f"Calcula el límite cuando x → {a} de (x² - {a**2}) ÷ (x - {a}):",
        "answer": 2 * a,
        "unit": "",
        "hint": f"Factoriza como x + {a}.",
        "explanation": f"{a} + {a} = {2 * a}.",
    }