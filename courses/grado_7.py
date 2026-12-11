"""
============================================================================
GEOMATH TECH v6.0 — CURRÍCULO COMPLETO DE GRADO 7.° (MEN / DBA)
10 guías interactivas (4 Etapa 1 + 6 Etapa 2), 50 ejercicios progresivos,
repaso diagnóstico y generador dinámico de variantes.
============================================================================
"""

import math
import random

GRADE_7_ROUTE = {
    "badge": "GRADO 7.° · PENSAMIENTO NUMÉRICO, ESPACIAL Y VARIACIONAL",
    "title": "Números racionales, plano cartesiano, transformaciones y proporcionalidad",
    "purpose": (
        "Domina operaciones con enteros y racionales, ubícate en los cuatro cuadrantes, "
        "aplica movimientos rígidos y escalas, y resuelve problemas de proporcionalidad directa e inversa."
    ),
}

GRADE_7_QUICK_TEST = [
    {
        "q": "¿Cuánto es (-6) - (-4)?",
        "options": ["-10", "-2", "+2"],
        "ans": 1,
        "exp": "Restar -4 equivale a sumar su opuesto (+4): -6 + 4 = -2.",
    },
    {
        "q": "¿En qué cuadrante del plano cartesiano está el punto P(-3, 5)?",
        "options": ["Cuadrante I", "Cuadrante II", "Cuadrante IV"],
        "ans": 1,
        "exp": "Tiene coordenada x negativa (-3) y coordenada y positiva (+5), lo que corresponde al Cuadrante II.",
    },
    {
        "q": "Si trasladas el punto A(2, 3) según el vector (+4, -1), ¿cuál es su nueva posición A'?",
        "options": ["(6, 2)", "(-2, 4)", "(6, 4)"],
        "ans": 0,
        "exp": "Sumamos componente a componente: (2 + 4, 3 - 1) = (6, 2).",
    },
    {
        "q": "Si amplías un cuadrado al doble de su lado (factor k = 2), ¿por cuánto se multiplica su área?",
        "options": ["Por 2", "Por 4", "Por 8"],
        "ans": 1,
        "exp": "Las longitudes crecen por k = 2, pero las áreas crecen por k² = 2² = 4.",
    },
    {
        "q": "¿Cuánto suman los ángulos internos de un pentágono (5 lados)?",
        "options": ["360°", "540°", "720°"],
        "ans": 1,
        "exp": "Se divide en (5 - 2) = 3 triángulos: 3 × 180° = 540°.",
    },
    {
        "q": "Si 4 obreros pintan un muro en 6 días, ¿cuántos días tardarán 8 obreros al mismo ritmo?",
        "options": ["12 días", "3 días", "4 días"],
        "ans": 1,
        "exp": "Es proporcionalidad inversa: al duplicar los obreros, el tiempo se reduce a la mitad (24 ÷ 8 = 3 días).",
    },
]

