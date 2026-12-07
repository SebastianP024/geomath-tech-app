![Portada GeoMath Tech](./assets/banner.svg)

<p align="center">
  <img src="https://img.shields.io/badge/Versi%C3%B3n-6.0.0-10b981?style=for-the-badge" alt="Versión 6.0.0" />
  <img src="https://img.shields.io/badge/Est%C3%A1ndares-MEN%20DBA%20(6%C2%B0--11%C2%B0)-3b82f6?style=for-the-badge" alt="Estándares MEN DBA" />
  <img src="https://img.shields.io/badge/Arquitectura-PWA%20%2B%20Android%20APK%20%2B%20Python%2FFlet-6366f1?style=for-the-badge" alt="PWA, Android APK y Python Flet" />
  <img src="https://img.shields.io/badge/Nube-Firebase%20Realtime%20DB-f59e0b?style=for-the-badge" alt="Firebase Sync" />
</p>

<p align="center">
  <strong>🌐 Aplicación Web en Vivo:</strong> <a href="https://sebastianp024.github.io/geomath-tech-app/">https://sebastianp024.github.io/geomath-tech-app/</a><br/>
  <strong>Autor y Desarrollador:</strong> Jhojan Sebastian Pasachoa
</p>

---

## 📖 Descripción General

**GeoMath Tech** es una plataforma educativa multiplataforma (Progressive Web App, aplicación móvil Android `.apk` y edición nativa en **Python + Flet**) diseñada para transformar el aprendizaje de las matemáticas escolares mediante la **manipulación visual e interactiva de representaciones matemáticas en tiempo real**.

A diferencia de las plataformas basadas únicamente en cuestionarios estáticos de opción múltiple, GeoMath Tech coloca al estudiante frente a **laboratorios gráficos dinámicos** donde cada cambio en un parámetro numérico transforma simultáneamente una ecuación, una curva cartesiana, una balanza algebraica, una distribución estadística, una figura geométrica o una onda trigonométrica.

---

## 🧠 Fundamento Pedagógico y Didáctico

El diseño instruccional de **GeoMath Tech** se sustenta en cinco pilares de la didáctica de las matemáticas contemporánea:

### 1. Teoría de los Registros de Representación Semiótica (Raymond Duval)
Según Raymond Duval, la comprensión conceptual en matemáticas ocurre cuando el estudiante logra **coordinar y convertir espontáneamente un mismo objeto matemático entre al menos dos registros de representación distintos**, sin confundir el objeto con su representación. Cada módulo de la plataforma hace explícita la conversión semiótica trabajada:
* **Registro Algebraico / Simbólico:** Expresiones polinómicas $f(x) = ax^2 + bx + c$, ecuaciones lineales $ax + b = c$ y funciones sinusoidales $y = A \cdot \text{sen}(Bx + C)$.
* **Registro Gráfico Cartesiano:** Parábolas, rectas, raíces reales (cortes con el eje $X$) y oscilaciones periódicas.
* **Registro Figural y Métrico:** Triángulos (con alturas interiores y exteriores), cuadriláteros deformables, círculos y prismas 3D con invariantes de área, perímetro, volumen y relación pitagórica.
* **Registro Numérico, Tabular y Estocástico:** Barras fraccionarias con conversión automática a número mixto, recta numérica con distancia al cero, diagramas de barras con media/mediana/rango y simulaciones de frecuencia relativa.

### 2. Niveles de Van Hiele y Detección Geométrica en Vivo (Enfoque CPA)
Inspirado en el modelo **Concreto – Pictórico – Abstracto (CPA)** y los niveles de razonamiento geométrico de **Van Hiele (Visualización → Análisis → Deducción informal)**, los simuladores incorporan un **detector geométrico en tiempo real** que traduce en lenguaje natural lo que el estudiante construye:
* **Triángulos por lados $(a, b, c)$:** Identifica simultáneamente su doble clasificación (*Equilátero Acutángulo*, *Isósceles Obtusángulo*, *Escaleno Rectángulo*), calcula los tres ángulos internos verificando que $\angle A + \angle B + \angle C = 180^\circ$, traza la altura exterior cuando es obtusángulo y detecta visualmente cuando los lados no alcanzan a cerrar ($a + b \le c$).
* **Fracciones, Ángulos y Cuadriláteros:** Convierte fracciones impropias a números mixtos y detecta irreducibilidad; calcula complemento ($90^\circ - \alpha$) y suplemento ($180^\circ - \alpha$) en vivo; y distingue entre cuadrado, rectángulo y romboide mostrando la conservación del área.

