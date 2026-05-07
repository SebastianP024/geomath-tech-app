"""
============================================================================
GEOMATH TECH v3.2 — PLATAFORMA INTERACTIVA DE APRENDIZAJE VISUAL Y MODELACIÓN
Autor y Desarrollador: Jhojan Sebastian Pasachoa
Marco Pedagógico: Estándares DBA MEN (Colombia) · Registros de Duval · 3 Fases
Arquitectura: Python 3 Nativo (Tkinter + Canvas 2D + Persistencia JSON Local)
============================================================================
"""

import json
import math
import os
import random
import tkinter as tk
from tkinter import messagebox, ttk

try:
    import winsound
except ImportError:
    winsound = None

# --------------------------------------------------------------------------
# 1. PALETA VISUAL Y CONFIGURACIÓN DE PERSISTENCIA LOCAL
# --------------------------------------------------------------------------
COLORS = {
    "bg_dark": "#0b1324",
    "bg_card": "#0f172a",
    "bg_panel": "#1e293b",
    "border": "#334155",
    "text_main": "#f8fafc",
    "text_sub": "#94a3b8",
    "accent_blue": "#38bdf8",
    "accent_primary": "#0284c7",
    "accent_green": "#10b981",
    "accent_green_bg": "#064e3b",
    "accent_amber": "#fbbf24",
    "accent_red": "#ef4444",
    "accent_purple": "#a855f7",
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(BASE_DIR, "geomath_progress.json")

# --------------------------------------------------------------------------
# 2. RUTAS CURRICULARES POR GRADO (6.° Y 7.° COMPLETOS CON 7 MÓDULOS)
# --------------------------------------------------------------------------
GRADE_ROUTES = {
    "6°": {
        "grade": "6°",
        "badge": "Pensamiento Numérico, Espacial y Métrico",
        "title": "Ruta 6.°: Proporcionalidad, Geometría Plana y Variación",
        "purpose": (
            "Domina la equivalencia entre razones, fracciones y porcentajes, "
            "analiza la invariancia de área y perímetro, e inicia la modelación "
            "con incógnitas y datos."
        ),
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
        "grade": "7°",
        "badge": "Pensamiento Variacional, Métrico y Aleatorio",
        "title": "Ruta 7.°: Proporcionalidad, Álgebra Lineal y Modelación",
        "purpose": (
            "Conecta la proporcionalidad directa e inversa con ecuaciones de primer "
            "grado, funciones lineales, variación dimensional y análisis estadístico."
        ),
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
        "grade": "8°",
        "badge": "Pensamiento Variacional y Geométrico",
        "title": "Ruta 8.°: Expresiones Algebraicas y Geometría Analítica",
        "purpose": "Modela fenómenos lineales mediante pendiente-intercepto y ecuaciones.",
        "module_ids": ["g8_lin_01", "g8_eq_02"],
    },
    "9°": {
        "grade": "9°",
        "badge": "Pensamiento Variacional y Sistemas",
        "title": "Ruta 9.°: Sistemas Lineales y Funciones",
        "purpose": "Resuelve intersecciones de rectas y dispersión estadística.",
        "module_ids": ["g9_sys_01", "g9_stat_02"],
    },
    "10°": {
        "grade": "10°",
        "badge": "Pensamiento Métrico y Variacional",
        "title": "Ruta 10.°: Razones Trigonométricas y Modelación",
        "purpose": "Analiza relaciones en triángulos rectángulos y ecuaciones de recta.",
        "module_ids": ["g10_trig_01", "g10_lin_02"],
    },
    "11°": {
        "grade": "11°",
        "badge": "Pensamiento Variacional y Aleatorio",
        "title": "Ruta 11.°: Optimización y Probabilidad",
        "purpose": "Optimiza áreas bajo perímetro fijo y modela frecuencia relativa.",
        "module_ids": ["g11_opt_01", "g11_prob_02"],
    },
}

# --------------------------------------------------------------------------
# 3. CATÁLOGO CURRICULAR COMPLETO (DBA MEN COLOMBIA)
# --------------------------------------------------------------------------
MODULES = [
    # ===================== GRADO 6.° (7 MÓDULOS) =====================
    {
        "id": "g6_prop_01",
        "grade": "6°",
        "dba": "DBA 1, 2 y 3 · Grado 6.°",
        "topic": "Razones y Porcentajes",
        "xp": 55,
        "title": "1. Razones, Proporciones y Porcentaje Visual",
        "sim_type": "proportion",
        "default_params": {"numerator": 3, "denominator": 4, "total": 80},
        "concept": (
            "Una razón compara dos magnitudes mediante división (a/b). Cuando dos razones "
            "son equivalentes forman una proporción, y si el denominador de referencia es 100, "
            "expresan un porcentaje."
        ),
        "duval": {
            "numeric": "3/4 = 0.75 = 75%",
            "geometric": "Cuadrícula de 100 unidades con 75 celdas sombreadas",
            "verbal": "Tres de cada cuatro partes equivalen al setenta y cinco por ciento",
        },
        "micro_check": {
            "question": "Si en un laboratorio de 40 estudiantes el 35% usa simuladores, ¿cuántos son?",
            "options": ["12 estudiantes", "14 estudiantes", "16 estudiantes", "18 estudiantes"],
            "correct": 1,
            "feedback": "35% de 40 = (35 / 100) × 40 = 0.35 × 40 = 14 estudiantes.",
        },
        "challenge_fn": lambda: _gen_g6_prop(),
    },
    {
        "id": "g6_frac_dec_02",
        "grade": "6°",
        "dba": "DBA 1, 2 y 3 · Grado 6.°",
        "topic": "Sistemas Numéricos",
        "xp": 55,
        "title": "2. Fracciones, Decimales y Densidad en la Recta",
        "sim_type": "proportion",
        "default_params": {"numerator": 2, "denominator": 5, "total": 100},
        "concept": (
            "Los números racionales positivos admiten representaciones fraccionarias y decimales "
            "equivalentes. Entre dos racionales distintos siempre existe otro número racional."
        ),
        "duval": {
            "numeric": "2/5 = 4/10 = 0.40 = 40%",
            "geometric": "Segmento unitario particionado en décimos y centésimos",
            "verbal": "Dos quintos ocupa la misma posición métrica que cuatro décimos",
        },
        "micro_check": {
            "question": "¿Cuál decimal se ubica exactamente en el punto medio entre 1.4 y 1.9?",
            "options": ["1.55", "1.60", "1.65", "1.75"],
            "correct": 2,
            "feedback": "El punto medio es (1.4 + 1.9) / 2 = 3.3 / 2 = 1.65.",
        },
        "challenge_fn": lambda: _gen_g6_frac(),
    },
    {
        "id": "g6_tri_01",
        "grade": "6°",
        "dba": "DBA 4 y 5 · Grado 6.°",
        "topic": "Área de Polígonos",
        "xp": 60,
        "title": "3. Área Dinámica del Triángulo e Invariancia",
        "sim_type": "triangle",
        "default_params": {"base": 10, "height": 6, "apex_offset": 0},
        "concept": (
            "El área de cualquier triángulo es la mitad del producto de su base por su altura "
            "perpendicular: A = (b × h) / 2. Al mover el vértice paralelo a la base, el área no cambia."
        ),
        "duval": {
            "numeric": "A = (10 cm × 6 cm) / 2 = 30 cm²",
            "geometric": "Deformación de triángulo conservando base b y altura h",
            "verbal": "Triángulos con igual base e igual altura tienen exactamente la misma área",
        },
        "micro_check": {
            "question": "Triángulo de base 10 cm y altura 6 cm: si movemos su vértice 5 cm a la derecha, ¿cuál es su área?",
            "options": ["15 cm²", "30 cm²", "35 cm²", "60 cm²"],
            "correct": 1,
            "feedback": "Por invariancia de Cavalieri, al conservar base y altura, A = (10 × 6) / 2 = 30 cm².",
        },
        "challenge_fn": lambda: _gen_g6_tri(),
    },
    {
        "id": "g6_rect_01",
        "grade": "6°",
        "dba": "DBA 4 y 5 · Grado 6.°",
        "topic": "Perímetro y Área",
        "xp": 65,
        "title": "4. Perímetro vs. Área en Rectángulos",
        "sim_type": "rectangle",
        "default_params": {"width": 8, "height": 4, "scale": 1},
        "concept": (
            "El perímetro mide el contorno lineal (P = 2b + 2h), mientras que el área mide la "
            "superficie interior (A = b × h). Dos rectángulos con igual perímetro pueden tener áreas distintas."
        ),
        "duval": {
            "numeric": "P = 2(8 + 2) = 20 cm vs. A = 8 × 2 = 16 cm²",
            "geometric": "Rectángulo alargado (8×2) frente a cuadrado (5×5) de igual perímetro",
            "verbal": "Entre todos los rectángulos de igual perímetro, el cuadrado encierra mayor área",
        },
        "micro_check": {
            "question": "¿Cuál rectángulo tiene perímetro 20 m y la mayor área posible?",
            "options": ["9 m × 1 m", "8 m × 2 m", "6 m × 4 m", "5 m × 5 m"],
            "correct": 3,
            "feedback": "5 m × 5 m produce 25 m², superando a 24 m², 16 m² y 9 m².",
        },
        "challenge_fn": lambda: _gen_g6_rect(),
    },
    {
        "id": "g6_scale_05",
        "grade": "6°",
        "dba": "DBA 6 y 7 · Grado 6.°",
        "topic": "Geometría y Plano Cartesiano",
        "xp": 65,
        "title": "5. Escalas, Semejanza y Transformaciones en el Plano",
        "sim_type": "rectangle",
        "default_params": {"width": 4, "height": 3, "scale": 2},
        "concept": (
            "Aplicar un factor de escala k > 0 multiplica todas las dimensiones lineales por k, "
            "conservando los ángulos interiores y la forma de la figura."
        ),
        "duval": {
            "numeric": "Factor k = 3: base 4 cm → 12 cm; altura 3 cm → 9 cm",
            "geometric": "Homotecia positiva en cuadrícula métrica",
            "verbal": "Al ampliar una figura por k, su contorno crece k veces manteniendo su forma",
        },
        "micro_check": {
            "question": "En un plano a escala 1 : 50, si una pared mide 6 cm en el dibujo, ¿cuánto mide en la realidad?",
            "options": ["56 cm", "150 cm", "300 cm", "600 cm"],
            "correct": 2,
            "feedback": "6 cm × 50 = 300 cm (3 metros).",
        },
        "challenge_fn": lambda: _gen_g6_scale(),
    },
    {
        "id": "g6_stat_06",
        "grade": "6°",
        "dba": "DBA 10 y 11 · Grado 6.°",
        "topic": "Pensamiento Aleatorio",
        "xp": 70,
        "title": "6. Tablas de Frecuencia y Medidas de Tendencia Central",
        "sim_type": "statistics",
        "default_params": {"d1": 4, "d2": 6, "d3": 8, "d4": 10, "d5": 12},
        "concept": (
            "La media aritmética reparte equitativamente la suma total de los datos; la mediana "
            "ubica el valor central ordenado y la moda identifica el dato más frecuente."
        ),
        "duval": {
            "numeric": "Datos: {4, 6, 8, 10, 12} → Media = 40/5 = 8; Mediana = 8",
            "geometric": "Diagrama de barras con línea horizontal de equilibrio en la media",
            "verbal": "La media nivela todas las barras a una misma altura promedio",
        },
        "micro_check": {
            "question": "¿Cuál es la mediana del conjunto desordenado: {14, 9, 21, 11, 15}?",
            "options": ["11", "14", "15", "21"],
            "correct": 1,
            "feedback": "Ordenado: {9, 11, 14, 15, 21}. El dato central es 14.",
        },
        "challenge_fn": lambda: _gen_g6_stat(),
    },
    {
        "id": "g6_eq_07",
        "grade": "6°",
        "dba": "DBA 8 y 9 · Grado 6.°",
        "topic": "Pensamiento Variacional",
        "xp": 75,
        "title": "7. Introducción a las Incógnitas y Equilibrio Numérico",
        "sim_type": "equation",
        "default_params": {"a": 2, "b": 4, "c": 0, "d": 14, "x_test": 5},
        "concept": (
            "Una igualdad expresa equilibrio entre dos expresiones. Una incógnita representa un "
            "valor desconocido que mantiene balanceada la relación: ax + b = d ⇒ x = (d - b) / a."
        ),
        "duval": {
            "numeric": "2x + 4 = 14  ⇒  2x = 10  ⇒  x = 5",
            "geometric": "Balanza de dos platillos en equilibrio horizontal",
            "verbal": "Lo que se quita en un platillo debe quitarse igual en el otro",
        },
        "micro_check": {
            "question": "En una balanza equilibrada: 3x + 4 = 19. ¿Cuánto vale cada caja x?",
            "options": ["3 kg", "5 kg", "7 kg", "15 kg"],
            "correct": 1,
            "feedback": "3x = 19 - 4 = 15 ⇒ x = 15 / 3 = 5 kg.",
        },
        "challenge_fn": lambda: _gen_g6_eq(),
    },

    # ===================== GRADO 7.° (7 MÓDULOS) =====================
    {
        "id": "g7_prop_dir_01",
        "grade": "7°",
        "dba": "DBA 1 y 2 · Grado 7.°",
        "topic": "Variación Proporcional",
        "xp": 60,
        "title": "1. Proporcionalidad Directa y Constante de Cambio",
        "sim_type": "linear",
        "default_params": {"m": 2, "b": 0, "mode": "direct"},
        "concept": (
            "Dos magnitudes son directamente proporcionales cuando su cociente y/x es constante (k). "
            "Su gráfica es una semirrecta que parte del origen (0, 0)."
        ),
        "duval": {
            "numeric": "y / x = k  ⇒  y = k·x (si x = 4 y y = 28, k = 7)",
            "geometric": "Recta creciente que pasa por el origen (0, 0)",
            "verbal": "Si una magnitud se duplica, la otra cambia en exactamente la misma proporción",
        },
        "micro_check": {
            "question": "Un vehículo recorre 135 km con 3 cargas constantes. ¿Cuántos km recorrerá con 7 cargas?",
            "options": ["270 km", "315 km", "345 km", "405 km"],
            "correct": 1,
            "feedback": "k = 135 / 3 = 45 km/carga. Con 7 cargas: 45 × 7 = 315 km.",
        },
        "challenge_fn": lambda: _gen_g7_prop_dir(),
    },
    {
        "id": "g7_eq_01",
        "grade": "7°",
        "dba": "DBA 7 · Grado 7.°",
        "topic": "Álgebra y Ecuaciones",
        "xp": 65,
        "title": "2. Ecuaciones Lineales de Primer Grado y Balanza",
        "sim_type": "equation",
        "default_params": {"a": 4, "b": 2, "c": 1, "d": 14, "x_test": 4},
        "concept": (
            "Una ecuación ax + b = cx + d representa la igualdad de dos expresiones lineales. "
            "Se resuelve agrupando términos semejantes con operaciones inversas en ambos lados."
        ),
        "duval": {
            "numeric": "4x + 2 = x + 14  ⇒  3x = 12  ⇒  x = 4",
            "geometric": "Balanza algebraica con incógnitas en ambos platillos",
            "verbal": "Igualar dos tarifas lineales permite hallar su punto de equilibrio",
        },
        "micro_check": {
            "question": "¿Cuál es la solución de 4x - 7 = x + 11?",
            "options": ["x = 4", "x = 6", "x = 9", "x = 18"],
            "correct": 1,
            "feedback": "3x = 18 ⇒ x = 6.",
        },
        "challenge_fn": lambda: _gen_g7_eq(),
    },
    {
        "id": "g7_lin_01",
        "grade": "7°",
        "dba": "DBA 7 y 8 · Grado 7.°",
        "topic": "Modelación Funcional",
        "xp": 70,
        "title": "3. Función Lineal, Pendiente e Intercepto",
        "sim_type": "linear",
        "default_params": {"m": 2, "b": 3, "mode": "affine"},
        "concept": (
            "Una función lineal/afín tiene la forma f(x) = mx + b, donde m es la pendiente "
            "y b es el intercepto con el eje vertical Y cuando x = 0."
        ),
        "duval": {
            "numeric": "f(x) = 3x + 5  ⇒  f(4) = 17",
            "geometric": "Recta que corta el eje Y en (0, b) y sube m por cada paso en X",
            "verbal": "Cargo fijo inicial b más un costo variable m por unidad",
        },
        "micro_check": {
            "question": "En f(x) = 4x + 12, ¿qué representa el número 12 en la gráfica?",
            "options": ["La pendiente", "Corte con eje X", "El punto (0, 12) en eje Y", "Raíz"],
            "correct": 2,
            "feedback": "Cuando x = 0, f(0) = 12, que es el corte con el eje vertical Y.",
        },
        "challenge_fn": lambda: _gen_g7_lin(),
    },
    {
        "id": "g7_prop_graph_04",
        "grade": "7°",
        "dba": "DBA 2 y 8 · Grado 7.°",
        "topic": "Covariación y Gráficas",
        "xp": 70,
        "title": "4. Proporcionalidad Inversa y Producto Constante",
        "sim_type": "linear",
        "default_params": {"m": 3, "b": 0, "mode": "inverse"},
        "concept": (
            "Dos magnitudes son inversamente proporcionales cuando su producto es constante (x · y = k). "
            "Si una magnitud se duplica, la otra se reduce a la mitad."
        ),
        "duval": {
            "numeric": "x · y = 60  ⇒  (3, 20), (4, 15), (6, 10)",
            "geometric": "Curva hipérbola decreciente en el primer cuadrante",
            "verbal": "A mayor número de equipos al mismo ritmo, menor tiempo requerido",
        },
        "micro_check": {
            "question": "6 impresoras 3D tardan 12 horas en un lote. ¿Cuántas horas tardarán 9 impresoras?",
            "options": ["6 horas", "8 horas", "15 horas", "18 horas"],
            "correct": 1,
            "feedback": "k = 6 × 12 = 72 horas-máquina. Con 9 impresoras: 72 ÷ 9 = 8 horas.",
        },
        "challenge_fn": lambda: _gen_g7_inv(),
    },
    {
        "id": "g7_area_var_05",
        "grade": "7°",
        "dba": "DBA 4 y 5 · Grado 7.°",
        "topic": "Pensamiento Métrico",
        "xp": 75,
        "title": "5. Variación del Área y Volumen al Escalar Dimensiones",
        "sim_type": "rectangle",
        "default_params": {"width": 3, "height": 2, "scale": 3},
        "concept": (
            "Cuando las dimensiones lineales de una figura plana se multiplican por k, "
            "su perímetro se multiplica por k, pero su área se multiplica por k²."
        ),
        "duval": {
            "numeric": "Si k = 3: Perímetro × 3, pero Área × 3² = Área × 9",
            "geometric": "Cuadrado 3×3 contiene exactamente 9 cuadrados unitarios 1×1",
            "verbal": "Duplicar los lados de un rectángulo cuadruplica su superficie",
        },
        "micro_check": {
            "question": "Un jardín tiene área de 25 m². Si duplicamos largo y ancho (k = 2), ¿cuál es su nueva área?",
            "options": ["50 m²", "75 m²", "100 m²", "200 m²"],
            "correct": 2,
            "feedback": "El área escala con k² = 2² = 4: 25 × 4 = 100 m².",
        },
        "challenge_fn": lambda: _gen_g7_area_var(),
    },
    {
        "id": "g7_tri_comp_06",
        "grade": "7°",
        "dba": "DBA 5 y 6 · Grado 7.°",
        "topic": "Geometría Plana",
        "xp": 75,
        "title": "6. Descomposición de Polígonos y Áreas Compuestas",
        "sim_type": "triangle",
        "default_params": {"base": 8, "height": 4, "apex_offset": 2},
        "concept": (
            "Todo polígono compuesto puede particionarse en triángulos y rectángulos elementales "
            "(principio de aditividad de áreas) para calcular su superficie exacta."
        ),
        "duval": {
            "numeric": "A_total = (b·h₁) + (b·h₂)/2",
            "geometric": "Trazado de segmentos auxiliares para descomponer polígonos",
            "verbal": "El área total equivale a la suma de las áreas de sus piezas disjuntas",
        },
        "micro_check": {
            "question": "Fachada rectangular de 8 m × 5 m con techo triangular de base 8 m y altura 3 m. ¿Área total?",
            "options": ["40 m²", "52 m²", "64 m²", "72 m²"],
            "correct": 1,
            "feedback": "Rectángulo (40 m²) + Triángulo (12 m²) = 52 m².",
        },
        "challenge_fn": lambda: _gen_g7_comp(),
    },
    {
        "id": "g7_stat_01",
        "grade": "7°",
        "dba": "DBA 8 y 9 · Grado 7.°",
        "topic": "Datos y Azar",
        "xp": 80,
        "title": "7. Análisis Estadístico, Promedio y Probabilidad Simple",
        "sim_type": "statistics",
        "default_params": {"d1": 6, "d2": 9, "d3": 5, "d4": 10, "d5": 10},
        "concept": (
            "La probabilidad teórica de un evento simple es P(E) = casos favorables / casos posibles, "
            "expresable como fracción, decimal entre 0 y 1, o porcentaje."
        ),
        "duval": {
            "numeric": "P(E) = 6 / 24 = 0.25 = 25%",
            "geometric": "Distribución de frecuencias y espacio muestral",
            "verbal": "Probabilidad 0.25 ocurre en promedio una de cada cuatro veces",
        },
        "micro_check": {
            "question": "En una urna hay 9 esferas verdes, 6 azules y 5 rojas. ¿Probabilidad % de sacar azul?",
            "options": ["6%", "25%", "30%", "45%"],
            "correct": 2,
            "feedback": "Total = 20. P(azul) = 6 / 20 = 0.30 = 30%.",
        },
        "challenge_fn": lambda: _gen_g7_stat(),
    },

    # ===================== GRADOS 8.° A 11.° (BASE) =====================
    {
        "id": "g8_lin_01",
        "grade": "8°",
        "dba": "DBA 8 · Grado 8.°",
        "topic": "Función Lineal",
        "xp": 75,
        "title": "1. Pendiente entre Dos Puntos y Recta",
        "sim_type": "linear",
        "default_params": {"m": 3, "b": -2, "mode": "affine"},
        "concept": "La pendiente m = (y₂ - y₁) / (x₂ - x₁) mide la razón de cambio constante.",
        "duval": {
            "numeric": "m = (11 - 5) / (4 - 2) = 3",
            "geometric": "Triángulo de pendiente sobre la recta",
            "verbal": "Por cada unidad en x, y aumenta 3 unidades",
        },
        "micro_check": {
            "question": "Pendiente de la recta que pasa por (1, 3) y (4, 15):",
            "options": ["3", "4", "5", "12"],
            "correct": 1,
            "feedback": "m = (15 - 3) / (4 - 1) = 12 / 3 = 4.",
        },
        "challenge_fn": lambda: _gen_g8_lin(),
    },
    {
        "id": "g8_eq_02",
        "grade": "8°",
        "dba": "DBA 3 · Grado 8.°",
        "topic": "Álgebra",
        "xp": 75,
        "title": "2. Ecuaciones con Paréntesis y Balance",
        "sim_type": "equation",
        "default_params": {"a": 3, "b": 6, "c": 0, "d": 21, "x_test": 5},
        "concept": "La propiedad distributiva a(x + k) = ax + ak expande expresiones antes de despejar.",
        "duval": {
            "numeric": "3(x + 2) = 21 ⇒ 3x + 6 = 21 ⇒ x = 5",
            "geometric": "Tres grupos de (x + 2) equilibran 21",
            "verbal": "El triple de un número más dos es veintiuno",
        },
        "micro_check": {
            "question": "Resuelve: 2(x + 4) = 18",
            "options": ["x = 4", "x = 5", "x = 7", "x = 11"],
            "correct": 1,
            "feedback": "x + 4 = 9 ⇒ x = 5.",
        },
        "challenge_fn": lambda: _gen_g8_eq(),
    },
    {
        "id": "g9_sys_01",
        "grade": "9°",
        "dba": "DBA 2 · Grado 9.°",
        "topic": "Sistemas 2×2",
        "xp": 80,
        "title": "1. Punto de Equilibrio de Dos Rectas",
        "sim_type": "equation",
        "default_params": {"a": 5, "b": 4, "c": 2, "d": 19, "x_test": 5},
        "concept": "La intersección f(x) = g(x) determina el punto donde dos modelos lineales coinciden.",
        "duval": {
            "numeric": "5x + 4 = 2x + 19 ⇒ x = 5",
            "geometric": "Cruce de dos rectas en el plano",
            "verbal": "Momento en que dos planes cuestan lo mismo",
        },
        "micro_check": {
            "question": "¿Para qué x se igualan y = 3x + 2 y y = x + 10?",
            "options": ["x = 3", "x = 4", "x = 6", "x = 8"],
            "correct": 1,
            "feedback": "2x = 8 ⇒ x = 4.",
        },
        "challenge_fn": lambda: _gen_g9_sys(),
    },
    {
        "id": "g9_stat_02",
        "grade": "9°",
        "dba": "DBA 10 · Grado 9.°",
        "topic": "Estadística",
        "xp": 80,
        "title": "2. Dispersión y Rango Estadístico",
        "sim_type": "statistics",
        "default_params": {"d1": 5, "d2": 8, "d3": 10, "d4": 12, "d5": 15},
        "concept": "El rango (Max - Min) mide la amplitud total de dispersión de los datos.",
        "duval": {
            "numeric": "Rango = 15 - 5 = 10",
            "geometric": "Diferencia entre la barra más alta y la más baja",
            "verbal": "Amplitud entre extremos",
        },
        "micro_check": {
            "question": "Rango de {12, 28, 15, 9, 24}:",
            "options": ["12", "16", "19", "28"],
            "correct": 2,
            "feedback": "28 - 9 = 19.",
        },
        "challenge_fn": lambda: _gen_g9_stat(),
    },
    {
        "id": "g10_trig_01",
        "grade": "10°",
        "dba": "DBA 4 · Grado 10.°",
        "topic": "Trigonometría",
        "xp": 85,
        "title": "1. Triángulo Rectángulo y Teorema de Pitágoras",
        "sim_type": "triangle",
        "default_params": {"base": 8, "height": 6, "apex_offset": -4},
        "concept": "En todo triángulo rectángulo de catetos a, b e hipotenusa c se cumple c² = a² + b².",
        "duval": {
            "numeric": "c = √(6² + 8²) = 10",
            "geometric": "Triángulo con ángulo recto de 90°",
            "verbal": "Cuadrado de la hipotenusa igual a suma de cuadrados de catetos",
        },
        "micro_check": {
            "question": "Catetos de 5 cm y 12 cm. ¿Hipotenusa?",
            "options": ["13 cm", "15 cm", "17 cm", "60 cm"],
            "correct": 0,
            "feedback": "√(25 + 144) = √169 = 13 cm.",
        },
        "challenge_fn": lambda: _gen_g10_trig(),
    },
    {
        "id": "g10_lin_02",
        "grade": "10°",
        "dba": "DBA 2 · Grado 10.°",
        "topic": "Geometría Analítica",
        "xp": 85,
        "title": "2. Ecuación Canónica de la Recta",
        "sim_type": "linear",
        "default_params": {"m": 2, "b": 4, "mode": "affine"},
        "concept": "Toda recta no vertical se expresa como y = mx + b.",
        "duval": {
            "numeric": "y = 2x + 4",
            "geometric": "Recta con inclinación constante",
            "verbal": "Tasa de cambio constante",
        },
        "micro_check": {
            "question": "Si y = 5x - 3, ¿cuánto vale y cuando x = 4?",
            "options": ["17", "20", "23", "12"],
            "correct": 0,
            "feedback": "5(4) - 3 = 17.",
        },
        "challenge_fn": lambda: _gen_g10_lin(),
    },
    {
        "id": "g11_opt_01",
        "grade": "11°",
        "dba": "DBA 5 · Grado 11.°",
        "topic": "Optimización",
        "xp": 90,
        "title": "1. Optimización de Áreas con Perímetro Fijo",
        "sim_type": "rectangle",
        "default_params": {"width": 6, "height": 6, "scale": 1},
        "concept": "Para un perímetro fijo P, el área máxima se alcanza formando un cuadrado de lado P/4.",
        "duval": {
            "numeric": "P = 24 ⇒ lado = 6 ⇒ A_max = 36",
            "geometric": "Cuadrado de lado P/4",
            "verbal": "La simetría maximiza la superficie encerrada",
        },
        "micro_check": {
            "question": "Área máxima de un rectángulo con perímetro de 40 m:",
            "options": ["64 m²", "80 m²", "100 m²", "160 m²"],
            "correct": 2,
            "feedback": "Lado = 10 m ⇒ Área = 100 m².",
        },
        "challenge_fn": lambda: _gen_g11_opt(),
    },
    {
        "id": "g11_prob_02",
        "grade": "11°",
        "dba": "DBA 9 · Grado 11.°",
        "topic": "Probabilidad",
        "xp": 90,
        "title": "2. Probabilidad y Frecuencia Relativa",
        "sim_type": "proportion",
        "default_params": {"numerator": 3, "denominator": 10, "total": 100},
        "concept": "La probabilidad se cuantifica entre 0% y 100% mediante casos favorables / totales.",
        "duval": {
            "numeric": "P(A) = 18 / 60 = 0.30 = 30%",
            "geometric": "Proporción favorable en cuadrícula",
            "verbal": "Frecuencia esperada a largo plazo",
        },
        "micro_check": {
            "question": "Si 18 de 60 muestras pasan un test, ¿porcentaje de éxito?",
            "options": ["18%", "25%", "30%", "36%"],
            "correct": 2,
            "feedback": "(18 / 60) × 100 = 30%.",
        },
        "challenge_fn": lambda: _gen_g11_prob(),
    },
]

# --------------------------------------------------------------------------
# 4. GENERADORES DE RETOS DINÁMICOS PARAMETRIZADOS
# --------------------------------------------------------------------------
def _gen_g6_prop():
    total = random.choice([20, 40, 50, 80, 120, 200])
    pct = random.choice([15, 20, 25, 30, 40, 45, 60, 75])
    ans = round((total * pct) / 100, 2)
    return {
        "prompt": f"Se analizaron {total} datos y el {pct}% cumplió el criterio. ¿Cuántos datos cumplieron?",
        "answer": ans,
        "unit": "datos",
        "hint": f"Multiplica {total} × {pct} y divide entre 100.",
        "explanation": f"{total} × ({pct}/100) = {ans} datos.",
    }


def _gen_g6_frac():
    num, den, dec = random.choice([(3, 4, 0.75), (2, 5, 0.4), (3, 5, 0.6), (7, 10, 0.7), (9, 20, 0.45)])
    mult = random.choice([20, 40, 80, 100])
    ans = round(dec * mult, 3)
    return {
        "prompt": f"Una barra mide {mult} cm. Si tomas {num}/{den} ({dec}) de su longitud, ¿cuántos cm mide?",
        "answer": ans,
        "unit": "cm",
        "hint": f"Multiplica {mult} por {dec}.",
        "explanation": f"{mult} × {dec} = {ans} cm.",
    }


def _gen_g6_tri():
    b = random.randint(4, 14) * 2
    h = random.randint(4, 14)
    ans = (b * h) / 2
    return {
        "prompt": f"Calcula el área de un triángulo de base {b} cm y altura {h} cm.",
        "answer": ans,
        "unit": "cm²",
        "hint": "Aplica A = (base × altura) / 2.",
        "explanation": f"({b} × {h}) / 2 = {ans} cm².",
    }


def _gen_g6_rect():
    b = random.randint(5, 16)
    h = random.randint(3, 11)
    ask_p = random.choice([True, False])
    ans = 2 * (b + h) if ask_p else b * h
    return {
        "prompt": (
            f"Rectángulo de {b} m de largo por {h} m de ancho. ¿Cuál es su perímetro?"
            if ask_p
            else f"Rectángulo de {b} m de largo por {h} m de ancho. ¿Cuál es su área?"
        ),
        "answer": ans,
        "unit": "m" if ask_p else "m²",
        "hint": "P = 2(largo + ancho)" if ask_p else "A = largo × ancho",
        "explanation": f"Resultado = {ans}.",
    }


def _gen_g6_scale():
    base = random.randint(3, 10)
    k = random.choice([2, 3, 4, 5, 10])
    ans = base * k
    return {
        "prompt": f"Una pieza de {base} cm se amplía con escala k = {k}. ¿Cuál es la nueva longitud?",
        "answer": ans,
        "unit": "cm",
        "hint": f"Multiplica {base} × {k}.",
        "explanation": f"{base} × {k} = {ans} cm.",
    }


def _gen_g6_stat():
    m = random.randint(10, 24)
    d1, d2 = random.randint(1, 4), random.randint(2, 6)
    vals = [m - d2, m - d1, m, m + d1, m + d2]
    return {
        "prompt": f"Calcula la media aritmética (promedio) de: {', '.join(map(str, vals))}.",
        "answer": m,
        "unit": "puntos",
        "hint": "Suma los 5 valores y divide entre 5.",
        "explanation": f"Suma = {sum(vals)}; {sum(vals)} ÷ 5 = {m}.",
    }


def _gen_g6_eq():
    a = random.randint(2, 5)
    x = random.randint(3, 13)
    b = random.randint(2, 14)
    c = a * x + b
    return {
        "prompt": f"Resuelve la ecuación: {a}x + {b} = {c}. ¿Cuánto vale x?",
        "answer": x,
        "unit": "",
        "hint": f"Resta {b} de {c} y divide entre {a}.",
        "explanation": f"{a}x = {c - b} ⇒ x = {x}.",
    }


def _gen_g7_prop_dir():
    k = random.randint(4, 15)
    x1 = random.randint(2, 5)
    y1 = k * x1
    x2 = x1 + random.randint(3, 7)
    ans = k * x2
    return {
        "prompt": f"En proporción directa, si x = {x1} entonces y = {y1}. ¿Cuánto vale y cuando x = {x2}?",
        "answer": ans,
        "unit": "unidades",
        "hint": f"Halla k = {y1} ÷ {x1} y multiplica por {x2}.",
        "explanation": f"k = {k}; y = {k} × {x2} = {ans}.",
    }


def _gen_g7_eq():
    c = random.randint(1, 3)
    diff = random.randint(2, 5)
    a = c + diff
    x = random.randint(2, 10)
    b = random.randint(1, 10)
    d = diff * x + b
    return {
        "prompt": f"Halla x en la ecuación: {a}x + {b} = {c}x + {d}.",
        "answer": x,
        "unit": "",
        "hint": f"Agrupa las x: ({a} - {c})x = {d} - {b}.",
        "explanation": f"{diff}x = {diff * x} ⇒ x = {x}.",
    }


def _gen_g7_lin():
    m = random.randint(2, 8)
    b = random.randint(3, 16)
    x = random.randint(2, 9)
    ans = m * x + b
    return {
        "prompt": f"Dada f(x) = {m}x + {b}, calcula f({x}).",
        "answer": ans,
        "unit": "",
        "hint": f"Sustituye x = {x}: {m}({x}) + {b}.",
        "explanation": f"f({x}) = {m * x} + {b} = {ans}.",
    }


def _gen_g7_inv():
    k = random.choice([36, 48, 60, 72, 90, 120])
    divs = [d for d in [2, 3, 4, 6] if k % d == 0]
    x1 = random.choice(divs)
    y1 = k // x1
    x2 = random.choice([d for d in [3, 4, 5, 6, 8, 10, 12] if k % d == 0 and d != x1])
    ans = k // x2
    return {
        "prompt": f"En proporción inversa, {x1} equipos tardan {y1} horas. ¿Cuántas horas tardarán {x2} equipos?",
        "answer": ans,
        "unit": "horas",
        "hint": f"Constante k = {x1} × {y1} = {k}. Divide entre {x2}.",
        "explanation": f"{k} ÷ {x2} = {ans} horas.",
    }


def _gen_g7_area_var():
    area0 = random.choice([10, 12, 15, 20, 25, 30])
    k = random.choice([2, 3, 4])
    ans = area0 * k * k
    return {
        "prompt": f"Placa rectangular de área {area0} cm². Si sus lados se multiplican por k = {k}, ¿nueva área?",
        "answer": ans,
        "unit": "cm²",
        "hint": f"Multiplica {area0} × {k}².",
        "explanation": f"{area0} × {k * k} = {ans} cm².",
    }


def _gen_g7_comp():
    b = random.randint(3, 8) * 2
    hr = random.randint(4, 9)
    ht = random.randint(2, 6)
    ans = b * hr + (b * ht) / 2
    return {
        "prompt": f"Rectángulo de {b}×{hr} cm unido a triángulo de base {b} cm y altura {ht} cm. ¿Área total?",
        "answer": ans,
        "unit": "cm²",
        "hint": "Suma área del rectángulo más área del triángulo.",
        "explanation": f"{b * hr} + {(b * ht) / 2} = {ans} cm².",
    }


def _gen_g7_stat():
    total = random.choice([20, 25, 40, 50])
    fav = random.randint(2, total // 2)
    ans = round((fav / total) * 100, 2)
    return {
        "prompt": f"De {total} sensores probados, {fav} dieron óptimos. ¿Probabilidad porcentual (%) de elegir uno óptimo?",
        "answer": ans,
        "unit": "%",
        "hint": f"({fav} ÷ {total}) × 100.",
        "explanation": f"({fav} / {total}) × 100 = {ans}%.",
    }


def _gen_g8_lin():
    m = random.randint(2, 7)
    y2 = 5 + m * 4
    return {
        "prompt": f"Pendiente m de la recta que pasa por (2, 5) y (6, {y2}):",
        "answer": m,
        "unit": "",
        "hint": f"({y2} - 5) / (6 - 2).",
        "explanation": f"{y2 - 5} / 4 = {m}.",
    }


def _gen_g8_eq():
    a = random.randint(2, 5)
    k = random.randint(1, 5)
    x = random.randint(2, 9)
    tot = a * (x + k)
    return {
        "prompt": f"Resuelve: {a}(x + {k}) = {tot}.",
        "answer": x,
        "unit": "",
        "hint": f"Divide {tot} entre {a} y resta {k}.",
        "explanation": f"x + {k} = {tot // a} ⇒ x = {x}.",
    }


def _gen_g9_sys():
    x = random.randint(2, 10)
    d = 3 * x + 3
    return {
        "prompt": f"Coordenada x del corte entre y = 4x + 3 y y = x + {d}:",
        "answer": x,
        "unit": "",
        "hint": f"Resuelve 4x + 3 = x + {d}.",
        "explanation": f"3x = {d - 3} ⇒ x = {x}.",
    }


def _gen_g9_stat():
    mn = random.randint(5, 14)
    rg = random.randint(8, 22)
    mx = mn + rg
    arr = [mn + 3, mx, mn, mn + 5, mx - 2]
    return {
        "prompt": f"Rango estadístico de {{{', '.join(map(str, arr))}}}:",
        "answer": rg,
        "unit": "",
        "hint": "Resta el menor al mayor.",
        "explanation": f"{mx} - {mn} = {rg}.",
    }


def _gen_g10_trig():
    a, b, c = random.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17)])
    return {
        "prompt": f"Triángulo rectángulo con catetos {a} cm y {b} cm. ¿Hipotenusa?",
        "answer": c,
        "unit": "cm",
        "hint": f"√({a}² + {b}²).",
        "explanation": f"√({a*a} + {b*b}) = {c} cm.",
    }


