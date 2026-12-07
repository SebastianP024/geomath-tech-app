"""
============================================================================
GEOMATH TECH v6.0 — MARCO PEDAGÓGICO Y DERECHOS BÁSICOS DE APRENDIZAJE (DBA)
Fuentes oficiales:
1. Ministerio de Educación Nacional [MEN] & Universidad de Antioquia (2016).
   Derechos Básicos de Aprendizaje (DBA) — Matemáticas, Versión 2.
   Portal Colombia Aprende (colombiaaprende.edu.co).
2. Ministerio de Educación Nacional [MEN] (2006).
   Estándares Básicos de Competencias en Matemáticas (Documento N.° 3).
3. Ministerio de Educación Nacional [MEN] (1998).
   Lineamientos Curriculares de Matemáticas.
============================================================================
"""

PEDAGOGICAL_SOURCES = [
    {
        "title": "Derechos Básicos de Aprendizaje (DBA) — Matemáticas, V.2",
        "entity": "Ministerio de Educación Nacional (MEN) y Universidad de Antioquia",
        "year": "2016",
        "reference": "Portal Educativo Colombia Aprende · ISBN 978-958-691-925-8",
    },
    {
        "title": "Estándares Básicos de Competencias en Matemáticas",
        "entity": "Ministerio de Educación Nacional (MEN) — Documento N.° 3",
        "year": "2006",
        "reference": "Organización por los 5 Pensamientos Matemáticos (Numérico, Espacial, Métrico, Aleatorio y Variacional)",
    },
    {
        "title": "Lineamientos Curriculares de Matemáticas",
        "entity": "Ministerio de Educación Nacional (MEN)",
        "year": "1998",
        "reference": "Procesos generales: modelación, visualización, razonamiento y resolución de problemas",
    },
]

PEDAGOGICAL_PILLARS = [
    {
        "phase": "1. Visualización y exploración manipulativa",
        "detail": (
            "Siguiendo los Lineamientos Curriculares del MEN (1998), cada tema inicia con un simulador geométrico "
            "o numérico interactivo donde el estudiante modifica parámetros y observa en tiempo real qué invariantes "
            "se conservan antes de memorizar fórmulas."
        ),
    },
    {
        "phase": "2. Comprensión conceptual estructurada",
        "detail": (
            "La teoría se presenta en un bloque continuo y claro, articulando el lenguaje cotidiano con la notación "
            "matemática formal, ejemplos resueltos paso a paso y advertencias sobre errores frecuentes en el aula."
        ),
    },
    {
        "phase": "3. Práctica gradual por niveles",
        "detail": (
            "Cada módulo integra 10 ejercicios organizados desde el reconocimiento básico hasta problemas contextualizados, "
            "generando valores dinámicos para fomentar el razonamiento y evitar la copia mecánica."
        ),
    },
    {
        "phase": "4. Retroalimentación diagnóstica inmediata",
        "detail": (
            "Cuando el estudiante comete un error típico (por ejemplo, confundir área con perímetro o dividir entre 2 "
            "en lugar de 4), la aplicación identifica la causa conceptual y orienta su corrección."
        ),
    },
]

