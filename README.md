<p align="center">
  <img src="./assets/logo.png" alt="Logo GeoMath Tech" width="165" />
</p>

<h1 align="center">GeoMath Tech · v6.0</h1>

<p align="center">
  <strong>Aprender matemáticas viendo cómo cobran vida en tiempo real (6.° a 11.°)</strong><br/>
  Creado y desarrollado por <strong>Jhojan Sebastian Pasachoa</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Versi%C3%B3n-6.0.0-10b981?style=for-the-badge" alt="Versión 6.0.0" />
  <img src="https://img.shields.io/badge/Curr%C3%ADculo-MEN_DBA_(6%C2%B0--11%C2%B0)-3b82f6?style=for-the-badge" alt="Estándares MEN DBA" />
  <img src="https://img.shields.io/badge/Tecnolog%C3%ADa-Python_%2B_Flet-6366f1?style=for-the-badge" alt="Python y Flet" />
  <img src="https://img.shields.io/badge/Sincronizaci%C3%B3n-Firebase_Realtime_DB-f59e0b?style=for-the-badge" alt="Firebase Sync" />
</p>

<p align="center">
  <strong>📦 Repositorio del Proyecto:</strong> <a href="https://github.com/SebastianP024/geomath-tech-app">github.com/SebastianP024/geomath-tech-app</a>
</p>

---

## 📖 ¿Qué es GeoMath Tech y por qué nació?

Muchos estudiantes le pierden el gusto a las matemáticas porque las conocen únicamente como fórmulas quietas en un tablero o cuestionarios donde un error simplemente se tacha con rojo. **GeoMath Tech** nace para cambiar esa experiencia en el aula: es una plataforma educativa diseñada en **Python + Flet** (para computador y celular) donde cada concepto matemático se puede tocar, mover, deformar y comprobar frente a los ojos del estudiante.

Aquí, mover un deslizador no solo cambia un número: transforma al instante un triángulo y recalcula sus ángulos internos, equilibra una balanza algebraica, convierte una fracción impropia en número mixto o muestra por qué dos varillas cortas no alcanzan a cerrar una figura.

---

## 🧠 Cómo pensamos la enseñanza (Fundamento Pedagógico)

Detrás de cada pantalla y cada simulador hay decisiones didácticas pensadas para el salón de clase real:

### 1. Ver un mismo concepto desde varios lenguajes (Raymond Duval)
Raymond Duval demostró que un estudiante comprende de verdad un objeto matemático cuando logra **pasar con naturalidad entre distintas formas de representarlo** sin confundir el dibujo o la fórmula con el concepto mismo. Por eso cada actividad conecta:
* **El lenguaje simbólico:** Ecuaciones lineales $ax + b = c$, expresiones cuadráticas $f(x) = ax^2 + bx + c$ y razones trigonométricas.
* **El plano y las gráficas:** Rectas, parábolas, intersecciones y ondas periódicas que reaccionan en vivo.
* **La geometría dinámica:** Triángulos con alturas interiores y exteriores, cuadriláteros que se inclinan sin perder su área, círculos y cuerpos 3D.
* **Lo numérico y estadístico:** Barras fraccionarias, recta numérica con distancia al cero y gráficos de barras donde la media y la mediana responden a cada dato.

### 2. Descubrir propiedades antes de memorizar fórmulas (Van Hiele y enfoque CPA)
Siguiendo la progresión **Concreto – Pictórico – Abstracto (CPA)** y los niveles de razonamiento geométrico de **Van Hiele**, los simuladores incorporan un **detector geométrico en vivo** que acompaña la exploración en lenguaje cotidiano:
* **En triángulos:** Mientras el estudiante mueve los lados $(a, b, c)$, el lienzo le dice en tiempo real si armó un *Equilátero Acutángulo*, un *Isósceles Obtusángulo* o un *Escaleno Rectángulo*, muestra por qué sus ángulos siempre suman $180^\circ$, dibuja la altura por fuera cuando el triángulo se abre demasiado y avisa si los lados cortos no alcanzan a tocarse ($a + b \le c$).
* **En fracciones, ángulos y cuadriláteros:** Traduce fracciones impropias a números mixtos, simplifica hasta la forma irreducible, calcula complemento ($90^\circ - \alpha$) y suplemento ($180^\circ - \alpha$) al instante, y deja ver por qué un rectángulo inclinado (romboide) conserva exactamente la misma área.

