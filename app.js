// Base de datos en tiempo real conectada a tu proyecto Firebase
const FIREBASE_URL = "https://geomath-tech-app-default-rtdb.firebaseio.com";
const TEACHER_PIN = "1234";

// =========================================================================
// 1. BANCO CURRICULAR DE TEMAS IMPLEMENTADOS (CADA UNO CON ENSEÑANZA + RETO)
// =========================================================================
const TOPIC_BANK = [
  {
    id: "poly_01",
    dba: "DBA-7-08 · Polinomios",
    grade: "7.º",
    title: "Grado y Coeficientes de un Polinomio",
    type: "polynomial",
    xp: 50,
    lesson: {
      subtitle: "Cómo los números 'a' y 'c' transforman una parábola",
      explanation: "Un polinomio cuadrático tiene la forma f(x) = ax² + bx + c. El coeficiente 'a' decide qué tan abierta o cerrada es la curva (si es positivo abre hacia arriba; si es negativo, hacia abajo). El término independiente 'c' sube o baja toda la gráfica sobre el eje vertical Y.",
      example: "Si tenemos f(x) = 1x² + 0x - 2, el número -2 al final indica que la curva cruzará el eje Y exactamente en el punto (0, -2).",
      rule: "Observa primero dónde corta la curva verde el eje vertical Y (ese es el valor de 'c') y luego ajusta la apertura con 'a'."
    },
    goal: "Ajusta 'a' y 'c' para que tu parábola azul coincida exactamente con la curva objetivo verde.",
    sliders: [
      { id: "a", label: "Coeficiente cuadrático (a)", min: -2, max: 3, step: 0.5, initial: 2 },
      { id: "b", label: "Coeficiente lineal (b)", min: -4, max: 4, step: 1, initial: 0 },
      { id: "c", label: "Término independiente (c)", min: -4, max: 4, step: 1, initial: 1 }
    ],
    target: { a: 1, b: 0, c: -2 },
    hintLow: "Fíjate en el punto más bajo de la curva verde: corta el eje Y en -2 (c = -2) y su apertura es a = 1.",
    successText: "¡Excelente! Comprendiste el efecto visual del coeficiente principal 'a' y del término independiente 'c'."
  },
  {
    id: "poly_02",
    dba: "DBA-7-08 · Polinomios",
    title: "Reducción de Términos Semejantes",
    type: "polynomial",
    xp: 60,
    lesson: {
      subtitle: "Agrupar letras iguales y aplicar la ley de signos",
      explanation: "Para simplificar un polinomio, solo podemos sumar o restar términos que tengan exactamente la misma variable y exponente. Cuando el término cuadrático vale cero (a = 0), el polinomio se convierte en una línea recta: f(x) = bx + c.",
      example: "En la expresión (3x - 5x) + (4 - 1): agrupamos las 'x' → 3x - 5x = -2x, y los números solos → 4 - 1 = +3. El resultado es f(x) = -2x + 3.",
      rule: "Si el coeficiente cuadrático es 0 (a = 0), la gráfica será una línea recta con inclinación 'b'."
    },
    goal: "Simplifica (3x - 5x) + (4 - 1) y ajusta 'a', 'b' y 'c' para graficar el polinomio resultante.",
    sliders: [
      { id: "a", label: "Término cuadrático (a)", min: -2, max: 2, step: 1, initial: 1 },
      { id: "b", label: "Término lineal (b)", min: -5, max: 5, step: 1, initial: 2 },
      { id: "c", label: "Término independiente (c)", min: -5, max: 5, step: 1, initial: 0 }
    ],
    target: { a: 0, b: -2, c: 3 },
    hintLow: "Al simplificar (3x - 5x) + (4 - 1) no queda ningún término con x² (a = 0), queda b = -2 y c = 3.",
    successText: "¡Muy bien! Redujiste términos semejantes y representaste f(x) = -2x + 3 como una función lineal decreciente."
  },
  {
    id: "poly_03",
    dba: "DBA-7-09 · Raíces f(x)=0",
    title: "Raíces y Cortes con el Eje X",
    type: "polynomial",
    xp: 75,
    lesson: {
      subtitle: "¿Dónde vale cero un polinomio?",
      explanation: "Las raíces (o ceros) de un polinomio son los valores de 'x' donde la gráfica cruza el eje horizontal X, es decir, donde f(x) = 0.",
      example: "En f(x) = x² - 4, si reemplazamos x = 2 obtenemos 2² - 4 = 0. Si reemplazamos x = -2 obtenemos (-2)² - 4 = 0. Por eso sus raíces son -2 y 2.",
      rule: "Busca que la parábola pase justo encima de los dos puntos rojos marcados en x = -2 y x = 2."
    },
    goal: "Ajusta los coeficientes para que la parábola corte el eje X exactamente en x = -2 y x = 2.",
    sliders: [
      { id: "a", label: "Coeficiente (a)", min: -2, max: 2, step: 0.5, initial: 0.5 },
      { id: "b", label: "Coeficiente (b)", min: -3, max: 3, step: 1, initial: 1 },
      { id: "c", label: "Término independiente (c)", min: -5, max: 2, step: 1, initial: -1 }
    ],
    target: { a: 1, b: 0, c: -4 },
    hintLow: "Para que f(2) = 0 con a = 1 y b = 0, necesitas que 1(2)² + c = 0, por lo tanto c = -4.",
    successText: "¡Logrado! Identificaste visual y algebraicamente las raíces x = -2 y x = 2 de f(x) = x² - 4."
  },
  {
    id: "lin_01",
    dba: "DBA-7-07 · Variación Lineal",
    title: "Pendiente e Intercepto en la Recta",
    type: "polynomial",
    xp: 60,
    lesson: {
      subtitle: "Razón de cambio constante en fenómenos cotidianos",
      explanation: "Una función lineal f(x) = bx + c modela situaciones donde algo aumenta o disminuye a ritmo constante. 'b' es la pendiente (cuánto sube Y por cada paso en X) y 'c' es el valor inicial cuando x = 0.",
      example: "Si un taxi cobra $2 de banderazo inicial (c = 2) y $1 por cada kilómetro (b = 1), la función es f(x) = 1x + 2.",
      rule: "Mantén a = 0 para trabajar con una recta, ubica el inicio en 'c' y ajusta la inclinación con 'b'."
    },
    goal: "Construye una recta que inicie en y = -1 cuando x = 0, y suba 2 unidades en Y por cada unidad en X.",
    sliders: [
      { id: "a", label: "Curvatura (a)", min: -1, max: 1, step: 1, initial: 0 },
      { id: "b", label: "Pendiente (b)", min: -4, max: 4, step: 1, initial: 1 },
      { id: "c", label: "Intercepto inicial (c)", min: -4, max: 4, step: 1, initial: 1 }
    ],
    target: { a: 0, b: 2, c: -1 },
    hintLow: "Como es una recta, a = 0. Si inicia en -1, c = -1; si sube 2 por cada unidad, la pendiente es b = 2.",
    successText: "¡Perfecto! Modelaste la función lineal f(x) = 2x - 1 interpretando su pendiente e intercepto."
  },
  {
    id: "geo_tri_01",
    dba: "DBA-6-04 · Geometría",
    title: "Área Dinámica del Triángulo",
    type: "geometry_triangle",
    xp: 50,
    lesson: {
      subtitle: "Relación entre la base, la altura y la superficie",
      explanation: "Todo triángulo ocupa exactamente la mitad del área de un rectángulo con su misma base y altura. Por eso su área se calcula multiplicando la base (b) por la altura perpendicular (h) y dividiendo entre 2.",
      example: "Si un triángulo tiene base b = 6 cm y altura h = 4 cm, su área es (6 × 4) / 2 = 24 / 2 = 12 cm².",
      rule: "Área = (Base × Altura) ÷ 2. Si buscas un área de 15 cm², necesitas que Base × Altura sea igual a 30."
    },
    goal: "Manipula la base (b) y la altura (h) hasta construir un triángulo con un área exacta de 15 cm².",
    sliders: [
      { id: "base", label: "Base (b) en cm", min: 2, max: 10, step: 1, initial: 4 },
      { id: "height", label: "Altura (h) en cm", min: 2, max: 10, step: 1, initial: 3 }
    ],
    targetArea: 15,
    hintLow: "Prueba combinaciones donde b × h = 30, por ejemplo: base = 6 cm y altura = 5 cm (30 ÷ 2 = 15 cm²).",
    successText: "¡Correcto! Comprobaste que distintas combinaciones de base y altura pueden generar un área de 15 cm²."
  },
  {
    id: "geo_rect_01",
    dba: "DBA-6-05 · Perímetro y Área",
    title: "Perímetro vs. Área en Rectángulos",
    type: "geometry_rect",
    xp: 65,
    lesson: {
      subtitle: "Diferenciar el contorno (perímetro) de la superficie (área)",
      explanation: "El perímetro es la suma de los cuatro lados del rectángulo: P = 2b + 2h. El área es el espacio interior: A = b × h. Dos rectángulos pueden tener la misma área pero diferente perímetro.",
      example: "Un rectángulo de base 6 cm y altura 4 cm tiene Área = 24 cm² y Perímetro = 2(6) + 2(4) = 20 cm.",
      rule: "Busca dos números que multiplicados den 24 (Área) y sumados den 10 (la mitad del Perímetro 20)."
    },
    goal: "Construye un rectángulo que tenga simultáneamente Área = 24 cm² y Perímetro = 20 cm.",
    sliders: [
      { id: "base", label: "Base (b) en cm", min: 2, max: 12, step: 1, initial: 3 },
      { id: "height", label: "Altura (h) en cm", min: 2, max: 10, step: 1, initial: 3 }
    ],
    targetArea: 24,
    targetPerimeter: 20,
    hintLow: "Necesitas que b × h = 24 y que 2b + 2h = 20. Prueba con b = 6 cm y h = 4 cm.",
    successText: "¡Excelente! Lograste equilibrar tanto el contorno (20 cm) como la superficie interior (24 cm²)."
  }
];