### 3. Articulación Curricular con los Estándares del MEN (Colombia)
El catálogo curricular está estructurado para educación básica secundaria y media (**grados 6.° a 11.°**), articulando:
* **Cinco Pensamientos Matemáticos:** Variacional y Sistemas Algebraicos, Espacial y Sistemas Geométricos, Métrico y Sistemas de Medidas, Numérico y Sistemas Numéricos, y Aleatorio y Sistemas de Datos.
* **Derechos Básicos de Aprendizaje (DBA):** Cada ruta y módulo responde directamente a enunciados y evidencias de aprendizaje oficiales.
* **Estándares Básicos de Competencias (EBC) y Competencias Saber (ICFES):** Trazabilidad explícita entre *Interpretación y representación*, *Formulación y ejecución* y *Argumentación*.

### 4. Ciclo Didáctico en Dos Etapas y Lectura Editorial Interactiva
![Arquitectura Didáctica GeoMath Tech](./assets/pedagogy-architecture.svg)

1. **Etapa 1 · Conceptos previos y fundamentos visuales:** Micro-lecciones detalladas que construyen la intuición geométrica, el vocabulario técnico y las propiedades invariantes antes de introducir fórmulas. Cada explicación incluye **disparadores interactivos en el texto** (`↳ Ver este caso en la figura de abajo`) que ajustan automáticamente los deslizadores del simulador al caso descrito.
2. **Etapa 2 · Módulos de aplicación DBA y práctica sin penalización:** Se elimina cualquier sistema de "vidas" o castigo por error. El estudiante dispone de **intentos ilimitados** y cada ingreso genera **variantes numéricas únicas** (anti-copia) con diagnóstico formativo inteligente ante errores frecuentes (por ejemplo, olvidar dividir entre 2 el área del triángulo o confundir perímetro con área).
3. **Validación Argumentativa ("¿Por qué funcionó?"):** Micro-chequeos conceptuales previos y posteriores a la manipulación gráfica para garantizar comprensión estructural y evitar el ensayo y error mecánico.

### 5. Nivelación Transversal sin Estigma (`Fundamentos` — En desarrollo)
Biblioteca libre de **aritmética, álgebra elemental, geometría intuitiva y razonamiento proporcional** desligada de etiquetas de grado, pensada para que cualquier estudiante de secundaria o media pueda reforzar vacíos conceptuales sin sentir que retrocede de curso.

---

## 🚀 Ecosistema de Funcionalidades por Rol

### 🎒 Perfil Estudiante
* **Ruta en Dos Etapas por Grado (`6.°` a `11.°`):** Separa los *Conceptos previos y fundamentos visuales* (Etapa 1) de los *Módulos de aplicación DBA* (Etapa 2), con seguimiento individual de avance por ejercicio.
* **Calibración Diagnóstica Visual:** Evaluación inicial breve mediante micro-retos interactivos que sugiere la ruta óptima de inicio (se omite automáticamente cuando el docente asigna una tarea directa).
* **Modo "Laboratorio Abierto" y Calculadora Flotante:** Exploración libre sin metas ni impacto en XP, con presets rápidos, ajustes finos y calculadora integrada en pantalla.
* **Sistema Escalable de Insignias:** Medallas desbloqueables por dominio de rutas y hábitos de precisión (ej. *Primer Despegue*, *Precisión Quirúrgica*, *Científico Explorador*, *Maestro de Ruta*).
* **Modo Offline-First y Respaldo Portátil (`GMT-`):** Sincronización con Firebase Realtime Database y exportación/importación mediante códigos comprimidos `GMT-` para trabajar incluso sin conexión a internet.

### 👩‍🏫 Perfil Docente (Multiplataforma: Móvil y Escritorio)
* **Analítica en Tiempo Real y Escala Nacional (`1.0` a `5.0`):** Tabla panorámica con buscador, filtros por grado o grupo, detalle de aciertos/fallos por tema y DBA, última conexión y conversión automática a calificación colombiana.
* **Radar de Dificultades del Grupo:** Identifica automáticamente el módulo con mayor fricción (acumulación de intentos, pistas solicitadas y fallos en micro-chequeos) y el módulo mejor dominado.
* **Mapa de Progresión Curricular MEN (`6.°` a `11.°`):** Línea de tiempo interactiva con DBA, EBC, Evidencias de Aprendizaje y Competencias Saber, con botones para proyectar temas en el Laboratorio Abierto o asignar tramos completos como tarea.
* **Armador de Rutas Personalizadas:** Creación de talleres con trazabilidad de grado y DBA mediante códigos de enlace de clase (`CLS-XXX`).

### 🛠️ Perfil Creador / Administrador
* **Gestión Individual y por Lote:** Creación de cuentas con asignación explícita de rol (Estudiante / Profesor / Administrador) y enlace directo entre docentes y grupos.
* **Directorio de Mantenimiento:** Búsqueda, reasignación de grado/grupo, restablecimiento de contraseñas/PIN y limpieza de cuentas.

