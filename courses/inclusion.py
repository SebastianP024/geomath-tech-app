"""
============================================================================
GEOMATH TECH v6.0 — MÓDULO DE MATEMÁTICAS INCLUSIVAS Y MULTISENSORIALES
Enfoque DUA, apoyos visuales para discalculia/TDAH, celda Braille (fracciones
y combinatoria 2⁶) y geometría de rampas accesibles (NTC 4143).
============================================================================
"""

import random

INCLUSION_ROUTE = {
    "badge": "INCLUSIÓN Y ACCESIBILIDAD · ENFOQUE DUA",
    "title": "Matemáticas inclusivas, lectura multisensorial y diseño accesible",
    "purpose": (
        "Comprende conceptos numéricos y geométricos mediante apoyos visuales claros, "
        "patrones táctiles Braille y cálculo de rampas y espacios sin barreras."
    ),
}

INCLUSION_MODULES = [
    {
        "id": "inc_recta_01",
        "code": "I1",
        "stage": 1,
        "dba": "Apoyo DUA · Sentido numérico y recta (DBA 1 y 2)",
        "title": "Números con dirección y distancia al cero (Apoyo visual)",
        "summary": "Diferencia izquierda y derecha respecto al cero usando anclas visuales sin sobrecarga.",
        "sim_type": "recta_numerica",
        "sim_params": {"a": -4, "b": 4},
        "piar_guide": (
            "Sugerencia PIAR (Discalculia / TDAH): Activa 'Lienzo sin sobrecarga sensorial' en la pestaña "
            "Inclusión DUA. Señala primero el 0 como referencia antes de contar pasos a izquierda (-) o derecha (+)."
        ),
        "steps": [
            {
                "title": "1. El cero como punto de partida",
                "text": (
                    "En la recta numérica, el 0 es la referencia desde donde medimos. "
                    "Todo número a la derecha del 0 es positivo (+) y a la izquierda es negativo (-)."
                ),
                "trigger": {"label": "↳ Ver 0 y +5 en la recta", "params": {"a": 0, "b": 5}},
            },
            {
                "title": "2. Números opuestos: misma distancia, distinto sentido",
                "text": (
                    "El punto A = -4 está a 4 pasos a la izquierda del cero y B = +4 está a 4 pasos a la derecha. "
                    "Ambos tienen la misma distancia al cero: | -4 | = 4 y | +4 | = 4."
                ),
                "trigger": {"label": "↳ Probar opuestos (-4 y +4)", "params": {"a": -4, "b": 4}},
            },
            {
                "title": "3. Comparar dos números negativos",
                "text": (
                    "Entre -6 y -2, el mayor es el que queda más a la derecha en la recta. "
                    "Como -2 está más cerca del cero que -6, se cumple que -2 > -6."
                ),
                "trigger": {"label": "↳ Comparar -6 y -2", "params": {"a": -6, "b": -2}},
            },
        ],
    },
    {
        "id": "inc_braille_02",
        "code": "I2",
        "stage": 1,
        "dba": "Apoyo DUA · Fracciones, equivalencia y conteo",
        "title": "La celda Braille: fracciones y combinaciones en relieve",
        "summary": "Explora fracciones con denominador 6, simplificación y potencia 2⁶ en la matriz táctil.",
        "sim_type": "braille_patrones",
        "sim_params": {"p1": 1, "p2": 0, "p3": 0, "p4": 1, "p5": 0, "p6": 0, "letra": "C"},
        "piar_guide": (
            "Sugerencia PIAR (Discapacidad visual / Kinestésico): Pulsa los puntos 1 a 6 y escucha el detector "
            "en voz alta. Relaciona la matriz 3×2 con una cubeta de 6 espacios para concretar la noción de sexto (1/6)."
        ),
        "steps": [
            {
                "title": "1. Una matriz de 3 filas por 2 columnas",
                "text": (
                    "El sistema Braille organiza cada signo en 6 posiciones: 1, 2 y 3 a la izquierda; "
                    "4, 5 y 6 a la derecha. Cada punto activo se percibe en relieve al tacto."
                ),
                "trigger": {
                    "label": "↳ Ver letra A (1/6)",
                    "params": {"p1": 1, "p2": 0, "p3": 0, "p4": 0, "p5": 0, "p6": 0, "letra": "A"},
                },
            },
            {
                "title": "2. Fracciones y simplificación en la celda",
                "text": (
                    "Al activar los puntos 1 y 4 (letra C), tienes 2 puntos de 6 posibles: 2/6. "
                    "Dividiendo numerador y denominador entre 2, obtienes la fracción equivalente 1/3."
                ),
                "trigger": {
                    "label": "↳ Activar 2/6 = 1/3 (letra C)",
                    "params": {"p1": 1, "p2": 0, "p3": 0, "p4": 1, "p5": 0, "p6": 0, "letra": "C"},
                },
            },
            {
                "title": "3. ¿Por qué existen 64 signos distintos?",
                "text": (
                    "Cada punto tiene 2 estados posibles: relieve (1) o plano (0). "
                    "Multiplicando las opciones de los 6 lugares obtenemos 2 × 2 × 2 × 2 × 2 × 2 = 2⁶ = 64 signos."
                ),
                "trigger": {
                    "label": "↳ Ver signo # (4/6 = 2/3)",
                    "params": {"p1": 0, "p2": 0, "p3": 1, "p4": 1, "p5": 1, "p6": 1, "letra": "#"},
                },
            },
        ],
    },
    {
        "id": "inc_rampa_03",
        "code": "I3",
        "stage": 2,
        "dba": "Aplicación DUA · Proporcionalidad y triángulo rectángulo",
        "title": "Rampas accesibles (NTC 4143): pendiente segura y longitud",
        "summary": "Calcula la pendiente porcentual y el largo horizontal necesario para eliminar barreras.",
        "sim_type": "rampa_accesible",
        "sim_params": {"altura": 24, "largo": 300},
        "piar_guide": (
            "Sugerencia PIAR (Aula inclusiva): Mide un escalón real del colegio y verifica en el simulador "
            "qué longitud horizontal requiere una rampa segura del 8%."
        ),
        "steps": [
            {
                "title": "1. ¿Qué significa una pendiente del 8%?",
                "text": (
                    "Significa que por cada 100 cm (1 m) que avanzas en horizontal, subes 8 cm en vertical. "
                    "Se calcula dividiendo la altura (h) entre el largo horizontal (L) y multiplicando por 100."
                ),
                "trigger": {"label": "↳ Ver rampa óptima 8% (h=24, L=300)", "params": {"altura": 24, "largo": 300}},
            },
            {
                "title": "2. Riesgo de una rampa muy corta",
                "text": (
                    "Subir 40 cm en apenas 200 cm de largo produce una pendiente del 20%. "
                    "El ángulo es muy inclinado y resulta inseguro para desplazarse en silla de ruedas."
                ),
                "trigger": {"label": "↳ Simular rampa peligrosa 20%", "params": {"altura": 40, "largo": 200}},
            },
            {
                "title": "3. Calcular el largo mínimo necesario",
                "text": (
                    "Para cumplir el 8% óptimo (0.08), dividimos la altura entre 0.08. "
                    "Para h = 40 cm necesitamos L = 40 ÷ 0.08 = 500 cm (5 metros)."
                ),
                "trigger": {"label": "↳ Corregir a L = 500 cm (8%)", "params": {"altura": 40, "largo": 500}},
            },
        ],
    },
    {
        "id": "inc_giro_04",
        "code": "I4",
        "stage": 2,
        "dba": "Aplicación DUA · Círculo, diámetro y espacio de maniobra",
        "title": "Espacios sin barreras: radio y diámetro de giro en aula",
        "summary": "Aplica el diámetro y el área circular al diseño de pasillos y zonas de giro accesibles.",
        "sim_type": "circulo",
        "sim_params": {"radio": 3},
        "piar_guide": (
            "Sugerencia PIAR (Comprensión espacial): Usa escala 1 unidad = 25 cm. Radio 3 u = 75 cm; "
            "diámetro 6 u = 150 cm (1.50 m), el estándar de giro completo en silla de ruedas."
        ),
        "steps": [
            {
                "title": "1. Del radio de giro al diámetro completo",
                "text": (
                    "Para girar 360° sin chocar con los pupitres se requiere un círculo libre de 150 cm de diámetro. "
                    "Como D = 2·r, el radio mínimo es 75 cm."
                ),
                "trigger": {"label": "↳ Ver círculo radio 3 (D = 6)", "params": {"radio": 3}},
            },
            {
                "title": "2. Contorno libre (circunferencia)",
                "text": (
                    "El borde exterior mide C = 2 · π · r. Si el radio se duplica, "
                    "el diámetro y la longitud del contorno también se duplican."
                ),
                "trigger": {"label": "↳ Ampliar a radio 6 (D = 12)", "params": {"radio": 6}},
            },
        ],
    },
]

