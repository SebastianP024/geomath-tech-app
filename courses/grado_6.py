"""
============================================================================
GEOMATH TECH v6.0 — CURRÍCULO COMPLETO DE GRADO 6.°
Estructura en 2 Etapas:
  · Etapa 1: Conceptos previos y fundamentos visuales (6 micro-módulos)
  · Etapa 2: Módulos de aplicación y DBA (6 módulos)
============================================================================
"""

import random

GRADE_6_ROUTE = {
    "badge": "GRADO 6.° · PENSAMIENTO NUMÉRICO, GEOMÉTRICO Y MÉTRICO",
    "title": "De los fundamentos visuales a la geometría plana y espacial",
    "purpose": (
        "Construye primero las bases visuales de números, fracciones, ángulos y triángulos "
        "en la Etapa 1, y aplícalas luego en áreas, volúmenes, ecuaciones y estadística en la Etapa 2."
    ),
}

GRADE_6_QUICK_TEST = [
    {
        "q": "Si un triángulo tiene lados de 3 cm, 4 cm y 10 cm, ¿qué ocurre al intentar cerrarlo?",
        "opts": [
            "Forma un triángulo obtusángulo",
            "No alcanza a cerrar porque 3 + 4 es menor que 10",
            "Forma un triángulo equilátero",
        ],
        "ok": 1,
    },
    {
        "q": "¿Cuánto mide el suplemento de un ángulo de 135°?",
        "opts": ["45°", "55°", "90°"],
        "ok": 0,
    },
    {
        "q": "Un triángulo tiene base de 8 cm y altura de 5 cm. ¿Cuál es su área?",
        "opts": ["40 cm²", "20 cm²", "13 cm²"],
        "ok": 1,
    },
]