DBA_BY_GRADE = {
    "6°": [
        {
            "dba": "DBA 1 y DBA 2 · Pensamiento Numérico",
            "statement": "Interpreta los números enteros y racionales (en sus representaciones de fracción y decimal) con sus operaciones, en diferentes contextos, al resolver problemas de variación, repartos, particiones y estimaciones.",
            "modules": "Módulo 1 (Enteros y valor absoluto) · Módulo 2 (Fracciones, decimales y porcentajes)",
        },
        {
            "dba": "DBA 3 · Pensamiento Numérico y Variacional",
            "statement": "Reconoce y establece diferentes relaciones (orden y equivalencia) entre elementos de diversos dominios numéricos y los utiliza para argumentar procedimientos sencillos.",
            "modules": "Módulo 1 · Módulo 2 · Módulo 8 (Igualdades y ecuaciones aditivas)",
        },
        {
            "dba": "DBA 4 y DBA 5 · Pensamiento Métrico y Espacial",
            "statement": "Utiliza y explica diferentes estrategias (desarrollo de la forma o plantillas) e instrumentos (regla, compás o software) para la construcción de figuras planas y cuerpos, y propone procedimientos para calcular áreas y volúmenes.",
            "modules": "Módulo 3 (Ángulos y transportador) · Módulo 4 (Triángulos) · Módulo 5 (Área y perímetro 2D) · Módulo 6 (Círculo y π) · Módulo 7 (Volumen de prismas 3D)",
        },
        {
            "dba": "DBA 6 y DBA 7 · Pensamiento Espacial",
            "statement": "Representa y construye formas bidimensionales y tridimensionales con el apoyo en instrumentos de medida apropiados, y reconoce el plano cartesiano como un sistema bidimensional para ubicar puntos.",
            "modules": "Módulo 3 · Módulo 4 · Módulo 7",
        },
        {
            "dba": "DBA 8 y DBA 9 · Pensamiento Variacional",
            "statement": "Identifica y analiza propiedades de covariación directa e inversa entre variables, y opera sobre números desconocidos para encontrar las operaciones apropiadas al contexto.",
            "modules": "Módulo 8 (Introducción a ecuaciones y balanza algebraica)",
        },
        {
            "dba": "DBA 10, DBA 11 y DBA 12 · Pensamiento Aleatorio",
            "statement": "Interpreta información estadística presentada en diversas fuentes de información, la analiza y la usa para plantear y resolver preguntas, comparando características mediante medidas de tendencia central y probabilidad simple.",
            "modules": "Módulo 9 (Media, mediana, moda y rango) · Módulo 10 (Probabilidad simple y experimentos)",
        },
    ],
    "7°": [
        {
            "dba": "DBA 1 y DBA 2 · Pensamiento Numérico",
            "statement": "Comprende y resuelve problemas que involucran los números racionales con las operaciones (suma, resta, multiplicación, división, potenciación, radicación) en contextos escolares y extraescolares.",
            "modules": "Módulo 1 (Operaciones con enteros) · Módulo 2 (Racionales y recta numérica)",
        },
        {
            "dba": "DBA 3 · Pensamiento Variacional y Numérico",
            "statement": "Utiliza diferentes relaciones, operaciones y representaciones en los números racionales para argumentar y solucionar problemas en los que aparecen cantidades desconocidas.",
            "modules": "Módulo 7 (Proporcionalidad directa e inversa) · Módulo 8 (Porcentajes, descuentos e incrementos) · Módulo 9 (Ecuaciones lineales ax + b = c)",
        },
        {
            "dba": "DBA 4 · Pensamiento Métrico",
            "statement": "Utiliza escalas apropiadas para representar e interpretar planos, mapas y maquetas con diferentes unidades.",
            "modules": "Módulo 4 (Factor de escala y homotecia)",
        },
        {
            "dba": "DBA 5 · Pensamiento Espacial",
            "statement": "Observa objetos tridimensionales desde diferentes puntos de vista, los representa según su ubicación y los reconoce cuando se transforman mediante rotaciones, traslaciones y reflexiones.",
            "modules": "Módulo 3 (Plano cartesiano y transformaciones rígidas)",
        },
        {
            "dba": "DBA 6 · Pensamiento Métrico y Espacial",
            "statement": "Representa en el plano cartesiano la variación de magnitudes (áreas y perímetros) y con base en la variación explica el comportamiento de situaciones y fenómenos de la vida diaria.",
            "modules": "Módulo 5 (Áreas de figuras compuestas) · Módulo 6 (Polígonos regulares y apotema)",
        },
        {
            "dba": "DBA 7, DBA 8 y DBA 9 · Pensamiento Variacional y Aleatorio",
            "statement": "Plantea y resuelve ecuaciones, las describe verbalmente y representa situaciones de variación de manera numérica, simbólica o gráfica; usa el principio multiplicativo y frecuencia relativa para estimar probabilidades.",
            "modules": "Módulo 9 (Ecuaciones lineales) · Módulo 10 (Probabilidad experimental vs. teórica)",
        },
    ],
    "8°": [
        {
            "dba": "DBA 1, DBA 2 y DBA 3 · Pensamiento Numérico y Variacional",
            "statement": "Reconoce la existencia de los números irracionales, construye representaciones geométricas y reconoce los diferentes usos y significados de las operaciones (convencionales y no convencionales) y del signo igual en expresiones algebraicas.",
            "modules": "Números irracionales · Productos notables como áreas · Factorización",
        },
        {
            "dba": "DBA 4, DBA 5 y DBA 6 · Pensamiento Métrico y Espacial",
            "statement": "Describe atributos medibles de diferentes sólidos y explica relaciones entre ellos por medio del lenguaje algebraico; utiliza y explica diferentes estrategias para encontrar el volumen de objetos regulares e irregulares.",
            "modules": "Teorema de Pitágoras visual · Volumen y área superficial de cilindros y conos",
        },
        {
            "dba": "DBA 7, DBA 8 y DBA 9 · Pensamiento Espacial y Variacional",
            "statement": "Identifica regularidades y argumenta propiedades de figuras geométricas a partir de teoremas y las aplica en situaciones reales; propone relaciones o modelos funcionales entre variables.",
            "modules": "Semejanza de triángulos · Función lineal y pendiente",
        },
    ],
    "9°": [
        {
            "dba": "DBA 1, DBA 2 y DBA 3 · Pensamiento Numérico y Variacional",
            "statement": "Utiliza los números reales (sus operaciones, relaciones y propiedades) para resolver problemas con expresiones polinómicas y utiliza procesos inductivos y lenguaje simbólico o algebraico.",
            "modules": "Potenciación y radicales reales · Sistemas de ecuaciones lineales 2×2",
        },
        {
            "dba": "DBA 4, DBA 5 y DBA 6 · Pensamiento Métrico y Espacial",
            "statement": "Identifica y utiliza relaciones entre el volumen y la capacidad de algunos cuerpos redondos (cilindro, cono y esfera) con referencia a las situaciones escolares y extraescolares; aplica teoremas de Tales y Pitágoras.",
            "modules": "Teorema de Tales · Cuerpos redondos y capacidad",
        },
        {
            "dba": "DBA 7, DBA 8 y DBA 9 · Pensamiento Variacional",
            "statement": "Interpreta el espacio de manera analítica a partir de relaciones geométricas que se establecen en las trayectorias y desplazamientos; utiliza expresiones numéricas, algebraicas o gráficas para hacer descripciones de situaciones concretas.",
            "modules": "Función cuadrática y parábola · Progresiones aritméticas y geométricas",
        },
    ],
    "10°": [
        {
            "dba": "DBA 1, DBA 2 y DBA 3 · Pensamiento Numérico y Variacional",
            "statement": "Utiliza las propiedades de los números reales para justificar procedimientos y diferentes representaciones de subconjuntos de ellos; resuelve problemas que involucran el significado de medidas de magnitudes relacionales.",
            "modules": "Razones trigonométricas en triángulo rectángulo · Circunferencia unitaria",
        },
        {
            "dba": "DBA 4, DBA 5 y DBA 6 · Pensamiento Espacial y Variacional",
            "statement": "Comprende y utiliza funciones para modelar fenómenos periódicos y justifica las soluciones; explora y describe las propiedades de los lugares geométricos y de sus transformaciones a partir de diferentes representaciones.",
            "modules": "Gráficas de seno y coseno · Geometría analítica de la recta y circunferencia",
        },
        {
            "dba": "DBA 7, DBA 8 y DBA 9 · Pensamiento Aleatorio",
            "statement": "Selecciona muestras aleatorias en poblaciones grandes para inferir el comportamiento de las variables en estudio; comprende y explica el carácter relativo de las medidas de tendencias central y de dispersión.",
            "modules": "Desviación estándar y dispersión · Probabilidad condicional",
        },
    ],
    "11°": [
        {
            "dba": "DBA 1, DBA 2 y DBA 3 · Pensamiento Numérico y Variacional",
            "statement": "Utiliza las propiedades de los números (naturales, enteros, racionales y reales) y sus relaciones y operaciones para construir y comparar los distintos sistemas numéricos; justifica la validez de las propiedades de orden.",
            "modules": "Inecuaciones y dominio de funciones · Límites y continuidad",
        },
        {
            "dba": "DBA 4, DBA 5 y DBA 6 · Pensamiento Variacional y Métrico",
            "statement": "Interpreta la noción de derivada como razón de cambio y como valor de la pendiente de la tangente a una curva y desarrolla métodos para hallar las derivadas de algunas funciones básicas en contextos matemáticos y no matemáticos.",
            "modules": "Recta secante a tangente (Derivada) · Optimización geométrica · Área bajo la curva",
        },
        {
            "dba": "DBA 7, DBA 8 y DBA 9 · Pensamiento Aleatorio",
            "statement": "Usa propiedades y modelos funcionales para analizar situaciones y para establecer relaciones funcionales entre variables; plantea y resuelve situaciones problemáticas del contexto real usando probabilidad.",
            "modules": "Modelación de variación instantánea · Inferencia y combinatoria",
        },
    ],
}