INCLUSION_EXERCISES = {
    "inc_recta_01": [
        {
            "prompt": "En la recta numérica, ¿cuál es la distancia al cero (valor absoluto) del punto A = -7?",
            "answer": 7,
            "unit": "unidades",
            "hint": "Cuenta los pasos desde -7 hasta 0; la distancia siempre es positiva.",
            "sim_params": {"a": -7, "b": 2},
        },
        {
            "prompt": "Si el punto A está en -4, ¿qué número es su opuesto (a la misma distancia del cero hacia la derecha)?",
            "answer": 4,
            "unit": "",
            "hint": "Mismo valor absoluto pero signo contrario.",
            "sim_params": {"a": -4, "b": 4},
        },
        {
            "prompt": "¿Cuántas unidades separan al punto A = -3 del punto B = +5?",
            "answer": 8,
            "unit": "unidades",
            "hint": "De -3 a 0 hay 3 pasos y de 0 a +5 hay 5 pasos: suma 3 + 5.",
            "sim_params": {"a": -3, "b": 5},
        },
        {
            "prompt": "Entre -8 y -3, escribe el número que está más a la derecha (el mayor):",
            "answer": -3,
            "unit": "",
            "hint": "En los negativos, el mayor es el más cercano al cero.",
            "sim_params": {"a": -8, "b": -3},
        },
        {
            "prompt": "Si estás en -5 y avanzas 9 unidades hacia la derecha, ¿a qué número llegas?",
            "answer": 4,
            "unit": "",
            "hint": "Calcula -5 + 9.",
            "sim_params": {"a": -5, "b": 4},
        },
    ],
    "inc_braille_02": [
        {
            "prompt": "Una celda Braille tiene 6 puntos. Si una letra usa 3 puntos, ¿qué porcentaje (%) está activo?",
            "answer": 50,
            "unit": "%",
            "hint": "3 de 6 es exactamente la mitad (3/6 = 1/2).",
            "sim_params": {"p1": 1, "p2": 1, "p3": 1, "p4": 0, "p5": 0, "p6": 0, "letra": "L"},
        },
        {
            "prompt": "La letra G activa 4 de 6 puntos (4/6). Al simplificar 4/6, ¿cuál es el nuevo numerador?",
            "answer": 2,
            "unit": "",
            "hint": "Divide 4 y 6 entre 2.",
            "sim_params": {"p1": 1, "p2": 1, "p3": 0, "p4": 1, "p5": 1, "p6": 0, "letra": "G"},
        },
        {
            "prompt": "¿Cuántas combinaciones distintas se forman en total en una celda Braille de 6 puntos (2⁶)?",
            "answer": 64,
            "unit": "signos",
            "hint": "Multiplica 2 × 2 × 2 × 2 × 2 × 2.",
            "sim_params": {"p1": 1, "p2": 1, "p3": 1, "p4": 1, "p5": 1, "p6": 1, "letra": "Todos"},
        },
        {
            "prompt": "Si en 2 celdas Braille se activan 3 puntos en la primera y 3 en la segunda, ¿cuántos puntos activos hay en total?",
            "answer": 6,
            "unit": "puntos",
            "hint": "Suma 3 + 3.",
            "sim_params": {"p1": 1, "p2": 1, "p3": 1, "p4": 0, "p5": 0, "p6": 0, "letra": "L"},
        },
        {
            "prompt": "La letra Q usa 5 de los 6 puntos. ¿Cuántos puntos quedan planos (sin relieve)?",
            "answer": 1,
            "unit": "punto",
            "hint": "Resta 6 - 5.",
            "sim_params": {"p1": 1, "p2": 1, "p3": 1, "p4": 1, "p5": 1, "p6": 0, "letra": "Q"},
        },
    ],
    "inc_rampa_03": [
        {
            "prompt": "Una rampa salva h = 24 cm con un largo L = 300 cm. ¿Cuál es su pendiente (%)?",
            "answer": 8,
            "unit": "%",
            "hint": "Calcula (24 ÷ 300) × 100.",
            "sim_params": {"altura": 24, "largo": 300},
        },
        {
            "prompt": "Para lograr el 8% óptimo en un escalón de h = 16 cm, ¿cuántos cm de largo horizontal (L) se requieren?",
            "answer": 200,
            "unit": "cm",
            "hint": "Divide 16 ÷ 0.08.",
            "sim_params": {"altura": 16, "largo": 200},
        },
        {
            "prompt": "Un acceso tiene h = 45 cm y L = 300 cm. Calcula su pendiente (%):",
            "answer": 15,
            "unit": "%",
            "hint": "Calcula (45 ÷ 300) × 100.",
            "sim_params": {"altura": 45, "largo": 300},
        },
        {
            "prompt": "Una rampa tiene pendiente del 10% y largo L = 400 cm. ¿Qué altura (h) en cm logra subir?",
            "answer": 40,
            "unit": "cm",
            "hint": "Calcula el 10% de 400: 400 × 0.10.",
            "sim_params": {"altura": 40, "largo": 400},
        },
        {
            "prompt": "Para subir h = 40 cm con pendiente segura del 8%, ¿cuántos cm de largo horizontal necesita la rampa?",
            "answer": 500,
            "unit": "cm",
            "hint": "Divide 40 ÷ 0.08.",
            "sim_params": {"altura": 40, "largo": 500},
        },
    ],
    "inc_giro_04": [
        {
            "prompt": "Si el radio de giro de una silla de ruedas es r = 75 cm, ¿cuál es el diámetro total necesario (en cm)?",
            "answer": 150,
            "unit": "cm",
            "hint": "El diámetro es el doble del radio: 2 × 75.",
            "sim_params": {"radio": 3},
        },
        {
            "prompt": "En un plano a escala, un círculo de giro tiene radio r = 4 unidades. ¿Cuánto mide su diámetro?",
            "answer": 8,
            "unit": "unidades",
            "hint": "Multiplica 2 × 4.",
            "sim_params": {"radio": 4},
        },
        {
            "prompt": "Usa π ≈ 3.14. Calcula la circunferencia (en m) de un círculo de radio r = 5 m:",
            "answer": 31.4,
            "unit": "m",
            "hint": "C = 2 × 3.14 × 5.",
            "sim_params": {"radio": 5},
        },
        {
            "prompt": "Un pasillo accesible mide mínimo 120 cm. Si un salón deja 180 cm libres, ¿cuántos cm sobran?",
            "answer": 60,
            "unit": "cm",
            "hint": "Resta 180 - 120.",
            "sim_params": {"radio": 4},
        },
        {
            "prompt": "Usa π ≈ 3.14. Calcula el área (en m²) de una zona circular de radio r = 2 m:",
            "answer": 12.56,
            "unit": "m²",
            "hint": "A = 3.14 × r² = 3.14 × 4.",
            "sim_params": {"radio": 2},
        },
    ],
}