GRADE_6_MODULES = [
    # ======================================================================
    # ETAPA 1 · CONCEPTOS PREVIOS Y FUNDAMENTOS VISUALES
    # ======================================================================
    {
        "id": "g6_p1_enteros",
        "grade": "6°",
        "stage": 1,
        "topic": "Recta numérica y enteros",
        "title": "Concepto previo 1 · La recta numérica, signos y distancia al cero",
        "tag": "Previo · Numérico",
        "dba_ref": "Previo · DBA 1 y 2",
        "xp": 25,
        "sim_type": "number_line",
        "params": {"start": -4, "delta": 7},
        "explore": "Desplaza el punto desde un número negativo hasta cruzar el cero hacia la derecha.",
        "mission_check": lambda p: p.get("start", 0) < 0 and (p.get("start", 0) + p.get("delta", 0)) > 0,
        "presets": [
            {"label": "Cruzar el cero (-4 + 7)", "params": {"start": -4, "delta": 7}},
            {"label": "Retroceder (-2 - 6)", "params": {"start": -2, "delta": -6}},
            {"label": "Números opuestos (-6 + 6)", "params": {"start": -6, "delta": 6}},
        ],
        "context": (
            "Antes de operar con ecuaciones o coordenadas en el plano cartesiano, necesitas dominar cómo "
            "funcionan los números a ambos lados del cero. En la recta numérica cada número tiene dos rasgos: "
            "su signo (que indica dirección) y su valor absoluto (que indica distancia)."
        ),
        "steps": [
            {
                "title": "1. El cero como punto de referencia",
                "detail": (
                    "El 0 no es 'nada': es el origen o nivel de referencia (como el nivel del mar o 0 °C). "
                    "Hacia la derecha se ubican los números positivos (+) y hacia la izquierda los negativos (-). "
                    "Mientras más a la izquierda esté un número, menor es su valor: por eso -8 es menor que -2."
                ),
                "try_params": {"start": -2, "delta": -6},
                "try_label": "Ver en la recta cómo -2 retrocede hasta -8",
            },
            {
                "title": "2. Sumar es avanzar; restar es retroceder",
                "detail": (
                    "Cuando sumas un número positivo, te mueves pasos hacia la derecha. Si partes de -4 y avanzas "
                    "7 pasos a la derecha, los primeros 4 pasos te llevan hasta el 0 y los 3 pasos restantes te dejan en +3."
                ),
                "try_params": {"start": -4, "delta": 7},
                "try_label": "Probar el salto -4 + 7 = +3 en la recta",
            },
            {
                "title": "3. Valor absoluto y números opuestos",
                "detail": (
                    "El valor absoluto |x| mide cuántos pasos hay desde el número hasta el cero, sin importar el lado. "
                    "Por ejemplo, |-6| = 6 y |+6| = 6. Dos números con la misma distancia al cero pero signos contrarios "
                    "se llaman opuestos y al sumarse siempre regresan al origen: -6 + 6 = 0."
                ),
                "try_params": {"start": -6, "delta": 6},
                "try_label": "Observar dos números opuestos (-6 + 6 = 0)",
            },
        ],
        "rule": "Distancia al cero: |a| ≥ 0 siempre   ·   Opuestos: (-a) + (+a) = 0",
        "mistake": "Creer que -9 es mayor que -3 solo porque 9 > 3; en la recta, -9 está más lejos a la izquierda.",
        "warmups": [
            {
                "q": "Si estás en -5 y avanzas 8 unidades hacia la derecha, ¿en qué número quedas?",
                "opts": ["-13", "+3", "-3"],
                "ok": 1,
                "fb": "Exacto: 5 pasos te llevan al 0 y los otros 3 te ubican en +3.",
            },
            {
                "q": "¿Cuál es el valor absoluto |-9|?",
                "opts": ["-9", "0", "9"],
                "ok": 2,
                "fb": "Correcto: el valor absoluto mide la distancia al cero y siempre es positivo.",
            },
        ],
    },
    {
        "id": "g6_p2_fracciones",
        "grade": "6°",
        "stage": 1,
        "topic": "Anatomía de la fracción",
        "title": "Concepto previo 2 · Fracciones propias, impropias, mixtas y equivalentes",
        "tag": "Previo · Racionales",
        "dba_ref": "Previo · DBA 1 y 3",
        "xp": 25,
        "sim_type": "fraction_bar",
        "params": {"num": 3, "den": 4},
        "explore": "Haz que el numerador supere al denominador para ver cómo se forma un número mixto.",
        "mission_check": lambda p: p.get("num", 1) > p.get("den", 1),
        "presets": [
            {"label": "Propia (3/4)", "params": {"num": 3, "den": 4}},
            {"label": "Impropia y mixto (7/4)", "params": {"num": 7, "den": 4}},
            {"label": "Simplificable (6/8)", "params": {"num": 6, "den": 8}},
        ],
        "context": (
            "Una fracción no es dos números separados por una raya: es una sola cantidad que compara "
            "cuántas partes tomas frente al tamaño en que se dividió cada unidad completa."
        ),
        "steps": [
            {
                "title": "1. Denominador (tamaño) y Numerador (cantidad)",
                "detail": (
                    "El denominador (abajo) indica en cuántas partes exactamente iguales se parte cada unidad entera. "
                    "El numerador (arriba) cuenta cuántas de esas porciones tomas. Si el numerador es menor que el "
                    "denominador, la fracción es propia y vale menos de 1 unidad."
                ),
                "try_params": {"num": 3, "den": 4},
                "try_label": "Ver la fracción propia 3/4 (0.75 = 75%)",
            },
            {
                "title": "2. Fracciones impropias y números mixtos",
                "detail": (
                    "Cuando el numerador es mayor que el denominador (por ejemplo 7/4), necesitas más de una unidad completa. "
                    "Como 4 cuartos forman 1 entero y sobran 3 cuartos, 7/4 equivale exactamente al número mixto 1 entero y 3/4."
                ),
                "try_params": {"num": 7, "den": 4},
                "try_label": "Ver en la barra cómo 7/4 se convierte en 1 entero y 3/4",
            },
            {
                "title": "3. Fracciones equivalentes y simplificación",
                "detail": (
                    "Si divides el numerador y el denominador por un mismo divisor común, obtienes una fracción más sencilla "
                    "que representa exactamente la misma proporción y el mismo porcentaje. Cuando ya no tienen divisores en común, "
                    "se llama fracción irreducible."
                ),
                "try_params": {"num": 6, "den": 8},
                "try_label": "Comprobar que 6/8 se simplifica a 3/4 (75%)",
            },
        ],
        "rule": "Propia: num < den (< 1)   ·   Unitaria: num = den (= 1)   ·   Impropia: num > den (> 1)",
        "mistake": "Pensar que 1/8 es mayor que 1/4 porque 8 > 4; al partir en 8 trozos, cada pedazo es más pequeño.",
        "warmups": [
            {
                "q": "¿A qué número mixto equivale la fracción impropia 9/4?",
                "opts": ["1 entero y 1/4", "2 enteros y 1/4", "2 enteros y 3/4"],
                "ok": 1,
                "fb": "Muy bien: 4 × 2 = 8 cuartos (2 enteros) y sobra 1 cuarto.",
            },
            {
                "q": "Si simplificas 10/15 dividiendo arriba y abajo entre 5, ¿qué obtienes?",
                "opts": ["2/3", "5/10", "2/5"],
                "ok": 0,
                "fb": "Correcto: 10 ÷ 5 = 2 y 15 ÷ 5 = 3, que es irreducible.",
            },
        ],
    },
    {
        "id": "g6_p3_angulos",
        "grade": "6°",
        "stage": 1,
        "topic": "Ángulos, complemento y suplemento",
        "title": "Concepto previo 3 · El ángulo: abertura, clasificación, complemento y suplemento",
        "tag": "Previo · Geometría",
        "dba_ref": "Previo · DBA 4 y 6",
        "xp": 25,
        "sim_type": "protractor",
        "params": {"angle": 45},
        "explore": "Ajusta el transportador hasta formar un ángulo obtuso (mayor de 90° y menor de 180°).",
        "mission_check": lambda p: 90 < p.get("angle", 45) < 180,
        "presets": [
            {"label": "Agudo (35°)", "params": {"angle": 35}},
            {"label": "Recto (90°)", "params": {"angle": 90}},
            {"label": "Obtuso (135°)", "params": {"angle": 135}},
            {"label": "Llano (180°)", "params": {"angle": 180}},
        ],
        "context": (
            "Un ángulo no mide qué tan largos son sus lados, sino cuánto gira o se abre una semirrecta respecto "
            "a otra desde un punto común llamado vértice. Dominar los ángulos es el paso indispensable antes de "
            "estudiar triángulos y polígonos."
        ),
        "steps": [
            {
                "title": "1. Las cuatro familias de ángulos según su abertura",
                "detail": (
                    "Si la abertura está entre 1° y 89° es un ángulo agudo (cerrado). Si mide exactamente 90° forma "
                    "una esquina perfecta y se llama ángulo recto. Entre 91° y 179° es un ángulo obtuso (abierto), "
                    "y al llegar a 180° forma una línea recta llamada ángulo llano."
                ),
                "try_params": {"angle": 90},
                "try_label": "Fijar el transportador en un ángulo recto de 90°",
            },
            {
                "title": "2. Ángulos complementarios (suman 90°)",
                "detail": (
                    "Dos ángulos agudos son complementarios cuando juntos completan una esquina recta de 90°. "
                    "Para hallar el complemento de un ángulo α, simplemente restas: 90° - α. Por ejemplo, el complemento "
                    "de 35° es 55°."
                ),
                "try_params": {"angle": 35},
                "try_label": "Ver el complemento de 35° en el transportador",
            },
            {
                "title": "3. Ángulos suplementarios (suman 180°)",
                "detail": (
                    "Dos ángulos son suplementarios cuando juntos completan medio giro (un ángulo llano de 180°). "
                    "Se calcula como 180° - α. Por ejemplo, si un ángulo mide 135°, le faltan 45° para completar los 180°."
                ),
                "try_params": {"angle": 135},
                "try_label": "Ver un ángulo obtuso de 135° y su suplemento de 45°",
            },
        ],
        "rule": "Complemento = 90° - α (si α ≤ 90°)   ·   Suplemento = 180° - α",
        "mistake": "Pensar que al alargar los lados de un ángulo en el dibujo aumenta su medida en grados; la abertura sigue siendo la misma.",
        "warmups": [
            {
                "q": "Si un ángulo mide 62°, ¿cuánto mide su ángulo complementario?",
                "opts": ["118°", "28°", "38°"],
                "ok": 1,
                "fb": "Exacto: 90° - 62° = 28°.",
            },
            {
                "q": "¿Cómo se clasifica un ángulo de 125° y cuál es su suplemento?",
                "opts": ["Obtuso · suplemento 55°", "Agudo · suplemento 55°", "Obtuso · complemento 35°"],
                "ok": 0,
                "fb": "Correcto: como pasa de 90° es obtuso, y 180° - 125° = 55°.",
            },
        ],
    },
    {
        "id": "g6_p4_tri_anatomia",
        "grade": "6°",
        "stage": 1,
        "topic": "Anatomía y altura del triángulo",
        "title": "Concepto previo 4 · Vértices, lados y altura (interior vs. exterior)",
        "tag": "Previo · Triángulos",
        "dba_ref": "Previo · DBA 4 y 6",
        "xp": 30,
        "sim_type": "triangle",
        "params": {"a": 6, "b": 5, "c": 5},
        "explore": "Construye un triángulo obtusángulo (por ejemplo a = 5, b = 4, c = 8) para ver cómo la altura amarilla cae por fuera de la base.",
        "mission_check": lambda p: (
            sorted([p.get("a", 6), p.get("b", 5), p.get("c", 5)])[0]
            + sorted([p.get("a", 6), p.get("b", 5), p.get("c", 5)])[1]
            > sorted([p.get("a", 6), p.get("b", 5), p.get("c", 5)])[2]
            and sorted([p.get("a", 6), p.get("b", 5), p.get("c", 5)])[0] ** 2
            + sorted([p.get("a", 6), p.get("b", 5), p.get("c", 5)])[1] ** 2
            < sorted([p.get("a", 6), p.get("b", 5), p.get("c", 5)])[2] ** 2
        ),
        "presets": [
            {"label": "Altura interior (6, 5, 5)", "params": {"a": 6, "b": 5, "c": 5}},
            {"label": "Altura = lado (4, 3, 5)", "params": {"a": 4, "b": 3, "c": 5}},
            {"label": "Altura exterior (5, 4, 8)", "params": {"a": 5, "b": 4, "c": 8}},
        ],
        "context": (
            "El triángulo es el polígono más rígido y fundamental de toda la geometría: cualquier otro polígono "
            "(cuadrados, pentágonos, hexágonos) se puede descomponer en triángulos. Antes de clasificarlos o calcular "
            "su área, conviene entender sus partes y, en especial, qué es realmente su altura."
        ),
        "steps": [
            {
                "title": "1. Vértices, lados y ángulos opuestos",
                "detail": (
                    "Todo triángulo tiene 3 vértices (esquinas), 3 lados (segmentos) y 3 ángulos internos. "
                    "Cada lado está 'frente' a un vértice: al lado más largo siempre se le opone el ángulo más abierto, "
                    "y al lado más corto se le opone el ángulo más cerrado."
                ),
                "try_params": {"a": 6, "b": 5, "c": 5},
                "try_label": "Observar un triángulo simétrico con base a = 6",
            },
            {
                "title": "2. ¿Qué es la altura? (La línea amarilla perpendicular)",
                "detail": (
                    "La altura (h) no es un lado inclinado: es la distancia vertical en ángulo recto (90°) desde el vértice "
                    "superior hasta la línea de la base. Como todo triángulo tiene 3 lados que pueden servir de base, "
                    "todo triángulo tiene exactamente 3 alturas."
                ),
                "try_params": {"a": 4, "b": 3, "c": 5},
                "try_label": "Ver un triángulo rectángulo donde la altura coincide con el lado b = 3",
            },
            {
                "title": "3. ¿Por qué en algunos triángulos la altura cae por fuera?",
                "detail": (
                    "Cuando el triángulo tiene un ángulo obtuso junto a la base, el vértice superior se inclina tanto hacia un "
                    "lado que la línea vertical (amarilla) cae por fuera del segmento de la base, sobre su prolongación (línea gris). "
                    "Aun así, esa distancia vertical sigue siendo su altura real."
                ),
                "try_params": {"a": 5, "b": 4, "c": 8},
                "try_label": "Probar el triángulo obtusángulo (5, 4, 8) con altura exterior",
            },
        ],
        "rule": "Todo triángulo tiene 3 vértices, 3 lados y 3 alturas perpendiculares a cada base.",
        "mistake": "Confundir la longitud de un lado inclinado con la altura vertical del triángulo.",
        "warmups": [
            {
                "q": "¿Cuántas alturas diferentes se pueden trazar en un mismo triángulo?",
                "opts": ["1 sola altura", "2 alturas", "3 alturas (una por cada base)"],
                "ok": 2,
                "fb": "Correcto: cada uno de los 3 lados puede elegirse como base con su altura perpendicular.",
            },
            {
                "q": "¿Cuándo cae una altura por fuera del triángulo?",
                "opts": ["Cuando el triángulo es obtusángulo", "Cuando es equilátero", "Nunca cae por fuera"],
                "ok": 0,
                "fb": "Exacto: en los triángulos obtusángulos dos de sus alturas caen sobre la prolongación externa de los lados.",
            },
        ],
    },
    {
        "id": "g6_p5_tri_clasif",
        "grade": "6°",
        "stage": 1,
        "topic": "Laboratorio vivo de triángulos",
        "title": "Concepto previo 5 · Doble clasificación (lados y ángulos) y suma de 180°",
        "tag": "Previo · Triángulos",
        "dba_ref": "Previo · DBA 6",
        "xp": 30,
        "sim_type": "triangle",
        "params": {"a": 6, "b": 6, "c": 6},
        "explore": "Varía los tres lados (a, b, c) para observar cómo cambia en vivo el doble nombre del triángulo y cómo sus ángulos siempre suman 180°.",
        "mission_check": lambda p: (
            len({p.get("a", 6), p.get("b", 6), p.get("c", 6)}) == 3
            and sorted([p.get("a", 6), p.get("b", 6), p.get("c", 6)])[0]
            + sorted([p.get("a", 6), p.get("b", 6), p.get("c", 6)])[1]
            > sorted([p.get("a", 6), p.get("b", 6), p.get("c", 6)])[2]
        ),
        "presets": [
            {"label": "Equilátero Acutángulo (6,6,6)", "params": {"a": 6, "b": 6, "c": 6}},
            {"label": "Isósceles Obtusángulo (8,5,5)", "params": {"a": 8, "b": 5, "c": 5}},
            {"label": "Escaleno Rectángulo (5,3,4)", "params": {"a": 5, "b": 3, "c": 4}},
            {"label": "Escaleno Acutángulo (7,6,5)", "params": {"a": 7, "b": 6, "c": 5}},
        ],
        "context": (
            "Todo triángulo tiene una identidad doble: se clasifica al mismo tiempo por la medida de sus lados "
            "y por la abertura de sus ángulos internos. Además, sin importar cuánto lo estires o lo encojas, "
            "sus tres ángulos internos obedecen una ley invariante."
        ),
        "steps": [
            {
                "title": "1. Primer apellido: según sus lados",
                "detail": (
                    "• Equilátero: sus 3 lados son iguales (y sus 3 ángulos miden siempre 60°).\n"
                    "• Isósceles: tiene 2 lados iguales y 1 distinto (los ángulos opuestos a los lados iguales también son iguales).\n"
                    "• Escaleno: sus 3 lados tienen medidas diferentes."
                ),
                "try_params": {"a": 6, "b": 6, "c": 6},
                "try_label": "Ver el Equilátero (6, 6, 6) con tres ángulos de 60°",
            },
            {
                "title": "2. Segundo apellido: según sus ángulos",
                "detail": (
                    "• Acutángulo: sus 3 ángulos internos son agudos (< 90°).\n"
                    "• Rectángulo: tiene exactamente 1 ángulo recto (= 90°).\n"
                    "• Obtusángulo: tiene exactamente 1 ángulo obtuso (> 90°)."
                ),
                "try_params": {"a": 5, "b": 3, "c": 4},
                "try_label": "Probar el Escaleno Rectángulo (5, 3, 4) con ángulo de 90°",
            },
            {
                "title": "3. La ley de los 180°",
                "detail": (
                    "Observa la segunda línea del simulador: sin importar cómo muevas los deslizadores, la suma de los "
                    "tres ángulos internos siempre da 180°. Si abres mucho un ángulo (obtusángulo), los otros dos "
                    "se vuelven necesariamente muy agudos para compensar."
                ),
                "try_params": {"a": 8, "b": 5, "c": 5},
                "try_label": "Ver el Isósceles Obtusángulo (8, 5, 5) sumando 180°",
            },
        ],
        "rule": "Suma de ángulos internos: ∠A + ∠B + ∠C = 180° en todo triángulo.",
        "mistake": "Pensar que un triángulo puede tener dos ángulos rectos o dos ángulos obtusos (superarían los 180° antes de cerrar).",
        "warmups": [
            {
                "q": "Si un triángulo tiene ángulos de 40° y 60°, ¿cuánto mide el tercer ángulo?",
                "opts": ["80°", "100°", "90°"],
                "ok": 0,
                "fb": "Muy bien: 40° + 60° = 100°, y 180° - 100° = 80° (Acutángulo).",
            },
            {
                "q": "¿Puede existir un triángulo que sea Equilátero y Obtusángulo al mismo tiempo?",
                "opts": ["Sí, si sus lados son muy largos", "No, todo equilátero tiene 3 ángulos de 60° (es acutángulo)", "Sí, si mide 10 cm"],
                "ok": 1,
                "fb": "Exacto: al tener 3 lados iguales, sus 3 ángulos miden siempre 60°, por lo que todo equilátero es acutángulo.",
            },
        ],
    },
    {
        "id": "g6_p6_tri_cierre",
        "grade": "6°",
        "stage": 1,
        "topic": "Regla de cierre triangular",
        "title": "Concepto previo 6 · Desigualdad triangular: ¿cuándo alcanzan a tocarse los lados?",
        "tag": "Previo · Triángulos",
        "dba_ref": "Previo · DBA 6",
        "xp": 30,
        "sim_type": "triangle",
        "params": {"a": 9, "b": 3, "c": 4},
        "explore": "Aumenta los lados b o c hasta que su suma supere la base a = 9 y logres cerrar el triángulo.",
        "mission_check": lambda p: (
            sorted([p.get("a", 9), p.get("b", 3), p.get("c", 4)])[0]
            + sorted([p.get("a", 9), p.get("b", 3), p.get("c", 4)])[1]
            > sorted([p.get("a", 9), p.get("b", 3), p.get("c", 4)])[2]
        ),
        "presets": [
            {"label": "No cierra (9, 3, 4)", "params": {"a": 9, "b": 3, "c": 4}},
            {"label": "Límite plano (8, 4, 4)", "params": {"a": 8, "b": 4, "c": 4}},
            {"label": "Cierra válido (8, 5, 4)", "params": {"a": 8, "b": 5, "c": 4}},
        ],
        "context": (
            "Si tomas tres varillas de cualquier longitud, no siempre podrás armar un triángulo con ellas. "
            "Existe una condición geométrica exacta llamada desigualdad triangular que decide si la figura "
            "puede cerrarse o si los brazos quedan separados en el aire."
        ),
        "steps": [
            {
                "title": "1. Cuando los dos brazos cortos no alcanzan",
                "detail": (
                    "Imagina una base de 9 cm y dos brazos laterales de 3 cm y 4 cm. Aunque los acuestes por completo "
                    "sobre la base, 3 + 4 = 7 cm, así que queda un hueco de 2 cm en el centro y las puntas nunca se tocan."
                ),
                "try_params": {"a": 9, "b": 3, "c": 4},
                "try_label": "Observar cómo (9, 3, 4) queda abierto en el simulador",
            },
            {
                "title": "2. El caso límite: cuando suman exactamente igual",
                "detail": (
                    "Si la base mide 8 cm y los otros dos lados miden 4 cm y 4 cm, sus puntas se tocan justo en el medio, "
                    "pero quedan completamente aplastados sobre la base sin altura ni área (es un segmento, no un triángulo)."
                ),
                "try_params": {"a": 8, "b": 4, "c": 4},
                "try_label": "Probar el caso límite (8, 4, 4) donde 4 + 4 = 8",
            },
            {
                "title": "3. La condición de cierre (a + b > c)",
                "detail": (
                    "Para que el triángulo se levante y cierre con área positiva, la suma de los dos lados más cortos "
                    "debe ser estrictamente mayor que el lado más largo."
                ),
                "try_params": {"a": 8, "b": 5, "c": 4},
                "try_label": "Aumentar b a 5 para que (8, 5, 4) cierre el triángulo",
            },
        ],
        "rule": "Desigualdad triangular: (lado corto 1) + (lado corto 2) > (lado mayor)",
        "mistake": "Creer que si dos lados suman igual al tercero (como 4 + 4 = 8) ya se forma un triángulo.",
        "warmups": [
            {
                "q": "¿Con cuál de estos tríos de medidas SÍ se puede construir un triángulo?",
                "opts": ["2 cm, 3 cm y 6 cm", "4 cm, 4 cm y 8 cm", "5 cm, 6 cm y 9 cm"],
                "ok": 2,
                "fb": "Correcto: 5 + 6 = 11, que es mayor que 9.",
            },
            {
                "q": "Si dos lados de un triángulo miden 5 cm y 7 cm, ¿cuál es el máximo valor entero que puede tener el tercer lado?",
                "opts": ["12 cm", "11 cm", "13 cm"],
                "ok": 1,
                "fb": "Muy bien: debe ser menor que 5 + 7 = 12, así que el entero máximo es 11 cm.",
            },
        ],
    },

    # ======================================================================
    # ETAPA 2 · MÓDULOS DE APLICACIÓN Y DBA
    # ======================================================================
    {
        "id": "g6_tri_04",
        "grade": "6°",
        "stage": 2,
        "topic": "Área del triángulo",
        "title": "Módulo 1 · Área del triángulo y su relación con el rectángulo",
        "tag": "DBA 4 y 5 · Medida",
        "dba_ref": "DBA 4 · Geometría y Medida",
        "xp": 35,
        "sim_type": "triangle",
        "params": {"base": 6, "h": 4},
        "explore": "Cambia la base y la altura para comprobar que el triángulo ocupa siempre la mitad del rectángulo punteado.",
        "mission_check": lambda p: (p.get("base", 6) * p.get("h", 4)) / 2 >= 24,
        "presets": [
            {"label": "Base 6 × Altura 4", "params": {"base": 6, "h": 4}},
            {"label": "Base 8 × Altura 6", "params": {"base": 8, "h": 6}},
            {"label": "Base 10 × Altura 5", "params": {"base": 10, "h": 5}},
        ],
        "context": (
            "Ahora que dominas la anatomía y altura del triángulo en la Etapa 1, calcular su área es muy natural: "
            "todo triángulo cabe exactamente dos veces dentro de un rectángulo con su misma base y su misma altura."
        ),
        "steps": [
            {
                "title": "1. El rectángulo envolvente (base × altura)",
                "detail": (
                    "Observa el marco rectangular tenue alrededor del triángulo en el simulador: su área completa es "
                    "base × altura. La altura amarilla divide la figura en dos mitades exactas."
                ),
                "try_params": {"base": 6, "h": 4},
                "try_label": "Ver el triángulo de 6 × 4 dentro de su rectángulo de 24 u²",
            },
            {
                "title": "2. Dividir entre 2 para obtener el área",
                "detail": (
                    "Como el triángulo cubre exactamente la mitad del rectángulo, su fórmula es A = (base × altura) ÷ 2. "
                    "Para base 8 y altura 6, el rectángulo mide 48 u² y el triángulo mide 24 u²."
                ),
                "try_params": {"base": 8, "h": 6},
                "try_label": "Comprobar que para 8 × 6 el área del triángulo es 24 u²",
            },
            {
                "title": "3. Despejar una dimensión faltante",
                "detail": (
                    "Si conoces el área y una medida (por ejemplo la base), multiplica primero el área por 2 para "
                    "recuperar el rectángulo completo y luego divide entre la medida conocida: h = (2 × A) ÷ base."
                ),
            },
        ],
        "rule": "Área del triángulo: A = (b × h) ÷ 2   ·   Altura: h = (2 × A) ÷ b",
        "mistake": "Olvidar dividir entre 2 y entregar el área del rectángulo completo.",
        "warmups": [
            {
                "q": "Un triángulo tiene base 10 cm y altura 6 cm. ¿Cuál es su área?",
                "opts": ["60 cm²", "30 cm²", "16 cm²"],
                "ok": 1,
                "fb": "Correcto: (10 × 6) ÷ 2 = 30 cm².",
            },
            {
                "q": "Si el área de un triángulo es 24 cm² y su base mide 8 cm, ¿cuánto mide su altura?",
                "opts": ["3 cm", "6 cm", "12 cm"],
                "ok": 1,
                "fb": "Muy bien: el rectángulo doble mide 48 cm², y 48 ÷ 8 = 6 cm.",
            },
        ],
    },
    {
        "id": "g6_area_05",
        "grade": "6°",
        "stage": 2,
        "topic": "Cuadriláteros: perímetro y área",
        "title": "Módulo 2 · Cuadrado, rectángulo y romboide: contorno vs. superficie",
        "tag": "DBA 4 y 5 · Medida",
        "dba_ref": "DBA 5 · Perímetro y Área",
        "xp": 35,
        "sim_type": "grid_area",
        "params": {"w": 5, "h": 4, "skew": 0},
        "explore": "Forma primero un cuadrado perfecto (base = altura, inclinación = 0) y luego inclínalo para ver qué pasa con el área.",
        "mission_check": lambda p: p.get("skew", 0) > 0,
        "presets": [
            {"label": "Cuadrado (5 × 5)", "params": {"w": 5, "h": 5, "skew": 0}},
            {"label": "Rectángulo (6 × 4)", "params": {"w": 6, "h": 4, "skew": 0}},
            {"label": "Romboide inclinado", "params": {"w": 6, "h": 4, "skew": 2}},
        ],
        "context": (
            "En la vida cotidiana se confunden dos medidas distintas: el perímetro (los metros de cerca alrededor de un lote) "
            "y el área (las baldosas necesarias para cubrir el piso interior)."
        ),
        "steps": [
            {
                "title": "1. Perímetro: la suma del borde exterior",
                "detail": (
                    "El perímetro es una longitud lineal (en cm o m) que recorre los 4 lados exteriores. "
                    "En un rectángulo de base b y altura h, P = 2b + 2h. Si b = h, se convierte en un cuadrado con P = 4b."
                ),
                "try_params": {"w": 5, "h": 5, "skew": 0},
                "try_label": "Formar un cuadrado perfecto de 5 × 5 (P = 20 u, A = 25 u²)",
            },
            {
                "title": "2. Área: unidades cuadradas que cubren el interior",
                "detail": (
                    "El área cuenta cuántos cuadrados de 1 × 1 caben dentro de la figura: A = base × altura (en u²)."
                ),
                "try_params": {"w": 6, "h": 4, "skew": 0},
                "try_label": "Ver un rectángulo de 6 × 4 con área 24 u²",
            },
            {
                "title": "3. Deformar a romboide conserva el área",
                "detail": (
                    "Si inclinas el rectángulo desplazando su techo hacia la derecha sin cambiar la base ni la altura vertical, "
                    "obtienes un romboide. El triángulo que sobresale a la derecha es exactamente el mismo que falta a la izquierda, "
                    "por lo que el área sigue siendo base × altura."
                ),
                "try_params": {"w": 6, "h": 4, "skew": 2},
                "try_label": "Inclinar la figura a romboide manteniendo A = 24 u²",
            },
        ],
        "rule": "Rectángulo/Romboide: A = b × h   ·   Rectángulo: P = 2(b + h)",
        "mistake": "Multiplicar la base por el lado inclinado en un romboide en lugar de usar la altura perpendicular.",
        "warmups": [
            {
                "q": "Un cuadrado tiene un perímetro de 32 cm. ¿Cuánto mide su área?",
                "opts": ["64 cm²", "16 cm²", "128 cm²"],
                "ok": 0,
                "fb": "Exacto: cada lado mide 32 ÷ 4 = 8 cm, y su área es 8 × 8 = 64 cm².",
            },
            {
                "q": "Si inclinas un rectángulo de 7 × 3 para volverlo romboide sin cambiar su altura, ¿cuál es su nueva área?",
                "opts": ["21 u² (no cambia)", "Aumenta a 28 u²", "Disminuye a 14 u²"],
                "ok": 0,
                "fb": "Correcto: mientras base y altura vertical no cambien, el área sigue siendo 21 u².",
            },
        ],
    },
    {
        "id": "g6_circ_06",
        "grade": "6°",
        "stage": 2,
        "topic": "Circunferencia, círculo y π",
        "title": "Módulo 3 · El número π, longitud de la circunferencia y área del círculo",
        "tag": "DBA 4 y 5 · Medida",
        "dba_ref": "DBA 4 · Geometría y Medida",
        "xp": 35,
        "sim_type": "circle_pi",
        "params": {"r": 3},
        "explore": "Cambia el radio r para observar cómo el diámetro siempre es el doble y cómo crece el área.",
        "mission_check": lambda p: p.get("r", 3) >= 5,
        "presets": [
            {"label": "Radio 2 cm", "params": {"r": 2}},
            {"label": "Radio 5 cm", "params": {"r": 5}},
            {"label": "Radio 7 cm", "params": {"r": 7}},
        ],
        "context": (
            "En toda rueda, moneda o plato redondo ocurre un fenómeno sorprendente: si divides el borde exterior "
            "(circunferencia) entre su ancho completo (diámetro), el resultado es siempre la misma constante universal: π ≈ 3.14."
        ),
        "steps": [
            {
                "title": "1. Radio (r) y Diámetro (d = 2r)",
                "detail": (
                    "El radio (segmento amarillo) va desde el centro hasta el borde. El diámetro cruza todo el círculo "
                    "pasando por el centro, por lo que mide exactamente el doble del radio: d = 2r."
                ),
                "try_params": {"r": 3},
                "try_label": "Ver un círculo con radio r = 3 cm y diámetro d = 6 cm",
            },
            {
                "title": "2. Longitud de la circunferencia (el borde)",
                "detail": (
                    "Como el diámetro cabe π (≈ 3.14) veces alrededor del borde, el perímetro de la circunferencia es "
                    "L = π × d, o escrito con el radio: L = 2 × π × r."
                ),
                "try_params": {"r": 5},
                "try_label": "Calcular L para r = 5 cm (d = 10 cm → L ≈ 31.4 cm)",
            },
            {
                "title": "3. Área del círculo (el interior)",
                "detail": (
                    "Para hallar la superficie interior se eleva primero el radio al cuadrado (r × r) y se multiplica por π: "
                    "A = π × r². Para r = 5 cm, r² = 25 y A ≈ 3.14 × 25 = 78.5 cm²."
                ),
            },
        ],
        "rule": "Diámetro: d = 2r   ·   Circunferencia: L = 2πr   ·   Área: A = πr² (π ≈ 3.14)",
        "mistake": "Calcular r² multiplicando r × 2 en lugar de multiplicar r × r.",
        "warmups": [
            {
                "q": "Si una pizza circular tiene diámetro de 10 cm, ¿cuánto mide su radio?",
                "opts": ["20 cm", "5 cm", "3.14 cm"],
                "ok": 1,
                "fb": "Correcto: el radio es la mitad del diámetro (10 ÷ 2 = 5 cm).",
            },
            {
                "q": "Con π = 3.14, ¿cuál es el área de un círculo de radio 4 cm?",
                "opts": ["25.12 cm²", "50.24 cm²", "12.56 cm²"],
                "ok": 1,
                "fb": "Muy bien: r² = 4 × 4 = 16, y 3.14 × 16 = 50.24 cm².",
            },
        ],
    },
    {
        "id": "g6_vol_07",
        "grade": "6°",
        "stage": 2,
        "topic": "Volumen de prismas y cubos",
        "title": "Módulo 4 · Espacio 3D: volumen y área superficial de prismas",
        "tag": "DBA 4 y 5 · 3D",
        "dba_ref": "DBA 4 y 5 · Cuerpos Geométricos",
        "xp": 35,
        "sim_type": "prism_3d",
        "params": {"l": 4, "w": 3, "h": 2},
        "explore": "Ajusta largo, ancho y alto hasta formar un cubo perfecto donde las tres dimensiones sean iguales.",
        "mission_check": lambda p: p.get("l", 4) == p.get("w", 3) == p.get("h", 2),
        "presets": [
            {"label": "Caja (4 × 3 × 2)", "params": {"l": 4, "w": 3, "h": 2}},
            {"label": "Cubo perfecto (4 × 4 × 4)", "params": {"l": 4, "w": 4, "h": 4}},
            {"label": "Torre alta (3 × 2 × 6)", "params": {"l": 3, "w": 2, "h": 6}},
        ],
        "context": (
            "Cuando pasamos de una hoja plana (2D) a una caja o tanque (3D), medimos cuántos cubitos unitarios "
            "de 1 × 1 × 1 caben en su interior (volumen) y cuánto cartón se necesita para forrar sus 6 caras (área superficial)."
        ),
        "steps": [
            {
                "title": "1. Primer piso × cantidad de pisos (Volumen)",
                "detail": (
                    "En el primer piso de la caja caben largo × ancho cubitos (el área de la base). Si apilas h pisos "
                    "iguales hacia arriba, el volumen total es V = largo × ancho × alto, expresado en unidades cúbicas (u³)."
                ),
                "try_params": {"l": 4, "w": 3, "h": 2},
                "try_label": "Ver una caja de 4 × 3 × 2 (base 12 u², volumen 24 u³)",
            },
            {
                "title": "2. El cubo como caso especial de prisma",
                "detail": (
                    "Cuando largo, ancho y alto tienen exactamente la misma medida (l = w = h = a), el prisma es un cubo "
                    "y su volumen se resume como V = a × a × a = a³."
                ),
                "try_params": {"l": 4, "w": 4, "h": 4},
                "try_label": "Formar un cubo perfecto de 4 × 4 × 4 (volumen 64 u³)",
            },
            {
                "title": "3. Área superficial total (las 6 caras)",
                "detail": (
                    "Un prisma rectangular tiene 3 parejas de caras opuestas iguales (arriba/abajo, frente/atrás, izquierda/derecha). "
                    "Su área exterior total es A_sup = 2 × (l·w + l·h + w·h)."
                ),
            },
        ],
        "rule": "Volumen del prisma: V = l × w × h (u³)   ·   Cubo: V = a³",
        "mistake": "Sumar largo + ancho + alto en lugar de multiplicarlos para calcular el volumen.",
        "warmups": [
            {
                "q": "Una caja mide 5 cm de largo, 4 cm de ancho y 3 cm de alto. ¿Cuántos cubitos de 1 cm³ caben dentro?",
                "opts": ["12 cm³", "60 cm³", "47 cm³"],
                "ok": 1,
                "fb": "Exacto: 5 × 4 × 3 = 60 cm³.",
            },
            {
                "q": "¿Cuál es el volumen de un cubo cuya arista mide 3 cm?",
                "opts": ["9 cm³", "27 cm³", "18 cm³"],
                "ok": 1,
                "fb": "Correcto: 3 × 3 × 3 = 27 cm³.",
            },
        ],
    },
    {
        "id": "g6_ecu_08",
        "grade": "6°",
        "stage": 2,
        "topic": "Igualdades y balanzas",
        "title": "Módulo 5 · Ecuaciones de primer grado como balanzas en equilibrio",
        "tag": "DBA 8 y 9 · Álgebra",
        "dba_ref": "DBA 8 y 9 · Pensamiento Variacional",
        "xp": 35,
        "sim_type": "balance_scale",
        "params": {"coef": 2, "x_val": 4, "extra": 3},
        "explore": "Ajusta los controles para observar cómo ambos platillos conservan exactamente el mismo peso.",
        "mission_check": lambda p: p.get("coef", 2) >= 3 and p.get("extra", 3) >= 4,
        "presets": [
            {"label": "2x + 3 = 11", "params": {"coef": 2, "x_val": 4, "extra": 3}},
            {"label": "3x + 5 = 20", "params": {"coef": 3, "x_val": 5, "extra": 5}},
            {"label": "4x + 2 = 26", "params": {"coef": 4, "x_val": 6, "extra": 2}},
        ],
        "context": (
            "Una ecuación es como una balanza de dos platillos nivelada: lo que hay a la izquierda pesa "
            "exactamente lo mismo que lo que hay a la derecha. Para descubrir cuánto pesa cada caja misteriosa 'x', "
            "aplicamos operaciones inversas en ambos lados."
        ),
        "steps": [
            {
                "title": "1. Traducir el problema a la balanza",
                "detail": (
                    "Si tienes 2 cajas iguales de peso x junto con 3 pesas sueltas en el platillo izquierdo, y 11 pesas "
                    "en el derecho, la igualdad se escribe: 2x + 3 = 11."
                ),
                "try_params": {"coef": 2, "x_val": 4, "extra": 3},
                "try_label": "Ver el equilibrio 2x + 3 = 11 en la balanza",
            },
            {
                "title": "2. Despejar en dos pasos inversos",
                "detail": (
                    "Primero quitas las 3 pesas sueltas de ambos lados: 2x = 11 - 3 = 8. "
                    "Luego repartes el peso restante entre las 2 cajas iguales: x = 8 ÷ 2 = 4."
                ),
                "try_params": {"coef": 3, "x_val": 5, "extra": 5},
                "try_label": "Probar 3x + 5 = 20 → x = (20 - 5) ÷ 3 = 5",
            },
            {
                "title": "3. Comprobación inmediata",
                "detail": (
                    "Reemplaza siempre el valor hallado en la expresión original: 3(5) + 5 = 15 + 5 = 20. "
                    "Como ambos lados coinciden, la solución es segura."
                ),
            },
        ],
        "rule": "Si a·x + b = c   →   x = (c - b) ÷ a",
        "mistake": "Dividir entre 'a' antes de restar la constante suelta 'b'.",
        "warmups": [
            {
                "q": "En la ecuación 3x + 4 = 19, ¿cuál es el primer paso para despejar x?",
                "opts": ["Restar 4 en ambos lados (3x = 15)", "Dividir 19 entre 3", "Sumar 4 a 19"],
                "ok": 0,
                "fb": "Exacto: primero quitas las 4 unidades sueltas para dejar 3x = 15, y luego x = 5.",
            },
            {
                "q": "Si 4x - 2 = 18, ¿cuánto vale x?",
                "opts": ["4", "5", "20"],
                "ok": 1,
                "fb": "Correcto: 4x = 18 + 2 = 20, y 20 ÷ 4 = 5.",
            },
        ],
    },
    {
        "id": "g6_est_09",
        "grade": "6°",
        "stage": 2,
        "topic": "Media, mediana y rango",
        "title": "Módulo 6 · Estadística descriptiva: resumen y dispersión de datos",
        "tag": "DBA 10 y 11 · Datos",
        "dba_ref": "DBA 10 y 11 · Aleatorio",
        "xp": 35,
        "sim_type": "bar_chart",
        "params": {"d1": 4, "d2": 6, "d3": 8, "d4": 6},
        "explore": "Modifica las alturas de las barras para ver cómo cambian la media, la mediana y el rango.",
        "mission_check": lambda p: (p.get("d1", 4) + p.get("d2", 6) + p.get("d3", 8) + p.get("d4", 6)) == 28,
        "presets": [
            {"label": "Equilibrado (4, 6, 8, 6)", "params": {"d1": 4, "d2": 6, "d3": 8, "d4": 6}},
            {"label": "Dato extremo (2, 3, 3, 12)", "params": {"d1": 2, "d2": 3, "d3": 3, "d4": 12}},
            {"label": "Uniforme (7, 7, 7, 7)", "params": {"d1": 7, "d2": 7, "d3": 7, "d4": 7}},
        ],
        "context": (
            "Cuando recolectas calificaciones, tiempos o estaturas, necesitas medidas que resuman todo el grupo "
            "en un solo número representativo y te indiquen qué tan parejos o dispersos están los datos."
        ),
        "steps": [
            {
                "title": "1. Media aritmética (reparto equitativo)",
                "detail": (
                    "La media suma todos los datos y los reparte en partes iguales entre el total de observaciones. "
                    "Para (4, 6, 8, 6), la suma es 24 y al dividir entre 4 datos obtenemos Media = 6."
                ),
                "try_params": {"d1": 4, "d2": 6, "d3": 8, "d4": 6},
                "try_label": "Ver el conjunto (4, 6, 8, 6) con media = 6",
            },
            {
                "title": "2. Mediana (el valor del centro ordenado)",
                "detail": (
                    "Ordena siempre los datos de menor a mayor. Si hay una cantidad par de datos (como 4), la mediana es el "
                    "promedio de los dos valores centrales. En (2, 3, 3, 12) los dos del centro son 3 y 3, así que Mediana = 3 "
                    "(mucho más fiel que la media 5 cuando hay un dato extremo como 12)."
                ),
                "try_params": {"d1": 2, "d2": 3, "d3": 3, "d4": 12},
                "try_label": "Probar el efecto de un dato extremo en (2, 3, 3, 12)",
            },
            {
                "title": "3. Rango (amplitud entre extremos)",
                "detail": (
                    "El rango mide qué tan separados están los datos: Rango = Dato mayor - Dato menor. "
                    "Si todos los datos son iguales, el rango es 0."
                ),
                "try_params": {"d1": 7, "d2": 7, "d3": 7, "d4": 7},
                "try_label": "Ver datos idénticos (7, 7, 7, 7) con rango = 0",
            },
        ],
        "rule": "Media = Suma ÷ n   ·   Mediana = Centro ordenado   ·   Rango = Máx - Mín",
        "mistake": "Calcular la mediana sin haber ordenado primero los datos de menor a mayor.",
        "warmups": [
            {
                "q": "¿Cuál es la mediana de los datos ordenados: 3, 5, 9, 11?",
                "opts": ["5", "7", "9"],
                "ok": 1,
                "fb": "Exacto: el promedio entre los dos valores centrales (5 y 9) es (5 + 9) ÷ 2 = 7.",
            },
            {
                "q": "En el grupo (15, 8, 22, 10), ¿cuál es el rango?",
                "opts": ["14", "7", "12"],
                "ok": 0,
                "fb": "Correcto: el mayor es 22 y el menor es 8; 22 - 8 = 14.",
            },
        ],
    },
]

