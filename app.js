// Base Curricular (DBA MEN Colombia 6.º y 7.º) y Micro-Retos Interactivos
const CHALLENGES = [
  {
    id: "poly_01",
    dba: "DBA-7-08 · Polinomios",
    title: "1. Concepto y Grado del Polinomio",
    goal: "Ajusta los coeficientes 'a' y 'c' para que tu parábola coincida exactamente con la curva objetivo verde.",
    type: "polynomial",
    xp: 50,
    sliders: [
      { id: "a", label: "Coeficiente cuadrático (a)", min: -2, max: 3, step: 0.5, initial: 2 },
      { id: "b", label: "Coeficiente lineal (b)", min: -4, max: 4, step: 1, initial: 0 },
      { id: "c", label: "Término independiente (c)", min: -4, max: 4, step: 1, initial: 1 }
    ],
    target: { a: 1, b: 0, c: -2 },
    hintLow: "Observa la apertura (a) y el corte con el eje Y (c). La curva objetivo corta el eje Y en -2.",
    successText: "¡Excelente! Comprendiste cómo el coeficiente 'a' controla la apertura de la curva y 'c' la desplaza verticalmente."
  },
  {
    id: "poly_02",
    dba: "DBA-7-08 · Polinomios",
    title: "2. Regla de Signos y Términos Semejantes",
    goal: "Simplifica mentalmente (3x - 5x) + (4 - 1) y ajusta 'b' y 'c' para graficar el polinomio resultante.",
    type: "polynomial",
    xp: 60,
    sliders: [
      { id: "a", label: "Término cuadrático (a)", min: -2, max: 2, step: 1, initial: 1 },
      { id: "b", label: "Término lineal (b)", min: -5, max: 5, step: 1, initial: 2 },
      { id: "c", label: "Término independiente (c)", min: -5, max: 5, step: 1, initial: 0 }
    ],
    target: { a: 0, b: -2, c: 3 },
    hintLow: "Agrupa términos semejantes: 3x - 5x = -2x (una recta decreciente, por lo que a = 0 y b = -2).",
    successText: "¡Muy bien! Al reducir términos semejantes obtuviste f(x) = -2x + 3, una función lineal con pendiente negativa."
  },
  {
    id: "poly_03",
    dba: "DBA-7-09 · Raíces f(x)=0",
    title: "3. Raíces y Cortes con el Eje X",
    goal: "Encuentra los valores para que la parábola corte el eje X exactamente en x = -2 y x = 2 (puntos rojos).",
    type: "polynomial",
    xp: 75,
    sliders: [
      { id: "a", label: "Coeficiente (a)", min: -2, max: 2, step: 0.5, initial: 0.5 },
      { id: "b", label: "Coeficiente (b)", min: -3, max: 3, step: 1, initial: 1 },
      { id: "c", label: "Término independiente (c)", min: -5, max: 2, step: 1, initial: -1 }
    ],
    target: { a: 1, b: 0, c: -4 },
    hintLow: "Para que f(x) = 0 en x = 2 y x = -2, evalúa f(2) = a(2)² + c = 0. Prueba con a = 1 y c = -4.",
    successText: "¡Logrado! Las raíces de f(x) = x² - 4 son x = -2 y x = 2, los puntos donde f(x) = 0."
  },
  {
    id: "geo_01",
    dba: "DBA-6-04 · Geometría",
    title: "4. Área Dinámica del Triángulo",
    goal: "Manipula la base (b) y la altura (h) hasta construir un triángulo con un área exacta de 15 cm².",
    type: "geometry",
    xp: 50,
    sliders: [
      { id: "base", label: "Base (b) en cm", min: 2, max: 10, step: 1, initial: 4 },
      { id: "height", label: "Altura (h) en cm", min: 2, max: 10, step: 1, initial: 3 }
    ],
    targetArea: 15,
    hintLow: "Recuerda que Área = (b × h) / 2. Para que el área sea 15 cm², el producto b × h debe ser 30.",
    successText: "¡Correcto! Multiplicaste base por altura (30 cm²) y dividiste entre 2 para obtener exactamente 15 cm²."
  }
];

// Estado Persistente en LocalStorage
let state = JSON.parse(localStorage.getItem("geomath_web_state")) || {
  xp: 0,
  lives: 5,
  completedIds: []
};

let activeChallenge = null;
let currentParams = {};
let remainingAttempts = 3;

// Referencias DOM
const pathView = document.getElementById("pathView");
const challengeView = document.getElementById("challengeView");
const levelsList = document.getElementById("levelsList");
const canvas = document.getElementById("mathCanvas");
const ctx = canvas.getContext("2d");

