/**
 * ============================================================================
 * GEOMATH TECH v3.2 — PLATAFORMA INTERACTIVA DE APRENDIZAJE VISUAL Y MODELACIÓN
 * Autor y Desarrollador: Jhojan Sebastian Pasachoa
 * Marco Pedagógico: Estándares DBA MEN (Colombia) · Registros de Duval · 3 Fases
 * Arquitectura: Vanilla ES6+ · HTML5 Canvas 2D · PWA Offline-First · Firebase RTDB
 * ============================================================================
 */

"use strict";

/* --------------------------------------------------------------------------
 * 1. CONFIGURACIÓN DE NUBE (FIREBASE REALTIME DB) Y ALMACENAMIENTO LOCAL
 * -------------------------------------------------------------------------- */
const FIREBASE_CONFIG = {
  // Si ya tienes tu propia URL de Firebase Realtime Database, reemplázala aquí:
  databaseURL: "https://geomath-tech-default-rtdb.firebaseio.com",
  enabled: true
};

const STORAGE_KEY = "geomath_tech_state_v3_2";

const APP_STATE = {
  user: null, // { name, grade, group, uid }
  xp: 0,
  masteredIds: [],
  calibrated: false,
  calibrationScore: 0,
  calibrationTotal: 3,
  soundEnabled: true,
  syncStatus: "local", // "synced" | "local" | "offline"
  activeModule: null,
  activePhase: 1, // 1: Exploración Duval, 2: Micro-chequeo, 3: Reto Práctico
  activeChallenge: null,
  microCheckAnswered: false,
  labSimType: "proportion",
  simParams: {}
};

/* --------------------------------------------------------------------------
 * 2. RUTAS CURRICULARES POR GRADO (6.° Y 7.° AMPLIADOS A 7 MÓDULOS CADA UNO)
 * -------------------------------------------------------------------------- */
const GRADE_ROUTES = {
  "6°": {
    grade: "6°",
    badge: "Pensamiento Numérico, Espacial y Métrico",
    title: "Ruta 6.°: Proporcionalidad, Geometría Plana y Variación",
    purpose:
      "Domina la equivalencia entre razones, fracciones y porcentajes, analiza la invariancia de área y perímetro, e inicia la modelación con incógnitas y datos.",
    moduleIds: [
      "g6_prop_01",
      "g6_frac_dec_02",
      "g6_tri_01",
      "g6_rect_01",
      "g6_scale_05",
      "g6_stat_06",
      "g6_eq_07"
    ]
  },
  "7°": {
    grade: "7°",
    badge: "Pensamiento Variacional, Métrico y Aleatorio",
    title: "Ruta 7.°: Proporcionalidad, Álgebra Lineal y Modelación",
    purpose:
      "Conecta la proporcionalidad directa e inversa con ecuaciones de primer grado, funciones lineales, variación dimensional y análisis estadístico.",
    moduleIds: [
      "g7_prop_dir_01",
      "g7_eq_01",
      "g7_lin_01",
      "g7_prop_graph_04",
      "g7_area_var_05",
      "g7_tri_comp_06",
      "g7_stat_01"
    ]
  },
  "8°": {
    grade: "8°",
    badge: "Pensamiento Variacional y Geométrico",
    title: "Ruta 8.°: Expresiones Algebraicas y Geometría Analítica",
    purpose:
      "Modela fenómenos lineales mediante pendiente-intercepto y analiza relaciones métricas en polígonos y cuerpos.",
    moduleIds: ["g8_lin_01", "g8_eq_02"]
  },
  "9°": {
    grade: "9°",
    badge: "Pensamiento Variacional y Sistemas",
    title: "Ruta 9.°: Sistemas Lineales y Funciones",
    purpose:
      "Resuelve intersecciones de rectas y modela crecimiento proporcional y afín en el plano cartesiano.",
    moduleIds: ["g9_sys_01", "g9_stat_02"]
  },
  "10°": {
    grade: "10°",
    badge: "Pensamiento Métrico y Variacional",
    title: "Ruta 10.°: Razones Trigonométricas y Modelación",
    purpose:
      "Analiza proporciones en triángulos rectángulos y variación periódica en fenómenos físicos.",
    moduleIds: ["g10_trig_01", "g10_lin_02"]
  },
  "11°": {
    grade: "11°",
    badge: "Pensamiento Variacional y Aleatorio",
    title: "Ruta 11.°: Tasa de Cambio, Optimización y Probabilidad",
    purpose:
      "Interpreta razones de cambio instantáneas, optimización de áreas y probabilidad condicional.",
    moduleIds: ["g11_opt_01", "g11_prob_02"]
  }
};

/* --------------------------------------------------------------------------
 * 3. CATÁLOGO CURRICULAR COMPLETO (DBA MEN COLOMBIA)
 *    - Grado 6.°: 7 módulos completos
 *    - Grado 7.°: 7 módulos completos
 *    - Grados 8.° a 11.°: 2 módulos base por grado
 * -------------------------------------------------------------------------- */
