"""
============================================================================
CURSOS GEOMATH TECH — GRADO 6° (CONOCIMIENTOS PREVIOS + 30 TEMAS DE 6°)
Pensamiento Numérico, Espacial, Métrico, Variacional y Aleatorio (MEN Colombia).
5 módulos de conocimientos previos (Etapa 1) + 30 módulos de 6° (Etapa 2) · DBA 1–11.
============================================================================
"""

import random


def _ex(
    idx: int,
    level_name: str,
    prompt: str,
    answer: float,
    unit: str,
    hint: str,
    explanation: str,
    sim_params: dict | None = None,
    error_type: str = "",
) -> dict:
    return {
        "level": f"Ejercicio {idx} de 5 · {level_name}",
        "prompt": prompt,
        "answer": answer,
        "unit": unit,
        "hint": hint,
        "explanation": explanation,
        "sim_params": sim_params or {},
        "error_type": error_type,
    }


GRADE_6_MODULES: list[dict] = [
    # ==================================================================
    # ETAPA 1: CONOCIMIENTOS PREVIOS (CP1 A CP5)
    # ==================================================================
    {
        "id": "g6_prev_01",
        "code": "CP1",
        "stage": 1,
        "dba": "Conocimientos previos · Pensamiento Numérico",
        "title": "Conocimientos previos · Operaciones con naturales y jerarquía de cálculo",
        "summary": "Repaso de adición, sustracción, multiplicación, división y orden de resolución con paréntesis.",
        "piar_guide": "Resuelve primero lo que está dentro de paréntesis, luego multiplicaciones/divisiones y al final sumas/restas.",
        "sim_type": "recta_numerica",
        "sim_params": {"a": 0, "b": 8},
        "steps": [
            {
                "title": "Paso 1 · Prioridad de los paréntesis",
                "text": "Si una expresión tiene paréntesis, calcula primero su interior antes de operar con los números de afuera.",
                "trigger": {"label": "Explorar escala de 0 a 8", "params": {"a": 0, "b": 8}},
            },
            {
                "title": "Paso 2 · Multiplicación y división antes que suma y resta",
                "text": "En 8 + 4 × 3 se resuelve primero 4 × 3 = 12 y luego 8 + 12 = 20.",
            },
            {
                "title": "Paso 3 · Verificación en problemas de compras",
                "text": "Calcula el costo parcial de cada grupo de artículos y luego suma o resta del dinero disponible.",
            },
        ],
    },
    {
        "id": "g6_prev_02",
        "code": "CP2",
        "stage": 1,
        "dba": "Conocimientos previos · Pensamiento Numérico",
        "title": "Conocimientos previos · Múltiplos, divisores, MCM y MCD",
        "summary": "Identificación de factores, divisibilidad básica, mínimo común múltiplo y máximo común divisor.",
        "piar_guide": "Los múltiplos crecen multiplicando (4, 8, 12...); los divisores caben exactos dentro del número.",
        "sim_type": "proporcionalidad",
        "sim_params": {"k": 4, "x": 3},
        "steps": [
            {
                "title": "Paso 1 · Múltiplos y mínimo común múltiplo (MCM)",
                "text": "El MCM de dos números es el menor múltiplo positivo que comparten (por ejemplo, MCM(4, 6) = 12).",
                "trigger": {"label": "Ver secuencia de múltiplos de 4", "params": {"k": 4, "x": 3}},
            },
            {
                "title": "Paso 2 · Divisores y máximo común divisor (MCD)",
                "text": "El MCD es el mayor número que divide exactamente a dos cantidades sin dejar residuo.",
            },
            {
                "title": "Paso 3 · Coincidencias periódicas",
                "text": "Cuando dos eventos se repiten cada cierto tiempo, vuelven a coincidir en el MCM de sus períodos.",
            },
        ],
    },
    {
        "id": "g6_prev_03",
        "code": "CP3",
        "stage": 1,
        "dba": "Conocimientos previos · Pensamiento Numérico",
        "title": "Conocimientos previos · Noción visual de fracción y reparto equitativo",
        "summary": "Lectura de partes iguales de una unidad, mitades, cuartos, tercios y repartos cotidianos.",
        "piar_guide": "Cuenta primero el total de partes iguales en que se divide la figura y luego las partes sombreadas.",
        "sim_type": "fracciones",
        "sim_params": {"num": 1, "den": 4},
        "steps": [
            {
                "title": "Paso 1 · Partes iguales de un todo",
                "text": "Una fracción solo representa partes válidas cuando todas las divisiones de la unidad tienen exactamente el mismo tamaño.",
                "trigger": {"label": "Visualizar 1/4 de la unidad", "params": {"num": 1, "den": 4}},
            },
            {
                "title": "Paso 2 · Mitades, tercios y cuartos",
                "text": "1/2 equivale a dividir entre 2; 1/3 entre 3; 1/4 entre 4.",
                "trigger": {"label": "Visualizar 1/2 de la unidad", "params": {"num": 1, "den": 2}},
            },
            {
                "title": "Paso 3 · Complemento para completar la unidad",
                "text": "Si tomas 3/8 de una torta, quedan 8/8 − 3/8 = 5/8 de torta.",
            },
        ],
    },
    {
        "id": "g6_prev_04",
        "code": "CP4",
        "stage": 1,
        "dba": "Conocimientos previos · Pensamiento Métrico",
        "title": "Conocimientos previos · Unidades de medida y perímetro básico",
        "summary": "Conversiones esenciales (m a cm, kg a g, horas a minutos) y suma de bordes de figuras planas.",
        "piar_guide": "1 metro = 100 cm, 1 kilogramo = 1000 g y 1 hora = 60 minutos.",
        "sim_type": "area_compuesta",
        "sim_params": {"base": 6, "altura": 4},
        "steps": [
            {
                "title": "Paso 1 · Equivalencias de longitud, masa y tiempo",
                "text": "Multiplica por 100 para pasar de metros a centímetros; por 1000 de kilogramos a gramos; por 60 de horas a minutos.",
                "trigger": {"label": "Observar rectángulo de 6 × 4", "params": {"base": 6, "altura": 4}},
            },
            {
                "title": "Paso 2 · Perímetro como recorrido alrededor",
                "text": "El perímetro es la suma de las longitudes de todos los lados exteriores de un polígono.",
            },
            {
                "title": "Paso 3 · Misma unidad antes de sumar",
                "text": "Antes de sumar dos medidas, asegúrate de convertir ambas a la misma unidad.",
            },
        ],
    },
    {
        "id": "g6_prev_05",
        "code": "CP5",
        "stage": 1,
        "dba": "Conocimientos previos · Pensamiento Aleatorio",
        "title": "Conocimientos previos · Lectura de tablas de frecuencia y pictogramas",
        "summary": "Extracción de totales, diferencias y frecuencias máximas a partir de registros organizados.",
        "piar_guide": "Revisa siempre cuánto vale cada símbolo o ícono en la leyenda del pictograma.",
        "sim_type": "recta_numerica",
        "sim_params": {"a": 2, "b": 8},
        "steps": [
            {
                "title": "Paso 1 · Frecuencia absoluta y total",
                "text": "La frecuencia indica cuántas veces se repite cada categoría; la suma de todas las frecuencias es el total encuestado.",
                "trigger": {"label": "Comparar frecuencias en escala", "params": {"a": 2, "b": 8}},
            },
            {
                "title": "Paso 2 · Comparación entre categorías",
                "text": "Para saber cuánto más tiene una categoría que otra, resta la frecuencia menor de la mayor.",
            },
            {
                "title": "Paso 3 · Escala en pictogramas",
                "text": "Multiplica el número de íconos dibujados por el valor unitario de cada ícono.",
            },
        ],
    },

    # ==================================================================
    # ETAPA 2: 30 TEMAS COMPLETOS DE GRADO 6° (01 A 30 · DBA 1 A 11)
    # ==================================================================
    {
        "id": "g6_p1_enteros",
        "code": "01",
        "stage": 2,
        "dba": "DBA 1 · Pensamiento Numérico",
        "title": "Números enteros, recta numérica, adición y sustracción",
        "summary": "Comprensión de los enteros positivos y negativos respecto al origen 0, desplazamientos y operaciones básicas.",
        "piar_guide": "Usa colores diferenciados (azul para avanzar a la derecha +, rojo para retroceder a la izquierda −) desde el 0.",
        "sim_type": "recta_numerica",
        "sim_params": {"a": -4, "b": 6},
        "steps": [
            {
                "title": "Paso 1 · El origen 0 y el sentido de los signos",
                "text": "En la recta numérica el 0 es el punto de referencia. Hacia la derecha se ubican los enteros positivos (+) y hacia la izquierda los enteros negativos (−).",
                "trigger": {"label": "Ubicar −4 y +6 en la recta", "params": {"a": -4, "b": 6}},
            },
            {
                "title": "Paso 2 · Adición con igual y diferente signo",
                "text": "Si tienen el mismo signo se suman sus valores absolutos y se conserva el signo. Si tienen distinto signo se restan y prevalece el signo del de mayor distancia al cero.",
                "trigger": {"label": "Simular desplazamiento de −7 a +3", "params": {"a": -7, "b": 3}},
            },
            {
                "title": "Paso 3 · Sustracción como suma del opuesto",
                "text": "Restar un número entero equivale a sumar su opuesto aditivo: a − (−b) = a + b.",
            },
        ],
    },
    {
        "id": "g6_p2_fracciones",
        "code": "02",
        "stage": 2,
        "dba": "DBA 2 · Pensamiento Numérico",
        "title": "Fracciones, decimales y porcentajes como representaciones",
        "summary": "Interpretación parte-todo, conversión entre fracción, decimal y porcentaje, y fracción como operador.",
        "piar_guide": "Observa primero en cuántas partes iguales se divide la unidad (denominador) y cuántas se toman (numerador).",
        "sim_type": "fracciones",
        "sim_params": {"num": 3, "den": 4},
        "steps": [
            {
                "title": "Paso 1 · Numerador y denominador",
                "text": "El denominador indica en cuántas partes iguales se divide la unidad; el numerador cuántas de esas partes se consideran.",
                "trigger": {"label": "Representar 3/4 en el simulador", "params": {"num": 3, "den": 4}},
            },
            {
                "title": "Paso 2 · Equivalencia decimal y porcentual",
                "text": "Al dividir numerador entre denominador se obtiene el decimal (3 ÷ 4 = 0.75), y al multiplicar por 100 se obtiene el porcentaje (75%).",
                "trigger": {"label": "Representar 2/5 (0.40 = 40%)", "params": {"num": 2, "den": 5}},
            },
            {
                "title": "Paso 3 · Fracción de una cantidad",
                "text": "Para calcular a/b de una cantidad N, divide N entre b y multiplica el resultado por a.",
            },
        ],
    },
    {
        "id": "g6_p3_proporcionalidad",
        "code": "03",
        "stage": 2,
        "dba": "DBA 3 · Pensamiento Numérico",
        "title": "Proporcionalidad directa e inversa en situaciones cotidianas",
        "summary": "Identificación de la constante de proporcionalidad y resolución mediante reducción a la unidad.",
        "piar_guide": "Verifica primero si al duplicar una magnitud la otra también se duplica (directa) o se reduce a la mitad (inversa).",
        "sim_type": "proporcionalidad",
        "sim_params": {"k": 3, "x": 4},
        "steps": [
            {
                "title": "Paso 1 · Razón constante y/x = k (Directa)",
                "text": "Dos magnitudes son directamente proporcionales cuando su cociente es constante: si 1 cuaderno cuesta $3, 4 cuadernos cuestan 4 × $3 = $12.",
                "trigger": {"label": "Probar constante k = 3", "params": {"k": 3, "x": 4}},
            },
            {
                "title": "Paso 2 · Producto constante x · y = k (Inversa)",
                "text": "Dos magnitudes son inversamente proporcionales cuando al aumentar una, la otra disminuye manteniendo constante su producto.",
                "trigger": {"label": "Probar constante k = 5", "params": {"k": 5, "x": 3}},
            },
            {
                "title": "Paso 3 · Método de reducción a la unidad",
                "text": "Calcula siempre el valor correspondiente a 1 unidad antes de hallar el valor para cualquier otra cantidad.",
            },
        ],
    },
    {
        "id": "g6_tri_04",
        "code": "04",
        "stage": 2,
        "dba": "DBA 4 · Pensamiento Métrico",
        "title": "Área del triángulo y su relación con el rectángulo",
        "summary": "Deducción geométrica de A = (base × altura) ÷ 2 a partir de la mitad de un rectángulo o paralelogramo.",
        "piar_guide": "Multiplica primero base × altura y al final divide siempre entre 2.",
        "sim_type": "triangulo_anatomia",
        "sim_params": {"base": 8, "altura": 5, "desplazamiento": 4},
        "steps": [
            {
                "title": "Paso 1 · Dos triángulos iguales forman un rectángulo",
                "text": "Al trazar una diagonal en un rectángulo de base b y altura h se obtienen dos triángulos congruentes; cada uno ocupa exactamente la mitad del área.",
                "trigger": {"label": "Ver triángulo de base 8 y altura 5", "params": {"base": 8, "altura": 5, "desplazamiento": 4}},
            },
            {
                "title": "Paso 2 · Fórmula general del área triangular",
                "text": "Área = (base × altura) ÷ 2. La altura debe ser siempre perpendicular (90°) a la base.",
                "trigger": {"label": "Ver triángulo de base 6 y altura 4", "params": {"base": 6, "altura": 4, "desplazamiento": 3}},
            },
            {
                "title": "Paso 3 · Variación proporcional",
                "text": "Si mantienes la base fija y duplicas la altura, el área del triángulo también se duplica.",
            },
        ],
    },
    {
        "id": "g6_cua_05",
        "code": "05",
        "stage": 2,
        "dba": "DBA 4 · Pensamiento Métrico",
        "title": "Cuadrado, rectángulo y cuadriláteros: perímetro y área",
        "summary": "Diferenciación entre contorno lineal (unidades) y superficie interior (unidades cuadradas).",
        "piar_guide": "El perímetro suma los 4 bordes; el área multiplica base por altura perpendicular.",
        "sim_type": "area_compuesta",
        "sim_params": {"base": 8, "altura": 5},
        "steps": [
            {
                "title": "Paso 1 · Perímetro (contorno) vs. Área (superficie)",
                "text": "El perímetro mide la longitud total del borde en cm o m. El área mide cuántas unidades cuadradas cubren el interior en cm² o m².",
                "trigger": {"label": "Observar rectángulo de 8 × 5", "params": {"base": 8, "altura": 5}},
            },
            {
                "title": "Paso 2 · Área del cuadrado y del rectángulo",
                "text": "En el rectángulo A = base × altura. En el cuadrado, como todos sus lados son iguales, A = lado × lado = lado².",
                "trigger": {"label": "Observar cuadrado de 6 × 6", "params": {"base": 6, "altura": 6}},
            },
            {
                "title": "Paso 3 · Suma de ángulos interiores = 360°",
                "text": "Todo cuadrilátero convexo se divide en dos triángulos mediante una diagonal, por lo que sus 4 ángulos suman 360°.",
            },
        ],
    },
    {
        "id": "g6_cir_06",
        "code": "06",
        "stage": 2,
        "dba": "DBA 5 · Pensamiento Métrico",
        "title": "Circunferencia y círculo: el número π, longitud y área",
        "summary": "Relación entre radio (r), diámetro (D = 2r), longitud L = 2πr y área A = πr² usando π ≈ 3.14.",
        "piar_guide": "Verifica siempre si el enunciado entrega el radio (centro al borde) o el diámetro (borde a borde).",
        "sim_type": "poligono_regular",
        "sim_params": {"n": 8, "lado": 5},
        "steps": [
            {
                "title": "Paso 1 · Radio, diámetro y el número π ≈ 3.14",
                "text": "El diámetro mide el doble del radio (D = 2r). Al dividir la longitud de cualquier circunferencia entre su diámetro siempre resulta π ≈ 3.14.",
                "trigger": {"label": "Aproximar círculo con polígono de 8 lados", "params": {"n": 8, "lado": 5}},
            },
            {
                "title": "Paso 2 · Longitud de la circunferencia (perímetro)",
                "text": "L = 2 × π × r = π × D. Mide el contorno del círculo en unidades lineales (cm, m).",
            },
            {
                "title": "Paso 3 · Área del círculo",
                "text": "A = π × r². Primero eleva el radio al cuadrado (r × r) y luego multiplica por 3.14.",
            },
        ],
    },
    {
        "id": "g6_pri_07",
        "code": "07",
        "stage": 2,
        "dba": "DBA 5 · Pensamiento Métrico",
        "title": "Prismas y cuerpos geométricos 3D: volumen y superficie",
        "summary": "Cálculo del espacio ocupado (V = largo × ancho × alto) y área total de las caras en cubos y prismas.",
        "piar_guide": "El volumen cuenta cuántos cubitos unitarios de 1 × 1 × 1 caben dentro de la caja.",
        "sim_type": "area_compuesta",
        "sim_params": {"base": 5, "altura": 4},
        "steps": [
            {
                "title": "Paso 1 · De 2D a 3D: área de la base por altura",
                "text": "Un prisma rectangular tiene tres dimensiones: largo (l), ancho (w) y alto (h). Su volumen es V = l × w × h.",
                "trigger": {"label": "Visualizar base de 5 × 4", "params": {"base": 5, "altura": 4}},
            },
            {
                "title": "Paso 2 · Volumen del cubo",
                "text": "En un cubo todas las aristas miden lo mismo (a), por lo que V = a × a × a = a³.",
            },
            {
                "title": "Paso 3 · Unidades cúbicas y capacidad",
                "text": "El volumen se expresa en cm³ o m³. Un cubo de 10 cm de arista tiene 1000 cm³, equivalente a 1 litro.",
            },
        ],
    },
    {
        "id": "g6_ecu_08",
        "code": "08",
        "stage": 2,
        "dba": "DBA 9 · Pensamiento Variacional",
        "title": "Ecuaciones de primer grado y balanza algebraica",
        "summary": "Resolución de ecuaciones lineales de la forma x + a = b y ax + b = c conservando el equilibrio.",
        "piar_guide": "Lo que sumes, restes o dividas en un plato de la balanza debes hacerlo exactamente igual en el otro plato.",
        "sim_type": "proporcionalidad",
        "sim_params": {"k": 2, "x": 4},
        "steps": [
            {
                "title": "Paso 1 · Principio de equilibrio de la igualdad",
                "text": "Una ecuación representa una balanza en equilibrio: ambos miembros tienen exactamente el mismo valor numérico.",
                "trigger": {"label": "Modelar relación lineal 2x", "params": {"k": 2, "x": 4}},
            },
            {
                "title": "Paso 2 · Despeje mediante operaciones inversas",
                "text": "Para resolver ax + b = c, primero resta b en ambos lados (ax = c − b) y luego divide entre a: x = (c − b) ÷ a.",
            },
            {
                "title": "Paso 3 · Verificación de la solución",
                "text": "Sustituye el valor hallado de x en la ecuación original para comprobar que ambos lados dan el mismo resultado.",
            },
        ],
    },
    {
        "id": "g6_est_09",
        "code": "09",
        "stage": 2,
        "dba": "DBA 10–11 · Pensamiento Aleatorio",
        "title": "Estadística descriptiva: media, mediana, moda y rango",
        "summary": "Organización de conjuntos de datos y cálculo de medidas de tendencia central y dispersión.",
        "piar_guide": "Antes de calcular la mediana o el rango, ordena siempre todos los datos de menor a mayor.",
        "sim_type": "recta_numerica",
        "sim_params": {"a": 2, "b": 8},
        "steps": [
            {
                "title": "Paso 1 · Media aritmética (promedio)",
                "text": "Se obtiene sumando todos los datos y dividiendo el total entre la cantidad de observaciones.",
                "trigger": {"label": "Observar amplitud de datos de 2 a 8", "params": {"a": 2, "b": 8}},
            },
            {
                "title": "Paso 2 · Mediana y moda",
                "text": "La mediana es el dato ubicado exactamente en el centro al ordenar de menor a mayor. La moda es el valor con mayor frecuencia.",
            },
            {
                "title": "Paso 3 · Rango como medida de dispersión",
                "text": "El rango mide la diferencia entre el dato máximo y el dato mínimo: Rango = Mayor − Menor.",
            },
        ],
    },
    {
        "id": "g6_t10_orden_abs",
        "code": "10",
        "stage": 2,
        "dba": "DBA 1 · Pensamiento Numérico",
        "title": "Orden, comparación y valor absoluto en números enteros",
        "summary": "Relaciones mayor que (>), menor que (<), opuestos aditivos y valor absoluto |n| en la recta numérica.",
        "piar_guide": "Entre dos números negativos siempre es mayor el que está más cerca del cero (más a la derecha).",
        "sim_type": "recta_numerica",
        "sim_params": {"a": -8, "b": -2},
        "steps": [
            {
                "title": "Paso 1 · Criterio de orden en la recta",
                "text": "Todo número ubicado a la derecha de otro en la recta numérica es mayor. Por ejemplo, −2 > −8 porque −2 está a 2 unidades del cero y −8 está a 8 unidades.",
                "trigger": {"label": "Comparar −8 y −2 en la recta", "params": {"a": -8, "b": -2}},
            },
            {
                "title": "Paso 2 · Valor absoluto y opuesto aditivo",
                "text": "El valor absoluto |n| mide la distancia desde n hasta 0 sin importar el signo: |−9| = 9 y |+9| = 9. Dos números son opuestos si suman 0.",
                "trigger": {"label": "Ver opuestos −6 y +6", "params": {"a": -6, "b": 6}},
            },
            {
                "title": "Paso 3 · Comparación en contextos reales",
                "text": "Una temperatura de −2 °C es más cálida (mayor) que una de −10 °C, y una profundidad de −5 m está más cerca de la superficie que −20 m.",
            },
        ],
    },
    {
        "id": "g6_t11_mult_div_z",
        "code": "11",
        "stage": 2,
        "dba": "DBA 1 · Pensamiento Numérico",
        "title": "Multiplicación y división exacta de números enteros",
        "summary": "Aplicación de la ley de signos en productos y cocientes de enteros y variación uniforme.",
        "piar_guide": "Signos iguales dan resultado positivo (+); signos diferentes dan resultado negativo (−).",
        "sim_type": "recta_numerica",
        "sim_params": {"a": -4, "b": 3},
        "steps": [
            {
                "title": "Paso 1 · Producto como suma reiterada",
                "text": "Multiplicar 3 × (−4) significa repetir 3 veces una disminución de 4 unidades: (−4) + (−4) + (−4) = −12.",
                "trigger": {"label": "Visualizar −4 y +3", "params": {"a": -4, "b": 3}},
            },
            {
                "title": "Paso 2 · Regla de los signos",
                "text": "(+)·(+) = (+), (−)·(−) = (+), (+)·(−) = (−) y (−)·(+) = (−). La misma regla se cumple en la división exacta.",
            },
            {
                "title": "Paso 3 · Variaciones constantes",
                "text": "Si una variable desciende k unidades cada hora durante t horas, el cambio total se modela como t × (−k).",
            },
        ],
    },
    {
        "id": "g6_t12_frac_equiv",
        "code": "12",
        "stage": 2,
        "dba": "DBA 2 · Pensamiento Numérico",
        "title": "Fracciones propias, impropias, mixtas y equivalentes",
        "summary": "Representación parte-todo, simplificación, amplificación y conversión entre números mixtos y fracciones impropias.",
        "piar_guide": "Observa primero en cuántas partes iguales se divide la unidad (denominador) y cuántas se toman (numerador).",
        "sim_type": "fracciones",
        "sim_params": {"num": 3, "den": 4},
        "steps": [
            {
                "title": "Paso 1 · Fracciones propias e impropias",
                "text": "Una fracción propia tiene numerador menor que el denominador (3/4 < 1). Una fracción impropia tiene numerador mayor o igual (7/4 > 1).",
                "trigger": {"label": "Representar 3/4", "params": {"num": 3, "den": 4}},
            },
            {
                "title": "Paso 2 · Amplificación y simplificación",
                "text": "Al multiplicar o dividir numerador y denominador por el mismo entero distinto de cero se obtiene una fracción equivalente (3/4 = 6/8).",
                "trigger": {"label": "Ver 6/8 equivalente a 3/4", "params": {"num": 6, "den": 8}},
            },
            {
                "title": "Paso 3 · Conversión de mixto a impropio",
                "text": "Para convertir un número mixto E a/b a fracción impropia, multiplica el entero por el denominador y suma el numerador: (E × b + a) / b.",
            },
        ],
    },
    {
        "id": "g6_t13_frac_recta",
        "code": "13",
        "stage": 2,
        "dba": "DBA 2 · Pensamiento Numérico",
        "title": "Ubicación de fracciones y decimales en la recta numérica",
        "summary": "Subdivisión de la unidad en partes iguales para ubicar y ordenar números racionales positivos.",
        "piar_guide": "Divide el segmento entre 0 y 1 según el denominador antes de contar las marcas hacia la derecha.",
        "sim_type": "fracciones",
        "sim_params": {"num": 3, "den": 4},
        "steps": [
            {
                "title": "Paso 1 · Subdivisión de cada unidad",
                "text": "Para ubicar a/b en la recta, divide cada unidad en b partes iguales y avanza a segmentos desde el 0.",
                "trigger": {"label": "Observar 3/4 (0.75)", "params": {"num": 3, "den": 4}},
            },
            {
                "title": "Paso 2 · Conversión a expresión decimal",
                "text": "Toda fracción se convierte a número decimal dividiendo el numerador entre el denominador (por ejemplo, 3/4 = 0.75).",
            },
            {
                "title": "Paso 3 · Punto medio entre dos decimales",
                "text": "El número ubicado exactamente a la mitad entre dos decimales x e y se calcula como (x + y) ÷ 2.",
            },
        ],
    },
    {
        "id": "g6_t14_frac_oper",
        "code": "14",
        "stage": 2,
        "dba": "DBA 2 · Pensamiento Numérico",
        "title": "Operaciones con fracciones: suma, resta y fracción de un número",
        "summary": "Adición y sustracción de fracciones homogéneas y heterogéneas y cálculo de partes de una cantidad.",
        "piar_guide": "Para calcular a/b de N, divide primero N entre b y luego multiplica el resultado por a.",
        "sim_type": "fracciones",
        "sim_params": {"num": 3, "den": 5},
        "steps": [
            {
                "title": "Paso 1 · Fracciones homogéneas",
                "text": "Cuando tienen el mismo denominador, se suman o restan directamente los numeradores y se conserva el denominador.",
                "trigger": {"label": "Ver 3/5 de una unidad", "params": {"num": 3, "den": 5}},
            },
            {
                "title": "Paso 2 · Fracciones heterogéneas",
                "text": "Cuando tienen distinto denominador, se amplifican a un denominador común antes de sumar o restar (1/2 + 1/4 = 2/4 + 1/4 = 3/4).",
            },
            {
                "title": "Paso 3 · Fracción como operador",
                "text": "Calcular 3/5 de 40 consiste en dividir 40 en 5 grupos iguales (8) y tomar 3 de ellos (3 × 8 = 24).",
            },
        ],
    },
    {
        "id": "g6_t15_decimales",
        "code": "15",
        "stage": 2,
        "dba": "DBA 2 · Pensamiento Numérico",
        "title": "Números decimales: valor posicional y operaciones básicas",
        "summary": "Lectura de décimas, centésimas y milésimas, adición, sustracción y producto por enteros y potencias de 10.",
        "piar_guide": "Alinea siempre los puntos decimales en columna antes de sumar o restar.",
        "sim_type": "recta_numerica",
        "sim_params": {"a": 2, "b": 6},
        "steps": [
            {
                "title": "Paso 1 · Décimas, centésimas y milésimas",
                "text": "La primera cifra después del punto indica décimas (0.1), la segunda centésimas (0.01) y la tercera milésimas (0.001).",
                "trigger": {"label": "Explorar escala de 2 a 6", "params": {"a": 2, "b": 6}},
            },
            {
                "title": "Paso 2 · Suma y resta alineada",
                "text": "Completa con ceros a la derecha si es necesario para igualar cifras decimales antes de sumar o restar.",
            },
            {
                "title": "Paso 3 · Multiplicación por 10, 100 y 1000",
                "text": "Al multiplicar un decimal por 10 el punto avanza 1 lugar a la derecha; por 100 avanza 2 lugares.",
            },
        ],
    },
    {
        "id": "g6_t16_porcentajes",
        "code": "16",
        "stage": 2,
        "dba": "DBA 3 · Pensamiento Numérico",
        "title": "Razones, porcentajes y descuentos en situaciones cotidianas",
        "summary": "Comprensión del porcentaje como razón de denominador 100 y cálculo de rebajas e incrementos.",
        "piar_guide": "Recuerda: 50% es la mitad (÷ 2), 25% la cuarta parte (÷ 4) y 10% la décima parte (÷ 10).",
        "sim_type": "proporcionalidad",
        "sim_params": {"k": 2, "x": 5},
        "steps": [
            {
                "title": "Paso 1 · El porcentaje como fracción de 100",
                "text": "Un porcentaje p% representa p partes de cada 100 (p/100). Así, 25% = 25/100 = 0.25.",
                "trigger": {"label": "Ver proporción base", "params": {"k": 2, "x": 5}},
            },
            {
                "title": "Paso 2 · Cálculo de porcentaje de una cantidad",
                "text": "Para hallar el p% de N, multiplica N × p y divide entre 100.",
            },
            {
                "title": "Paso 3 · Descuentos e incrementos",
                "text": "En un descuento se resta el porcentaje calculado al precio inicial; en un impuesto o incremento se suma.",
            },
        ],
    },
    {
        "id": "g6_t17_prop_directa",
        "code": "17",
        "stage": 2,
        "dba": "DBA 3 · Pensamiento Numérico",
        "title": "Proporcionalidad directa y regla de tres simple",
        "summary": "Magnitudes que crecen o disminuyen en la misma proporción manteniendo constante y/x = k.",
        "piar_guide": "Calcula primero el valor de 1 unidad (reducción a la unidad) antes de multiplicar por la cantidad pedida.",
        "sim_type": "proporcionalidad",
        "sim_params": {"k": 3, "x": 4},
        "steps": [
            {
                "title": "Paso 1 · Constante de proporcionalidad k",
                "text": "Dos magnitudes son directamente proporcionales cuando al duplicar o triplicar una, la otra también se duplica o triplica.",
                "trigger": {"label": "Probar constante k = 3", "params": {"k": 3, "x": 4}},
            },
            {
                "title": "Paso 2 · Reducción a la unidad",
                "text": "Si 3 cuadernos cuestan $12, 1 cuaderno cuesta $4 (k = 4). Entonces 7 cuadernos cuestan 7 × $4 = $28.",
            },
            {
                "title": "Paso 3 · Regla de tres simple directa",
                "text": "Plantea la igualdad de razones a/b = c/x y despeja x = (b × c) ÷ a.",
            },
        ],
    },
    {
        "id": "g6_t18_prop_inversa",
        "code": "18",
        "stage": 2,
        "dba": "DBA 3 · Pensamiento Numérico",
        "title": "Proporcionalidad inversa y reparto proporcional",
        "summary": "Magnitudes cuyo producto x · y = k permanece constante (más trabajadores, menos tiempo).",
        "piar_guide": "Verifica si al aumentar una magnitud la otra disminuye en la misma proporción.",
        "sim_type": "proporcionalidad",
        "sim_params": {"k": 6, "x": 4},
        "steps": [
            {
                "title": "Paso 1 · Producto constante x · y = k",
                "text": "En la proporcionalidad inversa, si duplicas las personas que hacen un trabajo al mismo ritmo, el tiempo se divide entre 2.",
                "trigger": {"label": "Ver relación k = 6", "params": {"k": 6, "x": 4}},
            },
            {
                "title": "Paso 2 · Cálculo de la magnitud desconocida",
                "text": "Si x₁ personas tardan y₁ horas, entonces x₂ personas tardarán (x₁ × y₁) ÷ x₂ horas.",
            },
            {
                "title": "Paso 3 · Reparto proporcional directo",
                "text": "Para repartir una cantidad en partes proporcionales a 2 y 3, divide el total entre (2 + 3 = 5) partes iguales.",
            },
        ],
    },
    {
        "id": "g6_t19_angulos",
        "code": "19",
        "stage": 2,
        "dba": "DBA 6 · Pensamiento Espacial",
        "title": "El ángulo: abertura, clasificación, complemento y suplemento",
        "summary": "Medida en grados sexagesimales, ángulos agudos, rectos, obtusos, llanos, complementarios y suplementarios.",
        "piar_guide": "Usa el ángulo recto de 90° como referencia visual para distinguir agudos (< 90°) y obtusos (> 90°).",
        "sim_type": "poligono_regular",
        "sim_params": {"n": 4, "lado": 5},
        "steps": [
            {
                "title": "Paso 1 · Clasificación según su abertura",
                "text": "Agudo: entre 0° y 90°. Recto: exactamente 90°. Obtuso: entre 90° y 180°. Llano: 180°.",
                "trigger": {"label": "Observar ángulos rectos de 90°", "params": {"n": 4, "lado": 5}},
            },
            {
                "title": "Paso 2 · Ángulos complementarios (90°)",
                "text": "Dos ángulos son complementarios cuando sus medidas suman exactamente 90°.",
                "trigger": {"label": "Observar triángulo equilátero (60°)", "params": {"n": 3, "lado": 5}},
            },
            {
                "title": "Paso 3 · Ángulos suplementarios (180°)",
                "text": "Dos ángulos son suplementarios cuando sus medidas suman 180° (forman un ángulo llano).",
            },
        ],
    },
    {
        "id": "g6_t20_paralelas",
        "code": "20",
        "stage": 2,
        "dba": "DBA 6 · Pensamiento Espacial",
        "title": "Ángulos entre rectas paralelas y una secante",
        "summary": "Ángulos opuestos por el vértice, adyacentes sobre una recta, correspondientes y alternos internos.",
        "piar_guide": "Los ángulos opuestos por el vértice siempre miden exactamente lo mismo.",
        "sim_type": "poligono_regular",
        "sim_params": {"n": 6, "lado": 5},
        "steps": [
            {
                "title": "Paso 1 · Opuestos por el vértice y adyacentes",
                "text": "Cuando dos rectas se cortan, los ángulos opuestos son iguales y dos ángulos vecinos sobre la misma recta suman 180°.",
                "trigger": {"label": "Explorar simetría en hexágono", "params": {"n": 6, "lado": 5}},
            },
            {
                "title": "Paso 2 · Paralelas cortadas por una secante",
                "text": "Al cortar dos rectas paralelas con una transversal, los ángulos correspondientes y alternos internos conservan la misma medida.",
            },
            {
                "title": "Paso 3 · Colaterales internos",
                "text": "Los dos ángulos interiores situados del mismo lado de la secante son suplementarios (suman 180°).",
            },
        ],
    },
    {
        "id": "g6_t21_tri_altura",
        "code": "21",
        "stage": 2,
        "dba": "DBA 6 · Pensamiento Espacial",
        "title": "Vértices, lados y altura de un triángulo (interior vs. exterior)",
        "summary": "Identificación de base y altura perpendicular en triángulos acutángulos, rectángulos y obtusángulos.",
        "piar_guide": "La altura siempre forma un ángulo de 90° con la base o con su prolongación.",
        "sim_type": "triangulo_anatomia",
        "sim_params": {"base": 8, "altura": 5, "desplazamiento": 3},
        "steps": [
            {
                "title": "Paso 1 · Altura interior",
                "text": "La altura es el segmento perpendicular trazado desde un vértice hasta el lado opuesto (base).",
                "trigger": {"label": "Ver altura interior", "params": {"base": 8, "altura": 5, "desplazamiento": 3}},
            },
            {
                "title": "Paso 2 · Altura exterior en triángulos obtusángulos",
                "text": "Cuando el vértice superior se desplaza fuera de la base, el triángulo es obtusángulo y su altura cae sobre la prolongación.",
                "trigger": {"label": "Ver altura exterior", "params": {"base": 5, "altura": 4, "desplazamiento": 7}},
            },
            {
                "title": "Paso 3 · Validez de la fórmula de área",
                "text": "Aunque la altura caiga por fuera de la base, el área sigue siendo exactamente (base × altura) ÷ 2.",
            },
        ],
    },
    {
        "id": "g6_t22_tri_clasif",
        "code": "22",
        "stage": 2,
        "dba": "DBA 6 · Pensamiento Espacial",
        "title": "Clasificación de triángulos y suma de ángulos internos (180°)",
        "summary": "Clasificación por lados (equilátero, isósceles, escaleno) y por ángulos; teorema de los 180°.",
        "piar_guide": "Para hallar el tercer ángulo de un triángulo, suma los dos conocidos y réstalos de 180°.",
        "sim_type": "triangulo_anatomia",
        "sim_params": {"base": 6, "altura": 5, "desplazamiento": 3},
        "steps": [
            {
                "title": "Paso 1 · Clasificación por lados",
                "text": "Equilátero (3 lados iguales y 3 ángulos de 60°), isósceles (2 lados iguales) y escaleno (3 lados distintos).",
                "trigger": {"label": "Ver triángulo simétrico", "params": {"base": 6, "altura": 5, "desplazamiento": 3}},
            },
            {
                "title": "Paso 2 · Clasificación por ángulos",
                "text": "Acutángulo (3 ángulos agudos), rectángulo (1 ángulo recto de 90°) y obtusángulo (1 ángulo obtuso > 90°).",
            },
            {
                "title": "Paso 3 · Suma constante de 180°",
                "text": "En todo triángulo plano, la suma de sus tres ángulos interiores es siempre 180°.",
            },
        ],
    },
    {
        "id": "g6_t23_tri_cierre",
        "code": "23",
        "stage": 2,
        "dba": "DBA 6 · Pensamiento Espacial",
        "title": "Desigualdad triangular: condición de cierre de un triángulo",
        "summary": "Verificación de existencia de triángulos a partir de tres segmentos dados (a + b > c).",
        "piar_guide": "Suma siempre los dos lados más cortos; si esa suma no supera al lado más largo, el triángulo no cierra.",
        "sim_type": "triangulo_anatomia",
        "sim_params": {"base": 6, "altura": 4, "desplazamiento": 3},
        "steps": [
            {
                "title": "Paso 1 · ¿Cuándo cierran tres lados?",
                "text": "La suma de las longitudes de los dos lados menores debe ser estrictamente mayor que la del lado mayor.",
                "trigger": {"label": "Explorar triángulo de base 6", "params": {"base": 6, "altura": 4, "desplazamiento": 3}},
            },
            {
                "title": "Paso 2 · Caso válido de cierre",
                "text": "Con lados 5, 6 y 8 se cumple 5 + 6 = 11 > 8, por lo que los extremos sí se unen formando un vértice.",
                "trigger": {"label": "Explorar triángulo de base 8", "params": {"base": 8, "altura": 5, "desplazamiento": 4}},
            },
            {
                "title": "Paso 3 · Rango de valores del tercer lado",
                "text": "Dados dos lados a y b, el tercer lado x siempre cumple: |a − b| < x < a + b.",
            },
        ],
    },
    {
        "id": "g6_t24_poligonos",
        "code": "24",
        "stage": 2,
        "dba": "DBA 6 · Pensamiento Espacial",
        "title": "Polígonos regulares: lados, ángulos interiores y diagonales",
        "summary": "Propiedades de pentágonos, hexágonos y octágonos regulares mediante (n − 2) × 180°.",
        "piar_guide": "Cuenta los lados n del polígono; desde un vértice siempre se forman (n − 2) triángulos.",
        "sim_type": "poligono_regular",
        "sim_params": {"n": 6, "lado": 5},
        "steps": [
            {
                "title": "Paso 1 · Suma de ángulos interiores",
                "text": "Al trazar diagonales desde un vértice se obtienen (n − 2) triángulos, por lo que la suma interior es (n − 2) × 180°.",
                "trigger": {"label": "Explorar hexágono regular (n = 6)", "params": {"n": 6, "lado": 5}},
            },
            {
                "title": "Paso 2 · Medida de cada ángulo interior",
                "text": "En un polígono regular de n lados iguales, cada ángulo mide [(n − 2) × 180°] ÷ n.",
                "trigger": {"label": "Explorar pentágono regular (n = 5)", "params": {"n": 5, "lado": 6}},
            },
            {
                "title": "Paso 3 · Diagonales desde un vértice",
                "text": "Desde un único vértice de un polígono de n lados se pueden trazar exactamente (n − 3) diagonales.",
            },
        ],
    },
    {
        "id": "g6_t25_cartesiano",
        "code": "25",
        "stage": 2,
        "dba": "DBA 7 · Pensamiento Espacial",
        "title": "El plano cartesiano: coordenadas (x, y) y los cuatro cuadrantes",
        "summary": "Localización de puntos mediante pares ordenados (abscisa x, ordenada y) en los cuadrantes I, II, III y IV.",
        "piar_guide": "Desplázate primero horizontalmente (eje X) y luego verticalmente (eje Y).",
        "sim_type": "recta_numerica",
        "sim_params": {"a": -3, "b": 4},
        "steps": [
            {
                "title": "Paso 1 · Orden del par (x, y)",
                "text": "La primera coordenada x indica el movimiento horizontal desde (0, 0) y la segunda y indica el movimiento vertical.",
                "trigger": {"label": "Ubicar posiciones −3 y +4", "params": {"a": -3, "b": 4}},
            },
            {
                "title": "Paso 2 · Signos en los cuatro cuadrantes",
                "text": "Cuadrante I: (+, +). Cuadrante II: (−, +). Cuadrante III: (−, −). Cuadrante IV: (+, −).",
                "trigger": {"label": "Ubicar posiciones −5 y +2", "params": {"a": -5, "b": 2}},
            },
            {
                "title": "Paso 3 · Distancias horizontales y verticales",
                "text": "Entre dos puntos con igual ordenada y, la distancia horizontal es |x₂ − x₁|.",
            },
        ],
    },
    {
        "id": "g6_t26_traslacion",
        "code": "26",
        "stage": 2,
        "dba": "DBA 7 · Pensamiento Espacial",
        "title": "Traslación y reflexión de figuras en el plano cartesiano",
        "summary": "Movimientos rígidos que conservan forma y tamaño (isometrías): desplazamiento y simetría axial.",
        "piar_guide": "En una traslación o reflexión los lados y el área de la figura NO cambian.",
        "sim_type": "area_compuesta",
        "sim_params": {"base": 6, "altura": 4},
        "steps": [
            {
                "title": "Paso 1 · Traslación mediante vector (dx, dy)",
                "text": "Trasladar una figura consiste en sumar dx a todas sus coordenadas x y dy a todas sus coordenadas y sin girarla.",
                "trigger": {"label": "Observar figura base 6 × 4", "params": {"base": 6, "altura": 4}},
            },
            {
                "title": "Paso 2 · Reflexión respecto a los ejes",
                "text": "Al reflejar sobre el eje Y cambia el signo de x: (x, y) → (−x, y). Sobre el eje X cambia el signo de y: (x, y) → (x, −y).",
            },
            {
                "title": "Paso 3 · Conservación de medidas (Isometría)",
                "text": "Tanto la traslación como la reflexión conservan intactos los ángulos, las longitudes de los lados y el área.",
            },
        ],
    },
    {
        "id": "g6_t27_homotecia",
        "code": "27",
        "stage": 2,
        "dba": "DBA 7 · Pensamiento Espacial",
        "title": "Rotación y homotecia (ampliación y reducción a escala)",
        "summary": "Giros alrededor del origen y cambios de tamaño proporcionales mediante factor de escala k.",
        "piar_guide": "Cuando duplicas los lados de un rectángulo (k = 2), su área se multiplica por 2² = 4.",
        "sim_type": "proporcionalidad",
        "sim_params": {"k": 2, "x": 4},
        "steps": [
            {
                "title": "Paso 1 · Rotación alrededor del origen",
                "text": "Al girar una figura 90°, 180° o 270°, sus lados mantienen exactamente su longitud y su área.",
            },
            {
                "title": "Paso 2 · Factor de escala k en longitudes",
                "text": "Al ampliar o reducir una figura por un factor k, cada lado y su perímetro se multiplican por k.",
                "trigger": {"label": "Ampliar con factor k = 2", "params": {"k": 2, "x": 4}},
            },
            {
                "title": "Paso 3 · Efecto k² en el área",
                "text": "Como el área crece tanto a lo largo como a lo ancho, el área nueva se multiplica por k².",
            },
        ],
    },
    {
        "id": "g6_t28_compuestas",
        "code": "28",
        "stage": 2,
        "dba": "DBA 4 · Pensamiento Métrico",
        "title": "Perímetro y área de figuras compuestas por descomposición",
        "summary": "Cálculo de superficies irregulares dividiéndolas en rectángulos y triángulos conocidos o por sustracción.",
        "piar_guide": "Divide la figura en rectángulos y triángulos simples antes de sumar o restar sus áreas.",
        "sim_type": "area_compuesta",
        "sim_params": {"base": 8, "altura": 6},
        "steps": [
            {
                "title": "Paso 1 · Estrategia de descomposición aditiva",
                "text": "Divide una figura compuesta en dos rectángulos o en un rectángulo más un triángulo y suma sus áreas parciales.",
                "trigger": {"label": "Ver rectángulo de 8 × 6", "params": {"base": 8, "altura": 6}},
            },
            {
                "title": "Paso 2 · Estrategia de sustracción",
                "text": "Calcula el área del rectángulo completo que envuelve la figura y réstale el área de la región recortada.",
            },
            {
                "title": "Paso 3 · Contorno exterior",
                "text": "Para el perímetro de una figura compuesta, suma únicamente los segmentos que forman el borde exterior.",
            },
        ],
    },
    {
        "id": "g6_t29_rampas",
        "code": "29",
        "stage": 2,
        "dba": "DBA 5 · Pensamiento Métrico",
        "title": "Pendiente, inclinación y diseño de rampas accesibles (NTC 4143)",
        "summary": "Aplicación de razones, porcentajes y geometría al diseño universal de rampas en el colegio.",
        "piar_guide": "Pendiente (%) = (altura vertical h ÷ largo horizontal L) × 100.",
        "sim_type": "triangulo_anatomia",
        "sim_params": {"base": 8, "altura": 2, "desplazamiento": 0},
        "steps": [
            {
                "title": "Paso 1 · Fórmula de pendiente porcentual",
                "text": "Pendiente (%) = (altura h ÷ largo horizontal L) × 100. Una pendiente alta dificulta el desplazamiento autónomo en silla de ruedas.",
                "trigger": {"label": "Ver perfil triangular de rampa", "params": {"base": 8, "altura": 2, "desplazamiento": 0}},
            },
            {
                "title": "Paso 2 · Norma técnica de accesibilidad NTC 4143",
                "text": "Para garantizar seguridad y autonomía, la pendiente recomendada en rampas peatonales no debe superar el 8%.",
                "trigger": {"label": "Comparar con inclinación mayor", "params": {"base": 6, "altura": 4, "desplazamiento": 0}},
            },
            {
                "title": "Paso 3 · Cálculo del largo horizontal requerido",
                "text": "Para salvar un desnivel h con una pendiente máxima del 8% (0.08), se necesita un largo L = h ÷ 0.08.",
            },
        ],
    },
    {
        "id": "g6_t30_patrones",
        "code": "30",
        "stage": 2,
        "dba": "DBA 8 · Pensamiento Variacional",
        "title": "Patrones numéricos, secuencias y generalización",
        "summary": "Identificación de reglas de formación aditivas y multiplicativas y cálculo del término n-ésimo.",
        "piar_guide": "Calcula primero la diferencia constante entre un término y el siguiente.",
        "sim_type": "proporcionalidad",
        "sim_params": {"k": 4, "x": 5},
        "steps": [
            {
                "title": "Paso 1 · Regularidades multiplicativas",
                "text": "En una secuencia como 4, 8, 12, 16..., cada posición n se obtiene multiplicando 4 × n.",
                "trigger": {"label": "Ver regla 4n para n = 5", "params": {"k": 4, "x": 5}},
            },
            {
                "title": "Paso 2 · Reglas con término inicial",
                "text": "Si una secuencia inicia en 5 y aumenta de 3 en 3 (5, 8, 11, 14...), su expresión general es 3n + 2.",
            },
            {
                "title": "Paso 3 · Patrones geométricos con palillos",
                "text": "Al unir figuras compartiendo un lado, el número de elementos necesarios sigue una regla lineal an + b.",
            },
        ],
    },
]


