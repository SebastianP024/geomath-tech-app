![Portada GeoMath Tech](./assets/banner.svg)

<p align="center">
  <img src="https://img.shields.io/badge/Versi%C3%B3n-3.0.0-10b981?style=for-the-badge" alt="Versión 3.0.0" />
  <img src="https://img.shields.io/badge/Est%C3%A1ndares-MEN%20DBA%20(6%C2%B0--11%C2%B0)-3b82f6?style=for-the-badge" alt="Estándares MEN DBA" />
  <img src="https://img.shields.io/badge/Arquitectura-PWA%20%2B%20Android%20APK-6366f1?style=for-the-badge" alt="PWA y Android APK" />
  <img src="https://img.shields.io/badge/Nube-Firebase%20Realtime%20DB-f59e0b?style=for-the-badge" alt="Firebase Sync" />
</p>

<p align="center">
  <strong>🌐 Aplicación Web en Vivo:</strong> <a href="https://sebastianp024.github.io/geomath-tech-app/">https://sebastianp024.github.io/geomath-tech-app/</a><br/>
  <strong>Autor y Desarrollador:</strong> Jhojan Sebastian Pasachoa
</p>

---

## 📖 Descripción General

**GeoMath Tech** es una plataforma educativa multiplataforma (Progressive Web App y aplicación móvil Android `.apk`) diseñada para transformar el aprendizaje de las matemáticas escolares mediante la **manipulación visual e interactiva de representaciones matemáticas en tiempo real**.

A diferencia de las plataformas basadas únicamente en cuestionarios estáticos de opción múltiple, GeoMath Tech coloca al estudiante frente a **laboratorios gráficos dinámicos** donde cada cambio en un parámetro numérico transforma simultáneamente una ecuación, una curva cartesiana, una balanza algebraica, una distribución estadística, una figura geométrica o una onda trigonométrica.

---

## 🧠 Fundamento Pedagógico y Didáctico

El diseño instruccional de **GeoMath Tech** se sustenta en cuatro pilares de la didáctica de las matemáticas contemporánea:

### 1. Teoría de los Registros de Representación Semiótica (Raymond Duval)
Según Raymond Duval, la comprensión conceptual en matemáticas ocurre cuando el estudiante logra **coordinar y convertir espontáneamente un mismo objeto matemático entre al menos dos registros de representación distintos**, sin confundir el objeto con su representación. Cada módulo de la plataforma hace explícita la conversión semiótica trabajada:
* **Registro Algebraico / Simbólico:** Expresiones polinómicas $f(x) = ax^2 + bx + c$, ecuaciones lineales $ax + b = c$ y funciones sinusoidales $y = A \cdot \text{sen}(Bx + C)$.
* **Registro Gráfico Cartesiano:** Parábolas, rectas, raíces reales (cortes con el eje $X$) y oscilaciones periódicas.
* **Registro Figural y Métrico:** Triángulos, rectángulos, círculos y triángulos rectángulos con invariantes de área, perímetro y relación pitagórica.
* **Registro Numérico, Tabular y Estocástico:** Cuadrículas centesimales de proporcionalidad, diagramas de barras con desplazamiento de media/mediana y simulaciones de frecuencia relativa.

### 2. Articulación Curricular con los Estándares del MEN (Colombia)
El catálogo curricular está estructurado para educación básica secundaria y media (**grados 6.° a 11.°**), articulando:
* **Cinco Pensamientos Matemáticos:** Variacional y Sistemas Algebraicos, Espacial y Sistemas Geométricos, Métrico y Sistemas de Medidas, Numérico y Sistemas Numéricos, y Aleatorio y Sistemas de Datos.
* **Derechos Básicos de Aprendizaje (DBA):** Cada ruta y módulo responde directamente a enunciados y evidencias de aprendizaje oficiales.
* **Estándares Básicos de Competencias (EBC) y Competencias Saber (ICFES):** Trazabilidad explícita entre *Interpretación y representación*, *Formulación y ejecución* y *Argumentación*.