def gen_inclusion_challenge(mod_id: str) -> dict:
    if mod_id == "inc_recta_01":
        a = random.randint(-9, -1)
        b = random.randint(1, 9)
        return {
            "prompt": f"¿Cuántas unidades separan al punto A = {a} del punto B = +{b}?",
            "answer": abs(a) + b,
            "unit": "unidades",
            "hint": f"Suma |{a}| + |{b}| = {abs(a)} + {b}.",
            "sim_params": {"a": a, "b": b},
        }
    if mod_id == "inc_braille_02":
        k = random.choice([1, 2, 3, 4, 5])
        return {
            "prompt": f"Si una celda Braille tiene {k} de 6 puntos activos, ¿cuántos puntos quedan planos?",
            "answer": 6 - k,
            "unit": "puntos",
            "hint": f"Resta 6 - {k}.",
            "sim_params": {f"p{i}": (1 if i <= k else 0) for i in range(1, 7)},
        }
    if mod_id == "inc_rampa_03":
        pct = random.choice([6, 8, 10])
        largo = random.choice([200, 300, 400, 500])
        altura = int((pct / 100.0) * largo)
        return {
            "prompt": f"Una rampa salva h = {altura} cm con largo L = {largo} cm. ¿Cuál es su pendiente (%)?",
            "answer": pct,
            "unit": "%",
            "hint": f"Calcula ({altura} ÷ {largo}) × 100.",
            "sim_params": {"altura": altura, "largo": largo},
        }
    r = random.randint(2, 7)
    return {
        "prompt": f"Si el radio de giro es r = {r} m, ¿cuánto mide su diámetro completo?",
        "answer": 2 * r,
        "unit": "m",
        "hint": f"D = 2 × {r}.",
        "sim_params": {"radio": r},
    }