GRADE_6_EXERCISES: dict[str, list[dict]] = {
    # ------------------------------------------------------------------
    # EJERCICIOS DE CONOCIMIENTOS PREVIOS (CP1 A CP5)
    # ------------------------------------------------------------------
    "g6_prev_01": [
        _ex(1, "Básico", "Calcula respetando la jerarquía: 8 + 4 × 3.", 20, "", "Resuelve primero 4 × 3 y luego suma 8.", "8 + (4 × 3) = 8 + 12 = 20.", {"a": 0, "b": 8}),
        _ex(2, "Básico", "Calcula el valor de (15 − 7) × 5.", 40, "", "Resuelve primero el paréntesis 15 − 7 = 8.", "8 × 5 = 40.", {"a": 2, "b": 8}),
        _ex(3, "Intermedio", "Calcula 36 ÷ 4 + 2 × 6.", 21, "", "Resuelve la división y la multiplicación por separado y suma.", "9 + 12 = 21.", {"a": 3, "b": 7}),
        _ex(4, "Intermedio", "Calcula 50 − 3 × (4 + 6).", 20, "", "Primero 4 + 6 = 10, luego 3 × 10 = 30.", "50 − 30 = 20.", {"a": 2, "b": 6}),
        _ex(5, "Aplicación", "Compras 4 cuadernos a $3 cada uno y 2 lápices a $2 cada uno. Si pagas con $25, ¿cuánto te devuelven?", 9, "$", "Calcula (4 × 3) + (2 × 2) y réstalo de 25.", "25 − (12 + 4) = 25 − 16 = $9.", {"a": 3, "b": 8}),
    ],
    "g6_prev_02": [
        _ex(1, "Básico", "¿Cuál es el mínimo común múltiplo (MCM) de 4 y 6?", 12, "", "Múltiplos de 4: 4, 8, 12...; de 6: 6, 12...", "El menor múltiplo común de 4 y 6 es 12.", {"k": 4, "x": 3}),
        _ex(2, "Básico", "¿Cuál es el máximo común divisor (MCD) de 18 y 24?", 6, "", "Busca el mayor número que divide exactamente a 18 y a 24.", "Los divisores comunes son 1, 2, 3 y 6; el mayor es 6.", {"k": 6, "x": 4}),
        _ex(3, "Intermedio", "¿Cuál es el menor múltiplo de 7 que es mayor que 30?", 35, "", "Multiplica 7 × 5.", "7 × 4 = 28 y 7 × 5 = 35.", {"k": 7, "x": 5}),
        _ex(4, "Intermedio", "¿Cuánto suman todos los divisores positivos del número 12?", 28, "", "Los divisores de 12 son 1, 2, 3, 4, 6 y 12.", "1 + 2 + 3 + 4 + 6 + 12 = 28.", {"k": 3, "x": 4}),
        _ex(5, "Aplicación", "Un faro destella cada 6 segundos y otro cada 9 segundos. Si coinciden ahora, ¿en cuántos segundos volverán a coincidir?", 18, "s", "Halla el MCM de 6 y 9.", "MCM(6, 9) = 18 segundos.", {"k": 6, "x": 3}),
    ],
    "g6_prev_03": [
        _ex(1, "Básico", "Una pizza se corta en 8 porciones iguales y te comes 3. ¿Cuántas octavas partes quedan?", 5, "octavos", "Resta 8 − 3.", "8/8 − 3/8 = 5/8 (quedan 5 octavos).", {"num": 5, "den": 8}),
        _ex(2, "Básico", "¿Cuánto es la mitad (1/2) de 30?", 15, "", "Divide 30 entre 2.", "30 ÷ 2 = 15.", {"num": 1, "den": 2}),
        _ex(3, "Intermedio", "¿Cuántos minutos equivalen a un cuarto (1/4) de hora?", 15, "min", "Divide 60 minutos entre 4.", "60 ÷ 4 = 15 minutos.", {"num": 1, "den": 4}),
        _ex(4, "Intermedio", "Si 2/3 de una cinta miden 10 cm, ¿cuántos centímetros mide la cinta completa?", 15, "cm", "Cada tercio mide 10 ÷ 2 = 5 cm.", "3 × 5 = 15 cm.", {"num": 2, "den": 3}),
        _ex(5, "Aplicación", "En una bolsa hay 20 canicas; 1/4 son rojas y el resto azules. ¿Cuántas canicas azules hay?", 15, "canicas", "1/4 de 20 = 5 rojas; resta de 20.", "20 − 5 = 15 canicas azules.", {"num": 3, "den": 4}),
    ],
    "g6_prev_04": [
        _ex(1, "Básico", "Convierte 3.5 metros a centímetros.", 350, "cm", "Multiplica 3.5 × 100.", "3.5 × 100 = 350 cm.", {"base": 7, "altura": 5}),
        _ex(2, "Básico", "¿Cuántos minutos hay en 2 horas y media?", 150, "min", "2 horas son 120 min más 30 min.", "(2 × 60) + 30 = 150 minutos.", {"base": 5, "altura": 3}),
        _ex(3, "Intermedio", "Calcula el perímetro de un triángulo equilátero de 9 cm de lado.", 27, "cm", "Suma los 3 lados iguales: 9 + 9 + 9.", "3 × 9 = 27 cm.", {"base": 6, "altura": 3}),
        _ex(4, "Intermedio", "Una caja pesa 2 kg y otra pesa 750 g. ¿Cuántos gramos pesan las dos juntas?", 2750, "g", "Convierte 2 kg = 2000 g y suma 750 g.", "2000 + 750 = 2750 g.", {"base": 8, "altura": 4}),
        _ex(5, "Aplicación", "Una cancha mide 20 m de largo por 12 m de ancho. Si das 2 vueltas completas por su borde, ¿cuántos metros recorres?", 128, "m", "1 vuelta = 2 × (20 + 12) = 64 m.", "2 × 64 = 128 m.", {"base": 8, "altura": 6}),
    ],
    "g6_prev_05": [
        _ex(1, "Básico", "En una tabla de asistencia: Lunes 6, Martes 9 y Miércoles 5 estudiantes. ¿Cuál es el total?", 20, "", "Suma las tres frecuencias.", "6 + 9 + 5 = 20.", {"a": 5, "b": 8}),
        _ex(2, "Básico", "Deportes favoritos: Fútbol 14, Baloncesto 8, Natación 10. ¿Cuál es la diferencia entre el más y el menos elegido?", 6, "", "Resta 14 − 8.", "14 − 8 = 6.", {"a": 4, "b": 8}),
        _ex(3, "Intermedio", "En un pictograma cada dibujo de libro representa 4 libros leídos. Si aparecen 6 dibujos, ¿cuántos libros son?", 24, "libros", "Multiplica 6 × 4.", "6 × 4 = 24 libros.", {"a": 4, "b": 6}),
        _ex(4, "Intermedio", "De 40 encuestados, 12 prefieren ciencias, 18 matemáticas y el resto arte. ¿Cuántos prefieren arte?", 10, "", "Resta 12 + 18 = 30 de 40.", "40 − 30 = 10.", {"a": 2, "b": 8}),
        _ex(5, "Aplicación", "Las ventas de una tienda en 4 días fueron 12, 16, 20 y 24 unidades. ¿Cuál fue el promedio diario?", 18, "unidades", "Suma los 4 días y divide entre 4.", "(12 + 16 + 20 + 24) ÷ 4 = 72 ÷ 4 = 18.", {"a": 3, "b": 8}),
    ],

    # ------------------------------------------------------------------
    # EJERCICIOS DE LOS 30 TEMAS DE GRADO 6° (01 A 30)
    # ------------------------------------------------------------------
    "g6_p1_enteros": [
        _ex(1, "Básico", "Calcula (−4) + (+6).", 2, "", "Signos distintos: resta 6 − 4 y conserva el signo del mayor (+).", "(−4) + (+6) = +2.", {"a": -4, "b": 6}, "signo_invertido"),
        _ex(2, "Básico", "Calcula (−7) + (−5).", -12, "", "Signos iguales: suma 7 + 5 y conserva el signo negativo.", "(−7) + (−5) = −12.", {"a": -7, "b": -5}, "signo_invertido"),
        _ex(3, "Intermedio", "Calcula 6 − (−9).", 15, "", "Restar −9 equivale a sumar +9.", "6 − (−9) = 6 + 9 = 15.", {"a": 6, "b": 8}, "signo_invertido"),
        _ex(4, "Intermedio", "La temperatura pasó de −3 °C en la madrugada a +9 °C al mediodía. ¿Cuál fue el cambio?", 12, "°C", "De −3 a 0 hay 3 grados, más 9 grados hasta +9.", "9 − (−3) = 9 + 3 = 12 °C.", {"a": -3, "b": 8}, "signo_invertido"),
        _ex(5, "Aplicación", "Un ascensor parte del sótano −2 y sube 11 pisos. ¿A qué piso llega?", 9, "piso", "Avanza 11 unidades hacia la derecha desde −2.", "−2 + 11 = +9 (piso 9).", {"a": -2, "b": 8}, "signo_invertido"),
    ],
    "g6_p2_fracciones": [
        _ex(1, "Básico", "Calcula 3/5 de 40.", 24, "", "Divide 40 ÷ 5 y multiplica el resultado por 3.", "40 ÷ 5 = 8; 8 × 3 = 24.", {"num": 3, "den": 5}),
        _ex(2, "Básico", "¿A qué número decimal equivale la fracción 3/4?", 0.75, "", "Divide el numerador 3 entre el denominador 4.", "3 ÷ 4 = 0.75.", {"num": 3, "den": 4}),
        _ex(3, "Intermedio", "Calcula el 25% de 80.", 20, "", "El 25% equivale a la cuarta parte (÷ 4).", "80 ÷ 4 = 20.", {"num": 1, "den": 4}, "falta_multiplicar_100"),
        _ex(4, "Intermedio", "Calcula 1/2 + 1/4 en forma decimal.", 0.75, "", "Convierte 1/2 en 2/4 y suma 1/4.", "2/4 + 1/4 = 3/4 = 0.75.", {"num": 3, "den": 4}),
        _ex(5, "Aplicación", "Un libro tiene 120 páginas. Si leíste 3/8, ¿cuántas páginas leíste?", 45, "págs", "Divide 120 ÷ 8 = 15 y multiplica por 3.", "15 × 3 = 45 páginas.", {"num": 3, "den": 8}),
    ],
    "g6_p3_proporcionalidad": [
        _ex(1, "Básico", "Si 1 cuaderno cuesta $3.5, ¿cuánto cuestan 4 cuadernos?", 14, "$", "Multiplica el valor unitario $3.5 por 4.", "3.5 × 4 = $14.", {"k": 4, "x": 4}),
        _ex(2, "Básico", "Un auto recorre 180 km en 3 horas a velocidad constante. ¿Cuántos km recorre en 5 horas?", 300, "km", "Halla primero los km en 1 hora (180 ÷ 3).", "60 km/h × 5 h = 300 km.", {"k": 6, "x": 5}),
        _ex(3, "Intermedio", "Si 2 pintores tardan 6 horas en pintar un muro, ¿cuántas horas tardarán 4 pintores?", 3, "h", "Proporcionalidad inversa: 2 × 6 = 12.", "12 ÷ 4 = 3 horas.", {"k": 3, "x": 4}),
        _ex(4, "Intermedio", "Un viaje dura 4 horas a 60 km/h. ¿Cuántas horas dura a 80 km/h?", 3, "h", "Distancia total = 4 × 60 = 240 km.", "240 ÷ 80 = 3 horas.", {"k": 3, "x": 8}),
        _ex(5, "Aplicación", "Si 4 metros de tela cuestan $28, ¿cuánto cuestan 9 metros?", 63, "$", "1 metro cuesta $28 ÷ 4 = $7.", "7 × 9 = $63.", {"k": 7, "x": 8}),
    ],
    "g6_tri_04": [
        _ex(1, "Básico", "Calcula el área de un triángulo de base 8 cm y altura 5 cm.", 20, "cm²", "Multiplica base × altura y divide entre 2.", "(8 × 5) ÷ 2 = 40 ÷ 2 = 20 cm².", {"base": 8, "altura": 5, "desplazamiento": 4}, "olvido_dividir_entre_2"),
        _ex(2, "Básico", "Calcula el área de un triángulo de base 12 m y altura 7 m.", 42, "m²", "(12 × 7) ÷ 2.", "(12 × 7) ÷ 2 = 84 ÷ 2 = 42 m².", {"base": 8, "altura": 7, "desplazamiento": 4}, "olvido_dividir_entre_2"),
        _ex(3, "Intermedio", "Un triángulo tiene área de 24 cm² y base de 8 cm. ¿Cuánto mide su altura?", 6, "cm", "El rectángulo doble tendría área 48 cm²; divide entre 8.", "(24 × 2) ÷ 8 = 48 ÷ 8 = 6 cm.", {"base": 8, "altura": 6, "desplazamiento": 4}),
        _ex(4, "Intermedio", "Un banderín triangular mide 30 cm de base y 20 cm de altura. ¿Cuál es su superficie?", 300, "cm²", "(30 × 20) ÷ 2.", "600 ÷ 2 = 300 cm².", {"base": 6, "altura": 4, "desplazamiento": 3}, "olvido_dividir_entre_2"),
        _ex(5, "Aplicación", "Un rectángulo de 10 cm × 6 cm se corta por su diagonal. ¿Qué área tiene cada triángulo?", 30, "cm²", "Cada triángulo es la mitad del rectángulo de 60 cm².", "(10 × 6) ÷ 2 = 30 cm².", {"base": 8, "altura": 6, "desplazamiento": 0}, "olvido_dividir_entre_2"),
    ],
    "g6_cua_05": [
        _ex(1, "Básico", "Calcula el área de un rectángulo de base 9 cm y altura 4 cm.", 36, "cm²", "Multiplica base × altura.", "9 × 4 = 36 cm².", {"base": 8, "altura": 4}),
        _ex(2, "Básico", "Calcula el perímetro de un rectángulo de base 9 cm y altura 4 cm.", 26, "cm", "Suma los 4 lados: 9 + 4 + 9 + 4.", "2 × (9 + 4) = 26 cm.", {"base": 8, "altura": 4}),
        _ex(3, "Intermedio", "Un cuadrado tiene perímetro de 28 m. ¿Cuál es su área?", 49, "m²", "Divide 28 ÷ 4 para hallar el lado y elévalo al cuadrado.", "Lado = 7 m; Área = 7 × 7 = 49 m².", {"base": 7, "altura": 7}),
        _ex(4, "Intermedio", "Un romboide tiene base 11 cm y altura perpendicular 5 cm. ¿Cuál es su área?", 55, "cm²", "A = base × altura.", "11 × 5 = 55 cm².", {"base": 8, "altura": 5}),
        _ex(5, "Aplicación", "Un salón rectangular de 8 m de largo tiene área de 48 m². ¿Cuánto mide su ancho?", 6, "m", "Divide el área 48 entre el largo 8.", "48 ÷ 8 = 6 m.", {"base": 8, "altura": 6}),
    ],
    "g6_cir_06": [
        _ex(1, "Básico", "Si el radio de un círculo mide 7 cm, ¿cuánto mide su diámetro?", 14, "cm", "El diámetro es el doble del radio (D = 2r).", "2 × 7 = 14 cm.", {"n": 8, "lado": 7}, "confusion_radio_diametro"),
        _ex(2, "Básico", "Calcula la longitud de una circunferencia de radio 5 cm (usa π = 3.14).", 31.4, "cm", "L = 2 × 3.14 × r.", "2 × 3.14 × 5 = 31.4 cm.", {"n": 8, "lado": 5}, "confusion_radio_diametro"),
        _ex(3, "Intermedio", "Calcula el área de un círculo de radio 4 cm (usa π = 3.14).", 50.24, "cm²", "A = 3.14 × r² = 3.14 × 16.", "3.14 × 4² = 3.14 × 16 = 50.24 cm².", {"n": 8, "lado": 4}),
        _ex(4, "Intermedio", "Una rueda tiene diámetro de 20 cm. ¿Cuánto avanza en una vuelta completa? (π = 3.14)", 62.8, "cm", "L = π × D = 3.14 × 20.", "3.14 × 20 = 62.8 cm.", {"n": 8, "lado": 6}, "confusion_radio_diametro"),
        _ex(5, "Aplicación", "Un plato circular tiene diámetro de 10 cm. ¿Cuál es su área? (π = 3.14)", 78.5, "cm²", "Halla primero el radio r = 10 ÷ 2 = 5 cm.", "A = 3.14 × 5² = 3.14 × 25 = 78.5 cm².", {"n": 8, "lado": 5}, "confusion_radio_diametro"),
    ],
    "g6_pri_07": [
        _ex(1, "Básico", "Calcula el volumen de una caja rectangular de 5 cm de largo, 3 cm de ancho y 4 cm de alto.", 60, "cm³", "Multiplica largo × ancho × alto.", "5 × 3 × 4 = 60 cm³.", {"base": 5, "altura": 3}),
        _ex(2, "Básico", "Calcula el volumen de un cubo cuya arista mide 4 cm.", 64, "cm³", "Multiplica 4 × 4 × 4.", "4³ = 4 × 4 × 4 = 64 cm³.", {"base": 4, "altura": 4}),
        _ex(3, "Intermedio", "El área de la base de un prisma es 18 cm² y su altura es 5 cm. ¿Cuál es su volumen?", 90, "cm³", "V = Área_base × altura.", "18 × 5 = 90 cm³.", {"base": 6, "altura": 3}),
        _ex(4, "Intermedio", "Calcula el área total de las 6 caras de un cubo de arista 3 cm.", 54, "cm²", "Cada cara cuadrada mide 3 × 3 = 9 cm².", "6 caras × 9 cm² = 54 cm².", {"base": 4, "altura": 3}),
        _ex(5, "Aplicación", "Un acuario de 40 cm × 20 cm × 25 cm se llena hasta la mitad. ¿Cuántos cm³ de agua tiene?", 10000, "cm³", "Calcula el volumen total y divide entre 2.", "(40 × 20 × 25) ÷ 2 = 20000 ÷ 2 = 10000 cm³.", {"base": 8, "altura": 4}),
    ],
    "g6_ecu_08": [
        _ex(1, "Básico", "Resuelve la ecuación x + 9 = 23.", 14, "", "Resta 9 en ambos lados de la igualdad.", "x = 23 − 9 = 14.", {"k": 1, "x": 7}),
        _ex(2, "Básico", "Resuelve la ecuación 4x = 28.", 7, "", "Divide ambos lados entre 4.", "x = 28 ÷ 4 = 7.", {"k": 4, "x": 7}),
        _ex(3, "Intermedio", "Resuelve la ecuación 2x + 5 = 19.", 7, "", "Resta 5 (2x = 14) y luego divide entre 2.", "(19 − 5) ÷ 2 = 14 ÷ 2 = 7.", {"k": 2, "x": 7}),
        _ex(4, "Intermedio", "Resuelve la ecuación 3x − 4 = 17.", 7, "", "Suma 4 (3x = 21) y luego divide entre 3.", "(17 + 4) ÷ 3 = 21 ÷ 3 = 7.", {"k": 3, "x": 7}),
        _ex(5, "Aplicación", "El doble de un número aumentado en 6 es igual a 24. ¿Cuál es el número?", 9, "", "Plantea 2x + 6 = 24.", "2x = 18 → x = 9.", {"k": 2, "x": 8}),
    ],
    "g6_est_09": [
        _ex(1, "Básico", "Calcula la media (promedio) de las notas: 6, 8, 7 y 11.", 8, "", "Suma los 4 datos y divide entre 4.", "(6 + 8 + 7 + 11) ÷ 4 = 32 ÷ 4 = 8.", {"a": 6, "b": 8}),
        _ex(2, "Básico", "En los datos 5, 8, 5, 9, 5, 7, ¿cuál es la moda?", 5, "", "Identifica el dato que más veces se repite.", "El 5 aparece 3 veces (mayor frecuencia).", {"a": 5, "b": 8}),
        _ex(3, "Intermedio", "Halla la mediana de los datos: 12, 4, 9, 15, 7.", 9, "", "Ordena de menor a mayor: 4, 7, 9, 12, 15.", "Al ordenar 5 datos, el central es 9.", {"a": 4, "b": 8}),
        _ex(4, "Intermedio", "Calcula el rango del conjunto de temperaturas: 14 °C, 22 °C, 17 °C, 25 °C, 19 °C.", 11, "°C", "Dato mayor menos dato menor.", "25 − 14 = 11 °C.", {"a": 2, "b": 8}),
        _ex(5, "Aplicación", "El promedio de 3 evaluaciones es 8. Si las dos primeras fueron 7 y 8, ¿cuánto fue la tercera?", 9, "", "La suma de las 3 evaluaciones debe ser 3 × 8 = 24.", "24 − (7 + 8) = 24 − 15 = 9.", {"a": 7, "b": 8}),
    ],
    "g6_t10_orden_abs": [
        _ex(1, "Básico", "Calcula el valor absoluto |−14|.", 14, "", "El valor absoluto mide la distancia al 0 sin signo.", "|−14| = 14 unidades de distancia respecto al 0.", {"a": -7, "b": 0}, "signo_invertido"),
        _ex(2, "Básico", "¿Cuál es el opuesto aditivo del número entero −19?", 19, "", "Cambia el signo manteniendo la misma distancia al 0.", "El opuesto de −19 es +19 porque (−19) + (+19) = 0.", {"a": -6, "b": 6}, "signo_invertido"),
        _ex(3, "Intermedio", "Calcula el resultado de |−6| + |−4|.", 10, "", "Halla primero cada valor absoluto y luego suma.", "|−6| = 6 y |−4| = 4; luego 6 + 4 = 10.", {"a": -6, "b": 4}, "signo_invertido"),
        _ex(4, "Intermedio", "Entre −12, −5, −9 y −2, ¿cuál es el número mayor?", -2, "", "Es mayor el negativo que está más cerca del 0.", "En la recta numérica −2 está más a la derecha que −5, −9 y −12.", {"a": -8, "b": -2}, "signo_invertido"),
        _ex(5, "Aplicación", "Si |x| = 11 y x está a la izquierda del cero, ¿qué valor tiene x?", -11, "", "A la izquierda del 0 están los enteros negativos.", "Los números a distancia 11 del 0 son +11 y −11; a la izquierda está −11.", {"a": -8, "b": 8}, "signo_invertido"),
    ],
    "g6_t11_mult_div_z": [
        _ex(1, "Básico", "Calcula (−6) × 4.", -24, "", "Signos diferentes producen resultado negativo.", "(−6) × 4 = −(6 × 4) = −24.", {"a": -6, "b": 4}, "signo_invertido"),
        _ex(2, "Básico", "Calcula (−5) × (−7).", 35, "", "El producto de dos enteros negativos es positivo.", "(−5) × (−7) = +(5 × 7) = 35.", {"a": -5, "b": -7}, "signo_invertido"),
        _ex(3, "Intermedio", "Calcula (−36) ÷ 9.", -4, "", "Divide 36 ÷ 9 y aplica el signo negativo.", "(−36) ÷ 9 = −4.", {"a": -4, "b": 8}, "signo_invertido"),
        _ex(4, "Intermedio", "Calcula (−48) ÷ (−6).", 8, "", "Cociente entre dos negativos es positivo.", "(−48) ÷ (−6) = +8.", {"a": -8, "b": -6}, "signo_invertido"),
        _ex(5, "Aplicación", "Un congelador baja 3 °C cada hora durante 5 horas. ¿Cuál es la variación total?", -15, "°C", "Multiplica 5 × (−3).", "5 × (−3 °C) = −15 °C.", {"a": -3, "b": 5}, "signo_invertido"),
    ],
    "g6_t12_frac_equiv": [
        _ex(1, "Básico", "Si 3/4 = x/12, ¿qué valor tiene el numerador x?", 9, "", "Como 4 × 3 = 12, multiplica también 3 × 3.", "3/4 = (3 × 3)/(4 × 3) = 9/12, así que x = 9.", {"num": 3, "den": 4}),
        _ex(2, "Básico", "Al simplificar 12/18 hasta su forma irreducible, ¿cuál es el numerador?", 2, "", "Divide numerador y denominador entre 6.", "12 ÷ 6 = 2 y 18 ÷ 6 = 3, obteniendo 2/3.", {"num": 2, "den": 3}),
        _ex(3, "Intermedio", "Convierte el número mixto 2 3/5 a fracción impropia. ¿Cuál es el numerador?", 13, "", "Multiplica 2 × 5 y suma 3.", "(2 × 5) + 3 = 10 + 3 = 13 (13/5).", {"num": 3, "den": 5}),
        _ex(4, "Intermedio", "¿Cuántos octavos equivalen a 3/2?", 12, "octavos", "Amplifica 3/2 multiplicando por 4 arriba y abajo.", "3/2 = (3 × 4)/(2 × 4) = 12/8.", {"num": 6, "den": 8}),
        _ex(5, "Aplicación", "De una barra dividida en 10 partes iguales se comen 4. ¿Qué porcentaje representa?", 40, "%", "Amplifica 4/10 a denominador 100.", "4/10 = 40/100 = 40%.", {"num": 2, "den": 5}, "falta_multiplicar_100"),
    ],
    "g6_t13_frac_recta": [
        _ex(1, "Básico", "¿A qué número decimal equivale la fracción 3/4?", 0.75, "", "Divide 3 entre 4.", "3 ÷ 4 = 0.75.", {"num": 3, "den": 4}),
        _ex(2, "Básico", "¿A qué número decimal equivale 7/2?", 3.5, "", "7 medios son 3 unidades y media.", "7 ÷ 2 = 3.5.", {"num": 1, "den": 2}),
        _ex(3, "Intermedio", "¿Qué número decimal está exactamente en la mitad entre 1.2 y 1.8?", 1.5, "", "Suma 1.2 + 1.8 y divide entre 2.", "(1.2 + 1.8) ÷ 2 = 3.0 ÷ 2 = 1.5.", {"num": 3, "den": 6}),
        _ex(4, "Intermedio", "Expresa 9/5 como número decimal.", 1.8, "", "Amplifica a décimos multiplicando por 2.", "9/5 = 18/10 = 1.8.", {"num": 4, "den": 5}),
        _ex(5, "Aplicación", "Una cinta mide 2.25 m. ¿Cuántos cuartos de metro mide en total?", 9, "cuartos", "2 unidades son 8 cuartos más 1 cuarto.", "2.25 = 2 + 1/4 = 8/4 + 1/4 = 9/4.", {"num": 1, "den": 4}),
    ],
    "g6_t14_frac_oper": [
        _ex(1, "Básico", "Calcula 3/5 de 40.", 24, "", "Divide 40 ÷ 5 y multiplica por 3.", "40 ÷ 5 = 8; 8 × 3 = 24.", {"num": 3, "den": 5}),
        _ex(2, "Básico", "¿Cuánto es 2/7 + 3/7? Escribe solo el numerador resultante.", 5, "", "Suma los numeradores manteniendo el denominador 7.", "2/7 + 3/7 = (2 + 3)/7 = 5/7.", {"num": 5, "den": 7}),
        _ex(3, "Intermedio", "Calcula 1/2 + 1/4 en forma decimal.", 0.75, "", "Convierte 1/2 en 2/4 y suma 1/4.", "2/4 + 1/4 = 3/4 = 0.75.", {"num": 3, "den": 4}),
        _ex(4, "Intermedio", "De un tanque de 60 litros se consumen 2/3. ¿Cuántos litros quedan?", 20, "L", "Calcula los 2/3 consumidos y réstalos de 60.", "2/3 de 60 = 40 L; quedan 60 − 40 = 20 L.", {"num": 2, "den": 3}),
        _ex(5, "Aplicación", "Un libro tiene 120 páginas. Si leíste 3/8, ¿cuántas páginas leíste?", 45, "págs", "Divide 120 ÷ 8 y multiplica por 3.", "120 ÷ 8 = 15; 15 × 3 = 45 páginas.", {"num": 3, "den": 8}),
    ],
    "g6_t15_decimales": [
        _ex(1, "Básico", "Calcula 3.45 + 2.35.", 5.8, "", "Alinea los puntos decimales y suma.", "3.45 + 2.35 = 5.80 = 5.8.", {"a": 3, "b": 6}),
        _ex(2, "Básico", "Calcula 10 − 4.25.", 5.75, "", "Escribe 10.00 − 4.25.", "10.00 − 4.25 = 5.75.", {"a": 4, "b": 6}),
        _ex(3, "Intermedio", "Un cuaderno cuesta $4.50. ¿Cuánto cuestan 4 cuadernos?", 18, "$", "Multiplica 4.5 × 4.", "4.5 × 4 = 18.", {"a": 0, "b": 5}),
        _ex(4, "Intermedio", "Calcula 0.35 × 100.", 35, "", "Desplaza el punto dos lugares a la derecha.", "0.35 × 100 = 35.", {"a": 0, "b": 4}),
        _ex(5, "Aplicación", "Una cuerda de 8.4 m se corta en 3 trozos iguales. ¿Cuánto mide cada trozo?", 2.8, "m", "Divide 8.4 ÷ 3.", "8.4 ÷ 3 = 2.8 m.", {"a": 0, "b": 3}),
    ],
    "g6_t16_porcentajes": [
        _ex(1, "Básico", "Calcula el 25% de 80.", 20, "", "El 25% equivale a dividir entre 4.", "80 ÷ 4 = 20.", {"k": 2, "x": 4}, "falta_multiplicar_100"),
        _ex(2, "Básico", "En un salón de 30 estudiantes, 18 son niñas. ¿Qué porcentaje representan?", 60, "%", "Divide 18 ÷ 30 y multiplica por 100.", "18/30 = 3/5 = 0.60 = 60%.", {"k": 3, "x": 5}, "falta_multiplicar_100"),
        _ex(3, "Intermedio", "Una camiseta de $40 tiene un descuento del 20%. ¿Cuánto pagas al final?", 32, "$", "Halla el 20% de 40 y réstalo de 40.", "20% de 40 = 8; 40 − 8 = $32.", {"k": 4, "x": 8}),
        _ex(4, "Intermedio", "Si 12 de cada 50 encuestados prefieren lectura, ¿a qué porcentaje corresponde?", 24, "%", "Multiplica por 2 para llevar a base 100.", "12/50 = 24/100 = 24%.", {"k": 2, "x": 6}, "falta_multiplicar_100"),
        _ex(5, "Aplicación", "Un artículo cuesta $50 más 10% de impuesto. ¿Cuál es el precio total?", 55, "$", "Calcula el 10% de 50 y súmalo.", "10% de 50 = 5; 50 + 5 = $55.", {"k": 5, "x": 5}),
    ],
    "g6_t17_prop_directa": [
        _ex(1, "Básico", "Si 1 cuaderno cuesta $3.5, ¿cuánto cuestan 4 cuadernos?", 14, "$", "Multiplica 3.5 × 4.", "3.5 × 4 = $14.", {"k": 4, "x": 4}),
        _ex(2, "Básico", "En la relación y = 5x, si x = 6, ¿qué valor toma y?", 30, "", "Sustituye x = 6 en 5x.", "y = 5 × 6 = 30.", {"k": 5, "x": 6}),
        _ex(3, "Intermedio", "Un auto recorre 180 km en 3 horas a velocidad constante. ¿Cuántos km recorre en 5 horas?", 300, "km", "Halla primero los km en 1 hora.", "180 ÷ 3 = 60 km/h; 60 × 5 = 300 km.", {"k": 6, "x": 5}),
        _ex(4, "Intermedio", "Para 2 tortas se usan 6 huevos. ¿Cuántos huevos se necesitan para 7 tortas?", 21, "huevos", "Cada torta usa 6 ÷ 2 = 3 huevos.", "3 × 7 = 21 huevos.", {"k": 3, "x": 7}),
        _ex(5, "Aplicación", "Si 4 metros de tela cuestan $28, ¿cuánto cuestan 9 metros?", 63, "$", "1 metro cuesta $28 ÷ 4 = $7.", "7 × 9 = $63.", {"k": 7, "x": 8}),
    ],
    "g6_t18_prop_inversa": [
        _ex(1, "Básico", "Si 2 pintores tardan 6 horas en pintar un muro, ¿cuántas horas tardarán 4 pintores?", 3, "h", "Producto constante: 2 × 6 = 12.", "12 ÷ 4 = 3 horas.", {"k": 3, "x": 4}),
        _ex(2, "Básico", "Una caja de 24 galletas se reparte entre 6 niños. ¿Cuántas recibe cada uno?", 4, "galletas", "Divide 24 ÷ 6.", "24 ÷ 6 = 4 galletas.", {"k": 4, "x": 6}),
        _ex(3, "Intermedio", "Un viaje dura 4 horas a 60 km/h. ¿Cuántas horas dura a 80 km/h?", 3, "h", "Distancia total = 4 × 60 = 240 km.", "240 ÷ 80 = 3 horas.", {"k": 3, "x": 8}),
        _ex(4, "Intermedio", "Se reparten $50 en partes proporcionales a 2 y 3. ¿Cuánto recibe la parte mayor?", 30, "$", "Total de partes = 2 + 3 = 5.", "Cada parte = $10; parte mayor = 3 × 10 = $30.", {"k": 6, "x": 5}),
        _ex(5, "Aplicación", "3 llaves llenan un tanque en 8 horas. ¿En cuántas horas lo llenan 6 llaves iguales?", 4, "h", "Al duplicar las llaves el tiempo se reduce a la mitad.", "(3 × 8) ÷ 6 = 24 ÷ 6 = 4 horas.", {"k": 4, "x": 6}),
    ],
    "g6_t19_angulos": [
        _ex(1, "Básico", "¿Cuánto mide el ángulo complementario de un ángulo de 35°?", 55, "°", "Los ángulos complementarios suman 90°.", "90° − 35° = 55°.", {"n": 4, "lado": 5}),
        _ex(2, "Básico", "¿Cuánto mide el ángulo suplementario de un ángulo de 115°?", 65, "°", "Los ángulos suplementarios suman 180°.", "180° − 115° = 65°.", {"n": 6, "lado": 5}),
        _ex(3, "Intermedio", "Si dos ángulos complementarios son iguales, ¿cuánto mide cada uno?", 45, "°", "Divide 90° entre 2.", "90° ÷ 2 = 45°.", {"n": 4, "lado": 4}),
        _ex(4, "Intermedio", "Un reloj marca las 3:00 en punto. ¿Qué ángulo forman sus manecillas?", 90, "°", "Un cuarto de vuelta equivale a 90°.", "360° ÷ 4 = 90°.", {"n": 4, "lado": 6}),
        _ex(5, "Aplicación", "Un ángulo mide el doble de su complemento. ¿Cuánto mide el ángulo mayor?", 60, "°", "Busca dos ángulos que sumen 90° y uno sea el doble.", "60° + 30° = 90° y 60° = 2 × 30°.", {"n": 3, "lado": 6}),
    ],
    "g6_t20_paralelas": [
        _ex(1, "Básico", "Dos rectas se cruzan formando un ángulo de 72°. ¿Cuánto mide su opuesto por el vértice?", 72, "°", "Los opuestos por el vértice son iguales.", "Mide exactamente 72°.", {"n": 5, "lado": 5}),
        _ex(2, "Básico", "En el cruce de dos rectas, un ángulo mide 130°. ¿Cuánto mide el ángulo vecino sobre la misma recta?", 50, "°", "Dos ángulos sobre una recta suman 180°.", "180° − 130° = 50°.", {"n": 6, "lado": 5}),
        _ex(3, "Intermedio", "Dos paralelas son cortadas por una secante con ángulo agudo de 48°. ¿Cuánto mide su alterno interno?", 48, "°", "Los alternos internos entre paralelas son iguales.", "Mide 48°.", {"n": 4, "lado": 5}),
        _ex(4, "Intermedio", "Entre dos paralelas, un ángulo mide 110°. ¿Cuánto mide el ángulo interior del mismo lado?", 70, "°", "Los colaterales internos suman 180°.", "180° − 110° = 70°.", {"n": 6, "lado": 4}),
        _ex(5, "Aplicación", "Una escalera apoya contra la pared formando 68° con el suelo. ¿Qué ángulo suplementario queda por fuera?", 112, "°", "Resta 68° de 180°.", "180° − 68° = 112°.", {"n": 3, "lado": 5}),
    ],
    "g6_t21_tri_altura": [
        _ex(1, "Básico", "¿Qué ángulo forma siempre la altura de un triángulo con respecto a su base?", 90, "°", "Toda altura es perpendicular a la base.", "Forma un ángulo recto de 90°.", {"base": 8, "altura": 5, "desplazamiento": 4}),
        _ex(2, "Básico", "¿Cuántas alturas diferentes se pueden trazar en cualquier triángulo?", 3, "alturas", "Hay una altura por cada vértice.", "Tiene 3 vértices, por tanto 3 alturas.", {"base": 8, "altura": 5, "desplazamiento": 3}),
        _ex(3, "Intermedio", "En un triángulo rectángulo de catetos 6 cm y 8 cm, si la base es 8 cm, ¿cuánto mide esa altura?", 6, "cm", "Los catetos son perpendiculares entre sí.", "La altura correspondiente a la base 8 cm es el otro cateto: 6 cm.", {"base": 8, "altura": 6, "desplazamiento": 0}),
        _ex(4, "Intermedio", "Un triángulo tiene base 10 cm y altura exterior de 4 cm. ¿Cuál es su área?", 20, "cm²", "Aplica (base × altura) ÷ 2.", "(10 × 4) ÷ 2 = 40 ÷ 2 = 20 cm².", {"base": 5, "altura": 4, "desplazamiento": 7}, "olvido_dividir_entre_2"),
        _ex(5, "Aplicación", "Si duplicas la altura de un triángulo manteniendo su base fija de 6 cm (de 3 cm a 6 cm), ¿cuál es la nueva área?", 18, "cm²", "(6 × 6) ÷ 2.", "(6 × 6) ÷ 2 = 18 cm².", {"base": 6, "altura": 6, "desplazamiento": 3}, "olvido_dividir_entre_2"),
    ],
    "g6_t22_tri_clasif": [
        _ex(1, "Básico", "En un triángulo dos ángulos miden 50° y 60°. ¿Cuánto mide el tercer ángulo?", 70, "°", "Resta 50° + 60° de 180°.", "180° − (50° + 60°) = 70°.", {"base": 6, "altura": 5, "desplazamiento": 2}),
        _ex(2, "Básico", "¿Cuánto mide cada ángulo interior de un triángulo equilátero?", 60, "°", "Divide 180° entre 3.", "180° ÷ 3 = 60°.", {"base": 6, "altura": 5, "desplazamiento": 3}),
        _ex(3, "Intermedio", "En un triángulo rectángulo, uno de sus ángulos agudos mide 32°. ¿Cuánto mide el otro agudo?", 58, "°", "Los dos agudos suman 90°.", "180° − 90° − 32° = 58°.", {"base": 8, "altura": 5, "desplazamiento": 0}),
        _ex(4, "Intermedio", "Un triángulo isósceles tiene su ángulo desigual de 40°. ¿Cuánto mide cada uno de los otros dos?", 70, "°", "Resta 40° de 180° y divide entre 2.", "(180° − 40°) ÷ 2 = 140° ÷ 2 = 70°.", {"base": 5, "altura": 7, "desplazamiento": 2}),
        _ex(5, "Aplicación", "El perímetro de un triángulo equilátero es 27 cm. ¿Cuánto mide cada lado?", 9, "cm", "Divide 27 entre 3.", "27 ÷ 3 = 9 cm.", {"base": 7, "altura": 6, "desplazamiento": 3}),
    ],
    "g6_t23_tri_cierre": [
        _ex(1, "Básico", "Si dos lados de un triángulo miden 4 cm y 7 cm, ¿cuál es el mayor valor entero para el tercer lado?", 10, "cm", "Debe ser menor que 4 + 7 = 11.", "Como x < 11, el mayor entero es 10 cm.", {"base": 7, "altura": 4, "desplazamiento": 3}),
        _ex(2, "Básico", "Con segmentos de 5 cm y 9 cm, ¿cuál es el menor valor entero posible para el tercer lado?", 5, "cm", "Debe cumplirse 5 + x > 9.", "x > 4, así que el menor entero es 5 cm.", {"base": 8, "altura": 4, "desplazamiento": 4}),
        _ex(3, "Intermedio", "Un triángulo isósceles tiene lados iguales de 6 cm. ¿Cuál es el máximo entero para su base?", 11, "cm", "La base debe ser menor que 6 + 6 = 12.", "El mayor entero menor que 12 es 11 cm.", {"base": 8, "altura": 4, "desplazamiento": 4}),
        _ex(4, "Intermedio", "Tienes varillas de 3 cm y 8 cm. ¿Cuánto mide como mínimo entero la tercera varilla para cerrar?", 6, "cm", "3 + x > 8 → x > 5.", "El menor entero mayor que 5 es 6 cm.", {"base": 8, "altura": 3, "desplazamiento": 2}),
        _ex(5, "Aplicación", "Si un triángulo tiene lados 5 cm, 7 cm y 9 cm, ¿cuál es su perímetro?", 21, "cm", "Como 5 + 7 > 9 sí cierra; suma los 3 lados.", "5 + 7 + 9 = 21 cm.", {"base": 7, "altura": 5, "desplazamiento": 3}),
    ],
    "g6_t24_poligonos": [
        _ex(1, "Básico", "¿Cuánto suman los ángulos interiores de un pentágono (5 lados)?", 540, "°", "Aplica (n − 2) × 180° con n = 5.", "(5 − 2) × 180° = 3 × 180° = 540°.", {"n": 5, "lado": 5}),
        _ex(2, "Básico", "¿Cuánto mide cada ángulo interior de un hexágono regular (6 lados)?", 120, "°", "Divide 720° entre 6.", "[(6 − 2) × 180°] ÷ 6 = 720° ÷ 6 = 120°.", {"n": 6, "lado": 5}),
        _ex(3, "Intermedio", "Un octágono regular tiene lados de 4.5 cm. ¿Cuál es su perímetro?", 36, "cm", "Multiplica 8 × 4.5.", "8 × 4.5 = 36 cm.", {"n": 8, "lado": 4}),
        _ex(4, "Intermedio", "¿Cuántas diagonales se pueden trazar desde un solo vértice de un heptágono (7 lados)?", 4, "diagonales", "Desde un vértice salen (n − 3) diagonales.", "7 − 3 = 4 diagonales.", {"n": 7, "lado": 5}),
        _ex(5, "Aplicación", "Si el perímetro de un decágono regular (10 lados) es 65 cm, ¿cuánto mide cada lado?", 6.5, "cm", "Divide 65 entre 10.", "65 ÷ 10 = 6.5 cm.", {"n": 8, "lado": 6}),
    ],
    "g6_t25_cartesiano": [
        _ex(1, "Básico", "En el punto P(5, −2), ¿cuál es el valor de la coordenada x (abscisa)?", 5, "", "La primera coordenada pertenece al eje X.", "En P(5, −2), x = 5.", {"a": -2, "b": 5}),
        _ex(2, "Básico", "En el punto Q(−4, 7), ¿cuál es el valor de la coordenada y (ordenada)?", 7, "", "La segunda coordenada pertenece al eje Y.", "En Q(−4, 7), y = 7.", {"a": -4, "b": 7}),
        _ex(3, "Intermedio", "¿Cuál es la distancia horizontal entre los puntos A(−3, 4) y B(5, 4)?", 8, "u", "Mide la distancia desde −3 hasta 5.", "|5 − (−3)| = 8 unidades.", {"a": -3, "b": 5}),
        _ex(4, "Intermedio", "¿Cuál es la distancia vertical entre C(2, −4) y D(2, 3)?", 7, "u", "Mide de −4 hasta 3.", "|3 − (−4)| = 7 unidades.", {"a": -4, "b": 3}),
        _ex(5, "Aplicación", "Si partes de (1, 2), avanzas 4 unidades a la derecha y subes 3, ¿cuál es la nueva coordenada x?", 5, "", "Suma 1 + 4.", "(1 + 4, 2 + 3) = (5, 5), por tanto x = 5.", {"a": 1, "b": 5}),
    ],
    "g6_t26_traslacion": [
        _ex(1, "Básico", "Si el punto (2, 3) se traslada 5 unidades a la derecha, ¿cuál es su nueva coordenada x?", 7, "", "Suma 5 a la coordenada x.", "2 + 5 = 7.", {"base": 7, "altura": 3}),
        _ex(2, "Básico", "Al reflejar el punto (4, 6) respecto al eje Y, ¿cuál es su nueva coordenada x?", -4, "", "La reflexión sobre el eje Y invierte el signo de x.", "(4, 6) → (−4, 6), x = −4.", {"base": 4, "altura": 6}),
        _ex(3, "Intermedio", "Al reflejar el punto (3, −5) respecto al eje X, ¿cuál es su nueva coordenada y?", 5, "", "La reflexión sobre el eje X invierte el signo de y.", "(3, −5) → (3, 5), y = 5.", {"base": 5, "altura": 3}),
        _ex(4, "Intermedio", "Un triángulo de área 14 cm² se traslada 6 unidades. ¿Cuál es el área de la figura trasladada?", 14, "cm²", "Las traslaciones conservan forma y tamaño.", "Al ser una isometría, el área sigue siendo 14 cm².", {"base": 7, "altura": 4}),
        _ex(5, "Aplicación", "Un vértice en (−2, 4) se traslada (+6, −3). ¿Cuál es la suma x + y del punto final?", 5, "", "Halla primero el punto (−2 + 6, 4 − 3).", "Punto final (4, 1); 4 + 1 = 5.", {"base": 6, "altura": 4}),
    ],
    "g6_t27_homotecia": [
        _ex(1, "Básico", "Un cuadrado de lado 3 cm se amplía con factor k = 2. ¿Cuánto mide el nuevo lado?", 6, "cm", "Multiplica 3 × 2.", "3 × 2 = 6 cm.", {"k": 2, "x": 3}),
        _ex(2, "Básico", "Un rectángulo de área 10 cm² se amplía con factor k = 2. ¿Cuál es la nueva área?", 40, "cm²", "El área se multiplica por k² = 4.", "10 × 2² = 10 × 4 = 40 cm².", {"k": 2, "x": 5}, "escala_lineal_en_area"),
        _ex(3, "Intermedio", "Un triángulo de perímetro 15 cm se amplía con factor k = 3. ¿Cuál es el nuevo perímetro?", 45, "cm", "El perímetro crece linealmente por k.", "15 × 3 = 45 cm.", {"k": 3, "x": 5}),
        _ex(4, "Intermedio", "Al rotar 180° alrededor del origen el punto (4, −2), ¿cuál es su nueva coordenada x?", -4, "", "Un giro de 180° cambia ambos signos.", "(4, −2) → (−4, 2), x = −4.", {"k": 1, "x": 4}),
        _ex(5, "Aplicación", "Una foto de área 12 cm² se amplía al triple (k = 3). ¿Cuál es el área ampliada?", 108, "cm²", "Multiplica 12 × 3² = 12 × 9.", "12 × 9 = 108 cm².", {"k": 3, "x": 4}, "escala_lineal_en_area"),
    ],
    "g6_t28_compuestas": [
        _ex(1, "Básico", "A un rectángulo de 10 cm × 6 cm se le recorta un cuadrado de 2 cm × 2 cm. ¿Qué área queda?", 56, "cm²", "Resta el área recortada del rectángulo total.", "(10 × 6) − (2 × 2) = 60 − 4 = 56 cm².", {"base": 8, "altura": 6}),
        _ex(2, "Básico", "Una figura une un cuadrado de lado 4 cm y un rectángulo de 6 cm × 3 cm. ¿Cuál es su área total?", 34, "cm²", "Suma ambas áreas parciales.", "(4 × 4) + (6 × 3) = 16 + 18 = 34 cm².", {"base": 6, "altura": 4}),
        _ex(3, "Intermedio", "A un rectángulo de 10 cm × 6 cm se le recorta un triángulo de base 4 cm y altura 3 cm. ¿Qué área queda?", 54, "cm²", "Resta (4 × 3) ÷ 2 = 6 de 60.", "60 − 6 = 54 cm².", {"base": 8, "altura": 6}),
        _ex(4, "Intermedio", "Una casa dibujada tiene base rectangular de 8 m × 5 m y techo triangular de base 8 m y altura 3 m. ¿Área total?", 52, "m²", "Suma el rectángulo (40) más el triángulo (12).", "40 + (8 × 3 ÷ 2) = 40 + 12 = 52 m².", {"base": 8, "altura": 5}),
        _ex(5, "Aplicación", "Un patio cuadrado de 9 m de lado tiene en el centro una jardinera de 3 m × 2 m. ¿Cuánta área libre queda?", 75, "m²", "Resta 6 m² de 81 m².", "(9 × 9) − (3 × 2) = 81 − 6 = 75 m².", {"base": 8, "altura": 8}),
    ],
    "g6_t29_rampas": [
        _ex(1, "Básico", "Una rampa sube 0.4 m en un recorrido horizontal de 5 m. ¿Cuál es su pendiente en %?", 8, "%", "Divide 0.4 ÷ 5 y multiplica por 100.", "(0.4 ÷ 5) × 100 = 0.08 × 100 = 8%.", {"base": 5, "altura": 2, "desplazamiento": 0}, "falta_multiplicar_100"),
        _ex(2, "Básico", "Si un escalón mide 0.3 m de alto y se construye una rampa de 3 m de largo, ¿qué pendiente tiene?", 10, "%", "(0.3 ÷ 3) × 100.", "(0.3 ÷ 3) × 100 = 10%.", {"base": 6, "altura": 2, "desplazamiento": 0}, "falta_multiplicar_100"),
        _ex(3, "Intermedio", "Para salvar una altura de 0.8 m con pendiente exacta del 8%, ¿qué largo horizontal se requiere?", 10, "m", "Divide 0.8 ÷ 0.08.", "0.8 ÷ 0.08 = 10 m.", {"base": 8, "altura": 2, "desplazamiento": 0}),
        _ex(4, "Intermedio", "Una rampa tiene 12 m de largo horizontal y pendiente del 5%. ¿Qué altura sube?", 0.6, "m", "Multiplica 12 × 0.05.", "12 × 0.05 = 0.6 m.", {"base": 8, "altura": 3, "desplazamiento": 0}),
        _ex(5, "Aplicación", "Para subir un desnivel de 0.64 m cumpliendo el límite máximo del 8%, ¿cuántos metros de largo necesita la rampa?", 8, "m", "Divide 0.64 ÷ 0.08.", "0.64 ÷ 0.08 = 8 m.", {"base": 8, "altura": 2, "desplazamiento": 0}),
    ],
    "g6_t30_patrones": [
        _ex(1, "Básico", "En la secuencia 6, 12, 18, 24..., ¿qué número ocupa la posición 7?", 42, "", "Multiplica 6 × 7.", "6 × 7 = 42.", {"k": 6, "x": 7}),
        _ex(2, "Básico", "¿Qué número sigue en la secuencia 3, 7, 11, 15, ...?", 19, "", "Cada término suma 4.", "15 + 4 = 19.", {"k": 4, "x": 4}),
        _ex(3, "Intermedio", "Para armar 1 cuadrado se usan 4 palillos, para 2 unidos 7, para 3 se usan 10. ¿Cuántos para 6 cuadrados?", 19, "palillos", "Aplica 3n + 1 con n = 6.", "3(6) + 1 = 18 + 1 = 19 palillos.", {"k": 3, "x": 6}),
        _ex(4, "Intermedio", "En la regla 2n + 5, ¿qué valor se obtiene cuando n = 8?", 21, "", "Sustituye n = 8.", "2(8) + 5 = 16 + 5 = 21.", {"k": 2, "x": 8}),
        _ex(5, "Aplicación", "Ahorras $5 el lunes y cada día ahorras $3 más que el anterior. ¿Cuánto ahorras el viernes (día 5)?", 17, "$", "5 + 4 × 3.", "5 + (4 × 3) = 5 + 12 = $17.", {"k": 3, "x": 5}),
    ],
}