const MODULES = [
  // =========================================================================
  // GRADO 6.° — ESTÁNDARES DBA MEN (7 MÓDULOS COMPLETOS)
  // =========================================================================
  {
    id: "g6_prop_01",
    grade: "6°",
    dba: "DBA 1, 2 y 3 · Grado 6.°",
    topic: "Razones y Porcentajes",
    xp: 55,
    title: "1. Razones, Proporciones y Porcentaje Visual",
    simType: "proportion",
    defaultSimParams: { numerator: 3, denominator: 4, total: 80 },
    lesson: {
      concept:
        "Una razón compara dos magnitudes mediante división (a/b). Cuando dos razones son equivalentes forman una proporción, y si el denominador de referencia es 100, expresan un porcentaje.",
      duvalRegisters: {
        numeric: "3/4 = 0.75 = 75%",
        geometric: "Cuadrícula de 100 unidades con 75 celdas sombreadas",
        verbal:
          "Tres de cada cuatro partes equivalen al setenta y cinco por ciento del total"
      },
      steps: [
        "Fase 1 (Exploración Visual): Modifica el numerador y denominador en el simulador y observa la cuadrícula porcentual.",
        "Fase 2 (Conversión de Registro): Relaciona la fracción simplificada con su decimal y porcentaje.",
        "Fase 3 (Validación): Resuelve el reto cuantitativo manteniendo la constante de proporcionalidad."
      ]
    },
    microCheck: {
      question:
        "Si en un laboratorio de 40 estudiantes el 35% trabaja con simuladores geométricos, ¿cuántos estudiantes son?",
      options: [
        "12 estudiantes",
        "14 estudiantes",
        "16 estudiantes",
        "18 estudiantes"
      ],
      correct: 1,
      feedback:
        "35% de 40 equivale a (35 / 100) × 40 = 0.35 × 40 = 14 estudiantes."
    },
    generateChallenge() {
      const bases = [20, 40, 50, 80, 120, 200];
      const percents = [15, 20, 25, 30, 40, 45, 60, 75];
      const total = bases[Math.floor(Math.random() * bases.length)];
      const pct = percents[Math.floor(Math.random() * percents.length)];
      const answer = Number(((total * pct) / 100).toFixed(2));
      return {
        prompt: `En un proyecto tecnológico se analizaron ${total} datos y el ${pct}% cumplió el criterio de precisión. ¿Cuántos datos cumplieron el criterio?`,
        answer,
        unit: "datos",
        hint: `Multiplica ${total} por ${pct} y divide el resultado entre 100.`,
        explanation: `Convertimos ${pct}% a decimal (${pct / 100}) y multiplicamos por el total: ${total} × ${pct / 100} = ${answer}.`,
        params: { total, pct }
      };
    }
  },

  {
    id: "g6_frac_dec_02",
    grade: "6°",
    dba: "DBA 1, 2 y 3 · Grado 6.°",
    topic: "Sistemas Numéricos",
    xp: 55,
    title: "2. Fracciones, Decimales y Densidad en la Recta",
    simType: "proportion",
    defaultSimParams: { numerator: 2, denominator: 5, total: 100 },
    lesson: {
      concept:
        "Los números racionales positivos admiten representaciones fraccionarias y decimales equivalentes. Entre dos racionales distintos siempre existe otro número racional (propiedad de densidad).",
      duvalRegisters: {
        numeric: "2/5 = 4/10 = 0.40 = 40%",
        geometric:
          "Segmento unitario particionado en décimos y centésimos equivalentes",
        verbal:
          "Dos quintos ocupa la misma posición métrica que cuatro décimos"
      },
      steps: [
        "Fase 1 (Exploración): Ajusta la razón a 2/5 o 3/8 y observa su expansión decimal exacta.",
        "Fase 2 (Conversión): Transforma fracciones con denominador 2, 4, 5, 8, 10 y 20 a decimal.",
        "Fase 3 (Validación): Aplica la fracción decimal equivalente sobre una magnitud física."
      ]
    },
    microCheck: {
      question:
        "¿Cuál número decimal se ubica exactamente en el punto medio entre 1.4 y 1.9?",
      options: ["1.55", "1.60", "1.65", "1.75"],
      correct: 2,
      feedback: "El punto medio es (1.4 + 1.9) / 2 = 3.3 / 2 = 1.65."
    },
    generateChallenge() {
      const pairs = [
        { num: 3, den: 4, dec: 0.75 },
        { num: 2, den: 5, dec: 0.4 },
        { num: 3, den: 5, dec: 0.6 },
        { num: 7, den: 10, dec: 0.7 },
        { num: 9, den: 20, dec: 0.45 },
        { num: 1, den: 8, dec: 0.125 }
      ];
      const item = pairs[Math.floor(Math.random() * pairs.length)];
      const mult = [20, 40, 80, 100][Math.floor(Math.random() * 4)];
      const answer = Number((item.dec * mult).toFixed(3));
      return {
        prompt: `Una barra de medición mide ${mult} cm. Si se toma una fracción equivalente a ${item.num}/${item.den} (${item.dec}) de su longitud, ¿cuántos centímetros mide la sección?`,
        answer,
        unit: "cm",
        hint: `Multiplica ${mult} por el equivalente decimal ${item.dec}.`,
        explanation: `${item.num}/${item.den} equivale al decimal ${item.dec}. Al operar ${mult} × ${item.dec} se obtiene ${answer} cm.`,
        params: { num: item.num, den: item.den, mult }
      };
    }
  },

  {
    id: "g6_tri_01",
    grade: "6°",
    dba: "DBA 4 y 5 · Grado 6.°",
    topic: "Área de Polígonos",
    xp: 60,
    title: "3. Área Dinámica del Triángulo e Invariancia",
    simType: "triangle",
    defaultSimParams: { base: 10, height: 6, apexOffset: 0 },
    lesson: {
      concept:
        "El área de cualquier triángulo es la mitad del producto de su base por su altura perpendicular: A = (b × h) / 2. Si el vértice superior se desplaza paralelo a la base, el área permanece invariante.",
      duvalRegisters: {
        numeric: "A = (10 cm × 6 cm) / 2 = 30 cm²",
        geometric:
          "Deformación de triángulo acutángulo a obtusángulo conservando b y h",
        verbal:
          "Triángulos con igual base e igual altura tienen exactamente la misma superficie"
      },
      steps: [
        "Fase 1 (Manipulación): Desliza el vértice superior horizontalmente y verifica que el área no cambia.",
        "Fase 2 (Modelación): Visualiza el rectángulo contenedor de área b × h.",
        "Fase 3 (Cálculo): Determina el área exacta de triángulos a partir de base y altura."
      ]
    },
    microCheck: {
      question:
        "Si un triángulo tiene base 10 cm y altura 6 cm, y movemos su vértice superior 5 cm hacia la derecha paralelamente a la base, ¿cuál es su nueva área?",
      options: ["15 cm²", "30 cm²", "35 cm²", "60 cm²"],
      correct: 1,
      feedback:
        "Por principio de Cavalieri, al conservar base (10 cm) y altura (6 cm), el área sigue siendo (10 × 6) / 2 = 30 cm²."
    },
    generateChallenge() {
      const b = (Math.floor(Math.random() * 10) + 4) * 2;
      const h = Math.floor(Math.random() * 11) + 4;
      const answer = (b * h) / 2;
      return {
        prompt: `Calcula el área de un triángulo cuya base mide ${b} cm y su altura perpendicular mide ${h} cm.`,
        answer,
        unit: "cm²",
        hint: `Aplica la fórmula A = (base × altura) / 2.`,
        explanation: `Multiplicamos base por altura (${b} × ${h} = ${b * h}) y dividimos entre 2: ${answer} cm².`,
        params: { base: b, height: h }
      };
    }
  },

  {
    id: "g6_rect_01",
    grade: "6°",
    dba: "DBA 4 y 5 · Grado 6.°",
    topic: "Perímetro y Área",
    xp: 65,
    title: "4. Perímetro vs. Área en Rectángulos",
    simType: "rectangle",
    defaultSimParams: { width: 8, height: 4, scale: 1 },
    lesson: {
      concept:
        "El perímetro mide el contorno lineal (P = 2b + 2h), mientras que el área mide la superficie interior (A = b × h). Dos rectángulos pueden tener el mismo perímetro y áreas muy distintas.",
      duvalRegisters: {
        numeric: "P = 2(8 + 2) = 20 cm vs. A = 8 × 2 = 16 cm²",
        geometric:
          "Comparación de rectángulo alargado (8×2) frente a cuadrado (5×5) de igual perímetro",
        verbal:
          "Entre todos los rectángulos de igual perímetro, el cuadrado encierra la máxima área"
      },
      steps: [
        "Fase 1 (Exploración): Modifica largo y ancho y observa el cambio independiente entre perímetro y área.",
        "Fase 2 (Registro Tabular): Identifica cómo la forma más compacta maximiza la superficie.",
        "Fase 3 (Resolución): Calcula perímetro o área en situaciones métricas."
      ]
    },
    microCheck: {
      question:
        "¿Cuál de estos rectángulos tiene un perímetro de 20 m y la mayor área posible?",
      options: ["9 m × 1 m", "8 m × 2 m", "6 m × 4 m", "5 m × 5 m"],
      correct: 3,
      feedback:
        "Todos tienen perímetro 20 m, pero 5 m × 5 m produce 25 m², superando a 24 m², 16 m² y 9 m²."
    },
    generateChallenge() {
      const b = Math.floor(Math.random() * 12) + 5;
      const h = Math.floor(Math.random() * 9) + 3;
      const askPerimeter = Math.random() > 0.5;
      const answer = askPerimeter ? 2 * (b + h) : b * h;
      return {
        prompt: askPerimeter
          ? `Un módulo rectangular mide ${b} m de largo por ${h} m de ancho. ¿Cuál es su perímetro total?`
          : `Un panel rectangular mide ${b} m de largo por ${h} m de ancho. ¿Cuál es su área?`,
        answer,
        unit: askPerimeter ? "m" : "m²",
        hint: askPerimeter
          ? "Suma los cuatro lados: 2 × (largo + ancho)."
          : "Multiplica largo × ancho.",
        explanation: askPerimeter
          ? `P = 2 × (${b} + ${h}) = 2 × ${b + h} = ${answer} m.`
          : `A = ${b} × ${h} = ${answer} m².`,
        params: { width: b, height: h }
      };
    }
  },

  {
    id: "g6_scale_05",
    grade: "6°",
    dba: "DBA 6 y 7 · Grado 6.°",
    topic: "Geometría y Plano Cartesiano",
    xp: 65,
    title: "5. Escalas, Semejanza y Transformaciones en el Plano",
    simType: "rectangle",
    defaultSimParams: { width: 4, height: 3, scale: 2 },
    lesson: {
      concept:
        "Aplicar un factor de escala k > 0 multiplica todas las dimensiones lineales por k, conservando los ángulos interiores y la forma de la figura (semejanza geométrica).",
      duvalRegisters: {
        numeric: "Factor k = 3: base 4 cm → 12 cm; altura 3 cm → 9 cm",
        geometric: "Homotecia positiva en cuadrícula métrica",
        verbal:
          "Al ampliar una figura por un factor k, su contorno crece k veces manteniendo su proporción"
      },
      steps: [
        "Fase 1 (Manipulación): Varía el factor de escala k en el simulador y compara figura original vs. escalada.",
        "Fase 2 (Conversión): Verifica que la razón entre lados homólogos permanece constante.",
        "Fase 3 (Aplicación): Calcula dimensiones reales a partir de factores de escala."
      ]
    },
    microCheck: {
      question:
        "Un plano arquitectónico está dibujado a escala 1 : 50. Si una pared mide 6 cm en el plano, ¿cuántos centímetros mide en la realidad?",
      options: ["56 cm", "150 cm", "300 cm", "600 cm"],
      correct: 2,
      feedback:
        "Cada 1 cm en el plano representa 50 cm reales: 6 × 50 = 300 cm (3 metros)."
    },
    generateChallenge() {
      const base = Math.floor(Math.random() * 8) + 3;
      const scale = [2, 3, 4, 5, 10][Math.floor(Math.random() * 5)];
      const answer = base * scale;
      return {
        prompt: `Una pieza geométrica de ${base} cm de lado se amplía con un factor de escala k = ${scale}. ¿Cuál será la nueva longitud de ese lado?`,
        answer,
        unit: "cm",
        hint: `Multiplica la longitud original (${base} cm) por el factor de escala (${scale}).`,
        explanation: `Al aplicar escala k = ${scale}, cada dimensión lineal se multiplica por ${scale}: ${base} × ${scale} = ${answer} cm.`,
        params: { base, scale }
      };
    }
  },

  {
    id: "g6_stat_06",
    grade: "6°",
    dba: "DBA 10 y 11 · Grado 6.°",
    topic: "Pensamiento Aleatorio",
    xp: 70,
    title: "6. Tablas de Frecuencia y Medidas de Tendencia Central",
    simType: "statistics",
    defaultSimParams: { d1: 4, d2: 6, d3: 8, d4: 10, d5: 12 },
    lesson: {
      concept:
        "La media aritmética reparte equitativamente la suma total de los datos; la mediana ubica el valor central ordenado y la moda identifica el dato de mayor frecuencia absoluta.",
      duvalRegisters: {
        numeric: "Datos: {4, 6, 8, 10, 12} → Media = 40/5 = 8; Mediana = 8",
        geometric: "Diagrama de barras con línea horizontal de equilibrio en la media",
        verbal:
          "La media nivela todas las barras a una misma altura promedio"
      },
      steps: [
        "Fase 1 (Visualización): Modifica las barras y observa cómo se desplaza la línea de media aritmética.",
        "Fase 2 (Organización): Ordena los datos de menor a mayor para extraer mediana y rango.",
        "Fase 3 (Cálculo): Determina el promedio exacto de un conjunto de mediciones."
      ]
    },
    microCheck: {
      question:
        "¿Cuál es la mediana del conjunto de datos desordenado: {14, 9, 21, 11, 15}?",
      options: ["11", "14", "15", "21"],
      correct: 1,
      feedback:
        "Al ordenar de menor a mayor: {9, 11, 14, 15, 21}, el dato central en la posición 3 es 14."
    },
    generateChallenge() {
      const m = Math.floor(Math.random() * 15) + 10;
      const d1 = Math.floor(Math.random() * 4) + 1;
      const d2 = Math.floor(Math.random() * 5) + 2;
      const values = [m - d2, m - d1, m, m + d1, m + d2];
      return {
        prompt: `Calcula la media aritmética (promedio) de las siguientes 5 mediciones: ${values.join(", ")}.`,
        answer: m,
        unit: "puntos",
        hint: "Suma los 5 valores y divide el total entre 5.",
        explanation: `La suma es ${values.reduce((a, b) => a + b, 0)}. Al dividir entre 5 datos se obtiene ${m}.`,
        params: { values }
      };
    }
  },

  {
    id: "g6_eq_07",
    grade: "6°",
    dba: "DBA 8 y 9 · Grado 6.°",
    topic: "Pensamiento Variacional",
    xp: 75,
    title: "7. Introducción a las Incógnitas y Equilibrio Numérico",
    simType: "equation",
    defaultSimParams: { a: 2, b: 4, c: 0, d: 14, xTest: 5 },
    lesson: {
      concept:
        "Una igualdad expresa equilibrio entre dos expresiones. Una letra (incógnita) representa un valor desconocido que mantiene balanceada la relación: si ax + b = d, entonces x = (d - b) / a.",
      duvalRegisters: {
        numeric: "2x + 4 = 14  ⇒  2x = 10  ⇒  x = 5",
        geometric: "Balanza de dos platillos en equilibrio horizontal",
        verbal:
          "Lo que se agrega o quita en un platillo debe aplicarse igual en el otro"
      },
      steps: [
        "Fase 1 (Exploración): Desliza el valor de prueba x hasta nivelar horizontalmente la balanza.",
        "Fase 2 (Conversión): Traduce el equilibrio físico a despeje por operaciones inversas.",
        "Fase 3 (Validación): Sustituye el valor hallado para comprobar que ambos lados coinciden."
      ]
    },
    microCheck: {
      question:
        "En una balanza equilibrada hay 3 cajas iguales de peso x más 4 kg en un lado, y 19 kg en el otro (3x + 4 = 19). ¿Cuánto pesa cada caja?",
      options: ["3 kg", "5 kg", "7 kg", "15 kg"],
      correct: 1,
      feedback:
        "Restamos 4 kg en ambos lados: 3x = 15. Dividimos entre 3: x = 5 kg."
    },
    generateChallenge() {
      const a = Math.floor(Math.random() * 4) + 2;
      const x = Math.floor(Math.random() * 11) + 3;
      const b = Math.floor(Math.random() * 12) + 2;
      const c = a * x + b;
      return {
        prompt: `Resuelve la igualdad manteniendo el equilibrio: ${a}x + ${b} = ${c}. ¿Cuál es el valor de x?`,
        answer: x,
        unit: "",
        hint: `Primero resta ${b} de ${c}, y luego divide el resultado entre ${a}.`,
        explanation: `${a}x = ${c} - ${b} = ${a * x}. Al dividir ${a * x} ÷ ${a}, obtenemos x = ${x}.`,
        params: { a, b, c }
      };
    }
  },

  // =========================================================================
  // GRADO 7.° — ESTÁNDARES DBA MEN (7 MÓDULOS COMPLETOS)
  // =========================================================================
  {
    id: "g7_prop_dir_01",
    grade: "7°",
    dba: "DBA 1 y 2 · Grado 7.°",
    topic: "Variación Proporcional",
    xp: 60,
    title: "1. Proporcionalidad Directa y Constante de Cambio",
    simType: "linear",
    defaultSimParams: { m: 2, b: 0, mode: "direct" },
    lesson: {
      concept:
        "Dos magnitudes son directamente proporcionales cuando su cociente y/x es constante (k). Su representación gráfica es una semirrecta que pasa por el origen (0, 0).",
      duvalRegisters: {
        numeric: "y / x = k  ⇒  y = k·x (si x = 4 y y = 28, k = 7)",
        geometric: "Recta creciente que parte exactamente del origen (0, 0)",
        verbal:
          "Si una magnitud se duplica o triplica, la otra cambia en exactamente la misma proporción"
      },
      steps: [
        "Fase 1 (Exploración): Varía la constante k (pendiente) manteniendo el intercepto b = 0.",
        "Fase 2 (Registro Tabular): Verifica que todos los pares (x, y) comparten el mismo cociente y/x.",
        "Fase 3 (Predicción): Usa la constante k para proyectar valores lejanos."
      ]
    },
    microCheck: {
      question:
        "Un vehículo eléctrico recorre 135 km con 3 cargas completas de batería bajo consumo constante. ¿Cuántos kilómetros recorrerá con 7 cargas?",
      options: ["270 km", "315 km", "345 km", "405 km"],
      correct: 1,
      feedback:
        "La constante es k = 135 / 3 = 45 km/carga. Con 7 cargas: 45 × 7 = 315 km."
    },
    generateChallenge() {
      const k = Math.floor(Math.random() * 12) + 4;
      const x1 = Math.floor(Math.random() * 4) + 2;
      const y1 = k * x1;
      const x2 = x1 + Math.floor(Math.random() * 5) + 3;
      const answer = k * x2;
      return {
        prompt: `En una relación directamente proporcional, cuando x = ${x1}, el valor es y = ${y1}. ¿Cuánto vale y cuando x = ${x2}?`,
        answer,
        unit: "unidades",
        hint: `Halla primero la constante k = ${y1} ÷ ${x1}, y luego multiplica k por ${x2}.`,
        explanation: `La constante de proporcionalidad es k = ${y1}/${x1} = ${k}. Para x = ${x2}, y = ${k} × ${x2} = ${answer}.`,
        params: { k, x1, y1, x2 }
      };
    }
  },

  {
    id: "g7_eq_01",
    grade: "7°",
    dba: "DBA 7 · Grado 7.°",
    topic: "Álgebra y Ecuaciones",
    xp: 65,
    title: "2. Ecuaciones Lineales de Primer Grado y Balanza",
    simType: "equation",
    defaultSimParams: { a: 4, b: 2, c: 1, d: 14, xTest: 4 },
    lesson: {
      concept:
        "Una ecuación de la forma ax + b = cx + d representa la igualdad de dos expresiones lineales. Se resuelve agrupando términos semejantes mediante operaciones inversas en ambos miembros.",
      duvalRegisters: {
        numeric: "4x + 2 = x + 14  ⇒  3x = 12  ⇒  x = 4",
        geometric:
          "Balanza algebraica con incógnitas y constantes en ambos platillos",
        verbal:
          "Al igualar dos tarifas lineales se encuentra el punto exacto donde cuestan lo mismo"
      },
      steps: [
        "Fase 1 (Manipulación): Ajusta x en la balanza hasta igualar ambos platillos.",
        "Fase 2 (Tratamiento Algebraico): Agrupa las x a un lado y las constantes al otro.",
        "Fase 3 (Verificación): Evalúa ambos lados de la ecuación original con la raíz obtenida."
      ]
    },
    microCheck: {
      question: "¿Cuál es la solución de la ecuación lineal 4x - 7 = x + 11?",
      options: ["x = 4", "x = 6", "x = 9", "x = 18"],
      correct: 1,
      feedback:
        "Restamos x en ambos lados (3x - 7 = 11) y sumamos 7 (3x = 18), de donde x = 6."
    },
    generateChallenge() {
      const c = Math.floor(Math.random() * 3) + 1;
      const diff = Math.floor(Math.random() * 4) + 2;
      const a = c + diff;
      const x = Math.floor(Math.random() * 9) + 2;
      const b = Math.floor(Math.random() * 10) + 1;
      const d = diff * x + b;
      return {
        prompt: `Halla el valor de x que satisface la ecuación: ${a}x + ${b} = ${c}x + ${d}.`,
        answer: x,
        unit: "",
        hint: `Agrupa las x restando ${c}x a ${a}x, y resta ${b} a ${d}.`,
        explanation: `(${a} - ${c})x = ${d} - ${b} ⇒ ${diff}x = ${diff * x} ⇒ x = ${x}.`,
        params: { a, b, c, d }
      };
    }
  },

  {
    id: "g7_lin_01",
    grade: "7°",
    dba: "DBA 7 y 8 · Grado 7.°",
    topic: "Modelación Funcional",
    xp: 70,
    title: "3. Función Lineal, Pendiente e Intercepto",
    simType: "linear",
    defaultSimParams: { m: 2, b: 3, mode: "affine" },
    lesson: {
      concept:
        "Una función afín/lineal tiene la forma f(x) = mx + b, donde m es la pendiente (tasa de cambio constante por unidad de x) y b es el intercepto con el eje vertical Y cuando x = 0.",
      duvalRegisters: {
        numeric: "f(x) = 3x + 5  ⇒  f(4) = 17",
        geometric:
          "Recta en el plano cartesiano que corta el eje Y en (0, b) y sube m unidades por cada paso en X",
        verbal:
          "Un costo fijo inicial b más un cargo variable m por cada unidad consumida"
      },
      steps: [
        "Fase 1 (Exploración Gráfica): Modifica m y b para observar cómo la recta rota con m y se traslada verticalmente con b.",
        "Fase 2 (Conversión): Extrae m y b a partir de la expresión simbólica.",
        "Fase 3 (Modelación): Evalúa f(x) para resolver situaciones reales de variación."
      ]
    },
    microCheck: {
      question:
        "En la función f(x) = 4x + 12, ¿qué representa el número 12 en la gráfica cartesiana?",
      options: [
        "La inclinación de la recta",
        "El corte con el eje X",
        "El punto (0, 12) donde corta el eje Y",
        "El valor de x cuando y = 0"
      ],
      correct: 2,
      feedback:
        "Cuando x = 0, f(0) = 4(0) + 12 = 12, por lo que b = 12 es el intercepto con el eje vertical Y."
    },
    generateChallenge() {
      const m = Math.floor(Math.random() * 7) + 2;
      const b = Math.floor(Math.random() * 15) + 3;
      const x = Math.floor(Math.random() * 8) + 2;
      const answer = m * x + b;
      return {
        prompt: `Dada la función lineal f(x) = ${m}x + ${b}, calcula el valor de f(${x}).`,
        answer,
        unit: "",
        hint: `Sustituye x por ${x}: multiplica ${m} × ${x} y suma ${b}.`,
        explanation: `f(${x}) = ${m}(${x}) + ${b} = ${m * x} + ${b} = ${answer}.`,
        params: { m, b, x }
      };
    }
  },

  {
    id: "g7_prop_graph_04",
    grade: "7°",
    dba: "DBA 2 y 8 · Grado 7.°",
    topic: "Covariación y Gráficas",
    xp: 70,
    title: "4. Proporcionalidad Inversa y Producto Constante",
    simType: "linear",
    defaultSimParams: { m: 12, b: 0, mode: "inverse" },
    lesson: {
      concept:
        "Dos magnitudes son inversamente proporcionales cuando su producto es constante (x · y = k). Si una magnitud se duplica, la otra se reduce a la mitad.",
      duvalRegisters: {
        numeric: "x · y = 60  ⇒  (3, 20), (4, 15), (6, 10)",
        geometric: "Curva hipérbola decreciente en el primer cuadrante",
        verbal:
          "A mayor número de trabajadores al mismo ritmo, menor tiempo requerido para completar la obra"
      },
      steps: [
        "Fase 1 (Contraste): Observa la curva hiperbólica y = k/x en el simulador cartesiano.",
        "Fase 2 (Conversión): Calcula el invariante k = x · y para completar pares ordenados.",
        "Fase 3 (Resolución): Resuelve problemas de reparto inverso, velocidad-tiempo y caudal."
      ]
    },
    microCheck: {
      question:
        "6 impresoras 3D tardan 12 horas en fabricar un lote de piezas. Si se ponen a trabajar 9 impresoras al mismo ritmo, ¿cuántas horas tardarán?",
      options: ["6 horas", "8 horas", "15 horas", "18 horas"],
      correct: 1,
      feedback:
        "El trabajo total constante es k = 6 × 12 = 72 horas-máquina. Con 9 impresoras: 72 ÷ 9 = 8 horas."
    },
    generateChallenge() {
      const k = [36, 48, 60, 72, 90, 120][Math.floor(Math.random() * 6)];
      const divisors = [2, 3, 4, 6].filter((d) => k % d === 0);
      const x1 = divisors[Math.floor(Math.random() * divisors.length)];
      const y1 = k / x1;
      const x2Options = [3, 4, 5, 6, 8, 10, 12].filter(
        (d) => k % d === 0 && d !== x1
      );
      const x2 = x2Options[Math.floor(Math.random() * x2Options.length)];
      const answer = k / x2;
      return {
        prompt: `En una relación inversamente proporcional, ${x1} equipos completan una tarea en ${y1} horas. ¿Cuántas horas tardarán ${x2} equipos al mismo ritmo?`,
        answer,
        unit: "horas",
        hint: `Multiplica ${x1} × ${y1} para hallar la constante total y divide entre ${x2}.`,
        explanation: `El producto constante es k = ${x1} × ${y1} = ${k}. Al dividir entre ${x2} equipos: ${k} ÷ ${x2} = ${answer} horas.`,
        params: { x1, y1, x2, k }
      };
    }
  },

  {
    id: "g7_area_var_05",
    grade: "7°",
    dba: "DBA 4 y 5 · Grado 7.°",
    topic: "Pensamiento Métrico",
    xp: 75,
    title: "5. Variación del Área y Volumen al Escalar Dimensiones",
    simType: "rectangle",
    defaultSimParams: { width: 3, height: 2, scale: 3 },
    lesson: {
      concept:
        "Cuando las dimensiones lineales de una figura plana se multiplican por un factor k, su perímetro se multiplica por k, pero su área se multiplica por k².",
      duvalRegisters: {
        numeric: "Si k = 3: Perímetro × 3, pero Área × 3² = Área × 9",
        geometric:
          "Un cuadrado de 3×3 contiene exactamente 9 cuadrados unitarios de 1×1",
        verbal:
          "Duplicar los lados de un rectángulo cuadruplica su superficie"
      },
      steps: [
        "Fase 1 (Exploración Visual): Aumenta el factor k a 2 y 3 en el simulador y observa la razón de áreas.",
        "Fase 2 (Generalización): Relaciona el exponente de k con la dimensión (1D → k¹, 2D → k²).",
        "Fase 3 (Aplicación): Calcula nuevas áreas sin reconstruir toda la figura."
      ]
    },
    microCheck: {
      question:
        "Un jardín rectangular tiene un área de 25 m². Si duplicamos tanto su largo como su ancho (k = 2), ¿cuál será su nueva área?",
      options: ["50 m²", "75 m²", "100 m²", "200 m²"],
      correct: 2,
      feedback:
        "Al duplicar ambas dimensiones (k = 2), el área crece por k² = 2² = 4: 25 × 4 = 100 m²."
    },
    generateChallenge() {
      const initialArea = [10, 12, 15, 20, 25, 30][
        Math.floor(Math.random() * 6)
      ];
      const k = [2, 3, 4][Math.floor(Math.random() * 3)];
      const answer = initialArea * k * k;
      return {
        prompt: `Una placa rectangular tiene un área inicial de ${initialArea} cm². Si sus lados se multiplican por un factor k = ${k}, ¿cuál será su nueva área?`,
        answer,
        unit: "cm²",
        hint: `Multiplica el área inicial (${initialArea}) por el cuadrado del factor (${k}² = ${k * k}).`,
        explanation: `En dos dimensiones el área escala con k² = ${k}² = ${k * k}. Entonces: ${initialArea} × ${k * k} = ${answer} cm².`,
        params: { initialArea, k }
      };
    }
  },

  {
    id: "g7_tri_comp_06",
    grade: "7°",
    dba: "DBA 5 y 6 · Grado 7.°",
    topic: "Geometría Plana",
    xp: 75,
    title: "6. Descomposición de Polígonos y Áreas Compuestas",
    simType: "triangle",
    defaultSimParams: { base: 8, height: 4, apexOffset: 2 },
    lesson: {
      concept:
        "Todo polígono irregular o compuesto puede particionarse en triángulos y rectángulos elementales (principio de aditividad de áreas) para calcular su superficie exacta.",
      duvalRegisters: {
        numeric: "A_total = A_rectángulo + A_triángulo = (b·h₁) + (b·h₂)/2",
        geometric: "Trazado de diagonales auxiliares para triangular polígonos",
        verbal:
          "El área de una figura compuesta equivale a la suma de las áreas de sus piezas disjuntas"
      },
      steps: [
        "Fase 1 (Partición): Descompón la figura compuesta en rectángulos y triángulos conocidos.",
        "Fase 2 (Registro Numérico): Calcula cada sub-área por separado y súmalas.",
        "Fase 3 (Validación): Resuelve problemas de fachadas, terrenos y piezas poligonales."
      ]
    },
    microCheck: {
      question:
        "Una fachada tiene una base rectangular de 8 m × 5 m coronada por un techo triangular de base 8 m y altura 3 m. ¿Cuál es el área total?",
      options: ["40 m²", "52 m²", "64 m²", "72 m²"],
      correct: 1,
      feedback:
        "Rectángulo: 8 × 5 = 40 m². Triángulo: (8 × 3) / 2 = 12 m². Total: 40 + 12 = 52 m²."
    },
    generateChallenge() {
      const b = (Math.floor(Math.random() * 5) + 3) * 2;
      const hRect = Math.floor(Math.random() * 6) + 4;
      const hTri = Math.floor(Math.random() * 5) + 2;
      const rectArea = b * hRect;
      const triArea = (b * hTri) / 2;
      const answer = rectArea + triArea;
      return {
        prompt: `Una pieza compuesta está formada por un rectángulo de ${b} cm × ${hRect} cm unido a un triángulo de base ${b} cm y altura ${hTri} cm. ¿Cuál es el área total?`,
        answer,
        unit: "cm²",
        hint: `Suma el área del rectángulo (${b} × ${hRect}) más el área del triángulo ((${b} × ${hTri}) / 2).`,
        explanation: `Área rectángulo = ${rectArea} cm²; área triángulo = ${triArea} cm². Suma total = ${answer} cm².`,
        params: { b, hRect, hTri }
      };
    }
  },

  {
    id: "g7_stat_01",
    grade: "7°",
    dba: "DBA 8 y 9 · Grado 7.°",
    topic: "Datos y Azar",
    xp: 80,
    title: "7. Análisis Estadístico, Promedio y Probabilidad Simple",
    simType: "statistics",
    defaultSimParams: { d1: 6, d2: 9, d3: 5, d4: 10, d5: 10 },
    lesson: {
      concept:
        "La probabilidad teórica de un evento simple bajo equiprobabilidad es P(E) = casos favorables / casos posibles, expresable como fracción irreducible, decimal entre 0 y 1, o porcentaje.",
      duvalRegisters: {
        numeric: "P(E) = 6 / 24 = 1 / 4 = 0.25 = 25%",
        geometric: "Distribución de frecuencias y espacio muestral particionado",
        verbal:
          "Un evento con probabilidad 0.25 ocurre en promedio una de cada cuatro repeticiones"
      },
      steps: [
        "Fase 1 (Espacio Muestral): Identifica el total de resultados posibles y el subconjunto favorable.",
        "Fase 2 (Conversión): Expresa la probabilidad en formato decimal o porcentual.",
        "Fase 3 (Inferencia): Calcula la probabilidad porcentual en experimentos aleatorios."
      ]
    },
    microCheck: {
      question:
        "En una urna hay 9 esferas verdes, 6 azules y 5 rojas. ¿Cuál es la probabilidad porcentual de extraer una esfera azul al azar?",
      options: ["6%", "25%", "30%", "45%"],
      correct: 2,
      feedback: "Total = 9 + 6 + 5 = 20 esferas. P(azul) = 6 / 20 = 0.30 = 30%."
    },
    generateChallenge() {
      const totals = [20, 25, 40, 50];
      const total = totals[Math.floor(Math.random() * totals.length)];
      const fav = Math.floor(Math.random() * (total / 2)) + 2;
      const answer = Number(((fav / total) * 100).toFixed(2));
      return {
        prompt: `De un lote de ${total} sensores probados en laboratorio, ${fav} presentaron calibración óptima. ¿Cuál es la probabilidad porcentual (%) de elegir uno con calibración óptima?`,
        answer,
        unit: "%",
        hint: `Divide los casos favorables (${fav}) entre el total (${total}) y multiplica por 100.`,
        explanation: `P = (${fav} ÷ ${total}) × 100 = ${(fav / total).toFixed(3)} × 100 = ${answer}%.`,
        params: { total, fav }
      };
    }
  },

  // =========================================================================
  // GRADOS 8.° A 11.° — MÓDULOS BASE DE CONTINUIDAD
  // =========================================================================
  {
    id: "g8_lin_01",
    grade: "8°",
    dba: "DBA 8 · Grado 8.°",
    topic: "Función Lineal",
    xp: 75,
    title: "1. Pendiente entre Dos Puntos y Recta",
    simType: "linear",
    defaultSimParams: { m: 3, b: -2, mode: "affine" },
    lesson: {
      concept:
        "La pendiente m = (y₂ - y₁) / (x₂ - x₁) mide la razón de cambio constante entre dos puntos de una recta.",
      duvalRegisters: {
        numeric: "m = (11 - 5) / (4 - 2) = 3",
        geometric: "Triángulo de pendiente sobre la recta en el plano",
        verbal: "Por cada unidad que avanza x, y aumenta 3 unidades"
      },
      steps: [
        "Explora el cambio de inclinación al variar m.",
        "Calcula la diferencia vertical sobre la horizontal.",
        "Resuelve el reto de pendiente."
      ]
    },
    microCheck: {
      question: "¿Cuál es la pendiente de la recta que pasa por (1, 3) y (4, 15)?",
      options: ["3", "4", "5", "12"],
      correct: 1,
      feedback: "m = (15 - 3) / (4 - 1) = 12 / 3 = 4."
    },
    generateChallenge() {
      const m = Math.floor(Math.random() * 6) + 2;
      const x1 = 2;
      const y1 = 5;
      const x2 = 6;
      const y2 = y1 + m * (x2 - x1);
      return {
        prompt: `Calcula la pendiente m de la recta que pasa por los puntos (${x1}, ${y1}) y (${x2}, ${y2}).`,
        answer: m,
        unit: "",
        hint: `Usa m = (${y2} - ${y1}) / (${x2} - ${x1}).`,
        explanation: `m = ${y2 - y1} / ${x2 - x1} = ${m}.`,
        params: { m }
      };
    }
  },
  {
    id: "g8_eq_02",
    grade: "8°",
    dba: "DBA 3 · Grado 8.°",
    topic: "Álgebra",
    xp: 75,
    title: "2. Ecuaciones con Paréntesis y Balance",
    simType: "equation",
    defaultSimParams: { a: 3, b: 6, c: 0, d: 21, xTest: 5 },
    lesson: {
      concept:
        "La propiedad distributiva a(x + k) = ax + ak permite expandir expresiones antes de despejar la incógnita.",
      duvalRegisters: {
        numeric: "3(x + 2) = 21 ⇒ 3x + 6 = 21 ⇒ x = 5",
        geometric: "Tres grupos idénticos de (x + 2) equilibran 21 unidades",
        verbal: "El triple de un número aumentado en dos equivale a veintiuno"
      },
      steps: [
        "Distribuye el factor externo.",
        "Aísla el término con x.",
        "Verifica la solución."
      ]
    },
    microCheck: {
      question: "Resuelve: 2(x + 4) = 18",
      options: ["x = 4", "x = 5", "x = 7", "x = 11"],
      correct: 1,
      feedback: "2x + 8 = 18 ⇒ 2x = 10 ⇒ x = 5."
    },
    generateChallenge() {
      const a = Math.floor(Math.random() * 4) + 2;
      const k = Math.floor(Math.random() * 5) + 1;
      const x = Math.floor(Math.random() * 8) + 2;
      const total = a * (x + k);
      return {
        prompt: `Halla el valor de x en la ecuación: ${a}(x + ${k}) = ${total}.`,
        answer: x,
        unit: "",
        hint: `Divide ${total} entre ${a} y luego resta ${k}.`,
        explanation: `x + ${k} = ${total / a} ⇒ x = ${total / a} - ${k} = ${x}.`,
        params: { a, k, total }
      };
    }
  },
  {
    id: "g9_sys_01",
    grade: "9°",
    dba: "DBA 2 · Grado 9.°",
    topic: "Sistemas 2×2",
    xp: 80,
    title: "1. Punto de Equilibrio de Dos Rectas",
    simType: "equation",
    defaultSimParams: { a: 5, b: 4, c: 2, d: 19, xTest: 5 },
    lesson: {
      concept:
        "La intersección de dos funciones lineales f(x) = g(x) determina el punto donde ambas magnitudes coinciden.",
      duvalRegisters: {
        numeric: "5x + 4 = 2x + 19 ⇒ x = 5",
        geometric: "Cruce de dos rectas en el plano",
        verbal: "Momento exacto en que dos planes tienen el mismo costo"
      },
      steps: [
        "Iguala ambas expresiones lineales.",
        "Despeja la variable independiente x.",
        "Comprueba la igualdad."
      ]
    },
    microCheck: {
      question: "¿Para qué valor de x se igualan y = 3x + 2 y y = x + 10?",
      options: ["x = 3", "x = 4", "x = 6", "x = 8"],
      correct: 1,
      feedback: "3x + 2 = x + 10 ⇒ 2x = 8 ⇒ x = 4."
    },
    generateChallenge() {
      const x = Math.floor(Math.random() * 9) + 2;
      const a = 4;
      const c = 1;
      const b = 3;
      const d = (a - c) * x + b;
      return {
        prompt: `Encuentra la coordenada x del punto de corte entre y = ${a}x + ${b} y y = x + ${d}.`,
        answer: x,
        unit: "",
        hint: `Resuelve ${a}x + ${b} = x + ${d}.`,
        explanation: `3x = ${d - b} ⇒ x = ${x}.`,
        params: { a, b, d }
      };
    }
  },
  {
    id: "g9_stat_02",
    grade: "9°",
    dba: "DBA 10 · Grado 9.°",
    topic: "Estadística",
    xp: 80,
    title: "2. Dispersión, Rango y Promedio Ponderado",
    simType: "statistics",
    defaultSimParams: { d1: 5, d2: 8, d3: 10, d4: 12, d5: 15 },
    lesson: {
      concept:
        "El rango (Max - Min) mide la amplitud total de dispersión de un conjunto de datos.",
      duvalRegisters: {
        numeric: "Rango = 15 - 5 = 10",
        geometric: "Diferencia entre la barra más alta y la más baja",
        verbal: "Distancia entre el valor extremo superior y el inferior"
      },
      steps: [
        "Identifica el máximo y el mínimo.",
        "Resta ambos valores.",
        "Analiza la dispersión."
      ]
    },
    microCheck: {
      question: "¿Cuál es el rango de {12, 28, 15, 9, 24}?",
      options: ["12", "16", "19", "28"],
      correct: 2,
      feedback: "Máximo (28) - Mínimo (9) = 19."
    },
    generateChallenge() {
      const min = Math.floor(Math.random() * 10) + 5;
      const range = Math.floor(Math.random() * 15) + 8;
      const max = min + range;
      const arr = [min + 3, max, min, min + 5, max - 2];
      return {
        prompt: `Determina el rango estadístico del conjunto: {${arr.join(", ")}}.`,
        answer: range,
        unit: "",
        hint: "Resta el dato menor al dato mayor.",
        explanation: `Rango = ${max} - ${min} = ${range}.`,
        params: { arr }
      };
    }
  },
  {
    id: "g10_trig_01",
    grade: "10°",
    dba: "DBA 4 · Grado 10.°",
    topic: "Trigonometría",
    xp: 85,
    title: "1. Triángulo Rectángulo y Teorema de Pitágoras",
    simType: "triangle",
    defaultSimParams: { base: 8, height: 6, apexOffset: -4 },
    lesson: {
      concept:
        "En todo triángulo rectángulo de catetos a, b e hipotenusa c se cumple c² = a² + b².",
      duvalRegisters: {
        numeric: "c = √(6² + 8²) = √100 = 10",
        geometric: "Triángulo con ángulo recto de 90°",
        verbal: "El cuadrado de la hipotenusa equivale a la suma de los cuadrados de los catetos"
      },
      steps: [
        "Identifica los catetos perpendiculares.",
        "Eleva al cuadrado y suma.",
        "Extrae la raíz cuadrada."
      ]
    },
    microCheck: {
      question: "Si los catetos de un triángulo rectángulo miden 5 cm y 12 cm, ¿cuánto mide su hipotenusa?",
      options: ["13 cm", "15 cm", "17 cm", "60 cm"],
      correct: 0,
      feedback: "√(5² + 12²) = √(25 + 144) = √169 = 13 cm."
    },
    generateChallenge() {
      const triples = [
        [3, 4, 5],
        [6, 8, 10],
        [5, 12, 13],
        [9, 12, 15],
        [8, 15, 17]
      ];
      const [a, b, c] = triples[Math.floor(Math.random() * triples.length)];
      return {
        prompt: `Un triángulo rectángulo tiene catetos de ${a} cm y ${b} cm. ¿Cuánto mide su hipotenusa?`,
        answer: c,
        unit: "cm",
        hint: `Calcula √(${a}² + ${b}²).`,
        explanation: `c = √(${a * a} + ${b * b}) = √${c * c} = ${c} cm.`,
        params: { a, b, c }
      };
    }
  },
  {
    id: "g10_lin_02",
    grade: "10°",
    dba: "DBA 2 · Grado 10.°",
    topic: "Geometría Analítica",
    xp: 85,
    title: "2. Ecuación Canónica de la Recta",
    simType: "linear",
    defaultSimParams: { m: 2, b: 4, mode: "affine" },
    lesson: {
      concept:
        "Toda recta no vertical se expresa como y = mx + b, donde m = tan(θ) es su pendiente trigonométrica.",
      duvalRegisters: {
        numeric: "y = 2x + 4",
        geometric: "Recta con inclinación constante en el plano",
        verbal: "Tasa de variación constante en el plano cartesiano"
      },
      steps: [
        "Identifica m y b.",
        "Evalúa puntos sobre la recta.",
        "Resuelve el reto."
      ]
    },
    microCheck: {
      question: "Si y = 5x - 3, ¿cuál es el valor de y cuando x = 4?",
      options: ["17", "20", "23", "12"],
      correct: 0,
      feedback: "y = 5(4) - 3 = 20 - 3 = 17."
    },
    generateChallenge() {
      const m = 4;
      const b = 7;
      const x = Math.floor(Math.random() * 6) + 2;
      const answer = m * x + b;
      return {
        prompt: `Evalúa la recta y = ${m}x + ${b} en x = ${x}.`,
        answer,
        unit: "",
        hint: `Multiplica ${m} × ${x} y suma ${b}.`,
        explanation: `y = ${m}(${x}) + ${b} = ${answer}.`,
        params: { m, b, x }
      };
    }
  },
  {
    id: "g11_opt_01",
    grade: "11°",
    dba: "DBA 5 · Grado 11.°",
    topic: "Optimización",
    xp: 90,
    title: "1. Optimización de Áreas con Perímetro Fijo",
    simType: "rectangle",
    defaultSimParams: { width: 6, height: 6, scale: 1 },
    lesson: {
      concept:
        "Para un perímetro fijo P, el área A(x) = x(P/2 - x) alcanza su máximo absoluto cuando x = P/4 (cuadrado).",
      duvalRegisters: {
        numeric: "P = 24 ⇒ lado óptimo x = 6 ⇒ A_max = 36",
        geometric: "Cuadrado de lado P/4",
        verbal: "La simetría maximiza el área encerrada por un contorno dado"
      },
      steps: [
        "Expresa el área en función de un solo lado.",
        "Halla el vértice de la parábola x = P/4.",
        "Calcula el área máxima."
      ]
    },
    microCheck: {
      question: "¿Cuál es el área máxima de un rectángulo cuyo perímetro es 40 m?",
      options: ["64 m²", "80 m²", "100 m²", "160 m²"],
      correct: 2,
      feedback: "Lado = 40 / 4 = 10 m ⇒ Área máxima = 10 × 10 = 100 m²."
    },
    generateChallenge() {
      const side = Math.floor(Math.random() * 8) + 4;
      const P = side * 4;
      const answer = side * side;
      return {
        prompt: `Se dispone de ${P} m de cerca para delimitar un terreno rectangular. ¿Cuál es el área máxima posible?`,
        answer,
        unit: "m²",
        hint: `El área máxima se logra formando un cuadrado de lado ${P} ÷ 4.`,
        explanation: `Lado = ${P}/4 = ${side} m. Área máxima = ${side}² = ${answer} m².`,
        params: { P, side }
      };
    }
  },
  {
    id: "g11_prob_02",
    grade: "11°",
    dba: "DBA 9 · Grado 11.°",
    topic: "Probabilidad",
    xp: 90,
    title: "2. Probabilidad y Frecuencia Relativa",
    simType: "proportion",
    defaultSimParams: { numerator: 3, denominator: 10, total: 100 },
    lesson: {
      concept:
        "La probabilidad de un suceso se cuantifica entre 0 y 1 (0% a 100%) mediante la razón entre casos favorables y posibles.",
      duvalRegisters: {
        numeric: "P(A) = 18 / 60 = 0.30 = 30%",
        geometric: "Proporción de área favorable en el espacio muestral",
        verbal: "Frecuencia esperada a largo plazo"
      },
      steps: [
        "Determina el tamaño del espacio muestral.",
        "Calcula el cociente favorable/total.",
        "Convierte a porcentaje."
      ]
    },
    microCheck: {
      question: "Si 18 de 60 muestras pasan un test, ¿cuál es el porcentaje de éxito?",
      options: ["18%", "25%", "30%", "36%"],
      correct: 2,
      feedback: "(18 / 60) × 100 = 30%."
    },
    generateChallenge() {
      const total = 50;
      const fav = (Math.floor(Math.random() * 8) + 2) * 5;
      const answer = (fav / total) * 100;
      return {
        prompt: `De ${total} ensayos realizados, ${fav} resultaron exitosos. ¿Cuál es la probabilidad porcentual (%) de éxito?`,
        answer,
        unit: "%",
        hint: `Divide ${fav} entre ${total} y multiplica por 100.`,
        explanation: `(${fav} / ${total}) × 100 = ${answer}%.`,
        params: { total, fav }
      };
    }
  }
];