def _gen_g10_lin():
    x = random.randint(2, 8)
    ans = 4 * x + 7
    return {
        "prompt": f"Evalúa y = 4x + 7 en x = {x}:",
        "answer": ans,
        "unit": "",
        "hint": f"4({x}) + 7.",
        "explanation": f"{4 * x} + 7 = {ans}.",
    }


def _gen_g11_opt():
    s = random.randint(4, 12)
    p = s * 4
    ans = s * s
    return {
        "prompt": f"Con {p} m de cerca para un terreno rectangular, ¿cuál es el área máxima?",
        "answer": ans,
        "unit": "m²",
        "hint": f"Lado óptimo = {p} ÷ 4.",
        "explanation": f"Lado = {s} m ⇒ Área = {ans} m².",
    }


def _gen_g11_prob():
    fav = random.randint(2, 9) * 5
    ans = (fav / 50) * 100
    return {
        "prompt": f"De 50 ensayos, {fav} fueron exitosos. ¿Probabilidad porcentual (%) de éxito?",
        "answer": ans,
        "unit": "%",
        "hint": f"({fav} ÷ 50) × 100.",
        "explanation": f"{ans}%.",
    }


CALIBRATION_BANK = {
    "6°": [
        {"q": "¿Qué porcentaje equivale a 3/4?", "options": ["34%", "50%", "75%", "80%"], "correct": 2},
        {"q": "Área de triángulo con base 8 cm y altura 5 cm:", "options": ["13 cm²", "20 cm²", "40 cm²", "80 cm²"], "correct": 1},
        {"q": "Si x + 7 = 19, ¿cuál es el valor de x?", "options": ["10", "12", "14", "26"], "correct": 1},
    ],
    "7°": [
        {"q": "Si 4 cuadernos cuestan $12.000, ¿cuánto cuestan 7?", "options": ["$18.000", "$21.000", "$24.000", "$28.000"], "correct": 1},
        {"q": "Resuelve: 3x - 5 = 16", "options": ["x = 5", "x = 7", "x = 11", "x = 21"], "correct": 1},
        {"q": "En f(x) = 2x + 5, ¿cuánto vale f(4)?", "options": ["9", "11", "13", "18"], "correct": 2},
    ],
}