def _build_qt_options(ans: float | int, seed: int) -> list:
    """Construye 4 opciones distintas (correcta + 3 distractores plausibles) para Quick Test."""
    rng = random.Random(seed)
    is_int = isinstance(ans, int) or float(ans).is_integer()
    base_val = int(round(ans)) if is_int else round(float(ans), 2)

    candidates = []
    if is_int:
        deltas = [-base_val * 2 if base_val != 0 else 4, 2, -3, 5, -2, 4, 10]
        for d in deltas:
            val = base_val + d
            if val != base_val and val not in candidates:
                candidates.append(val)
            if len(candidates) == 3:
                break
    else:
        for mult in (0.5, 1.5, 2.0, 0.25):
            val = round(base_val * mult, 2)
            if val != base_val and val not in candidates:
                candidates.append(val)
            if len(candidates) == 3:
                break
        while len(candidates) < 3:
            val = round(base_val + len(candidates) + 1.5, 2)
            if val != base_val and val not in candidates:
                candidates.append(val)

    opts = [base_val] + candidates[:3]
    rng.shuffle(opts)
    return opts


GRADE_6_QUICK_TEST: list[dict] = []

for _idx, _mod in enumerate(GRADE_6_MODULES, start=1):
    _mod_id = _mod["id"]
    _ex_pool = GRADE_6_EXERCISES.get(_mod_id, [])
    if not _ex_pool:
        continue
    _sample = _ex_pool[min(2, len(_ex_pool) - 1)]
    GRADE_6_QUICK_TEST.append(
        {
            "id": f"g6_qt_{_idx:02d}",
            "grade": 6,
            "mod_id": _mod_id,
            "module_id": _mod_id,
            "code": _mod.get("code", f"{_idx:02d}"),
            "dba": _mod.get("dba", "DBA Grado 6°"),
            "topic": _mod["title"],
            "title": _mod["title"],
            "prompt": _sample["prompt"],
            "question": _sample["prompt"],
            "answer": _sample["answer"],
            "options": _build_qt_options(_sample["answer"], seed=600 + _idx),
            "unit": _sample.get("unit", ""),
            "hint": _sample.get("hint", ""),
            "explanation": _sample.get("explanation", ""),
            "error_type": _sample.get("error_type", ""),
            "sim_type": _mod.get("sim_type", ""),
            "sim_params": dict(_sample.get("sim_params") or _mod.get("sim_params") or {}),
        }
    )