/* --------------------------------------------------------------------------
 * 4. BANCO DE CALIBRACIÓN DIAGNÓSTICA POR GRADO (3 MICRO-RETOS)
 * -------------------------------------------------------------------------- */
const CALIBRATION_BANK = {
  "6°": [
    {
      q: "¿Qué porcentaje equivale a la razón 3/4?",
      options: ["34%", "50%", "75%", "80%"],
      correct: 2
    },
    {
      q: "Calcula el área de un triángulo de base 8 cm y altura 5 cm:",
      options: ["13 cm²", "20 cm²", "40 cm²", "80 cm²"],
      correct: 1
    },
    {
      q: "Si x + 7 = 19, ¿cuál es el valor de x?",
      options: ["10", "12", "14", "26"],
      correct: 1
    }
  ],
  "7°": [
    {
      q: "Si 4 cuadernos cuestan $12.000 en proporción directa, ¿cuánto cuestan 7?",
      options: ["$18.000", "$21.000", "$24.000", "$28.000"],
      correct: 1
    },
    {
      q: "Resuelve la ecuación: 3x - 5 = 16",
      options: ["x = 5", "x = 7", "x = 11", "x = 21"],
      correct: 1
    },
    {
      q: "En f(x) = 2x + 5, ¿cuánto vale f(4)?",
      options: ["9", "11", "13", "18"],
      correct: 2
    }
  ]
};

