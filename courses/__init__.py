"""
============================================================================
GEOMATH TECH v6.0 — INTEGRADOR CURRICULAR Y DIAGNÓSTICO DE AULA
============================================================================
"""

import importlib

from .grado_6 import (
    GRADE_6_ROUTE,
    GRADE_6_QUICK_TEST,
    GRADE_6_MODULES,
    GRADE_6_EXERCISES,
    gen_grade_6_challenge,
)
from .inclusion import (
    INCLUSION_ROUTE,
    INCLUSION_MODULES,
    INCLUSION_EXERCISES,
    gen_inclusion_challenge,
)


def _load_grade_bundle(module_name: str, grade_num: int, default_route: dict):
    try:
        mod = importlib.import_module(f".{module_name}", package=__name__)
    except Exception:
        return default_route, [], [], {}, None

    route = getattr(mod, f"GRADE_{grade_num}_ROUTE", getattr(mod, "ROUTE", default_route))
    quick = getattr(mod, f"GRADE_{grade_num}_QUICK_TEST", getattr(mod, "QUICK_TEST", []))
    modules = getattr(mod, f"GRADE_{grade_num}_MODULES", getattr(mod, "MODULES", []))
    exercises = getattr(mod, f"GRADE_{grade_num}_EXERCISES", getattr(mod, "EXERCISES", {}))
    gen_fn = getattr(mod, f"gen_grade_{grade_num}_challenge", getattr(mod, "gen_challenge", None))
    return route, quick, modules, exercises, gen_fn


_DEFAULT_ROUTES = {
    "7°": {
        "badge": "GRADO 7.° · PENSAMIENTO NUMÉRICO, ESPACIAL Y VARIACIONAL",
        "title": "Números racionales, plano cartesiano, transformaciones y proporcionalidad",
        "purpose": "Domina operaciones con enteros y racionales, los cuatro cuadrantes, movimientos rígidos, escalas y proporcionalidad.",
    },
    "8°": {
        "badge": "GRADO 8.° · GEOMETRÍA PITAGÓRICA Y ÁLGEBRA LINEAL",
        "title": "Teorema de Pitágoras, expresiones algebraicas y función lineal",
        "purpose": "Conecta cuadrados y raíces con triángulos rectángulos, polinomios y rectas en el plano.",
    },
    "9°": {
        "badge": "GRADO 9.° · SISTEMAS LINEALES, SEMEJANZA Y FUNCIÓN CUADRÁTICA",
        "title": "Sistemas de ecuaciones 2×2, criterios de semejanza y parábolas",
        "purpose": "Analiza intersecciones de rectas, proporcionalidad geométrica y curvas cuadráticas.",
    },
    "10°": {
        "badge": "GRADO 10.° · TRIGONOMETRÍA Y GEOMETRÍA ANALÍTICA",
        "title": "Radianes, círculo unitario, razones trigonométricas y cónicas",
        "purpose": "Comprende seno, coseno y tangente desde el círculo unitario hacia triángulos y ondas.",
    },
    "11°": {
        "badge": "GRADO 11.° · PRECÁLCULO, LÍMITES, DERIVADAS Y OPTIMIZACIÓN",
        "title": "Variación instantánea, rectas tangentes, optimización y área bajo la curva",
        "purpose": "Visualiza el cambio continuo, máximos y mínimos geométricos e integración numérica.",
    },
}

_G7_ROUTE, _G7_QUICK, _G7_MODS, _G7_EX, _G7_GEN = _load_grade_bundle("grado_7", 7, _DEFAULT_ROUTES["7°"])
_G8_ROUTE, _G8_QUICK, _G8_MODS, _G8_EX, _G8_GEN = _load_grade_bundle("grado_8", 8, _DEFAULT_ROUTES["8°"])
_G9_ROUTE, _G9_QUICK, _G9_MODS, _G9_EX, _G9_GEN = _load_grade_bundle("grado_9", 9, _DEFAULT_ROUTES["9°"])
_G10_ROUTE, _G10_QUICK, _G10_MODS, _G10_EX, _G10_GEN = _load_grade_bundle("grado_10", 10, _DEFAULT_ROUTES["10°"])
_G11_ROUTE, _G11_QUICK, _G11_MODS, _G11_EX, _G11_GEN = _load_grade_bundle("grado_11", 11, _DEFAULT_ROUTES["11°"])

GRADE_ROUTES = {
    "6°": GRADE_6_ROUTE,
    "7°": _G7_ROUTE,
    "8°": _G8_ROUTE,
    "9°": _G9_ROUTE,
    "10°": _G10_ROUTE,
    "11°": _G11_ROUTE,
    "inclusion": INCLUSION_ROUTE,
}