### 3. Ciclo Didáctico de Tres Fases y Andamiaje Inteligente
![Arquitectura Didáctica GeoMath Tech](./assets/pedagogy-architecture.svg)

1. **Anclaje Conceptual Previo:** Antes de manipular el simulador, el estudiante revisa una guía estructurada con el fundamento matemático, un ejemplo resuelto y la ficha semiótica del tema.
2. **Experimentación sin Penalización y Generación Dinámica:** Se elimina cualquier sistema de "vidas" o castigo por error. El estudiante dispone de **intentos ilimitados** y cada ingreso genera **variantes numéricas únicas** (anti-copia) dentro de los rangos curriculares. Si comete 2 errores consecutivos, el sistema compara sus deslizadores actuales contra la meta y despliega una **pista contextual inteligente**.
3. **Validación Argumentativa ("¿Por qué funcionó?"):** Al resolver correctamente el laboratorio gráfico, se activa un micro-chequeo conceptual adaptado al caso resuelto para garantizar comprensión estructural y evitar el ensayo y error mecánico.

---

## 🚀 Ecosistema de Funcionalidades por Rol

### 🎒 Perfil Estudiante
* **Filtrado Curricular por Grado (`6.°` a `11.°`):** Visualiza exclusivamente las rutas, diagnósticos y simuladores correspondientes a su curso.
* **Calibración Diagnóstica Visual:** Evaluación inicial breve mediante micro-retos interactivos que sugiere la ruta óptima de inicio (se omite automáticamente cuando el docente asigna una tarea directa).
* **Modo "Laboratorio Abierto":** Espacio de exploración libre sin metas ni impacto en XP, ideal para comprobar ejercicios propios con controles de cuadrícula y etiquetas.
* **Sistema Escalable de Insignias:** Medallas desbloqueables por dominio de rutas y hábitos de precisión (ej. *Primer Despegue*, *Precisión Quirúrgica*, *Científico Explorador*, *Maestro de Ruta*).
* **Retroalimentación Sensorial y Modo Offline PWA:** Pulsos hápticos en puntos notables, efectos sonoros opcionales y semáforo de sincronización con Firebase Realtime Database.

### 👩‍🏫 Perfil Docente (Multiplataforma: Móvil y Escritorio)
* **Analítica en Tiempo Real y Escala Nacional (`1.0` a `5.0`):** Tabla panorámica con buscador, filtros por grupo o tarea asignada, detalle de insignias, última conexión y conversión automática a calificación colombiana.
* **Radar de Dificultades del Grupo:** Identifica automáticamente el módulo con mayor fricción (acumulación de intentos, pistas solicitadas y fallos en micro-chequeos) y el módulo mejor dominado.
* **Mapa de Progresión Curricular MEN (`6.°` a `11.°`):** Línea de tiempo interactiva con DBA, EBC, Evidencias de Aprendizaje y Competencias Saber, con botones para proyectar temas en el Laboratorio Abierto o asignar tramos completos como tarea.
* **Armador de Rutas Personalizadas:** Creación de talleres con trazabilidad de grado y DBA.

### 🛠️ Perfil Creador / Administrador
* **Gestión Individual y por Lote:** Creación de cuentas con asignación explícita de rol (Estudiante / Docente) y generación masiva de usuarios para salones completos en segundos.
* **Directorio de Mantenimiento:** Búsqueda, reasignación de grado/grupo, restablecimiento de contraseñas y limpieza de cuentas.

---

## 📚 Catálogo Curricular Implementado (18 Módulos · 11 Simuladores)

