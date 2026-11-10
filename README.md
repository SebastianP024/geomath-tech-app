# 📐 GeoMath Tech App

![Unity](https://img.shields.io/badge/Engine-Unity%206%20(Built--in)-000000?style=flat&logo=unity)
![C#](https://img.shields.io/badge/Language-C%23-239120?style=flat&logo=csharp)
![Curriculo](https://img.shields.io/badge/Currículo-DBA%20MEN%20Colombia%20(6°--7°)-0052CC?style=flat)
![Estado](https://img.shields.io/badge/Estado-En%20Desarrollo%20(MVP)-orange?style=flat)

**GeoMath Tech App** es una plataforma educativa móvil gamificada diseñada para fortalecer el **pensamiento espacial, métrico y variacional** en estudiantes de secundaria (grados 6.º y 7.º) y modelos de educación flexible en Colombia.

---

## 🎯 Problema Pedagógico y Propuesta de Valor

En el aprendizaje tradicional de las matemáticas escolares, los estudiantes suelen memorizar fórmulas geométricas y reglas algebraicas de forma mecánica, sin comprender la relación dinámica entre las variables de una expresión y su representación visual.

**GeoMath Tech App** sustituye la teoría pasiva por **micro-retos visuales de 5 a 10 minutos**:
* **Manipulación directa en tiempo real:** Mediante controles deslizadores (*sliders*), el estudiante modifica dimensiones geométricas (base, altura, radio) o coeficientes de un polinomio $f(x) = a_n x^n + \dots + a_0$ y observa la transformación instantánea en 3D o en el plano cartesiano.
* **Ruta curricular estructurada:** Contenidos alineados con los **Derechos Básicos de Aprendizaje (DBA)** del Ministerio de Educación Nacional (MEN) de Colombia.
* **Gamificación enfocada en la retención:** Progresión por nodos, puntos de experiencia (XP), sistema de intentos/vidas y retroalimentación formativa inmediata ante el error.

---

## 📚 Módulos Temáticos y Alineación Curricular (DBA 6.º y 7.º)

1. **Geometría 3D Dinámica *(MVP - Fase 1)*:** Exploración interactiva de figuras y sólidos. Manipulación de variables en tiempo real para comprender la construcción de perímetros, áreas y volúmenes.
2. **Álgebra y Polinomios *(MVP - Fase 2)*:**
   * *Concepto y grado:* Ajuste de coeficientes mediante deslizadores para hacer coincidir una función con una curva objetivo.
   * *Operaciones y términos semejantes:* Visualización de la simplificación algebraica y regla de signos sobre la gráfica.
   * *Raíces y evaluación:* Descubrimiento interactivo de ceros de la función y cortes con los ejes.
3. **Trigonometría Visual *(Fase 3)*:** Relaciones angulares y comportamiento dinámico de ondas.
4. **Estadística y Probabilidad *(Fase 4)*:** Simuladores de datos con actualización gráfica instantánea y experimentos aleatorios visuales.

---

## 🏗️ Arquitectura de Software

El proyecto implementa una **arquitectura modular desacoplada basada en datos (`ScriptableObjects`)**, separando el motor matemático puro de la capa de renderizado en Unity:

```mermaid
flowchart TD
    A[ScriptableObjects: LevelChallengeSO & DBA] --> B[ChallengeController]
    B --> C[MathEngine: Cálculos C# Puros]
    B --> D[Visual Modules: Geometría 3D / Plano 2D]
    E[UI Sliders & HUD] -->|Eventos en tiempo real| B
    B --> F[ProgressionService: XP, Vidas, JSON]
```

### Estructura del Repositorio
```text
GeoMath-Tech-App/
├── Assets/_GeoMathTech/    # Código fuente, prefabs, escenas y datos curriculares
├── Packages/               # Manifiesto de dependencias de Unity
├── ProjectSettings/        # Configuración del motor, física, capas y calidad
├── .gitignore              # Reglas de exclusión para entornos Unity 6 y Visual Studio
└── README.md               # Documentación principal del proyecto
```

---

## 🛠️ Stack Tecnológico

* **Motor Gráfico:** Unity 6 (Built-in Render Pipeline)
* **Lenguaje e IDEs:** C#, Visual Studio Community & Visual Studio Code
* **Control de Versiones:** Git & GitHub
* **Persistencia:** Serialización local en JSON

---

## 🗺️ Hoja de Ruta (Roadmap de Desarrollo)

- [x] **Hito 1:** Definición pedagógica (DBA), arquitectura modular y configuración del repositorio.
- [ ] **Hito 2:** Escena `01_LearningPathMenu` (ruta de aprendizaje progresiva y sistema de XP/vidas).
- [ ] **Hito 3:** Módulo MVP de Geometría 3D (manipulación paramétrica de triángulo y sólidos básicos).
- [ ] **Hito 4:** Módulo MVP de Polinomios (plano cartesiano interactivo y ajuste de coeficientes).
- [ ] **Hito 5:** Pruebas piloto de usabilidad y validación pedagógica con estudiantes.