---

## 📚 Catálogo Curricular Implementado

### Estructura Detallada en Dos Etapas (Grado 6.° ampliado)
* **Etapa 1 · Conceptos previos y fundamentos visuales (6 micro-módulos):** Recta numérica, signos y distancia al cero · Anatomía de la fracción (propias, impropias, mixtas y simplificación) · El ángulo (abertura, complemento y suplemento) · Anatomía del triángulo y altura exterior · Laboratorio vivo de clasificación doble y suma de $180^\circ$ · Regla de cierre triangular ($a + b > c$).
* **Etapa 2 · Módulos de aplicación DBA (6 módulos):** Área del triángulo y rectángulo envolvente · Cuadrado, rectángulo y romboide · Circunferencia, círculo y $\pi$ · Volumen y área superficial de prismas 3D · Ecuaciones como balanzas en equilibrio · Estadística descriptiva (media, mediana y rango).

| Grado | Pensamiento MEN | Módulos Interactivos | Laboratorio Visual |
| :--- | :--- | :--- | :--- |
| **6.°** | Numérico, Espacial y Métrico | 6 Conceptos Previos + Triángulos, Cuadriláteros, Círculo, Prismas 3D, Balanzas y Estadística | Detector Vivo de Triángulos · Transportador · Fracciones · Sólidos 3D |
| **7.°** | Variacional, Espacial y Aleatorio | Plano Cartesiano, Transformaciones Rígidas, Escalas, Ecuaciones Lineales, Proporcionalidad y Estadística | Plano de Transformaciones · Balanza Algebraica · Diagrama Estadístico |
| **8.°** | Variacional y Aleatorio | Teorema de Pitágoras, Reducción de Términos Semejantes, Adición de Polinomios, Función Lineal y Probabilidad | Triángulo Pitagórico · Plano Cartesiano Polinómico · Ruleta Estocástica |
| **9.°** | Variacional, Espacial y Métrico | Sistemas 2×2, Semejanza, Concavidad y Vértice de la Parábola, Raíces y Ceros | Graficador Cuadrático · Intersección de Rectas · Triángulo Rectángulo |
| **10.°** | Espacial, Métrico y Variacional | Radianes, Círculo Unitario Conectado, Razones Trigonométricas, Radio/Superficie y Trayectoria Parabólica | Círculo Unitario + Onda Seno · Círculo Métrico · Modelación Física |
| **11.°** | Variacional y Cálculo | Límites y Tangentes, Laboratorio de Ondas (Amplitud/Frecuencia), Desfase Horizontal, Optimización e Integración | Osciloscopio Trigonométrico · Optimización Rectangular · Área bajo Curva |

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
| **`v4.0.0`** | 2 de diciembre de 2026 | Edición nativa en **Python/Flet** (`main.py`, `simulators.py`, `sync_cloud.py`) con renderizado vectorial en `flet.canvas`, calculadora flotante y respaldo portátil sin conexión (`GMT-`). |
| **`v5.0.0`** | 4 de diciembre de 2026 | Incorporación del **Detector Geométrico en Vivo** (doble clasificación de triángulos, verificación de desigualdad triangular, alturas exteriores en obtusángulos, complemento/suplemento de ángulos y números mixtos) y diagnóstico inteligente de errores. |
| **`v6.0.0`** | 5 de diciembre de 2026 | Lectura editorial continua con disparadores interactivos hacia el simulador (`↳ Ver este caso en la figura`), estructura en **dos etapas** en Grado 6.° (6 conceptos previos + 6 módulos DBA) y sección **Fundamentos** (en desarrollo). |

---

## 🛠️ Arquitectura Técnica

* **Frontend Web PWA:** HTML5 Semántico, CSS3 Responsive (Mobile-First + Vista Escritorio Expandida para Docentes), JavaScript Vanilla ES6+ y motores gráficos nativos en **HTML5 Canvas 2D**, `manifest.json` y `sw.js`.
* **Edición Nativa Python / Flet:** `main.py`, `simulators.py` (`flet.canvas`), `theme.py`, `pedagogy_dba.py`, `sync_cloud.py` y módulos curriculares independientes en `courses/` (`grado_6.py` a `grado_11.py`).
* **Backend en la Nube:** **Firebase Realtime Database** mediante API REST (`JSON`) con aislamiento de escritura por usuario y cola de sincronización offline.

---

## 📄 Autoría y Créditos

Desarrollado por **Jhojan Sebastian Pasachoa**.  
Repositorio oficial: [github.com/SebastianP024/geomath-tech-app](https://github.com/SebastianP024/geomath-tech-app)