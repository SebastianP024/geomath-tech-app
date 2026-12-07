<p align="center">
  <img src="./assets/logo.png" alt="Logo GeoMath Tech" width="150" />
</p>

<h1 align="center">GeoMath Tech · v6.0</h1>

<p align="center">
  <strong>Plataforma Interactiva de Matemáticas y Geometría (6.° a 11.°)</strong><br/>
  Autor y Desarrollador: <strong>Jhojan Sebastian Pasachoa</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Versi%C3%B3n-6.0.0-10b981?style=for-the-badge" alt="Versión 6.0.0" />
  <img src="https://img.shields.io/badge/Est%C3%A1ndares-MEN_DBA_(6%C2%B0--11%C2%B0)-3b82f6?style=for-the-badge" alt="Estándares MEN DBA" />
  <img src="https://img.shields.io/badge/Arquitectura-Python_%2B_Flet-6366f1?style=for-the-badge" alt="Python y Flet" />
  <img src="https://img.shields.io/badge/Nube-Firebase_Realtime_DB-f59e0b?style=for-the-badge" alt="Firebase Sync" />
</p>

<p align="center">
  <strong>📦 Repositorio Oficial:</strong> <a href="https://github.com/SebastianP024/geomath-tech-app">https://github.com/SebastianP024/geomath-tech-app</a>
</p>

---

## 📖 Descripción General

**GeoMath Tech** es una plataforma educativa multiplataforma desarrollada en **Python + Flet** (escritorio y móvil) diseñada para transformar el aprendizaje de las matemáticas escolares mediante la **manipulación visual e interactiva de representaciones matemáticas en tiempo real**.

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
* **Calibración Diagnóstica Visual:** Evaluación inicial breve mediante micro-retos interactivos que sugiere la ruta óptima de inicio.
* **Modo "Laboratorio Abierto" y Calculadora Flotante:** Exploración libre con presets rápidos, ajustes finos y calculadora integrada en pantalla.
* **Modo Offline-First y Respaldo Portátil (`GMT-`):** Sincronización con Firebase Realtime Database y exportación/importación mediante códigos comprimidos `GMT-` para trabajar incluso sin conexión a internet.

### 👩‍🏫 Perfil Docente
* **Analítica en Tiempo Real:** Seguimiento individual y grupal por grado, tema y DBA, con detalle de aciertos, fallos y temas por reforzar.
* **Enlace Directo por Código de Clase (`CLS-XXX`):** Vinculación inmediata de los estudiantes a su docente correspondiente.
* **Modelo Pedagógico y Matriz DBA:** Consulta integrada de los referentes oficiales del MEN dentro de la aplicación.

### 🛠️ Perfil Administrador
* **Gestión de Cuentas y Roles:** Creación y mantenimiento de perfiles de *Estudiante*, *Profesor* y *Administrador* con asignación de grado, clase y PIN de seguridad.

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

## 📅 Evolución Cronológica del Proyecto (2026)

| Versión | Fecha (2026) | Hitos Principales |
| :--- | :--- | :--- |
| **`v1.0.0`** | 18 de febrero de 2026 | Arquitectura base PWA (`HTML/CSS/JS`), soporte offline y primeros simuladores de polinomios y geometría plana. |
| **`v1.5.0`** | 14 de mayo de 2026 | Integración de Firebase Realtime Database por nodo de usuario y vista inicial de seguimiento docente. |
| **`v2.0.0`** | 22 de agosto de 2026 | Diseño instruccional en dos fases (Teoría + Simulador), inicio de sesión profesional y armador de rutas docentes. |
| **`v2.5.0`** | 19 de octubre de 2026 | Ficha semiótica de Raymond Duval, balanza de ecuaciones, cuadrícula porcentual, círculo, Pitágoras y retroalimentación sonora/háptica. |
| **`v3.0.0`** | 1 de diciembre de 2026 | Catálogo completo `6.°–11.°`, eliminación de vidas, calibración diagnóstica, variantes anti-copia, Radar de Dificultades y Mapa Curricular MEN. |
| **`v4.0.0`** | 2 de diciembre de 2026 | Edición nativa en **Python/Flet** (`main.py`, `simulators.py`, `sync_cloud.py`) con renderizado vectorial en `flet.canvas`, calculadora flotante y respaldo portátil sin conexión (`GMT-`). |
| **`v5.0.0`** | 4 de diciembre de 2026 | Incorporación del **Detector Geométrico en Vivo** (doble clasificación de triángulos, verificación de desigualdad triangular, alturas exteriores en obtusángulos, complemento/suplemento de ángulos y números mixtos) y diagnóstico inteligente de errores. |
| **`v6.0.0`** | 5 de diciembre de 2026 | Lectura editorial continua con disparadores interactivos hacia el simulador (`↳ Ver este caso en la figura`), estructura en **dos etapas** en Grado 6.° (6 conceptos previos + 6 módulos DBA) y sección **Fundamentos** (en desarrollo). |

---

## 🛠️ Arquitectura Técnica

* **Interfaz y Motor Gráfico:** Python 3.11+ y **Flet (`flet.canvas`)** con diseño adaptativo móvil/escritorio (`main.py`, `simulators.py`, `theme.py`).
* **Currículo y Pedagogía:** Módulos independientes por grado en `courses/` (`__init__.py`, `grado_6.py` a `grado_11.py`) y matriz curricular oficial en `pedagogy_dba.py`.
* **Persistencia y Nube:** **Firebase Realtime Database** mediante API REST (`sync_cloud.py`) con caché local JSON y respaldo offline `GMT-`.

---

## 📄 Autoría y Créditos

Desarrollado por **Jhojan Sebastian Pasachoa**.  
Repositorio oficial: [github.com/SebastianP024/geomath-tech-app](https://github.com/SebastianP024/geomath-tech-app)