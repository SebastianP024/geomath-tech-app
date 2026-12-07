"""
============================================================================
GEOMATH TECH v6.0 — GRADO 10.° (MÓDULOS Y BATERÍA PROGRESIVA)
Alineado con los Derechos Básicos de Aprendizaje (DBA 1–9), MEN 2016.
============================================================================
"""

import random

MODULES_G10 = [
    {
        "id": "g10_trig_01",
        "grade": "10°",
        "tag": "Módulo 1 · Pensamiento Espacial y Variacional",
        "dba_ref": "DBA 3 y 4 · Grado 10.° (MEN, 2016)",
        "topic": "Razones trigonométricas",
        "title": "Razones Trigonométricas: Seno, Coseno y Tangente",
        "xp": 45,
        "sim_type": "pythagoras_trig",
        "params": {"a": 4, "b": 3},
        "presets": [
            {"label": "Triángulo 3-4-5", "params": {"a": 4, "b": 3}},
            {"label": "Triángulo 6-8-10", "params": {"a": 6, "b": 8}},
        ],
        "explore": "Configura cateto a = 4 y b = 3 para verificar la hipotenusa c = 5.",
        "mission_check": lambda p: p.get("a") == 4 and p.get("b") == 3,
        "context": "En un triángulo rectángulo, las razones entre sus lados dependen únicamente de la amplitud de sus ángulos agudos.",
        "steps": [
            {"title": "Definiciones (SOH-CAH-TOA)", "detail": "sen(θ) = Opuesto / Hipotenusa; cos(θ) = Adyacente / Hipotenusa; tan(θ) = Opuesto / Adyacente."},
            {"title": "Ángulos notables", "detail": "sen(30°) = 0.5; cos(60°) = 0.5; tan(45°) = 1."},
        ],
        "rule": "sen(θ) = CO / H   ·   cos(θ) = CA / H   ·   tan(θ) = CO / CA.",
        "mistake": "Identifica bien cuál cateto está frente al ángulo (opuesto) y cuál lo toca (adyacente).",
        "warmups": [
            {"q": "Si el cateto opuesto mide 6 y la hipotenusa 10, ¿cuánto vale sen(θ)?", "opts": ["0.8", "0.6", "1.6", "0.75"], "ok": 1, "fb": "Correcto: 6 ÷ 10 = 0.6."},
            {"q": "¿Cuál es el valor exacto de tan(45°)?", "opts": ["0.5", "0", "1", "2"], "ok": 2, "fb": "Exacto: en 45° ambos catetos son iguales, así que tan(45°) = 1."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "Calcula cos(θ) si el cateto adyacente mide 8 cm y la hipotenusa 10 cm:", "answer": 0.8, "unit": "", "hint": "Divide 8 ÷ 10.", "explanation": "8 ÷ 10 = 0.8."},
            {"level": "Básico 2/6", "prompt": "Calcula tan(θ) si el cateto opuesto mide 12 m y el adyacente 4 m:", "answer": 3, "unit": "", "hint": "Divide 12 ÷ 4.", "explanation": "12 ÷ 4 = 3."},
            {"level": "Intermedio 3/6", "prompt": "Si sen(θ) = 0.6 en un triángulo de hipotenusa 15 cm, ¿cuánto mide el cateto opuesto?", "answer": 9, "unit": "cm", "hint": "CO = 15 × 0.6.", "explanation": "15 × 0.6 = 9 cm."},
            {"level": "Intermedio 4/6", "prompt": "Un poste proyecta una sombra igual a su altura (tan θ = 1). ¿Cuántos grados mide el ángulo del sol?", "answer": 45, "unit": "°", "hint": "tan(45°) = 1.", "explanation": "θ = 45°."},
            {"level": "Aplicación 5/6", "prompt": "Una rampa de 20 m sube con ángulo de 30° (sen 30° = 0.5). ¿Qué altura vertical alcanza?", "answer": 10, "unit": "m", "hint": "Altura = 20 × sen(30°).", "explanation": "20 × 0.5 = 10 m."},
            {"level": "Aplicación 6/6", "prompt": "Desde 30 m de la base de una torre se observa su cima con ángulo de elevación de 45° (tan 45° = 1). ¿Cuál es la altura de la torre?", "answer": 30, "unit": "m", "hint": "Altura = 30 × tan(45°).", "explanation": "30 × 1 = 30 m."},
        ],
    },
    {
        "id": "g10_rad_02",
        "grade": "10°",
        "tag": "Módulo 2 · Pensamiento Métrico y Espacial",
        "dba_ref": "DBA 4 y 5 · Grado 10.° (MEN, 2016)",
        "topic": "Radianes y circunferencia unitaria",
        "title": "Conversión Grados-Radianes e Identidad Pitagórica",
        "xp": 45,
        "sim_type": "protractor",
        "params": {"angle": 90},
        "presets": [
            {"label": "60° (π/3)", "params": {"angle": 60}},
            {"label": "90° (π/2)", "params": {"angle": 90}},
            {"label": "180° (π)", "params": {"angle": 180}},
        ],
        "explore": "Gira el rayo hasta 180° (π radianes) para visualizar el ángulo llano.",
        "mission_check": lambda p: p.get("angle") == 180,
        "context": "En trigonometría analítica los ángulos se miden en radianes usando la equivalencia fundamental 180° = π rad, y todo punto del círculo unitario cumple sen²(θ) + cos²(θ) = 1.",
        "steps": [
            {"title": "De radianes a grados", "detail": "Reemplaza π por 180°. Por ejemplo: π/3 = 180° ÷ 3 = 60°."},
            {"title": "Identidad fundamental", "detail": "sen²(θ) + cos²(θ) = 1 para cualquier ángulo θ."},
        ],
        "rule": "π rad = 180°   ·   sen²(θ) + cos²(θ) = 1.",
        "mistake": "2π radianes es una vuelta completa (360°), mientras que π radianes es media vuelta (180°).",
        "warmups": [
            {"q": "¿A cuántos grados equivale π/4 radianes?", "opts": ["90°", "45°", "30°", "60°"], "ok": 1, "fb": "Correcto: 180° ÷ 4 = 45°."},
        ],
        "exercises": [
            {"level": "Básico 1/6", "prompt": "Convierte π/3 radianes a grados sexagesimales:", "answer": 60, "unit": "°", "hint": "180 ÷ 3.", "explanation": "180° ÷ 3 = 60°."},
            {"level": "Básico 2/6", "prompt": "Convierte 3π/2 radianes a grados:", "answer": 270, "unit": "°", "hint": "3 × (180 ÷ 2).", "explanation": "3 × 90° = 270°."},
            {"level": "Intermedio 3/6", "prompt": "Si sen(θ) = 0.6 y θ está en el primer cuadrante, calcula cos(θ) usando sen²θ + cos²θ = 1:", "answer": 0.8, "unit": "", "hint": "√(1 - 0.36) = √0.64.", "explanation": "√0.64 = 0.8."},
            {"level": "Intermedio 4/6", "prompt": "Calcula el valor numérico de 5·sen²(40°) + 5·cos²(40°):", "answer": 5, "unit": "", "hint": "Factoriza 5(sen²40° + cos²40°).", "explanation": "5 × 1 = 5."},
            {"level": "Aplicación 5/6", "prompt": "¿Cuántos grados gira una rueda que da 2.5 vueltas completas (5π rad)?", "answer": 900, "unit": "°", "hint": "2.5 × 360°.", "explanation": "2.5 × 360° = 900°."},
            {"level": "Aplicación 6/6", "prompt": "En la circunferencia x² + y² = 64, ¿cuánto mide su diámetro?", "answer": 16, "unit": "u", "hint": "Radio = √64 = 8; diámetro = 2r.", "explanation": "r = 8 → d = 16."},
        ],
    },
]


def gen_dynamic_g10(mod_id: str) -> dict:
    if mod_id == "g10_trig_01":
        h = random.choice([10, 20, 30, 40, 50])
        return {
            "level": "Práctica dinámica",
            "prompt": f"Una rampa de {h} m tiene ángulo de 30° (sen 30° = 0.5). ¿Qué altura alcanza?",
            "answer": h * 0.5,
            "unit": "m",
            "hint": f"Multiplica {h} × 0.5.",
            "explanation": f"{h} × 0.5 = {h * 0.5} m.",
        }
    div = random.choice([2, 3, 4, 5, 6, 9])
    deg = 180 // div
    return {
        "level": "Práctica dinámica",
        "prompt": f"Convierte π/{div} radianes a grados sexagesimales:",
        "answer": deg,
        "unit": "°",
        "hint": f"Divide 180 ÷ {div}.",
        "explanation": f"180° ÷ {div} = {deg}°.",
    }