# --------------------------------------------------------------------------
# 5. MOTOR GRÁFICO DE SIMULACIÓN EN TKINTER CANVAS 2D
# --------------------------------------------------------------------------
def render_simulation(canvas: tk.Canvas, sim_type: str, p: dict):
    canvas.delete("all")
    w = max(460, canvas.winfo_width())
    h = max(230, canvas.winfo_height())
    canvas.create_rectangle(0, 0, w, h, fill=COLORS["bg_dark"], outline="")

    if sim_type == "proportion":
        num = max(1, int(p.get("numerator", 3)))
        den = max(num, int(p.get("denominator", 4)))
        total = max(10, int(p.get("total", 80)))
        ratio = num / den
        pct = round(ratio * 100)
        part = round(total * ratio, 2)

        grid_size = min(170, h - 46)
        cell = grid_size / 10
        sx, sy = 26, (h - grid_size) / 2
        for i in range(100):
            col, row = i % 10, i // 10
            fill = COLORS["accent_green"] if i < pct else COLORS["bg_panel"]
            canvas.create_rectangle(
                sx + col * cell + 1,
                sy + row * cell + 1,
                sx + (col + 1) * cell - 1,
                sy + (row + 1) * cell - 1,
                fill=fill,
                outline="",
            )

        ix = sx + grid_size + 26
        canvas.create_text(ix, sy + 20, anchor="w", fill=COLORS["text_main"], font=("Segoe UI", 12, "bold"), text=f"Razón: {num} / {den}")
        canvas.create_text(ix, sy + 48, anchor="w", fill=COLORS["accent_blue"], font=("Segoe UI", 11, "bold"), text=f"Decimal: {ratio:.3f}   |   Porcentaje: {pct}%")
        canvas.create_text(ix, sy + 76, anchor="w", fill=COLORS["accent_amber"], font=("Segoe UI", 11, "bold"), text=f"{pct}% de {total} = {part}")

        bw = max(130, w - ix - 26)
        canvas.create_rectangle(ix, sy + 102, ix + bw, sy + 124, fill=COLORS["bg_panel"], outline=COLORS["border"])
        canvas.create_rectangle(ix, sy + 102, ix + bw * ratio, sy + 124, fill=COLORS["accent_primary"], outline="")

    elif sim_type == "triangle":
        _draw_grid(canvas, w, h, 20)
        b = float(p.get("base", 10))
        ht = float(p.get("height", 6))
        off = float(p.get("apex_offset", 0))
        area = (b * ht) / 2

        scale = min((w - 120) / 18, (h - 85) / 12)
        bp, hp, op = b * scale, ht * scale, off * scale
        x1, y1 = w / 2 - bp / 2, h - 36
        x2, y2 = x1 + bp, y1
        x3 = max(24, min(w - 24, x1 + bp / 2 + op))
        y3 = y1 - hp

        canvas.create_line(20, y3, w - 20, y3, fill=COLORS["accent_amber"], dash=(4, 4))
        canvas.create_polygon(x1, y1, x2, y2, x3, y3, fill="#064e3b", outline=COLORS["accent_green"], width=2)
        canvas.create_line(x3, y3, x3, y1, fill=COLORS["accent_blue"], dash=(4, 4), width=2)
        canvas.create_oval(x3 - 5, y3 - 5, x3 + 5, y3 + 5, fill=COLORS["accent_amber"], outline="")
        canvas.create_text(
            18, 20, anchor="w", fill=COLORS["text_main"], font=("Segoe UI", 11, "bold"),
            text=f"Base = {b:.0f} cm  |  Altura = {ht:.0f} cm  |  Área = ({b:.0f}×{ht:.0f})/2 = {area:.1f} cm²",
        )

    elif sim_type == "rectangle":
        _draw_grid(canvas, w, h, 20)
        wv = float(p.get("width", 6))
        hv = float(p.get("height", 4))
        k = int(p.get("scale", 1))
        ew, eh = wv * k, hv * k
        perim, area = 2 * (ew + eh), ew * eh

        px_s = min((w - 100) / 24, (h - 85) / 16)
        rw = min(w - 60, ew * px_s)
        rh = min(h - 80, eh * px_s)
        rx, ry = (w - rw) / 2, (h - rh) / 2 + 12

        canvas.create_rectangle(rx, ry, rx + rw, ry + rh, fill="#172554", outline=COLORS["accent_blue"], width=2)
        if k > 1:
            for i in range(1, k):
                vx = rx + (rw / k) * i
                canvas.create_line(vx, ry, vx, ry + rh, fill=COLORS["accent_amber"], dash=(3, 3))
                hy = ry + (rh / k) * i
                canvas.create_line(rx, hy, rx + rw, hy, fill=COLORS["accent_amber"], dash=(3, 3))

        canvas.create_text(
            18, 20, anchor="w", fill=COLORS["text_main"], font=("Segoe UI", 11, "bold"),
            text=f"Lados: {ew:.0f} × {eh:.0f} (k={k})  |  Perímetro = {perim:.0f}  |  Área = {area:.0f}",
        )

    elif sim_type == "linear":
        _draw_grid(canvas, w, h, 24)
        m = float(p.get("m", 2))
        b = float(p.get("b", 0))
        mode = p.get("mode", "affine")
        ox, oy, u = 60, h - 38, 20

        canvas.create_line(ox, 16, ox, h - 16, fill=COLORS["text_sub"], width=2)
        canvas.create_line(28, oy, w - 20, oy, fill=COLORS["text_sub"], width=2)

        pts = []
        if mode == "inverse":
            k = max(4, abs(m) * 4)
            x = 0.5
            while x <= 16:
                y = k / x
                py = oy - y * u
                if py >= 22:
                    pts.extend([ox + x * u, py])
                x += 0.25
            if len(pts) >= 4:
                canvas.create_line(*pts, fill=COLORS["accent_amber"], width=3, smooth=True)
            canvas.create_text(74, 22, anchor="w", fill=COLORS["text_main"], font=("Segoe UI", 11, "bold"), text=f"Proporcionalidad Inversa: x · y = {k:.0f}  ⇒  y = {k:.0f} / x")
        else:
            for x in range(0, 17):
                y = m * x + b
                pts.extend([ox + x * u, oy - y * u])
            canvas.create_line(*pts, fill=COLORS["accent_blue"], width=3)
            iy = oy - b * u
            canvas.create_oval(ox - 4, iy - 4, ox + 4, iy + 4, fill=COLORS["accent_green"], outline="")
            sign = f"+ {b:.0f}" if b >= 0 else f"- {abs(b):.0f}"
            canvas.create_text(74, 22, anchor="w", fill=COLORS["text_main"], font=("Segoe UI", 11, "bold"), text=f"Modelo: f(x) = {m:.0f}x {sign}   |   Intercepto Y: (0, {b:.0f})")

    elif sim_type == "equation":
        a, b = int(p.get("a", 2)), int(p.get("b", 4))
        c, d = int(p.get("c", 0)), int(p.get("d", 14))
        xt = int(p.get("x_test", 5))
        left_v = a * xt + b
        right_v = c * xt + d
        diff = left_v - right_v
        balanced = diff == 0
        tilt = max(-24, min(24, diff * 2.5))

        cx, cy = w / 2, h / 2 + 28
        canvas.create_polygon(cx - 26, h - 20, cx + 26, h - 20, cx, cy, fill="#475569", outline="")
        lx, ly = cx - 140, cy - tilt
        rx, ry = cx + 140, cy + tilt
        beam_col = COLORS["accent_green"] if balanced else COLORS["accent_amber"]
        canvas.create_line(lx, ly, rx, ry, fill=beam_col, width=5)

        canvas.create_rectangle(lx - 52, ly - 38, lx + 52, ly - 4, fill=COLORS["bg_panel"], outline=COLORS["accent_blue"], width=2)
        canvas.create_text(lx, ly - 21, fill=COLORS["text_main"], font=("Segoe UI", 10, "bold"), text=f"{a}x + {b} = {left_v}")

        r_lbl = f"{c}x + {d}" if c > 0 else f"{d}"
        canvas.create_rectangle(rx - 52, ry - 38, rx + 52, ry - 4, fill=COLORS["bg_panel"], outline=COLORS["accent_purple"], width=2)
        canvas.create_text(rx, ry - 21, fill=COLORS["text_main"], font=("Segoe UI", 10, "bold"), text=f"{r_lbl} = {right_v}")

        msg = f"¡EQUILIBRIO PERFECTO! Solución: x = {xt}" if balanced else f"Prueba x = {xt} → Izquierda ({left_v}) vs. Derecha ({right_v})"
        canvas.create_text(18, 22, anchor="w", fill=beam_col, font=("Segoe UI", 11, "bold"), text=msg)

    elif sim_type == "statistics":
        vals = [int(p.get(f"d{i}", i * 2 + 2)) for i in range(1, 6)]
        s = sum(vals)
        mean = round(s / 5, 2)
        mx = max(15, max(vals))
        bottom, top = h - 34, 44
        ch = bottom - top
        bw = 44
        sx = (w - 5 * (bw + 16)) / 2

        for idx, v in enumerate(vals):
            bh = (v / mx) * ch
            bx = sx + idx * (bw + 16)
            by = bottom - bh
            canvas.create_rectangle(bx, by, bx + bw, bottom, fill=COLORS["accent_primary"], outline="")
            canvas.create_text(bx + bw / 2, by - 9, fill=COLORS["text_main"], font=("Segoe UI", 10, "bold"), text=str(v))
            canvas.create_text(bx + bw / 2, bottom + 14, fill=COLORS["text_sub"], font=("Segoe UI", 9), text=f"D{idx + 1}")

        my = bottom - (mean / mx) * ch
        canvas.create_line(24, my, w - 24, my, fill=COLORS["accent_green"], dash=(5, 4), width=2)
        canvas.create_text(18, 20, anchor="w", fill=COLORS["accent_green"], font=("Segoe UI", 11, "bold"), text=f"Datos: {vals}   |   Suma = {s}   |   Media = {mean}")