function saveState() {
  localStorage.setItem("geomath_web_state", JSON.stringify(state));
  document.getElementById("xpCount").textContent = state.xp;
  document.getElementById("livesCount").textContent = state.lives;
}

function renderLearningPath() {
  levelsList.innerHTML = "";
  CHALLENGES.forEach((ch, index) => {
    const isCompleted = state.completedIds.includes(ch.id);
    const isUnlocked = index === 0 || state.completedIds.includes(CHALLENGES[index - 1].id);

    const card = document.createElement("div");
    card.className = `level-card ${isCompleted ? "completed" : isUnlocked ? "unlocked" : "locked"}`;
    card.innerHTML = `
      <div class="node-circle">${isCompleted ? "✓" : index + 1}</div>
      <div class="level-info">
        <div class="level-meta">${ch.dba} · +${ch.xp} XP</div>
        <h4>${ch.title}</h4>
        <span>${isCompleted ? "Completado" : isUnlocked ? "Toca para iniciar micro-reto" : "Bloqueado"}</span>
      </div>
    `;

    if (isUnlocked) {
      card.addEventListener("click", () => startChallenge(ch));
    }
    levelsList.appendChild(card);
  });
}

function startChallenge(challenge) {
  if (state.lives <= 0) {
    showModal("❤️", "Sin vidas disponibles", "Toca el contador de corazones arriba para recargar tus intentos.", false);
    return;
  }

  activeChallenge = challenge;
  remainingAttempts = 3;
  currentParams = {};

  document.getElementById("challengeDbaBadge").textContent = challenge.dba;
  document.getElementById("challengeTitle").textContent = challenge.title;
  document.getElementById("challengeGoal").textContent = challenge.goal;
  document.getElementById("attemptsBadge").textContent = `Intentos: ${remainingAttempts}/3`;

  const legend = document.getElementById("canvasLegend");
  legend.style.display = challenge.type === "polynomial" ? "flex" : "none";

  const slidersContainer = document.getElementById("slidersContainer");
  slidersContainer.innerHTML = "";

  challenge.sliders.forEach((s) => {
    currentParams[s.id] = s.initial;
    const item = document.createElement("div");
    item.className = "slider-item";
    item.innerHTML = `
      <div class="slider-header">
        <span>${s.label}</span>
        <span class="slider-val" id="val_${s.id}">${s.initial}</span>
      </div>
      <input type="range" id="input_${s.id}" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.initial}" />
    `;
    slidersContainer.appendChild(item);

    const inputEl = item.querySelector("input");
    inputEl.addEventListener("input", (e) => {
      const val = parseFloat(e.target.value);
      currentParams[s.id] = val;
      document.getElementById(`val_${s.id}`).textContent = val;
      updateSandbox();
    });
  });

  pathView.classList.remove("active");
  challengeView.classList.add("active");
  updateSandbox();
}

function updateSandbox() {
  if (activeChallenge.type === "polynomial") {
    const { a, b, c } = currentParams;
    const signB = b >= 0 ? `+ ${b}` : `- ${Math.abs(b)}`;
    const signC = c >= 0 ? `+ ${c}` : `- ${Math.abs(c)}`;
    document.getElementById("liveFormula").textContent = `f(x) = ${a}x² ${signB}x ${signC}`;
    drawCartesianPolynomial();
  } else {
    const { base, height } = currentParams;
    const area = (base * height) / 2;
    document.getElementById("liveFormula").textContent = `A = (${base} × ${height}) / 2 = ${area} cm²`;
    drawDynamicTriangle(base, height, area);
  }
}