// =========================================================================
// 2. RUTAS INICIALES CON EXPLICACIÓN PEDAGÓGICA DE UNIDAD
// =========================================================================
const DEFAULT_ROUTES = [
  {
    id: "route_poly_7",
    title: "Ruta 1: Álgebra Visual y Polinomios",
    grade: "7.º",
    isTeacherTask: false,
    intro: "En esta ruta comprenderás qué es un polinomio, cómo reducir términos semejantes y cómo cada número de una expresión algebraica modifica su gráfica en el plano cartesiano.",
    topicIds: ["poly_01", "poly_02", "poly_03", "lin_01"]
  },
  {
    id: "route_geo_6",
    title: "Ruta 2: Geometría Dinámica y Medición",
    grade: "6.º",
    isTeacherTask: false,
    intro: "Explora cómo cambian el área y el perímetro de figuras planas al variar sus dimensiones en tiempo real.",
    topicIds: ["geo_tri_01", "geo_rect_01"]
  }
];

// =========================================================================
// 3. ESTADO GLOBAL Y SINCRONIZACIÓN CON FIREBASE REALTIME DATABASE
// =========================================================================
let db = JSON.parse(localStorage.getItem("geomath_db_v3")) || {
  users: {
    "est_demo_1": {
      id: "est_demo_1",
      name: "Mariana López",
      role: "student",
      grade: "7.º",
      xp: 110,
      lives: 5,
      completedIds: ["poly_01", "poly_02"]
    },
    "est_demo_2": {
      id: "est_demo_2",
      name: "Carlos Ruiz",
      role: "student",
      grade: "6.º",
      xp: 50,
      lives: 4,
      completedIds: ["geo_tri_01"]
    }
  },
  routes: DEFAULT_ROUTES
};