### 3. Aprender en dos etapas y sin miedo a equivocarse
![Arquitectura Didáctica GeoMath Tech](./assets/pedagogy-architecture.svg)

* **Etapa 1 · Conceptos previos y fundamentos visuales:** Antes de pedir cálculos o despejes, el estudiante recorre micro-lecciones claras donde construye la intuición del tema. Cada explicación incluye enlaces directos (`↳ Ver este caso en la figura de abajo`) que acomodan el simulador exactamente en el ejemplo que está leyendo.
* **Etapa 2 · Módulos de aplicación DBA:** Aquí no existen "vidas" que se acaban ni castigos por fallar. El estudiante cuenta con **intentos ilimitados**, ejercicios graduales y variantes numéricas nuevas. Si comete un error habitual (como olvidar dividir entre 2 el área de un triángulo o confundir perímetro con área), el sistema le explica qué ocurrió en su cálculo y le da una pista para intentarlo de nuevo.
* **Sección `Fundamentos` (En desarrollo):** Un espacio libre de aritmética, álgebra básica y geometría intuitiva sin etiquetas de grado, pensado para que cualquier estudiante pueda reforzar bases pendientes sin sentirse señalado.

### 4. Alineación con los Estándares del MEN (Colombia)
Todo el recorrido de **6.° a 11.°** está articulado con los **Derechos Básicos de Aprendizaje (DBA)**, los **Estándares Básicos de Competencias (EBC)** y los cinco pensamientos matemáticos del Ministerio de Educación Nacional.

---

## 🚀 ¿Qué puede hacer cada perfil en la aplicación?

### 🎒 Estudiante
* **Ruta organizada por grado (`6.°` a `11.°`):** Avanza primero por los *Conceptos previos* (Etapa 1) y luego por los *Módulos DBA* (Etapa 2), guardando automáticamente en qué ejercicio quedó.
* **Simuladores interactivos + Calculadora integrada:** Controles suaves (`-` y `+`), botones de casos rápidos y una calculadora emergente para no salir de la lección.
* **Diagnóstico inicial y repaso inteligente:** Una prueba corta opcional al inicio del curso y una bandeja de repaso para fortalecer los temas donde hubo más dificultad.
* **Funciona con o sin internet:** Guarda el progreso localmente, sincroniza con Firebase cuando hay conexión y permite llevarse el avance de un computador a otro mediante un código portátil `GMT-`.

### 👩‍🏫 Profesor
* **Seguimiento real por estudiante y por DBA:** Consulta el avance porcentual, puntos acumulados, precisión de respuestas y qué temas específicos necesita reforzar cada alumno.
* **Enlace rápido con el salón:** Cada docente cuenta con un código de clase (`CLS-XXX`) para que sus estudiantes se vinculen en segundos.
* **Consulta curricular en el aula:** Acceso directo a los pilares pedagógicos y a los enunciados oficiales de los DBA por grado.

### 🛠️ Administrador
* **Control completo de cuentas:** Creación y gestión de perfiles de *Estudiante*, *Profesor* y *Administrador* con asignación de grado, grupo y PIN de acceso.

---

## 📚 Mapa Curricular (Grados 6.° a 11.°)

* **Grado 6.° (Estructura ampliada en 2 etapas):**
  * *Etapa 1 (6 micro-módulos previos):* Recta numérica y distancia al cero · Anatomía de fracciones y números mixtos · Ángulos, complemento y suplemento · Anatomía del triángulo y altura exterior · Clasificación doble y suma de $180^\circ$ · Regla de cierre triangular.
  * *Etapa 2 (6 módulos DBA):* Área del triángulo · Cuadriláteros (cuadrado, rectángulo y romboide) · Circunferencia, círculo y $\pi$ · Volumen y área superficial de prismas 3D · Balanzas algebraicas · Media, mediana y rango.
* **Grado 7.°:** Plano cartesiano, transformaciones rígidas (traslación, reflexión y rotación), escalas, ecuaciones lineales, proporcionalidad directa e inversa y estadística.
* **Grado 8.°:** Teorema de Pitágoras, reducción de términos semejantes, operaciones con polinomios, función lineal y probabilidad.
* **Grado 9.°:** Sistemas de ecuaciones $2\times 2$, semejanza de triángulos, vértice, concavidad y raíces de la función cuadrática.
* **Grado 10.°:** Radianes, círculo unitario conectado con ondas seno/coseno, razones trigonométricas y trayectoria parabólica.
* **Grado 11.°:** Límites, pendiente de la recta tangente, parámetros de ondas trigonométricas, optimización geométrica e integración numérica.