GRADE_6_EXERCISES = {
    "g6_p1_enteros": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Estás en -4 en la recta numérica y avanzas 7 pasos hacia la derecha. ¿En qué número quedas?",
            "answer": 3,
            "unit": "",
            "hint": "4 pasos te llevan al 0 y sobran 3 pasos más a la derecha.",
            "explanation": "-4 + 7 = 3.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "La temperatura estaba en 5 °C y bajó 9 °C durante la madrugada. ¿Cuál es la temperatura final?",
            "answer": -4,
            "unit": "°C",
            "hint": "Desde 5 °C bajas 5 grados hasta 0 °C y luego bajas 4 grados más.",
            "explanation": "5 - 9 = -4 °C.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "¿Cuál es el valor absoluto |-8|, es decir, la distancia entre -8 y el origen 0?",
            "answer": 8,
            "unit": "unidades",
            "hint": "El valor absoluto cuenta los pasos hasta el cero sin signo negativo.",
            "explanation": "|-8| = 8 unidades.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Un submarino está a -6 m y sube 6 m. ¿A qué profundidad queda respecto al nivel del mar?",
            "answer": 0,
            "unit": "m",
            "hint": "-6 y +6 son números opuestos.",
            "explanation": "-6 + 6 = 0 m.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Calcula el resultado de: -3 - 5 + 10",
            "answer": 2,
            "unit": "",
            "hint": "Primero retrocede: -3 - 5 = -8, y luego avanza 10 pasos a la derecha.",
            "explanation": "-8 + 10 = 2.",
        },
    ],
    "g6_p2_fracciones": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Escribe el valor decimal equivalente a la fracción propia 3/4.",
            "answer": 0.75,
            "unit": "",
            "hint": "Divide 3 entre 4 (tres cuartos equivalen al 75%).",
            "explanation": "3 ÷ 4 = 0.75.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "Al convertir la fracción impropia 7/4 a número mixto, ¿cuántos enteros completos se forman?",
            "answer": 1,
            "unit": "enteros",
            "hint": "4 cuartos forman 1 entero y quedan 3/4.",
            "explanation": "7/4 = 1 entero y 3/4.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Si simplificas al máximo la fracción 6/8, ¿cuál es el numerador de la fracción irreducible?",
            "answer": 3,
            "unit": "",
            "hint": "Divide numerador y denominador entre 2.",
            "explanation": "6/8 = 3/4, numerador = 3.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "¿A cuántos enteros completos equivale la fracción 12/4?",
            "answer": 3,
            "unit": "enteros",
            "hint": "Divide 12 entre 4.",
            "explanation": "12 ÷ 4 = 3 enteros exactos.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Convierte el número mixto '2 enteros y 1/2' a fracción impropia. ¿Cuál es su numerador?",
            "answer": 5,
            "unit": "",
            "hint": "En 2 enteros hay 4 medios; súmale 1 medio más.",
            "explanation": "2 × 2 + 1 = 5 (fracción 5/2).",
        },
    ],
    "g6_p3_angulos": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "¿Cuánto mide el ángulo complementario de un ángulo de 35°?",
            "answer": 55,
            "unit": "°",
            "hint": "Dos ángulos complementarios suman 90°.",
            "explanation": "90° - 35° = 55°.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "¿Cuánto mide el ángulo suplementario de un ángulo obtuso de 115°?",
            "answer": 65,
            "unit": "°",
            "hint": "Dos ángulos suplementarios suman 180°.",
            "explanation": "180° - 115° = 65°.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "¿Cuántos grados mide exactamente un ángulo recto?",
            "answer": 90,
            "unit": "°",
            "hint": "Es la mitad de un ángulo llano (180°).",
            "explanation": "Un ángulo recto mide 90°.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Para un ángulo de 48°, resta su complemento (42°) de su suplemento (132°). ¿Cuánto da?",
            "answer": 90,
            "unit": "°",
            "hint": "Calcula 132 - 42.",
            "explanation": "132° - 42° = 90° (siempre hay 90° de diferencia).",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Dos ángulos son suplementarios (suman 180°) y uno mide el doble del otro. ¿Cuánto mide el ángulo menor?",
            "answer": 60,
            "unit": "°",
            "hint": "x + 2x = 180° → 3x = 180°.",
            "explanation": "180° ÷ 3 = 60° (y el mayor mide 120°).",
        },
    ],
    "g6_p4_tri_anatomia": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "¿Cuántas alturas diferentes se pueden trazar en total dentro o fuera de un triángulo?",
            "answer": 3,
            "unit": "alturas",
            "hint": "Hay una altura perpendicular por cada uno de sus lados.",
            "explanation": "Todo triángulo tiene 3 vértices y 3 alturas.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "Un triángulo rectángulo tiene lados de 6 cm, 8 cm y 10 cm. Si tomas el lado de 8 cm como base, ¿cuánto mide su altura?",
            "answer": 6,
            "unit": "cm",
            "hint": "Los dos catetos (6 y 8) forman un ángulo recto entre sí.",
            "explanation": "La altura perpendicular a la base de 8 cm es el otro cateto: 6 cm.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Un triángulo obtusángulo tiene base de 10 cm y una altura exterior de 4 cm. ¿Cuál es su área?",
            "answer": 20,
            "unit": "cm²",
            "hint": "Aunque la altura caiga por fuera, la fórmula sigue siendo (base × altura) ÷ 2.",
            "explanation": "(10 × 4) ÷ 2 = 20 cm².",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Un triángulo tiene base 5 cm y altura 2 cm. Si duplicas su altura a 4 cm, ¿en cuántos cm² aumenta su área?",
            "answer": 5,
            "unit": "cm²",
            "hint": "Área inicial = 5 cm²; área nueva = 10 cm².",
            "explanation": "10 - 5 = 5 cm² de aumento.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Un triángulo tiene área de 24 cm² y su base mide 8 cm. ¿Cuánto mide su altura?",
            "answer": 6,
            "unit": "cm",
            "hint": "h = (2 × 24) ÷ 8.",
            "explanation": "48 ÷ 8 = 6 cm.",
        },
    ],
    "g6_p5_tri_clasif": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "¿Cuánto suman siempre los tres ángulos internos de cualquier triángulo?",
            "answer": 180,
            "unit": "°",
            "hint": "Equivale a un ángulo llano.",
            "explanation": "∠A + ∠B + ∠C = 180°.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "En un triángulo escaleno dos ángulos miden 50° y 60°. ¿Cuánto mide el tercer ángulo?",
            "answer": 70,
            "unit": "°",
            "hint": "Resta 50 + 60 de 180.",
            "explanation": "180° - 110° = 70°.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "¿Cuánto mide cada uno de los tres ángulos internos de un triángulo equilátero?",
            "answer": 60,
            "unit": "°",
            "hint": "Divide 180° en 3 ángulos iguales.",
            "explanation": "180° ÷ 3 = 60°.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Un triángulo rectángulo isósceles tiene un ángulo de 90° y dos ángulos iguales. ¿Cuánto mide cada ángulo agudo?",
            "answer": 45,
            "unit": "°",
            "hint": "Quedan 90° por repartir en dos ángulos iguales.",
            "explanation": "(180° - 90°) ÷ 2 = 45°.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Un triángulo tiene ángulos de 30°, 40° y 110°. ¿Por cuántos grados supera su ángulo obtuso a un ángulo recto (90°)?",
            "answer": 20,
            "unit": "°",
            "hint": "Calcula 110° - 90°.",
            "explanation": "110° - 90° = 20°.",
        },
    ],
    "g6_p6_tri_cierre": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Si los dos lados cortos de una figura miden 3 cm y 4 cm, ¿cuánto suman juntos?",
            "answer": 7,
            "unit": "cm",
            "hint": "Suma 3 + 4.",
            "explanation": "3 + 4 = 7 cm (el tercer lado debe ser menor que 7 cm).",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "Dos lados de un triángulo miden 4 cm y 5 cm. ¿Cuál es el máximo valor entero que puede medir el tercer lado?",
            "answer": 8,
            "unit": "cm",
            "hint": "El tercer lado debe ser estrictamente menor que 4 + 5 = 9.",
            "explanation": "Como debe ser menor que 9 cm, el máximo entero es 8 cm.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Intentas armar un triángulo con varillas de 10 cm, 3 cm y 4 cm. ¿Cuántos centímetros faltan para que los dos lados cortos igualen al largo?",
            "answer": 3,
            "unit": "cm",
            "hint": "Los dos cortos suman 3 + 4 = 7 cm frente a 10 cm.",
            "explanation": "10 - 7 = 3 cm de separación.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Un triángulo isósceles tiene dos lados de 6 cm cada uno. ¿Cuál es el máximo valor entero posible para su base?",
            "answer": 11,
            "unit": "cm",
            "hint": "La base debe ser menor que 6 + 6 = 12 cm.",
            "explanation": "El máximo entero menor que 12 es 11 cm.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Si construyes un triángulo equilátero donde cada lado mide 7 cm, ¿cuál es su perímetro?",
            "answer": 21,
            "unit": "cm",
            "hint": "Suma sus tres lados iguales: 7 + 7 + 7.",
            "explanation": "3 × 7 = 21 cm.",
        },
    ],
    "g6_tri_04": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Calcula el área de un triángulo de base 8 cm y altura 5 cm.",
            "answer": 20,
            "unit": "cm²",
            "hint": "Multiplica base × altura y divide entre 2.",
            "explanation": "(8 × 5) ÷ 2 = 20 cm².",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "Una vela triangular mide 12 m de base y 7 m de altura. ¿Cuál es su área?",
            "answer": 42,
            "unit": "m²",
            "hint": "(12 × 7) ÷ 2.",
            "explanation": "84 ÷ 2 = 42 m².",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Un triángulo tiene área de 30 cm² y base de 10 cm. ¿Cuánto mide su altura?",
            "answer": 6,
            "unit": "cm",
            "hint": "Multiplica el área por 2 y divide entre la base.",
            "explanation": "(30 × 2) ÷ 10 = 6 cm.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "El área de un banderín triangular es 27 cm² y su altura mide 9 cm. ¿Cuánto mide su base?",
            "answer": 6,
            "unit": "cm",
            "hint": "b = (2 × 27) ÷ 9.",
            "explanation": "54 ÷ 9 = 6 cm.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Un rectángulo de 9 cm × 6 cm se corta por su diagonal en dos triángulos iguales. ¿Cuál es el área de cada triángulo?",
            "answer": 27,
            "unit": "cm²",
            "hint": "Cada triángulo es la mitad del rectángulo de 54 cm².",
            "explanation": "(9 × 6) ÷ 2 = 27 cm².",
        },
    ],
    "g6_area_05": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Calcula el área de un rectángulo de base 7 cm y altura 4 cm.",
            "answer": 28,
            "unit": "cm²",
            "hint": "Multiplica base × altura.",
            "explanation": "7 × 4 = 28 cm².",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "Calcula el perímetro del mismo rectángulo de 7 cm de base y 4 cm de altura.",
            "answer": 22,
            "unit": "cm",
            "hint": "Suma los 4 lados: 7 + 4 + 7 + 4.",
            "explanation": "2 × (7 + 4) = 22 cm.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Un terreno cuadrado tiene un perímetro total de 36 m. ¿Cuál es su área?",
            "answer": 81,
            "unit": "m²",
            "hint": "Halla primero el lado (36 ÷ 4 = 9 m) y luego elévalo al cuadrado.",
            "explanation": "Lado = 9 m → Área = 9 × 9 = 81 m².",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Un romboide tiene base de 8 cm, lado inclinado de 5 cm y altura perpendicular de 4 cm. ¿Cuál es su área?",
            "answer": 32,
            "unit": "cm²",
            "hint": "Usa la base por la altura perpendicular (no el lado inclinado).",
            "explanation": "8 × 4 = 32 cm².",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Para ese mismo romboide de base 8 cm y lado inclinado 5 cm, ¿cuál es su perímetro?",
            "answer": 26,
            "unit": "cm",
            "hint": "El perímetro sí suma los cuatro bordes exteriores: 2 × (8 + 5).",
            "explanation": "8 + 5 + 8 + 5 = 26 cm.",
        },
    ],
    "g6_circ_06": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Si el radio de un círculo mide 5 cm, ¿cuánto mide su diámetro?",
            "answer": 10,
            "unit": "cm",
            "hint": "El diámetro es el doble del radio.",
            "explanation": "d = 2 × 5 = 10 cm.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "Con π = 3.14, calcula la longitud (perímetro) de una circunferencia de radio 5 cm.",
            "answer": 31.4,
            "unit": "cm",
            "hint": "L = 2 × 3.14 × 5.",
            "explanation": "3.14 × 10 = 31.4 cm.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Con π = 3.14, calcula el área de ese mismo círculo de radio 5 cm.",
            "answer": 78.5,
            "unit": "cm²",
            "hint": "A = 3.14 × 5² = 3.14 × 25.",
            "explanation": "3.14 × 25 = 78.5 cm².",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Una rueda tiene diámetro de 8 cm. Con π = 3.14, ¿cuánto avanza en una vuelta completa?",
            "answer": 25.12,
            "unit": "cm",
            "hint": "L = π × diámetro = 3.14 × 8.",
            "explanation": "3.14 × 8 = 25.12 cm.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Un disco circular tiene diámetro de 6 cm. Con π = 3.14, ¿cuál es su área?",
            "answer": 28.26,
            "unit": "cm²",
            "hint": "Halla primero el radio (6 ÷ 2 = 3 cm) y luego aplica 3.14 × 3².",
            "explanation": "r = 3 → 3.14 × 9 = 28.26 cm².",
        },
    ],
    "g6_vol_07": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Calcula el volumen de un prisma rectangular de 4 cm de largo, 3 cm de ancho y 2 cm de alto.",
            "answer": 24,
            "unit": "cm³",
            "hint": "V = largo × ancho × alto.",
            "explanation": "4 × 3 × 2 = 24 cm³.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "¿Cuál es el volumen de un cubo perfecto cuya arista mide 5 cm?",
            "answer": 125,
            "unit": "cm³",
            "hint": "V = 5 × 5 × 5.",
            "explanation": "5³ = 125 cm³.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Un tanque rectangular tiene un área de base de 15 m² y una altura de 4 m. ¿Cuál es su volumen?",
            "answer": 60,
            "unit": "m³",
            "hint": "V = Área de la base × altura.",
            "explanation": "15 × 4 = 60 m³.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Una caja tiene volumen de 72 cm³, largo 6 cm y ancho 4 cm. ¿Cuánto mide su altura?",
            "answer": 3,
            "unit": "cm",
            "hint": "La base mide 6 × 4 = 24 cm²; divide 72 entre 24.",
            "explanation": "72 ÷ 24 = 3 cm.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Calcula el área superficial total (las 6 caras) de una caja de 4 cm × 3 cm × 2 cm.",
            "answer": 52,
            "unit": "cm²",
            "hint": "A_sup = 2 × (4×3 + 4×2 + 3×2).",
            "explanation": "2 × (12 + 8 + 6) = 2 × 26 = 52 cm².",
        },
    ],
    "g6_ecu_08": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Resuelve la ecuación de la balanza: 2x + 3 = 11",
            "answer": 4,
            "unit": "",
            "hint": "Resta 3 en ambos lados (2x = 8) y divide entre 2.",
            "explanation": "(11 - 3) ÷ 2 = 4.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "Halla el valor de x en: 3x + 5 = 20",
            "answer": 5,
            "unit": "",
            "hint": "3x = 20 - 5 = 15.",
            "explanation": "15 ÷ 3 = 5.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Si el cuádruple de un número menos 2 es igual a 18 (4x - 2 = 18), ¿cuál es el número?",
            "answer": 5,
            "unit": "",
            "hint": "Suma 2 en ambos lados: 4x = 20.",
            "explanation": "20 ÷ 4 = 5.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "Resuelve: 5x + 10 = 45",
            "answer": 7,
            "unit": "",
            "hint": "5x = 45 - 10 = 35.",
            "explanation": "35 ÷ 5 = 7.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Dos bolsas iguales de peso x más una pesa de 7 kg equilibran 25 kg (2x + 7 = 25). ¿Cuánto pesa cada bolsa?",
            "answer": 9,
            "unit": "kg",
            "hint": "2x = 25 - 7 = 18.",
            "explanation": "18 ÷ 2 = 9 kg.",
        },
    ],
    "g6_est_09": [
        {
            "level": "Ejercicio 1 de 5 · Básico",
            "prompt": "Calcula la media aritmética (promedio) de los datos: 4, 6, 8, 6.",
            "answer": 6,
            "unit": "",
            "hint": "Suma los 4 valores (24) y divide entre 4.",
            "explanation": "(4 + 6 + 8 + 6) ÷ 4 = 24 ÷ 4 = 6.",
        },
        {
            "level": "Ejercicio 2 de 5 · Intermedio",
            "prompt": "Halla la mediana del conjunto ordenado: 3, 5, 9, 11.",
            "answer": 7,
            "unit": "",
            "hint": "Promedia los dos números centrales (5 y 9).",
            "explanation": "(5 + 9) ÷ 2 = 7.",
        },
        {
            "level": "Ejercicio 3 de 5 · Aplicado",
            "prompt": "Calcula el rango de las temperaturas: 12 °C, 4 °C, 19 °C, 7 °C.",
            "answer": 15,
            "unit": "°C",
            "hint": "Rango = Temperatura máxima - Temperatura mínima.",
            "explanation": "19 - 4 = 15 °C.",
        },
        {
            "level": "Ejercicio 4 de 5 · Análisis",
            "prompt": "¿Cuál es la media aritmética de 10, 12, 14 y 16?",
            "answer": 13,
            "unit": "",
            "hint": "Suma total = 52; divide entre 4.",
            "explanation": "52 ÷ 4 = 13.",
        },
        {
            "level": "Ejercicio 5 de 5 · Reto",
            "prompt": "Tus primeras tres notas son 4, 5 y 6. ¿Qué cuarta nota necesitas para que tu promedio final sea 5?",
            "answer": 5,
            "unit": "",
            "hint": "Para promediar 5 en 4 notas, la suma total debe ser 5 × 4 = 20.",
            "explanation": "4 + 5 + 6 = 15; 20 - 15 = 5.",
        },
    ],
}