| Grado | Pensamiento MEN | Módulos Interactivos | Laboratorio Visual |
| :--- | :--- | :--- | :--- |
| **6.°** | Numérico, Espacial y Métrico | Proporcionalidad y Porcentajes · Área del Triángulo · Perímetro vs. Área en Rectángulos | Cuadrícula 10×10 · Geometría Dinámica |
| **7.°** | Variacional y Aleatorio | Equilibrio en Ecuaciones Lineales · Pendiente e Intercepto · Media, Mediana y Valores Atípicos | Balanza Algebraica · Plano Cartesiano · Diagrama Estadístico |
| **8.°** | Variacional y Aleatorio | Reducción de Términos Semejantes · Adición de Polinomios · Probabilidad Experimental vs. Teórica | Plano Cartesiano Polinómico · Ruleta Estocástica (Ley de Grandes Números) |
| **9.°** | Variacional, Espacial y Métrico | Concavidad y Vértice de la Parábola · Raíces y Ceros · Relación Pitagórica | Graficador Cuadrático · Triángulo Rectángulo Dinámico |
| **10.°** | Espacial, Métrico y Variacional | Círculo Unitario Conectado · Radio y Superficie Circular · Trayectoria Parabólica | Círculo Unitario + Onda Seno · Círculo Métrico · Modelación Física |
| **11.°** | Variacional y Cálculo | Laboratorio de Ondas (Amplitud/Frecuencia) · Desfase Horizontal · Optimización con Restricción | Osciloscopio Trigonométrico · Optimización Rectangular |

---

## 📸 Galería Visual de la Plataforma

> **Nota para capturas reales:** Puedes guardar capturas de pantalla de tu celular o navegador dentro de la carpeta `assets/screenshots/` con los nombres indicados en la tabla para mostrar la interfaz real junto a los diagramas vectoriales.

| Vista Móvil · Laboratorio Cartesiano | Panel Docente · Radar y Escala 1.0–5.0 | Mapa Curricular MEN (6.° a 11.°) |
| :---: | :---: | :---: |
| *Captura pendiente (`assets/screenshots/lab-movil.png`)* | *Captura pendiente (`assets/screenshots/panel-docente.png`)* | *Captura pendiente (`assets/screenshots/mapa-men.png`)* |

---

## 📅 Evolución Cronológica del Proyecto (2026)

El historial detallado de cada actualización se encuentra documentado en el archivo **[CHANGELOG.md](./CHANGELOG.md)**:

| Versión | Fecha (2026) | Hitos Principales |
| :--- | :--- | :--- |
| **`v1.0.0`** | 18 de febrero de 2026 | Arquitectura base PWA (`HTML/CSS/JS`), soporte offline y primeros simuladores de polinomios y geometría plana. |
| **`v1.5.0`** | 14 de mayo de 2026 | Integración de Firebase Realtime Database por nodo de usuario y vista inicial de seguimiento docente. |
| **`v2.0.0`** | 22 de agosto de 2026 | Diseño instruccional en dos fases (Teoría + Simulador), inicio de sesión profesional y armador de rutas docentes. |
| **`v2.5.0`** | 19 de octubre de 2026 | Ficha semiótica de Raymond Duval, balanza de ecuaciones, cuadrícula porcentual, círculo, Pitágoras y retroalimentación sonora/háptica. |
| **`v3.0.0`** | 1 de diciembre de 2026 | Catálogo completo `6.°–11.°` (18 módulos), eliminación de vidas, calibración diagnóstica, Laboratorio Abierto, variantes anti-copia, micro-chequeos, Radar de Dificultades, Mapa Curricular MEN y Panel de Administración del Creador. |

---

## 🛠️ Arquitectura Técnica

* **Frontend:** HTML5 Semántico, CSS3 Responsive (Mobile-First + Vista Escritorio Expandida para Docentes), JavaScript Vanilla ES6+ y motores gráficos nativos en **HTML5 Canvas 2D**.
* **Progressive Web App (PWA):** `manifest.json` y `sw.js` con caché local inteligente, cola de sincronización offline y compatibilidad con empaquetado Android (`.apk`).
* **Backend en la Nube:** **Firebase Realtime Database** mediante API REST (`JSON`) con aislamiento de escritura por usuario.

---

## 📄 Autoría y Créditos

Desarrollado por **Jhojan Sebastian Pasachoa**.  
Repositorio oficial: [github.com/SebastianP024/geomath-tech-app](https://github.com/SebastianP024/geomath-tech-app)