function drawCartesianPolynomial() {
  const w = canvas.width;
  const h = canvas.height;
  const scale = 26; // píxeles por unidad
  const cx = w / 2;
  const cy = h / 2;

  ctx.clearRect(0, 0, w, h);

  // Cuadrícula
  ctx.strokeStyle = "#1e293b";
  ctx.lineWidth = 1;
  for (let x = cx % scale; x < w; x += scale) {
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke();
  }
  for (let y = cy % scale; y < h; y += scale) {
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke();
  }

  // Ejes X y Y
  ctx.strokeStyle = "#64748b";
  ctx.lineWidth = 1.5;
  ctx.beginPath(); ctx.moveTo(0, cy); ctx.lineTo(w, cy); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(cx, 0); ctx.lineTo(cx, h); ctx.stroke();

  // Curva Objetivo (Verde discontinua)
  const t = activeChallenge.target;
  ctx.save();
  ctx.setLineDash([6, 5]);
  ctx.strokeStyle = "#10b981";
  ctx.lineWidth = 3;
  plotCurve(t.a, t.b, t.c, cx, cy, scale);
  ctx.restore();

  // Curva del Estudiante (Azul sólida)
  const { a, b, c } = currentParams;
  ctx.strokeStyle = "#3b82f6";
  ctx.lineWidth = 3;
  plotCurve(a, b, c, cx, cy, scale);

  // Marcar cortes con el eje X en el reto de raíces
  if (activeChallenge.id === "poly_03") {
    [-2, 2].forEach((rootX) => {
      ctx.fillStyle = "#ef4444";
      ctx.beginPath();
      ctx.arc(cx + rootX * scale, cy, 5, 0, Math.PI * 2);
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
    if (first) {
      ctx.moveTo(px, py);
      first = false;
    } else {
      ctx.lineTo(px, py);
    }
  }
  ctx.stroke();
}

function drawDynamicTriangle(base, height, area) {
  const w = canvas.width;
  const h = canvas.height;
  const scale = 20;

  ctx.clearRect(0, 0, w, h);

  const basePx = base * scale;
  const heightPx = height * scale;
  const startX = (w - basePx) / 2;
  const baseY = h - 35;
  const topX = w / 2;
  const topY = baseY - heightPx;

  // Triángulo relleno
  ctx.fillStyle = "rgba(59, 130, 246, 0.25)";
  ctx.strokeStyle = "#3b82f6";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(startX, baseY);
  ctx.lineTo(startX + basePx, baseY);
  ctx.lineTo(topX, topY);
  ctx.closePath();
  ctx.fill();
  ctx.stroke();

  // Línea punteada de altura
  ctx.save();
  ctx.setLineDash([5, 4]);
  ctx.strokeStyle = "#fbbf24";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(topX, topY);
  ctx.lineTo(topX, baseY);
  ctx.stroke();
  ctx.restore();

  // Etiquetas de medida
  ctx.fillStyle = "#f8fafc";
  ctx.font = "bold 13px sans-serif";
  ctx.textAlign = "center";
  ctx.fillText(`b = ${base} cm`, w / 2, baseY + 20);
  ctx.fillStyle = "#fbbf24";
  ctx.fillText(`h = ${height} cm`, topX + 38, (topY + baseY) / 2);
}

// Verificación de Respuesta
document.getElementById("verifyBtn").addEventListener("click", () => {
  let isCorrect = false;

  if (activeChallenge.type === "polynomial") {
    const t = activeChallenge.target;
    isCorrect =
      Math.abs(currentParams.a - t.a) < 0.01 &&
      Math.abs(currentParams.b - t.b) < 0.01 &&
      Math.abs(currentParams.c - t.c) < 0.01;
  } else {
    const area = (currentParams.base * currentParams.height) / 2;
    isCorrect = Math.abs(area - activeChallenge.targetArea) < 0.05;
  }

  if (isCorrect) {
    if (!state.completedIds.includes(activeChallenge.id)) {
      state.completedIds.push(activeChallenge.id);
      state.xp += activeChallenge.xp;
    }
    saveState();
    showModal("🎉", `¡Reto Superado! +${activeChallenge.xp} XP`, activeChallenge.successText, true);
  } else {
    remainingAttempts--;
    document.getElementById("attemptsBadge").textContent = `Intentos: ${remainingAttempts}/3`;

    if (remainingAttempts <= 0) {
      state.lives = Math.max(0, state.lives - 1);
      saveState();
      showModal("💡", "Sin intentos en este reto", activeChallenge.hintLow, true);
    } else {
      showModal("🧭", "¡Casi lo tienes! Pista pedagógica", activeChallenge.hintLow, false);
    }
  }
});

function showModal(icon, title, message, returnToPath) {
  const modal = document.getElementById("feedbackModal");
  document.getElementById("modalIcon").textContent = icon;
  document.getElementById("modalTitle").textContent = title;
  document.getElementById("modalMessage").textContent = message;
  modal.classList.remove("hidden");

  const btn = document.getElementById("modalActionBtn");
  btn.onclick = () => {
    modal.classList.add("hidden");
    if (returnToPath) {
      challengeView.classList.remove("active");
      pathView.classList.add("active");
      renderLearningPath();
    }
  };
}

document.getElementById("backBtn").addEventListener("click", () => {
  challengeView.classList.remove("active");
  pathView.classList.add("active");
  renderLearningPath();
});

document.getElementById("refillBtn").addEventListener("click", () => {
  state.lives = 5;
  saveState();
});

// Registrar Service Worker para PWA / APK
if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register("sw.js").catch(() => {});
}

// Inicializar App
saveState();
renderLearningPath();