def gen_grade_6_challenge(mod_id: str) -> dict:
    """Genera ejercicios dinámicos nuevos para cualquier módulo de Grado 6.°."""
    if mod_id == "g6_p1_enteros":
        a = random.randint(-9, -2)
        b = random.randint(4, 14)
        return {
            "prompt": f"En la recta numérica partes de {a} y avanzas {b} pasos a la derecha. ¿A qué número llegas?",
            "answer": a + b,
            "unit": "",
            "hint": f"Suma {a} + ({b}).",
            "explanation": f"{a} + {b} = {a + b}.",
        }
    if mod_id == "g6_p2_fracciones":
        den = random.choice([3, 4, 5, 6])
        ent = random.randint(1, 3)
        rem = random.randint(1, den - 1)
        num = ent * den + rem
        return {
            "prompt": f"Al expresar la fracción impropia {num}/{den} como número mixto, ¿cuántos enteros completos tiene?",
            "answer": ent,
            "unit": "enteros",
            "hint": f"Divide {num} entre {den} y toma el cociente entero.",
            "explanation": f"{num}/{den} = {ent} enteros y {rem}/{den}.",
        }
    if mod_id == "g6_p3_angulos":
        ang = random.randint(25, 155)
        return {
            "prompt": f"¿Cuánto mide el ángulo suplementario de un ángulo de {ang}°?",
            "answer": 180 - ang,
            "unit": "°",
            "hint": "Resta el ángulo dado de 180°.",
            "explanation": f"180° - {ang}° = {180 - ang}°.",
        }
    if mod_id == "g6_p4_tri_anatomia":
        b = random.randint(5, 12)
        h = random.randint(3, 9)
        area = (b * h) / 2
        return {
            "prompt": f"Un triángulo obtusángulo tiene base {b} cm y altura exterior {h} cm. ¿Cuál es su área?",
            "answer": area,
            "unit": "cm²",
            "hint": f"A = ({b} × {h}) ÷ 2.",
            "explanation": f"({b} × {h}) ÷ 2 = {area} cm².",
        }
    if mod_id == "g6_p5_tri_clasif":
        a1 = random.randint(30, 75)
        a2 = random.randint(35, 75)
        a3 = 180 - a1 - a2
        return {
            "prompt": f"Dos ángulos internos de un triángulo miden {a1}° y {a2}°. ¿Cuánto mide el tercer ángulo?",
            "answer": a3,
            "unit": "°",
            "hint": f"180° - ({a1}° + {a2}°).",
            "explanation": f"180° - {a1 + a2}° = {a3}°.",
        }
    if mod_id == "g6_p6_tri_cierre":
        s1 = random.randint(3, 8)
        s2 = random.randint(4, 9)
        max_s3 = s1 + s2 - 1
        return {
            "prompt": f"Dos lados de un triángulo miden {s1} cm y {s2} cm. ¿Cuál es el máximo valor entero del tercer lado?",
            "answer": max_s3,
            "unit": "cm",
            "hint": f"Debe ser menor que {s1} + {s2} = {s1 + s2}.",
            "explanation": f"El máximo entero menor que {s1 + s2} es {max_s3} cm.",
        }
    if mod_id == "g6_tri_04":
        b = random.randint(4, 14)
        h = random.randint(3, 10)
        area = (b * h) / 2
        return {
            "prompt": f"Calcula el área de un triángulo de base {b} cm y altura {h} cm.",
            "answer": area,
            "unit": "cm²",
            "hint": f"({b} × {h}) ÷ 2.",
            "explanation": f"({b} × {h}) ÷ 2 = {area} cm².",
        }
    if mod_id == "g6_area_05":
        b = random.randint(4, 12)
        h = random.randint(3, 9)
        return {
            "prompt": f"Un romboide tiene base {b} cm y altura perpendicular {h} cm. ¿Cuál es su área?",
            "answer": b * h,
            "unit": "cm²",
            "hint": "Área = base × altura.",
            "explanation": f"{b} × {h} = {b * h} cm².",
        }
    if mod_id == "g6_circ_06":
        r = random.randint(2, 8)
        area = round(3.14 * r * r, 2)
        return {
            "prompt": f"Con π = 3.14, calcula el área de un círculo de radio {r} cm.",
            "answer": area,
            "unit": "cm²",
            "hint": f"A = 3.14 × {r}² = 3.14 × {r*r}.",
            "explanation": f"3.14 × {r*r} = {area} cm².",
        }
    if mod_id == "g6_vol_07":
        l = random.randint(2, 7)
        w = random.randint(2, 6)
        h = random.randint(2, 6)
        return {
            "prompt": f"Calcula el volumen de un prisma rectangular de {l} cm × {w} cm × {h} cm.",
            "answer": l * w * h,
            "unit": "cm³",
            "hint": f"{l} × {w} × {h}.",
            "explanation": f"{l} × {w} × {h} = {l * w * h} cm³.",
        }
    if mod_id == "g6_ecu_08":
        a = random.randint(2, 5)
        x = random.randint(2, 9)
        b = random.randint(1, 10)
        c = a * x + b
        return {
            "prompt": f"Resuelve la ecuación de la balanza: {a}x + {b} = {c}",
            "answer": x,
            "unit": "",
            "hint": f"({c} - {b}) ÷ {a}.",
            "explanation": f"({c} - {b}) ÷ {a} = {x}.",
        }
    # g6_est_09
    base_v = random.randint(3, 10)
    vals = [base_v - 2, base_v, base_v, base_v + 2]
    return {
        "prompt": f"Calcula la media aritmética de los datos: {vals[0]}, {vals[1]}, {vals[2]}, {vals[3]}.",
        "answer": base_v,
        "unit": "",
        "hint": "Suma los 4 datos y divide entre 4.",
        "explanation": f"La suma es {sum(vals)} y {sum(vals)} ÷ 4 = {base_v}.",
    }


# Alias de compatibilidad
MODULES = GRADE_6_MODULES
EXERCISES = GRADE_6_EXERCISES
gen_challenge = gen_grade_6_challenge