def _build_dynamic_grade_6_challenge(mod_id: str) -> dict:
    """Genera un reto numérico aleatorio con pista, explicación y sim_params <= 8."""
    if mod_id == "g6_prev_01":
        a = random.randint(2, 8)
        b = random.randint(2, 5)
        c = random.randint(3, 7)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula respetando la jerarquía: {a} + {b} × {c}.",
            "answer": a + b * c,
            "unit": "",
            "hint": f"Resuelve primero {b} × {c} = {b * c} y luego suma {a}.",
            "explanation": f"{a} + ({b} × {c}) = {a} + {b * c} = {a + b * c}.",
            "sim_params": {"a": 0, "b": a},
        }
    if mod_id == "g6_prev_02":
        pares = [(4, 6, 12), (3, 5, 15), (6, 8, 24), (2, 6, 6), (3, 4, 12)]
        x, y, mcm = random.choice(pares)
        return {
            "level": "Reto dinámico",
            "prompt": f"¿Cuál es el mínimo común múltiplo (MCM) de {x} y {y}?",
            "answer": mcm,
            "unit": "",
            "hint": f"Busca el menor número positivo divisible entre {x} y {y}.",
            "explanation": f"MCM({x}, {y}) = {mcm}.",
            "sim_params": {"k": x, "x": y},
        }
    if mod_id == "g6_prev_03":
        den = random.choice([4, 5, 6, 8])
        comidas = random.randint(1, den - 2)
        return {
            "level": "Reto dinámico",
            "prompt": f"Una torta se divide en {den} partes iguales y se reparten {comidas}. ¿Cuántas partes quedan?",
            "answer": den - comidas,
            "unit": "",
            "hint": f"Resta {den} − {comidas}.",
            "explanation": f"{den} − {comidas} = {den - comidas} partes.",
            "sim_params": {"num": den - comidas, "den": den},
        }
    if mod_id == "g6_prev_04":
        m = random.choice([2, 3, 4, 5, 6])
        return {
            "level": "Reto dinámico",
            "prompt": f"Convierte {m} metros a centímetros.",
            "answer": m * 100,
            "unit": "cm",
            "hint": "Multiplica por 100 (1 m = 100 cm).",
            "explanation": f"{m} × 100 = {m * 100} cm.",
            "sim_params": {"base": m, "altura": 4},
        }
    if mod_id == "g6_prev_05":
        f1 = random.randint(5, 8)
        f2 = random.randint(1, 4)
        return {
            "level": "Reto dinámico",
            "prompt": f"En una encuesta, Fútbol obtuvo {f1} votos y Natación {f2}. ¿Cuál es la diferencia?",
            "answer": f1 - f2,
            "unit": "",
            "hint": f"Resta {f1} − {f2}.",
            "explanation": f"{f1} − {f2} = {f1 - f2}.",
            "sim_params": {"a": f2, "b": f1},
        }
    if mod_id == "g6_p1_enteros":
        a = random.randint(-8, -2)
        b = random.randint(2, 8)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula ({a}) + (+{b}).",
            "answer": a + b,
            "unit": "",
            "hint": "Signos distintos: resta los valores absolutos y conserva el signo del mayor.",
            "explanation": f"({a}) + (+{b}) = {a + b}.",
            "sim_params": {"a": a, "b": b},
            "error_type": "signo_invertido",
        }
    if mod_id == "g6_p2_fracciones":
        den = random.choice([4, 5, 6, 8])
        num = random.randint(1, den - 1)
        mult = random.randint(4, 10)
        total = den * mult
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula {num}/{den} de {total}.",
            "answer": num * mult,
            "unit": "",
            "hint": f"Divide {total} ÷ {den} (= {mult}) y multiplica por {num}.",
            "explanation": f"({total} ÷ {den}) × {num} = {mult} × {num} = {num * mult}.",
            "sim_params": {"num": num, "den": den},
        }
    if mod_id == "g6_p3_proporcionalidad":
        k = random.randint(3, 8)
        x = random.randint(3, 8)
        return {
            "level": "Reto dinámico",
            "prompt": f"Si 1 cuaderno cuesta ${k}, ¿cuánto cuestan {x} cuadernos?",
            "answer": k * x,
            "unit": "$",
            "hint": f"Multiplica ${k} × {x}.",
            "explanation": f"{k} × {x} = ${k * x}.",
            "sim_params": {"k": k, "x": x},
        }
    if mod_id == "g6_tri_04":
        b = random.choice([4, 6, 8])
        h = random.randint(3, 8)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula el área de un triángulo de base {b} cm y altura {h} cm.",
            "answer": (b * h) // 2,
            "unit": "cm²",
            "hint": f"({b} × {h}) ÷ 2.",
            "explanation": f"({b} × {h}) ÷ 2 = {b * h} ÷ 2 = {(b * h) // 2} cm².",
            "sim_params": {"base": b, "altura": h, "desplazamiento": b // 2},
            "error_type": "olvido_dividir_entre_2",
        }
    if mod_id == "g6_cua_05":
        b = random.randint(5, 8)
        h = random.randint(3, 7)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula el área de un rectángulo de base {b} cm y altura {h} cm.",
            "answer": b * h,
            "unit": "cm²",
            "hint": f"Multiplica {b} × {h}.",
            "explanation": f"{b} × {h} = {b * h} cm².",
            "sim_params": {"base": b, "altura": h},
        }
    if mod_id == "g6_cir_06":
        r = random.randint(2, 8)
        perim = round(2 * 3.14 * r, 2)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula la longitud de una circunferencia de radio {r} cm (usa π = 3.14).",
            "answer": perim,
            "unit": "cm",
            "hint": f"L = 2 × 3.14 × {r}.",
            "explanation": f"2 × 3.14 × {r} = {perim} cm.",
            "sim_params": {"n": 8, "lado": r},
            "error_type": "confusion_radio_diametro",
        }
    if mod_id == "g6_pri_07":
        l = random.randint(4, 8)
        w = random.randint(3, 6)
        h = random.randint(2, 7)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula el volumen de un prisma rectangular de {l} cm × {w} cm × {h} cm.",
            "answer": l * w * h,
            "unit": "cm³",
            "hint": f"{l} × {w} × {h}.",
            "explanation": f"{l} × {w} × {h} = {l * w * h} cm³.",
            "sim_params": {"base": l, "altura": w},
        }
    if mod_id == "g6_ecu_08":
        a = random.randint(2, 5)
        x = random.randint(2, 8)
        b = random.randint(1, 8)
        c = a * x + b
        return {
            "level": "Reto dinámico",
            "prompt": f"Resuelve la ecuación de la balanza: {a}x + {b} = {c}.",
            "answer": x,
            "unit": "",
            "hint": f"({c} − {b}) ÷ {a}.",
            "explanation": f"({c} − {b}) ÷ {a} = {x}.",
            "sim_params": {"k": a, "x": x},
        }
    if mod_id == "g6_est_09":
        base_v = random.randint(4, 6)
        vals = [base_v - 2, base_v, base_v, base_v + 2]
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula la media aritmética de los datos: {vals[0]}, {vals[1]}, {vals[2]}, {vals[3]}.",
            "answer": base_v,
            "unit": "",
            "hint": "Suma los 4 datos y divide entre 4.",
            "explanation": f"Suma = {sum(vals)}; {sum(vals)} ÷ 4 = {base_v}.",
            "sim_params": {"a": vals[0], "b": vals[3]},
        }
    if mod_id == "g6_t10_orden_abs":
        n = random.randint(3, 8)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula el valor absoluto |−{n}|.",
            "answer": n,
            "unit": "",
            "hint": "El valor absoluto mide la distancia al cero, siempre no negativa.",
            "explanation": f"|−{n}| = {n}.",
            "sim_params": {"a": -n, "b": 0},
            "error_type": "signo_invertido",
        }
    if mod_id == "g6_t11_mult_div_z":
        a = random.randint(3, 8)
        b = random.randint(2, 7)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula (−{a}) × (−{b}).",
            "answer": a * b,
            "unit": "",
            "hint": "El producto de dos números negativos es positivo.",
            "explanation": f"(−{a}) × (−{b}) = +{a * b}.",
            "sim_params": {"a": -a, "b": b},
            "error_type": "signo_invertido",
        }
    if mod_id == "g6_t12_frac_equiv":
        num = random.randint(2, 4)
        den = num + random.randint(1, 3)
        k = random.randint(2, 5)
        return {
            "level": "Reto dinámico",
            "prompt": f"Si {num}/{den} = x/{den * k}, ¿qué valor tiene el numerador x?",
            "answer": num * k,
            "unit": "",
            "hint": f"Multiplica {num} por el mismo factor {k}.",
            "explanation": f"{num} × {k} = {num * k}.",
            "sim_params": {"num": num, "den": den},
        }
    if mod_id == "g6_t13_frac_recta":
        den = random.choice([4, 5, 8])
        num = random.randint(1, den - 1)
        val = round(num / den, 3)
        return {
            "level": "Reto dinámico",
            "prompt": f"Expresa la fracción {num}/{den} como número decimal.",
            "answer": val,
            "unit": "",
            "hint": f"Divide {num} entre {den}.",
            "explanation": f"{num} ÷ {den} = {val}.",
            "sim_params": {"num": num, "den": den},
        }
    if mod_id == "g6_t14_frac_oper":
        den = random.choice([4, 5, 6, 8])
        num = random.randint(1, den - 1)
        mult = random.randint(4, 10)
        total = den * mult
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula {num}/{den} de {total}.",
            "answer": num * mult,
            "unit": "",
            "hint": f"Divide {total} ÷ {den} y multiplica por {num}.",
            "explanation": f"({total} ÷ {den}) × {num} = {mult} × {num} = {num * mult}.",
            "sim_params": {"num": num, "den": den},
        }
    if mod_id == "g6_t15_decimales":
        a = round(random.randint(12, 45) / 10, 1)
        b = round(random.randint(11, 35) / 10, 1)
        s = round(a + b, 1)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula {a} + {b}.",
            "answer": s,
            "unit": "",
            "hint": "Alinea los puntos decimales antes de sumar.",
            "explanation": f"{a} + {b} = {s}.",
            "sim_params": {"a": int(a), "b": int(s)},
        }
    if mod_id == "g6_t16_porcentajes":
        pct = random.choice([10, 20, 25, 50])
        base = random.choice([40, 60, 80, 120, 200])
        ans = int(base * pct / 100)
        return {
            "level": "Reto dinámico",
            "prompt": f"Calcula el {pct}% de {base}.",
            "answer": ans,
            "unit": "",
            "hint": f"Multiplica {base} × {pct} y divide entre 100.",
            "explanation": f"({base} × {pct}) ÷ 100 = {ans}.",
            "sim_params": {"k": 2, "x": 5},
            "error_type": "falta_multiplicar_100",
        }
    if mod_id == "g6_t17_prop_directa":
        k = random.randint(3, 8)
        x = random.randint(3, 8)
        return {
            "level": "Reto dinámico",
            "prompt": f"Si 1 artículo cuesta ${k}, ¿cuánto cuestan {x} artículos iguales?",
            "answer": k * x,
            "unit": "$",
            "hint": f"Multiplica ${k} × {x}.",
            "explanation": f"{k} × {x} = ${k * x}.",
            "sim_params": {"k": k, "x": x},
        }
    if mod_id == "g6_t18_prop_inversa":
        p1 = random.choice([2, 3, 4])
        h1 = random.choice([4, 6, 8])
        total = p1 * h1
        p2 = random.choice([d for d in [2, 3, 4, 6, 8] if total % d == 0 and d != p1])
        return {
            "level": "Reto dinámico",
            "prompt": f"Si {p1} trabajadores tardan {h1} horas, ¿cuántas horas tardarán {p2} trabajadores?",
            "answer": total // p2,
            "unit": "h",
            "hint": f"Producto constante: {p1} × {h1} = {total}.",
            "explanation": f"{total} ÷ {p2} = {total // p2} horas.",
            "sim_params": {"k": total // p2, "x": p2},
        }
    if mod_id == "g6_t19_angulos":
        ang = random.randint(15, 75)
        return {
            "level": "Reto dinámico",
            "prompt": f"¿Cuánto mide el ángulo complementario de {ang}°?",
            "answer": 90 - ang,
            "unit": "°",
            "hint": f"Resta 90° − {ang}°.",
            "explanation": f"90° − {ang}° = {90 - ang}°.",
            "sim_params": {"n": 4, "lado": 5},
        }
    if mod_id == "g6_t20_paralelas":
        ang = random.randint(35, 145)
        return {
            "level": "Reto dinámico",
            "prompt": f"Dos rectas se cruzan formando un ángulo de {ang}°. ¿Cuánto mide el ángulo adyacente sobre la misma recta?",
            "answer": 180 - ang,
            "unit": "°",
            "hint": f"Resta 180° − {ang}°.",
            "explanation": f"180° − {ang}° = {180 - ang}°.",
            "sim_params": {"n": 6, "lado": 5},
        }
    if mod_id == "g6_t21_tri_altura":
        b = random.choice([4, 6, 8])
        h = random.randint(3, 7)
        return {
            "level": "Reto dinámico",
            "prompt": f"Un triángulo tiene base {b} cm y altura exterior de {h} cm. ¿Cuál es su área?",
            "answer": (b * h) // 2,
            "unit": "cm²",
            "hint": f"({b} × {h}) ÷ 2.",
            "explanation": f"({b} × {h}) ÷ 2 = {(b * h) // 2} cm².",
            "sim_params": {"base": b, "altura": h, "desplazamiento": 8},
            "error_type": "olvido_dividir_entre_2",
        }
    if mod_id == "g6_t22_tri_clasif":
        a1 = random.randint(35, 75)
        a2 = random.randint(35, 75)
        a3 = 180 - a1 - a2
        return {
            "level": "Reto dinámico",
            "prompt": f"En un triángulo dos ángulos miden {a1}° y {a2}°. ¿Cuánto mide el tercer ángulo?",
            "answer": a3,
            "unit": "°",
            "hint": f"180° − ({a1}° + {a2}°).",
            "explanation": f"180° − {a1 + a2}° = {a3}°.",
            "sim_params": {"base": 6, "altura": 5, "desplazamiento": 3},
        }
    if mod_id == "g6_t23_tri_cierre":
        a = random.randint(3, 7)
        b = random.randint(4, 8)
        return {
            "level": "Reto dinámico",
            "prompt": f"Si dos lados de un triángulo miden {a} cm y {b} cm, ¿cuál es el mayor valor entero para el tercer lado?",
            "answer": a + b - 1,
            "unit": "cm",
            "hint": f"Debe ser menor que {a} + {b} = {a + b}.",
            "explanation": f"({a} + {b}) − 1 = {a + b - 1} cm.",
            "sim_params": {"base": b, "altura": a, "desplazamiento": 3},
        }
    if mod_id == "g6_t24_poligonos":
        n = random.choice([5, 6, 7, 8])
        suma = (n - 2) * 180
        return {
            "level": "Reto dinámico",
            "prompt": f"¿Cuánto suman los ángulos interiores de un polígono de {n} lados?",
            "answer": suma,
            "unit": "°",
            "hint": f"({n} − 2) × 180°.",
            "explanation": f"({n} − 2) × 180° = {n - 2} × 180° = {suma}°.",
            "sim_params": {"n": n, "lado": 5},
        }
    if mod_id == "g6_t25_cartesiano":
        x1 = random.randint(-6, -1)
        x2 = random.randint(2, 8)
        y = random.randint(-4, 5)
        return {
            "level": "Reto dinámico",
            "prompt": f"¿Cuál es la distancia horizontal entre A({x1}, {y}) y B({x2}, {y})?",
            "answer": x2 - x1,
            "unit": "u",
            "hint": f"Calcula |{x2} − ({x1})|.",
            "explanation": f"{x2} − ({x1}) = {x2 - x1} unidades.",
            "sim_params": {"a": x1, "b": x2},
        }
    if mod_id == "g6_t26_traslacion":
        x = random.randint(-4, 6)
        y = random.randint(-4, 6)
        dx = random.randint(2, 7)
        return {
            "level": "Reto dinámico",
            "prompt": f"Si el punto ({x}, {y}) se traslada {dx} unidades a la derecha, ¿cuál es su nueva coordenada x?",
            "answer": x + dx,
            "unit": "",
            "hint": f"Suma {x} + {dx}.",
            "explanation": f"{x} + {dx} = {x + dx}.",
            "sim_params": {"base": 6, "altura": 4},
        }
    if mod_id == "g6_t27_homotecia":
        area = random.randint(5, 15)
        k = random.choice([2, 3])
        return {
            "level": "Reto dinámico",
            "prompt": f"Un rectángulo de área {area} cm² se amplía con factor k = {k}. ¿Cuál es la nueva área?",
            "answer": area * (k ** 2),
            "unit": "cm²",
            "hint": f"Multiplica {area} × {k}².",
            "explanation": f"{area} × {k}² = {area} × {k ** 2} = {area * (k ** 2)} cm².",
            "sim_params": {"k": k, "x": 4},
            "error_type": "escala_lineal_en_area",
        }
    if mod_id == "g6_t28_compuestas":
        b = random.randint(6, 8)
        h = random.randint(5, 7)
        c = random.randint(2, 3)
        return {
            "level": "Reto dinámico",
            "prompt": f"A un rectángulo de {b} cm × {h} cm se le recorta un cuadrado de {c} cm × {c} cm. ¿Qué área queda?",
            "answer": (b * h) - (c * c),
            "unit": "cm²",
            "hint": f"({b} × {h}) − ({c} × {c}).",
            "explanation": f"{b * h} − {c * c} = {(b * h) - (c * c)} cm².",
            "sim_params": {"base": b, "altura": h},
        }
    if mod_id == "g6_t29_rampas":
        largo = random.choice([5.0, 6.0, 8.0])
        pct = random.choice([6, 7, 8])
        altura = round(largo * pct / 100.0, 2)
        return {
            "level": "Reto dinámico",
            "prompt": f"Una rampa sube {altura:g} m en un recorrido horizontal de {largo:g} m. ¿Cuál es su pendiente en %?",
            "answer": pct,
            "unit": "%",
            "hint": f"({altura:g} ÷ {largo:g}) × 100.",
            "explanation": f"({altura:g} ÷ {largo:g}) × 100 = {pct}%.",
            "sim_params": {"base": int(largo), "altura": 2, "desplazamiento": 0},
            "error_type": "falta_multiplicar_100",
        }

    paso = random.randint(3, 8)
    n = random.randint(4, 8)
    return {
        "level": "Reto dinámico",
        "prompt": f"En la secuencia {paso}, {paso * 2}, {paso * 3}, {paso * 4}..., ¿qué número ocupa la posición {n}?",
        "answer": paso * n,
        "unit": "",
        "hint": f"Multiplica {paso} × {n}.",
        "explanation": f"{paso} × {n} = {paso * n}.",
        "sim_params": {"k": paso, "x": n},
    }


def gen_grade_6_challenge(mod_id: str, ex_idx: int = 0, force_dynamic: bool | None = None) -> dict:
    """
    Compatible tanto con llamadas de 1 argumento gen_grade_6_challenge(mod_id)
    como de 3 argumentos gen_grade_6_challenge(mod_id, ex_idx, force_dynamic).
    """
    if force_dynamic is False:
        ex_list = GRADE_6_EXERCISES.get(mod_id, [])
        if ex_list:
            return dict(ex_list[ex_idx % len(ex_list)])
    return _build_dynamic_grade_6_challenge(mod_id)


def diagnose_grade_6_error(mod_id: str, user_val: float, expected: float, challenge: dict) -> tuple[str, str]:
    err_tag = challenge.get("error_type") or "revision_conceptual"
    hint = challenge.get("hint", "Revisa los datos en el simulador.")

    if expected != 0 and abs(user_val + expected) <= 0.05:
        return (
            f"Obtuviste la magnitud correcta, pero con el signo invertido ({user_val:g} en lugar de {expected:g}). {hint}",
            "signo_invertido",
        )
    if err_tag == "olvido_dividir_entre_2" and abs(user_val - expected * 2) <= 0.05:
        return (
            f"Calculaste el área del rectángulo completo ({user_val:g}). Recuerda dividir entre 2 para el triángulo. {hint}",
            "olvido_dividir_entre_2",
        )
    if err_tag == "escala_lineal_en_area" and expected > 0 and user_val < expected:
        return (
            f"Multiplicaste por el factor k en lugar de k². Al ampliar en 2D crecen largo y ancho. {hint}",
            "escala_lineal_en_area",
        )
    if err_tag == "falta_multiplicar_100" and abs(user_val * 100 - expected) <= 0.5:
        return (
            f"Hallaste la razón decimal ({user_val:g}), pero falta multiplicarla por 100 para expresarla en %. {hint}",
            "falta_multiplicar_100",
        )
    if err_tag == "confusion_radio_diametro":
        return (
            f"Verifica si el problema entrega el radio (r) o el diámetro (D = 2r). {hint}",
            "confusion_radio_diametro",
        )

    return (f"Revisa el procedimiento paso a paso: {hint}", err_tag)


GRADE_6_ROUTE: dict = {
    "grade": 6,
    "code": "6°",
    "route": "/grado_6",
    "label": "Grado 6°",
    "title": "Grado 6° · Pensamiento Numérico, Espacial y Métrico",
    "subtitle": "Conocimientos previos + 30 temas completos de 6° (DBA 1 a 11 · MEN Colombia).",
    "dba": "DBA 1 a 11 · MEN Colombia",
    "color": "#1E88E5",
    "icon": "looks_6",
    "modules": GRADE_6_MODULES,
    "exercises": GRADE_6_EXERCISES,
    "quick_test": GRADE_6_QUICK_TEST,
    "gen_challenge": gen_grade_6_challenge,
    "diagnose_error": diagnose_grade_6_error,
}

# Alias de compatibilidad completa con courses/__init__.py
GRADE_6_META = GRADE_6_ROUTE
GRADE_6_DIAGNOSE = diagnose_grade_6_error
GRADE_6_CHALLENGE = gen_grade_6_challenge
MODULES = GRADE_6_MODULES
EXERCISES = GRADE_6_EXERCISES
QUICK_TEST = GRADE_6_QUICK_TEST
ROUTE = GRADE_6_ROUTE
gen_challenge = gen_grade_6_challenge
diagnose_error = diagnose_grade_6_error