let currentUser = null;
let activeTopic = null;
let currentParams = {};
let remainingAttempts = 3;

function saveDB() {
  localStorage.setItem("geomath_db_v3", JSON.stringify(db));
  if (!FIREBASE_URL) return;

  // Cada estudiante sincroniza únicamente su nodo de usuario para evitar colisiones
  if (currentUser && currentUser.role === "student") {
    fetch(`${FIREBASE_URL}/geomath_db/users/${currentUser.id}.json`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(currentUser)
    }).catch(() => {});
  }

  // El docente sincroniza las rutas y tareas publicadas
  if (currentUser && currentUser.role === "teacher") {
    fetch(`${FIREBASE_URL}/geomath_db/routes.json`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(db.routes)
    }).catch(() => {});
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
        db.routes = cloudData.routes;
      }
      localStorage.setItem("geomath_db_v3", JSON.stringify(db));
    }
  } catch (e) {}
}

// =========================================================================
// 4. NAVEGACIÓN ENTRE VISTAS Y AUTENTICACIÓN
// =========================================================================
function switchView(viewId) {
  document.querySelectorAll(".view").forEach((v) => v.classList.remove("active"));
  document.getElementById(viewId).classList.add("active");
}

function renderQuickProfiles() {
  const students = Object.values(db.users).filter((u) => u.role === "student");
  const box = document.getElementById("quickProfilesBox");
  const list = document.getElementById("quickProfilesList");
  if (students.length === 0) {
    box.classList.add("hidden");
    return;
  }
  box.classList.remove("hidden");
  list.innerHTML = "";
  students.forEach((st) => {
    const btn = document.createElement("button");
    btn.className = "profile-chip";
    btn.textContent = `${st.name} (${st.grade})`;
    btn.onclick = () => loginStudent(st.name, st.grade);
    list.appendChild(btn);
  });
}

