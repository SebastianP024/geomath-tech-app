// =========================================================================
// GEOMATH TECH v3.0 · AUTOR: JHOJAN SEBASTIAN PASACHOA
// Sincronización en tiempo real con Firebase Realtime Database + Modo Offline
// =========================================================================
const FIREBASE_URL = "https://geomath-tech-app-default-rtdb.firebaseio.com";
const CREATOR_DEFAULT_USER = "sebastian";
const CREATOR_DEFAULT_PASS = "1234";
const TEACHER_DEFAULT_USER = "docente";
const TEACHER_DEFAULT_PASS = "1234";

// =========================================================================
// 1. RETROALIMENTACIÓN SENSORIAL (SONIDO WEB AUDIO API + VIBRACIÓN HÁPTICA)
// =========================================================================
let isMuted = JSON.parse(localStorage.getItem("geomath_muted") || "false");
let audioCtx = null;

function playSound(type) {
  if (isMuted) return;
  try {
    if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === "suspended") audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.connect(gain);
    gain.connect(audioCtx.destination);

    const now = audioCtx.currentTime;
    if (type === "snap") {
      osc.type = "sine";
      osc.frequency.setValueAtTime(520, now);
      gain.gain.setValueAtTime(0.04, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.05);
      osc.start(now);
      osc.stop(now + 0.05);
    } else if (type === "success") {
      osc.type = "triangle";
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.setValueAtTime(659.25, now + 0.09);
      osc.frequency.setValueAtTime(783.99, now + 0.18);
      gain.gain.setValueAtTime(0.08, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.35);
      osc.start(now);
      osc.stop(now + 0.35);
    } else if (type === "badge") {
      osc.type = "sine";
      osc.frequency.setValueAtTime(587.33, now);
      osc.frequency.setValueAtTime(880, now + 0.12);
      gain.gain.setValueAtTime(0.09, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.45);
      osc.start(now);
      osc.stop(now + 0.45);
    } else if (type === "hint") {
      osc.type = "sine";
      osc.frequency.setValueAtTime(340, now);
      osc.frequency.setValueAtTime(290, now + 0.1);
      gain.gain.setValueAtTime(0.05, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
      osc.start(now);
      osc.stop(now + 0.22);
    }
  } catch (e) {}
}

function triggerHaptic(pattern) {
  if (!isMuted && navigator.vibrate) {
    try { navigator.vibrate(pattern); } catch (e) {}
  }
}

