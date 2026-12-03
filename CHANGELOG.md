# Historial de Versiones — GeoMath Tech

Registro cronológico de la evolución pedagógica, funcional y técnica de **GeoMath Tech** durante 2026.

---

## [v3.0.0] — 2026-12-01
### Arquitectura Curricular Integral (6.° a 11.°), Analítica Docente y Administración Central
- **Progresión sin penalización (Intentos Ilimitados):** Eliminación del sistema de vidas para fomentar la experimentación libre y el aprendizaje basado en el descubrimiento guiado.
- **Filtrado estricto por grado escolar:** Adaptación automática de rutas, calibración diagnóstica y simuladores del Laboratorio Abierto según el grado asignado al estudiante (`6.°` a `11.°`).
- **Calibración Diagnóstica Visual:** Evaluación inicial interactiva de micro-retos con deslizadores para recomendar la ruta de inicio, con omisión automática cuando existe una tarea asignada por el docente.
- **Modo "Laboratorio Abierto" (Práctica Libre y Proyección en Aula):** Acceso libre a los 11 simuladores sin metas ni impacto en XP, con controles para restablecer parámetros y ocultar/mostrar cuadrícula y etiquetas numéricas.
- **Generación Dinámica Anti-Copia y Andamiaje Inteligente:** Cada ingreso genera variantes numéricas únicas dentro de los rangos DBA y despliega pistas contextuales específicas tras 2 intentos fallidos consecutivos.
- **Micro-Chequeo de Argumentación ("¿Por qué funcionó?"):** Validación conceptual de 3 opciones al superar cada laboratorio para consolidar la comprensión más allá del ensayo y error.
- **Expansión a Estadística, Probabilidad y Trigonometría (18 Módulos):** Incorporación de simuladores de Medidas de Tendencia Central (impacto de valores atípicos), Probabilidad Experimental vs. Teórica (Ley de los Grandes Números), Círculo Unitario Conectado y Laboratorio de Ondas (`Amplitud`, `Frecuencia` y `Desfase`).
- **Panel Docente Analítico Multiplataforma:** Tabla panorámica en vivo con búsqueda, filtros por grupo/tarea, equivalencia en escala nacional colombiana (`1.0` a `5.0`), **Radar de Dificultades del Grupo** y **Mapa de Progresión Curricular MEN (`6.°` a `11.°`)** articulando DBA, EBC, Mallas de Aprendizaje y Competencias Saber.
- **Panel de Administración del Creador:** Creación individual con control de roles, creación masiva por lote de salón y directorio de mantenimiento de credenciales.
- **Semáforo de Sincronización PWA Offline:** Indicador en tiempo real del estado de sincronización con Firebase y alerta preventiva antes de cerrar con datos pendientes.

---

## [v2.5.0] — 2026-10-19
### Ficha Semiótica y Ampliación de Laboratorios Visuales
- **Ficha Curricular y Semiótica (Raymond Duval):** Integración explícita en cada guía conceptual del Pensamiento Matemático (MEN), el DBA asociado y la conversión de registros de representación semiótica trabajada.
- **Nuevos motores gráficos en Canvas 2D:** Incorporación de la Balanza Algebraica para ecuaciones lineales (`ax + b = c`), Cuadrícula Centesimal para razones/porcentajes, Círculo dinámico y Relación Pitagórica en triángulos rectángulos.
- **Retroalimentación sensorial:** Implementación de efectos sonoros minimalistas mediante Web Audio API y vibración háptica en puntos notables con botón superior de silencio rápido.

---

## [v2.0.0] — 2026-08-22
### Autenticación Profesional y Diseño Instruccional en Dos Fases
- **Estructura pedagógica de dos pasos por módulo:** Separación formal entre *Fase 1 (Guía Conceptual con ejemplo resuelto)* y *Fase 2 (Simulador Interactivo)* para garantizar anclaje teórico previo a la práctica.
- **Autenticación profesional:** Rediseño completo del inicio de sesión con separación de perfiles (Estudiante / Docente) y créditos de autoría de **Jhojan Sebastian Pasachoa**.
- **Armador de Rutas Docentes:** Herramienta para que el profesor cree y publique talleres personalizados combinando módulos existentes con su propia introducción pedagógica.

---

## [v1.5.0] — 2026-05-14
### Sincronización en la Nube y Seguimiento Docente en Tiempo Real
- **Integración con Firebase Realtime Database:** Persistencia en la nube por nodo de usuario para evitar colisiones de escritura cuando múltiples dispositivos trabajan simultáneamente en el aula.
- **Panel de Seguimiento Docente:** Visualización en tiempo real del porcentaje de avance, puntos de experiencia (XP) y módulos dominados por cada estudiante.

---

## [v1.0.0] — 2026-02-18
### Lanzamiento Inicial — Arquitectura PWA y Primeros Simuladores
- **Arquitectura Progressive Web App (PWA):** Estructura ligera en HTML5, CSS3, JavaScript ES6 y Service Worker (`sw.js`) con soporte offline y empaquetado `.apk` para dispositivos Android.
- **Primeros laboratorios interactivos:** Plano cartesiano dinámico para polinomios cuadráticos y lineales (`f(x) = ax² + bx + c`) y constructores geométricos de área y perímetro en triángulos y rectángulos.