GRADE_7_MODULES = [
    # ----------------------------------------------------------------------
    # ETAPA 1 · CONCEPTOS PREVIOS Y FUNDAMENTOS VISUALES (4 GUÍAS)
    # ----------------------------------------------------------------------
    {
        "id": "g7_base_01",
        "code": "B1",
        "stage": 1,
        "dba": "Saberes previos · Números racionales (ℚ) y equivalencia",
        "title": "Fracciones positivas, negativas y decimales en la recta",
        "summary": "Representa fracciones propias e impropias como cociente decimal y compara su posición.",
        "sim_type": "fracciones",
        "sim_params": {"num": 6, "den": 4},
        "steps": [
            {
                "title": "1. Todo número racional es un cociente a/b",
                "text": (
                    "Un número racional se expresa como fracción a/b (con b ≠ 0) o como decimal exacto o periódico. "
                    "Por ejemplo, 3/4 = 0.75 y 6/4 = 1.5."
                ),
                "trigger": {"label": "↳ Ver 6/4 = 1.5 en barras", "params": {"num": 6, "den": 4}},
            },
            {
                "title": "2. Fracciones equivalentes y simplificación",
                "text": (
                    "Dos fracciones representan el mismo número racional cuando al multiplicar en cruz dan el mismo producto, "
                    "o al dividir numerador y denominador por su máximo común divisor (ej. 6/8 = 3/4)."
                ),
                "trigger": {"label": "↳ Probar equivalencia 6/8 = 3/4", "params": {"num": 6, "den": 8}},
            },
            {
                "title": "3. De número mixto a fracción impropia",
                "text": (
                    "Cuando el numerador supera al denominador, formamos enteros completos más una fracción propia: "
                    "7/4 = 1 entero y 3/4 = 1.75."
                ),
                "trigger": {"label": "↳ Ver 7/4 = 1 ¾", "params": {"num": 7, "den": 4}},
            },
        ],
    },
    {
        "id": "g7_base_02",
        "code": "B2",
        "stage": 1,
        "dba": "DBA 1 · Operaciones aditivas con números enteros (ℤ)",
        "title": "Suma y resta de enteros: movimientos y regla del opuesto",
        "summary": "Visualiza en la recta por qué restar un número negativo equivale a sumar su opuesto.",
        "sim_type": "enteros_operaciones",
        "sim_params": {"a": -3, "b": 5, "modo": 1},
        "steps": [
            {
                "title": "1. Sumar es desplazarse según el signo",
                "text": (
                    "Partimos del primer número (a). Si sumamos un positivo, avanzamos hacia la derecha; "
                    "si sumamos un negativo, retrocedemos hacia la izquierda."
                ),
                "trigger": {"label": "↳ Simular -3 + 5 = +2", "params": {"a": -3, "b": 5, "modo": 1}},
            },
            {
                "title": "2. ¿Qué ocurre al restar un número negativo?",
                "text": (
                    "Restar significa invertir el sentido del desplazamiento. Por eso, quitar una deuda (-4) "
                    "es equivalente a ganar (+4): 2 - (-4) = 2 + 4 = 6."
                ),
                "trigger": {"label": "↳ Ver 2 - (-4) = +6", "params": {"a": 2, "b": -4, "modo": 2}},
            },
            {
                "title": "3. Suma de dos números negativos",
                "text": (
                    "Cuando ambos tienen signo negativo, acumulamos desplazamientos hacia la izquierda: "
                    "-4 + (-3) = -7."
                ),
                "trigger": {"label": "↳ Ver -4 + (-3) = -7", "params": {"a": -4, "b": -3, "modo": 1}},
            },
        ],
    },
    {
        "id": "g7_base_03",
        "code": "B3",
        "stage": 1,
        "dba": "DBA 6 · Ubicación espacial en el plano cartesiano",
        "title": "Coordenadas (x, y) y los cuatro cuadrantes",
        "summary": "Identifica abscisas, ordenadas, signos por cuadrante y distancia a los ejes.",
        "sim_type": "plano_cartesiano",
        "sim_params": {"x": -4, "y": 3},
        "steps": [
            {
                "title": "1. Siempre primero x (horizontal), luego y (vertical)",
                "text": (
                    "Un par ordenado P(x, y) indica primero cuántos pasos moverse desde el origen (0, 0) "
                    "en horizontal (eje X) y luego cuántos pasos subir o bajar en vertical (eje Y)."
                ),
                "trigger": {"label": "↳ Ubicar P(4, 3) en Cuadrante I", "params": {"x": 4, "y": 3}},
            },
            {
                "title": "2. Los signos de cada cuadrante",
                "text": (
                    "Cuadrante I: (+, +) · Cuadrante II: (-, +) · Cuadrante III: (-, -) · Cuadrante IV: (+, -). "
                    "Si una coordenada vale 0, el punto queda sobre uno de los ejes."
                ),
                "trigger": {"label": "↳ Probar P(-4, 3) en Cuadrante II", "params": {"x": -4, "y": 3}},
            },
            {
                "title": "3. Cuadrantes III y IV",
                "text": (
                    "En el Cuadrante III ambos valores son negativos, como (-3, -4). En el Cuadrante IV "
                    "x es positivo y y es negativo, como (5, -2)."
                ),
                "trigger": {"label": "↳ Ver P(5, -2) en Cuadrante IV", "params": {"x": 5, "y": -2}},
            },
        ],
    },
    {
        "id": "g7_base_04",
        "code": "B4",
        "stage": 1,
        "dba": "DBA 2 · Razones, proporciones y porcentaje",
        "title": "Razón unitaria, constante de proporcionalidad y regla de tres",
        "summary": "Halla el valor por unidad (k = y/x) y escala cantidades manteniendo la proporción.",
        "sim_type": "proporcionalidad",
        "sim_params": {"unit_cost": 4, "cant": 5},
        "steps": [
            {
                "title": "1. ¿Qué es una razón y una proporción?",
                "text": (
                    "Una razón compara dos cantidades mediante cociente (y/x). Cuando dos razones son iguales "
                    "(y₁/x₁ = y₂/x₂), forman una proporción con constante k = y/x."
                ),
                "trigger": {"label": "↳ Ver k = 4 para 5 unidades", "params": {"unit_cost": 4, "cant": 5}},
            },
            {
                "title": "2. Reducción a la unidad",
                "text": (
                    "Si 3 cuadernos cuestan $18, primero hallas el valor de 1 cuaderno (18 ÷ 3 = 6) y luego "
                    "multiplicas por la cantidad deseada: 7 cuadernos cuestan 6 × 7 = $42."
                ),
                "trigger": {"label": "↳ Simular k = 6 y x = 7", "params": {"unit_cost": 6, "cant": 7}},
            },
        ],
    },
    # ----------------------------------------------------------------------
    # ETAPA 2 · GUÍAS DE APLICACIÓN Y ESTÁNDARES DBA DE GRADO 7.° (6 GUÍAS)
    # ----------------------------------------------------------------------
    {
        "id": "g7_app_05",
        "code": "G1",
        "stage": 2,
        "dba": "DBA 6 · Transformaciones rígidas: traslación y reflexión",
        "title": "Traslación por vector y reflexión (simetría axial)",
        "summary": "Desplaza y refleja figuras en el plano conservando su forma, lados y ángulos.",
        "sim_type": "transformaciones_2d",
        "sim_params": {"dx": 3, "dy": 2, "refl": 0},
        "steps": [
            {
                "title": "1. Traslación: deslizar sin girar",
                "text": (
                    "Al trasladar una figura por un vector (dx, dy), cada vértice (x, y) pasa a (x + dx, y + dy). "
                    "La figura mantiene exactamente el mismo tamaño y orientación."
                ),
                "trigger": {"label": "↳ Trasladar vector (+3, +2)", "params": {"dx": 3, "dy": 2, "refl": 0}},
            },
            {
                "title": "2. Reflexión respecto al eje Y (espejo vertical)",
                "text": (
                    "Al reflejar un punto (x, y) respecto al eje vertical Y, su altura y se mantiene igual "
                    "pero su coordenada x cambia de signo: (x, y) → (-x, y)."
                ),
                "trigger": {"label": "↳ Activar reflexión en eje Y", "params": {"dx": 0, "dy": 0, "refl": 1}},
            },
        ],
    },
    {
        "id": "g7_app_06",
        "code": "G2",
        "stage": 2,
        "dba": "DBA 6 · Rotaciones en el plano cartesiano",
        "title": "Rotación alrededor del origen (90°, 180° y 270°)",
        "summary": "Gira figuras respecto al origen (0, 0) y deduce el cambio de sus coordenadas.",
        "sim_type": "rotacion_2d",
        "sim_params": {"ang": 90},
        "steps": [
            {
                "title": "1. Giro de 90° en sentido antihorario",
                "text": (
                    "Al rotar 90° en sentido contrario a las manecillas del reloj alrededor del origen, "
                    "las coordenadas intercambian lugar y la primera cambia de signo: (x, y) → (-y, x)."
                ),
                "trigger": {"label": "↳ Rotar 90° antihorario", "params": {"ang": 90}},
            },
            {
                "title": "2. Giro de 180° (media vuelta)",
                "text": (
                    "Un giro de 180° lleva cada punto al cuadrante opuesto cambiando ambos signos: "
                    "(x, y) → (-x, -y)."
                ),
                "trigger": {"label": "↳ Rotar 180°", "params": {"ang": 180}},
            },
            {
                "title": "3. Giro de 270° antihorario (equivale a 90° horario)",
                "text": (
                    "Al girar 270° antihorario, la regla es (x, y) → (y, -x)."
                ),
                "trigger": {"label": "↳ Rotar 270°", "params": {"ang": 270}},
            },
        ],
    },
    {
        "id": "g7_app_07",
        "code": "G3",
        "stage": 2,
        "dba": "DBA 5 y 6 · Homotecias, escalas y razón de áreas",
        "title": "Homotecia y escalas: por qué el área crece como k²",
        "summary": "Compara el crecimiento lineal de los lados (k) con el crecimiento cuadrático del área (k²).",
        "sim_type": "homotecia",
        "sim_params": {"k": 2.0},
        "steps": [
            {
                "title": "1. Factor de escala k en lados y perímetro",
                "text": (
                    "Si aplicas una homotecia con factor k = 2 a un rectángulo de 4 × 3 (perímetro 14), "
                    "los nuevos lados miden 8 × 6 y el perímetro también se duplica a 28."
                ),
                "trigger": {"label": "↳ Ver factor k = 2.0", "params": {"k": 2.0}},
            },
            {
                "title": "2. El efecto cuadrático sobre el área (k²)",
                "text": (
                    "El rectángulo original tiene área 4 × 3 = 12 u². Al duplicar tanto el largo como el alto (k = 2), "
                    "caben 2 × 2 = 4 rectángulos originales adentro: Área nueva = 12 × 2² = 48 u²."
                ),
                "trigger": {"label": "↳ Reducir a la mitad (k = 0.5)", "params": {"k": 0.5}},
            },
        ],
    },
    {
        "id": "g7_app_08",
        "code": "G4",
        "stage": 2,
        "dba": "DBA 5 · Polígonos regulares, triangulación y ángulos internos",
        "title": "Suma de ángulos internos y diagonales en polígonos",
        "summary": "Deduce la fórmula (n - 2)·180° triangulando polígonos desde un vértice.",
        "sim_type": "poligono_regular",
        "sim_params": {"n": 5, "lado": 4},
        "steps": [
            {
                "title": "1. Triangulación desde un vértice",
                "text": (
                    "Desde un único vértice de un polígono de n lados podemos trazar (n - 3) diagonales "
                    "que dividen la figura exactamente en (n - 2) triángulos."
                ),
                "trigger": {"label": "↳ Triangular pentágono (n = 5)", "params": {"n": 5, "lado": 4}},
            },
            {
                "title": "2. Suma total y medida de cada ángulo regular",
                "text": (
                    "Como cada triángulo suma 180°, los ángulos internos del polígono suman (n - 2) × 180°. "
                    "En un hexágono regular (n = 6): 4 × 180° = 720°, y cada ángulo mide 720° ÷ 6 = 120°."
                ),
                "trigger": {"label": "↳ Ver hexágono regular (n = 6)", "params": {"n": 6, "lado": 4}},
            },
        ],
    },
    {
        "id": "g7_app_09",
        "code": "G5",
        "stage": 2,
        "dba": "DBA 4 y 5 · Áreas de figuras compuestas y sombreadas",
        "title": "Descomposición y sustracción de áreas en figuras planas",
        "summary": "Calcula superficies irregulares sumando partes simples o restando recortes.",
        "sim_type": "area_compuesta",
        "sim_params": {"ancho": 10, "alto": 6, "recorte": 4},
        "steps": [
            {
                "title": "1. Estrategia de resta de áreas",
                "text": (
                    "Cuando a una placa rectangular de 10 × 6 (área 60 u²) se le recorta una esquina triangular "
                    "de base 4 y altura 6 (área = 4 × 6 ÷ 2 = 12 u²), el área útil restante es 60 - 12 = 48 u²."
                ),
                "trigger": {"label": "↳ Ver placa 10×6 con recorte 4", "params": {"ancho": 10, "alto": 6, "recorte": 4}},
            },
            {
                "title": "2. Verificar con otro recorte",
                "text": (
                    "Siempre calcula primero el área de la figura envolvente completa y luego resta "
                    "el área exacta del hueco o recorte."
                ),
                "trigger": {"label": "↳ Probar placa 8×5 con recorte 2", "params": {"ancho": 8, "alto": 5, "recorte": 2}},
            },
        ],
    },
    {
        "id": "g7_app_10",
        "code": "G6",
        "stage": 2,
        "dba": "DBA 2 y 3 · Variación proporcional directa e inversa",
        "title": "Proporcionalidad directa vs. proporcionalidad inversa",
        "summary": "Distingue cuándo ambas magnitudes crecen juntas (y/x = k) y cuándo una sube mientras la otra baja (x·y = k).",
        "sim_type": "prop_directa_inversa",
        "sim_params": {"modo": 1, "x": 4},
        "steps": [
            {
                "title": "1. Proporcionalidad directa (cociente constante y/x = k)",
                "text": (
                    "Si 1 metro de tela cuesta $2, 4 metros cuestan $8 y 8 metros cuestan $16. "
                    "Al multiplicar una magnitud por 2, la otra también se multiplica por 2; su gráfica es una recta desde (0,0)."
                ),
                "trigger": {"label": "↳ Ver gráfica directa (y = 2x)", "params": {"modo": 1, "x": 4}},
            },
            {
                "title": "2. Proporcionalidad inversa (producto constante x · y = k)",
                "text": (
                    "Para recorrer 24 km: a 4 km/h tardas 6 horas (4 × 6 = 24), pero a 8 km/h tardas 3 horas (8 × 3 = 24). "
                    "Al duplicar la velocidad, el tiempo se divide entre 2."
                ),
                "trigger": {"label": "↳ Ver gráfica inversa (x · y = 24)", "params": {"modo": 2, "x": 4}},
            },
        ],
    },
]