function getCalibrationQuestions(grade) {
  return CALIBRATION_BANK[grade] || CALIBRATION_BANK["6°"];
}

/* --------------------------------------------------------------------------
 * 5. SINTETIZADOR DE AUDIO WEB AUDIO API (SIN DEPENDENCIAS EXTERNAS)
 * -------------------------------------------------------------------------- */
const SoundFX = {
  ctx: null,
  play(type) {
    if (!APP_STATE.soundEnabled) return;
    try {
      if (!this.ctx) {
        const AudioCtx = window.AudioContext || window.webkitAudioContext;
        if (!AudioCtx) return;
        this.ctx = new AudioCtx();
      }
      if (this.ctx.state === "suspended") this.ctx.resume();

      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.connect(gain);
      gain.connect(this.ctx.destination);

      const now = this.ctx.currentTime;
      if (type === "success") {
        osc.type = "triangle";
        osc.frequency.setValueAtTime(523.25, now); // C5
        osc.frequency.setValueAtTime(659.25, now + 0.09); // E5
        osc.frequency.setValueAtTime(783.99, now + 0.18); // G5
        gain.gain.setValueAtTime(0.14, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.4);
        osc.start(now);
        osc.stop(now + 0.4);
      } else if (type === "error") {
        osc.type = "sawtooth";
        osc.frequency.setValueAtTime(220, now);
        osc.frequency.linearRampToValueAtTime(165, now + 0.22);
        gain.gain.setValueAtTime(0.1, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
        osc.start(now);
        osc.stop(now + 0.25);
      } else {
        osc.type = "sine";
        osc.frequency.setValueAtTime(440, now);
        gain.gain.setValueAtTime(0.06, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.08);
        osc.start(now);
        osc.stop(now + 0.08);
      }
    } catch (_) {
      // Ignorar bloqueo de autoplay si ocurre
    }
  }
};

/* --------------------------------------------------------------------------
 * 6. MOTOR DE SIMULACIÓN VISUAL EN HTML5 CANVAS 2D (6 LABORATORIOS)
 * -------------------------------------------------------------------------- */
const SimulatorEngine = {
  render(canvas, simType, params) {
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const dpr = window.devicePixelRatio || 1;
    const rect = canvas.getBoundingClientRect();
    const width = Math.max(300, rect.width || 560);
    const height = Math.max(220, rect.height || 280);

    canvas.width = width * dpr;
    canvas.height = height * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    // Fondo técnico oscuro
    ctx.fillStyle = "#0b1324";
    ctx.fillRect(0, 0, width, height);

    switch (simType) {
      case "proportion":
        this.drawProportion(ctx, width, height, params);
        break;
      case "triangle":
        this.drawTriangle(ctx, width, height, params);
        break;
      case "rectangle":
        this.drawRectangle(ctx, width, height, params);
        break;
      case "linear":
        this.drawLinear(ctx, width, height, params);
        break;
      case "equation":
        this.drawEquation(ctx, width, height, params);
        break;
      case "statistics":
        this.drawStatistics(ctx, width, height, params);
        break;
      default:
        this.drawProportion(ctx, width, height, params);
    }
  },

  drawGrid(ctx, w, h, step = 20) {
    ctx.strokeStyle = "rgba(148, 163, 184, 0.12)";
    ctx.lineWidth = 1;
    for (let x = 0; x <= w; x += step) {
      ctx.beginPath();
      ctx.moveTo(x, 0);
      ctx.lineTo(x, h);
      ctx.stroke();
    }
    for (let y = 0; y <= h; y += step) {
      ctx.beginPath();
      ctx.moveTo(0, y);
      ctx.lineTo(w, y);
      ctx.stroke();
    }
  },

  drawProportion(ctx, w, h, p) {
    const num = Math.max(1, Number(p.numerator) || 3);
    const den = Math.max(num, Number(p.denominator) || 4);
    const total = Math.max(10, Number(p.total) || 80);
    const ratio = num / den;
    const pct = Math.round(ratio * 100);
    const partValue = Number((total * ratio).toFixed(2));

    // Cuadrícula 10x10 a la izquierda
    const gridSize = Math.min(180, h - 50);
    const cell = gridSize / 10;
    const startX = 28;
    const startY = (h - gridSize) / 2;

    for (let i = 0; i < 100; i++) {
      const col = i % 10;
      const row = Math.floor(i / 10);
      ctx.fillStyle = i < pct ? "#10b981" : "#1e293b";
      ctx.fillRect(
        startX + col * cell + 1,
        startY + row * cell + 1,
        cell - 2,
        cell - 2
      );
    }

    // Panel de registros de Duval a la derecha
    const infoX = startX + gridSize + 28;
    ctx.fillStyle = "#f8fafc";
    ctx.font = "bold 15px system-ui, sans-serif";
    ctx.fillText(`Razón: ${num} / ${den}`, infoX, startY + 24);

    ctx.fillStyle = "#38bdf8";
    ctx.font = "bold 14px system-ui, sans-serif";
    ctx.fillText(
      `Decimal: ${ratio.toFixed(3)}   |   Porcentaje: ${pct}%`,
      infoX,
      startY + 52
    );

    ctx.fillStyle = "#fbbf24";
    ctx.fillText(
      `${pct}% de ${total} = ${partValue}`,
      infoX,
      startY + 80
    );

    // Barra comparativa inferior
    const barW = Math.max(120, w - infoX - 24);
    ctx.fillStyle = "#1e293b";
    ctx.fillRect(infoX, startY + 102, barW, 22);
    ctx.fillStyle = "#3b82f6";
    ctx.fillRect(infoX, startY + 102, barW * ratio, 22);
    ctx.strokeStyle = "#64748b";
    ctx.strokeRect(infoX, startY + 102, barW, 22);
  },

  drawTriangle(ctx, w, h, p) {
    this.drawGrid(ctx, w, h, 20);
    const base = Number(p.base) || 10;
    const height = Number(p.height) || 6;
    const offset = Number(p.apexOffset) || 0;
    const area = (base * height) / 2;

    const scale = Math.min((w - 120) / 18, (h - 90) / 12);
    const bPx = base * scale;
    const hPx = height * scale;
    const offPx = offset * scale;

    const x1 = w / 2 - bPx / 2;
    const y1 = h - 42;
    const x2 = x1 + bPx;
    const y2 = y1;
    const x3 = Math.max(24, Math.min(w - 24, x1 + bPx / 2 + offPx));
    const y3 = y1 - hPx;

    // Línea guía paralela superior (invariancia de Cavalieri)
    ctx.setLineDash([5, 5]);
    ctx.strokeStyle = "rgba(251, 191, 36, 0.55)";
    ctx.beginPath();
    ctx.moveTo(20, y3);
    ctx.lineTo(w - 20, y3);
    ctx.stroke();
    ctx.setLineDash([]);

    // Triángulo relleno
    ctx.fillStyle = "rgba(16, 185, 129, 0.28)";
    ctx.strokeStyle = "#10b981";
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.lineTo(x3, y3);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Altura perpendicular punteada
    ctx.setLineDash([4, 4]);
    ctx.strokeStyle = "#38bdf8";
    ctx.beginPath();
    ctx.moveTo(x3, y3);
    ctx.lineTo(x3, y1);
    ctx.stroke();
    ctx.setLineDash([]);

    // Vértice superior manipulable
    ctx.fillStyle = "#fbbf24";
    ctx.beginPath();
    ctx.arc(x3, y3, 6, 0, Math.PI * 2);
    ctx.fill();

    // Etiquetas métricas
    ctx.fillStyle = "#f8fafc";
    ctx.font = "bold 14px system-ui, sans-serif";
    ctx.fillText(
      `Base (b) = ${base} cm   |   Altura (h) = ${height} cm   |   Área = (${base}×${height})/2 = ${area} cm²`,
      20,
      26
    );
  },

  drawRectangle(ctx, w, h, p) {
    this.drawGrid(ctx, w, h, 20);
    const widthVal = Number(p.width) || 6;
    const heightVal = Number(p.height) || 4;
    const scaleFactor = Number(p.scale) || 1;

    const effW = widthVal * scaleFactor;
    const effH = heightVal * scaleFactor;
    const perimeter = 2 * (effW + effH);
    const area = effW * effH;

    const pxScale = Math.min((w - 100) / 24, (h - 90) / 16);
    const rectW = Math.min(w - 60, effW * pxScale);
    const rectH = Math.min(h - 85, effH * pxScale);
    const rx = (w - rectW) / 2;
    const ry = (h - rectH) / 2 + 12;

    ctx.fillStyle = "rgba(59, 130, 246, 0.26)";
    ctx.strokeStyle = "#3b82f6";
    ctx.lineWidth = 2.5;
    ctx.fillRect(rx, ry, rectW, rectH);
    ctx.strokeRect(rx, ry, rectW, rectH);

    // Subdivisión interna si escala > 1
    if (scaleFactor > 1) {
      ctx.strokeStyle = "rgba(251, 191, 36, 0.45)";
      ctx.lineWidth = 1;
      for (let i = 1; i < scaleFactor; i++) {
        const vx = rx + (rectW / scaleFactor) * i;
        ctx.beginPath();
        ctx.moveTo(vx, ry);
        ctx.lineTo(vx, ry + rectH);
        ctx.stroke();

        const hy = ry + (rectH / scaleFactor) * i;
        ctx.beginPath();
        ctx.moveTo(rx, hy);
        ctx.lineTo(rx + rectW, hy);
        ctx.stroke();
      }
    }

    ctx.fillStyle = "#f8fafc";
    ctx.font = "bold 14px system-ui, sans-serif";
    ctx.fillText(
      `Dimensiones: ${effW} × ${effH} (k=${scaleFactor})   |   Perímetro = ${perimeter}   |   Área = ${area}`,
      20,
      26
    );
  },

  drawLinear(ctx, w, h, p) {
    this.drawGrid(ctx, w, h, 25);
    const m = Number(p.m) ?? 2;
    const b = Number(p.b) ?? 0;
    const mode = p.mode || "affine";

    const originX = 65;
    const originY = h - 45;
    const unitPx = 22;

    // Ejes cartesianos
    ctx.strokeStyle = "#94a3b8";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(originX, 15);
    ctx.lineTo(originX, h - 20);
    ctx.moveTo(30, originY);
    ctx.lineTo(w - 20, originY);
    ctx.stroke();

    ctx.strokeStyle = mode === "inverse" ? "#f59e0b" : "#38bdf8";
    ctx.lineWidth = 3;
    ctx.beginPath();

    if (mode === "inverse") {
      const k = Math.max(4, Math.abs(m) * 4);
      let first = true;
      for (let x = 0.5; x <= 16; x += 0.25) {
        const y = k / x;
        const px = originX + x * unitPx;
        const py = originY - y * unitPx;
        if (py < 20) continue;
        if (first) {
          ctx.moveTo(px, py);
          first = false;
        } else {
          ctx.lineTo(px, py);
        }
      }
      ctx.stroke();
      ctx.fillStyle = "#f8fafc";
      ctx.font = "bold 14px system-ui, sans-serif";
      ctx.fillText(`Proporcionalidad Inversa: x · y = ${k}   ⇒   y = ${k} / x`, 80, 28);
    } else {
      for (let x = 0; x <= 16; x += 0.5) {
        const y = m * x + b;
        const px = originX + x * unitPx;
        const py = originY - y * unitPx;
        if (x === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      ctx.stroke();

      // Punto intercepto (0, b)
      const intY = originY - b * unitPx;
      ctx.fillStyle = "#10b981";
      ctx.beginPath();
      ctx.arc(originX, intY, 5, 0, Math.PI * 2);
      ctx.fill();

      ctx.fillStyle = "#f8fafc";
      ctx.font = "bold 14px system-ui, sans-serif";
      ctx.fillText(
        `Modelo: f(x) = ${m}x ${b >= 0 ? "+ " + b : "- " + Math.abs(b)}   |   Intercepto Y: (0, ${b})`,
        80,
        28
      );
    }
  },

  drawEquation(ctx, w, h, p) {
    const a = Number(p.a) || 2;
    const b = Number(p.b) || 4;
    const c = Number(p.c) || 0;
    const d = Number(p.d) || 14;
    const xTest = Number(p.xTest) ?? 5;

    const leftVal = a * xTest + b;
    const rightVal = c * xTest + d;
    const diff = leftVal - rightVal;
    const angle = Math.max(-0.22, Math.min(0.22, diff * 0.025));
    const balanced = Math.abs(diff) < 0.001;

    const cx = w / 2;
    const cy = h / 2 + 25;

    // Base de la balanza
    ctx.fillStyle = "#475569";
    ctx.beginPath();
    ctx.moveTo(cx - 28, h - 22);
    ctx.lineTo(cx + 28, h - 22);
    ctx.lineTo(cx, cy);
    ctx.closePath();
    ctx.fill();

    // Brazo inclinable
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(angle);

    ctx.strokeStyle = balanced ? "#10b981" : "#f59e0b";
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(-140, 0);
    ctx.lineTo(140, 0);
    ctx.stroke();

    // Platillo izquierdo
    ctx.fillStyle = "#1e293b";
    ctx.strokeStyle = "#38bdf8";
    ctx.lineWidth = 2;
    ctx.fillRect(-185, -42, 95, 36);
    ctx.strokeRect(-185, -42, 95, 36);
    ctx.fillStyle = "#f8fafc";
    ctx.font = "bold 13px system-ui, sans-serif";
    ctx.fillText(`${a}x + ${b} = ${leftVal}`, -178, -20);

    // Platillo derecho
    ctx.fillStyle = "#1e293b";
    ctx.strokeStyle = "#a855f7";
    ctx.fillRect(90, -42, 95, 36);
    ctx.strokeRect(90, -42, 95, 36);
    ctx.fillStyle = "#f8fafc";
    ctx.fillText(
      `${c > 0 ? c + "x + " : ""}${d} = ${rightVal}`,
      98,
      -20
    );

    ctx.restore();

    ctx.fillStyle = balanced ? "#10b981" : "#fbbf24";
    ctx.font = "bold 14px system-ui, sans-serif";
    ctx.fillText(
      balanced
        ? `¡EQUILIBRIO PERFECTO! Solución: x = ${xTest}`
        : `Prueba actual x = ${xTest} → Izquierda (${leftVal}) vs. Derecha (${rightVal})`,
      20,
      28
    );
  },

  drawStatistics(ctx, w, h, p) {
    const data = [
      Number(p.d1) || 4,
      Number(p.d2) || 6,
      Number(p.d3) || 8,
      Number(p.d4) || 10,
      Number(p.d5) || 12
    ];
    const sum = data.reduce((acc, v) => acc + v, 0);
    const mean = Number((sum / data.length).toFixed(2));
    const maxVal = Math.max(15, ...data);

    const chartBottom = h - 38;
    const chartTop = 48;
    const chartH = chartBottom - chartTop;
    const barW = Math.min(54, (w - 120) / data.length - 14);
    const startX = (w - data.length * (barW + 16)) / 2;

    data.forEach((val, idx) => {
      const bh = (val / maxVal) * chartH;
      const bx = startX + idx * (barW + 16);
      const by = chartBottom - bh;

      ctx.fillStyle = "#3b82f6";
      ctx.fillRect(bx, by, barW, bh);

      ctx.fillStyle = "#f8fafc";
      ctx.font = "bold 12px system-ui, sans-serif";
      ctx.fillText(String(val), bx + barW / 2 - 8, by - 6);
      ctx.fillStyle = "#94a3b8";
      ctx.fillText(`D${idx + 1}`, bx + barW / 2 - 9, chartBottom + 16);
    });

    // Línea horizontal de Media Aritmética
    const meanY = chartBottom - (mean / maxVal) * chartH;
    ctx.setLineDash([6, 4]);
    ctx.strokeStyle = "#10b981";
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(28, meanY);
    ctx.lineTo(w - 28, meanY);
    ctx.stroke();
    ctx.setLineDash([]);

    ctx.fillStyle = "#10b981";
    ctx.font = "bold 14px system-ui, sans-serif";
    ctx.fillText(
      `Datos: [${data.join(", ")}]   |   Suma = ${sum}   |   Media = ${mean}`,
      20,
      26
    );
  }
};

/* --------------------------------------------------------------------------
 * 7. CONTROLES INTERACTIVOS DEL SIMULADOR SEGÚN EL TIPO DE LABORATORIO
 * -------------------------------------------------------------------------- */
function getSimulatorControlsConfig(simType, params) {
  switch (simType) {
    case "proportion":
      return [
        { key: "numerator", label: "Numerador (a)", min: 1, max: 20, step: 1, value: params.numerator ?? 3 },
        { key: "denominator", label: "Denominador (b)", min: 1, max: 20, step: 1, value: params.denominator ?? 4 },
        { key: "total", label: "Magnitud Total", min: 20, max: 200, step: 10, value: params.total ?? 80 }
      ];
    case "triangle":
      return [
        { key: "base", label: "Base (cm)", min: 4, max: 16, step: 2, value: params.base ?? 10 },
        { key: "height", label: "Altura (cm)", min: 2, max: 10, step: 1, value: params.height ?? 6 },
        { key: "apexOffset", label: "Desplazar Vértice", min: -6, max: 6, step: 1, value: params.apexOffset ?? 0 }
      ];
    case "rectangle":
      return [
        { key: "width", label: "Largo Base", min: 2, max: 12, step: 1, value: params.width ?? 6 },
        { key: "height", label: "Ancho Base", min: 2, max: 10, step: 1, value: params.height ?? 4 },
        { key: "scale", label: "Factor Escala (k)", min: 1, max: 3, step: 1, value: params.scale ?? 1 }
      ];
    case "linear":
      return [
        { key: "m", label: "Pendiente / Constante (m o k)", min: 1, max: 8, step: 1, value: params.m ?? 2 },
        { key: "b", label: "Intercepto Y (b)", min: -4, max: 8, step: 1, value: params.b ?? 0 }
      ];
    case "equation":
      return [
        { key: "xTest", label: "Valor de Prueba (x)", min: 0, max: 15, step: 1, value: params.xTest ?? 5 }
      ];
    case "statistics":
      return [
        { key: "d1", label: "Dato 1", min: 1, max: 20, step: 1, value: params.d1 ?? 4 },
        { key: "d2", label: "Dato 2", min: 1, max: 20, step: 1, value: params.d2 ?? 6 },
        { key: "d3", label: "Dato 3", min: 1, max: 20, step: 1, value: params.d3 ?? 8 },
        { key: "d4", label: "Dato 4", min: 1, max: 20, step: 1, value: params.d4 ?? 10 },
        { key: "d5", label: "Dato 5", min: 1, max: 20, step: 1, value: params.d5 ?? 12 }
      ];
    default:
      return [];
  }
}

/* --------------------------------------------------------------------------
 * 8. PERSISTENCIA Y SINCRONIZACIÓN CON FIREBASE REALTIME DATABASE
 * -------------------------------------------------------------------------- */
function saveState() {
  try {
    const payload = {
      user: APP_STATE.user,
      xp: APP_STATE.xp,
      masteredIds: APP_STATE.masteredIds,
      calibrated: APP_STATE.calibrated,
      calibrationScore: APP_STATE.calibrationScore,
      soundEnabled: APP_STATE.soundEnabled,
      updatedAt: Date.now()
    };
    localStorage.setItem(STORAGE_KEY, JSON.stringify(payload));
    syncToFirebase(payload);
  } catch (err) {
    console.warn("Error guardando estado local:", err);
  }
}

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return;
    const parsed = JSON.parse(raw);
    if (parsed.user) APP_STATE.user = parsed.user;
    if (typeof parsed.xp === "number") APP_STATE.xp = parsed.xp;
    if (Array.isArray(parsed.masteredIds)) APP_STATE.masteredIds = parsed.masteredIds;
    if (typeof parsed.calibrated === "boolean") APP_STATE.calibrated = parsed.calibrated;
    if (typeof parsed.calibrationScore === "number") APP_STATE.calibrationScore = parsed.calibrationScore;
    if (typeof parsed.soundEnabled === "boolean") APP_STATE.soundEnabled = parsed.soundEnabled;
  } catch (err) {
    console.warn("Error leyendo estado local:", err);
  }
}

async function syncToFirebase(payload) {
  if (!FIREBASE_CONFIG.enabled || !payload.user || !navigator.onLine) {
    updateSyncBadge("local");
    return;
  }
  try {
    const safeId = payload.user.name
      .toLowerCase()
      .replace(/[^a-z0-9]/g, "_")
      .slice(0, 40);
    const url = `${FIREBASE_CONFIG.databaseURL}/students/${safeId}.json`;
    const res = await fetch(url, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    updateSyncBadge(res.ok ? "synced" : "local");
  } catch (_) {
    updateSyncBadge("local");
  }
}

function updateSyncBadge(status) {
  APP_STATE.syncStatus = status;
  const el =
    document.getElementById("sync-status") ||
    document.querySelector("[data-sync-status]");
  if (!el) return;
  if (status === "synced") {
    el.textContent = "● Sincronizado";
    el.classList.remove("offline");
  } else {
    el.textContent = "● Guardado Local";
  }
}

/* --------------------------------------------------------------------------
 * 9. CONTROLADOR PRINCIPAL DE INTERFAZ Y EVENTOS
 * -------------------------------------------------------------------------- */
const AppController = {
  init() {
    loadState();
    this.bindGlobalEvents();

    if (APP_STATE.user) {
      this.showDashboard();
    } else {
      this.showLogin();
    }
  },

  bindGlobalEvents() {
    // Formulario de inicio de sesión
    const loginForm =
      document.getElementById("login-form") ||
      document.querySelector("form");
    if (loginForm) {
      loginForm.addEventListener("submit", (e) => {
        e.preventDefault();
        this.handleLogin();
      });
    }

    // Botón salir
    const logoutBtn = document.getElementById("btn-logout");
    if (logoutBtn) {
      logoutBtn.addEventListener("click", () => this.handleLogout());
    }

    // Botón sonido
    const soundBtn = document.getElementById("btn-sound");
    if (soundBtn) {
      soundBtn.addEventListener("click", () => {
        APP_STATE.soundEnabled = !APP_STATE.soundEnabled;
        soundBtn.textContent = APP_STATE.soundEnabled ? "🔊" : "🔇";
        SoundFX.play("click");
        saveState();
      });
    }

    // Botón Lab Abierto
    const labBtn = document.getElementById("btn-open-lab");
    if (labBtn) {
      labBtn.addEventListener("click", () => {
        SoundFX.play("click");
        this.openLabModal();
      });
    }

    // Botón Recalibrar
    const recalBtn = document.getElementById("btn-recalibrate");
    if (recalBtn) {
      recalBtn.addEventListener("click", () => {
        SoundFX.play("click");
        this.openCalibrationModal();
      });
    }

    // Cambio rápido de grado desde insignia superior
    const gradePill = document.getElementById("grade-badge");
    if (gradePill) {
      gradePill.style.cursor = "pointer";
      gradePill.title = "Pulsa para cambiar de grado";
      gradePill.addEventListener("click", () => {
        if (!APP_STATE.user) return;
        const order = ["6°", "7°", "8°", "9°", "10°", "11°"];
        const idx = order.indexOf(APP_STATE.user.grade);
        APP_STATE.user.grade = order[(idx + 1) % order.length];
        SoundFX.play("click");
        saveState();
        this.renderDashboard();
      });
    }
  },

  handleLogin() {
    const nameInput =
      document.getElementById("student-name") ||
      document.querySelector('input[type="text"]');
    const gradeSelect =
      document.getElementById("student-grade") ||
      document.querySelector("select");
    const groupInput = document.getElementById("student-group");

    const name = (nameInput?.value || "Estudiante").trim();
    const grade = gradeSelect?.value || "6°";
    const group = (groupInput?.value || "Grupo General").trim();

    APP_STATE.user = { name, grade, group };
    SoundFX.play("success");
    saveState();
    this.showDashboard();
  },

  handleLogout() {
    SoundFX.play("click");
    APP_STATE.user = null;
    saveState();
    this.showLogin();
  },

  showLogin() {
    const loginView = document.getElementById("login-view");
    const appView = document.getElementById("app-view");
    if (loginView) loginView.classList.remove("hidden");
    if (appView) appView.classList.add("hidden");
  },

  showDashboard() {
    const loginView = document.getElementById("login-view");
    const appView = document.getElementById("app-view");
    if (loginView) loginView.classList.add("hidden");
    if (appView) appView.classList.remove("hidden");
    this.renderDashboard();
  },

  renderDashboard() {
    const user = APP_STATE.user;
    if (!user) return;

    const route = GRADE_ROUTES[user.grade] || GRADE_ROUTES["6°"];
    const routeModules = route.moduleIds
      .map((id) => MODULES.find((m) => m.id === id))
      .filter(Boolean);

    // Actualizar cabecera y tarjetas de perfil
    this.setText("user-meta", `${user.name} · Grado ${user.grade}`);
    this.setText("welcome-name", `Hola, ${user.name}`);
    this.setText(
      "welcome-sub",
      `Grado ${user.grade} · ${user.group} · Intentos ilimitados`
    );
    this.setText("xp-display", `⚡ ${APP_STATE.xp}`);
    this.setText("grade-badge", user.grade);

    const masteredInGrade = routeModules.filter((m) =>
      APP_STATE.masteredIds.includes(m.id)
    ).length;
    this.setText("mastered-count", `🏆 ${masteredInGrade}`);

    // Banner de calibración
    const calText = document.getElementById("calibration-text");
    if (calText) {
      calText.textContent = APP_STATE.calibrated
        ? `Resultado: ${APP_STATE.calibrationScore}/${APP_STATE.calibrationTotal} micro-retos. Recomendamos avanzar paso a paso en tu ruta de Grado ${user.grade}.`
        : `Diagnóstico disponible para Grado ${user.grade}. Realiza la calibración o inicia desde el Módulo 1.`;
    }

    // Encabezado de ruta
    this.setText("route-grade-badge", `Grado ${user.grade}`);
    this.setText("route-thinking-badge", route.badge);
    this.setText("route-title", route.title);
    this.setText("route-purpose", `Propósito de la ruta: ${route.purpose}`);

    // Renderizar lista completa de módulos de la ruta
    const listContainer = document.getElementById("modules-list");
    if (!listContainer) return;

    listContainer.innerHTML = "";
    routeModules.forEach((mod, index) => {
      const isMastered = APP_STATE.masteredIds.includes(mod.id);
      const card = document.createElement("div");
      card.className = `module-card ${isMastered ? "mastered" : ""}`;
      card.style.cursor = "pointer";

      card.innerHTML = `
        <div class="module-status-icon">${isMastered ? "✓" : index + 1}</div>
        <div class="module-info">
          <div class="module-meta">${mod.dba} · ${mod.topic} · +${mod.xp} XP</div>
          <div class="module-title">${mod.title}</div>
          <div class="module-sub">${
            isMastered
              ? "Dominado · Pulsa para practicar nueva variante"
              : "Disponible · Pulsa para explorar en 3 fases"
          }</div>
        </div>
      `;

      card.addEventListener("click", () => {
        SoundFX.play("click");
        this.openModuleModal(mod);
      });

      listContainer.appendChild(card);
    });

    updateSyncBadge(APP_STATE.syncStatus);
  },

  setText(id, value) {
    const el = document.getElementById(id);
    if (el) el.textContent = value;
  },

  /* ------------------------------------------------------------------------
   * 10. MODAL DE MÓDULO (3 FASES DE DUVAL + SIMULADOR + MICRO-CHEQUEO + RETO)
   * ------------------------------------------------------------------------ */
  openModuleModal(mod) {
    APP_STATE.activeModule = mod;
    APP_STATE.activePhase = 1;
    APP_STATE.microCheckAnswered = false;
    APP_STATE.activeChallenge = mod.generateChallenge();
    APP_STATE.simParams = { ...(mod.defaultSimParams || {}) };

    let modal = document.getElementById("dynamic-module-modal");
    if (!modal) {
      modal = document.createElement("div");
      modal.id = "dynamic-module-modal";
      modal.style.cssText =
        "position:fixed;inset:0;background:rgba(2,6,23,0.88);z-index:9999;display:flex;align-items:center;justify-content:center;padding:16px;overflow-y:auto;";
      document.body.appendChild(modal);
    }

    modal.style.display = "flex";
    this.renderModuleModalContent(modal);
  },

  renderModuleModalContent(modal) {
    const mod = APP_STATE.activeModule;
    const ch = APP_STATE.activeChallenge;
    const controls = getSimulatorControlsConfig(mod.simType, APP_STATE.simParams);

    modal.innerHTML = `
      <div style="background:#0f172a;border:1px solid #1e293b;border-radius:16px;max-width:780px;width:100%;padding:24px;color:#f8fafc;box-shadow:0 20px 50px rgba(0,0,0,0.6);max-height:92vh;overflow-y:auto;">
        <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:14px;">
          <div>
            <span style="font-size:12px;color:#38bdf8;font-weight:700;">${mod.dba} · ${mod.topic} · +${mod.xp} XP</span>
            <h2 style="margin:4px 0 0;font-size:20px;">${mod.title}</h2>
          </div>
          <button id="close-mod-modal" style="background:#1e293b;color:#f8fafc;border:none;border-radius:8px;padding:8px 12px;cursor:pointer;font-weight:700;">✕ Cerrar</button>
        </div>

        <!-- FASE 1: CONCEPTO Y REGISTROS SEMIÓTICOS DE DUVAL -->
        <div style="background:#1e293b;border-radius:12px;padding:14px;margin-bottom:14px;">
          <div style="font-weight:700;color:#34d399;margin-bottom:6px;">Fase 1 · Comprensión Conceptual y Registros de Duval</div>
          <p style="margin:0 0 10px;font-size:14px;line-height:1.5;color:#e2e8f0;">${mod.lesson.concept}</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px;font-size:12.5px;">
            <div style="background:#0f172a;padding:10px;border-radius:8px;border-left:3px solid #38bdf8;">
              <strong style="color:#38bdf8;">Registro Numérico:</strong><br>${mod.lesson.duvalRegisters.numeric}
            </div>
            <div style="background:#0f172a;padding:10px;border-radius:8px;border-left:3px solid #10b981;">
              <strong style="color:#10b981;">Registro Geométrico:</strong><br>${mod.lesson.duvalRegisters.geometric}
            </div>
            <div style="background:#0f172a;padding:10px;border-radius:8px;border-left:3px solid #fbbf24;">
              <strong style="color:#fbbf24;">Registro Verbal:</strong><br>${mod.lesson.duvalRegisters.verbal}
            </div>
          </div>
        </div>

        <!-- LABORATORIO VISUAL INTERACTIVO CANVAS 2D -->
        <div style="background:#0b1324;border:1px solid #1e293b;border-radius:12px;padding:12px;margin-bottom:14px;">
          <canvas id="module-sim-canvas" style="width:100%;height:240px;display:block;border-radius:8px;"></canvas>
          <div id="module-sim-controls" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;margin-top:10px;">
            ${controls
              .map(
                (c) => `
              <label style="font-size:12px;color:#cbd5e1;display:flex;flex-direction:column;gap:4px;">
                <span>${c.label}: <strong id="lbl-${c.key}" style="color:#38bdf8;">${c.value}</strong></span>
                <input type="range" data-param="${c.key}" min="${c.min}" max="${c.max}" step="${c.step}" value="${c.value}" />
              </label>
            `
              )
              .join("")}
          </div>
        </div>

        <!-- FASE 2: MICRO-CHEQUEO CONCEPTUAL -->
        <div style="background:#1e293b;border-radius:12px;padding:14px;margin-bottom:14px;">
          <div style="font-weight:700;color:#fbbf24;margin-bottom:6px;">Fase 2 · Micro-Chequeo Conceptual</div>
          <p style="margin:0 0 10px;font-size:14px;">${mod.microCheck.question}</p>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:8px;">
            ${mod.microCheck.options
              .map(
                (opt, idx) => `
              <button class="mc-opt-btn" data-idx="${idx}" style="background:#0f172a;color:#f8fafc;border:1px solid #334155;border-radius:8px;padding:9px 12px;cursor:pointer;text-align:left;font-size:13px;">
                ${opt}
              </button>
            `
              )
              .join("")}
          </div>
          <div id="mc-feedback" style="margin-top:8px;font-size:13px;font-weight:600;"></div>
        </div>

        <!-- FASE 3: RETO PRÁCTICO PARAMETRIZADO -->
        <div style="background:#1e293b;border-radius:12px;padding:14px;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
            <span style="font-weight:700;color:#38bdf8;">Fase 3 · Reto Práctico de Validación (+${mod.xp} XP)</span>
            <button id="btn-new-variant" style="background:#334155;color:#f8fafc;border:none;border-radius:6px;padding:5px 10px;font-size:12px;cursor:pointer;">↻ Nueva Variante</button>
          </div>
          <p style="margin:0 0 10px;font-size:14px;line-height:1.5;">${ch.prompt}</p>
          <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;">
            <input id="challenge-answer-input" type="number" step="any" placeholder="Escribe tu respuesta numérica..." style="flex:1;min-width:180px;padding:10px 12px;border-radius:8px;border:1px solid #475569;background:#0f172a;color:#f8fafc;font-size:14px;" />
            <span style="font-size:13px;color:#94a3b8;">${ch.unit}</span>
            <button id="btn-submit-challenge" style="background:#10b981;color:#062e22;font-weight:800;border:none;border-radius:8px;padding:10px 16px;cursor:pointer;">Validar Respuesta</button>
            <button id="btn-show-hint" style="background:#334155;color:#f8fafc;border:none;border-radius:8px;padding:10px 12px;cursor:pointer;">💡 Pista</button>
          </div>
          <div id="challenge-feedback" style="margin-top:10px;font-size:13.5px;line-height:1.45;"></div>
        </div>
      </div>
    `;

    // Dibujar Canvas inicial
    const canvas = document.getElementById("module-sim-canvas");
    SimulatorEngine.render(canvas, mod.simType, APP_STATE.simParams);

    // Eventos de deslizadores
    modal.querySelectorAll('input[type="range"]').forEach((slider) => {
      slider.addEventListener("input", (e) => {
        const key = e.target.getAttribute("data-param");
        const val = Number(e.target.value);
        APP_STATE.simParams[key] = val;
        const lbl = document.getElementById(`lbl-${key}`);
        if (lbl) lbl.textContent = val;
        SimulatorEngine.render(canvas, mod.simType, APP_STATE.simParams);
      });
    });

    // Eventos de Micro-Chequeo
    modal.querySelectorAll(".mc-opt-btn").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        const chosen = Number(e.currentTarget.getAttribute("data-idx"));
        const fb = document.getElementById("mc-feedback");
        if (chosen === mod.microCheck.correct) {
          SoundFX.play("success");
          e.currentTarget.style.borderColor = "#10b981";
          e.currentTarget.style.background = "rgba(16,185,129,0.2)";
          fb.style.color = "#34d399";
          fb.textContent = `✓ Correcto: ${mod.microCheck.feedback}`;
        } else {
          SoundFX.play("error");
          e.currentTarget.style.borderColor = "#ef4444";
          fb.style.color = "#f87171";
          fb.textContent = "✕ Revisa el registro numérico e inténtalo de nuevo.";
        }
      });
    });

    // Evento Pista
    document.getElementById("btn-show-hint")?.addEventListener("click", () => {
      SoundFX.play("click");
      const fb = document.getElementById("challenge-feedback");
      fb.style.color = "#fbbf24";
      fb.textContent = `💡 Pista: ${ch.hint}`;
    });

    // Evento Nueva Variante
    document.getElementById("btn-new-variant")?.addEventListener("click", () => {
      SoundFX.play("click");
      APP_STATE.activeChallenge = mod.generateChallenge();
      this.renderModuleModalContent(modal);
    });

    // Evento Validar Reto
    document
      .getElementById("btn-submit-challenge")
      ?.addEventListener("click", () => {
        const raw = document.getElementById("challenge-answer-input")?.value;
        const userVal = Number(raw);
        const fb = document.getElementById("challenge-feedback");
        if (raw === "" || Number.isNaN(userVal)) {
          fb.style.color = "#fbbf24";
          fb.textContent = "Ingresa un valor numérico válido para validar.";
          return;
        }

        const isCorrect = Math.abs(userVal - ch.answer) <= 0.05;
        if (isCorrect) {
          SoundFX.play("success");
          const firstTime = !APP_STATE.masteredIds.includes(mod.id);
          if (firstTime) {
            APP_STATE.masteredIds.push(mod.id);
            APP_STATE.xp += mod.xp;
          } else {
            APP_STATE.xp += 10; // XP extra por práctica de nueva variante
          }
          saveState();
          this.renderDashboard();

          fb.style.color = "#34d399";
          fb.innerHTML = `<strong>✓ ¡Excelente! (+${firstTime ? mod.xp : 10} XP)</strong><br>${ch.explanation}`;
        } else {
          SoundFX.play("error");
          fb.style.color = "#f87171";
          fb.innerHTML = `<strong>✕ Respuesta incorrecta.</strong><br>Pista: ${ch.hint}`;
        }
      });

    // Cerrar modal
    document.getElementById("close-mod-modal")?.addEventListener("click", () => {
      SoundFX.play("click");
      modal.style.display = "none";
    });
  },

  /* ------------------------------------------------------------------------
   * 11. MODO LAB ABIERTO (EXPLORACIÓN LIBRE DE LOS 6 SIMULADORES)
   * ------------------------------------------------------------------------ */
  openLabModal() {
    let modal = document.getElementById("dynamic-lab-modal");
    if (!modal) {
      modal = document.createElement("div");
      modal.id = "dynamic-lab-modal";
      modal.style.cssText =
        "position:fixed;inset:0;background:rgba(2,6,23,0.88);z-index:9999;display:flex;align-items:center;justify-content:center;padding:16px;";
      document.body.appendChild(modal);
    }

    const labs = [
      { type: "proportion", name: "Razones y %" },
      { type: "triangle", name: "Triángulo Dinámico" },
      { type: "rectangle", name: "Rectángulo y Escala" },
      { type: "linear", name: "Función Lineal" },
      { type: "equation", name: "Balanza Algebraica" },
      { type: "statistics", name: "Estadística" }
    ];

    const renderLab = (simType) => {
      APP_STATE.labSimType = simType;
      const defaults = {
        proportion: { numerator: 3, denominator: 4, total: 100 },
        triangle: { base: 10, height: 6, apexOffset: 0 },
        rectangle: { width: 6, height: 4, scale: 1 },
        linear: { m: 2, b: 1, mode: "affine" },
        equation: { a: 2, b: 4, c: 0, d: 14, xTest: 5 },
        statistics: { d1: 5, d2: 8, d3: 10, d4: 12, d5: 15 }
      };
      APP_STATE.simParams = { ...defaults[simType] };
      const controls = getSimulatorControlsConfig(simType, APP_STATE.simParams);

      modal.style.display = "flex";
      modal.innerHTML = `
        <div style="background:#0f172a;border:1px solid #1e293b;border-radius:16px;max-width:740px;width:100%;padding:22px;color:#f8fafc;">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
            <h2 style="margin:0;font-size:19px;">🧪 Laboratorio Matemático Abierto</h2>
            <button id="close-lab-btn" style="background:#1e293b;color:#f8fafc;border:none;border-radius:8px;padding:7px 12px;cursor:pointer;">✕ Cerrar</button>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:12px;">
            ${labs
              .map(
                (l) => `
              <button class="lab-tab-btn" data-type="${l.type}" style="padding:7px 11px;border-radius:8px;border:1px solid ${
                  l.type === simType ? "#38bdf8" : "#334155"
                };background:${
                  l.type === simType ? "#0284c7" : "#1e293b"
                };color:#f8fafc;cursor:pointer;font-size:12.5px;font-weight:600;">
                ${l.name}
              </button>
            `
              )
              .join("")}
          </div>
          <canvas id="open-lab-canvas" style="width:100%;height:260px;display:block;border-radius:10px;"></canvas>
          <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;margin-top:12px;">
            ${controls
              .map(
                (c) => `
              <label style="font-size:12px;color:#cbd5e1;display:flex;flex-direction:column;gap:4px;">
                <span>${c.label}: <strong id="lab-lbl-${c.key}" style="color:#38bdf8;">${c.value}</strong></span>
                <input type="range" data-param="${c.key}" min="${c.min}" max="${c.max}" step="${c.step}" value="${c.value}" />
              </label>
            `
              )
              .join("")}
          </div>
        </div>
      `;

      const canvas = document.getElementById("open-lab-canvas");
      SimulatorEngine.render(canvas, simType, APP_STATE.simParams);

      modal.querySelectorAll(".lab-tab-btn").forEach((b) => {
        b.addEventListener("click", (e) => {
          SoundFX.play("click");
          renderLab(e.currentTarget.getAttribute("data-type"));
        });
      });

      modal.querySelectorAll('input[type="range"]').forEach((slider) => {
        slider.addEventListener("input", (e) => {
          const key = e.target.getAttribute("data-param");
          const val = Number(e.target.value);
          APP_STATE.simParams[key] = val;
          const lbl = document.getElementById(`lab-lbl-${key}`);
          if (lbl) lbl.textContent = val;
          SimulatorEngine.render(canvas, simType, APP_STATE.simParams);
        });
      });

      document.getElementById("close-lab-btn")?.addEventListener("click", () => {
        SoundFX.play("click");
        modal.style.display = "none";
      });
    };

    renderLab(APP_STATE.labSimType);
  },

  /* ------------------------------------------------------------------------
   * 12. MODAL DE CALIBRACIÓN DIAGNÓSTICA (3 MICRO-RETOS)
   * ------------------------------------------------------------------------ */
  openCalibrationModal() {
    const grade = APP_STATE.user?.grade || "6°";
    const questions = getCalibrationQuestions(grade);

    let modal = document.getElementById("dynamic-cal-modal");
    if (!modal) {
      modal = document.createElement("div");
      modal.id = "dynamic-cal-modal";
      modal.style.cssText =
        "position:fixed;inset:0;background:rgba(2,6,23,0.88);z-index:9999;display:flex;align-items:center;justify-content:center;padding:16px;";
      document.body.appendChild(modal);
    }

    modal.style.display = "flex";
    modal.innerHTML = `
      <div style="background:#0f172a;border:1px solid #1e293b;border-radius:16px;max-width:560px;width:100%;padding:22px;color:#f8fafc;">
        <h2 style="margin:0 0 6px;font-size:19px;">🧭 Calibración Diagnóstica · Grado ${grade}</h2>
        <p style="margin:0 0 14px;font-size:13.5px;color:#94a3b8;">Responde los 3 micro-retos para calibrar tu ruta sugerida.</p>
        ${questions
          .map(
            (item, qIdx) => `
          <div style="background:#1e293b;padding:12px;border-radius:10px;margin-bottom:10px;">
            <div style="font-weight:600;font-size:13.5px;margin-bottom:8px;">${qIdx + 1}. ${item.q}</div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;">
              ${item.options
                .map(
                  (opt, oIdx) => `
                <label style="font-size:12.5px;background:#0f172a;padding:7px 9px;border-radius:6px;cursor:pointer;display:flex;align-items:center;gap:6px;">
                  <input type="radio" name="cal_q_${qIdx}" value="${oIdx}" />
                  <span>${opt}</span>
                </label>
              `
                )
                .join("")}
            </div>
          </div>
        `
          )
          .join("")}
        <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:14px;">
          <button id="cancel-cal-btn" style="background:#334155;color:#f8fafc;border:none;border-radius:8px;padding:9px 14px;cursor:pointer;">Cancelar</button>
          <button id="save-cal-btn" style="background:#10b981;color:#062e22;font-weight:800;border:none;border-radius:8px;padding:9px 16px;cursor:pointer;">Guardar Calibración</button>
        </div>
      </div>
    `;

    document.getElementById("cancel-cal-btn")?.addEventListener("click", () => {
      modal.style.display = "none";
    });

    document.getElementById("save-cal-btn")?.addEventListener("click", () => {
      let score = 0;
      questions.forEach((item, idx) => {
        const selected = modal.querySelector(`input[name="cal_q_${idx}"]:checked`);
        if (selected && Number(selected.value) === item.correct) score++;
      });
      APP_STATE.calibrated = true;
      APP_STATE.calibrationScore = score;
      APP_STATE.calibrationTotal = questions.length;
      SoundFX.play("success");
      saveState();
      this.renderDashboard();
      modal.style.display = "none";
    });
  }
};

/* --------------------------------------------------------------------------
 * 13. ARRANQUE DE LA APLICACIÓN Y REGISTRO DE SERVICE WORKER PWA
 * -------------------------------------------------------------------------- */
document.addEventListener("DOMContentLoaded", () => {
  AppController.init();

  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("./sw.js").catch(() => {
      // Registro silencioso en modo local
    });
  }
});