def _draw_grid(canvas: tk.Canvas, w: int, h: int, step: int):
    for x in range(0, w, step):
        canvas.create_line(x, 0, x, h, fill="#172033")
    for y in range(0, h, step):
        canvas.create_line(0, y, w, y, fill="#172033")


def get_controls_spec(sim_type: str, p: dict):
    specs = {
        "proportion": [
            ("numerator", "Numerador (a)", 1, 20, p.get("numerator", 3)),
            ("denominator", "Denominador (b)", 1, 20, p.get("denominator", 4)),
            ("total", "Magnitud Total", 20, 200, p.get("total", 80)),
        ],
        "triangle": [
            ("base", "Base (cm)", 4, 16, p.get("base", 10)),
            ("height", "Altura (cm)", 2, 10, p.get("height", 6)),
            ("apex_offset", "Desplazar Vértice", -6, 6, p.get("apex_offset", 0)),
        ],
        "rectangle": [
            ("width", "Largo Base", 2, 12, p.get("width", 6)),
            ("height", "Ancho Base", 2, 10, p.get("height", 4)),
            ("scale", "Factor Escala (k)", 1, 3, p.get("scale", 1)),
        ],
        "linear": [
            ("m", "Pendiente / Constante (m o k)", 1, 8, p.get("m", 2)),
            ("b", "Intercepto Y (b)", -4, 8, p.get("b", 0)),
        ],
        "equation": [
            ("x_test", "Valor de Prueba (x)", 0, 15, p.get("x_test", 5)),
        ],
        "statistics": [
            ("d1", "Dato 1", 1, 20, p.get("d1", 4)),
            ("d2", "Dato 2", 1, 20, p.get("d2", 6)),
            ("d3", "Dato 3", 1, 20, p.get("d3", 8)),
            ("d4", "Dato 4", 1, 20, p.get("d4", 10)),
            ("d5", "Dato 5", 1, 20, p.get("d5", 12)),
        ],
    }
    return specs.get(sim_type, [])