async function loginStudent(name, grade) {
  const cleanName = name.trim();
  if (!cleanName) {
    showModal("⚠️", "Nombre requerido", "Por favor escribe tu nombre para guardar tu avance.", null);
    return;
  }

  await syncFromCloud();

  const existing = Object.values(db.users).find(
    (u) => u.role === "student" && u.name.toLowerCase() === cleanName.toLowerCase()
  );

  if (existing) {
    currentUser = existing;
    currentUser.completedIds = currentUser.completedIds || [];
  } else {
    const newId = "est_" + Date.now();
    currentUser = {
      id: newId,
      name: cleanName,
      role: "student",
      grade: grade,
      xp: 0,
      lives: 5,
      completedIds: []
    };
    db.users[newId] = currentUser;
  }

  saveDB();
  document.getElementById("topStats").classList.remove("hidden");
  document.getElementById("xpPill").classList.remove("hidden");
  document.getElementById("livesPill").classList.remove("hidden");
  document.getElementById("userRoleSubtitle").textContent = `${currentUser.name} · Grado ${currentUser.grade}`;
  updateTopStats();
  renderStudentRoutes();
  switchView("pathView");
}

async function loginTeacher(name, pin) {
  if (pin !== TEACHER_PIN) {
    showModal("🔒", "Clave incorrecta", "La clave docente por defecto para este prototipo es 1234.", null);
    return;
  }
  currentUser = { id: "teacher_main", name: name || "Docente", role: "teacher" };
  document.getElementById("topStats").classList.remove("hidden");
  document.getElementById("xpPill").classList.add("hidden");
  document.getElementById("livesPill").classList.add("hidden");
  document.getElementById("userRoleSubtitle").textContent = `Modo Docente · ${currentUser.name}`;
  await syncFromCloud();
  renderTeacherDashboard();
  switchView("teacherView");
}

function updateTopStats() {
  if (!currentUser || currentUser.role !== "student") return;
  document.getElementById("xpCount").textContent = currentUser.xp;
  document.getElementById("livesCount").textContent = currentUser.lives;
}

// =========================================================================
// 5. VISTA ESTUDIANTE: RUTAS + EXPLICACIÓN DE RUTA + LECCIÓN DE TEMA
// =========================================================================
function renderStudentRoutes() {
  document.getElementById("welcomeStudentName").textContent = `Hola, ${currentUser.name}`;
  document.getElementById("welcomeStudentMeta").textContent = `Grado ${currentUser.grade} · Lee la guía de cada ruta y resuelve los retos`;

  const container = document.getElementById("routesContainer");
  container.innerHTML = "";

  const visibleRoutes = db.routes.filter(
    (r) => r.grade === "Todos" || r.grade === currentUser.grade || r.isTeacherTask
  );

  visibleRoutes.forEach((route) => {
    const section = document.createElement("div");
    section.className = "route-section";

    section.innerHTML = `
      <div class="route-header-box">
        <div class="route-badge-row">
          <span class="route-badge">Grado ${route.grade}</span>
          ${route.isTeacherTask ? '<span class="route-badge teacher-task">📌 Tarea del Profesor</span>' : ''}
        </div>
        <h3>${route.title}</h3>
        <p class="route-intro-text"><strong>Enseñanza de la ruta:</strong> ${route.intro}</p>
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
          <span>${isCompleted ? "Tema completado" : isUnlocked ? "Paso 1: Ver explicación → Paso 2: Reto" : "Completa el tema anterior"}</span>
        </div>
      `;

      if (isUnlocked) {
        card.onclick = () => openTopicLesson(topic);
      }
      levelsList.appendChild(card);
    });

    container.appendChild(section);
  });
}