GRADE_7_EXERCISES = {
    "g7_base_01": [
        {
            "prompt": "Expresa la fracción 3/4 como número decimal:",
            "answer": 0.75,
            "unit": "",
            "hint": "Divide 3 entre 4.",
            "sim_params": {"num": 3, "den": 4},
        },
        {
            "prompt": "Al simplificar 8/12 a su fracción irreducible, ¿cuál es el denominador?",
            "answer": 3,
            "unit": "",
            "hint": "Divide tanto 8 como 12 entre 4.",
            "sim_params": {"num": 8, "den": 12},
        },
        {
            "prompt": "¿A qué número decimal equivale la fracción impropia 9/4?",
            "answer": 2.25,
            "unit": "",
            "hint": "9/4 = 2 enteros y 1/4 = 2 + 0.25.",
            "sim_params": {"num": 9, "den": 4},
        },
        {
            "prompt": "Si 3/5 = x/20, ¿qué valor debe tener x para que sean fracciones equivalentes?",
            "answer": 12,
            "unit": "",
            "hint": "Como 20 es 5 × 4, multiplica el numerador 3 × 4.",
            "sim_params": {"num": 3, "den": 5},
        },
        {
            "prompt": "¿Cuántos cuartos (1/4) hay en total en el número mixto 2 ¾?",
            "answer": 11,
            "unit": "cuartos",
            "hint": "Multiplica 2 × 4 y suma los 3 cuartos adicionales.",
            "sim_params": {"num": 11, "den": 4},
        },
    ],
    "g7_base_02": [
        {
            "prompt": "Calcula el resultado de (-5) + 8:",
            "answer": 3,
            "unit": "",
            "hint": "Empieza en -5 y avanza 8 unidades hacia la derecha.",
            "sim_params": {"a": -5, "b": 8, "modo": 1},
        },
        {
            "prompt": "Calcula el resultado de 3 - (-4):",
            "answer": 7,
            "unit": "",
            "hint": "Restar -4 equivale a sumar +4: 3 + 4.",
            "sim_params": {"a": 3, "b": -4, "modo": 2},
        },
        {
            "prompt": "Un submarino está a -6 m y desciende 4 m más. ¿A qué profundidad queda (escribe el número entero)?",
            "answer": -10,
            "unit": "m",
            "hint": "Calcula -6 + (-4).",
            "sim_params": {"a": -6, "b": -4, "modo": 1},
        },
        {
            "prompt": "La temperatura pasó de -3 °C en la madrugada a +6 °C al mediodía. ¿Cuántos grados subió?",
            "answer": 9,
            "unit": "°C",
            "hint": "Calcula 6 - (-3) = 6 + 3.",
            "sim_params": {"a": 6, "b": -3, "modo": 2},
        },
        {
            "prompt": "Calcula (-7) - (-2):",
            "answer": -5,
            "unit": "",
            "hint": "-7 - (-2) = -7 + 2.",
            "sim_params": {"a": -7, "b": -2, "modo": 2},
        },
    ],
    "g7_base_03": [
        {
            "prompt": "En el punto P(-4, 5), ¿cuál es el valor de la coordenada y (ordenada)?",
            "answer": 5,
            "unit": "",
            "hint": "En P(x, y), el segundo número es y.",
            "sim_params": {"x": -4, "y": 5},
        },
        {
            "prompt": "¿A cuántas unidades de distancia del eje X se encuentra el punto Q(3, -4)?",
            "answer": 4,
            "unit": "unidades",
            "hint": "La distancia al eje X es el valor absoluto de y: |-4|.",
            "sim_params": {"x": 3, "y": -4},
        },
        {
            "prompt": "¿A cuántas unidades de distancia del eje Y se encuentra el punto R(-6, 2)?",
            "answer": 6,
            "unit": "unidades",
            "hint": "La distancia al eje Y es el valor absoluto de x: |-6|.",
            "sim_params": {"x": -6, "y": 2},
        },
        {
            "prompt": "¿Cuántas unidades separan en horizontal al punto A(-3, 2) del punto B(4, 2)?",
            "answer": 7,
            "unit": "unidades",
            "hint": "Ambos tienen altura y = 2; calcula |4 - (-3)| = 4 + 3.",
            "sim_params": {"x": 4, "y": 2},
        },
        {
            "prompt": "Un rectángulo tiene vértices en (0,0), (5,0), (5,3) y (0,3). ¿Cuál es su área en u²?",
            "answer": 15,
            "unit": "u²",
            "hint": "La base mide 5 y la altura mide 3: 5 × 3.",
            "sim_params": {"x": 5, "y": 3},
        },
    ],
    "g7_base_04": [
        {
            "prompt": "Si 4 lápices cuestan $12, ¿cuánto cuesta 1 lápiz (constante unitaria k)?",
            "answer": 3,
            "unit": "$",
            "hint": "Divide 12 ÷ 4.",
            "sim_params": {"unit_cost": 3, "cant": 4},
        },
        {
            "prompt": "Un automóvil recorre 150 km en 3 horas a velocidad constante. ¿Cuántos km recorrerá en 5 horas?",
            "answer": 250,
            "unit": "km",
            "hint": "En 1 hora recorre 150 ÷ 3 = 50 km; multiplica 50 × 5.",
            "sim_params": {"unit_cost": 5, "cant": 5},
        },
        {
            "prompt": "En un salón de 40 estudiantes, el 35% va en bicicleta. ¿Cuántos estudiantes van en bicicleta?",
            "answer": 14,
            "unit": "estudiantes",
            "hint": "Calcula (35 × 40) ÷ 100.",
            "sim_params": {"unit_cost": 4, "cant": 4},
        },
        {
            "prompt": "Si la razón entre niñas y niños en un club es 3 : 2 y hay 15 niñas, ¿cuántos niños hay?",
            "answer": 10,
            "unit": "niños",
            "hint": "3 × 5 = 15, así que multiplica 2 × 5.",
            "sim_params": {"unit_cost": 5, "cant": 2},
        },
        {
            "prompt": "Una receta para 4 personas usa 6 tazas de harina. ¿Cuántas tazas se necesitan para 6 personas?",
            "answer": 9,
            "unit": "tazas",
            "hint": "Por persona se usa 6 ÷ 4 = 1.5 tazas; multiplica 1.5 × 6.",
            "sim_params": {"unit_cost": 3, "cant": 6},
        },
    ],
    "g7_app_05": [
        {
            "prompt": "Al trasladar el punto A(1, 1) según el vector (+4, +3), ¿cuál es la nueva coordenada x'?",
            "answer": 5,
            "unit": "",
            "hint": "Suma 1 + 4.",
            "sim_params": {"dx": 4, "dy": 3, "refl": 0},
        },
        {
            "prompt": "Al trasladar el punto B(4, 1) según el vector (-2, +3), ¿cuál es la nueva coordenada y'?",
            "answer": 4,
            "unit": "",
            "hint": "Suma 1 + 3.",
            "sim_params": {"dx": -2, "dy": 3, "refl": 0},
        },
        {
            "prompt": "Si reflejas el punto C(3, 4) respecto al eje vertical Y, ¿cuál es su nueva coordenada x'?",
            "answer": -3,
            "unit": "",
            "hint": "La reflexión en el eje Y cambia el signo de x: (x, y) → (-x, y).",
            "sim_params": {"dx": 0, "dy": 0, "refl": 1},
        },
        {
            "prompt": "Un triángulo de perímetro 14 cm se traslada 5 unidades a la derecha. ¿Cuál es su nuevo perímetro en cm?",
            "answer": 14,
            "unit": "cm",
            "hint": "La traslación es un movimiento rígido: conserva intactas todas las medidas.",
            "sim_params": {"dx": 5, "dy": 0, "refl": 0},
        },
        {
            "prompt": "El punto P(-2, 5) se refleja respecto al eje Y y luego se traslada (+1, 0). ¿Cuál es su x final?",
            "answer": 3,
            "unit": "",
            "hint": "Al reflejar en Y pasa de -2 a +2; luego sumas +1.",
            "sim_params": {"dx": 0, "dy": 0, "refl": 1},
        },
    ],
    "g7_app_06": [
        {
            "prompt": "Al rotar el punto P(4, 1) un ángulo de 90° antihorario alrededor del origen, ¿cuál es su nueva coordenada x'?",
            "answer": -1,
            "unit": "",
            "hint": "Regla de 90° antihorario: (x, y) → (-y, x).",
            "sim_params": {"ang": 90},
        },
        {
            "prompt": "Al rotar el punto P(4, 1) un ángulo de 90° antihorario, ¿cuál es su nueva coordenada y'?",
            "answer": 4,
            "unit": "",
            "hint": "En (x, y) → (-y, x), la nueva y' toma el valor original de x.",
            "sim_params": {"ang": 90},
        },
        {
            "prompt": "Al rotar el punto Q(3, 2) un ángulo de 180° alrededor del origen, ¿cuál es su nueva coordenada x'?",
            "answer": -3,
            "unit": "",
            "hint": "Un giro de 180° cambia ambos signos: (x, y) → (-x, -y).",
            "sim_params": {"ang": 180},
        },
        {
            "prompt": "Al rotar el punto R(4, 3) un ángulo de 270° antihorario alrededor del origen, ¿cuál es su nueva coordenada y'?",
            "answer": -4,
            "unit": "",
            "hint": "Regla de 270° antihorario: (x, y) → (y, -x).",
            "sim_params": {"ang": 270},
        },
        {
            "prompt": "¿Cuántos grados debe girar una figura alrededor del origen para volver exactamente a su posición inicial?",
            "answer": 360,
            "unit": "°",
            "hint": "Una vuelta completa equivale a 360°.",
            "sim_params": {"ang": 0},
        },
    ],
    "g7_app_07": [
        {
            "prompt": "Un rectángulo de 4 × 3 se amplía con factor de homotecia k = 2. ¿Cuánto mide ahora su lado mayor?",
            "answer": 8,
            "unit": "u",
            "hint": "Multiplica el lado mayor (4) por k = 2.",
            "sim_params": {"k": 2.0},
        },
        {
            "prompt": "El rectángulo base tiene área 12 u². Si aplicas factor k = 2, ¿cuál es el área de la figura ampliada (en u²)?",
            "answer": 48,
            "unit": "u²",
            "hint": "Multiplica el área original por k²: 12 × 2² = 12 × 4.",
            "sim_params": {"k": 2.0},
        },
        {
            "prompt": "Si reduces el rectángulo de área 12 u² con factor k = 0.5, ¿cuál es su nueva área en u²?",
            "answer": 3,
            "unit": "u²",
            "hint": "Multiplica 12 × (0.5)² = 12 × 0.25.",
            "sim_params": {"k": 0.5},
        },
        {
            "prompt": "En un mapa a escala 1 : 100, un salón mide 6 cm de largo. ¿Cuántos metros mide en la realidad?",
            "answer": 6,
            "unit": "m",
            "hint": "6 cm × 100 = 600 cm = 6 metros.",
            "sim_params": {"k": 1.5},
        },
        {
            "prompt": "Si el perímetro de un triángulo es 15 cm y se amplía con factor k = 2.5, ¿cuál es el nuevo perímetro en cm?",
            "answer": 37.5,
            "unit": "cm",
            "hint": "El perímetro crece linealmente con k: 15 × 2.5.",
            "sim_params": {"k": 2.5},
        },
    ],
    "g7_app_08": [
        {
            "prompt": "¿En cuántos triángulos se divide un hexágono (6 lados) al trazar diagonales desde un vértice?",
            "answer": 4,
            "unit": "triángulos",
            "hint": "Aplica n - 2 = 6 - 2.",
            "sim_params": {"n": 6, "lado": 4},
        },
        {
            "prompt": "¿Cuánto suman en total los ángulos internos de un hexágono (en grados)?",
            "answer": 720,
            "unit": "°",
            "hint": "Multiplica (6 - 2) × 180° = 4 × 180°.",
            "sim_params": {"n": 6, "lado": 4},
        },
        {
            "prompt": "¿Cuánto mide cada ángulo interior de un pentágono regular (5 lados)?",
            "answer": 108,
            "unit": "°",
            "hint": "Divide la suma total (540°) entre 5 vértices.",
            "sim_params": {"n": 5, "lado": 4},
        },
        {
            "prompt": "¿Cuántas diagonales se pueden trazar desde un solo vértice de un octágono (8 lados)?",
            "answer": 5,
            "unit": "diagonales",
            "hint": "Desde un vértice no puedes trazar diagonal hacia sí mismo ni hacia sus 2 vecinos: n - 3 = 8 - 3.",
            "sim_params": {"n": 8, "lado": 3},
        },
        {
            "prompt": "Calcula el perímetro de un heptágono regular (7 lados) cuyo lado mide 6 cm:",
            "answer": 42,
            "unit": "cm",
            "hint": "Multiplica 7 × 6.",
            "sim_params": {"n": 7, "lado": 6},
        },
    ],
    "g7_app_09": [
        {
            "prompt": "A un rectángulo de 10 × 6 se le recorta un triángulo de base 4 y altura 6. ¿Qué área queda (en u²)?",
            "answer": 48,
            "unit": "u²",
            "hint": "Área rectángulo (60) menos área triángulo ((4×6)/2 = 12).",
            "sim_params": {"ancho": 10, "alto": 6, "recorte": 4},
        },
        {
            "prompt": "A un cuadrado de lado 8 cm se le recorta en el centro un cuadrado de lado 3 cm. ¿Cuál es el área sombreada (en cm²)?",
            "answer": 55,
            "unit": "cm²",
            "hint": "Resta 8² - 3² = 64 - 9.",
            "sim_params": {"ancho": 8, "alto": 8, "recorte": 3},
        },
        {
            "prompt": "Una figura en forma de L se forma uniendo un rectángulo de 6 × 2 y otro de 4 × 2. ¿Cuál es su área total en u²?",
            "answer": 20,
            "unit": "u²",
            "hint": "Suma ambas áreas: (6 × 2) + (4 × 2).",
            "sim_params": {"ancho": 8, "alto": 4, "recorte": 2},
        },
        {
            "prompt": "A una placa rectangular de 12 × 5 se le recorta una esquina triangular de base 4 y altura 5. Calcula el área útil (u²):",
            "answer": 50,
            "unit": "u²",
            "hint": "60 - (4 × 5 ÷ 2) = 60 - 10.",
            "sim_params": {"ancho": 12, "alto": 5, "recorte": 4},
        },
        {
            "prompt": "Calcula el área de un trapecio formado por un rectángulo de 5 × 4 y un triángulo lateral de base 3 y altura 4:",
            "answer": 26,
            "unit": "u²",
            "hint": "Suma 20 + (3 × 4 ÷ 2) = 20 + 6.",
            "sim_params": {"ancho": 8, "alto": 4, "recorte": 3},
        },
    ],
    "g7_app_10": [
        {
            "prompt": "En la relación directa y = 2x, si x = 7, ¿cuánto vale y?",
            "answer": 14,
            "unit": "",
            "hint": "Multiplica 2 × 7.",
            "sim_params": {"modo": 1, "x": 7},
        },
        {
            "prompt": "En proporcionalidad inversa con producto constante x · y = 24, si x = 6, ¿cuánto vale y?",
            "answer": 4,
            "unit": "",
            "hint": "Divide 24 ÷ 6.",
            "sim_params": {"modo": 2, "x": 6},
        },
        {
            "prompt": "3 llaves iguales llenan un tanque en 12 horas. ¿En cuántas horas lo llenarán 6 llaves iguales?",
            "answer": 6,
            "unit": "horas",
            "hint": "Proporcionalidad inversa: 3 × 12 = 36; divide 36 ÷ 6.",
            "sim_params": {"modo": 2, "x": 6},
        },
        {
            "prompt": "Si 5 cuadernos cuestan $20, ¿cuánto costarán 8 cuadernos del mismo tipo?",
            "answer": 32,
            "unit": "$",
            "hint": "Proporcionalidad directa: cada cuaderno vale $4, así que 4 × 8.",
            "sim_params": {"modo": 1, "x": 8},
        },
        {
            "prompt": "Para empacar 24 libros en cajas iguales: si pones 8 libros por caja, ¿cuántas cajas necesitas?",
            "answer": 3,
            "unit": "cajas",
            "hint": "Divide 24 ÷ 8.",
            "sim_params": {"modo": 2, "x": 8},
        },
    ],
}