// =========================================================================
// 2. BANCO CURRICULAR DBA (18 MÓDULOS · GRADOS 6° A 11° + SEMIÓTICA DUVAL)
// =========================================================================
const TOPIC_BANK = [
 // -------------------- GRADO 6.° (7 MÓDULOS DBA COMPLETOS) --------------------
  {
    id: "g6_prop_01",
    grade: "6°",
    dba: "DBA 1, 2 y 3 · Grado 6.° · Razones y Porcentajes",
    thinking: "Pensamiento Numérico y Sistemas Numéricos",
    duval: "Registro Fraccionario (a/b) ↔ Registro Gráfico (Cuadrícula 10×10) ↔ Decimal y Porcentual",
    title: "1. Razones, Proporciones y Porcentaje Visual",
    simType: "proportion_grid",
    xp: 55,
    lesson: {
      subtitle: "Equivalencia triple entre fracción, número decimal y tanto por ciento (%)",
      explanation: "Un porcentaje (%) expresa una razón de proporcionalidad cuyo consecuente siempre es 100. Al representar una fracción sobre una cuadrícula de 10 × 10 = 100 unidades iguales, visualizamos cuántas centésimas corresponden al todo. Referentes clave: 50% = 1/2 = 0.50; 25% = 1/4 = 0.25; 20% = 1/5 = 0.20; 10% = 1/10 = 0.10. Error frecuente: confundir 5% (0.05 = 5 cuadros) con 50% (0.50 = 50 cuadros).",
      example: "Paso 1: Tomamos la razón 3 de cada 5 (3/5). Paso 2: Amplificamos multiplicando numerador y denominador por 20 → (3×20)/(5×20) = 60/100. Paso 3: Convertimos a decimal (60 ÷ 100 = 0.60) y a porcentaje (60%), iluminando 6 filas completas de la cuadrícula.",
      rule: "Divide el numerador entre el denominador (o amplifica a denominador 100) para determinar cuántos cuadros exactos iluminar."
    },
    generateChallenge() {
      const cases = [
        { frac: "1/4", pct: 25, explain: "1 ÷ 4 = 0.25, que corresponde a 25 de 100 unidades." },
        { frac: "2/5", pct: 40, explain: "2 ÷ 5 = 0.40, equivalente a 40 de 100 unidades." },
        { frac: "1/2", pct: 50, explain: "1 ÷ 2 = 0.50, exactamente la mitad (50 de 100 unidades)." },
        { frac: "3/5", pct: 60, explain: "3 ÷ 5 = 0.60, equivalente a 60 de 100 unidades." },
        { frac: "3/4", pct: 75, explain: "3 ÷ 4 = 0.75, equivalente a 75 de 100 unidades." },
        { frac: "4/5", pct: 80, explain: "4 ÷ 5 = 0.80, equivalente a 80 de 100 unidades." }
      ];
      const pick = cases[Math.floor(Math.random() * cases.length)];
      return {
        targetPct: pick.pct,
        goal: `Representa en la cuadrícula el porcentaje equivalente a la razón ${pick.frac}.`,
        sliders: [{ id: "pct", label: "Porcentaje seleccionado (%)", min: 5, max: 100, step: 5, initial: 10 }],
        smartHint(params) {
          return params.pct < pick.pct
            ? `Tu selección (${params.pct}%) es menor que ${pick.frac}. ${pick.explain}`
            : `Te pasaste (${params.pct}%). ${pick.explain}`;
        },
        microCheck: {
          question: `¿Por qué ${pick.frac} equivale exactamente al ${pick.pct}%?`,
          options: [
            `Porque al amplificar ${pick.frac} a denominador 100 se obtiene ${pick.pct}/100 (${(pick.pct / 100).toFixed(2)})`,
            `Porque se suma 100 al numerador y al denominador de ${pick.frac}`,
            `Porque todos los porcentajes son siempre múltiplos de 3`
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g6_frac_dec_02",
    grade: "6°",
    dba: "DBA 1 y 2 · Grado 6.° · Fracciones Decimales y Orden",
    thinking: "Pensamiento Numérico y Sistemas Numéricos",
    duval: "Registro Fraccionario (p/20, p/10) ↔ Registro Decimal (0.ab) ↔ Cuadrícula 10×10",
    title: "2. Fracciones Decimales, Particiones y Comparación",
    simType: "proportion_grid",
    xp: 55,
    lesson: {
      subtitle: "Transformación de fracciones con denominadores 10 y 20 a centésimas",
      explanation: "En el sistema decimal, cada décima (1/10) contiene 10 centésimas (10/100 = 0.10), y cada veinteavo (1/20) equivale a 5 centésimas (5/100 = 0.05). Esta descomposición permite comparar rápidamente qué fracción representa una mayor porción de una unidad o presupuesto.",
      example: "Contexto real: Si en una prueba de 20 preguntas aciertas 13 (13/20), amplificamos por 5: (13×5)/(20×5) = 65/100 = 0.65 = 65% de acierto.",
      rule: "Si el denominador es 10, multiplica por 10; si el denominador es 20, multiplica por 5 para hallar el porcentaje exacto."
    },
    generateChallenge() {
      const cases = [
        { frac: "3/10", pct: 30, explain: "3 décimas son 30 centésimas (3 × 10 = 30%)." },
        { frac: "7/20", pct: 35, explain: "Cada veinteavo vale 5%: 7 × 5 = 35%." },
        { frac: "9/20", pct: 45, explain: "9 × 5 = 45 centésimas (45%)." },
        { frac: "7/10", pct: 70, explain: "7 décimas son 70 centésimas (70%)." },
        { frac: "17/20", pct: 85, explain: "17 × 5 = 85 centésimas (85%)." },
        { frac: "9/10", pct: 90, explain: "9 décimas son 90 centésimas (90%)." }
      ];
      const pick = cases[Math.floor(Math.random() * cases.length)];
      return {
        targetPct: pick.pct,
        goal: `Convierte la fracción ${pick.frac} a centésimas en la cuadrícula visual.`,
        sliders: [{ id: "pct", label: "Centésimas sombreadas (%)", min: 5, max: 100, step: 5, initial: 15 }],
        smartHint(params) {
          return params.pct < pick.pct
            ? `Faltan cuadros: ${pick.frac} representa una porción mayor. ${pick.explain}`
            : `Sobran cuadros: ${pick.frac} es menor que ${params.pct}%. ${pick.explain}`;
        },
        microCheck: {
          question: `¿Cuál de las siguientes comparaciones respecto a ${pick.frac} (${pick.pct}%) es verdadera?`,
          options: [
            `${pick.frac} equivale al decimal ${(pick.pct / 100).toFixed(2)} y representa ${pick.pct} de cada 100 partes`,
            `${pick.frac} es mayor que 1 unidad completa`,
            `${pick.frac} equivale a 0.0${pick.pct}`
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g6_tri_01",
    grade: "6°",
    dba: "DBA 4 y 5 · Grado 6.° · Área de Polígonos",
    thinking: "Pensamiento Espacial y Sistemas Geométricos",
    duval: "Registro Figural (Triángulo) ↔ Registro Métrico-Algebraico (A = b·h/2)",
    title: "3. Área Dinámica del Triángulo e Invariancia",
    simType: "geometry_triangle",
    xp: 60,
    lesson: {
      subtitle: "Relación entre el triángulo y el rectángulo circunscrito de igual base y altura",
      explanation: "Todo triángulo ocupa exactamente la mitad de la superficie de un rectángulo que comparte su misma base (b) y altura perpendicular (h): A = (b × h) / 2. Dos triángulos pueden tener formas muy distintas, pero si conservan igual producto b × h, encierran exactamente la misma área. Error frecuente: olvidar dividir entre 2 al multiplicar base por altura.",
      example: "Paso 1: Para construir un triángulo de 18 cm², duplicamos el área objetivo: 18 × 2 = 36 cm². Paso 2: Buscamos dos factores de 36, por ejemplo b = 9 cm y h = 4 cm. Paso 3: Verificamos A = (9 × 4) / 2 = 36 / 2 = 18 cm².",
      rule: "Multiplica el área objetivo por 2 y ajusta la base (b) y la altura (h) hasta que b × h sea igual a ese doble."
    },
    generateChallenge() {
      const targets = [12, 15, 18, 20, 24, 30];
      const targetArea = targets[Math.floor(Math.random() * targets.length)];
      return {
        targetArea,
        goal: `Construye un triángulo cuya superficie sea exactamente ${targetArea} cm².`,
        sliders: [
          { id: "base", label: "Base (b) en cm", min: 2, max: 12, step: 1, initial: 4 },
          { id: "height", label: "Altura (h) en cm", min: 2, max: 12, step: 1, initial: 3 }
        ],
        smartHint(params) {
          const cur = (params.base * params.height) / 2;
          return cur < targetArea
            ? `Tu área actual es ${cur} cm² (falta superficie). Aumenta la base o la altura hasta que b × h = ${targetArea * 2}.`
            : `Tu área actual es ${cur} cm² (excede ${targetArea} cm²). Reduce la base o la altura para que b × h = ${targetArea * 2}.`;
        },
        microCheck: {
          question: `Si duplicas la base de tu triángulo manteniendo constante la altura, ¿qué ocurre con el área de ${targetArea} cm²?`,
          options: [
            `Se duplica a ${targetArea * 2} cm², porque el área es directamente proporcional a la base`,
            `Permanece igual en ${targetArea} cm²`,
            `Se reduce a la mitad (${targetArea / 2} cm²)`
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g6_rect_01",
    grade: "6°",
    dba: "DBA 4 y 5 · Grado 6.° · Perímetro y Área",
    thinking: "Pensamiento Métrico y Sistemas de Medidas",
    duval: "Registro Geométrico ↔ Registro Numérico-Ecuacional (P = 2b+2h, A = b·h)",
    title: "4. Perímetro vs. Área en Rectángulos",
    simType: "geometry_rect",
    xp: 65,
    lesson: {
      subtitle: "Diferenciación entre contorno lineal (1D) y superficie interior (2D)",
      explanation: "El perímetro mide la longitud total del contorno cerrado (P = 2b + 2h, en cm o m), mientras que el área cuantifica la región interior cubierta por unidades cuadradas (A = b × h, en cm² o m²). Figuras con igual perímetro pueden encerrar áreas muy diferentes: cuanto más se acerca un rectángulo a un cuadrado, mayor área encierra.",
      example: "Contexto real: Para cercar un jardín rectangular de 24 m² con 20 m de malla, buscamos dos números que sumen la mitad del perímetro (b + h = 10) y multipliquen 24: b = 6 m y h = 4 m.",
      rule: "Divide el perímetro pedido entre 2 para hallar b + h, y busca dos medidas con esa suma cuyo producto sea el área objetivo."
    },
    generateChallenge() {
      const pairs = [
        { b: 5, h: 3 },
        { b: 6, h: 4 },
        { b: 7, h: 3 },
        { b: 8, h: 4 },
        { b: 9, h: 3 }
      ];
      const pick = pairs[Math.floor(Math.random() * pairs.length)];
      const targetArea = pick.b * pick.h;
      const targetPerimeter = 2 * pick.b + 2 * pick.h;
      return {
        targetArea,
        targetPerimeter,
        goal: `Construye un rectángulo con Área = ${targetArea} cm² y Perímetro = ${targetPerimeter} cm.`,
        sliders: [
          { id: "base", label: "Base (b) en cm", min: 2, max: 12, step: 1, initial: 2 },
          { id: "height", label: "Altura (h) en cm", min: 2, max: 10, step: 1, initial: 2 }
        ],
        smartHint(params) {
          const a = params.base * params.height;
          const p = 2 * params.base + 2 * params.height;
          return `Tienes Área = ${a} cm² y Perímetro = ${p} cm. Necesitas dos lados que sumen ${targetPerimeter / 2} cm y multiplicados den ${targetArea}.`;
        },
        microCheck: {
          question: `¿Por qué el perímetro (${targetPerimeter} cm) se mide en cm y el área (${targetArea} cm²) en cm²?`,
          options: [
            `Porque el perímetro suma longitudes lineales (1D) y el área multiplica dos dimensiones (2D)`,
            `Porque el área siempre debe ser un número mayor que el perímetro`,
            `Porque los rectángulos tienen 4 ángulos rectos`
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g6_scale_05",
    grade: "6°",
    dba: "DBA 4 y 6 · Grado 6.° · Escalas y Semejanza Geométrica",
    thinking: "Pensamiento Espacial y Sistemas Geométricos",
    duval: "Registro Visual (Ampliación k) ↔ Registro Métrico (P' = k·P, A' = k²·A)",
    title: "5. Escalamiento Geométrico: Efecto en Perímetro y Área",
    simType: "geometry_rect",
    xp: 70,
    lesson: {
      subtitle: "Cómo crecen el perímetro y el área cuando duplicas o triplicas las dimensiones",
      explanation: "Cuando ampliamos una figura rectangular por un factor de escala k (multiplicando tanto la base como la altura por k), su perímetro crece proporcionalmente por k, pero su área se multiplica por k². Por ejemplo, al duplicar ambos lados (k = 2), el perímetro se duplica, ¡pero el área se cuadruplica (2² = 4)!",
      example: "Un rectángulo base de 3 cm × 2 cm tiene P = 10 cm y A = 6 cm². Si lo ampliamos al doble (k = 2), sus nuevos lados son 6 cm × 4 cm, logrando P = 20 cm (2×10) y A = 24 cm² (4×6).",
      rule: "Multiplica las dimensiones iniciales dadas por el factor de escala pedido y verifica el nuevo perímetro y área."
    },
    generateChallenge() {
      const scenarios = [
        { b0: 3, h0: 2, k: 2 },
        { b0: 4, h0: 2, k: 2 },
        { b0: 3, h0: 2, k: 3 },
        { b0: 5, h0: 3, k: 2 }
      ];
      const sc = scenarios[Math.floor(Math.random() * scenarios.length)];
      const targetArea = sc.b0 * sc.k * sc.h0 * sc.k;
      const targetPerimeter = 2 * (sc.b0 * sc.k + sc.h0 * sc.k);
      return {
        targetArea,
        targetPerimeter,
        goal: `Amplía un rectángulo inicial de ${sc.b0}×${sc.h0} cm a escala k = ${sc.k} (multiplica base y altura por ${sc.k}).`,
        sliders: [
          { id: "base", label: "Base ampliada (cm)", min: 2, max: 12, step: 1, initial: sc.b0 },
          { id: "height", label: "Altura ampliada (cm)", min: 2, max: 10, step: 1, initial: sc.h0 }
        ],
        smartHint(params) {
          return `Multiplica la base inicial (${sc.b0}) por ${sc.k} y la altura inicial (${sc.h0}) por ${sc.k} para alcanzar Área = ${targetArea} cm² y Perímetro = ${targetPerimeter} cm.`;
        },
        microCheck: {
          question: `Al multiplicar tanto la base como la altura por k = ${sc.k}, ¿por qué factor se multiplicó el área original?`,
          options: [
            `Por k² = ${sc.k * sc.k}, porque ambas dimensiones (base y altura) se multiplicaron por ${sc.k}`,
            `Por k = ${sc.k}, igual que el perímetro`,
            `Por 2k = ${2 * sc.k}`
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g6_stat_06",
    grade: "6°",
    dba: "DBA 10 y 11 · Grado 6.° · Interpretación Estadística",
    thinking: "Pensamiento Aleatorio y Sistemas de Datos",
    duval: "Registro Numérico (Conjunto de Datos) ↔ Registro Gráfico (Barras) ↔ Promedio",
    title: "6. Reparto Equitativo y Media Aritmética",
    simType: "statistics_central",
    xp: 65,
    lesson: {
      subtitle: "El promedio como punto de equilibrio de un conjunto de observaciones",
      explanation: "La media aritmética (x̄) representa el valor que tendría cada dato si la suma total se repartiera en partes exactamente iguales entre todos los elementos: x̄ = (Suma de datos) / n. Para obtener una media deseada en 5 datos, la suma total de los 5 valores debe ser exactamente 5 × x̄.",
      example: "Si cuatro notas son [4, 6, 6, 8] (suman 24) y queremos un promedio de 6.0 en 5 notas, la suma total debe ser 5 × 6 = 30, así que la quinta nota debe ser 30 - 24 = 6.",
      rule: "Multiplica la media objetivo por 5 y réstale la suma de los cuatro datos fijos para hallar X₅."
    },
    generateChallenge() {
      const baseData = [4, 6, 6, 8];
      const targetMeans = [6, 7, 8];
      const targetMean = targetMeans[Math.floor(Math.random() * targetMeans.length)];
      const neededX5 = targetMean * 5 - 24;
      return {
        baseData,
        targetMean,
        goal: `Ajusta el quinto registro (X₅) junto a [4, 6, 6, 8] para lograr un reparto equitativo (Media) de ${targetMean}.0.`,
        sliders: [{ id: "x5", label: "Quinto dato (X₅)", min: 2, max: 26, step: 1, initial: 4 }],
        smartHint(params) {
          const sum = 24 + params.x5;
          return `Los primeros 4 datos suman 24. Con X₅ = ${params.x5}, el total es ${sum} (Media = ${(sum / 5).toFixed(1)}). Busca que sumen ${targetMean * 5}.`;
        },
        microCheck: {
          question: `Para que 5 datos tengan una media aritmética de ${targetMean}.0, ¿cuánto deben sumar en total?`,
          options: [
            `${targetMean * 5}, porque Media × Cantidad de datos = Suma total (${targetMean} × 5)`,
            `${targetMean + 5}`,
            `${neededX5}`
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g6_eq_07",
    grade: "6°",
    dba: "DBA 8 y 9 · Grado 6.° · Pensamiento Variacional Inicial",
    thinking: "Pensamiento Variacional y Sistemas Algebraicos",
    duval: "Registro Verbal (Cantidad Desconocida) ↔ Registro Simbólico (ax + b = c) ↔ Balanza",
    title: "7. Introducción a las Incógnitas y Equilibrio Numérico",
    simType: "equation_balance",
    xp: 70,
    lesson: {
      subtitle: "Hallar valores desconocidos mediante operaciones inversas en igualdad",
      explanation: "Desde grado 6.° modelamos situaciones donde un número desconocido 'x' se multiplica y se suma con cantidades conocidas para igualar un total. Una igualdad funciona como una balanza de dos platillos: ambos lados deben arrojar exactamente el mismo resultado numérico.",
      example: "Si el doble de un número más 4 es igual a 14 (2x + 4 = 14), restamos 4 (2x = 10) y dividimos entre 2 para descubrir que x = 5.",
      rule: "Prueba o calcula el valor de x que hace que el cálculo del platillo izquierdo coincida con el número de la derecha."
    },
    generateChallenge() {
      const a = 2;
      const targetX = [3, 4, 5, 6, 7][Math.floor(Math.random() * 5)];
      const b = [2, 4, 6][Math.floor(Math.random() * 3)];
      const targetC = a * targetX + b;
      return {
        coefA: a,
        constB: b,
        targetC,
        targetX,
        goal: `Encuentra el número desconocido x que equilibra: 2x + ${b} = ${targetC}.`,
        sliders: [{ id: "x", label: "Valor de x", min: 0, max: 10, step: 1, initial: 1 }],
        smartHint(params) {
          const left = a * params.x + b;
          return left < targetC
            ? `2(${params.x}) + ${b} = ${left}, aún es menor que ${targetC}. Sube el valor de x.`
            : `2(${params.x}) + ${b} = ${left}, supera a ${targetC}. Baja el valor de x.`;
        },
        microCheck: {
          question: `Si 2x + ${b} = ${targetC}, ¿cuánto vale únicamente el término 2x antes de dividir entre 2?`,
          options: [
            `${targetC - b}, resultado de restar ${b} a ${targetC}`,
            `${targetC + b}`,
            `${targetX}`
          ],
          correctIdx: 0
        }
      };
    }
  },

  // -------------------- GRADO 7.° (7 MÓDULOS DBA COMPLETOS) --------------------
  {
    id: "g7_prop_dir_01",
    grade: "7°",
    dba: "DBA 1, 2 y 3 · Grado 7.° · Proporcionalidad y Porcentajes Aplicados",
    thinking: "Pensamiento Numérico y Sistemas Numéricos",
    duval: "Registro Proporcional (a/b = c/d) ↔ Registro Gráfico (Cuadrícula 100) ↔ Decimal",
    title: "1. Proporcionalidad Directa y Variación Porcentual",
    simType: "proportion_grid",
    xp: 65,
    lesson: {
      subtitle: "Constante de proporcionalidad k = y/x y cálculo de razones sobre 100",
      explanation: "Dos magnitudes son directamente proporcionales cuando su cociente k = y/x permanece constante. En el ámbito financiero y comercial (descuentos, impuestos como el IVA o tasas de interés), toda razón a/b puede escalarse a una base 100 mediante la proporción a/b = p/100.",
      example: "Si 7 de cada 25 estudiantes pertenecen al semillero de ciencias (7/25), multiplicamos por 4 para llevar la base a 100: (7×4)/(25×4) = 28/100 = 28% (pero usando múltiplos de 5: 3/20 = 15%).",
      rule: "Plantea la proporción a/b = p/100 y despeja p = (a × 100) / b para ubicar el porcentaje exacto."
    },
    generateChallenge() {
      const cases = [
        { frac: "3/20", pct: 15, explain: "3 ÷ 20 = 0.15, equivalente al 15%." },
        { frac: "7/20", pct: 35, explain: "7 ÷ 20 = 0.35, equivalente al 35%." },
        { frac: "11/20", pct: 55, explain: "11 ÷ 20 = 0.55, equivalente al 55%." },
        { frac: "13/20", pct: 65, explain: "13 ÷ 20 = 0.65, equivalente al 65%." },
        { frac: "19/20", pct: 95, explain: "19 ÷ 20 = 0.95, equivalente al 95%." }
      ];
      const pick = cases[Math.floor(Math.random() * cases.length)];
      return {
        targetPct: pick.pct,
        goal: `Escala la razón proporcional ${pick.frac} a base 100 en la cuadrícula.`,
        sliders: [{ id: "pct", label: "Porcentaje proporcional (%)", min: 5, max: 100, step: 5, initial: 10 }],
        smartHint(params) {
          return params.pct < pick.pct
            ? `Tu porcentaje (${params.pct}%) es menor que ${pick.frac}. ${pick.explain}`
            : `Te excediste (${params.pct}%). ${pick.explain}`;
        },
        microCheck: {
          question: `En la proporción ${pick.frac} = p/100, ¿qué operación permite hallar directamente p = ${pick.pct}?`,
          options: [
            `Multiplicar el numerador por 100 y dividir entre el denominador`,
            `Sumar numerador y denominador`,
            `Restar el numerador de 100`
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g7_eq_01",
    grade: "7°",
    dba: "DBA 7 · Grado 7.° · Ecuaciones Lineales en Enteros",
    thinking: "Pensamiento Variacional y Sistemas Algebraicos",
    duval: "Registro Algebraico (ax + b = c) ↔ Modelo Analógico (Balanza en Equilibrio)",
    title: "2. Equilibrio en Ecuaciones de Primer Grado",
    simType: "equation_balance",
    xp: 70,
    lesson: {
      subtitle: "Propiedad uniforme de la igualdad y manejo de signos negativos",
      explanation: "Una ecuación lineal ax + b = c establece una equivalencia entre dos expresiones algebraicas. Según la Propiedad Uniforme de la Igualdad, si sumamos o restamos un mismo número en ambos miembros, el equilibrio se conserva. Si b es negativo (ej. 3x - 4 = 11), su operación inversa es sumar 4 en ambos lados. Error frecuente: operar términos con 'x' con términos independientes.",
      example: "Resolver 3x - 4 = 11: Paso 1 (Inverso aditivo): sumamos 4 en ambos platillos → 3x = 15. Paso 2 (Inverso multiplicativo): dividimos entre 3 → x = 5. Paso 3 (Comprobación): 3(5) - 4 = 11.",
      rule: "Desliza el valor de 'x' hasta que el platillo izquierdo iguale exactamente al platillo derecho."
    },
    generateChallenge() {
      const a = [2, 3][Math.floor(Math.random() * 2)];
      const targetX = [2, 3, 4, 5, 6][Math.floor(Math.random() * 5)];
      const b = [-4, -2, 3, 5][Math.floor(Math.random() * 4)];
      const targetC = a * targetX + b;
      const signB = b >= 0 ? `+ ${b}` : `- ${Math.abs(b)}`;
      return {
        coefA: a,
        constB: b,
        targetC,
        targetX,
        goal: `Equilibra la balanza resolviendo la ecuación: ${a}x ${signB} = ${targetC}.`,
        sliders: [{ id: "x", label: "Valor de la incógnita (x)", min: 0, max: 10, step: 1, initial: 1 }],
        smartHint(params) {
          const left = a * params.x + b;
          return left < targetC
            ? `Con x = ${params.x}, el lado izquierdo vale ${left} (menor que ${targetC}). Aumenta el valor de x.`
            : `Con x = ${params.x}, el lado izquierdo vale ${left} (mayor que ${targetC}). Disminuye el valor de x.`;
        },
        microCheck: {
          question: `En la ecuación ${a}x ${signB} = ${targetC}, ¿cuál es el primer paso algebraico correcto para despejar x?`,
          options: [
            `Aplicar la operación inversa de ${signB} en ambos lados de la igualdad`,
            `Dividir ${targetC} entre ${a} antes de mover ${signB}`,
            `Sumar ${a} + ${b} para obtener (${a + b})x`
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g7_lin_01",
    grade: "7°",
    dba: "DBA 7 y 8 · Grado 7.° · Variación Lineal y Afín",
    thinking: "Pensamiento Variacional y Sistemas Algebraicos",
    duval: "Registro Algebraico f(x) = bx + c ↔ Registro Cartesiano (Recta)",
    title: "3. Pendiente, Intercepto y Tasa de Cambio Lineal",
    simType: "polynomial",
    xp: 75,
    lesson: {
      subtitle: "Interpretación geométrica de la pendiente (b) y la ordenada al origen (c)",
      explanation: "En una función lineal o afín f(x) = bx + c (manteniendo a = 0), el parámetro 'b' representa la pendiente o tasa de cambio constante (cuántas unidades sube o baja Y por cada unidad que avanza X), mientras que 'c' indica el punto de corte con el eje vertical Y en (0, c). Si b > 0 la recta crece; si b < 0 decrece.",
      example: "Contexto real: Un servicio técnico cobra $20.000 de visita (c) más $10.000 por hora (b). En el plano: f(x) = 2x - 1 cruza el eje Y en (0, -1) y sube 2 unidades por cada paso a la derecha.",
      rule: "Mantén a = 0 para trabajar con una línea recta, fija 'c' en el corte con Y y ajusta 'b'."
    },
    generateChallenge() {
      const bOpts = [-3, -2, 2, 3];
      const cOpts = [-2, -1, 1, 2];
      const tb = bOpts[Math.floor(Math.random() * bOpts.length)];
      const tc = cOpts[Math.floor(Math.random() * cOpts.length)];
      return {
        target: { a: 0, b: tb, c: tc },
        goal: `Construye una recta (a = 0) con pendiente b = ${tb} e intercepto c = ${tc}.`,
        sliders: [
          { id: "a", label: "Curvatura (a)", min: -1, max: 1, step: 1, initial: 0 },
          { id: "b", label: "Pendiente (b)", min: -4, max: 4, step: 1, initial: 1 },
          { id: "c", label: "Intercepto (c)", min: -4, max: 4, step: 1, initial: 0 }
        ],
        smartHint(params) {
          if (params.a !== 0) return "Recuerda dejar a = 0 para que la gráfica sea una línea recta y no una parábola.";
          if (params.c !== tc) return `Tu recta corta el eje Y en ${params.c}, pero la meta verde lo corta en c = ${tc}.`;
          return `El corte en Y es correcto, pero ajusta la inclinación (pendiente b) hasta llegar a ${tb}.`;
        },
        microCheck: {
          question: `¿Qué indica el signo ${tb > 0 ? "positivo" : "negativo"} de la pendiente b = ${tb} en la gráfica?`,
          options: [
            tb > 0
              ? "Que la función es creciente: al aumentar x, el valor de y también aumenta"
              : "Que la función es decreciente: al aumentar x, el valor de y disminuye",
            "Que la recta nunca corta el eje vertical Y",
            "Que la gráfica tiene forma de parábola"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g7_prop_graph_04",
    grade: "7°",
    dba: "DBA 2 y 7 · Grado 7.° · Proporcionalidad Directa en el Plano",
    thinking: "Pensamiento Variacional y Sistemas Algebraicos",
    duval: "Registro Tabular (y = k·x) ↔ Registro Cartesiano (Recta por el Origen)",
    title: "4. Función de Proporcionalidad Directa (Corte en el Origen)",
    simType: "polynomial",
    xp: 75,
    lesson: {
      subtitle: "Diferencia entre proporcionalidad directa f(x) = bx y función afín f(x) = bx + c",
      explanation: "Toda relación de proporcionalidad directa entre dos variables x e y se modela mediante f(x) = bx (con a = 0 y c = 0). Su característica geométrica distintiva es que la línea recta pasa obligatoriamente por el origen de coordenadas (0, 0), ya que cuando x = 0 entonces y = 0.",
      example: "Si cada cuaderno cuesta $3.000, por 0 cuadernos pagas $0 (c = 0) y por x cuadernos pagas f(x) = 3x. La constante de proporcionalidad es b = 3.",
      rule: "Asegúrate de dejar a = 0 y c = 0 para que la recta cruce exactamente por (0, 0) con la pendiente b indicada."
    },
    generateChallenge() {
      const kOpts = [-3, -2, 2, 3, 4];
      const tk = kOpts[Math.floor(Math.random() * kOpts.length)];
      return {
        target: { a: 0, b: tk, c: 0 },
        goal: `Modela una proporcionalidad directa pura (a = 0, c = 0) con constante k = b = ${tk}.`,
        sliders: [
          { id: "a", label: "Curvatura (a)", min: -1, max: 1, step: 1, initial: 0 },
          { id: "b", label: "Constante k (b)", min: -4, max: 4, step: 1, initial: 1 },
          { id: "c", label: "Intercepto (c)", min: -3, max: 3, step: 1, initial: 1 }
        ],
        smartHint(params) {
          if (params.a !== 0 || params.c !== 0) return "Para que sea proporcionalidad directa, la recta debe pasar por (0, 0): fija a = 0 y c = 0.";
          return `Ajusta la constante de proporcionalidad b hasta ${tk}.`;
        },
        microCheck: {
          question: `¿Por qué una recta que corta el eje Y en (0, 3) NO representa una proporcionalidad directa?`,
          options: [
            "Porque en la proporcionalidad directa si x = 0 debe cumplirse y = 0 (c = 0)",
            "Porque las rectas proporcionales siempre son horizontales",
            "Porque la pendiente no puede ser entera"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g7_area_var_05",
    grade: "7°",
    dba: "DBA 4, 5 y 6 · Grado 7.° · Variación Métrica y Polígonos",
    thinking: "Pensamiento Métrico y Sistemas de Medidas",
    duval: "Registro Verbal-Ecuacional ↔ Registro Geométrico (Rectángulo Restringido)",
    title: "5. Resolución de Problemas Métricos con Doble Condición",
    simType: "geometry_rect",
    xp: 75,
    lesson: {
      subtitle: "Determinación de dimensiones desconocidas a partir de perímetro y superficie",
      explanation: "En grado 7.° articulamos el álgebra con la geometría: dadas dos restricciones simultáneas sobre un rectángulo (su perímetro total P = 2b + 2h y su área A = b × h), debemos encontrar el par único de dimensiones (b, h) que satisface ambas ecuaciones a la vez.",
      example: "Si P = 28 cm (entonces b + h = 14) y A = 45 cm², probamos parejas que sumen 14: 9 + 5 = 14 y 9 × 5 = 45. Las dimensiones son 9 cm y 5 cm.",
      rule: "Halla primero el semiperímetro (P ÷ 2) y busca dos números con esa suma cuyo producto sea A."
    },
    generateChallenge() {
      const pairs = [
        { b: 9, h: 5 },
        { b: 10, h: 4 },
        { b: 8, h: 6 },
        { b: 11, h: 4 }
      ];
      const pick = pairs[Math.floor(Math.random() * pairs.length)];
      const targetArea = pick.b * pick.h;
      const targetPerimeter = 2 * (pick.b + pick.h);
      return {
        targetArea,
        targetPerimeter,
        goal: `Determina las dimensiones del rectángulo con Perímetro = ${targetPerimeter} cm y Área = ${targetArea} cm².`,
        sliders: [
          { id: "base", label: "Base (b) en cm", min: 2, max: 12, step: 1, initial: 4 },
          { id: "height", label: "Altura (h) en cm", min: 2, max: 10, step: 1, initial: 3 }
        ],
        smartHint(params) {
          return `Recuerda que b + h debe ser igual a ${targetPerimeter / 2} cm y b × h debe dar ${targetArea} cm².`;
        },
        microCheck: {
          question: `Si conoces el perímetro P de un rectángulo y su base b, ¿cómo expresas algebraicamente su altura h?`,
          options: [
            "h = (P - 2b) / 2",
            "h = P - b",
            "h = P / (2b)"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g7_tri_comp_06",
    grade: "7°",
    dba: "DBA 4 y 5 · Grado 7.° · Estrategias de Cálculo de Áreas",
    thinking: "Pensamiento Espacial y Sistemas Geométricos",
    duval: "Registro Ecuacional (h = 2A/b) ↔ Registro Figural (Triángulo)",
    title: "6. Cálculo Inverso de Dimensiones en Triángulos",
    simType: "geometry_triangle",
    xp: 75,
    lesson: {
      subtitle: "Despeje de base o altura a partir de una superficie triangular conocida",
      explanation: "A partir de la fórmula A = (b × h) / 2, podemos despejar cualquiera de las dimensiones lineales si conocemos el área total: b = (2A) / h y h = (2A) / b. Esta habilidad permite diseñar piezas triangulares con restricciones de espacio.",
      example: "Si un vitral triangular debe tener A = 27 cm² y su base mide b = 9 cm, su altura obligatoria es h = (2 × 27) / 9 = 54 / 9 = 6 cm.",
      rule: "Duplica el área objetivo (2A) y construye un triángulo cuyas dimensiones b y h multipliquen 2A."
    },
    generateChallenge() {
      const cases = [
        { b: 9, h: 6, area: 27 },
        { b: 8, h: 7, area: 28 },
        { b: 10, h: 7, area: 35 },
        { b: 12, h: 6, area: 36 }
      ];
      const pick = cases[Math.floor(Math.random() * cases.length)];
      return {
        targetArea: pick.area,
        goal: `Diseña un triángulo de área exacta A = ${pick.area} cm² (verifica que b × h = ${pick.area * 2}).`,
        sliders: [
          { id: "base", label: "Base (b) en cm", min: 2, max: 12, step: 1, initial: 6 },
          { id: "height", label: "Altura (h) en cm", min: 2, max: 12, step: 1, initial: 4 }
        ],
        smartHint(params) {
          const cur = (params.base * params.height) / 2;
          return `Área actual: ${cur} cm². Para alcanzar ${pick.area} cm², ajusta base y altura hasta que b × h = ${pick.area * 2}.`;
        },
        microCheck: {
          question: `Si un triángulo tiene área A = ${pick.area} cm² y base b = ${pick.b} cm, ¿qué fórmula entrega su altura h = ${pick.h} cm?`,
          options: [
            "h = (2 × A) / b",
            "h = A / b",
            "h = A - b"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g7_stat_01",
    grade: "7°",
    dba: "DBA 8 y 9 · Grado 7.° · Medidas de Tendencia Central y Datos Atípicos",
    thinking: "Pensamiento Aleatorio y Sistemas de Datos",
    duval: "Registro Tabular/Datos ↔ Registro Gráfico (Barras) ↔ Estadístico (x̄, Me, Mo)",
    title: "7. Media, Mediana y Efecto de Valores Atípicos",
    simType: "statistics_central",
    xp: 80,
    lesson: {
      subtitle: "Sensibilidad del promedio frente a datos extremos y robustez de la mediana",
      explanation: "Un valor atípico (outlier) es un dato anormalmente alto o bajo respecto al resto de la muestra. La media aritmética es arrastrada fuertemente por este valor extremo (cada incremento Δ en un dato cambia la media en Δ/n), mientras que la mediana permanece estable en la posición central. Por ello, en salarios o precios con valores extremos se prefiere la mediana.",
      example: "En el conjunto [4, 6, 6, 8, 26], el dato atípico 26 eleva la media a (4+6+6+8+26)/5 = 10.0, mientras que la mediana sigue siendo exactamente 6.",
      rule: "Manipula el quinto dato (dato atípico X₅) y observa cómo desplaza la línea de la media sin mover la mediana."
    },
    generateChallenge() {
      const baseData = [4, 6, 6, 8];
      const targetMeans = [6, 7, 8, 9, 10];
      const targetMean = targetMeans[Math.floor(Math.random() * targetMeans.length)];
      const neededX5 = targetMean * 5 - baseData.reduce((a, b) => a + b, 0);
      return {
        baseData,
        targetMean,
        goal: `Con los datos fijos [4, 6, 6, 8], ajusta el quinto dato (X₅) para que la Media Aritmética sea exactamente ${targetMean}.0.`,
        sliders: [{ id: "x5", label: "Quinto dato (X₅)", min: 2, max: 26, step: 1, initial: 6 }],
        smartHint(params) {
          const sum = baseData.reduce((a, b) => a + b, 0) + params.x5;
          const curMean = sum / 5;
          return `Con X₅ = ${params.x5}, la suma es ${sum} y la media es ${curMean.toFixed(1)}. Necesitas que los 5 datos sumen ${targetMean * 5}.`;
        },
        microCheck: {
          question: `Cuando aumentaste X₅ hasta ${neededX5} para lograr media ${targetMean}.0, ¿qué pasó con la Mediana de [4, 6, 6, 8, ${neededX5}]?`,
          options: [
            "Se mantuvo estable en 6, porque la mediana depende de la posición central y no del valor extremo",
            `Cambió automáticamente a ${targetMean}.0 igual que la media`,
            "Se volvió menor que 4"
          ],
          correctIdx: 0
        }
      };
    }
  },
  // -------------------- GRADO 8.° --------------------
  {
    id: "g8_poly_01",
    grade: "8°",
    dba: "DBA 8.° · Expresiones Algebraicas y Polinomios",
    thinking: "Pensamiento Variacional y Sistemas Algebraicos",
    duval: "Registro Simbólico (Reducción) ↔ Registro Gráfico Cartesiano",
    title: "1. Reducción de Términos Semejantes",
    simType: "polynomial",
    xp: 65,
    lesson: {
      subtitle: "Simplificación de expresiones polinómicas y ley de signos",
      explanation: "Dos términos son semejantes cuando poseen exactamente la misma parte literal y exponente. Al simplificar, se suman algebraicamente sus coeficientes.",
      example: "En (4x - 6x) + (5 - 2): agrupamos las x → -2x y los independientes → +3, resultando f(x) = -2x + 3 (con a = 0).",
      rule: "Reduce primero los términos en x² (a), luego en x (b) y finalmente los independientes (c)."
    },
    generateChallenge() {
      const cases = [
        { expr: "(3x - 5x) + (4 - 1)", a: 0, b: -2, c: 3 },
        { expr: "(5x - 2x) + (1 - 3)", a: 0, b: 3, c: -2 },
        { expr: "(2x² - x²) + (3 - 5)", a: 1, b: 0, c: -2 },
        { expr: "(x² - 2x²) + (2 + 1)", a: -1, b: 0, c: 3 }
      ];
      const pick = cases[Math.floor(Math.random() * cases.length)];
      return {
        target: { a: pick.a, b: pick.b, c: pick.c },
        goal: `Reduce la expresión ${pick.expr} y ajusta a, b y c para graficar el polinomio simplificado.`,
        sliders: [
          { id: "a", label: "Coeficiente x² (a)", min: -2, max: 2, step: 1, initial: 1 },
          { id: "b", label: "Coeficiente x (b)", min: -5, max: 5, step: 1, initial: 1 },
          { id: "c", label: "Término independiente (c)", min: -5, max: 5, step: 1, initial: 0 }
        ],
        smartHint(params) {
          if (params.a !== pick.a) return `Revisa el coeficiente cuadrático: al reducir ${pick.expr}, el coeficiente de x² es a = ${pick.a}.`;
          if (params.b !== pick.b) return `Revisa los términos lineales en x: su suma da b = ${pick.b}.`;
          return `Revisa los números independientes: su operación da c = ${pick.c}.`;
        },
        microCheck: {
          question: `¿Por qué en álgebra no se pueden sumar directamente 3x² + 3x en un solo término 6x³?`,
          options: [
            "Porque no son términos semejantes: tienen distinto exponente en la variable x",
            "Porque el número 3 es impar",
            "Porque solo se pueden sumar términos negativos"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g8_poly_02",
    grade: "8°",
    dba: "DBA 8.° · Operaciones entre Polinomios",
    thinking: "Pensamiento Variacional y Sistemas Algebraicos",
    duval: "Registro Algebraico P(x) + Q(x) ↔ Registro Gráfico Superpuesto",
    title: "2. Adición de Polinomios",
    simType: "polynomial",
    xp: 75,
    lesson: {
      subtitle: "Suma algebraica término a término entre P(x) y Q(x)",
      explanation: "Para hallar (P + Q)(x), sumamos los coeficientes de los términos del mismo grado: (a₁ + a₂)x² + (b₁ + b₂)x + (c₁ + c₂).",
      example: "Si P(x) = 2x² + 3x - 1 y Q(x) = -x² - x + 4, entonces (P + Q)(x) = 1x² + 2x + 3.",
      rule: "Calcula cada coeficiente resultante sumando por grado y ajusta los deslizadores."
    },
    generateChallenge() {
      const variants = [
        { p: "2x² + 3x - 1", q: "-x² - x + 4", target: { a: 1, b: 2, c: 3 } },
        { p: "x² - 2x + 3", q: "x² + 4x - 2", target: { a: 2, b: 2, c: 1 } },
        { p: "-2x² + x + 2", q: "x² - 3x + 1", target: { a: -1, b: -2, c: 3 } }
      ];
      const pick = variants[Math.floor(Math.random() * variants.length)];
      return {
        target: pick.target,
        goal: `Dados P(x) = ${pick.p} y Q(x) = ${pick.q}, grafica el polinomio suma (P + Q)(x).`,
        sliders: [
          { id: "a", label: "Coeficiente x² (a)", min: -3, max: 3, step: 1, initial: 0 },
          { id: "b", label: "Coeficiente x (b)", min: -4, max: 4, step: 1, initial: 0 },
          { id: "c", label: "Término independiente (c)", min: -4, max: 5, step: 1, initial: 0 }
        ],
        smartHint(params) {
          if (params.a !== pick.target.a) return `Suma los coeficientes de x² en P(x) y Q(x): el resultado es a = ${pick.target.a}.`;
          if (params.b !== pick.target.b) return `Suma los coeficientes de x en P(x) y Q(x): el resultado es b = ${pick.target.b}.`;
          return `Suma los términos independientes: el resultado es c = ${pick.target.c}.`;
        },
        microCheck: {
          question: `Al sumar dos polinomios cuadráticos P(x) y Q(x), ¿puede el grado del polinomio resultante ser mayor que 2?`,
          options: [
            "No, al sumar términos semejantes se conserva el exponente; el grado máximo sigue siendo 2",
            "Sí, siempre pasa a ser grado 4 (x⁴)",
            "Solo si todos los coeficientes son negativos"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g8_prob_01",
    grade: "8°",
    dba: "DBA 8.° · Probabilidad Teórica vs. Experimental",
    thinking: "Pensamiento Aleatorio y Sistemas de Datos",
    duval: "Registro Fraccionario P(A) ↔ Simulación Estocástica (Frecuencia Relativa)",
    title: "3. Probabilidad Experimental vs. Teórica",
    simType: "probability_wheel",
    xp: 75,
    lesson: {
      subtitle: "Ley de los Grandes Números en experimentos aleatorios",
      explanation: "La probabilidad teórica de un evento favorable es P(A) = Casos favorables / Casos posibles. Al repetir un experimento muchas veces (N ensayos), la frecuencia relativa experimental converge hacia la probabilidad teórica.",
      example: "En una ruleta con 2 sectores favorables de 8 (2/8 = 25%), con pocos giros el resultado varía, pero con 200+ giros se estabiliza cerca del 25%.",
      rule: "Configura los sectores favorables para igualar la probabilidad teórica pedida y aumenta los ensayos."
    },
    generateChallenge() {
      const cases = [
        { fav: 2, total: 8, pct: 25, label: "1/4 (25%)" },
        { fav: 4, total: 8, pct: 50, label: "1/2 (50%)" },
        { fav: 6, total: 8, pct: 75, label: "3/4 (75%)" }
      ];
      const pick = cases[Math.floor(Math.random() * cases.length)];
      return {
        totalSectors: 8,
        targetFav: pick.fav,
        minTrials: 150,
        goal: `Configura la ruleta de 8 sectores para que la probabilidad teórica sea ${pick.label} y simula al menos 150 ensayos.`,
        sliders: [
          { id: "fav", label: "Sectores favorables (de 8)", min: 1, max: 7, step: 1, initial: 1 },
          { id: "trials", label: "Número de ensayos (N)", min: 10, max: 300, step: 10, initial: 20 }
        ],
        smartHint(params) {
          if (params.fav !== pick.fav) return `Para obtener ${pick.label} en una ruleta de 8 partes, necesitas ${pick.fav} sectores favorables.`;
          return `La probabilidad teórica es correcta, pero aumenta los ensayos (N ≥ 150) para observar la convergencia.`;
        },
        microCheck: {
          question: "¿Qué demuestra la Ley de los Grandes Números al aumentar el número de ensayos a 200 o 300?",
          options: [
            "Que la frecuencia relativa experimental se aproxima cada vez más a la probabilidad teórica",
            "Que en los siguientes 10 giros obligatoriamente saldrá el evento contrario",
            "Que la probabilidad teórica cambia según cuántos giros hagamos"
          ],
          correctIdx: 0
        }
      };
    }
  },

  // -------------------- GRADO 9.° --------------------
  {
    id: "g9_quad_01",
    grade: "9°",
    dba: "DBA 9.° · Función Cuadrática y Parámetros",
    thinking: "Pensamiento Variacional y Sistemas Algebraicos",
    duval: "Registro Algebraico f(x) = ax² + bx + c ↔ Registro Gráfico (Parábola)",
    title: "1. Concavidad y Vértice de la Parábola",
    simType: "polynomial",
    xp: 70,
    lesson: {
      subtitle: "Transformaciones gráficas mediante 'a' y 'c'",
      explanation: "En la función cuadrática f(x) = ax² + bx + c, el signo de 'a' determina la concavidad (a > 0 hacia arriba, a < 0 hacia abajo) y su valor absoluto controla la apertura. Cuando b = 0, el vértice se ubica en (0, c).",
      example: "f(x) = -1x² + 3 abre hacia abajo y tiene su punto máximo en (0, 3).",
      rule: "Observa el vértice y la orientación de la curva verde para deducir 'c' y 'a'."
    },
    generateChallenge() {
      const variants = [
        { a: 1, b: 0, c: -3 },
        { a: -1, b: 0, c: 3 },
        { a: 2, b: 0, c: -2 },
        { a: -1.5, b: 0, c: 4 }
      ];
      const pick = variants[Math.floor(Math.random() * variants.length)];
      return {
        target: pick,
        goal: `Ajusta 'a' y 'c' para superponer tu parábola azul sobre la curva objetivo verde.`,
        sliders: [
          { id: "a", label: "Coeficiente cuadrático (a)", min: -2, max: 3, step: 0.5, initial: 1 },
          { id: "b", label: "Coeficiente lineal (b)", min: -3, max: 3, step: 1, initial: 0 },
          { id: "c", label: "Término independiente (c)", min: -4, max: 5, step: 1, initial: 0 }
        ],
        smartHint(params) {
          if (Math.sign(params.a) !== Math.sign(pick.a)) {
            return pick.a < 0
              ? "La curva objetivo abre hacia abajo: necesitas un valor negativo para 'a'."
              : "La curva objetivo abre hacia arriba: necesitas un valor positivo para 'a'.";
          }
          if (params.c !== pick.c) return `El vértice corta el eje Y en ${pick.c}, ajusta 'c' hasta ese valor.`;
          return `Ajusta la apertura 'a' hasta ${pick.a}.`;
        },
        microCheck: {
          question: `En f(x) = ${pick.a}x² + ${pick.c}, ¿qué determina que la parábola abra hacia ${pick.a > 0 ? "arriba" : "abajo"}?`,
          options: [
            `El signo ${pick.a > 0 ? "positivo" : "negativo"} del coeficiente cuadrático a = ${pick.a}`,
            `El valor del término independiente c = ${pick.c}`,
            "El eje horizontal X"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g9_roots_01",
    grade: "9°",
    dba: "DBA 9.° · Raíces y Factorización",
    thinking: "Pensamiento Variacional y Sistemas Algebraicos",
    duval: "Registro Factorizado ↔ Registro Gráfico (Cortes con Eje X)",
    title: "2. Raíces Reales y Ceros de la Función",
    simType: "polynomial",
    xp: 80,
    lesson: {
      subtitle: "Conexión entre soluciones de ax² + bx + c = 0 y cortes en X",
      explanation: "Las raíces reales de una función cuadrática son los valores de x donde f(x) = 0, es decir, las intersecciones con el eje X. Para f(x) = x² - r², las raíces son x = -r y x = r.",
      example: "f(x) = x² - 4 = (x - 2)(x + 2) corta el eje X en x = -2 y x = 2.",
      rule: "Haz que la parábola pase exactamente por los marcadores rojos sobre el eje X."
    },
    generateChallenge() {
      const variants = [
        { roots: [-1, 1], target: { a: 1, b: 0, c: -1 } },
        { roots: [-2, 2], target: { a: 1, b: 0, c: -4 } },
        { roots: [-2, 2], target: { a: -1, b: 0, c: 4 } }
      ];
      const pick = variants[Math.floor(Math.random() * variants.length)];
      return {
        rootMarkers: pick.roots,
        target: pick.target,
        goal: `Ajusta el polinomio para que sus raíces corten el eje X en x = ${pick.roots[0]} y x = ${pick.roots[1]}.`,
        sliders: [
          { id: "a", label: "Coeficiente (a)", min: -2, max: 2, step: 0.5, initial: 0.5 },
          { id: "b", label: "Coeficiente (b)", min: -3, max: 3, step: 1, initial: 1 },
          { id: "c", label: "Término independiente (c)", min: -5, max: 5, step: 1, initial: 0 }
        ],
        smartHint(params) {
          return `Observa la curva verde punteada: tiene apertura a = ${pick.target.a}, simetría b = 0 y corte en Y en c = ${pick.target.c}.`;
        },
        microCheck: {
          question: `¿Cuánto vale f(x) exactamente en los puntos x = ${pick.roots[0]} y x = ${pick.roots[1]}?`,
          options: [
            "Vale 0, porque son los puntos donde la gráfica cruza el eje horizontal X",
            `Vale ${pick.target.c}, igual que el corte con el eje Y`,
            "Vale infinito"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g9_pyth_01",
    grade: "9°",
    dba: "DBA 9.° · Teorema de Pitágoras",
    thinking: "Pensamiento Espacial y Métrico",
    duval: "Registro Geométrico (Triángulo Rectángulo) ↔ Registro Radical c = √(a² + b²)",
    title: "3. Relación Pitagórica en Triángulos Rectángulos",
    simType: "geometry_pythagoras",
    xp: 80,
    lesson: {
      subtitle: "Relación métrica entre catetos e hipotenusa",
      explanation: "En todo triángulo rectángulo, el cuadrado de la longitud de la hipotenusa (c) es igual a la suma de los cuadrados de los catetos (a y b): c² = a² + b².",
      example: "Con catetos a = 6 cm y b = 8 cm: c = √(36 + 64) = √100 = 10 cm.",
      rule: "Busca una terna pitagórica de catetos 'a' y 'b' que genere la hipotenusa objetivo."
    },
    generateChallenge() {
      const triples = [
        { a: 3, b: 4, c: 5 },
        { a: 6, b: 8, c: 10 },
        { a: 5, b: 12, c: 13 }
      ];
      const pick = triples[Math.floor(Math.random() * triples.length)];
      return {
        targetHyp: pick.c,
        goal: `Ajusta los catetos 'a' y 'b' hasta construir un triángulo rectángulo con hipotenusa c = ${pick.c} cm.`,
        sliders: [
          { id: "legA", label: "Cateto vertical (a) en cm", min: 3, max: 12, step: 1, initial: 4 },
          { id: "legB", label: "Cateto horizontal (b) en cm", min: 3, max: 14, step: 1, initial: 4 }
        ],
        smartHint(params) {
          const cur = Math.sqrt(params.legA ** 2 + params.legB ** 2).toFixed(2);
          return `Tu hipotenusa actual mide ${cur} cm. Necesitas que a² + b² = ${pick.c ** 2} (prueba con ${pick.a} y ${pick.b}).`;
        },
        microCheck: {
          question: `En el triángulo rectángulo de catetos ${pick.a} y ${pick.b}, ¿por qué la hipotenusa (${pick.c}) siempre es el lado más largo?`,
          options: [
            "Porque se opone al ángulo mayor (90°) y su cuadrado es la suma de los cuadrados de ambos catetos",
            "Porque siempre es igual a la suma directa a + b",
            "Porque todos los triángulos rectángulos son equiláteros"
          ],
          correctIdx: 0
        }
      };
    }
  },

  // -------------------- GRADO 10.° --------------------
  {
    id: "g10_circ_01",
    grade: "10°",
    dba: "DBA 10.° · Razones Trigonométricas y Círculo Unitario",
    thinking: "Pensamiento Espacial y Variacional",
    duval: "Registro Angular (θ) ↔ Registro Geométrico (Círculo Unitario) ↔ Coordenadas (cos θ, sen θ)",
    title: "1. Círculo Unitario Conectado (Seno y Coseno)",
    simType: "trig_unit_circle",
    xp: 85,
    lesson: {
      subtitle: "Proyección simultánea del ángulo θ hacia las ondas seno y coseno",
      explanation: "En una circunferencia de radio r = 1 centrada en el origen, cada ángulo θ determina un punto P(x, y) donde x = cos(θ) es la proyección horizontal y y = sen(θ) es la proyección vertical.",
      example: "En θ = 30°, sen(30°) = 0.50 y cos(30°) ≈ 0.87. En θ = 90°, sen(90°) = 1.00 y cos(90°) = 0.00.",
      rule: "Desliza el ángulo θ y observa cómo la altura vertical proyecta directamente la onda seno."
    },
    generateChallenge() {
      const angles = [
        { deg: 30, desc: "sen(θ) = 0.50" },
        { deg: 90, desc: "sen(θ) = 1.00 y cos(θ) = 0.00" },
        { deg: 150, desc: "sen(θ) = 0.50 en el segundo cuadrante" },
        { deg: 270, desc: "sen(θ) = -1.00" }
      ];
      const pick = angles[Math.floor(Math.random() * angles.length)];
      return {
        targetAngle: pick.deg,
        goal: `Rota el radio vector en el círculo unitario hasta el ángulo notable donde ${pick.desc}.`,
        sliders: [{ id: "angle", label: "Ángulo θ (grados)", min: 0, max: 360, step: 15, initial: 0 }],
        smartHint(params) {
          const rad = (params.angle * Math.PI) / 180;
          return `En θ = ${params.angle}°, sen(θ) = ${Math.sin(rad).toFixed(2)} y cos(θ) = ${Math.cos(rad).toFixed(2)}. Busca θ = ${pick.deg}°.`;
        },
        microCheck: {
          question: `En el círculo unitario de radio 1, ¿qué identidad fundamental cumplen siempre las coordenadas (cos θ, sen θ)?`,
          options: [
            "cos²(θ) + sen²(θ) = 1, por el Teorema de Pitágoras sobre el radio unitario",
            "cos(θ) + sen(θ) = 1 para cualquier ángulo",
            "sen(θ) siempre es mayor que 1"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g10_circ_meas",
    grade: "10°",
    dba: "DBA 10.° · Medida Angular y Longitud de Arco",
    thinking: "Pensamiento Métrico y Geométrico",
    duval: "Registro Geométrico (Círculo) ↔ Registro Métrico (C = 2πr, A = πr²)",
    title: "2. Radio, Perímetro y Superficie Circular",
    simType: "geometry_circle",
    xp: 75,
    lesson: {
      subtitle: "Relación proporcional de π en la circunferencia",
      explanation: "La longitud de una circunferencia crece linealmente con el radio (C = 2πr), mientras que el área del círculo crece cuadráticamente (A = πr²).",
      example: "Con r = 4 cm, C = 2π(4) ≈ 25.13 cm y A = π(16) ≈ 50.27 cm².",
      rule: "Ajusta el radio r observando el valor calculado en tiempo real."
    },
    generateChallenge() {
      const radii = [3, 4, 5, 6];
      const tr = radii[Math.floor(Math.random() * radii.length)];
      const targetC = (2 * Math.PI * tr).toFixed(2);
      return {
        targetRadius: tr,
        goal: `Ajusta el radio del círculo hasta obtener una circunferencia C ≈ ${targetC} cm.`,
        sliders: [{ id: "radius", label: "Radio (r) en cm", min: 1, max: 7, step: 0.5, initial: 2 }],
        smartHint(params) {
          const curC = (2 * Math.PI * params.radius).toFixed(2);
          return `Con r = ${params.radius} cm, la circunferencia es ${curC} cm. Divide ${targetC} entre 2π (≈ 6.283) para hallar r.`;
        },
        microCheck: {
          question: "Si duplicas el radio de un círculo, ¿cómo cambian su circunferencia y su área?",
          options: [
            "La circunferencia se duplica (×2), pero el área se cuadruplica (×4) porque depende de r²",
            "Ambas se duplican exactamente en la misma proporción",
            "La circunferencia aumenta y el área se mantiene constante"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g10_quad_app",
    grade: "10°",
    dba: "DBA 10.° · Modelación de Trayectorias",
    thinking: "Pensamiento Variacional y Modelación",
    duval: "Registro Verbal (Físico) ↔ Registro Algebraico ↔ Registro Gráfico",
    title: "3. Trayectoria Parabólica de Proyectiles",
    simType: "polynomial",
    xp: 85,
    lesson: {
      subtitle: "Concavidad negativa y altura máxima en fenómenos físicos",
      explanation: "El lanzamiento vertical u oblicuo bajo gravedad se modela mediante una parábola cóncava hacia abajo (a < 0), donde el vértice representa la altura máxima alcanzada.",
      example: "f(x) = -1x² + 4 alcanza su altura máxima en y = 4 y toca el suelo en x = -2 y x = 2.",
      rule: "Usa un coeficiente 'a' negativo y ubica la altura máxima en 'c'."
    },
    generateChallenge() {
      const variants = [
        { a: -1, b: 0, c: 4, roots: [-2, 2] },
        { a: -1, b: 0, c: 1, roots: [-1, 1] },
        { a: -0.5, b: 0, c: 2, roots: [-2, 2] }
      ];
      const pick = variants[Math.floor(Math.random() * variants.length)];
      return {
        rootMarkers: pick.roots,
        target: { a: pick.a, b: pick.b, c: pick.c },
        goal: `Modela la trayectoria parabólica que alcanza altura máxima en y = ${pick.c} y cae en x = ${pick.roots[0]} y x = ${pick.roots[1]}.`,
        sliders: [
          { id: "a", label: "Curvatura gravitacional (a)", min: -2, max: 1, step: 0.5, initial: -0.5 },
          { id: "b", label: "Desplazamiento lateral (b)", min: -2, max: 2, step: 1, initial: 0 },
          { id: "c", label: "Altura máxima (c)", min: 0, max: 5, step: 1, initial: 1 }
        ],
        smartHint(params) {
          return `Ajusta la altura máxima en c = ${pick.c} y la apertura negativa en a = ${pick.a} (con b = 0).`;
        },
        microCheck: {
          question: `En la trayectoria f(x) = ${pick.a}x² + ${pick.c}, ¿qué representa físicamente el punto (0, ${pick.c})?`,
          options: [
            "El vértice de la parábola, que corresponde a la altura máxima alcanzada",
            "El punto donde el proyectil golpea el suelo",
            "La velocidad inicial horizontal"
          ],
          correctIdx: 0
        }
      };
    }
  },

  // -------------------- GRADO 11.° --------------------
  {
    id: "g11_wave_01",
    grade: "11°",
    dba: "DBA 11.° · Funciones Trigonométricas y Ondas",
    thinking: "Pensamiento Variacional y Cálculo",
    duval: "Registro Algebraico y = A·sen(B·x + C) ↔ Registro Gráfico Oscilatorio",
    title: "1. Laboratorio de Ondas: Amplitud y Frecuencia",
    simType: "trig_waves",
    xp: 90,
    lesson: {
      subtitle: "Transformaciones de escala vertical y horizontal en funciones periódicas",
      explanation: "En una onda sinusoidal y = A · sen(B · x + C), la Amplitud (A) determina la altura máxima desde el eje central, la Frecuencia angular (B) controla cuántos ciclos caben en un intervalo, y el Desfase (C) desplaza la onda horizontalmente.",
      example: "y = 2 · sen(2x) tiene el doble de altura (A = 2) y el doble de oscilaciones (B = 2) que sen(x).",
      rule: "Compara los picos verticales (A) y el número de ciclos (B) entre tu onda azul y la onda objetivo verde."
    },
    generateChallenge() {
      const waves = [
        { A: 2, B: 1, C: 0 },
        { A: 1.5, B: 2, C: 0 },
        { A: 2, B: 2, C: 0 },
        { A: 1, B: 3, C: 0 }
      ];
      const pick = waves[Math.floor(Math.random() * waves.length)];
      return {
        targetWave: pick,
        goal: `Ajusta la Amplitud (A) y la Frecuencia (B) para sincronizar tu onda con y = ${pick.A}·sen(${pick.B}x).`,
        sliders: [
          { id: "A", label: "Amplitud (A)", min: 0.5, max: 2.5, step: 0.5, initial: 1 },
          { id: "B", label: "Frecuencia (B)", min: 1, max: 3, step: 1, initial: 1 },
          { id: "C", label: "Desfase (C)", min: -2, max: 2, step: 1, initial: 0 }
        ],
        smartHint(params) {
          if (params.A !== pick.A) return `Observa la altura de las crestas verdes: necesitas Amplitud A = ${pick.A}.`;
          if (params.B !== pick.B) return `Cuenta cuántas oscilaciones hace la onda verde: necesitas Frecuencia B = ${pick.B}.`;
          return "Mantén el desfase C = 0 para alinear el inicio en el origen.";
        },
        microCheck: {
          question: `Al aumentar la frecuencia B de 1 a ${pick.B} en y = ${pick.A}·sen(Bx), ¿qué ocurre con el período de la onda?`,
          options: [
            `El período se reduce (T = 2π/${pick.B}), haciendo que la onda oscile más rápido`,
            "La altura vertical de la onda se multiplica",
            "La onda deja de ser periódica"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g11_wave_phase",
    grade: "11°",
    dba: "DBA 11.° · Desfase y Superposición Periódica",
    thinking: "Pensamiento Variacional y Modelación",
    duval: "Registro Simbólico (Desfase C) ↔ Registro Gráfico (Traslación Horizontal)",
    title: "2. Desfase Horizontal en Fenómenos Ondulatorios",
    simType: "trig_waves",
    xp: 90,
    lesson: {
      subtitle: "Desplazamiento de fase en señales acústicas y electromagnéticas",
      explanation: "El término de desfase C en y = A · sen(Bx + C) traslada la gráfica horizontalmente sin alterar su amplitud ni su frecuencia. Un desfase positivo desplaza la onda hacia la izquierda.",
      example: "y = 1.5 · sen(x + 1) conserva amplitud 1.5 y frecuencia 1, pero adelantada 1 radián.",
      rule: "Iguala primero A y B, y luego desliza C hasta que ambas ondas coincidan fase a fase."
    },
    generateChallenge() {
      const waves = [
        { A: 1.5, B: 1, C: 1 },
        { A: 1.5, B: 1, C: -1 },
        { A: 2, B: 1, C: 2 }
      ];
      const pick = waves[Math.floor(Math.random() * waves.length)];
      return {
        targetWave: pick,
        goal: `Sincroniza amplitud y fase para reproducir la señal y = ${pick.A}·sen(${pick.B}x ${pick.C >= 0 ? "+ " + pick.C : "- " + Math.abs(pick.C)}).`,
        sliders: [
          { id: "A", label: "Amplitud (A)", min: 0.5, max: 2.5, step: 0.5, initial: 1 },
          { id: "B", label: "Frecuencia (B)", min: 1, max: 3, step: 1, initial: 1 },
          { id: "C", label: "Desfase (C rad)", min: -2, max: 2, step: 1, initial: 0 }
        ],
        smartHint(params) {
          if (params.A !== pick.A) return `Ajusta la amplitud a A = ${pick.A}.`;
          if (params.B !== pick.B) return `Mantén la frecuencia en B = ${pick.B}.`;
          return `Desliza el parámetro de desfase C hasta ${pick.C} para alinear horizontalmente la señal.`;
        },
        microCheck: {
          question: "¿Qué propiedad de la onda permanece invariante cuando únicamente modificamos el desfase C?",
          options: [
            "Tanto la amplitud (altura) como el período (frecuencia) permanecen iguales; solo cambia su posición horizontal",
            "Cambia la amplitud máxima de la onda",
            "Se invierte el signo de la frecuencia"
          ],
          correctIdx: 0
        }
      };
    }
  },
  {
    id: "g11_opt_01",
    grade: "11°",
    dba: "DBA 11.° · Optimización y Modelación",
    thinking: "Pensamiento Variacional y Métrico",
    duval: "Registro de Restricción (Perímetro) ↔ Registro Superficial (Área Máxima)",
    title: "3. Optimización bajo Restricción de Perímetro",
    simType: "geometry_rect",
    xp: 90,
    lesson: {
      subtitle: "Principio de maximización de área para perímetro constante",
      explanation: "Dada una longitud fija de perímetro P = 2b + 2h, el área A(b) = b·(P/2 - b) describe una función cuadrática cóncava hacia abajo cuyo máximo ocurre cuando las dimensiones son lo más cercanas posible (el cuadrado).",
      example: "Con P = 28 m (b + h = 14), un rectángulo de 8 × 6 m logra 48 m², superando a uno de 12 × 2 m (24 m²).",
      rule: "Mantén b + h igual a la mitad del perímetro y alcanza la superficie solicitada."
    },
    generateChallenge() {
      const cases = [
        { b: 8, h: 6 },
        { b: 7, h: 5 },
        { b: 9, h: 5 }
      ];
      const pick = cases[Math.floor(Math.random() * cases.length)];
      const targetArea = pick.b * pick.h;
      const targetPerimeter = 2 * (pick.b + pick.h);
      return {
        targetArea,
        targetPerimeter,
        goal: `Con una restricción de Perímetro = ${targetPerimeter} cm, optimiza las dimensiones para alcanzar Área = ${targetArea} cm².`,
        sliders: [
          { id: "base", label: "Largo (b) en cm", min: 2, max: 12, step: 1, initial: 3 },
          { id: "height", label: "Ancho (h) en cm", min: 2, max: 10, step: 1, initial: 3 }
        ],
        smartHint(params) {
          return `Necesitas que b + h = ${targetPerimeter / 2} y b × h = ${targetArea}. Prueba con b = ${pick.b} y h = ${pick.h}.`;
        },
        microCheck: {
          question: `Para un perímetro fijo de ${targetPerimeter} cm, ¿qué figura rectangular maximizaría el área posible?`,
          options: [
            `Un cuadrado de lado ${targetPerimeter / 4} cm, porque el vértice de A(b) ocurre cuando b = h`,
            "Un rectángulo extremadamente alargado con altura h = 1 cm",
            "Todos los rectángulos con igual perímetro tienen exactamente la misma área"
          ],
          correctIdx: 0
        }
      };
    }
  }
];

// =========================================================================
// 3. RUTAS BASE POR GRADO (6° A 11°) Y SISTEMA DE INSIGNIAS ESCALABLE
// =========================================================================
const DEFAULT_ROUTES = [
  {
    id: "route_g6_main",
    grade: "6°",
    title: "Ruta 6.º: Proporcionalidad y Geometría Plana",
    focus: "Pensamiento Numérico, Espacial y Métrico",
    isTeacherTask: false,
    intro: "Domina la equivalencia entre razones y porcentajes, y descubre cómo se relacionan base, altura, perímetro y área en figuras planas.",
    topicIds: ["g6_prop_01", "g6_tri_01", "g6_rect_01"]
  },
  {
    id: "route_g7_main",
    grade: "7°",
    title: "Ruta 7.º: Ecuaciones, Variación Lineal y Datos",
    focus: "Pensamiento Variacional y Aleatorio",
    isTeacherTask: false,
    intro: "Equilibra ecuaciones de primer grado, modela pendientes en el plano cartesiano y analiza el impacto de valores atípicos en la media.",
    topicIds: ["g7_eq_01", "g7_lin_01", "g7_stat_01"]
  },
  {
    id: "route_g8_main",
    grade: "8°",
    title: "Ruta 8.º: Polinomios y Probabilidad Experimental",
    focus: "Pensamiento Variacional y Aleatorio",
    isTeacherTask: false,
    intro: "Simplifica y suma polinomios observando su transformación gráfica y experimenta con la Ley de los Grandes Números.",
    topicIds: ["g8_poly_01", "g8_poly_02", "g8_prob_01"]
  },
  {
    id: "route_g9_main",
    grade: "9°",
    title: "Ruta 9.º: Función Cuadrática, Raíces y Pitágoras",
    focus: "Pensamiento Variacional y Espacial",
    isTeacherTask: false,
    intro: "Analiza la concavidad y los ceros de las parábolas y aplica el Teorema de Pitágoras en triángulos rectángulos.",
    topicIds: ["g9_quad_01", "g9_roots_01", "g9_pyth_01"]
  },
  {
    id: "route_g10_main",
    grade: "10°",
    title: "Ruta 10.º: Círculo Unitario y Modelación Cuadrática",
    focus: "Pensamiento Espacial, Métrico y Variacional",
    isTeacherTask: false,
    intro: "Conecta los ángulos del círculo unitario con las proyecciones seno y coseno y modela trayectorias parabólicas.",
    topicIds: ["g10_circ_01", "g10_circ_meas", "g10_quad_app"]
  },
  {
    id: "route_g11_main",
    grade: "11°",
    title: "Ruta 11.º: Ondas Trigonométricas y Optimización",
    focus: "Pensamiento Variacional y Cálculo",
    isTeacherTask: false,
    intro: "Manipula amplitud, frecuencia y desfase en señales sinusoidales y resuelve problemas de optimización con restricciones.",
    topicIds: ["g11_wave_01", "g11_wave_phase", "g11_opt_01"]
  }
];

// Catálogo escalable de insignias (Principales por ruta + Transversales)
const TRANSVERSAL_BADGES = [
  { id: "b_first_step", icon: "🚀", title: "Primer Despegue", desc: "Completa tu primer módulo interactivo.", check: (u) => (u.completedIds || []).length >= 1 },
  { id: "b_precision", icon: "🎯", title: "Precisión Quirúrgica", desc: "Resuelve 2 módulos al primer intento sin errores.", check: (u) => (u.firstTryWins || 0) >= 2 },
  { id: "b_explorer", icon: "🧪", title: "Científico Explorador", desc: "Experimenta en el Modo Laboratorio Abierto.", check: (u) => Boolean(u.sandboxUsed) },
  { id: "b_route_master", icon: "🏆", title: "Maestro de Ruta", desc: "Completa el 100% de una ruta de tu grado.", check: (u) => Boolean(u.completedAnyRoute) },
  { id: "b_teacher_task", icon: "📌", title: "Compromiso Académico", desc: "Completa una tarea asignada por tu docente.", check: (u) => Boolean(u.completedTeacherTask) },
  { id: "b_xp_200", icon: "⚡", title: "Mente Brillante", desc: "Acumula 200 puntos de experiencia (XP).", check: (u) => (u.xp || 0) >= 200 }
];

// =========================================================================
// 4. MAPA CURRICULAR MEN COMPLETO (6° A 11°) PARA EL PANEL DOCENTE
// =========================================================================
const MEN_CURRICULUM_MAP = {
  "6°": [
    {
      period: "Periodo 1 · Numérico",
      thinking: "Pensamiento Numérico",
      dba: "DBA 1 y 3 (6.°): Comprende razones, proporciones y porcentajes en contextos cotidianos.",
      ebc: "Utilizo números racionales en sus distintas expresiones (fracciones, razones, decimales o porcentajes).",
      evidence: "Representa equivalencias entre fracciones y porcentajes sobre cuadrículas centesimales.",
      icfes: "Interpretación y representación (Saber 11)",
      topicIds: ["g6_prop_01"]
    },
    {
      period: "Periodo 2 · Espacial y Métrico",
      thinking: "Pensamiento Espacial y Métrico",
      dba: "DBA 4 y 5 (6.°): Calcula áreas y perímetros de figuras planas descomponiendo polígonos.",
      ebc: "Calculo áreas y volúmenes a través de composición y descomposición de figuras.",
      evidence: "Construye triángulos y rectángulos conservando invariantes de área o perímetro.",
      icfes: "Formulación y ejecución",
      topicIds: ["g6_tri_01", "g6_rect_01"]
    },
    {
      period: "Periodo 3 · Aleatorio (En expansión)",
      thinking: "Pensamiento Aleatorio",
      dba: "DBA 10 (6.°): Interpreta información estadística presentada en diagramas de barras y circulares.",
      ebc: "Comparo e interpreto datos provenientes de diversas fuentes.",
      evidence: "Lee frecuencias absolutas y relativas en gráficos estadísticos.",
      icfes: "Interpretación y representación",
      topicIds: []
    }
  ],
  "7°": [
    {
      period: "Periodo 1 · Variacional",
      thinking: "Pensamiento Variacional",
      dba: "DBA 7 (7.°): Plantea y resuelve ecuaciones lineales en el conjunto de los números enteros.",
      ebc: "Utilizo métodos informales (ensayo y error, complementación) en la solución de ecuaciones.",
      evidence: "Aplica propiedades de la igualdad equilibrando expresiones algebraicas.",
      icfes: "Formulación y ejecución",
      topicIds: ["g7_eq_01"]
    },
    {
      period: "Periodo 2 · Variacional",
      thinking: "Pensamiento Variacional",
      dba: "DBA 8 (7.°): Describe relaciones de proporcionalidad directa e inversa y variación lineal.",
      ebc: "Analizo las propiedades de correlación positiva y negativa entre variables.",
      evidence: "Identifica pendiente e intercepto en gráficas cartesianas lineales.",
      icfes: "Interpretación y representación",
      topicIds: ["g7_lin_01"]
    },
    {
      period: "Periodo 3 · Aleatorio",
      thinking: "Pensamiento Aleatorio",
      dba: "DBA 11 (7.°): Comprende el efecto de valores atípicos sobre la media y la mediana.",
      ebc: "Uso medidas de tendencia central (media, mediana, moda) para interpretar comportamiento de datos.",
      evidence: "Contrasta la estabilidad de la mediana frente a la sensibilidad de la media.",
      icfes: "Argumentación",
      topicIds: ["g7_stat_01"]
    }
  ],
  "8°": [
    {
      period: "Periodo 1 · Variacional",
      thinking: "Pensamiento Variacional",
      dba: "DBA 8 y 9 (8.°): Opera con expresiones algebraicas y polinomios reduciendo términos semejantes.",
      ebc: "Construyo expresiones algebraicas equivalentes a una expresión algebraica dada.",
      evidence: "Simplifica polinomios y verifica su equivalencia mediante representación gráfica.",
      icfes: "Formulación y ejecución",
      topicIds: ["g8_poly_01", "g8_poly_02"]
    },
    {
      period: "Periodo 2 · Aleatorio",
      thinking: "Pensamiento Aleatorio",
      dba: "DBA 11 (8.°): Compara probabilidad teórica con frecuencia relativa experimental.",
      ebc: "Calculo probabilidad de eventos simples usando métodos diversos.",
      evidence: "Simula experimentos aleatorios observando la Ley de los Grandes Números.",
      icfes: "Argumentación",
      topicIds: ["g8_prob_01"]
    },
    {
      period: "Periodo 3 · Espacial (En expansión)",
      thinking: "Pensamiento Espacial",
      dba: "DBA 6 (8.°): Identifica relaciones de congruencia y semejanza entre figuras geométricas.",
      ebc: "Aplico y justifico criterios de congruencia y semejanza entre triángulos.",
      evidence: "Determina factores de escala en polígonos semejantes.",
      icfes: "Formulación y ejecución",
      topicIds: []
    }
  ],
  "9°": [
    {
      period: "Periodo 1 · Variacional",
      thinking: "Pensamiento Variacional",
      dba: "DBA 8 y 9 (9.°): Analiza funciones cuadráticas, sus vértices y sus raíces reales.",
      ebc: "Identifico diferentes métodos para solucionar sistemas y ecuaciones cuadráticas.",
      evidence: "Relaciona los coeficientes de ax² + bx + c con la concavidad y cortes en el eje X.",
      icfes: "Interpretación y representación",
      topicIds: ["g9_quad_01", "g9_roots_01"]
    },
    {
      period: "Periodo 2 · Espacial y Métrico",
      thinking: "Pensamiento Espacial y Métrico",
      dba: "DBA 5 (9.°): Aplica el Teorema de Pitágoras en la resolución de problemas métricos.",
      ebc: "Reconozco y contrasto propiedades y relaciones geométricas utilizadas en demostración de teoremas básicos.",
      evidence: "Calcula catetos e hipotenusa verificando la relación c² = a² + b².",
      icfes: "Formulación y ejecución",
      topicIds: ["g9_pyth_01"]
    }
  ],
  "10°": [
    {
      period: "Periodo 1 · Espacial y Variacional",
      thinking: "Pensamiento Espacial y Variacional",
      dba: "DBA 4 (10.°): Comprende las razones trigonométricas en el círculo unitario.",
      ebc: "Modelo situaciones de variación periódica con funciones trigonométricas.",
      evidence: "Proyecta ángulos del círculo unitario hacia las funciones seno y coseno.",
      icfes: "Interpretación y representación",
      topicIds: ["g10_circ_01", "g10_circ_meas"]
    },
    {
      period: "Periodo 2 · Modelación",
      thinking: "Pensamiento Variacional",
      dba: "DBA 7 (10.°): Modela fenómenos físicos mediante funciones polinómicas.",
      ebc: "Analizo las relaciones y propiedades entre las expresiones algebraicas y las gráficas.",
      evidence: "Interpreta altura máxima y alcance en trayectorias parabólicas.",
      icfes: "Argumentación",
      topicIds: ["g10_quad_app"]
    }
  ],
  "11°": [
    {
      period: "Periodo 1 · Variacional y Cálculo",
      thinking: "Pensamiento Variacional",
      dba: "DBA 6 y 7 (11.°): Analiza transformaciones de amplitud, frecuencia y desfase en funciones periódicas.",
      ebc: "Analizo las relaciones entre expresiones algebraicas y gráficas de funciones trascendentes.",
      evidence: "Determina amplitud, período y desfase en ondas sinusoidales.",
      icfes: "Interpretación y representación",
      topicIds: ["g11_wave_01", "g11_wave_phase"]
    },
    {
      period: "Periodo 2 · Optimización",
      thinking: "Pensamiento Variacional y Métrico",
      dba: "DBA 8 (11.°): Resuelve problemas de optimización bajo restricciones geométricas.",
      ebc: "Interpreto la noción de derivada como razón de cambio y valor máximo o mínimo.",
      evidence: "Maximiza superficies rectangulares bajo perímetro constante.",
      icfes: "Formulación y ejecución",
      topicIds: ["g11_opt_01"]
    }
  ]
};

// =========================================================================
// 5. ESTADO GLOBAL Y SINCRONIZACIÓN CON FIREBASE + COLA OFFLINE PWA
// =========================================================================
let db = JSON.parse(localStorage.getItem("geomath_db_v5")) || {
  users: {},
  routes: DEFAULT_ROUTES
};

// Asegurar rutas base sin sobrescribir tareas del docente
if (!Array.isArray(db.routes) || db.routes.length < DEFAULT_ROUTES.length) {
  const teacherTasks = (db.routes || []).filter((r) => r.isTeacherTask);
  db.routes = [...DEFAULT_ROUTES, ...teacherTasks];
}

let hasPendingSync = JSON.parse(localStorage.getItem("geomath_pending_sync") || "false");
let currentUser = null;
let activeTopic = null;
let activeChallengeInstance = null;
let currentParams = {};
let attemptCounter = 0;
let consecutiveErrors = 0;
let sandboxSimType = "polynomial";
let sandboxParams = {};
let diagSteps = [];
let diagIdx = 0;
let diagParams = {};
let diagHits = 0;
let selectedCurriculumGrade = "6°";

function setSyncStatus(pending) {
  hasPendingSync = pending;
  localStorage.setItem("geomath_pending_sync", JSON.stringify(pending));
  const pill = document.getElementById("syncIndicator");
  const text = document.getElementById("syncText");
  if (!pill || !text) return;
  if (pending) {
    pill.classList.add("pending");
    text.textContent = "Guardado local · esperando red";
  } else {
    pill.classList.remove("pending");
    text.textContent = "Sincronizado";
  }
}

window.addEventListener("beforeunload", (e) => {
  if (hasPendingSync) {
    e.preventDefault();
    e.returnValue = "Tienes avances locales pendientes por sincronizar con la nube.";
  }
});

window.addEventListener("online", () => {
  if (hasPendingSync) saveDB();
});

setInterval(() => {
  if (hasPendingSync && navigator.onLine) saveDB();
}, 15000);

function normalizeUserId(identifier) {
  return "usr_" + identifier.toLowerCase().trim().replace(/[^a-z0-9]/g, "_");
}

function saveDB() {
  localStorage.setItem("geomath_db_v5", JSON.stringify(db));
  if (!FIREBASE_URL) return;

  setSyncStatus(true);

  if (currentUser && currentUser.role === "student") {
    currentUser.lastActive = new Date().toISOString();
    db.users[currentUser.id] = currentUser;
    localStorage.setItem("geomath_db_v5", JSON.stringify(db));

    fetch(`${FIREBASE_URL}/geomath_db/users/${currentUser.id}.json`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(currentUser)
    })
      .then((r) => { if (r.ok) setSyncStatus(false); })
      .catch(() => setSyncStatus(true));
  } else if (currentUser && currentUser.role === "teacher") {
    fetch(`${FIREBASE_URL}/geomath_db/routes.json`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(db.routes)
    })
      .then((r) => { if (r.ok) setSyncStatus(false); })
      .catch(() => setSyncStatus(true));
  } else if (currentUser && currentUser.role === "creator") {
    fetch(`${FIREBASE_URL}/geomath_db/users.json`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(db.users)
    })
      .then((r) => { if (r.ok) setSyncStatus(false); })
      .catch(() => setSyncStatus(true));
  } else {
    setSyncStatus(false);
  }
}

async function syncFromCloud() {
  if (!FIREBASE_URL) return;
  try {
    const res = await fetch(`${FIREBASE_URL}/geomath_db.json`);
    const cloudData = await res.json();
    if (cloudData) {
      if (cloudData.users) {
        db.users = { ...db.users, ...cloudData.users };
      }
      if (Array.isArray(cloudData.routes) && cloudData.routes.length > 0) {
        const cloudTasks = cloudData.routes.filter((r) => r.isTeacherTask);
        db.routes = [...DEFAULT_ROUTES, ...cloudTasks];
      }
      localStorage.setItem("geomath_db_v5", JSON.stringify(db));
      if (!hasPendingSync) setSyncStatus(false);
    }
  } catch (e) {}
}

// =========================================================================
// 6. NAVEGACIÓN Y AUTENTICACIÓN (ESTUDIANTE, DOCENTE, CREADOR)
// =========================================================================
function switchView(viewId) {
  document.querySelectorAll(".view").forEach((v) => v.classList.remove("active"));
  document.getElementById(viewId).classList.add("active");

  const shell = document.getElementById("appShell");
  if (viewId === "teacherView" || viewId === "creatorView") {
    shell.classList.add("desktop-wide");
  } else {
    shell.classList.remove("desktop-wide");
  }
}

async function loginStudent(username, password, grade, name, group) {
  const cleanUser = username.trim();
  const cleanPass = password.trim();
  if (!cleanUser || !cleanPass) {
    showModal("⚠️", "Credenciales incompletas", "Ingresa tu usuario y contraseña para continuar.", null);
    return;
  }

  await syncFromCloud();

  const userId = normalizeUserId(cleanUser);
  const existing = db.users[userId];

  if (existing) {
    if (existing.role !== "student") {
      showModal("🔒", "Rol distinto", "Este usuario pertenece a un perfil Docente o Administrador.", null);
      return;
    }
    if (existing.password && existing.password !== cleanPass) {
      showModal("🔒", "Contraseña incorrecta", "Verifica tu contraseña o solicita su restablecimiento al administrador.", null);
      return;
    }
    currentUser = existing;
    currentUser.completedIds = currentUser.completedIds || [];
    currentUser.badges = currentUser.badges || [];
    currentUser.attemptsByTopic = currentUser.attemptsByTopic || {};
    currentUser.hintsUsedByTopic = currentUser.hintsUsedByTopic || {};
    currentUser.checkFailsByTopic = currentUser.checkFailsByTopic || {};
  } else {
    const cleanName = name.trim();
    if (!cleanName) {
      showModal("📝", "Primer ingreso", "Como es tu primera vez, escribe también tu nombre completo para crear tu perfil.", null);
      return;
    }
    currentUser = {
      id: userId,
      username: cleanUser,
      password: cleanPass,
      name: cleanName,
      role: "student",
      grade: grade || "6°",
      group: (group || "General").trim(),
      xp: 0,
      completedIds: [],
      badges: [],
      attemptsByTopic: {},
      hintsUsedByTopic: {},
      checkFailsByTopic: {},
      firstTryWins: 0,
      sandboxUsed: false,
      diagnosticDone: false,
      lastActive: new Date().toISOString()
    };
    db.users[userId] = currentUser;
  }

  saveDB();
  document.getElementById("topStats").classList.remove("hidden");
  document.getElementById("xpPill").classList.remove("hidden");
  document.getElementById("gradePill").classList.remove("hidden");
  document.getElementById("gradePill").textContent = currentUser.grade;
  document.getElementById("userRoleSubtitle").textContent = `${currentUser.name} · Grado ${currentUser.grade}`;
  updateTopStats();

  // Verificar si tiene tarea asignada por docente en su grado (salta calibración automáticamente)
  const hasAssignedTask = db.routes.some((r) => r.isTeacherTask && r.grade === currentUser.grade);

  if (!currentUser.diagnosticDone && !hasAssignedTask) {
    startVisualDiagnostic();
  } else {
    renderStudentRoutes();
    switchView("pathView");
  }
}

async function loginTeacher(username, password) {
  const cleanUser = username.trim().toLowerCase();
  const cleanPass = password.trim();
  await syncFromCloud();

  const existing = db.users[normalizeUserId(cleanUser)];
  const isDefaultValid = cleanUser === TEACHER_DEFAULT_USER && cleanPass === TEACHER_DEFAULT_PASS;
  const isDbValid = existing && existing.role === "teacher" && existing.password === cleanPass;

  if (!isDefaultValid && !isDbValid) {
    showModal("🔒", "Acceso denegado", "Usuario o contraseña docente incorrectos.", null);
    return;
  }

  const displayName = isDbValid ? existing.name : "Docente Titular";
  currentUser = { id: "teacher_session", name: displayName, role: "teacher" };
  document.getElementById("topStats").classList.remove("hidden");
  document.getElementById("xpPill").classList.add("hidden");
  document.getElementById("gradePill").classList.add("hidden");
  document.getElementById("userRoleSubtitle").textContent = `Docente · ${displayName}`;
  renderTeacherDashboard();
  switchView("teacherView");
}

function loginCreator(username, password) {
  const cleanUser = username.trim().toLowerCase();
  const cleanPass = password.trim();
  if (cleanUser !== CREATOR_DEFAULT_USER || cleanPass !== CREATOR_DEFAULT_PASS) {
    showModal("🔒", "Acceso restringido", "Credenciales exclusivas de la cuenta del Creador.", null);
    return;
  }
  currentUser = { id: "creator_master", name: "Jhojan Sebastian Pasachoa", role: "creator" };
  document.getElementById("topStats").classList.remove("hidden");
  document.getElementById("xpPill").classList.add("hidden");
  document.getElementById("gradePill").classList.add("hidden");
  document.getElementById("userRoleSubtitle").textContent = "Creador · Jhojan Sebastian Pasachoa";
  syncFromCloud().then(renderCreatorDirectory);
  renderCreatorDirectory();
  switchView("creatorView");
}

function updateTopStats() {
  if (!currentUser || currentUser.role !== "student") return;
  document.getElementById("xpCount").textContent = currentUser.xp || 0;
  evaluateBadges(false);
  document.getElementById("badgeCountMini").textContent = (currentUser.badges || []).length;
}

// =========================================================================
// 7. CALIBRACIÓN DIAGNÓSTICA VISUAL (FILTRADA POR GRADO DEL ESTUDIANTE)
// =========================================================================
function startVisualDiagnostic() {
  const gradeTopics = TOPIC_BANK.filter((t) => t.grade === currentUser.grade);
  diagSteps = gradeTopics.slice(0, 3).map((t) => ({
    topic: t,
    instance: t.generateChallenge()
  }));
  diagIdx = 0;
  diagHits = 0;
  renderDiagnosticStep();
  switchView("diagnosticView");
}

function renderDiagnosticStep() {
  const step = diagSteps[diagIdx];
  document.getElementById("diagProgressPill").textContent = `Reto ${diagIdx + 1} de ${diagSteps.length}`;
  document.getElementById("diagTitle").textContent = `Calibración · ${step.topic.title}`;
  document.getElementById("diagGoal").textContent = step.instance.goal;

  const container = document.getElementById("diagSlidersContainer");
  container.innerHTML = "";
  diagParams = {};

  step.instance.sliders.forEach((s) => {
    diagParams[s.id] = s.initial;
    const item = document.createElement("div");
    item.className = "slider-item";
    item.innerHTML = `
      <div class="slider-header">
        <span>${s.label}</span>
        <span class="slider-val" id="dval_${s.id}">${s.initial}</span>
      </div>
      <input type="range" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.initial}" />
    `;
    container.appendChild(item);

    item.querySelector("input").addEventListener("input", (e) => {
      const val = parseFloat(e.target.value);
      diagParams[s.id] = val;
      document.getElementById(`dval_${s.id}`).textContent = val;
      updateDiagnosticCanvas();
    });
  });

  updateDiagnosticCanvas();
}

function updateDiagnosticCanvas() {
  const step = diagSteps[diagIdx];
  const dCanvas = document.getElementById("diagCanvas");
  const dCtx = dCanvas.getContext("2d");
  const text = renderSimOnCanvas(dCtx, dCanvas, step.topic.simType, diagParams, step.instance, true, true);
  document.getElementById("diagFormula").textContent = text;
}

document.getElementById("diagNextBtn").onclick = () => {
  const step = diagSteps[diagIdx];
  if (checkSimSolution(step.topic.simType, diagParams, step.instance)) {
    diagHits++;
    playSound("snap");
  }
  diagIdx++;
  if (diagIdx < diagSteps.length) {
    renderDiagnosticStep();
  } else {
    finishDiagnostic(false);
  }
};

document.getElementById("skipDiagnosticBtn").onclick = () => finishDiagnostic(true);

function finishDiagnostic(skipped) {
  currentUser.diagnosticDone = true;
  if (skipped) {
    currentUser.diagnosticNote = "Calibración omitida. Inicia desde el Módulo 1 de tu ruta.";
  } else if (diagHits === diagSteps.length) {
    currentUser.diagnosticNote = `Dominio inicial alto (${diagHits}/${diagSteps.length}). Puedes avanzar rápidamente hacia los retos finales de Grado ${currentUser.grade}.`;
  } else {
    currentUser.diagnosticNote = `Resultado: ${diagHits}/${diagSteps.length} micro-retos. Recomendamos iniciar desde el Módulo 1 de tu ruta de Grado ${currentUser.grade}.`;
  }
  saveDB();
  renderStudentRoutes();
  switchView("pathView");
}

// =========================================================================
// 8. VISTA ESTUDIANTE: FILTRADO ESTRICTO POR GRADO + GUÍA + LABORATORIO
// =========================================================================
function renderStudentRoutes() {
  document.getElementById("welcomeStudentName").textContent = `Hola, ${currentUser.name}`;
  document.getElementById("welcomeStudentMeta").textContent = `Grado ${currentUser.grade} · Grupo ${currentUser.group} · Intentos ilimitados`;

  const diagBanner = document.getElementById("diagRecommendationBanner");
  if (currentUser.diagnosticNote) {
    diagBanner.classList.remove("hidden");
    document.getElementById("diagRecommendationText").textContent = currentUser.diagnosticNote;
  } else {
    diagBanner.classList.add("hidden");
  }

  const container = document.getElementById("routesContainer");
  container.innerHTML = "";

  // Filtrado estricto por el grado escolar del estudiante
  const gradeRoutes = db.routes.filter((r) => r.grade === currentUser.grade);

  gradeRoutes.forEach((route) => {
    const section = document.createElement("div");
    section.className = "route-section";

    section.innerHTML = `
      <div class="route-header-box">
        <div class="route-badge-row">
          <span class="route-badge">Grado ${route.grade}</span>
          <span class="route-badge">${route.focus || "DBA MEN"}</span>
          ${route.isTeacherTask ? '<span class="route-badge teacher-task">📌 Tarea Asignada</span>' : ''}
        </div>
        <h3>${route.title}</h3>
        <p class="route-intro-text"><strong>Propósito de la ruta:</strong> ${route.intro}</p>
      </div>
      <div class="levels-path"></div>
    `;

    const levelsList = section.querySelector(".levels-path");
    (route.topicIds || []).forEach((tId, idx) => {
      const topic = TOPIC_BANK.find((t) => t.id === tId);
      if (!topic) return;

      const completedList = currentUser.completedIds || [];
      const isCompleted = completedList.includes(topic.id);
      const prevTopicId = idx > 0 ? route.topicIds[idx - 1] : null;
      const isUnlocked = idx === 0 || completedList.includes(prevTopicId) || isCompleted;

      const card = document.createElement("div");
      card.className = `level-card ${isCompleted ? "completed" : isUnlocked ? "unlocked" : "locked"}`;
      card.innerHTML = `
        <div class="node-circle">${isCompleted ? "✓" : idx + 1}</div>
        <div class="level-info">
          <div class="level-meta">${topic.dba} · +${topic.xp} XP</div>
          <h4>${topic.title}</h4>
          <span>${isCompleted ? "Dominado · Pulsa para practicar nueva variante" : isUnlocked ? "Fase 1: Guía semiótica → Fase 2: Laboratorio" : "Completa el nivel anterior"}</span>
        </div>
      `;

      if (isUnlocked) {
        card.onclick = () => openTopicLesson(topic, route);
      }
      levelsList.appendChild(card);
    });

    container.appendChild(section);
  });
}

let activeRouteContext = null;

function openTopicLesson(topic, routeContext = null) {
  activeTopic = topic;
  activeRouteContext = routeContext;
  document.getElementById("lessonDbaBadge").textContent = topic.dba;
  document.getElementById("lessonTitle").textContent = topic.title;
  document.getElementById("lessonSubtitle").textContent = topic.lesson.subtitle;
  document.getElementById("semThinking").textContent = topic.thinking;
  document.getElementById("semDba").textContent = topic.dba;
  document.getElementById("semDuval").textContent = topic.duval;
  document.getElementById("lessonExplanation").textContent = topic.lesson.explanation;
  document.getElementById("lessonExample").textContent = topic.lesson.example;
  document.getElementById("lessonRule").textContent = topic.lesson.rule;
  switchView("lessonView");
}

function startChallengeSandbox() {
  // Generación dinámica anti-copia cada vez que se inicia o se pide nueva variante
  activeChallengeInstance = activeTopic.generateChallenge();
  attemptCounter = 0;
  consecutiveErrors = 0;
  currentParams = {};

  document.getElementById("challengeTitle").textContent = activeTopic.title;
  document.getElementById("challengeGoal").textContent = activeChallengeInstance.goal;
  document.getElementById("attemptsBadge").textContent = "∞ Intentos · #0";
  document.getElementById("scaffoldingBox").classList.add("hidden");

  const legend = document.getElementById("canvasLegend");
  legend.style.display = ["polynomial", "trig_waves"].includes(activeTopic.simType) ? "flex" : "none";

  const slidersContainer = document.getElementById("slidersContainer");
  slidersContainer.innerHTML = "";

  activeChallengeInstance.sliders.forEach((s) => {
    currentParams[s.id] = s.initial;
    const item = document.createElement("div");
    item.className = "slider-item";
    item.innerHTML = `
      <div class="slider-header">
        <span>${s.label}</span>
        <span class="slider-val" id="val_${s.id}">${s.initial}</span>
      </div>
      <input type="range" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.initial}" />
    `;
    slidersContainer.appendChild(item);

    item.querySelector("input").addEventListener("input", (e) => {
      const val = parseFloat(e.target.value);
      currentParams[s.id] = val;
      document.getElementById(`val_${s.id}`).textContent = val;

      // Retroalimentación háptica y sonora suave en puntos notables (0 o meta)
      if (val === 0) {
        playSound("snap");
        triggerHaptic(15);
      }
      updateChallengeCanvas();
    });
  });

  switchView("challengeView");
  updateChallengeCanvas();
}

function updateChallengeCanvas() {
  const mCanvas = document.getElementById("mathCanvas");
  const mCtx = mCanvas.getContext("2d");
  const text = renderSimOnCanvas(mCtx, mCanvas, activeTopic.simType, currentParams, activeChallengeInstance, true, true);
  document.getElementById("liveFormula").textContent = text;
}

// =========================================================================
// 9. VERIFICACIÓN, ANDAMIAJE INTELIGENTE Y MICRO-CHEQUEO ARGUMENTATIVO
// =========================================================================
document.getElementById("verifyBtn").onclick = () => {
  attemptCounter++;
  document.getElementById("attemptsBadge").textContent = `∞ Intentos · #${attemptCounter}`;

  currentUser.attemptsByTopic = currentUser.attemptsByTopic || {};
  currentUser.attemptsByTopic[activeTopic.id] = (currentUser.attemptsByTopic[activeTopic.id] || 0) + 1;

  const isCorrect = checkSimSolution(activeTopic.simType, currentParams, activeChallengeInstance);

  if (isCorrect) {
    playSound("success");
    triggerHaptic([30, 40, 30]);
    document.getElementById("scaffoldingBox").classList.add("hidden");
    openMicroCheckModal();
  } else {
    consecutiveErrors++;
    playSound("hint");
    triggerHaptic(40);
    saveDB();

    // Andamiaje inteligente tras 2 errores seguidos
    if (consecutiveErrors >= 2) {
      currentUser.hintsUsedByTopic = currentUser.hintsUsedByTopic || {};
      currentUser.hintsUsedByTopic[activeTopic.id] = (currentUser.hintsUsedByTopic[activeTopic.id] || 0) + 1;
      saveDB();

      const hintText = activeChallengeInstance.smartHint(currentParams);
      document.getElementById("scaffoldingText").textContent = hintText;
      document.getElementById("scaffoldingBox").classList.remove("hidden");
    } else {
      showModal("🧭", "Aún no coincide con la meta", "Observa la representación gráfica y ajusta tus parámetros. Tienes intentos ilimitados.", null);
    }
  }
};

function openMicroCheckModal() {
  const mc = activeChallengeInstance.microCheck;
  const modal = document.getElementById("microCheckModal");
  document.getElementById("microCheckQuestion").textContent = mc.question;

  const optsContainer = document.getElementById("microCheckOptions");
  optsContainer.innerHTML = "";

  // Mezclar orden de opciones manteniendo índice correcto
  const indexed = mc.options.map((text, idx) => ({ text, isCorrect: idx === mc.correctIdx }));
  indexed.sort(() => Math.random() - 0.5);

  indexed.forEach((opt) => {
    const btn = document.createElement("button");
    btn.className = "option-choice-btn";
    btn.textContent = opt.text;
    btn.onclick = () => {
      if (opt.isCorrect) {
        modal.classList.add("hidden");
        completeModuleSuccess();
      } else {
        currentUser.checkFailsByTopic = currentUser.checkFailsByTopic || {};
        currentUser.checkFailsByTopic[activeTopic.id] = (currentUser.checkFailsByTopic[activeTopic.id] || 0) + 1;
        saveDB();
        playSound("hint");
        btn.style.borderColor = "#ef4444";
        btn.style.color = "#fca5a5";
      }
    };
    optsContainer.appendChild(btn);
  });

  modal.classList.remove("hidden");
}

function completeModuleSuccess() {
  currentUser.completedIds = currentUser.completedIds || [];
  const isFirstTime = !currentUser.completedIds.includes(activeTopic.id);

  if (isFirstTime) {
    currentUser.completedIds.push(activeTopic.id);
    currentUser.xp = (currentUser.xp || 0) + activeTopic.xp;
    if (attemptCounter === 1) {
      currentUser.firstTryWins = (currentUser.firstTryWins || 0) + 1;
    }
  }

  if (activeRouteContext && activeRouteContext.isTeacherTask) {
    currentUser.completedTeacherTask = true;
  }

  // Verificar si completó alguna ruta de su grado
  const gradeRoutes = db.routes.filter((r) => r.grade === currentUser.grade);
  gradeRoutes.forEach((r) => {
    if ((r.topicIds || []).every((id) => currentUser.completedIds.includes(id))) {
      currentUser.completedAnyRoute = true;
    }
  });

  const newBadge = evaluateBadges(true);
  db.users[currentUser.id] = currentUser;
  saveDB();
  updateTopStats();

  const extraMsg = newBadge ? `\n\n🏅 ¡Nueva insignia desbloqueada: "${newBadge.title}"!` : "";
  showModal(
    "🎉",
    isFirstTime ? `¡Módulo Dominado! +${activeTopic.xp} XP` : "¡Práctica Completada!",
    `Validaste tanto el modelo interactivo como su justificación conceptual.${extraMsg}`,
    () => {
      renderStudentRoutes();
      switchView("pathView");
    }
  );
}

// =========================================================================
// 10. SISTEMA DE INSIGNIAS Y MEDALLAS ESCALABLE
// =========================================================================
function evaluateBadges(notify) {
  if (!currentUser || currentUser.role !== "student") return null;
  currentUser.badges = currentUser.badges || [];
  let newlyUnlocked = null;

  TRANSVERSAL_BADGES.forEach((b) => {
    if (!currentUser.badges.includes(b.id) && b.check(currentUser)) {
      currentUser.badges.push(b.id);
      newlyUnlocked = b;
    }
  });

  if (newlyUnlocked && notify) playSound("badge");
  return newlyUnlocked;
}

function openBadgesModal() {
  evaluateBadges(false);
  const unlockedIds = currentUser.badges || [];
  document.getElementById("badgesSummaryText").textContent = `Has desbloqueado ${unlockedIds.length} de ${TRANSVERSAL_BADGES.length} insignias disponibles.`;

  const grid = document.getElementById("badgesGrid");
  grid.innerHTML = "";

  TRANSVERSAL_BADGES.forEach((b) => {
    const isUnlocked = unlockedIds.includes(b.id);
    const tile = document.createElement("div");
    tile.className = `badge-tile ${isUnlocked ? "unlocked" : "locked"}`;
    tile.innerHTML = `
      <span class="b-icon">${isUnlocked ? b.icon : "🔒"}</span>
      <strong>${b.title}</strong>
      <small>${b.desc}</small>
    `;
    grid.appendChild(tile);
  });

  document.getElementById("badgesModal").classList.remove("hidden");
}

// =========================================================================
// 11. MODO "LABORATORIO ABIERTO" (PRÁCTICA LIBRE Y PROYECCIÓN EN AULA)
// =========================================================================
const SANDBOX_CATALOG = [
  { id: "polynomial", grade: "8°", label: "Plano Cartesiano: Polinomios f(x) = ax² + bx + c" },
  { id: "equation_balance", grade: "7°", label: "Balanza Algebraica: Ecuaciones 2x + 3 = 11" },
  { id: "proportion_grid", grade: "6°", label: "Cuadrícula Centesimal: Razones y Porcentajes" },
  { id: "geometry_triangle", grade: "6°", label: "Geometría Dinámica: Triángulo (Base y Altura)" },
  { id: "geometry_rect", grade: "6°", label: "Geometría Dinámica: Rectángulo (Área y Perímetro)" },
  { id: "statistics_central", grade: "7°", label: "Estadística: Media, Mediana y Dato Atípico" },
  { id: "probability_wheel", grade: "8°", label: "Probabilidad: Ruleta Teórica vs. Experimental" },
  { id: "geometry_pythagoras", grade: "9°", label: "Triángulo Rectángulo: Relación Pitagórica" },
  { id: "geometry_circle", grade: "10°", label: "Círculo y Circunferencia: Radio, C y Área" },
  { id: "trig_unit_circle", grade: "10°", label: "Trigonometría: Círculo Unitario Conectado" },
  { id: "trig_waves", grade: "11°", label: "Trigonometría: Laboratorio de Ondas y Desfase" }
];

function openSandboxMode(preselectSim = null) {
  if (currentUser && currentUser.role === "student") {
    currentUser.sandboxUsed = true;
    evaluateBadges(false);
    saveDB();
  }

  const select = document.getElementById("sandboxSimSelect");
  select.innerHTML = "";

  // Filtrado estricto por grado si es estudiante; acceso completo si es docente
  const availableSims = currentUser && currentUser.role === "student"
    ? SANDBOX_CATALOG.filter((s) => s.grade === currentUser.grade)
    : SANDBOX_CATALOG;

  const listToRender = availableSims.length > 0 ? availableSims : SANDBOX_CATALOG;
  listToRender.forEach((s) => {
    const opt = document.createElement("option");
    opt.value = s.id;
    opt.textContent = s.label;
    select.appendChild(opt);
  });

  if (preselectSim && listToRender.some((s) => s.id === preselectSim)) {
    select.value = preselectSim;
  }

  sandboxSimType = select.value;
  initSandboxSliders();
  switchView("sandboxView");
}

function getDefaultSandboxSliders(simType) {
  switch (simType) {
    case "polynomial":
      return [
        { id: "a", label: "Coeficiente cuadrático (a)", min: -3, max: 3, step: 0.5, initial: 1 },
        { id: "b", label: "Coeficiente lineal (b)", min: -5, max: 5, step: 1, initial: 0 },
        { id: "c", label: "Término independiente (c)", min: -5, max: 5, step: 1, initial: 0 }
      ];
    case "equation_balance":
      return [{ id: "x", label: "Valor de x (en 2x + 3 = 11)", min: 0, max: 10, step: 1, initial: 2 }];
    case "proportion_grid":
      return [{ id: "pct", label: "Porcentaje (%)", min: 0, max: 100, step: 5, initial: 50 }];
    case "geometry_triangle":
    case "geometry_rect":
      return [
        { id: "base", label: "Base (b) en cm", min: 2, max: 12, step: 1, initial: 6 },
        { id: "height", label: "Altura (h) en cm", min: 2, max: 10, step: 1, initial: 4 }
      ];
    case "statistics_central":
      return [{ id: "x5", label: "Quinto dato (X₅) en [4, 6, 6, 8, X₅]", min: 1, max: 25, step: 1, initial: 6 }];
    case "probability_wheel":
      return [
        { id: "fav", label: "Sectores favorables (de 8)", min: 1, max: 7, step: 1, initial: 4 },
        { id: "trials", label: "Número de ensayos (N)", min: 10, max: 300, step: 10, initial: 100 }
      ];
    case "geometry_pythagoras":
      return [
        { id: "legA", label: "Cateto vertical (a)", min: 3, max: 12, step: 1, initial: 6 },
        { id: "legB", label: "Cateto horizontal (b)", min: 3, max: 14, step: 1, initial: 8 }
      ];
    case "geometry_circle":
      return [{ id: "radius", label: "Radio (r) en cm", min: 1, max: 7, step: 0.5, initial: 4 }];
    case "trig_unit_circle":
      return [{ id: "angle", label: "Ángulo θ (grados)", min: 0, max: 360, step: 15, initial: 45 }];
    case "trig_waves":
      return [
        { id: "A", label: "Amplitud (A)", min: 0.5, max: 2.5, step: 0.5, initial: 1 },
        { id: "B", label: "Frecuencia (B)", min: 1, max: 3, step: 1, initial: 1 },
        { id: "C", label: "Desfase (C)", min: -2, max: 2, step: 1, initial: 0 }
      ];
    default:
      return [];
  }
}

function initSandboxSliders() {
  const sliders = getDefaultSandboxSliders(sandboxSimType);
  const container = document.getElementById("sandboxSlidersContainer");
  container.innerHTML = "";
  sandboxParams = {};

  sliders.forEach((s) => {
    sandboxParams[s.id] = s.initial;
    const item = document.createElement("div");
    item.className = "slider-item";
    item.innerHTML = `
      <div class="slider-header">
        <span>${s.label}</span>
        <span class="slider-val" id="sval_${s.id}">${s.initial}</span>
      </div>
      <input type="range" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.initial}" />
    `;
    container.appendChild(item);

    item.querySelector("input").addEventListener("input", (e) => {
      const val = parseFloat(e.target.value);
      sandboxParams[s.id] = val;
      document.getElementById(`sval_${s.id}`).textContent = val;
      updateSandboxCanvas();
    });
  });

  updateSandboxCanvas();
}

function updateSandboxCanvas() {
  const sCanvas = document.getElementById("sandboxCanvas");
  const sCtx = sCanvas.getContext("2d");
  const showGrid = document.getElementById("toggleGridCheck").checked;
  const showLabels = document.getElementById("toggleLabelsCheck").checked;
  const freeMeta = { coefA: 2, constB: 3, targetC: 11, baseData: [4, 6, 6, 8], totalSectors: 8 };
  const text = renderSimOnCanvas(sCtx, sCanvas, sandboxSimType, sandboxParams, freeMeta, showGrid, showLabels);
  document.getElementById("sandboxFormula").textContent = text;
}

// =========================================================================
// 12. MOTOR GRÁFICO UNIFICADO (11 SIMULADORES INTERACTIVOS EN CANVAS 2D)
// =========================================================================
function checkSimSolution(simType, params, meta) {
  switch (simType) {
    case "polynomial":
      return Math.abs(params.a - meta.target.a) < 0.01 &&
             Math.abs(params.b - meta.target.b) < 0.01 &&
             Math.abs(params.c - meta.target.c) < 0.01;
    case "equation_balance":
      return params.x === meta.targetX;
    case "proportion_grid":
      return params.pct === meta.targetPct;
    case "geometry_triangle":
      return Math.abs((params.base * params.height) / 2 - meta.targetArea) < 0.05;
    case "geometry_rect":
      return params.base * params.height === meta.targetArea &&
             2 * (params.base + params.height) === meta.targetPerimeter;
    case "statistics_central": {
      const sum = meta.baseData.reduce((a, b) => a + b, 0) + params.x5;
      return Math.abs(sum / 5 - meta.targetMean) < 0.05;
    }
    case "probability_wheel":
      return params.fav === meta.targetFav && params.trials >= meta.minTrials;
    case "geometry_pythagoras":
      return Math.abs(Math.sqrt(params.legA ** 2 + params.legB ** 2) - meta.targetHyp) < 0.05;
    case "geometry_circle":
      return Math.abs(params.radius - meta.targetRadius) < 0.05;
    case "trig_unit_circle":
      return params.angle === meta.targetAngle;
    case "trig_waves":
      return Math.abs(params.A - meta.targetWave.A) < 0.05 &&
             params.B === meta.targetWave.B &&
             params.C === meta.targetWave.C;
    default:
      return false;
  }
}

function renderSimOnCanvas(ctx, canvas, simType, params, meta, showGrid = true, showLabels = true) {
  const w = canvas.width;
  const h = canvas.height;
  ctx.clearRect(0, 0, w, h);

  switch (simType) {
    case "polynomial": {
      const scale = 24, cx = w / 2, cy = h / 2;
      if (showGrid) {
        ctx.strokeStyle = "#1e293b";
        ctx.lineWidth = 1;
        for (let x = cx % scale; x < w; x += scale) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
        for (let y = cy % scale; y < h; y += scale) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
      }
      ctx.strokeStyle = "#64748b";
      ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.moveTo(0, cy); ctx.lineTo(w, cy); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx, 0); ctx.lineTo(cx, h); ctx.stroke();

      if (meta && meta.target) {
        ctx.save();
        ctx.setLineDash([6, 5]);
        ctx.strokeStyle = "#10b981";
        ctx.lineWidth = 3;
        plotPoly(ctx, w, meta.target.a, meta.target.b, meta.target.c, cx, cy, scale);
        ctx.restore();
      }

      const { a, b, c } = params;
      ctx.strokeStyle = "#3b82f6";
      ctx.lineWidth = 3;
      plotPoly(ctx, w, a, b, c, cx, cy, scale);

      if (meta && Array.isArray(meta.rootMarkers)) {
        meta.rootMarkers.forEach((rx) => {
          ctx.fillStyle = "#ef4444";
          ctx.beginPath();
          ctx.arc(cx + rx * scale, cy, 5, 0, Math.PI * 2);
          ctx.fill();
        });
      }
      const signB = b >= 0 ? `+ ${b}` : `- ${Math.abs(b)}`;
      const signC = c >= 0 ? `+ ${c}` : `- ${Math.abs(c)}`;
      return `f(x) = ${a}x² ${signB}x ${signC}`;
    }

    case "equation_balance": {
      const xVal = params.x;
      const leftVal = meta.coefA * xVal + meta.constB;
      const rightVal = meta.targetC;
      const diff = Math.max(-12, Math.min(12, rightVal - leftVal));
      const angle = (diff * Math.PI) / 95;
      const isBal = leftVal === rightVal;
      const cx = w / 2, baseY = h - 25, pivotY = h - 100;

      ctx.fillStyle = "#334155";
      ctx.beginPath();
      ctx.moveTo(cx - 42, baseY); ctx.lineTo(cx + 42, baseY); ctx.lineTo(cx, pivotY);
      ctx.closePath(); ctx.fill();

      ctx.save();
      ctx.translate(cx, pivotY);
      ctx.rotate(angle);
      ctx.strokeStyle = isBal ? "#10b981" : "#38bdf8";
      ctx.lineWidth = 5;
      ctx.beginPath(); ctx.moveTo(-115, 0); ctx.lineTo(115, 0); ctx.stroke();

      ctx.fillStyle = isBal ? "rgba(16, 185, 129, 0.25)" : "rgba(59, 130, 246, 0.25)";
      ctx.strokeStyle = isBal ? "#10b981" : "#3b82f6";
      ctx.lineWidth = 2;
      ctx.fillRect(-148, -50, 82, 42); ctx.strokeRect(-148, -50, 82, 42);

      ctx.fillStyle = "rgba(245, 158, 11, 0.22)";
      ctx.strokeStyle = "#f59e0b";
      ctx.fillRect(66, -50, 82, 42); ctx.strokeRect(66, -50, 82, 42);

      if (showLabels) {
        ctx.fillStyle = "#f8fafc";
        ctx.font = "bold 14px sans-serif";
        ctx.textAlign = "center";
        ctx.fillText(`${leftVal}`, -107, -24);
        ctx.fillText(`${rightVal}`, 107, -24);
      }
      ctx.restore();

      const sB = meta.constB >= 0 ? `+ ${meta.constB}` : `- ${Math.abs(meta.constB)}`;
      return `${meta.coefA}(${xVal}) ${sB} = ${leftVal}  |  Meta: ${rightVal}`;
    }

    case "proportion_grid": {
      const pct = params.pct;
      const cell = 17, gridW = cell * 10;
      const sx = (w - gridW) / 2, sy = (h - gridW) / 2 - 6;
      let count = 0;
      for (let r = 0; r < 10; r++) {
        for (let col = 0; col < 10; col++) {
          count++;
          ctx.fillStyle = count <= pct ? "#3b82f6" : "#1e293b";
          ctx.fillRect(sx + col * cell + 1, sy + r * cell + 1, cell - 2, cell - 2);
        }
      }
      if (showLabels) {
        ctx.fillStyle = "#f8fafc";
        ctx.font = "bold 12px sans-serif";
        ctx.textAlign = "center";
        ctx.fillText(`${pct} / 100 unidades (${pct}%)`, w / 2, sy + gridW + 20);
      }
      return `${pct}%  =  ${pct}/100  =  ${(pct / 100).toFixed(2)}`;
    }

    case "geometry_triangle": {
      const { base, height } = params;
      const scale = 17, bw = base * scale, bh = height * scale;
      const sx = (w - bw) / 2, by = h - 30, tx = w / 2, ty = by - bh;

      ctx.fillStyle = "rgba(59, 130, 246, 0.25)";
      ctx.strokeStyle = "#3b82f6";
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(sx, by); ctx.lineTo(sx + bw, by); ctx.lineTo(tx, ty);
      ctx.closePath(); ctx.fill(); ctx.stroke();

      ctx.save();
      ctx.setLineDash([5, 4]);
      ctx.strokeStyle = "#fbbf24";
      ctx.beginPath(); ctx.moveTo(tx, ty); ctx.lineTo(tx, by); ctx.stroke();
      ctx.restore();

      if (showLabels) {
        ctx.fillStyle = "#f8fafc";
        ctx.font = "bold 12px sans-serif";
        ctx.textAlign = "center";
        ctx.fillText(`b = ${base} cm`, w / 2, by + 17);
        ctx.fillStyle = "#fbbf24";
        ctx.fillText(`h = ${height} cm`, tx + 34, (ty + by) / 2);
      }
      return `Área = (${base} × ${height}) / 2 = ${(base * height) / 2} cm²`;
    }

    case "geometry_rect": {
      const { base, height } = params;
      const scale = 16, bw = base * scale, bh = height * scale;
      const x = (w - bw) / 2, y = (h - bh) / 2;

      ctx.fillStyle = "rgba(16, 185, 129, 0.22)";
      ctx.strokeStyle = "#10b981";
      ctx.lineWidth = 3;
      ctx.fillRect(x, y, bw, bh);
      ctx.strokeRect(x, y, bw, bh);

      if (showLabels) {
        ctx.fillStyle = "#f8fafc";
        ctx.font = "bold 12px sans-serif";
        ctx.textAlign = "center";
        ctx.fillText(`b = ${base} cm`, w / 2, y + bh + 17);
        ctx.fillStyle = "#fbbf24";
        ctx.fillText(`h = ${height} cm`, x + bw + 32, h / 2);
      }
      return `Área = ${base * height} cm²  |  Perímetro = ${2 * (base + height)} cm`;
    }

    case "statistics_central": {
      const arr = [...meta.baseData, params.x5];
      const sorted = [...arr].sort((a, b) => a - b);
      const mean = arr.reduce((a, b) => a + b, 0) / arr.length;
      const median = sorted[2];
      const maxVal = 26;
      const barW = 36, gap = 22, startX = (w - (barW * 5 + gap * 4)) / 2, baseY = h - 30;

      arr.forEach((val, idx) => {
        const bh = (val / maxVal) * (h - 65);
        const bx = startX + idx * (barW + gap);
        ctx.fillStyle = idx === 4 ? "#f59e0b" : "#3b82f6";
        ctx.fillRect(bx, baseY - bh, barW, bh);
        if (showLabels) {
          ctx.fillStyle = "#f8fafc";
          ctx.font = "bold 11px sans-serif";
          ctx.textAlign = "center";
          ctx.fillText(val, bx + barW / 2, baseY - bh - 5);
          ctx.fillStyle = "#94a3b8";
          ctx.fillText(`X${idx + 1}`, bx + barW / 2, baseY + 15);
        }
      });

      // Línea de la media aritmética
      const meanY = baseY - (mean / maxVal) * (h - 65);
      ctx.strokeStyle = "#10b981";
      ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(24, meanY); ctx.lineTo(w - 24, meanY); ctx.stroke();

      return `Media (x̄) = ${mean.toFixed(1)}  |  Mediana (Me) = ${median}`;
    }

    case "probability_wheel": {
      const fav = params.fav;
      const total = meta.totalSectors || 8;
      const trials = params.trials;
      const theoPct = Math.round((fav / total) * 100);
      // Simulación determinista-estocástica suave según N ensayos
      const jitter = Math.round((Math.sin(trials * 0.7 + fav) * 18) / Math.sqrt(trials / 10));
      const expPct = Math.max(0, Math.min(100, theoPct + jitter));

      const cx = 105, cy = h / 2, r = 68;
      const sliceAngle = (Math.PI * 2) / total;
      for (let i = 0; i < total; i++) {
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.arc(cx, cy, r, i * sliceAngle, (i + 1) * sliceAngle);
        ctx.closePath();
        ctx.fillStyle = i < fav ? "#10b981" : "#1e293b";
        ctx.fill();
        ctx.strokeStyle = "#0f172a";
        ctx.lineWidth = 2;
        ctx.stroke();
      }

      // Barras comparativas Teórica vs Experimental
      const bx = 215, by = h - 40, maxH = 135;
      ctx.fillStyle = "#10b981";
      ctx.fillRect(bx, by - (theoPct / 100) * maxH, 42, (theoPct / 100) * maxH);
      ctx.fillStyle = "#3b82f6";
      ctx.fillRect(bx + 65, by - (expPct / 100) * maxH, 42, (expPct / 100) * maxH);

      if (showLabels) {
        ctx.fillStyle = "#f8fafc";
        ctx.font = "bold 11px sans-serif";
        ctx.textAlign = "center";
        ctx.fillText(`Teo ${theoPct}%`, bx + 21, by + 16);
        ctx.fillText(`Exp ${expPct}%`, bx + 86, by + 16);
      }

      return `Teórica: ${fav}/${total} (${theoPct}%)  |  Exp (${trials} ensayos): ${expPct}%`;
    }

    case "geometry_pythagoras": {
      const { legA, legB } = params;
      const scale = 13, aPx = legA * scale, bPx = legB * scale;
      const x0 = (w - bPx) / 2, y0 = h - 30;
      const hyp = Math.sqrt(legA ** 2 + legB ** 2);
      const hypTxt = Number.isInteger(hyp) ? hyp : hyp.toFixed(2);

      ctx.fillStyle = "rgba(59, 130, 246, 0.22)";
      ctx.strokeStyle = "#3b82f6";
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0 + bPx, y0); ctx.lineTo(x0, y0 - aPx);
      ctx.closePath(); ctx.fill(); ctx.stroke();

      ctx.strokeStyle = "#10b981";
      ctx.lineWidth = 3.5;
      ctx.beginPath(); ctx.moveTo(x0, y0 - aPx); ctx.lineTo(x0 + bPx, y0); ctx.stroke();

      if (showLabels) {
        ctx.fillStyle = "#f8fafc";
        ctx.font = "bold 11px sans-serif";
        ctx.textAlign = "center";
        ctx.fillText(`b=${legB}`, x0 + bPx / 2, y0 + 16);
        ctx.fillText(`a=${legA}`, x0 - 22, y0 - aPx / 2);
        ctx.fillStyle = "#34d399";
        ctx.fillText(`c=${hypTxt}`, x0 + bPx / 2 + 24, y0 - aPx / 2 - 5);
      }
      return `c = √(${legA}² + ${legB}²) = ${hypTxt} cm`;
    }

    case "geometry_circle": {
      const r = params.radius;
      const cx = w / 2, cy = h / 2, rPx = r * 13;
      ctx.fillStyle = "rgba(99, 102, 241, 0.24)";
      ctx.strokeStyle = "#818cf8";
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(cx, cy, rPx, 0, Math.PI * 2); ctx.fill(); ctx.stroke();

      ctx.strokeStyle = "#fbbf24";
      ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + rPx, cy); ctx.stroke();

      if (showLabels) {
        ctx.fillStyle = "#fbbf24";
        ctx.font = "bold 12px sans-serif";
        ctx.textAlign = "center";
        ctx.fillText(`r = ${r} cm`, cx + rPx / 2, cy - 8);
      }
      return `r = ${r} cm  |  C = ${(2 * Math.PI * r).toFixed(2)} cm  |  A = ${(Math.PI * r * r).toFixed(2)} cm²`;
    }

    case "trig_unit_circle": {
      const deg = params.angle;
      const rad = (deg * Math.PI) / 180;
      const cx = 88, cy = h / 2, r = 62;

      // Círculo unitario
      ctx.strokeStyle = "#475569";
      ctx.lineWidth = 1.5;
      ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx - r - 10, cy); ctx.lineTo(cx + r + 10, cy); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx, cy - r - 10); ctx.lineTo(cx, cy + r + 10); ctx.stroke();

      const px = cx + r * Math.cos(rad);
      const py = cy - r * Math.sin(rad);

      // Radio vector y proyección seno
      ctx.strokeStyle = "#38bdf8";
      ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(px, py); ctx.stroke();

      ctx.strokeStyle = "#10b981";
      ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(px, cy); ctx.lineTo(px, py); ctx.stroke();

      // Onda seno conectada a la derecha
      const waveStart = 175, waveW = w - waveStart - 16;
      ctx.strokeStyle = "#334155";
      ctx.beginPath(); ctx.moveTo(waveStart, cy); ctx.lineTo(waveStart + waveW, cy); ctx.stroke();

      ctx.strokeStyle = "#10b981";
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      for (let i = 0; i <= waveW; i++) {
        const a = (i / waveW) * Math.PI * 2;
        const wy = cy - Math.sin(a) * r;
        if (i === 0) ctx.moveTo(waveStart + i, wy); else ctx.lineTo(waveStart + i, wy);
      }
      ctx.stroke();

      const curWaveX = waveStart + (deg / 360) * waveW;
      ctx.save();
      ctx.setLineDash([4, 4]);
      ctx.strokeStyle = "#fbbf24";
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(curWaveX, py); ctx.stroke();
      ctx.restore();

      ctx.fillStyle = "#fbbf24";
      ctx.beginPath(); ctx.arc(curWaveX, py, 5, 0, Math.PI * 2); ctx.fill();

      return `θ = ${deg}°  |  sen(θ) = ${Math.sin(rad).toFixed(2)}  |  cos(θ) = ${Math.cos(rad).toFixed(2)}`;
    }

    case "trig_waves": {
      const cy = h / 2, ampScale = 44;
      if (showGrid) {
        ctx.strokeStyle = "#1e293b";
        ctx.lineWidth = 1;
        for (let x = 0; x < w; x += 28) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
        for (let y = cy % 22; y < h; y += 22) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
      }
      ctx.strokeStyle = "#64748b";
      ctx.beginPath(); ctx.moveTo(0, cy); ctx.lineTo(w, cy); ctx.stroke();

      if (meta && meta.targetWave) {
        const tw = meta.targetWave;
        ctx.save();
        ctx.setLineDash([6, 5]);
        ctx.strokeStyle = "#10b981";
        ctx.lineWidth = 3;
        plotWave(ctx, w, cy, ampScale, tw.A, tw.B, tw.C);
        ctx.restore();
      }

      const { A, B, C } = params;
      ctx.strokeStyle = "#3b82f6";
      ctx.lineWidth = 3;
      plotWave(ctx, w, cy, ampScale, A, B, C);

      const signC = C === 0 ? "" : C > 0 ? ` + ${C}` : ` - ${Math.abs(C)}`;
      return `y = ${A} · sen(${B}x${signC})`;
    }
  }
  return "";
}

function plotPoly(ctx, w, a, b, c, cx, cy, scale) {
  ctx.beginPath();
  let first = true;
  for (let px = 0; px <= w; px += 2) {
    const x = (px - cx) / scale;
    const y = a * x * x + b * x + c;
    const py = cy - y * scale;
    if (first) { ctx.moveTo(px, py); first = false; } else { ctx.lineTo(px, py); }
  }
  ctx.stroke();
}

function plotWave(ctx, w, cy, ampScale, A, B, C) {
  ctx.beginPath();
  for (let px = 0; px <= w; px += 2) {
    const x = (px / w) * Math.PI * 2;
    const y = A * Math.sin(B * x + C);
    const py = cy - y * ampScale;
    if (px === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.stroke();
}

// =========================================================================
// 13. PANEL DOCENTE: ANALÍTICA EN VIVO, RADAR DE DIFICULTADES Y MAPA MEN
// =========================================================================
function renderTeacherDashboard() {
  const allStudents = Object.values(db.users).filter((u) => u.role === "student");

  // Poblar selectores de grupo y ruta
  const groupSelect = document.getElementById("teacherGroupFilter");
  const prevGroup = groupSelect.value;
  const uniqueGroups = [...new Set(allStudents.map((s) => `${s.grade} - ${s.group}`))];
  groupSelect.innerHTML = `<option value="ALL">Todos los grupos (${allStudents.length})</option>`;
  uniqueGroups.forEach((g) => {
    const opt = document.createElement("option");
    opt.value = g;
    opt.textContent = g;
    groupSelect.appendChild(opt);
  });
  if ([...groupSelect.options].some((o) => o.value === prevGroup)) groupSelect.value = prevGroup;

  const routeSelect = document.getElementById("teacherRouteFilter");
  const prevRoute = routeSelect.value;
  routeSelect.innerHTML = `<option value="ALL">Todas las rutas / tareas</option>`;
  db.routes.forEach((r) => {
    const opt = document.createElement("option");
    opt.value = r.id;
    opt.textContent = `${r.grade} · ${r.title}`;
    routeSelect.appendChild(opt);
  });
  if ([...routeSelect.options].some((o) => o.value === prevRoute)) routeSelect.value = prevRoute;

  applyTeacherFilters();
  renderTeacherBuilder();
}

function applyTeacherFilters() {
  const query = document.getElementById("teacherSearchInput").value.toLowerCase().trim();
  const groupFilter = document.getElementById("teacherGroupFilter").value;
  const routeFilter = document.getElementById("teacherRouteFilter").value;
  const showColScale = document.getElementById("colombianScaleToggle").checked;

  document.getElementById("thGradeScale").style.display = showColScale ? "" : "none";

  let students = Object.values(db.users).filter((u) => u.role === "student");

  if (query) {
    students = students.filter(
      (s) => s.name.toLowerCase().includes(query) || (s.username || "").toLowerCase().includes(query)
    );
  }
  if (groupFilter !== "ALL") {
    students = students.filter((s) => `${s.grade} - ${s.group}` === groupFilter);
  }

  const selectedRoute = routeFilter !== "ALL" ? db.routes.find((r) => r.id === routeFilter) : null;
  if (selectedRoute) {
    students = students.filter((s) => s.grade === selectedRoute.grade);
  }

  // Calcular Radar de Dificultades sobre los estudiantes filtrados
  const frictionStats = {};
  const masteryCount = {};
  const candidateTopics = selectedRoute
    ? TOPIC_BANK.filter((t) => selectedRoute.topicIds.includes(t.id))
    : TOPIC_BANK;

  candidateTopics.forEach((t) => {
    frictionStats[t.id] = { topic: t, attempts: 0, hints: 0, checkFails: 0, score: 0 };
    masteryCount[t.id] = { topic: t, completedBy: 0 };
  });

  let totalPctSum = 0;

  students.forEach((st) => {
    const targetTopicIds = selectedRoute
      ? selectedRoute.topicIds
      : TOPIC_BANK.filter((t) => t.grade === st.grade).map((t) => t.id);

    const completedInScope = (st.completedIds || []).filter((id) => targetTopicIds.includes(id));
    const pct = targetTopicIds.length > 0 ? Math.round((completedInScope.length / targetTopicIds.length) * 100) : 0;
    totalPctSum += pct;

    completedInScope.forEach((id) => {
      if (masteryCount[id]) masteryCount[id].completedBy++;
    });

    Object.keys(frictionStats).forEach((tId) => {
      const att = (st.attemptsByTopic || {})[tId] || 0;
      const hnt = (st.hintsUsedByTopic || {})[tId] || 0;
      const chk = (st.checkFailsByTopic || {})[tId] || 0;
      frictionStats[tId].attempts += att;
      frictionStats[tId].hints += hnt;
      frictionStats[tId].checkFails += chk;
      frictionStats[tId].score += hnt * 2 + chk * 2 + Math.max(0, att - 1);
    });
  });

  const sortedFriction = Object.values(frictionStats).sort((a, b) => b.score - a.score);
  const hardest = sortedFriction[0];
  if (hardest && hardest.score > 0) {
    document.getElementById("radarHardestTopic").textContent = `${hardest.topic.grade} · ${hardest.topic.title}`;
    document.getElementById("radarHardestStats").textContent = `${hardest.attempts} intentos · ${hardest.hints} pistas · ${hardest.checkFails} fallos chequeo`;
  } else {
    document.getElementById("radarHardestTopic").textContent = "Sin fricciones registradas";
    document.getElementById("radarHardestStats").textContent = "0 pistas o fallos acumulados en el filtro";
  }

  const sortedMastery = Object.values(masteryCount).sort((a, b) => b.completedBy - a.completedBy);
  const easiest = sortedMastery[0];
  if (easiest && easiest.completedBy > 0) {
    document.getElementById("radarEasiestTopic").textContent = `${easiest.topic.grade} · ${easiest.topic.title}`;
    document.getElementById("radarEasiestStats").textContent = `Dominado por ${easiest.completedBy} estudiante(s)`;
  } else {
    document.getElementById("radarEasiestTopic").textContent = "En progreso inicial";
    document.getElementById("radarEasiestStats").textContent = "Aún sin módulos completados en este filtro";
  }

  const avgPct = students.length > 0 ? Math.round(totalPctSum / students.length) : 0;
  document.getElementById("kpiAvgProgress").textContent = `${avgPct}%`;
  document.getElementById("kpiTotalStudents").textContent = `${students.length} estudiante(s) en vista`;
  document.getElementById("radarSampleLabel").textContent = groupFilter === "ALL" ? "Todos los grupos" : groupFilter;

  // Renderizar Tabla Panorámica en Vivo
  const tbody = document.getElementById("studentsTableBody");
  tbody.innerHTML = "";

  if (students.length === 0) {
    tbody.innerHTML = `<tr><td colspan="6" style="text-align:center;color:#94a3b8;padding:18px;">No hay estudiantes que coincidan con el filtro seleccionado.</td></tr>`;
    return;
  }

  students.forEach((st) => {
    const targetTopicIds = selectedRoute
      ? selectedRoute.topicIds
      : TOPIC_BANK.filter((t) => t.grade === st.grade).map((t) => t.id);

    const completedInScope = (st.completedIds || []).filter((id) => targetTopicIds.includes(id));
    const pct = targetTopicIds.length > 0 ? Math.round((completedInScope.length / targetTopicIds.length) * 100) : 0;
    // Escala Nacional Colombiana 1.0 a 5.0
    const colGrade = (1.0 + (pct / 100) * 4.0).toFixed(1);
    const scaleClass = colGrade >= 4.0 ? "high" : colGrade < 3.0 ? "low" : "";
    const lastConn = st.lastActive ? new Date(st.lastActive).toLocaleDateString("es-CO", { day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" }) : "Reciente";

    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>${st.name}</strong><br/><small style="color:#94a3b8">@${st.username || st.id}</small></td>
      <td><span class="route-badge">${st.grade}</span> <small>${st.group}</small></td>
      <td>
        <strong>${pct}%</strong> <small style="color:#fbbf24">(⚡${st.xp || 0})</small>
        <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
      </td>
      <td style="display:${showColScale ? "" : "none"}"><span class="grade-pill-score ${scaleClass}">${colGrade}</span></td>
      <td>🏅 ${(st.badges || []).length}</td>
      <td><small style="color:#94a3b8">${lastConn}</small></td>
    `;
    tbody.appendChild(tr);
  });
}

// Mapa de Progresión Curricular MEN (6° a 11°)
function renderCurriculumMap(grade) {
  selectedCurriculumGrade = grade;
  document.querySelectorAll("#curriculumGradeTabs .grade-chip").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.grade === grade);
  });

  const container = document.getElementById("curriculumTimelineContainer");
  container.innerHTML = "";

  const nodes = MEN_CURRICULUM_MAP[grade] || [];
  nodes.forEach((node) => {
    const hasSims = node.topicIds && node.topicIds.length > 0;
    const card = document.createElement("div");
    card.className = `curr-node-card ${hasSims ? "" : "expansion"}`;

    const simButtons = hasSims
      ? node.topicIds.map((tId) => {
          const t = TOPIC_BANK.find((item) => item.id === tId);
          return t ? `<button class="theory-btn proj-curr-btn" data-sim="${t.simType}">🧪 Proyectar: ${t.title}</button>` : "";
        }).join(" ")
      : `<span class="route-badge">Módulo teórico en expansión</span>`;

    card.innerHTML = `
      <div class="curr-node-top">
        <div>
          <span class="route-badge">${node.period}</span>
          <span class="route-badge">${node.thinking}</span>
        </div>
        <div>${simButtons}</div>
      </div>
      <h4>${node.dba}</h4>
      <div class="curr-meta-grid">
        <div><span>Estándar Básico (EBC):</span><p>${node.ebc}</p></div>
        <div><span>Evidencia de Aprendizaje (Mallas MEN):</span><p>${node.evidence}</p></div>
        <div><span>Competencia ICFES (Saber):</span><p>${node.icfes}</p></div>
      </div>
    `;
    container.appendChild(card);
  });

  container.querySelectorAll(".proj-curr-btn").forEach((btn) => {
    btn.onclick = () => openSandboxMode(btn.dataset.sim);
  });
}

function renderTeacherBuilder() {
  const selector = document.getElementById("topicSelectorList");
  selector.innerHTML = "";
  TOPIC_BANK.forEach((t) => {
    const row = document.createElement("label");
    row.className = "topic-check-item";
    row.innerHTML = `
      <input type="checkbox" value="${t.id}" />
      <div>
        <strong>[${t.grade}] ${t.title}</strong><br/>
        <small style="color:#94a3b8">${t.dba} · ${t.thinking}</small>
      </div>
    `;
    selector.appendChild(row);
  });

  const routesList = document.getElementById("teacherRoutesList");
  routesList.innerHTML = "";
  db.routes.forEach((r) => {
    const item = document.createElement("div");
    item.className = "student-progress-card";
    item.innerHTML = `
      <div class="sp-top">
        <h4><span class="route-badge">${r.grade}</span> ${r.title}</h4>
        ${r.isTeacherTask ? `<button class="delete-route-btn" data-id="${r.id}">Eliminar</button>` : '<span class="route-badge">Base MEN</span>'}
      </div>
      <small style="color:#94a3b8">${(r.topicIds || []).length} módulos incluidos · ${r.intro}</small>
    `;
    routesList.appendChild(item);
  });

  routesList.querySelectorAll(".delete-route-btn").forEach((btn) => {
    btn.onclick = () => {
      db.routes = db.routes.filter((r) => r.id !== btn.dataset.id);
      saveDB();
      renderTeacherDashboard();
    };
  });
}

// =========================================================================
// 14. PANEL DE ADMINISTRACIÓN DE USUARIOS (ROL CREADOR)
// =========================================================================
document.getElementById("adminNewRole").onchange = (e) => {
  document.getElementById("adminStudentFields").classList.toggle("hidden", e.target.value !== "student");
};

document.getElementById("adminCreateSingleBtn").onclick = () => {
  const role = document.getElementById("adminNewRole").value;
  const name = document.getElementById("adminNewName").value.trim();
  const username = document.getElementById("adminNewUsername").value.trim();
  const password = document.getElementById("adminNewPass").value.trim() || "1234";
  const grade = document.getElementById("adminNewGrade").value;
  const group = document.getElementById("adminNewGroup").value.trim() || "General";

  if (!name || !username) {
    showModal("⚠️", "Campos requeridos", "Ingresa el nombre completo y el usuario.", null);
    return;
  }

  const id = normalizeUserId(username);
  db.users[id] = {
    id,
    username,
    password,
    name,
    role,
    grade: role === "student" ? grade : "Todos",
    group: role === "student" ? group : "Docentes",
    xp: 0,
    completedIds: [],
    badges: [],
    attemptsByTopic: {},
    hintsUsedByTopic: {},
    checkFailsByTopic: {},
    diagnosticDone: false,
    lastActive: new Date().toISOString()
  };

  saveDB();
  document.getElementById("adminNewName").value = "";
  document.getElementById("adminNewUsername").value = "";
  renderCreatorDirectory();
  showModal("✅", "Usuario Creado", `Cuenta ${role === "student" ? "de Estudiante (" + grade + ")" : "Docente"} creada y sincronizada.`, null);
};

document.getElementById("adminCreateBatchBtn").onclick = () => {
  const grade = document.getElementById("batchGradeSelect").value;
  const group = document.getElementById("batchGroupInput").value.trim() || "General";
  const lines = document.getElementById("batchNamesTextarea").value
    .split("\n")
    .map((l) => l.trim())
    .filter((l) => l.length > 1);

  if (lines.length === 0) {
    showModal("⚠️", "Lista vacía", "Pega al menos un nombre de estudiante para generar el lote.", null);
    return;
  }

  const generated = [];
  lines.forEach((fullName, index) => {
    const slug = fullName
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/[^a-z0-9]+/g, ".")
      .replace(/^\.|\.$/g, "");
    const username = `${slug}_${group.toLowerCase().replace(/[^a-z0-9]/g, "") || (index + 1)}`;
    const pass = "1234";
    const id = normalizeUserId(username);

    db.users[id] = {
      id,
      username,
      password: pass,
      name: fullName,
      role: "student",
      grade,
      group,
      xp: 0,
      completedIds: [],
      badges: [],
      attemptsByTopic: {},
      hintsUsedByTopic: {},
      checkFailsByTopic: {},
      diagnosticDone: false,
      lastActive: new Date().toISOString()
    };
    generated.push(`• ${fullName} → usuario: <strong>${username}</strong> | clave: <strong>${pass}</strong>`);
  });

  saveDB();
  renderCreatorDirectory();
  const resBox = document.getElementById("batchResultBox");
  resBox.classList.remove("hidden");
  resBox.innerHTML = `<strong>✅ ${generated.length} estudiantes creados en ${grade} (${group}):</strong><br/>${generated.join("<br/>")}`;
};

function renderCreatorDirectory() {
  const q = document.getElementById("directorySearchInput").value.toLowerCase().trim();
  const list = document.getElementById("directoryList");
  list.innerHTML = "";

  const users = Object.values(db.users).filter((u) => {
    if (!q) return true;
    return (
      (u.name || "").toLowerCase().includes(q) ||
      (u.username || "").toLowerCase().includes(q) ||
      (u.grade || "").toLowerCase().includes(q) ||
      (u.group || "").toLowerCase().includes(q) ||
      (u.role || "").toLowerCase().includes(q)
    );
  });

  if (users.length === 0) {
    list.innerHTML = `<div class="student-progress-card"><small style="color:#94a3b8;text-align:center;">No hay usuarios registrados en el directorio.</small></div>`;
    return;
  }

  users.forEach((u) => {
    const card = document.createElement("div");
    card.className = "student-progress-card";
    card.innerHTML = `
      <div class="sp-top">
        <div>
          <h4>${u.name} <span class="route-badge">${u.role === "teacher" ? "Docente" : "Estudiante · " + u.grade}</span></h4>
          <small style="color:#94a3b8">@${u.username} · Grupo: ${u.group} · Clave: ${u.password || "1234"}</small>
        </div>
        <div class="welcome-actions">
          ${u.role === "student" ? `<button class="icon-btn move-usr-btn" data-id="${u.id}">Cambiar Grado/Grupo</button>` : ""}
          <button class="icon-btn reset-pw-btn" data-id="${u.id}">Clave 1234</button>
          <button class="delete-route-btn del-usr-btn" data-id="${u.id}">Eliminar</button>
        </div>
      </div>
    `;
    list.appendChild(card);
  });

  list.querySelectorAll(".reset-pw-btn").forEach((btn) => {
    btn.onclick = () => {
      db.users[btn.dataset.id].password = "1234";
      saveDB();
      renderCreatorDirectory();
      showModal("🔑", "Contraseña Restablecida", "La contraseña del usuario se restableció a 1234.", null);
    };
  });

  list.querySelectorAll(".move-usr-btn").forEach((btn) => {
    btn.onclick = () => {
      const u = db.users[btn.dataset.id];
      const grades = ["6°", "7°", "8°", "9°", "10°", "11°"];
      const nextGrade = grades[(grades.indexOf(u.grade) + 1) % grades.length];
      u.grade = nextGrade;
      saveDB();
      renderCreatorDirectory();
    };
  });

  list.querySelectorAll(".del-usr-btn").forEach((btn) => {
    btn.onclick = () => {
      delete db.users[btn.dataset.id];
      saveDB();
      renderCreatorDirectory();
    };
  });
}

// =========================================================================
// 15. EVENTOS DE INTERFAZ Y NAVEGACIÓN
// =========================================================================
function showModal(icon, title, message, onConfirm) {
  const modal = document.getElementById("feedbackModal");
  document.getElementById("modalIcon").textContent = icon;
  document.getElementById("modalTitle").textContent = title;
  document.getElementById("modalMessage").textContent = message;
  modal.classList.remove("hidden");
  document.getElementById("modalActionBtn").onclick = () => {
    modal.classList.add("hidden");
    if (onConfirm) onConfirm();
  };
}

// Tabs Login
document.getElementById("tabRoleStudent").onclick = () => {
  ["tabRoleStudent", "tabRoleTeacher", "tabRoleCreator"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabRoleStudent").classList.add("active");
  document.getElementById("studentLoginForm").classList.remove("hidden");
  document.getElementById("teacherLoginForm").classList.add("hidden");
  document.getElementById("creatorLoginForm").classList.add("hidden");
};

document.getElementById("tabRoleTeacher").onclick = () => {
  ["tabRoleStudent", "tabRoleTeacher", "tabRoleCreator"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabRoleTeacher").classList.add("active");
  document.getElementById("teacherLoginForm").classList.remove("hidden");
  document.getElementById("studentLoginForm").classList.add("hidden");
  document.getElementById("creatorLoginForm").classList.add("hidden");
};

document.getElementById("tabRoleCreator").onclick = () => {
  ["tabRoleStudent", "tabRoleTeacher", "tabRoleCreator"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabRoleCreator").classList.add("active");
  document.getElementById("creatorLoginForm").classList.remove("hidden");
  document.getElementById("studentLoginForm").classList.add("hidden");
  document.getElementById("teacherLoginForm").classList.add("hidden");
};

document.getElementById("studentLoginBtn").onclick = () => {
  loginStudent(
    document.getElementById("studentUserInput").value,
    document.getElementById("studentPassInput").value,
    document.getElementById("studentGradeSelect").value,
    document.getElementById("studentNameInput").value,
    document.getElementById("studentGroupInput").value
  );
};

document.getElementById("teacherLoginBtn").onclick = () => {
  loginTeacher(
    document.getElementById("teacherUserInput").value,
    document.getElementById("teacherPassInput").value
  );
};

document.getElementById("creatorLoginBtn").onclick = () => {
  loginCreator(
    document.getElementById("creatorUserInput").value,
    document.getElementById("creatorPassInput").value
  );
};

document.getElementById("logoutBtn").onclick = () => {
  currentUser = null;
  document.getElementById("topStats").classList.add("hidden");
  document.getElementById("userRoleSubtitle").textContent = "Aprendizaje Visual · Estándares MEN";
  switchView("authView");
};

// Controles Globales Barra Superior
document.getElementById("muteToggleBtn").textContent = isMuted ? "🔇" : "🔊";
document.getElementById("muteToggleBtn").onclick = () => {
  isMuted = !isMuted;
  localStorage.setItem("geomath_muted", JSON.stringify(isMuted));
  document.getElementById("muteToggleBtn").textContent = isMuted ? "🔇" : "🔊";
};

document.getElementById("pedagogyInfoBtn").onclick = () => document.getElementById("pedagogyModal").classList.remove("hidden");
document.getElementById("closePedagogyBtn").onclick = () => document.getElementById("pedagogyModal").classList.add("hidden");

// Navegación Estudiante
document.getElementById("recalibrateBtn").onclick = () => startVisualDiagnostic();
document.getElementById("openBadgesBtn").onclick = () => openBadgesModal();
document.getElementById("closeBadgesBtn").onclick = () => document.getElementById("badgesModal").classList.add("hidden");
document.getElementById("openSandboxModeBtn").onclick = () => openSandboxMode();
document.getElementById("lessonBackBtn").onclick = () => switchView("pathView");
document.getElementById("goToPracticeBtn").onclick = () => startChallengeSandbox();
document.getElementById("newVariantBtn").onclick = () => startChallengeSandbox();
document.getElementById("challengeBackBtn").onclick = () => { renderStudentRoutes(); switchView("pathView"); };
document.getElementById("reviewTheoryBtn").onclick = () => switchView("lessonView");

// Laboratorio Abierto
document.getElementById("sandboxBackBtn").onclick = () => {
  if (currentUser && currentUser.role === "teacher") switchView("teacherView");
  else { renderStudentRoutes(); switchView("pathView"); }
};
document.getElementById("sandboxSimSelect").onchange = (e) => {
  sandboxSimType = e.target.value;
  initSandboxSliders();
};
document.getElementById("sandboxResetBtn").onclick = () => initSandboxSliders();
document.getElementById("toggleGridCheck").onchange = () => updateSandboxCanvas();
document.getElementById("toggleLabelsCheck").onchange = () => updateSandboxCanvas();

// Navegación Panel Docente
document.getElementById("teacherOpenSandboxBtn").onclick = () => openSandboxMode();

document.getElementById("tabTeacherProgress").onclick = async () => {
  ["tabTeacherProgress", "tabTeacherCurriculum", "tabTeacherBuilder"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabTeacherProgress").classList.add("active");
  document.getElementById("teacherProgressPanel").classList.remove("hidden");
  document.getElementById("teacherCurriculumPanel").classList.add("hidden");
  document.getElementById("teacherBuilderPanel").classList.add("hidden");
  await syncFromCloud();
  renderTeacherDashboard();
};

document.getElementById("tabTeacherCurriculum").onclick = () => {
  ["tabTeacherProgress", "tabTeacherCurriculum", "tabTeacherBuilder"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabTeacherCurriculum").classList.add("active");
  document.getElementById("teacherCurriculumPanel").classList.remove("hidden");
  document.getElementById("teacherProgressPanel").classList.add("hidden");
  document.getElementById("teacherBuilderPanel").classList.add("hidden");
  renderCurriculumMap(selectedCurriculumGrade);
};

document.getElementById("tabTeacherBuilder").onclick = () => {
  ["tabTeacherProgress", "tabTeacherCurriculum", "tabTeacherBuilder"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabTeacherBuilder").classList.add("active");
  document.getElementById("teacherBuilderPanel").classList.remove("hidden");
  document.getElementById("teacherProgressPanel").classList.add("hidden");
  document.getElementById("teacherCurriculumPanel").classList.add("hidden");
};

document.getElementById("teacherSearchInput").oninput = () => applyTeacherFilters();
document.getElementById("teacherGroupFilter").onchange = () => applyTeacherFilters();
document.getElementById("teacherRouteFilter").onchange = () => applyTeacherFilters();
document.getElementById("colombianScaleToggle").onchange = () => applyTeacherFilters();

document.querySelectorAll("#curriculumGradeTabs .grade-chip").forEach((btn) => {
  btn.onclick = () => renderCurriculumMap(btn.dataset.grade);
});

document.getElementById("assignGradeTramoBtn").onclick = () => {
  const gradeTopics = TOPIC_BANK.filter((t) => t.grade === selectedCurriculumGrade).map((t) => t.id);
  if (gradeTopics.length === 0) return;
  db.routes.push({
    id: "route_task_" + Date.now(),
    grade: selectedCurriculumGrade,
    title: `Taller Curricular MEN · Grado ${selectedCurriculumGrade}`,
    focus: "Ruta Asignada desde Mapa Curricular",
    isTeacherTask: true,
    intro: `Actividad asignada desde el Mapa de Progresión MEN para reforzar los DBA de Grado ${selectedCurriculumGrade}.`,
    topicIds: gradeTopics
  });
  saveDB();
  showModal("📌", "Tramo Asignado", `Se publicó una nueva tarea con los ${gradeTopics.length} simuladores de Grado ${selectedCurriculumGrade}.`, null);
};

document.getElementById("saveNewRouteBtn").onclick = () => {
  const title = document.getElementById("newRouteTitle").value.trim();
  const grade = document.getElementById("newRouteGrade").value;
  const intro = document.getElementById("newRouteIntro").value.trim();
  const selectedIds = Array.from(document.querySelectorAll("#topicSelectorList input:checked")).map((c) => c.value);

  if (!title || !intro || selectedIds.length === 0) {
    showModal("⚠️", "Campos incompletos", "Completa el título, la introducción pedagógica y selecciona al menos un módulo.", null);
    return;
  }

  db.routes.push({
    id: "route_custom_" + Date.now(),
    grade,
    title,
    focus: "Tarea Personalizada DBA",
    isTeacherTask: true,
    intro,
    topicIds: selectedIds
  });

  saveDB();
  document.getElementById("newRouteTitle").value = "";
  document.getElementById("newRouteIntro").value = "";
  renderTeacherDashboard();
  showModal("✅", "Ruta Publicada", `La tarea para Grado ${grade} ya está sincronizada.`, null);
};

// Navegación Panel Creador
document.getElementById("tabCreatorSingle").onclick = () => {
  ["tabCreatorSingle", "tabCreatorBatch", "tabCreatorDirectory"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabCreatorSingle").classList.add("active");
  document.getElementById("creatorSinglePanel").classList.remove("hidden");
  document.getElementById("creatorBatchPanel").classList.add("hidden");
  document.getElementById("creatorDirectoryPanel").classList.add("hidden");
};

document.getElementById("tabCreatorBatch").onclick = () => {
  ["tabCreatorSingle", "tabCreatorBatch", "tabCreatorDirectory"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabCreatorBatch").classList.add("active");
  document.getElementById("creatorBatchPanel").classList.remove("hidden");
  document.getElementById("creatorSinglePanel").classList.add("hidden");
  document.getElementById("creatorDirectoryPanel").classList.add("hidden");
};

document.getElementById("tabCreatorDirectory").onclick = () => {
  ["tabCreatorSingle", "tabCreatorBatch", "tabCreatorDirectory"].forEach((id) => document.getElementById(id).classList.remove("active"));
  document.getElementById("tabCreatorDirectory").classList.add("active");
  document.getElementById("creatorDirectoryPanel").classList.remove("hidden");
  document.getElementById("creatorSinglePanel").classList.add("hidden");
  document.getElementById("creatorBatchPanel").classList.add("hidden");
  renderCreatorDirectory();
};

document.getElementById("directorySearchInput").oninput = () => renderCreatorDirectory();

if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("sw.js").catch(() => {});
}
setSyncStatus(hasPendingSync);
syncFromCloud();