function openTopicLesson(topic) {
  activeTopic = topic;
  document.getElementById("lessonDbaBadge").textContent = topic.dba;
  document.getElementById("lessonTitle").textContent = topic.title;
  document.getElementById("lessonSubtitle").textContent = topic.lesson.subtitle;
  document.getElementById("lessonExplanation").textContent = topic.lesson.explanation;
  document.getElementById("lessonExample").textContent = topic.lesson.example;
  document.getElementById("lessonRule").textContent = topic.lesson.rule;
  switchView("lessonView");
}

function startChallengeSandbox() {
  if (currentUser.lives <= 0) {
    showModal("❤️", "Sin vidas disponibles", "Toca el corazón rojo arriba para recargar tus intentos.", null);
    return;
  }

  remainingAttempts = 3;
  currentParams = {};

  document.getElementById("challengeTitle").textContent = activeTopic.title;
  document.getElementById("challengeGoal").textContent = activeTopic.goal;
  document.getElementById("attemptsBadge").textContent = `Intentos: ${remainingAttempts}/3`;

  const legend = document.getElementById("canvasLegend");
  legend.style.display = activeTopic.type === "polynomial" ? "flex" : "none";

  const slidersContainer = document.getElementById("slidersContainer");
  slidersContainer.innerHTML = "";

  activeTopic.sliders.forEach((s) => {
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
      updateSandbox();
    });
  });

  switchView("challengeView");
  updateSandbox();
}

// =========================================================================
// 6. RENDERIZADO DE GRÁFICAS Y VERIFICACIÓN
// =========================================================================
const canvas = document.getElementById("mathCanvas");
const ctx = canvas.getContext("2d");

function updateSandbox() {
  if (activeTopic.type === "polynomial") {
    const { a, b, c } = currentParams;
    const signB = b >= 0 ? `+ ${b}` : `- ${Math.abs(b)}`;
    const signC = c >= 0 ? `+ ${c}` : `- ${Math.abs(c)}`;
    document.getElementById("liveFormula").textContent = `f(x) = ${a}x² ${signB}x ${signC}`;
    drawCartesianPolynomial();
  } else if (activeTopic.type === "geometry_triangle") {
    const { base, height } = currentParams;
    const area = (base * height) / 2;
    document.getElementById("liveFormula").textContent = `Área = (${base} × ${height}) / 2 = ${area} cm²`;
    drawDynamicTriangle(base, height);
  } else if (activeTopic.type === "geometry_rect") {
    const { base, height } = currentParams;
    const area = base * height;
    const perim = 2 * base + 2 * height;
    document.getElementById("liveFormula").textContent = `Área = ${area} cm²  |  Perímetro = ${perim} cm`;
    drawDynamicRectangle(base, height);
  }
}

function drawCartesianPolynomial() {
  const w = canvas.width, h = canvas.height, scale = 25, cx = w / 2, cy = h / 2;
  ctx.clearRect(0, 0, w, h);

  ctx.strokeStyle = "#1e293b";
  ctx.lineWidth = 1;
  for (let x = cx % scale; x < w; x += scale) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
  for (let y = cy % scale; y < h; y += scale) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }

  ctx.strokeStyle = "#64748b";
  ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(0, cy); ctx.lineTo(w, cy); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx, 0); ctx.lineTo(cx, h); ctx.stroke();

  const t = activeTopic.target;
  ctx.save();
  ctx.setLineDash([6, 5]);
  ctx.strokeStyle = "#10b981";
  ctx.lineWidth = 3;
  plotCurve(t.a, t.b, t.c, cx, cy, scale);
  ctx.restore();

  const { a, b, c } = currentParams;
  ctx.strokeStyle = "#3b82f6";
  ctx.lineWidth = 3;
  plotCurve(a, b, c, cx, cy, scale);

  if (activeTopic.id === "poly_03") {
    [-2, 2].forEach((rx) => {
      ctx.fillStyle = "#ef4444";
      ctx.beginPath();
      ctx.arc(cx + rx * scale, cy, 5, 0, Math.PI * 2);
      ctx.fill();
    });
  }
}