---

## 📅 Historia y Evolución del Proyecto (2026)

Esta tabla recoge el camino recorrido durante el año: desde las primeras pruebas web en febrero hasta la arquitectura actual en Python/Flet con detección geométrica en vivo.

| Versión | Fecha (2026) | ¿Qué construimos en esta etapa? | ¿Por qué fue importante para el aprendizaje? |
| :--- | :--- | :--- | :--- |
| **`v1.0.0`** | **18 de febrero de 2026** | Nace la primera versión web PWA (`HTML/CSS/JS`) con soporte sin conexión y los primeros simuladores de polinomios y geometría plana. | Permitió llevar visualizaciones matemáticas al celular de los estudiantes incluso en aulas sin internet estable. |
| **`v1.5.0`** | **14 de mayo de 2026** | Conexión con **Firebase Realtime Database** por usuario y creación de la primera vista de seguimiento para el docente. | Hizo posible que el profesor viera el trabajo real de cada estudiante sin depender de cuadernos o capturas sueltas. |
| **`v2.0.0`** | **22 de agosto de 2026** | Organización de cada tema en **dos momentos** (explicación teórica + laboratorio interactivo), acceso por roles y armador de rutas de clase. | Evitó que los estudiantes entraran a mover controles a ciegas sin entender primero qué estaban explorando. |
| **`v2.5.0`** | **19 de octubre de 2026** | Incorporación de la **ficha semiótica de Raymond Duval**, balanza de ecuaciones, cuadrícula de porcentajes, círculo y triángulo pitagórico. | Conectó explícitamente las fórmulas con su dibujo y su tabla numérica dentro de una misma actividad. |
| **`v3.0.0`** | **1 de diciembre de 2026** | Cobertura completa de **6.° a 11.°**, eliminación del sistema de "vidas", diagnóstico inicial, variantes anti-copia y Radar de Dificultades docente. | Eliminó la ansiedad por equivocarse y convirtió el error en una oportunidad de exploración con ejercicios siempre frescos. |
| **`v4.0.0`** | **2 de diciembre de 2026** | Salto a aplicación nativa multiplataforma en **Python + Flet** (`main.py`, `simulators.py`, `sync_cloud.py`), calculadora flotante y códigos portátiles `GMT-`. | Logró una interfaz más fluida, uniforme entre computador y móvil, y fácil de transportar entre equipos sin conexión. |
| **`v5.0.0`** | **4 de diciembre de 2026** | Creación del **Detector Geométrico en Vivo** (doble clasificación de triángulos, alturas exteriores, regla de cierre, complemento/suplemento y números mixtos) y diagnóstico de errores. | El simulador empezó a "conversar" con el estudiante en tiempo real, explicándole qué figura acaba de construir y por qué. |
| **`v6.0.0`** | **5 de diciembre de 2026** | Lectura editorial continua con disparadores interactivos (`↳ Ver este caso en la figura`), **Grado 6.° dividido en 2 etapas** (6 conceptos previos + 6 módulos DBA) y sección **Fundamentos**. | Garantizó que ningún estudiante llegue a calcular áreas o ecuaciones sin dominar antes las bases visuales del tema. |

---

## 🛠️ Estructura del Código

```text
geomath-tech-app/
├── main.py                 # Aplicación principal, menú lateral, roles y lectura interactiva
├── simulators.py           # Motores gráficos en Flet Canvas con detección geométrica en vivo
├── theme.py                # Paleta oscura, tipografía y componentes visuales reutilizables
├── pedagogy_dba.py         # Referentes didácticos y matriz oficial de DBA (6.° a 11.°)
├── sync_cloud.py           # Guardado local JSON, códigos offline GMT- y sincronización Firebase
├── courses/
│   ├── __init__.py         # Integrador curricular (Etapa 1 + Etapa 2) y generador dinámico
│   ├── grado_6.py          # Grado 6.° (6 micro-módulos previos + 6 módulos DBA)
│   └── grado_7.py .. 11.py # Currículo interactivo para grados 7.° a 11.°
└── assets/                 # Logotipo oficial e ilustraciones pedagógicas