def gen_grade_7_challenge(mod_id: str) -> dict:
    """Genera ejercicios dinámicos aleatorios para cualquiera de las 10 guías de Grado 7.°."""
    if mod_id == "g7_base_01":
        den = random.choice([2, 4, 5, 10])
        num = random.randint(1, den * 2 - 1)
        return {
            "prompt": f"Expresa la fracción {num}/{den} como número decimal:",
            "answer": round(num / den, 2),
            "unit": "",
            "hint": f"Divide {num} entre {den}.",
            "sim_params": {"num": num, "den": den},
        }
    if mod_id == "g7_base_02":
        a = random.randint(-6, 6)
        b = random.randint(-6, -1)
        return {
            "prompt": f"Calcula el resultado de ({a}) - ({b}):",
            "answer": a - b,
            "unit": "",
            "hint": f"Restar {b} equivale a sumar +{abs(b)}: {a} + {abs(b)}.",
            "sim_params": {"a": a, "b": b, "modo": 2},
        }
    if mod_id == "g7_base_03":
        x = random.choice([-6, -5, -4, -3, 3, 4, 5, 6])
        y = random.choice([-5, -4, -3, 3, 4, 5])
        return {
            "prompt": f"¿A cuántas unidades de distancia del eje Y se encuentra el punto P({x}, {y})?",
            "answer": abs(x),
            "unit": "unidades",
            "hint": f"La distancia al eje Y es |{x}| = {abs(x)}.",
            "sim_params": {"x": x, "y": y},
        }
    if mod_id == "g7_base_04":
        k = random.randint(3, 8)
        x = random.randint(3, 7)
        return {
            "prompt": f"Si cada artículo cuesta ${k}, ¿cuánto cuestan {x} artículos?",
            "answer": k * x,
            "unit": "$",
            "hint": f"Multiplica {k} × {x}.",
            "sim_params": {"unit_cost": k, "cant": x},
        }
    if mod_id == "g7_app_05":
        dx = random.randint(-3, 4)
        dy = random.randint(-2, 3)
        return {
            "prompt": f"Al trasladar el punto A(1, 1) con vector ({dx}, {dy}), ¿cuál es su nueva coordenada x'?",
            "answer": 1 + dx,
            "unit": "",
            "hint": f"Suma 1 + ({dx}).",
            "sim_params": {"dx": dx, "dy": dy, "refl": 0},
        }
    if mod_id == "g7_app_06":
        x = random.randint(2, 5)
        y = random.randint(1, 4)
        return {
            "prompt": f"Al rotar P({x}, {y}) un ángulo de 180° alrededor del origen, ¿cuál es su nueva coordenada x'?",
            "answer": -x,
            "unit": "",
            "hint": "Un giro de 180° invierte ambos signos: (x, y) → (-x, -y).",
            "sim_params": {"ang": 180},
        }
    if mod_id == "g7_app_07":
        k = random.choice([1.5, 2.0, 2.5])
        return {
            "prompt": f"Un rectángulo de área 12 u² se amplía con factor k = {k:g}. ¿Cuál es su nueva área en u²?",
            "answer": round(12 * k * k, 2),
            "unit": "u²",
            "hint": f"Multiplica 12 × ({k:g})² = 12 × {k*k:g}.",
            "sim_params": {"k": k},
        }
    if mod_id == "g7_app_08":
        n = random.choice([5, 6, 8, 9, 10])
        return {
            "prompt": f"¿Cuánto suman los ángulos internos de un polígono de {n} lados (en grados)?",
            "answer": (n - 2) * 180,
            "unit": "°",
            "hint": f"Aplica ({n} - 2) × 180°.",
            "sim_params": {"n": min(8, n), "lado": 4},
        }
    if mod_id == "g7_app_09":
        ancho = random.randint(8, 12)
        alto = random.choice([4, 6])
        recorte = random.choice([2, 4])
        ans = ancho * alto - (recorte * alto) / 2
        return {
            "prompt": f"A un rectángulo de {ancho} × {alto} se le recorta un triángulo de base {recorte} y altura {alto}. ¿Qué área queda (u²)?",
            "answer": ans,
            "unit": "u²",
            "hint": f"Resta ({ancho}×{alto}) - ({recorte}×{alto}÷2).",
            "sim_params": {"ancho": ancho, "alto": alto, "recorte": recorte},
        }
    x = random.choice([2, 3, 4, 6, 8])
    return {
        "prompt": f"En proporcionalidad inversa con x · y = 24, si x = {x}, ¿cuánto vale y?",
        "answer": 24 // x,
        "unit": "",
        "hint": f"Divide 24 ÷ {x}.",
        "sim_params": {"modo": 2, "x": x},
    }