QUICK_TEST_BANK = {
    "6°": GRADE_6_QUICK_TEST,
    **({"7°": _G7_QUICK} if _G7_QUICK else {}),
    **({"8°": _G8_QUICK} if _G8_QUICK else {}),
    **({"9°": _G9_QUICK} if _G9_QUICK else {}),
    **({"10°": _G10_QUICK} if _G10_QUICK else {}),
    **({"11°": _G11_QUICK} if _G11_QUICK else {}),
}

MODULES_BY_GRADE = {
    "6°": GRADE_6_MODULES,
    "7°": _G7_MODS,
    "8°": _G8_MODS,
    "9°": _G9_MODS,
    "10°": _G10_MODS,
    "11°": _G11_MODS,
    "inclusion": INCLUSION_MODULES,
}

ALL_EXERCISES = {}
for _ex_dict in (GRADE_6_EXERCISES, _G7_EX, _G8_EX, _G9_EX, _G10_EX, _G11_EX, INCLUSION_EXERCISES):
    if isinstance(_ex_dict, dict):
        ALL_EXERCISES.update(_ex_dict)

_GENERATORS_BY_PREFIX = {
    "g6_": gen_grade_6_challenge,
    "g7_": _G7_GEN,
    "g8_": _G8_GEN,
    "g9_": _G9_GEN,
    "g10_": _G10_GEN,
    "g11_": _G11_GEN,
    "inc_": gen_inclusion_challenge,
}


def get_grade_modules(grade: str) -> list:
    return list(MODULES_BY_GRADE.get(grade, GRADE_6_MODULES))


def get_module_exercises(mod_id: str) -> list:
    bank = ALL_EXERCISES.get(mod_id)
    if bank:
        return list(bank)
    fallback = _generate_dynamic_challenge(mod_id)
    fallback.setdefault("level", "Actividad 1 de 1")
    return [fallback]


def _generate_dynamic_challenge(mod_id: str) -> dict:
    for prefix, gen_fn in _GENERATORS_BY_PREFIX.items():
        if mod_id.startswith(prefix) and callable(gen_fn):
            try:
                res = gen_fn(mod_id)
                if isinstance(res, dict) and "prompt" in res:
                    return res
            except Exception:
                pass
    return gen_grade_6_challenge("g6_ecu_08")


def gen_challenge(mod_id: str, ex_index: int = 0, force_dynamic: bool = False) -> dict:
    if not force_dynamic:
        bank = ALL_EXERCISES.get(mod_id)
        if bank and 0 <= ex_index < len(bank):
            item = dict(bank[ex_index])
            item.setdefault("level", f"Ejercicio {ex_index + 1} de {len(bank)}")
            return item

    dynamic_item = _generate_dynamic_challenge(mod_id)
    dynamic_item.setdefault("level", "Ejemplo con valores nuevos")
    return dynamic_item


def diagnose_error(
    mod_id: str,
    user_val: float,
    expected_val: float,
    exercise: dict | None = None,
) -> tuple[str, str]:
    hint_base = (exercise or {}).get("hint", "Revisa el simulador de arriba para comprobar las medidas.")

    if ("tri" in mod_id or "area" in mod_id) and abs(user_val - expected_val * 2) <= 0.15:
        return (
            "Calculaste base × altura (el rectángulo completo). Recuerda dividir entre 2 porque el triángulo ocupa la mitad.",
            "olvido_dividir_entre_2",
        )

    if ("recta" in mod_id or "g7_base_02" in mod_id) and abs(user_val + expected_val) <= 0.05 and expected_val != 0:
        return (
            "El valor numérico coincide, pero el signo está invertido. Recuerda que restar un negativo equivale a sumar su opuesto.",
            "signo_invertido",
        )

    if "g7_app_07" in mod_id and abs(user_val - (expected_val / 2.0)) <= 0.2:
        return (
            "Multiplicaste el área por k en lugar de k². Al duplicar largo y alto, el área se multiplica por k².",
            "escala_lineal_en_area",
        )

    if "rampa" in mod_id and expected_val > 1 and abs(user_val - (expected_val / 100.0)) <= 0.02:
        return (
            "Obtuviste la razón decimal correcta; ahora multiplícala por 100 para expresarla en porcentaje (%).",
            "falta_multiplicar_100",
        )

    if "cir" in mod_id or "giro" in mod_id:
        if abs(user_val - expected_val * 2) <= 0.2 or abs(user_val - expected_val / 2) <= 0.2:
            return (
                "Revisa si usaste el radio (r) o el diámetro completo (D = 2·r).",
                "confusion_radio_diametro",
            )

    return (
        f"Aún no coincide con el resultado esperado. Pista de apoyo: {hint_base}",
        "revision_conceptual",
    )