# --------------------------------------------------------------------------
# 6. APLICACIÓN PRINCIPAL TKINTER (LOGIN + DASHBOARD + MODALES)
# --------------------------------------------------------------------------
class GeoMathTechApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("GeoMath Tech · Plataforma Interactiva DBA MEN (Python)")
        self.root.geometry("920x720")
        self.root.minsize(720, 580)
        self.root.configure(bg=COLORS["bg_dark"])

        self.state = {
            "user": None,
            "xp": 0,
            "mastered_ids": [],
            "calibrated": False,
            "cal_score": 0,
            "cal_total": 3,
            "sound": True,
        }
        self.load_state()

        self.main_container = tk.Frame(self.root, bg=COLORS["bg_dark"])
        self.main_container.pack(fill="both", expand=True)

        if self.state["user"]:
            self.show_dashboard()
        else:
            self.show_login()

    def play_fx(self, kind: str):
        if not self.state["sound"]:
            return
        try:
            if winsound:
                if kind == "success":
                    winsound.Beep(660, 90)
                    winsound.Beep(880, 120)
                elif kind == "error":
                    winsound.Beep(240, 160)
                else:
                    winsound.Beep(520, 45)
            else:
                self.root.bell()
        except Exception:
            pass

    def save_state(self):
        try:
            with open(STATE_FILE, "w", encoding="utf-8") as f:
                json.dump(self.state, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    def load_state(self):
        if os.path.exists(STATE_FILE):
            try:
                with open(STATE_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self.state.update(data)
            except Exception:
                pass

    def clear_main(self):
        for w in self.main_container.winfo_children():
            w.destroy()

    # ---------------------- VISTA DE INICIO DE SESIÓN ----------------------
    def show_login(self):
        self.clear_main()
        card = tk.Frame(self.main_container, bg=COLORS["bg_card"], bd=1, relief="solid", padx=32, pady=28)
        card.place(relx=0.5, rely=0.5, anchor="center", width=440)

        badge = tk.Label(card, text="Σ", bg=COLORS["accent_primary"], fg="white", font=("Segoe UI", 22, "bold"), width=3)
        badge.pack(pady=(0, 10))

        tk.Label(card, text="GeoMath Tech", bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 20, "bold")).pack()
        tk.Label(card, text="Plataforma Interactiva · Estándares DBA MEN", bg=COLORS["bg_card"], fg=COLORS["text_sub"], font=("Segoe UI", 10)).pack(pady=(2, 18))

        tk.Label(card, text="Nombre del Estudiante:", bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 10, "bold")).pack(anchor="w")
        name_var = tk.StringVar(value="jhojan pasachoa")
        name_entry = tk.Entry(card, textvariable=name_var, bg=COLORS["bg_panel"], fg=COLORS["text_main"], insertbackground="white", font=("Segoe UI", 11), relief="flat")
        name_entry.pack(fill="x", ipady=7, pady=(4, 12))

        tk.Label(card, text="Grado Escolar:", bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 10, "bold")).pack(anchor="w")
        grade_var = tk.StringVar(value="6°")
        grade_box = ttk.Combobox(card, textvariable=grade_var, values=["6°", "7°", "8°", "9°", "10°", "11°"], state="readonly", font=("Segoe UI", 11))
        grade_box.pack(fill="x", ipady=5, pady=(4, 12))

        tk.Label(card, text="Grupo / Curso:", bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 10, "bold")).pack(anchor="w")
        group_var = tk.StringVar(value="Grupo General")
        group_entry = tk.Entry(card, textvariable=group_var, bg=COLORS["bg_panel"], fg=COLORS["text_main"], insertbackground="white", font=("Segoe UI", 11), relief="flat")
        group_entry.pack(fill="x", ipady=7, pady=(4, 20))

        def submit():
            name = name_var.get().strip() or "Estudiante"
            self.state["user"] = {"name": name, "grade": grade_var.get(), "group": group_var.get().strip() or "Grupo General"}
            self.play_fx("success")
            self.save_state()
            self.show_dashboard()

        tk.Button(
            card, text="Ingresar a mi Ruta de Aprendizaje →", command=submit,
            bg=COLORS["accent_green"], fg="#042f2e", font=("Segoe UI", 11, "bold"),
            relief="flat", cursor="hand2", pady=10,
        ).pack(fill="x")

    # ---------------------- VISTA PRINCIPAL (DASHBOARD) ----------------------
    def show_dashboard(self):
        self.clear_main()
        user = self.state["user"]
        grade = user["grade"]
        route = GRADE_ROUTES.get(grade, GRADE_ROUTES["6°"])
        route_modules = [m for mid in route["module_ids"] for m in MODULES if m["id"] == mid]

        wrapper = tk.Frame(self.main_container, bg=COLORS["bg_dark"], padx=24, pady=16)
        wrapper.pack(fill="both", expand=True)

        # Barra superior
        topbar = tk.Frame(wrapper, bg=COLORS["bg_card"], padx=16, pady=12)
        topbar.pack(fill="x", pady=(0, 12))

        tk.Label(topbar, text="Σ", bg=COLORS["accent_primary"], fg="white", font=("Segoe UI", 15, "bold"), width=3).pack(side="left", padx=(0, 10))
        title_box = tk.Frame(topbar, bg=COLORS["bg_card"])
        title_box.pack(side="left")
        tk.Label(title_box, text="GeoMath Tech", bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 13, "bold")).pack(anchor="w")
        tk.Label(title_box, text=f"{user['name']} · Grado {grade}", bg=COLORS["bg_card"], fg=COLORS["text_sub"], font=("Segoe UI", 9)).pack(anchor="w")

        # Controles derechos
        btns = tk.Frame(topbar, bg=COLORS["bg_card"])
        btns.pack(side="right")

        tk.Label(btns, text="● Guardado Local", bg=COLORS["accent_green_bg"], fg=COLORS["accent_green"], font=("Segoe UI", 9, "bold"), padx=10, pady=4).pack(side="left", padx=4)

        def toggle_sound():
            self.state["sound"] = not self.state["sound"]
            self.save_state()
            self.show_dashboard()

        tk.Button(btns, text="🔊" if self.state["sound"] else "🔇", command=toggle_sound, bg=COLORS["bg_panel"], fg="white", relief="flat", padx=8, pady=4, cursor="hand2").pack(side="left", padx=4)
        tk.Label(btns, text=f"⚡ {self.state['xp']}", bg=COLORS["bg_panel"], fg=COLORS["accent_amber"], font=("Segoe UI", 10, "bold"), padx=10, pady=4).pack(side="left", padx=4)

        def cycle_grade():
            order = ["6°", "7°", "8°", "9°", "10°", "11°"]
            idx = order.index(grade) if grade in order else 0
            self.state["user"]["grade"] = order[(idx + 1) % len(order)]
            self.play_fx("click")
            self.save_state()
            self.show_dashboard()

        tk.Button(btns, text=grade, command=cycle_grade, bg=COLORS["accent_primary"], fg="white", font=("Segoe UI", 10, "bold"), relief="flat", padx=10, pady=4, cursor="hand2").pack(side="left", padx=4)

        def logout():
            self.state["user"] = None
            self.save_state()
            self.show_login()

        tk.Button(btns, text="Salir", command=logout, bg="#7f1d1d", fg="#fecaca", font=("Segoe UI", 9, "bold"), relief="flat", padx=10, pady=4, cursor="hand2").pack(side="left", padx=(6, 0))

        # Tarjeta de bienvenida y Lab Abierto
        welcome = tk.Frame(wrapper, bg=COLORS["bg_card"], padx=18, pady=14)
        welcome.pack(fill="x", pady=(0, 10))

        w_left = tk.Frame(welcome, bg=COLORS["bg_card"])
        w_left.pack(side="left")
        tk.Label(w_left, text=f"Hola, {user['name']}", bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 15, "bold")).pack(anchor="w")
        tk.Label(w_left, text=f"Grado {grade} · {user['group']} · Intentos ilimitados", bg=COLORS["bg_card"], fg=COLORS["text_sub"], font=("Segoe UI", 9)).pack(anchor="w")

        w_right = tk.Frame(welcome, bg=COLORS["bg_card"])
        w_right.pack(side="right")
        mastered_grade = sum(1 for m in route_modules if m["id"] in self.state["mastered_ids"])
        tk.Label(w_right, text=f"🏆 {mastered_grade}/{len(route_modules)}", bg=COLORS["bg_panel"], fg=COLORS["accent_amber"], font=("Segoe UI", 10, "bold"), padx=12, pady=6).pack(side="left", padx=6)
        tk.Button(w_right, text="🧪 Lab Abierto", command=self.open_lab_window, bg=COLORS["accent_primary"], fg="white", font=("Segoe UI", 10, "bold"), relief="flat", padx=14, pady=6, cursor="hand2").pack(side="left")

        # Banner de calibración
        cal_bar = tk.Frame(wrapper, bg="#052e16", padx=16, pady=10)
        cal_bar.pack(fill="x", pady=(0, 12))
        cal_msg = (
            f"🧭 Ruta sugerida tras calibración: {self.state['cal_score']}/{self.state['cal_total']} micro-retos."
            if self.state["calibrated"]
            else f"🧭 Diagnóstico disponible para Grado {grade}. Realiza la calibración o inicia desde el Módulo 1."
        )
        tk.Label(cal_bar, text=cal_msg, bg="#052e16", fg="#a7f3d0", font=("Segoe UI", 9, "bold")).pack(side="left")
        tk.Button(cal_bar, text="Recalibrar", command=self.open_calibration_window, bg=COLORS["bg_panel"], fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=4, cursor="hand2").pack(side="right")

        # Contenedor con scroll para la ruta y los módulos
        route_box = tk.Frame(wrapper, bg=COLORS["bg_card"], padx=18, pady=14)
        route_box.pack(fill="both", expand=True)

        badges = tk.Frame(route_box, bg=COLORS["bg_card"])
        badges.pack(anchor="w", pady=(0, 6))
        tk.Label(badges, text=f"Grado {grade}", bg=COLORS["accent_primary"], fg="white", font=("Segoe UI", 8, "bold"), padx=8, pady=2).pack(side="left", padx=(0, 6))
        tk.Label(badges, text=route["badge"], bg=COLORS["bg_panel"], fg=COLORS["accent_blue"], font=("Segoe UI", 8, "bold"), padx=8, pady=2).pack(side="left")

        tk.Label(route_box, text=route["title"], bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 14, "bold")).pack(anchor="w")
        tk.Label(route_box, text=f"Propósito de la ruta: {route['purpose']}", bg=COLORS["bg_card"], fg=COLORS["text_sub"], font=("Segoe UI", 9), wraplength=820, justify="left").pack(anchor="w", pady=(2, 12))

        canvas = tk.Canvas(route_box, bg=COLORS["bg_card"], highlightthickness=0)
        scrollbar = ttk.Scrollbar(route_box, orient="vertical", command=canvas.yview)
        list_frame = tk.Frame(canvas, bg=COLORS["bg_card"])

        win_id = canvas.create_window((0, 0), window=list_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        list_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(win_id, width=e.width))

        def _on_wheel(event):
            if canvas.winfo_exists():
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", _on_wheel)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for idx, mod in enumerate(route_modules, start=1):
            is_done = mod["id"] in self.state["mastered_ids"]
            card_bg = "#064e3b" if is_done else COLORS["bg_panel"]
            m_card = tk.Frame(list_frame, bg=card_bg, padx=14, pady=12, cursor="hand2")
            m_card.pack(fill="x", pady=5)

            icon_bg = COLORS["accent_green"] if is_done else COLORS["accent_primary"]
            icon = tk.Label(m_card, text="✓" if is_done else str(idx), bg=icon_bg, fg="#042f2e" if is_done else "white", font=("Segoe UI", 11, "bold"), width=3, height=1)
            icon.pack(side="left", padx=(0, 12))

            info = tk.Frame(m_card, bg=card_bg)
            info.pack(side="left", fill="x", expand=True)
            tk.Label(info, text=f"{mod['dba']} · {mod['topic']} · +{mod['xp']} XP", bg=card_bg, fg=COLORS["accent_green"] if is_done else COLORS["accent_blue"], font=("Segoe UI", 8, "bold")).pack(anchor="w")
            tk.Label(info, text=mod["title"], bg=card_bg, fg=COLORS["text_main"], font=("Segoe UI", 11, "bold")).pack(anchor="w")
            sub_txt = "Dominado · Pulsa para practicar nueva variante" if is_done else "Disponible · Pulsa para explorar en 3 fases"
            tk.Label(info, text=sub_txt, bg=card_bg, fg=COLORS["text_sub"], font=("Segoe UI", 9)).pack(anchor="w")

            for w_item in (m_card, icon, info, *info.winfo_children()):
                w_item.bind("<Button-1>", lambda _e, m=mod: self.open_module_window(m))

    # ---------------------- VENTANA DE MÓDULO (3 FASES) ----------------------
    def open_module_window(self, mod: dict):
        self.play_fx("click")
        win = tk.Toplevel(self.root)
        win.title(mod["title"])
        win.geometry("820x740")
        win.configure(bg=COLORS["bg_card"])
        win.transient(self.root)

        sim_params = dict(mod["default_params"])
        challenge = {"data": mod["challenge_fn"]()}

        container = tk.Frame(win, bg=COLORS["bg_card"], padx=20, pady=16)
        container.pack(fill="both", expand=True)

        # Cabecera
        hdr = tk.Frame(container, bg=COLORS["bg_card"])
        hdr.pack(fill="x", pady=(0, 10))
        tk.Label(hdr, text=f"{mod['dba']} · {mod['topic']} · +{mod['xp']} XP", bg=COLORS["bg_card"], fg=COLORS["accent_blue"], font=("Segoe UI", 9, "bold")).pack(anchor="w")
        tk.Label(hdr, text=mod["title"], bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 15, "bold")).pack(anchor="w")

        # Fase 1: Duval
        f1 = tk.Frame(container, bg=COLORS["bg_panel"], padx=14, pady=10)
        f1.pack(fill="x", pady=(0, 10))
        tk.Label(f1, text="Fase 1 · Comprensión Conceptual y Registros de Duval", bg=COLORS["bg_panel"], fg=COLORS["accent_green"], font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(f1, text=mod["concept"], bg=COLORS["bg_panel"], fg=COLORS["text_main"], font=("Segoe UI", 9), wraplength=750, justify="left").pack(anchor="w", pady=(2, 6))

        reg_row = tk.Frame(f1, bg=COLORS["bg_panel"])
        reg_row.pack(fill="x")
        for title_r, key_r, col_r in [
            ("Numérico", "numeric", COLORS["accent_blue"]),
            ("Geométrico", "geometric", COLORS["accent_green"]),
            ("Verbal", "verbal", COLORS["accent_amber"]),
        ]:
            box = tk.Frame(reg_row, bg=COLORS["bg_dark"], padx=8, pady=6)
            box.pack(side="left", fill="both", expand=True, padx=3)
            tk.Label(box, text=title_r, bg=COLORS["bg_dark"], fg=col_r, font=("Segoe UI", 8, "bold")).pack(anchor="w")
            tk.Label(box, text=mod["duval"][key_r], bg=COLORS["bg_dark"], fg=COLORS["text_main"], font=("Segoe UI", 8), wraplength=220, justify="left").pack(anchor="w")

        # Simulador Canvas 2D
        sim_box = tk.Frame(container, bg=COLORS["bg_dark"], padx=10, pady=8)
        sim_box.pack(fill="x", pady=(0, 10))
        sim_canvas = tk.Canvas(sim_box, height=220, bg=COLORS["bg_dark"], highlightthickness=0)
        sim_canvas.pack(fill="x")
        sim_canvas.bind("<Configure>", lambda _e: render_simulation(sim_canvas, mod["sim_type"], sim_params))

        sliders_frame = tk.Frame(sim_box, bg=COLORS["bg_dark"])
        sliders_frame.pack(fill="x", pady=(6, 0))
        for key, lbl, mn, mx, val in get_controls_spec(mod["sim_type"], sim_params):
            col_f = tk.Frame(sliders_frame, bg=COLORS["bg_dark"])
            col_f.pack(side="left", fill="x", expand=True, padx=6)
            tk.Label(col_f, text=lbl, bg=COLORS["bg_dark"], fg=COLORS["text_sub"], font=("Segoe UI", 8, "bold")).pack(anchor="w")
            sc = tk.Scale(
                col_f, from_=mn, to=mx, orient="horizontal", bg=COLORS["bg_dark"], fg=COLORS["accent_blue"],
                highlightthickness=0, troughcolor=COLORS["bg_panel"],
                command=lambda v, k=key: (sim_params.update({k: float(v)}), render_simulation(sim_canvas, mod["sim_type"], sim_params)),
            )
            sc.set(val)
            sc.pack(fill="x")

        # Fase 2: Micro-Chequeo
        f2 = tk.Frame(container, bg=COLORS["bg_panel"], padx=14, pady=10)
        f2.pack(fill="x", pady=(0, 10))
        tk.Label(f2, text="Fase 2 · Micro-Chequeo Conceptual", bg=COLORS["bg_panel"], fg=COLORS["accent_amber"], font=("Segoe UI", 10, "bold")).pack(anchor="w")
        tk.Label(f2, text=mod["micro_check"]["question"], bg=COLORS["bg_panel"], fg=COLORS["text_main"], font=("Segoe UI", 9)).pack(anchor="w", pady=(2, 6))

        mc_fb = tk.Label(f2, text="", bg=COLORS["bg_panel"], fg=COLORS["accent_green"], font=("Segoe UI", 9, "bold"))
        opt_row = tk.Frame(f2, bg=COLORS["bg_panel"])
        opt_row.pack(fill="x")

        def check_mc(idx):
            if idx == mod["micro_check"]["correct"]:
                self.play_fx("success")
                mc_fb.configure(fg=COLORS["accent_green"], text=f"✓ {mod['micro_check']['feedback']}")
            else:
                self.play_fx("error")
                mc_fb.configure(fg=COLORS["accent_red"], text="✕ Revisa los registros de Duval e intenta otra opción.")

        for idx, opt_text in enumerate(mod["micro_check"]["options"]):
            tk.Button(
                opt_row, text=opt_text, command=lambda i=idx: check_mc(i),
                bg=COLORS["bg_dark"], fg=COLORS["text_main"], font=("Segoe UI", 9),
                relief="flat", padx=10, pady=5, cursor="hand2",
            ).pack(side="left", fill="x", expand=True, padx=3)
        mc_fb.pack(anchor="w", pady=(6, 0))

        # Fase 3: Reto Práctico Parametrizado
        f3 = tk.Frame(container, bg=COLORS["bg_panel"], padx=14, pady=10)
        f3.pack(fill="x")
        f3_top = tk.Frame(f3, bg=COLORS["bg_panel"])
        f3_top.pack(fill="x")
        tk.Label(f3_top, text=f"Fase 3 · Reto Práctico de Validación (+{mod['xp']} XP)", bg=COLORS["bg_panel"], fg=COLORS["accent_blue"], font=("Segoe UI", 10, "bold")).pack(side="left")

        prompt_lbl = tk.Label(f3, text=challenge["data"]["prompt"], bg=COLORS["bg_panel"], fg=COLORS["text_main"], font=("Segoe UI", 10), wraplength=750, justify="left")
        prompt_lbl.pack(anchor="w", pady=(4, 8))

        ans_row = tk.Frame(f3, bg=COLORS["bg_panel"])
        ans_row.pack(fill="x")
        ans_var = tk.StringVar()
        ans_entry = tk.Entry(ans_row, textvariable=ans_var, bg=COLORS["bg_dark"], fg="white", insertbackground="white", font=("Segoe UI", 11), relief="flat", width=22)
        ans_entry.pack(side="left", ipady=6, padx=(0, 8))
        unit_lbl = tk.Label(ans_row, text=challenge["data"]["unit"], bg=COLORS["bg_panel"], fg=COLORS["text_sub"], font=("Segoe UI", 10))
        unit_lbl.pack(side="left", padx=(0, 12))

        res_lbl = tk.Label(f3, text="", bg=COLORS["bg_panel"], fg=COLORS["accent_green"], font=("Segoe UI", 9, "bold"), wraplength=750, justify="left")

        def new_variant():
            self.play_fx("click")
            challenge["data"] = mod["challenge_fn"]()
            prompt_lbl.configure(text=challenge["data"]["prompt"])
            unit_lbl.configure(text=challenge["data"]["unit"])
            ans_var.set("")
            res_lbl.configure(text="")

        def validate_answer():
            raw = ans_var.get().strip().replace(",", ".")
            try:
                val = float(raw)
            except ValueError:
                res_lbl.configure(fg=COLORS["accent_amber"], text="Ingresa un número válido para validar.")
                return

            ch = challenge["data"]
            if abs(val - ch["answer"]) <= 0.05:
                self.play_fx("success")
                first = mod["id"] not in self.state["mastered_ids"]
                if first:
                    self.state["mastered_ids"].append(mod["id"])
                    self.state["xp"] += mod["xp"]
                else:
                    self.state["xp"] += 10
                self.save_state()
                self.show_dashboard()
                gain = mod["xp"] if first else 10
                res_lbl.configure(fg=COLORS["accent_green"], text=f"✓ ¡Excelente! (+{gain} XP) · {ch['explanation']}")
            else:
                self.play_fx("error")
                res_lbl.configure(fg=COLORS["accent_red"], text=f"✕ Incorrecto. Pista: {ch['hint']}")

        tk.Button(ans_row, text="Validar Respuesta", command=validate_answer, bg=COLORS["accent_green"], fg="#042f2e", font=("Segoe UI", 10, "bold"), relief="flat", padx=14, pady=6, cursor="hand2").pack(side="left", padx=4)
        tk.Button(ans_row, text="💡 Pista", command=lambda: res_lbl.configure(fg=COLORS["accent_amber"], text=f"💡 Pista: {challenge['data']['hint']}"), bg=COLORS["bg_dark"], fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=10, pady=6, cursor="hand2").pack(side="left", padx=4)
        tk.Button(f3_top, text="↻ Nueva Variante", command=new_variant, bg=COLORS["bg_dark"], fg="white", font=("Segoe UI", 8, "bold"), relief="flat", padx=10, pady=3, cursor="hand2").pack(side="right")

        res_lbl.pack(anchor="w", pady=(8, 0))

    # ---------------------- VENTANA DE LAB ABIERTO ----------------------
    def open_lab_window(self):
        self.play_fx("click")
        win = tk.Toplevel(self.root)
        win.title("Laboratorio Matemático Abierto · GeoMath Tech")
        win.geometry("760x500")
        win.configure(bg=COLORS["bg_card"])
        win.transient(self.root)

        labs = [
            ("proportion", "Razones y %", {"numerator": 3, "denominator": 4, "total": 100}),
            ("triangle", "Triángulo Dinámico", {"base": 10, "height": 6, "apex_offset": 0}),
            ("rectangle", "Rectángulo y Escala", {"width": 6, "height": 4, "scale": 1}),
            ("linear", "Función Lineal", {"m": 2, "b": 1, "mode": "affine"}),
            ("equation", "Balanza Algebraica", {"a": 2, "b": 4, "c": 0, "d": 14, "x_test": 5}),
            ("statistics", "Estadística", {"d1": 5, "d2": 8, "d3": 10, "d4": 12, "d5": 15}),
        ]

        body = tk.Frame(win, bg=COLORS["bg_card"], padx=18, pady=14)
        body.pack(fill="both", expand=True)

        tabs = tk.Frame(body, bg=COLORS["bg_card"])
        tabs.pack(fill="x", pady=(0, 10))

        sim_canvas = tk.Canvas(body, height=260, bg=COLORS["bg_dark"], highlightthickness=0)
        sim_canvas.pack(fill="x")

        ctrl_box = tk.Frame(body, bg=COLORS["bg_card"])
        ctrl_box.pack(fill="x", pady=(10, 0))

        def load_lab(sim_type, defaults):
            params = dict(defaults)
            for w in ctrl_box.winfo_children():
                w.destroy()
            render_simulation(sim_canvas, sim_type, params)
            for key, lbl, mn, mx, val in get_controls_spec(sim_type, params):
                col = tk.Frame(ctrl_box, bg=COLORS["bg_card"])
                col.pack(side="left", fill="x", expand=True, padx=6)
                tk.Label(col, text=lbl, bg=COLORS["bg_card"], fg=COLORS["text_sub"], font=("Segoe UI", 9, "bold")).pack(anchor="w")
                sc = tk.Scale(
                    col, from_=mn, to=mx, orient="horizontal", bg=COLORS["bg_card"], fg=COLORS["accent_blue"],
                    highlightthickness=0, troughcolor=COLORS["bg_panel"],
                    command=lambda v, k=key: (params.update({k: float(v)}), render_simulation(sim_canvas, sim_type, params)),
                )
                sc.set(val)
                sc.pack(fill="x")

        for stype, sname, sdef in labs:
            tk.Button(
                tabs, text=sname, command=lambda t=stype, d=sdef: load_lab(t, d),
                bg=COLORS["bg_panel"], fg="white", font=("Segoe UI", 9, "bold"),
                relief="flat", padx=10, pady=6, cursor="hand2",
            ).pack(side="left", padx=3)

        load_lab(labs[0][0], labs[0][2])

    # ---------------------- VENTANA DE CALIBRACIÓN ----------------------
    def open_calibration_window(self):
        self.play_fx("click")
        grade = self.state["user"]["grade"]
        questions = CALIBRATION_BANK.get(grade, CALIBRATION_BANK["6°"])

        win = tk.Toplevel(self.root)
        win.title(f"Calibración Diagnóstica · Grado {grade}")
        win.geometry("560x480")
        win.configure(bg=COLORS["bg_card"])
        win.transient(self.root)

        body = tk.Frame(win, bg=COLORS["bg_card"], padx=20, pady=16)
        body.pack(fill="both", expand=True)
        tk.Label(body, text=f"🧭 Calibración Diagnóstica · Grado {grade}", bg=COLORS["bg_card"], fg=COLORS["text_main"], font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 10))

        vars_list = []
        for idx, item in enumerate(questions):
            qbox = tk.Frame(body, bg=COLORS["bg_panel"], padx=12, pady=8)
            qbox.pack(fill="x", pady=5)
            tk.Label(qbox, text=f"{idx + 1}. {item['q']}", bg=COLORS["bg_panel"], fg=COLORS["text_main"], font=("Segoe UI", 9, "bold")).pack(anchor="w")
            v = tk.IntVar(value=-1)
            vars_list.append(v)
            row = tk.Frame(qbox, bg=COLORS["bg_panel"])
            row.pack(fill="x", pady=(4, 0))
            for o_idx, opt in enumerate(item["options"]):
                tk.Radiobutton(
                    row, text=opt, variable=v, value=o_idx, bg=COLORS["bg_panel"], fg=COLORS["text_main"],
                    selectcolor=COLORS["bg_dark"], activebackground=COLORS["bg_panel"], font=("Segoe UI", 9),
                ).pack(side="left", expand=True)

        def save_cal():
            score = sum(1 for i, q in enumerate(questions) if vars_list[i].get() == q["correct"])
            self.state["calibrated"] = True
            self.state["cal_score"] = score
            self.state["cal_total"] = len(questions)
            self.play_fx("success")
            self.save_state()
            self.show_dashboard()
            win.destroy()

        tk.Button(body, text="Guardar Resultado de Calibración", command=save_cal, bg=COLORS["accent_green"], fg="#042f2e", font=("Segoe UI", 10, "bold"), relief="flat", pady=8, cursor="hand2").pack(fill="x", pady=(14, 0))


if __name__ == "__main__":
    app_root = tk.Tk()
    GeoMathTechApp(app_root)
    app_root.mainloop()