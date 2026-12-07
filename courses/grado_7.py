"""
============================================================================
GEOMATH TECH v6.0 — GRADO 7.° (10 MÓDULOS · 100 EJERCICIOS PROGRESIVOS)
Alineado con los Derechos Básicos de Aprendizaje (DBA 1–9), MEN 2016.
============================================================================
"""

import random

MODULES_G7 = [
    # ----------------------------------------------------------------------
    # MÓDULO 1: OPERACIONES COMBINADAS CON ENTEROS
    # ----------------------------------------------------------------------
    {
        "id": "g7_ent_01",
        "grade": "7°",
        "tag": "Módulo 1 · Pensamiento Numérico",
        "dba_ref": "DBA 1 y 2 · Grado 7.° (MEN, 2016)",
        "topic": "Operaciones con números enteros",
        "title": "Multiplicación, División y Polinomios con Números Enteros",
        "xp": 35,
        "sim_type": "number_line",
        "params": {"a": -6, "b": 9},
        "presets": [
            {"label": "Suma (-7 + 11)", "params": {"a": -7, "b": 11}},
            {"label": "Resta (-4 - 5)", "params": {"a": -4, "b": -5}},
        ],
        "explore": "Ubica A = -8 y desplaza B = +11 para visualizar el resultado +3.",
        "mission_check": lambda p: p.get("a") == -8 and p.get("b") == 11,
        "context": (
            "En séptimo grado ampliamos el trabajo con enteros hacia productos, cocientes y operaciones "
            "combinadas respetando la jerarquía de signos y paréntesis."
        ),
        "steps": [
            {
                "title": "Ley de signos en multiplicación y división",
                "detail": "Signos iguales dan resultado positivo: (+)×(+) = (+) y (-)×(-) = (+). Signos diferentes dan negativo: (+)×(-) = (-) y (-)×(+) = (-).",
            },
            {
                "title": "Resta como suma del opuesto",
                "detail": "Restar un negativo equivale a sumar su positivo: a - (-b) = a + b. Por ejemplo: 6 - (-4) = 10.",
            },
            {
                "title": "Jerarquía de operaciones",
                "detail": "1) Paréntesis, 2) Potencias y raíces, 3) Multiplicaciones y divisiones de izquierda a derecha, 4) Sumas y restas.",
            },
        ],
        "rule": "(-) × (-) = (+)   ·   (-) × (+) = (-)   ·   a - (-b) = a + b.",
        "mistake": "En -5 × (-4) el resultado es +20, no -20: el producto de dos negativos siempre es positivo.",
        "warmups": [
            {
                "q": "¿Cuál es el resultado de (-7) × (-3)?",
                "opts": ["-21", "21", "-10", "10"],
                "ok": 1,
                "fb": "Correcto: menos por menos da más (21).",
            },
            {
                "q": "Calcula: 8 - (-5)",
                "opts": ["3", "-3", "13", "-13"],
                "ok": 2,
                "fb": "Exacto: 8 - (-5) = 8 + 5 = 13.",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Calcula: (-6) × (-5) =", "answer": 30, "unit": "", "hint": "Signos iguales multiplicados dan positivo.", "explanation": "(-6) × (-5) = +30."},
            {"level": "Básico 2/10", "prompt": "Calcula: (-36) ÷ 4 =", "answer": -9, "unit": "", "hint": "Negativo dividido entre positivo da negativo.", "explanation": "(-36) ÷ 4 = -9."},
            {"level": "Básico 3/10", "prompt": "Calcula: 12 - (-8) =", "answer": 20, "unit": "", "hint": "Restar -8 equivale a sumar +8.", "explanation": "12 + 8 = 20."},
            {"level": "Básico 4/10", "prompt": "Calcula: (-48) ÷ (-6) =", "answer": 8, "unit": "", "hint": "Negativo entre negativo da positivo.", "explanation": "(-48) ÷ (-6) = +8."},
            {"level": "Intermedio 5/10", "prompt": "Resuelve respetando jerarquía: (-4) × 5 + 12 =", "answer": -8, "unit": "", "hint": "Multiplica primero (-4) × 5 = -20, luego suma 12.", "explanation": "-20 + 12 = -8."},
            {"level": "Intermedio 6/10", "prompt": "Resuelve: (-3) × (-4) - 18 =", "answer": -6, "unit": "", "hint": "(-3)×(-4) = 12; luego resta 12 - 18.", "explanation": "12 - 18 = -6."},
            {"level": "Intermedio 7/10", "prompt": "Calcula: (-2)³ + 10 =", "answer": 2, "unit": "", "hint": "(-2)×(-2)×(-2) = -8.", "explanation": "-8 + 10 = 2."},
            {"level": "Aplicación 8/10", "prompt": "Un congelador baja su temperatura 3 °C cada hora. Si parte de 4 °C, ¿qué temperatura tendrá tras 5 horas?", "answer": -11, "unit": "°C", "hint": "Calcula 4 + 5 × (-3).", "explanation": "4 - 15 = -11 °C."},
            {"level": "Aplicación 9/10", "prompt": "En un juego, cada respuesta correcta suma 5 puntos y cada incorrecta resta 3. Si Ana acertó 6 y falló 4, ¿cuál es su puntaje?", "answer": 18, "unit": "pts", "hint": "Calcula 6(5) + 4(-3).", "explanation": "30 - 12 = 18 puntos."},
            {"level": "Aplicación 10/10", "prompt": "Resuelve: [(-15 + 3) ÷ (-4)] × (-2) =", "answer": -6, "unit": "", "hint": "-15 + 3 = -12; -12 ÷ (-4) = 3; 3 × (-2) = -6.", "explanation": "3 × (-2) = -6."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 2: NÚMEROS RACIONALES Y OPERACIONES
    # ----------------------------------------------------------------------
    {
        "id": "g7_rac_02",
        "grade": "7°",
        "tag": "Módulo 2 · Pensamiento Numérico",
        "dba_ref": "DBA 1, 2 y 3 · Grado 7.° (MEN, 2016)",
        "topic": "Números racionales (ℚ) y operaciones",
        "title": "Números Racionales: Fracciones Negativas, Producto y División",
        "xp": 35,
        "sim_type": "fraction_bar",
        "params": {"num": 3, "den": 5},
        "presets": [
            {"label": "3/5 = 0.60", "params": {"num": 3, "den": 5}},
            {"label": "7/10 = 0.70", "params": {"num": 7, "den": 10}},
        ],
        "explore": "Representa 7/10 en el simulador para verificar su equivalencia decimal 0.70.",
        "mission_check": lambda p: p.get("num") == 7 and p.get("den") == 10,
        "context": (
            "Los números racionales (ℚ) agrupan todas las fracciones a/b con denominador distinto de cero, "
            "incluyendo fracciones positivas, negativas y decimales exactos o periódicos."
        ),
        "steps": [
            {
                "title": "Multiplicación de fracciones",
                "detail": "Multiplica numerador por numerador y denominador por denominador: (a/b) × (c/d) = (a×c) ÷ (b×d), aplicando la ley de signos.",
            },
            {
                "title": "División de fracciones",
                "detail": "Multiplica la primera fracción por el inverso multiplicativo de la segunda: (a/b) ÷ (c/d) = (a/b) × (d/c).",
            },
            {
                "title": "Suma y resta con distinto denominador",
                "detail": "Amplifica las fracciones a un denominador común (m.c.m.) y opera los numeradores.",
            },
        ],
        "rule": "Producto: (a/b)·(c/d) = ac/bd   ·   Cociente: (a/b) ÷ (c/d) = ad/bc.",
        "mistake": "Para multiplicar fracciones NO se multiplica en cruz; se multiplica de frente (numerador con numerador).",
        "warmups": [
            {
                "q": "¿Cuánto es (2/3) × (3/4) simplificado?",
                "opts": ["6/7", "1/2", "8/9", "5/7"],
                "ok": 1,
                "fb": "Correcto: 6/12 simplificado entre 6 es 1/2.",
            },
            {
                "q": "¿A qué decimal equivale -3/4?",
                "opts": ["-0.34", "-0.75", "-1.33", "0.75"],
                "ok": 1,
                "fb": "Exacto: -(3 ÷ 4) = -0.75.",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Expresa el racional -5/2 como número decimal:", "answer": -2.5, "unit": "", "hint": "Divide 5 entre 2 y conserva el signo menos.", "explanation": "-(5 ÷ 2) = -2.5."},
            {"level": "Básico 2/10", "prompt": "Calcula en decimal: (1/2) × (3/5) =", "answer": 0.3, "unit": "", "hint": "Multiplica 1×3 = 3 y 2×5 = 10 → 3/10.", "explanation": "3/10 = 0.3."},
            {"level": "Básico 3/10", "prompt": "Calcula: (-3/4) × 8 =", "answer": -6, "unit": "", "hint": "Multiplica -3 × 8 = -24 y divide entre 4.", "explanation": "-24 ÷ 4 = -6."},
            {"level": "Básico 4/10", "prompt": "Calcula en decimal: (3/4) ÷ (1/2) =", "answer": 1.5, "unit": "", "hint": "Multiplica (3/4) × (2/1) = 6/4.", "explanation": "6/4 = 1.5."},
            {"level": "Intermedio 5/10", "prompt": "Resuelve en decimal: 2/5 + 3/10 =", "answer": 0.7, "unit": "", "hint": "2/5 = 4/10; suma 4/10 + 3/10.", "explanation": "7/10 = 0.7."},
            {"level": "Intermedio 6/10", "prompt": "Calcula: (-2/3) × (-9/2) =", "answer": 3, "unit": "", "hint": "Menos por menos da más: 18/6.", "explanation": "18 ÷ 6 = 3."},
            {"level": "Intermedio 7/10", "prompt": "Un recipiente de 3/4 de litro se reparte en vasos de 1/8 de litro. ¿Cuántos vasos se llenan?", "answer": 6, "unit": "vasos", "hint": "Divide (3/4) ÷ (1/8) = (3/4) × 8.", "explanation": "24 ÷ 4 = 6 vasos."},
            {"level": "Aplicación 8/10", "prompt": "De una finca de 120 hectáreas, 2/3 se destinan a cultivo y 1/4 del cultivo es maíz. ¿Cuántas hectáreas tienen maíz?", "answer": 20, "unit": "ha", "hint": "Cultivo = 80 ha; calcula 1/4 de 80.", "explanation": "120 × (2/3) = 80 ha; 80 ÷ 4 = 20 ha."},
            {"level": "Aplicación 9/10", "prompt": "Un listón de 4.5 m se corta en pedazos de 0.75 m. ¿Cuántos pedazos salen?", "answer": 6, "unit": "pedazos", "hint": "Divide 4.5 ÷ 0.75.", "explanation": "4.5 ÷ 0.75 = 6 pedazos."},
            {"level": "Aplicación 10/10", "prompt": "Calcula el valor de: (-1/2) + (3/4) - (1/4) =", "answer": 0, "unit": "", "hint": "3/4 - 1/4 = 2/4 = 1/2.", "explanation": "-1/2 + 1/2 = 0."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 3: PLANO CARTESIANO Y TRANSFORMACIONES RÍGIDAS
    # ----------------------------------------------------------------------
    {
        "id": "g7_cart_03",
        "grade": "7°",
        "tag": "Módulo 3 · Pensamiento Espacial",
        "dba_ref": "DBA 5 · Grado 7.° (MEN, 2016)",
        "topic": "Plano cartesiano y movimientos rígidos",
        "title": "Plano Cartesiano: Coordenadas, Traslación y Reflexión",
        "xp": 35,
        "sim_type": "cartesian_transform",
        "params": {"x": 2, "y": 1, "scale": 1},
        "presets": [
            {"label": "Origen (Δx=0, Δy=0)", "params": {"x": 0, "y": 0, "scale": 1}},
            {"label": "Traslación (+3, -2)", "params": {"x": 3, "y": -2, "scale": 1}},
            {"label": "Cuadrante III (-4, -3)", "params": {"x": -4, "y": -3, "scale": 1}},
        ],
        "explore": "Desplaza Δx = -3 y Δy = 2 (con escala 1) para mover el triángulo hacia el segundo cuadrante.",
        "mission_check": lambda p: p.get("x") == -3 and p.get("y") == 2 and p.get("scale", 1) == 1,
        "context": (
            "El plano cartesiano permite ubicar cualquier punto mediante un par ordenado (x, y) y aplicar "
            "movimientos rígidos (traslaciones, reflexiones y rotaciones) que cambian la posición de una figura "
            "sin deformar su tamaño ni sus ángulos."
        ),
        "steps": [
            {
                "title": "Lectura de coordenadas (x, y)",
                "detail": "La primera coordenada (x) indica desplazamiento horizontal (derecha +, izquierda -). La segunda (y) indica desplazamiento vertical (arriba +, abajo -).",
            },
            {
                "title": "Traslación (Δx, Δy)",
                "detail": "Para trasladar un punto (x, y) según un vector (a, b), suma coordenada a coordenada: P'(x + a, y + b).",
            },
            {
                "title": "Reflexión respecto a los ejes",
                "detail": "Al reflejar respecto al eje X, cambia el signo de y: (x, -y). Al reflejar respecto al eje Y, cambia el signo de x: (-x, y).",
            },
        ],
        "rule": "Traslación: (x, y) → (x + Δx, y + Δy)   ·   Reflexión eje Y: (x, y) → (-x, y).",
        "mistake": "En un par ordenado (x, y) siempre va primero el eje horizontal X y después el vertical Y.",
        "warmups": [
            {
                "q": "¿En qué cuadrante está ubicado el punto (-4, 5)?",
                "opts": ["Cuadrante I", "Cuadrante II", "Cuadrante III", "Cuadrante IV"],
                "ok": 1,
                "fb": "Correcto: X negativo y Y positivo corresponden al Cuadrante II.",
            },
            {
                "q": "Si trasladas el punto (2, 3) 4 unidades a la derecha y 1 hacia abajo, queda en:",
                "opts": ["(6, 2)", "(-2, 4)", "(6, 4)", "(1, 7)"],
                "ok": 0,
                "fb": "Exacto: (2 + 4, 3 - 1) = (6, 2).",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "El punto (3, 4) se traslada 5 unidades a la derecha. ¿Cuál es su nueva coordenada X?", "answer": 8, "unit": "", "hint": "Suma 3 + 5.", "explanation": "3 + 5 = 8 → (8, 4)."},
            {"level": "Básico 2/10", "prompt": "El punto (2, 7) se traslada 4 unidades hacia abajo. ¿Cuál es su nueva coordenada Y?", "answer": 3, "unit": "", "hint": "Resta 7 - 4.", "explanation": "7 - 4 = 3 → (2, 3)."},
            {"level": "Básico 3/10", "prompt": "Al reflejar el punto (5, -2) respecto al eje Y, ¿cuál es su nueva coordenada X?", "answer": -5, "unit": "", "hint": "Reflejar sobre Y cambia el signo de X.", "explanation": "(5, -2) → (-5, -2)."},
            {"level": "Básico 4/10", "prompt": "Al reflejar el punto (-3, 6) respecto al eje X, ¿cuál es su nueva coordenada Y?", "answer": -6, "unit": "", "hint": "Reflejar sobre X cambia el signo de Y.", "explanation": "(-3, 6) → (-3, -6)."},
            {"level": "Intermedio 5/10", "prompt": "¿Cuál es la distancia horizontal entre los puntos (-4, 3) y (6, 3)?", "answer": 10, "unit": "u", "hint": "Resta 6 - (-4).", "explanation": "6 - (-4) = 10 unidades."},
            {"level": "Intermedio 6/10", "prompt": "Un vértice en (-2, -1) recibe una traslación (+5, +4). ¿Cuál es la suma de sus nuevas coordenadas (x' + y')?", "answer": 6, "unit": "", "hint": "x' = -2 + 5 = 3; y' = -1 + 4 = 3.", "explanation": "Nuevo punto (3, 3) → 3 + 3 = 6."},
            {"level": "Intermedio 7/10", "prompt": "Un triángulo tiene área 12 u². Si se traslada 8 unidades a la derecha, ¿cuál es su nueva área?", "answer": 12, "unit": "u²", "hint": "Las traslaciones son movimientos rígidos que conservan el tamaño.", "explanation": "El área se conserva intacta: 12 u²."},
            {"level": "Aplicación 8/10", "prompt": "En un mapa cartesiano, un dron sale de (0, 0), vuela hasta (4, 0) y luego hasta (4, 3). ¿Cuántos kilómetros recorrió en total?", "answer": 7, "unit": "km", "hint": "Suma el tramo horizontal (4) y el vertical (3).", "explanation": "4 km + 3 km = 7 km."},
            {"level": "Aplicación 9/10", "prompt": "Dos vértices consecutivos de un cuadrado están en (1, 2) y (6, 2). ¿Cuál es el perímetro del cuadrado?", "answer": 20, "unit": "u", "hint": "El lado mide 6 - 1 = 5 unidades.", "explanation": "Lado = 5 → Perímetro = 5 × 4 = 20 u."},
            {"level": "Aplicación 10/10", "prompt": "Un punto P se traslada (+3, -2) y llega a (7, 1). ¿Cuál era la coordenada X original de P?", "answer": 4, "unit": "", "hint": "Resuelve x + 3 = 7.", "explanation": "x = 7 - 3 = 4."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 4: FACTOR DE ESCALA Y HOMOTECIA
    # ----------------------------------------------------------------------
    {
        "id": "g7_esc_04",
        "grade": "7°",
        "tag": "Módulo 4 · Pensamiento Métrico",
        "dba_ref": "DBA 4 y 6 · Grado 7.° (MEN, 2016)",
        "topic": "Escalas en planos y homotecia",
        "title": "Factor de Escala (k): Longitudes vs. Crecimiento del Área",
        "xp": 40,
        "sim_type": "cartesian_transform",
        "params": {"x": 0, "y": 0, "scale": 2},
        "presets": [
            {"label": "Escala k = 1", "params": {"x": 0, "y": 0, "scale": 1}},
            {"label": "Doble k = 2 (Área ×4)", "params": {"x": 0, "y": 0, "scale": 2}},
            {"label": "Triple k = 3 (Área ×9)", "params": {"x": 0, "y": 0, "scale": 3}},
        ],
        "explore": "Selecciona escala k = 3 en el simulador para comprobar cómo el área pasa de 2 u² a 18 u² (×9).",
        "mission_check": lambda p: p.get("scale") == 3,
        "context": (
            "Cuando ampliamos o reducimos un plano arquitectónico o una fotografía manteniendo sus proporciones, "
            "todas las longitudes se multiplican por un factor de escala k, pero el área crece mucho más rápido."
        ),
        "steps": [
            {
                "title": "Efecto sobre lados y perímetros (× k)",
                "detail": "Si el factor de escala es k, cada lado y el perímetro total se multiplican por k.",
            },
            {
                "title": "Efecto sobre el área (× k²)",
                "detail": "Como el área tiene dos dimensiones (largo y ancho), al multiplicar ambas por k el área nueva se multiplica por k × k = k².",
            },
            {
                "title": "Lectura de escalas en mapas (1 : E)",
                "detail": "Una escala 1 : 100 significa que 1 cm en el plano equivale a 100 cm (1 metro) en la realidad.",
            },
        ],
        "rule": "Nuevo lado = Lado × k   ·   Nuevo perímetro = P × k   ·   Nueva área = Área × k².",
        "mistake": "Al duplicar los lados de un cuadrado (k = 2), su área no se duplica: se cuadruplica (2² = 4).",
        "warmups": [
            {
                "q": "Si los lados de un rectángulo se triplican (k = 3), ¿por cuánto se multiplica su área?",
                "opts": ["Por 3", "Por 6", "Por 9", "Por 12"],
                "ok": 2,
                "fb": "Correcto: 3² = 9 veces el área original.",
            },
            {
                "q": "En un mapa a escala 1 : 500, ¿cuántos centímetros reales representan 2 cm del dibujo?",
                "opts": ["250 cm", "1.000 cm", "502 cm", "100 cm"],
                "ok": 1,
                "fb": "Exacto: 2 × 500 = 1.000 cm (10 metros).",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Un segmento de 6 cm se amplía con factor de escala k = 3. ¿Cuánto mide ahora?", "answer": 18, "unit": "cm", "hint": "Multiplica 6 × 3.", "explanation": "6 × 3 = 18 cm."},
            {"level": "Básico 2/10", "prompt": "Un cuadrado de área 5 cm² se amplía con factor k = 2. ¿Cuál es su nueva área?", "answer": 20, "unit": "cm²", "hint": "Multiplica el área por k² = 4.", "explanation": "5 × 2² = 5 × 4 = 20 cm²."},
            {"level": "Básico 3/10", "prompt": "Un triángulo de perímetro 14 cm se amplía con factor k = 2.5. ¿Cuál es su nuevo perímetro?", "answer": 35, "unit": "cm", "hint": "El perímetro crece linealmente: 14 × 2.5.", "explanation": "14 × 2.5 = 35 cm."},
            {"level": "Básico 4/10", "prompt": "Una fotografía de 10 cm × 8 cm se reduce a la mitad (k = 0.5). ¿Cuánto mide ahora su lado largo?", "answer": 5, "unit": "cm", "hint": "Multiplica 10 × 0.5.", "explanation": "10 × 0.5 = 5 cm."},
            {"level": "Intermedio 5/10", "prompt": "Un rectángulo de 4 cm × 3 cm se amplía con factor k = 3. ¿Cuál es su nueva área?", "answer": 108, "unit": "cm²", "hint": "Área original = 12 cm²; multiplica por 3² = 9.", "explanation": "12 × 9 = 108 cm²."},
            {"level": "Intermedio 6/10", "prompt": "En un plano a escala 1 : 200, una habitación mide 3 cm de ancho. ¿Cuántos metros mide en la realidad?", "answer": 6, "unit": "m", "hint": "3 × 200 = 600 cm; divide entre 100 para pasar a metros.", "explanation": "600 cm = 6 metros."},
            {"level": "Intermedio 7/10", "prompt": "Si el área de una figura pasó de 10 cm² a 90 cm² tras una ampliación, ¿cuál fue el factor de escala k?", "answer": 3, "unit": "", "hint": "k² = 90 ÷ 10 = 9.", "explanation": "Como k² = 9, entonces k = 3."},
            {"level": "Aplicación 8/10", "prompt": "Un mural rectangular de 2 m² se pinta en una pared a escala k = 4. ¿Cuántos m² de pintura cubre el mural ampliado?", "answer": 32, "unit": "m²", "hint": "Multiplica 2 × 4².", "explanation": "2 × 16 = 32 m²."},
            {"level": "Aplicación 9/10", "prompt": "En una maqueta 1 : 50, una torre mide 40 cm de alto. ¿Cuál es la altura real de la torre en metros?", "answer": 20, "unit": "m", "hint": "40 × 50 = 2.000 cm; divide entre 100.", "explanation": "2.000 cm = 20 m."},
            {"level": "Aplicación 10/10", "prompt": "Un cuadrado tiene lado 4 cm. Si se reduce con factor k = 0.5, ¿cuál es su nueva área?", "answer": 4, "unit": "cm²", "hint": "El nuevo lado es 2 cm (o 16 × 0.25).", "explanation": "Lado = 2 cm → Área = 4 cm²."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 5: ÁREAS DE FIGURAS COMPUESTAS
    # ----------------------------------------------------------------------
    {
        "id": "g7_comp_05",
        "grade": "7°",
        "tag": "Módulo 5 · Pensamiento Métrico",
        "dba_ref": "DBA 6 · Grado 7.° (MEN, 2016)",
        "topic": "Descomposición de figuras compuestas",
        "title": "Áreas de Figuras Compuestas por Descomposición",
        "xp": 40,
        "sim_type": "composite_polygon",
        "params": {"base": 8, "h_rect": 4, "h_tri": 3},
        "presets": [
            {"label": "Casa 8×4 + techo 3", "params": {"base": 8, "h_rect": 4, "h_tri": 3}},
            {"label": "Torre 6×5 + techo 4", "params": {"base": 6, "h_rect": 5, "h_tri": 4}},
        ],
        "explore": "Ajusta la base a 10 cm, altura de rectángulo a 4 cm y altura de triángulo a 2 cm para obtener 50 cm².",
        "mission_check": lambda p: p.get("base") == 10 and p.get("h_rect") == 4 and p.get("h_tri") == 2,
        "context": (
            "Las fachadas, lotes y piezas técnicas rara vez son un solo rectángulo. Para hallar su superficie, "
            "dividimos la figura en polígonos conocidos (rectángulos, triángulos, semicírculos) y sumamos o restamos sus áreas."
        ),
        "steps": [
            {
                "title": "Dividir en partes simples",
                "detail": "Traza líneas auxiliares para separar la silueta en rectángulos y triángulos sin que se superpongan.",
            },
            {
                "title": "Calcular cada área por separado",
                "detail": "Aplica A_rect = b × h para cada rectángulo y A_tri = (b × h) ÷ 2 para cada triángulo.",
            },
            {
                "title": "Sumar o restar recortes",
                "detail": "Suma las áreas de las piezas que componen la figura, o resta el área de los huecos interiores.",
            },
        ],
        "rule": "Área compuesta = Σ Áreas parciales   ·   Si hay hueco: Área total - Área del hueco.",
        "mistake": "No olvides dividir entre 2 el área de las secciones triangulares.",
        "warmups": [
            {
                "q": "Una figura está formada por un cuadrado de 4 cm de lado y un triángulo encima de base 4 cm y altura 3 cm. Su área total es:",
                "opts": ["28 cm²", "22 cm²", "19 cm²", "24 cm²"],
                "ok": 1,
                "fb": "Correcto: 16 cm² (cuadrado) + 6 cm² (triángulo) = 22 cm².",
            },
            {
                "q": "A un rectángulo de 10 m × 6 m se le recorta un cuadrado interno de 2 m × 2 m. ¿Qué área queda?",
                "opts": ["64 m²", "56 m²", "58 m²", "52 m²"],
                "ok": 1,
                "fb": "Exacto: 60 m² - 4 m² = 56 m².",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Calcula el área de una figura formada por un rectángulo de 6 cm × 4 cm y un triángulo de base 6 cm y altura 2 cm:", "answer": 30, "unit": "cm²", "hint": "24 + (6×2)÷2.", "explanation": "24 + 6 = 30 cm²."},
            {"level": "Básico 2/10", "prompt": "Dos rectángulos forman una L: uno mide 5 m × 2 m y el otro 3 m × 2 m. ¿Cuál es el área total?", "answer": 16, "unit": "m²", "hint": "Suma 10 + 6.", "explanation": "10 + 6 = 16 m²."},
            {"level": "Básico 3/10", "prompt": "A un cuadrado de 8 cm de lado se le recorta un rectángulo de 4 cm × 3 cm. ¿Qué área queda?", "answer": 52, "unit": "cm²", "hint": "Resta 64 - 12.", "explanation": "64 - 12 = 52 cm²."},
            {"level": "Básico 4/10", "prompt": "Un rombo tiene diagonales de 10 cm y 6 cm (4 triángulos). Calcula su área usando (D × d) ÷ 2:", "answer": 30, "unit": "cm²", "hint": "Multiplica 10 × 6 y divide entre 2.", "explanation": "(10 × 6) ÷ 2 = 30 cm²."},
            {"level": "Intermedio 5/10", "prompt": "La fachada de una casa mide 10 m de ancho × 3 m de alto, coronada por un techo triangular de base 10 m y altura 2.5 m. Calcula el área total:", "answer": 42.5, "unit": "m²", "hint": "Pared = 30 m²; Techo = (10 × 2.5) ÷ 2 = 12.5 m².", "explanation": "30 + 12.5 = 42.5 m²."},
            {"level": "Intermedio 6/10", "prompt": "Un marco cuadrado exterior mide 9 cm de lado y su abertura interior es un cuadrado de 5 cm de lado. ¿Cuál es el área del marco?", "answer": 56, "unit": "cm²", "hint": "Resta 81 - 25.", "explanation": "9² - 5² = 81 - 25 = 56 cm²."},
            {"level": "Intermedio 7/10", "prompt": "Una flecha se forma con un rectángulo de 8 cm × 2 cm y una punta triangular de base 4 cm y altura 3 cm. ¿Cuál es su área?", "answer": 22, "unit": "cm²", "hint": "16 + (4×3)÷2.", "explanation": "16 + 6 = 22 cm²."},
            {"level": "Aplicación 8/10", "prompt": "Un jardín rectangular de 12 m × 8 m tiene en el centro una fuente circular de radio 2 m (π = 3.14). ¿Cuántos m² de césped quedan alrededor?", "answer": 83.44, "unit": "m²", "hint": "Jardín = 96 m²; Fuente = 3.14 × 4 = 12.56 m².", "explanation": "96 - 12.56 = 83.44 m²."},
            {"level": "Aplicación 9/10", "prompt": "Una pista consiste en un rectángulo de 20 m × 10 m con dos semicírculos en los extremos de diámetro 10 m (forman 1 círculo completo, π = 3.14). Calcula el área total:", "answer": 278.5, "unit": "m²", "hint": "Rectángulo = 200 m²; Círculo de radio 5 m = 3.14 × 25 = 78.5 m².", "explanation": "200 + 78.5 = 278.5 m²."},
            {"level": "Aplicación 10/10", "prompt": "Una figura compuesta tiene área total de 54 cm². Si está formada por un cuadrado de 6 cm de lado y un triángulo de base 6 cm, ¿cuál es la altura del triángulo?", "answer": 6, "unit": "cm", "hint": "Cuadrado = 36 cm²; quedan 18 cm² para el triángulo.", "explanation": "(6 × h) ÷ 2 = 18 → h = 6 cm."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 6: POLÍGONOS REGULARES Y APOTEMA
    # ----------------------------------------------------------------------
    {
        "id": "g7_poli_06",
        "grade": "7°",
        "tag": "Módulo 6 · Pensamiento Espacial y Métrico",
        "dba_ref": "DBA 5 y 6 · Grado 7.° (MEN, 2016)",
        "topic": "Polígonos regulares, ángulos y apotema",
        "title": "Polígonos Regulares: Perímetro, Apotema y Suma de Ángulos",
        "xp": 35,
        "sim_type": "grid_area",
        "params": {"w": 6, "h": 5, "skew": 0},
        "presets": [
            {"label": "Base 6 × Altura 5", "params": {"w": 6, "h": 5, "skew": 0}},
            {"label": "Base 8 × Altura 4", "params": {"w": 8, "h": 4, "skew": 0}},
        ],
        "explore": "Ajusta el rectángulo equivalente a base 8 y altura 3 (24 cm²) para relacionar área y triangulación.",
        "mission_check": lambda p: p.get("w") == 8 and p.get("h") == 3,
        "context": (
            "Un polígono regular tiene todos sus lados y ángulos iguales (pentágono, hexágono, octágono). "
            "Al trazar segmentos desde su centro hasta cada vértice, queda dividido en triángulos isósceles idénticos."
        ),
        "steps": [
            {
                "title": "Perímetro de un polígono regular",
                "detail": "Multiplica el número de lados (n) por la medida de un lado (L): P = n × L.",
            },
            {
                "title": "Área mediante la apotema (a)",
                "detail": "La apotema es la distancia perpendicular desde el centro hasta el punto medio de un lado. Área = (Perímetro × apotema) ÷ 2.",
            },
            {
                "title": "Suma de ángulos internos",
                "detail": "Todo polígono de n lados se divide en (n - 2) triángulos, por lo que sus ángulos internos suman (n - 2) × 180°.",
            },
        ],
        "rule": "P = n × L   ·   Área = (P × apotema) ÷ 2   ·   Suma ángulos = (n - 2) × 180°.",
        "mistake": "La apotema no es el radio hasta el vértice; es la altura perpendicular al lado.",
        "warmups": [
            {
                "q": "¿Cuánto suman los ángulos internos de un pentágono (5 lados)?",
                "opts": ["360°", "540°", "720°", "180°"],
                "ok": 1,
                "fb": "Correcto: (5 - 2) × 180° = 3 × 180° = 540°.",
            },
            {
                "q": "Un hexágono regular tiene perímetro 30 cm y apotema 4.3 cm. Su área es:",
                "opts": ["129 cm²", "64.5 cm²", "34.3 cm²", "21.5 cm²"],
                "ok": 1,
                "fb": "Exacto: (30 × 4.3) ÷ 2 = 64.5 cm².",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Calcula el perímetro de un hexágono regular (6 lados) cuyo lado mide 7 cm:", "answer": 42, "unit": "cm", "hint": "Multiplica 6 × 7.", "explanation": "6 × 7 = 42 cm."},
            {"level": "Básico 2/10", "prompt": "¿Cuánto suman los ángulos internos de un cuadrilátero (4 lados)?", "answer": 360, "unit": "°", "hint": "(4 - 2) × 180°.", "explanation": "2 × 180° = 360°."},
            {"level": "Básico 3/10", "prompt": "Calcula el área de un pentágono regular de perímetro 20 cm y apotema 2.8 cm:", "answer": 28, "unit": "cm²", "hint": "Calcula (20 × 2.8) ÷ 2.", "explanation": "56 ÷ 2 = 28 cm²."},
            {"level": "Básico 4/10", "prompt": "¿Cuánto suman los ángulos internos de un hexágono (6 lados)?", "answer": 720, "unit": "°", "hint": "(6 - 2) × 180°.", "explanation": "4 × 180° = 720°."},
            {"level": "Intermedio 5/10", "prompt": "Un octágono regular (8 lados) tiene perímetro 64 cm. ¿Cuánto mide cada lado?", "answer": 8, "unit": "cm", "hint": "Divide 64 entre 8.", "explanation": "64 ÷ 8 = 8 cm."},
            {"level": "Intermedio 6/10", "prompt": "Calcula el área de un hexágono regular de lado 4 cm y apotema 3.5 cm:", "answer": 42, "unit": "cm²", "hint": "Perímetro = 24 cm; calcula (24 × 3.5) ÷ 2.", "explanation": "(24 × 3.5) ÷ 2 = 42 cm²."},
            {"level": "Intermedio 7/10", "prompt": "¿Cuánto mide cada ángulo interno de un hexágono regular?", "answer": 120, "unit": "°", "hint": "Divide 720° entre 6 ángulos iguales.", "explanation": "720° ÷ 6 = 120°."},
            {"level": "Aplicación 8/10", "prompt": "Una señal de PARE octagonal regular tiene lado 30 cm y apotema 36 cm. Calcula su área en cm²:", "answer": 4320, "unit": "cm²", "hint": "Perímetro = 240 cm; calcula (240 × 36) ÷ 2.", "explanation": "120 × 36 = 4.320 cm²."},
            {"level": "Aplicación 9/10", "prompt": "Una baldosa hexagonal regular tiene área 90 cm² y perímetro 36 cm. ¿Cuánto mide su apotema?", "answer": 5, "unit": "cm", "hint": "Resuelve (36 × a) ÷ 2 = 90.", "explanation": "18 × a = 90 → a = 5 cm."},
            {"level": "Aplicación 10/10", "prompt": "¿Cuántos lados tiene un polígono cuyos ángulos internos suman 900°?", "answer": 7, "unit": "lados", "hint": "Divide 900 ÷ 180 = 5, y súmale 2.", "explanation": "n - 2 = 5 → n = 7 lados (heptágono)."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 7: PROPORCIONALIDAD DIRECTA E INVERSA
    # ----------------------------------------------------------------------
    {
        "id": "g7_prop_07",
        "grade": "7°",
        "tag": "Módulo 7 · Pensamiento Variacional",
        "dba_ref": "DBA 1 y 3 · Grado 7.° (MEN, 2016)",
        "topic": "Proporcionalidad directa e inversa",
        "title": "Razones, Proporciones y Regla de Tres Directa e Inversa",
        "xp": 40,
        "sim_type": "proportion_graph",
        "params": {"k": 4, "x": 5, "inv": 0},
        "presets": [
            {"label": "Directa (y = 4x)", "params": {"k": 4, "x": 5, "inv": 0}},
            {"label": "Inversa (x·y = 48)", "params": {"k": 4, "x": 6, "inv": 1}},
        ],
        "explore": "Cambia el modo a Inversa (inv = 1) con k = 3 y x = 6 para ver cómo x·y = 36 da y = 6.",
        "mission_check": lambda p: p.get("inv") == 1 and p.get("k") == 3 and p.get("x") == 6,
        "context": (
            "Al comparar dos magnitudes debemos analizar cómo cambia una cuando varía la otra: "
            "si ambas crecen en la misma proporción es proporcionalidad directa; si al duplicar una la otra "
            "se reduce a la mitad, es proporcionalidad inversa."
        ),
        "steps": [
            {
                "title": "Proporcionalidad directa (cociente constante y/x = k)",
                "detail": "Si 3 kg de fruta cuestan $9.000, 6 kg cuestan $18.000. Se resuelve multiplicando en cruz.",
            },
            {
                "title": "Proporcionalidad inversa (producto constante x · y = k)",
                "detail": "Si 2 obreros tardan 12 días en pintar una casa, 4 obreros (el doble) tardarán 6 días (la mitad). Se multiplica en línea.",
            },
            {
                "title": "Verificación de sentido",
                "detail": "Antes de operar, pregúntate: ¿más cantidad produce más resultado (directa) o menos tiempo/cantidad (inversa)?",
            },
        ],
        "rule": "Directa: a/b = c/x → x = (b·c) ÷ a   ·   Inversa: a·b = c·x → x = (a·b) ÷ c.",
        "mistake": "No uses regla de tres directa para velocidad y tiempo: a mayor velocidad se tarda MENOS tiempo (es inversa).",
        "warmups": [
            {
                "q": "Si 5 lápices cuestan $4.000, ¿cuánto cuestan 8 lápices iguales?",
                "opts": ["$6.400", "$2.500", "$8.000", "$5.000"],
                "ok": 0,
                "fb": "Correcto: cada lápiz vale $800, y 8 × 800 = $6.400.",
            },
            {
                "q": "3 llaves llenan un tanque en 8 horas. ¿En cuántas horas lo llenan 6 llaves iguales?",
                "opts": ["16 horas", "4 horas", "2 horas", "11 horas"],
                "ok": 1,
                "fb": "Exacto: al duplicar las llaves (inversa), el tiempo baja a la mitad: 4 horas.",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Halla el valor de x en la proporción: 3 / 4 = 15 / x", "answer": 20, "unit": "", "hint": "Multiplica 4 × 15 y divide entre 3.", "explanation": "(4 × 15) ÷ 3 = 20."},
            {"level": "Básico 2/10", "prompt": "Si 2 kg de arroz cuestan $7.000, ¿cuánto cuestan 5 kg?", "answer": 17500, "unit": "$", "hint": "1 kg vale $3.500; multiplica por 5.", "explanation": "3.500 × 5 = $17.500."},
            {"level": "Básico 3/10", "prompt": "Un carro recorre 180 km en 3 horas a velocidad constante. ¿Cuántos kilómetros recorre en 5 horas?", "answer": 300, "unit": "km", "hint": "Avanza 60 km por hora.", "explanation": "60 × 5 = 300 km."},
            {"level": "Básico 4/10", "prompt": "4 trabajadores construyen un muro en 6 días. ¿Cuántos días tardan 8 trabajadores al mismo ritmo?", "answer": 3, "unit": "días", "hint": "Es inversa: 4 × 6 = 8 × x.", "explanation": "24 ÷ 8 = 3 días."},
            {"level": "Intermedio 5/10", "prompt": "A 60 km/h un bus tarda 4 horas en llegar a su destino. ¿Cuánto tardará si viaja a 80 km/h?", "answer": 3, "unit": "horas", "hint": "Distancia = 60 × 4 = 240 km; divide entre 80.", "explanation": "240 ÷ 80 = 3 horas."},
            {"level": "Intermedio 6/10", "prompt": "Para preparar 12 vasos de jugo se usan 3 naranjas. ¿Cuántas naranjas se necesitan para 20 vasos?", "answer": 5, "unit": "naranjas", "hint": "Se usa 1 naranja por cada 4 vasos.", "explanation": "(3 × 20) ÷ 12 = 5 naranjas."},
            {"level": "Intermedio 7/10", "prompt": "6 bombas vacían una piscina en 10 horas. ¿Cuántas bombas se necesitan para vaciarla en 4 horas?", "answer": 15, "unit": "bombas", "hint": "6 × 10 = 60; divide 60 ÷ 4.", "explanation": "60 ÷ 4 = 15 bombas."},
            {"level": "Aplicación 8/10", "prompt": "En un colegio la razón entre niños y niñas es 3 : 4. Si hay 60 niños, ¿cuántas niñas hay?", "answer": 80, "unit": "niñas", "hint": "3/4 = 60/x → (4 × 60) ÷ 3.", "explanation": "240 ÷ 3 = 80 niñas."},
            {"level": "Aplicación 9/10", "prompt": "Una impresora imprime 45 páginas en 3 minutos. ¿Cuántos minutos tardará en imprimir 150 páginas?", "answer": 10, "unit": "min", "hint": "Imprime 15 páginas por minuto.", "explanation": "150 ÷ 15 = 10 minutos."},
            {"level": "Aplicación 10/10", "prompt": "Un campamento tiene comida para 20 personas durante 9 días. Si llegan 10 personas más (30 en total), ¿para cuántos días alcanzará?", "answer": 6, "unit": "días", "hint": "20 × 9 = 180 raciones; divide 180 ÷ 30.", "explanation": "180 ÷ 30 = 6 días."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 8: PORCENTAJES, DESCUENTOS E INCREMENTOS
    # ----------------------------------------------------------------------
    {
        "id": "g7_porc_08",
        "grade": "7°",
        "tag": "Módulo 8 · Pensamiento Numérico y Variacional",
        "dba_ref": "DBA 1 y 3 · Grado 7.° (MEN, 2016)",
        "topic": "Porcentajes comerciales, descuentos e IVA",
        "title": "Porcentajes: Descuentos, Incrementos y Variación Porcentual",
        "xp": 35,
        "sim_type": "fraction_bar",
        "params": {"num": 4, "den": 5},
        "presets": [
            {"label": "Descuento 20 % (paga 4/5)", "params": {"num": 4, "den": 5}},
            {"label": "Descuento 25 % (paga 3/4)", "params": {"num": 3, "den": 4}},
        ],
        "explore": "Representa 3/4 en la barra para visualizar el 75 % que pagas tras un descuento del 25 %.",
        "mission_check": lambda p: p.get("num") == 3 and p.get("den") == 4,
        "context": (
            "Los porcentajes son razones con denominador 100. Dominar los descuentos, recargos e impuestos "
            "permite tomar decisiones financieras claras en compras, presupuestos y estadísticas."
        ),
        "steps": [
            {
                "title": "Cálculo directo del p % de N",
                "detail": "Multiplica N por (p ÷ 100). Por ejemplo, el 15 % de 200 es 200 × 0.15 = 30.",
            },
            {
                "title": "Precio final con descuento",
                "detail": "Si un artículo tiene d % de descuento, pagas el (100 - d) %. Multiplica el precio por (100 - d) ÷ 100.",
            },
            {
                "title": "Precio final con incremento o IVA",
                "detail": "Si sube un p %, multiplicas el valor inicial por (100 + p) ÷ 100.",
            },
        ],
        "rule": "Descuento d %: Precio × (1 - d/100)   ·   Incremento p %: Precio × (1 + p/100).",
        "mistake": "Un descuento del 20 % seguido de otro del 10 % NO equivale al 30 %: se aplican de forma sucesiva.",
        "warmups": [
            {
                "q": "Una camiseta de $50.000 tiene 20 % de descuento. ¿Cuánto pagas por ella?",
                "opts": ["$10.000", "$40.000", "$30.000", "$48.000"],
                "ok": 1,
                "fb": "Correcto: el 20 % es $10.000, así que pagas 50.000 - 10.000 = $40.000.",
            },
            {
                "q": "¿Cuánto es el 19 % de 100.000?",
                "opts": ["1.900", "19.000", "81.000", "119.000"],
                "ok": 1,
                "fb": "Exacto: 100.000 × 0.19 = 19.000.",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Calcula el 25 % de 320:", "answer": 80, "unit": "", "hint": "El 25 % es la cuarta parte (320 ÷ 4).", "explanation": "320 × 0.25 = 80."},
            {"level": "Básico 2/10", "prompt": "Calcula el 15 % de 400:", "answer": 60, "unit": "", "hint": "Multiplica 400 × 0.15.", "explanation": "400 × 0.15 = 60."},
            {"level": "Básico 3/10", "prompt": "Un pantalón cuesta $80.000 y tiene un descuento del 30 %. ¿Cuál es el precio final a pagar?", "answer": 56000, "unit": "$", "hint": "Pagas el 70 %: 80.000 × 0.70.", "explanation": "80.000 - 24.000 = $56.000."},
            {"level": "Básico 4/10", "prompt": "Un servicio de $60.000 tiene un recargo del 10 % por mora. ¿Cuánto debes pagar en total?", "answer": 66000, "unit": "$", "hint": "Suma 60.000 + 6.000.", "explanation": "60.000 × 1.10 = $66.000."},
            {"level": "Intermedio 5/10", "prompt": "Un producto vale $100.000 más 19 % de IVA. ¿Cuál es el precio total con IVA?", "answer": 119000, "unit": "$", "hint": "Multiplica 100.000 × 1.19.", "explanation": "100.000 + 19.000 = $119.000."},
            {"level": "Intermedio 6/10", "prompt": "De 40 estudiantes de un grado, 6 faltaron hoy. ¿Qué porcentaje de estudiantes asistió?", "answer": 85, "unit": "%", "hint": "Asistieron 34 de 40: calcula (34 ÷ 40) × 100.", "explanation": "0.85 × 100 = 85 %."},
            {"level": "Intermedio 7/10", "prompt": "Un celular bajó de $500.000 a $425.000. ¿Qué porcentaje de descuento le aplicaron?", "answer": 15, "unit": "%", "hint": "Bajó $75.000; divide 75.000 ÷ 500.000.", "explanation": "0.15 × 100 = 15 %."},
            {"level": "Aplicación 8/10", "prompt": "Tras un descuento del 20 %, pagaste $36.000 por unos audífonos. ¿Cuál era su precio original sin descuento?", "answer": 45000, "unit": "$", "hint": "$36.000 equivale al 80 %: divide 36.000 ÷ 0.80.", "explanation": "36.000 ÷ 0.80 = $45.000."},
            {"level": "Aplicación 9/10", "prompt": "Un artículo de $100.000 tiene 20 % de descuento y sobre ese valor rebajado te hacen 10 % adicional. ¿Cuánto pagas al final?", "answer": 72000, "unit": "$", "hint": "Primero queda en $80.000; luego quítale el 10 % ($8.000).", "explanation": "80.000 × 0.90 = $72.000."},
            {"level": "Aplicación 10/10", "prompt": "En un colegio de 600 alumnos, el 45 % practica fútbol y el resto baloncesto. ¿Cuántos practican baloncesto?", "answer": 330, "unit": "alumnos", "hint": "El resto es 55 %: calcula 600 × 0.55.", "explanation": "600 × 0.55 = 330 alumnos."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 9: ECUACIONES LINEALES ax + b = c
    # ----------------------------------------------------------------------
    {
        "id": "g7_ec_09",
        "grade": "7°",
        "tag": "Módulo 9 · Pensamiento Variacional",
        "dba_ref": "DBA 3 y 7 · Grado 7.° (MEN, 2016)",
        "topic": "Ecuaciones lineales de primer grado",
        "title": "Resolución y Planteamiento de Ecuaciones Lineales",
        "xp": 40,
        "sim_type": "balance_scale",
        "params": {"coef": 3, "x_val": 5, "extra": 4},
        "presets": [
            {"label": "3x + 4 = 19", "params": {"coef": 3, "x_val": 5, "extra": 4}},
            {"label": "4x + 2 = 26", "params": {"coef": 4, "x_val": 6, "extra": 2}},
        ],
        "explore": "Ajusta la balanza para representar 4x + 3 = 23 (coeficiente 4, constante 3, x = 5).",
        "mission_check": lambda p: p.get("coef") == 4 and p.get("extra") == 3 and p.get("x_val") == 5,
        "context": (
            "Las ecuaciones lineales permiten traducir enunciados verbales a lenguaje algebraico para encontrar "
            "cantidades desconocidas en problemas de edades, perímetros, costos y mezclas."
        ),
        "steps": [
            {
                "title": "Agrupar términos semejantes",
                "detail": "Reúne los términos con incógnita x en un lado de la igualdad y los números independientes en el otro.",
            },
            {
                "title": "Simplificar y despejar",
                "detail": "Reduce cada lado y divide entre el coeficiente que acompaña a x.",
            },
            {
                "title": "Comprobación",
                "detail": "Sustituye el valor hallado en la ecuación original para verificar que ambos lados den exactamente el mismo número.",
            },
        ],
        "rule": "ax + b = c  →  ax = c - b  →  x = (c - b) ÷ a.",
        "mistake": "Si tienes 5x - 2x = 12, primero reduce 3x = 12 antes de dividir.",
        "warmups": [
            {
                "q": "¿Cuál es la solución de 4x - 7 = 21?",
                "opts": ["3.5", "7", "28", "5"],
                "ok": 1,
                "fb": "Correcto: 4x = 28 → x = 7.",
            },
            {
                "q": "Si 5x = 2x + 18, ¿cuánto vale x?",
                "opts": ["9", "6", "3", "18"],
                "ok": 1,
                "fb": "Exacto: 5x - 2x = 18 → 3x = 18 → x = 6.",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Resuelve: 4x + 3 = 27", "answer": 6, "unit": "", "hint": "4x = 27 - 3 = 24.", "explanation": "24 ÷ 4 = 6."},
            {"level": "Básico 2/10", "prompt": "Resuelve: 5x - 9 = 26", "answer": 7, "unit": "", "hint": "5x = 26 + 9 = 35.", "explanation": "35 ÷ 5 = 7."},
            {"level": "Básico 3/10", "prompt": "Resuelve: 6x = 2x + 20", "answer": 5, "unit": "", "hint": "Resta 2x a ambos lados: 4x = 20.", "explanation": "20 ÷ 4 = 5."},
            {"level": "Básico 4/10", "prompt": "Resuelve: -3x + 15 = 0", "answer": 5, "unit": "", "hint": "15 = 3x.", "explanation": "15 ÷ 3 = 5."},
            {"level": "Intermedio 5/10", "prompt": "Resuelve: 3(x + 2) = 24", "answer": 6, "unit": "", "hint": "Divide 24 ÷ 3 = 8, luego resta 2.", "explanation": "x + 2 = 8 → x = 6."},
            {"level": "Intermedio 6/10", "prompt": "Resuelve: 4x + 5 = 2x + 19", "answer": 7, "unit": "", "hint": "2x = 14.", "explanation": "14 ÷ 2 = 7."},
            {"level": "Intermedio 7/10", "prompt": "El triple de un número disminuido en 8 es igual a 25. ¿Cuál es el número?", "answer": 11, "unit": "", "hint": "3x - 8 = 25 → 3x = 33.", "explanation": "33 ÷ 3 = 11."},
            {"level": "Aplicación 8/10", "prompt": "La suma de dos números consecutivos es 37. ¿Cuál es el número menor?", "answer": 18, "unit": "", "hint": "x + (x + 1) = 37 → 2x = 36.", "explanation": "36 ÷ 2 = 18 (los números son 18 y 19)."},
            {"level": "Aplicación 9/10", "prompt": "Un rectángulo tiene ancho x y largo 2x. Si su perímetro es 42 cm, ¿cuánto mide el ancho x?", "answer": 7, "unit": "cm", "hint": "Perímetro = 2(x + 2x) = 6x = 42.", "explanation": "42 ÷ 6 = 7 cm."},
            {"level": "Aplicación 10/10", "prompt": "Carlos tiene el doble de la edad de Luis y entre ambos suman 36 años. ¿Cuántos años tiene Luis?", "answer": 12, "unit": "años", "hint": "x + 2x = 36 → 3x = 36.", "explanation": "36 ÷ 3 = 12 años."},
        ],
    },

    # ----------------------------------------------------------------------
    # MÓDULO 10: PRINCIPIO MULTIPLICATIVO Y PROBABILIDAD
    # ----------------------------------------------------------------------
    {
        "id": "g7_prob_10",
        "grade": "7°",
        "tag": "Módulo 10 · Pensamiento Aleatorio",
        "dba_ref": "DBA 8 y 9 · Grado 7.° (MEN, 2016)",
        "topic": "Principio multiplicativo y probabilidad",
        "title": "Conteo (Principio Multiplicativo) y Probabilidad Teórica",
        "xp": 40,
        "sim_type": "prob_wheel",
        "params": {"fav": 3, "tot": 12},
        "presets": [
            {"label": "1 de 4 (25 %)", "params": {"fav": 3, "tot": 12}},
            {"label": "2 de 5 (40 %)", "params": {"fav": 4, "tot": 10}},
        ],
        "explore": "Configura 3 casos favorables de 12 totales para visualizar una probabilidad de 0.25 (25 %).",
        "mission_check": lambda p: p.get("fav") == 3 and p.get("tot") == 12,
        "context": (
            "Para calcular la probabilidad de eventos compuestos necesitamos contar cuántas combinaciones "
            "totales existen usando el principio multiplicativo y comparar la frecuencia relativa con la probabilidad teórica."
        ),
        "steps": [
            {
                "title": "Principio fundamental de conteo",
                "detail": "Si una decisión tiene m opciones y otra independiente tiene n opciones, existen m × n combinaciones posibles.",
            },
            {
                "title": "Frecuencia relativa (experimental)",
                "detail": "Al repetir un experimento N veces, Frecuencia relativa = (Veces que ocurrió el evento) ÷ N.",
            },
            {
                "title": "Ley de los grandes números",
                "detail": "Cuantas más veces se repite un experimento aleatorio, más se acerca la frecuencia experimental a la probabilidad teórica.",
            },
        ],
        "rule": "Combinaciones = m × n   ·   Frecuencia relativa = Éxitos ÷ Repeticiones.",
        "mistake": "Para combinar 3 camisas y 4 pantalones se multiplica (3 × 4 = 12), no se suma (3 + 4 = 7).",
        "warmups": [
            {
                "q": "Si tienes 4 camisetas y 3 pantalones, ¿de cuántas formas distintas puedes vestirte?",
                "opts": ["7", "12", "16", "9"],
                "ok": 1,
                "fb": "Correcto: 4 × 3 = 12 combinaciones.",
            },
            {
                "q": "Al lanzar un dado 50 veces, salió el número 6 en 10 ocasiones. Su frecuencia relativa es:",
                "opts": ["0.10", "0.20", "0.50", "0.06"],
                "ok": 1,
                "fb": "Exacto: 10 ÷ 50 = 0.20 (20 %).",
            },
        ],
        "exercises": [
            {"level": "Básico 1/10", "prompt": "Un menú ofrece 3 sopas y 4 platos fuertes. ¿Cuántos almuerzos distintos se pueden armar?", "answer": 12, "unit": "menús", "hint": "Multiplica 3 × 4.", "explanation": "3 × 4 = 12 combinaciones."},
            {"level": "Básico 2/10", "prompt": "Al lanzar un dado y una moneda al tiempo, ¿cuántos resultados posibles tiene el espacio muestral?", "answer": 12, "unit": "resultados", "hint": "6 caras del dado × 2 lados de la moneda.", "explanation": "6 × 2 = 12 resultados."},
            {"level": "Básico 3/10", "prompt": "En 40 lanzamientos de moneda cayeron 22 caras. ¿Cuál es la frecuencia relativa decimal de cara?", "answer": 0.55, "unit": "", "hint": "Divide 22 ÷ 40.", "explanation": "22 ÷ 40 = 0.55."},
            {"level": "Básico 4/10", "prompt": "¿Cuántos números de 2 cifras se pueden formar usando los dígitos {1, 2, 3, 4} si se permite repetir dígito?", "answer": 16, "unit": "números", "hint": "4 opciones para decenas × 4 para unidades.", "explanation": "4 × 4 = 16 números."},
            {"level": "Intermedio 5/10", "prompt": "Al lanzar dos dados cúbicos, ¿cuántos resultados posibles hay en total?", "answer": 36, "unit": "resultados", "hint": "Multiplica 6 × 6.", "explanation": "6 × 6 = 36 parejas posibles."},
            {"level": "Intermedio 6/10", "prompt": "Una clave tiene 2 letras elegidas entre {A, B, C} seguidas de 1 dígito entre {1, 2}. ¿Cuántas claves distintas existen?", "answer": 18, "unit": "claves", "hint": "3 × 3 × 2.", "explanation": "3 × 3 × 2 = 18 claves."},
            {"level": "Intermedio 7/10", "prompt": "Se extrae una carta al azar de una baraja de 40 cartas (10 de cada pinta). ¿Cuál es la probabilidad porcentual de sacar oros?", "answer": 25, "unit": "%", "hint": "10 ÷ 40 = 0.25.", "explanation": "10 ÷ 40 = 25 %."},
            {"level": "Aplicación 8/10", "prompt": "De un grupo de 5 candidatos se elegirá un presidente y un vicepresidente. ¿De cuántas maneras distintas pueden quedar los dos cargos?", "answer": 20, "unit": "maneras", "hint": "5 opciones para presidente × 4 restantes para vicepresidente.", "explanation": "5 × 4 = 20 maneras."},
            {"level": "Aplicación 9/10", "prompt": "En una urna hay 6 bolas rojas, 9 azules y 5 verdes. ¿Cuál es la probabilidad decimal de NO sacar bola azul?", "answer": 0.55, "unit": "", "hint": "Hay 11 bolas que no son azules de 20 totales.", "explanation": "11 ÷ 20 = 0.55."},
            {"level": "Aplicación 10/10", "prompt": "Una contraseña numérica tiene 3 dígitos del 0 al 9. ¿Cuántas contraseñas distintas se pueden crear?", "answer": 1000, "unit": "claves", "hint": "10 × 10 × 10.", "explanation": "10³ = 1.000 contraseñas."},
        ],
    },
]


def gen_dynamic_g7(mod_id: str) -> dict:
    if mod_id == "g7_ent_01":
        a = random.randint(-9, -2)
        b = random.randint(-8, -2)
        c = random.randint(4, 20)
        return {
            "level": "Práctica dinámica",
            "prompt": f"Resuelve respetando signos: ({a}) × ({b}) - {c} =",
            "answer": a * b - c,
            "unit": "",
            "hint": f"Primero ({a})×({b}) = {a * b}, luego resta {c}.",
            "explanation": f"{a * b} - {c} = {a * b - c}.",
        }
    if mod_id == "g7_rac_02":
        k = random.randint(2, 6)
        return {
            "level": "Práctica dinámica",
            "prompt": f"Calcula: (-3/4) × {4 * k} =",
            "answer": -3 * k,
            "unit": "",
            "hint": "Divide primero entre 4 y multiplica por -3.",
            "explanation": f"(-3) × {k} = {-3 * k}.",
        }
    if mod_id == "g7_cart_03":
        x0, y0 = random.randint(-4, 5), random.randint(-4, 5)
        dx = random.randint(2, 6)
        return {
            "level": "Práctica dinámica",
            "prompt": f"El punto ({x0}, {y0}) se traslada {dx} unidades a la derecha. ¿Cuál es su nueva coordenada X?",
            "answer": x0 + dx,
            "unit": "",
            "hint": f"Suma {x0} + {dx}.",
            "explanation": f"{x0} + {dx} = {x0 + dx}.",
        }
    if mod_id == "g7_esc_04":
        area0 = random.randint(4, 12)
        k = random.choice([2, 3, 4])
        return {
            "level": "Práctica dinámica",
            "prompt": f"Una figura de área {area0} cm² se amplía con escala k = {k}. ¿Cuál es su nueva área?",
            "answer": area0 * (k**2),
            "unit": "cm²",
            "hint": f"Multiplica {area0} × {k}².",
            "explanation": f"{area0} × {k**2} = {area0 * (k**2)} cm².",
        }
    if mod_id == "g7_comp_05":
        b = random.choice([6, 8, 10])
        hr = random.randint(3, 6)
        ht = random.choice([2, 4, 6])
        ans = b * hr + (b * ht) // 2
        return {
            "level": "Práctica dinámica",
            "prompt": f"Calcula el área de un rectángulo {b}×{hr} cm unido a un triángulo de base {b} cm y altura {ht} cm:",
            "answer": ans,
            "unit": "cm²",
            "hint": "Suma área del rectángulo + área del triángulo.",
            "explanation": f"{b * hr} + {(b * ht) // 2} = {ans} cm².",
        }
    if mod_id == "g7_poli_06":
        n = random.choice([5, 6, 7, 8, 9])
        ans = (n - 2) * 180
        return {
            "level": "Práctica dinámica",
            "prompt": f"¿Cuánto suman los ángulos internos de un polígono de {n} lados?",
            "answer": ans,
            "unit": "°",
            "hint": f"Calcula ({n} - 2) × 180°.",
            "explanation": f"{n - 2} × 180° = {ans}°.",
        }
    if mod_id == "g7_prop_07":
        unit_p = random.choice([1500, 2000, 2500, 3000])
        q1, q2 = 3, random.randint(5, 9)
        return {
            "level": "Práctica dinámica",
            "prompt": f"Si {q1} cuadernos cuestan ${q1 * unit_p}, ¿cuánto cuestan {q2} cuadernos iguales?",
            "answer": q2 * unit_p,
            "unit": "$",
            "hint": f"Cada cuaderno vale ${unit_p}.",
            "explanation": f"{q2} × {unit_p} = ${q2 * unit_p}.",
        }
    if mod_id == "g7_porc_08":
        base = random.choice([40000, 50000, 60000, 80000])
        disc = random.choice([10, 20, 25, 30])
        ans = int(base * (100 - disc) / 100)
        return {
            "level": "Práctica dinámica",
            "prompt": f"Un artículo de ${base} tiene {disc} % de descuento. ¿Cuánto pagas al final?",
            "answer": ans,
            "unit": "$",
            "hint": f"Pagas el {100 - disc} % del valor.",
            "explanation": f"{base} × {(100 - disc)/100:.2f} = ${ans}.",
        }
    if mod_id == "g7_ec_09":
        a = random.randint(2, 6)
        x = random.randint(3, 11)
        b = random.randint(2, 10)
        c = a * x + b
        return {
            "level": "Práctica dinámica",
            "prompt": f"Resuelve la ecuación: {a}x + {b} = {c}",
            "answer": x,
            "unit": "",
            "hint": f"Resta {c} - {b} y divide entre {a}.",
            "explanation": f"{a}x = {c - b} → x = {x}.",
        }
    m = random.randint(3, 6)
    n = random.randint(3, 5)
    return {
        "level": "Práctica dinámica",
        "prompt": f"Si tienes {m} camisas y {n} pantalones, ¿cuántas combinaciones distintas puedes formar?",
        "answer": m * n,
        "unit": "formas",
        "hint": f"Multiplica {m} × {n}.",
        "explanation": f"{m} × {n} = {m * n} combinaciones.",
    }