function plotCurve(a, b, c, cx, cy, scale) {
  ctx.beginPath();
  let first = true;
  for (let px = 0; px <= canvas.width; px += 2) {
    const x = (px - cx) / scale;
    const y = a * x * x + b * x + c;
    const py = cy - y * scale;
    if (first) { ctx.moveTo(px, py); first = false; } else { ctx.lineTo(px, py); }
  }
  ctx.stroke();
}

function drawDynamicTriangle(base, height) {
  const w = canvas.width, h = canvas.height, scale = 18;
  ctx.clearRect(0, 0, w, h);
  const basePx = base * scale, heightPx = height * scale;
  const startX = (w - basePx) / 2, baseY = h - 32, topX = w / 2, topY = baseY - heightPx;

  ctx.fillStyle = "rgba(59, 130, 246, 0.25)";
  ctx.strokeStyle = "#3b82f6";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(startX, baseY); ctx.lineTo(startX + basePx, baseY); ctx.lineTo(topX, topY);
  ctx.closePath(); ctx.fill(); ctx.stroke();

  ctx.save();
  ctx.setLineDash([5, 4]);
  ctx.strokeStyle = "#fbbf24";
  ctx.beginPath(); ctx.moveTo(topX, topY); ctx.lineTo(topX, baseY); ctx.stroke();
  ctx.restore();

  ctx.fillStyle = "#f8fafc";
  ctx.font = "bold 12px sans-serif";
  ctx.textAlign = "center";
  ctx.fillText(`b = ${base} cm`, w / 2, baseY + 18);
  ctx.fillStyle = "#fbbf24";
  ctx.fillText(`h = ${height} cm`, topX + 36, (topY + baseY) / 2);
}

function drawDynamicRectangle(base, height) {
  const w = canvas.width, h = canvas.height, scale = 17;
  ctx.clearRect(0, 0, w, h);
  const bw = base * scale, bh = height * scale;
  const x = (w - bw) / 2, y = (h - bh) / 2;

  ctx.fillStyle = "rgba(16, 185, 129, 0.22)";
  ctx.strokeStyle = "#10b981";
  ctx.lineWidth = 3;
  ctx.fillRect(x, y, bw, bh);
  ctx.strokeRect(x, y, bw, bh);

  ctx.fillStyle = "#f8fafc";
  ctx.font = "bold 12px sans-serif";
  ctx.textAlign = "center";
  ctx.fillText(`b = ${base} cm`, w / 2, y + bh + 18);
  ctx.fillStyle = "#fbbf24";
  ctx.fillText(`h = ${height} cm`, x + bw + 34, h / 2);
}

document.getElementById("verifyBtn").addEventListener("click", () => {
  let isCorrect = false;
  if (activeTopic.type === "polynomial") {
    const t = activeTopic.target;
    isCorrect = Math.abs(currentParams.a - t.a) < 0.01 &&
                Math.abs(currentParams.b - t.b) < 0.01 &&
                Math.abs(currentParams.c - t.c) < 0.01;
  } else if (activeTopic.type === "geometry_triangle") {
    const area = (currentParams.base * currentParams.height) / 2;
    isCorrect = Math.abs(area - activeTopic.targetArea) < 0.05;
  } else if (activeTopic.type === "geometry_rect") {
    const area = currentParams.base * currentParams.height;
    const perim = 2 * currentParams.base + 2 * currentParams.height;
    isCorrect = area === activeTopic.targetArea && perim === activeTopic.targetPerimeter;
  }

  if (isCorrect) {
    currentUser.completedIds = currentUser.completedIds || [];
    if (!currentUser.completedIds.includes(activeTopic.id)) {
      currentUser.completedIds.push(activeTopic.id);
      currentUser.xp += activeTopic.xp;
    }
    db.users[currentUser.id] = currentUser;
    saveDB();
    updateTopStats();
    showModal("🎉", `¡Tema Dominado! +${activeTopic.xp} XP`, activeTopic.successText, () => {
      renderStudentRoutes();
      switchView("pathView");
    });
  } else {
    remainingAttempts--;
    document.getElementById("attemptsBadge").textContent = `Intentos: ${remainingAttempts}/3`;
    if (remainingAttempts <= 0) {
      currentUser.lives = Math.max(0, currentUser.lives - 1);
      db.users[currentUser.id] = currentUser;
      saveDB();
      updateTopStats();
      showModal("💡", "Repasemos el concepto", activeTopic.hintLow, () => {
        renderStudentRoutes();
        switchView("pathView");
      });
    } else {
      showModal("🧭", "Pista Formativa", activeTopic.hintLow, null);
    }
  }
});

// =========================================================================
// 7. PANEL DOCENTE: AVANCE DE ESTUDIANTES Y ARMADOR DE RUTAS
// =========================================================================
function renderTeacherDashboard() {
  const students = Object.values(db.users).filter((u) => u.role === "student");
  const totalTopics = TOPIC_BANK.length;

  document.getElementById("kpiTotalStudents").textContent = students.length;
  document.getElementById("kpiTotalRoutes").textContent = db.routes.length;

  const avgPct = students.length === 0 ? 0 : Math.round(
    students.reduce((acc, s) => acc + ((s.completedIds || []).length / totalTopics) * 100, 0) / students.length
  );
  document.getElementById("kpiAvgProgress").textContent = `${avgPct}%`;

  const list = document.getElementById("studentsProgressList");
  list.innerHTML = "";

  students.forEach((st) => {
    const completed = st.completedIds || [];
    const pct = Math.min(100, Math.round((completed.length / totalTopics) * 100));
    const completedNames = completed.map((id) => {
      const t = TOPIC_BANK.find((item) => item.id === id);
      return t ? `<span class="mini-tag">✓ ${t.title}</span>` : "";
    }).join("");

    const card = document.createElement("div");
    card.className = "student-progress-card";
    card.innerHTML = `
      <div class="sp-top">
        <h4>${st.name} <small style="color:#94a3b8">(${st.grade})</small></h4>
        <span class="sp-xp">⚡ ${st.xp} XP · ${pct}%</span>
      </div>
      <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
      <div class="sp-tags">${completedNames || '<small style="color:#94a3b8">Aún no ha completado temas</small>'}</div>
    `;
    list.appendChild(card);
  });

  const selector = document.getElementById("topicSelectorList");
  selector.innerHTML = "";
  TOPIC_BANK.forEach((t) => {
    const row = document.createElement("label");
    row.className = "topic-check-item";
    row.innerHTML = `
      <input type="checkbox" value="${t.id}" />
      <div>
        <strong>${t.title}</strong><br/>
        <small style="color:#94a3b8">${t.dba} · Grado ${t.grade}</small>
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
        <h4>${r.title}</h4>
        ${r.isTeacherTask ? `<button class="delete-route-btn" data-id="${r.id}">Eliminar</button>` : '<span class="route-badge">Base</span>'}
      </div>
      <small style="color:#94a3b8">Grado: ${r.grade} · ${(r.topicIds || []).length} temas incluidos</small>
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

document.getElementById("saveNewRouteBtn").addEventListener("click", () => {
  const title = document.getElementById("newRouteTitle").value.trim();
  const grade = document.getElementById("newRouteGrade").value;
  const intro = document.getElementById("newRouteIntro").value.trim();
  const selectedIds = Array.from(document.querySelectorAll("#topicSelectorList input:checked")).map((c) => c.value);

  if (!title || !intro || selectedIds.length === 0) {
    showModal("⚠️", "Campos incompletos", "Escribe el título de la ruta, una explicación introductoria y marca al menos un tema.", null);
    return;
  }

  db.routes.push({
    id: "route_custom_" + Date.now(),
    title,
    grade,
    isTeacherTask: true,
    intro,
    topicIds: selectedIds
  });

  saveDB();
  document.getElementById("newRouteTitle").value = "";
  document.getElementById("newRouteIntro").value = "";
  renderTeacherDashboard();
  showModal("✅", "Ruta Publicada", "La nueva ruta con su explicación ya está sincronizada para los estudiantes.", null);
});

// =========================================================================
// 8. MODAL Y EVENTOS DE INTERFAZ
// =========================================================================
function showModal(icon, title, message, onConfirm, codeValue = null) {
  const modal = document.getElementById("feedbackModal");
  const codeArea = document.getElementById("modalCodeArea");
  document.getElementById("modalIcon").textContent = icon;
  document.getElementById("modalTitle").textContent = title;
  document.getElementById("modalMessage").textContent = message;

  if (codeValue !== null) {
    codeArea.classList.remove("hidden");
    codeArea.value = codeValue;
  } else {
    codeArea.classList.add("hidden");
  }

  modal.classList.remove("hidden");
  document.getElementById("modalActionBtn").onclick = () => {
    modal.classList.add("hidden");
    if (onConfirm) onConfirm(codeArea.value);
  };
}

document.getElementById("tabRoleStudent").onclick = () => {
  document.getElementById("tabRoleStudent").classList.add("active");
  document.getElementById("tabRoleTeacher").classList.remove("active");
  document.getElementById("studentLoginBox").classList.remove("hidden");
  document.getElementById("teacherLoginBox").classList.add("hidden");
};

document.getElementById("tabRoleTeacher").onclick = () => {
  document.getElementById("tabRoleTeacher").classList.add("active");
  document.getElementById("tabRoleStudent").classList.remove("active");
  document.getElementById("teacherLoginBox").classList.remove("hidden");
  document.getElementById("studentLoginBox").classList.add("hidden");
};

document.getElementById("studentLoginBtn").onclick = () => {
  loginStudent(
    document.getElementById("studentNameInput").value,
    document.getElementById("studentGradeInput").value
  );
};

document.getElementById("teacherLoginBtn").onclick = () => {
  loginTeacher(
    document.getElementById("teacherNameInput").value,
    document.getElementById("teacherPinInput").value
  );
};

document.getElementById("logoutBtn").onclick = () => {
  currentUser = null;
  document.getElementById("topStats").classList.add("hidden");
  document.getElementById("userRoleSubtitle").textContent = "Plataforma DBA · 6.º y 7.º";
  syncFromCloud().then(renderQuickProfiles);
  renderQuickProfiles();
  switchView("authView");
};

document.getElementById("lessonBackBtn").onclick = () => switchView("pathView");
document.getElementById("goToPracticeBtn").onclick = () => startChallengeSandbox();
document.getElementById("challengeBackBtn").onclick = () => { renderStudentRoutes(); switchView("pathView"); };
document.getElementById("reviewTheoryBtn").onclick = () => switchView("lessonView");

document.getElementById("livesPill").onclick = () => {
  if (currentUser && currentUser.role === "student") {
    currentUser.lives = 5;
    db.users[currentUser.id] = currentUser;
    saveDB();
    updateTopStats();
  }
};

document.getElementById("tabTeacherProgress").onclick = async () => {
  document.getElementById("tabTeacherProgress").classList.add("active");
  document.getElementById("tabTeacherBuilder").classList.remove("active");
  document.getElementById("teacherProgressPanel").classList.remove("hidden");
  document.getElementById("teacherBuilderPanel").classList.add("hidden");
  await syncFromCloud();
  renderTeacherDashboard();
};

document.getElementById("tabTeacherBuilder").onclick = () => {
  document.getElementById("tabTeacherBuilder").classList.add("active");
  document.getElementById("tabTeacherProgress").classList.remove("active");
  document.getElementById("teacherBuilderPanel").classList.remove("hidden");
  document.getElementById("teacherProgressPanel").classList.add("hidden");
};

document.getElementById("shareProgressBtn").onclick = () => {
  const code = btoa(unescape(encodeURIComponent(JSON.stringify(currentUser))));
  showModal("📤", "Tu Código de Avance", "Copia este código si deseas respaldar o enviar tu progreso manualmente:", null, code);
};

document.getElementById("importStudentCodeBtn").onclick = () => {
  showModal("📥", "Importar Avance de Estudiante", "Pega el código enviado por el estudiante y pulsa Continuar:", (rawCode) => {
    try {
      const imported = JSON.parse(decodeURIComponent(escape(atob(rawCode.trim()))));
      if (imported && imported.id && imported.role === "student") {
        db.users[imported.id] = imported;
        saveDB();
        renderTeacherDashboard();
      }
    } catch (e) {}
  }, "");
};

if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("sw.js").catch(() => {});
}
syncFromCloud().then(renderQuickProfiles);
renderQuickProfiles();