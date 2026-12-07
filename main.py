"""
============================================================================
GEOMATH TECH v6.0 — PLATAFORMA DE MATEMÁTICAS Y GEOMETRÍA (6.° A 11.°)
Autor y Desarrollador: Jhojan Sebastian Pasachoa
============================================================================
"""

import asyncio
import base64
import json
import os
import random
import re
import shutil
import time
import traceback
import zlib
import flet as ft
import flet.canvas as cv

from theme import (
    BG_DARK,
    BG_CARD,
    BG_PANEL,
    BG_ELEVATED,
    BORDER_COL,
    TEXT_MAIN,
    TEXT_SUB,
    TEXT_MUTED,
    ACCENT_BLUE,
    ACCENT_PRIMARY,
    ACCENT_AMBER,
    ACCENT_GREEN,
    ACCENT_RED,
    pad_hv,
    center_align,
    border_all,
    make_btn,
    make_outline_btn,
    make_text_btn,
    account_tile,
)
from simulators import build_canvas_shapes, get_sliders_spec
from courses import (
    GRADE_ROUTES,
    QUICK_TEST_BANK,
    get_grade_modules,
    get_module_exercises,
    gen_challenge,
)
from pedagogy_dba import PEDAGOGICAL_SOURCES, PEDAGOGICAL_PILLARS, DBA_BY_GRADE
from sync_cloud import FIREBASE_URL, AutoSyncManager, ensure_account_schema

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
STORAGE_DIR = os.getenv("FLET_APP_STORAGE_DATA") or BASE_DIR
os.makedirs(STORAGE_DIR, exist_ok=True)
DATA_FILE = os.path.join(STORAGE_DIR, "geomath_mobile_data.json")
LEGACY_FILE = os.path.join(BASE_DIR, "geomath_mobile_data.json")

if DATA_FILE != LEGACY_FILE and os.path.exists(LEGACY_FILE) and not os.path.exists(DATA_FILE):
    try:
        shutil.copy2(LEGACY_FILE, DATA_FILE)
    except Exception:
        pass


def normalize_role_name(role: str) -> str:
    if role in ("Creador", "Administrador"):
        return "Administrador"
    if role == "Profesor":
        return "Profesor"
    return "Estudiante"


def find_asset_file(candidates: list):
    for fname in candidates:
        full_p = os.path.join(ASSETS_DIR, fname)
        if os.path.exists(full_p):
            return fname
    return None


def _image_fit(mode: str):
    fit_enum = getattr(ft, "BoxFit", None) or getattr(ft, "ImageFit", None)
    if fit_enum is not None:
        return getattr(fit_enum, mode.upper(), mode.lower())
    return mode.lower()


def _margin_right(px: float):
    if hasattr(ft, "Margin") and hasattr(ft.Margin, "only"):
        return ft.Margin.only(right=px)
    return ft.margin.only(right=px)


def _left_accent_border(color: str, width: float = 3.0):
    if hasattr(ft, "Border") and hasattr(ft.Border, "only"):
        return ft.Border.only(left=ft.BorderSide(width, color))
    return ft.border.only(left=ft.BorderSide(width, color))


def build_app_logo(size: int = 84):
    logo_src = find_asset_file(["logo.png", "logo.jpg", "logo.jpeg", "icon.png"])
    if logo_src:
        return ft.Container(
            width=size,
            height=size,
            border_radius=size // 4,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Image(src=logo_src, width=size, height=size, fit=_image_fit("contain")),
        )
    return ft.Container(
        width=size,
        height=size,
        border_radius=size // 4,
        bgcolor=ACCENT_PRIMARY,
        alignment=center_align(),
        content=ft.Text("{π}", size=int(size * 0.34), weight=ft.FontWeight.BOLD, color="white"),
    )


def build_developer_avatar(size: int = 88):
    photo_src = find_asset_file(["developer.png", "developer.jpg", "developer.jpeg", "foto.png", "foto.jpg"])
    if photo_src:
        return ft.Container(
            width=size,
            height=size,
            border_radius=size // 2,
            border=border_all(2, ACCENT_BLUE),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Image(src=photo_src, width=size, height=size, fit=_image_fit("cover")),
        )
    return ft.Container(
        width=size,
        height=size,
        border_radius=size // 2,
        bgcolor=BG_PANEL,
        border=border_all(2, ACCENT_BLUE),
        alignment=center_align(),
        content=ft.Text("JSP", size=int(size * 0.30), weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
    )


def encode_account_backup(acc: dict) -> str:
    ensure_account_schema(acc)
    raw = json.dumps(acc, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    comp = zlib.compress(raw, level=9)
    return "GMT-" + base64.urlsafe_b64encode(comp).decode("ascii")


def decode_account_backup(code: str):
    clean = (code or "").strip()
    if not clean.startswith("GMT-"):
        return None
    try:
        comp = base64.urlsafe_b64decode(clean[4:].encode("ascii"))
        raw = zlib.decompress(comp).decode("utf-8")
        data = json.loads(raw)
        if isinstance(data, dict) and "name" in data and "role" in data:
            data["role"] = normalize_role_name(data.get("role"))
            return ensure_account_schema(data)
    except Exception:
        return None
    return None


def parse_math_answer(raw_text: str):
    clean = (raw_text or "").strip().replace(",", ".").replace(" ", "")
    if not clean:
        return None
    if "/" in clean:
        parts = clean.split("/")
        if len(parts) != 2:
            return None
        try:
            num = float(parts[0])
            den = float(parts[1])
            if abs(den) < 1e-12:
                return None
            return num / den
        except ValueError:
            return None
    try:
        return float(clean)
    except ValueError:
        return None


def diagnose_error(mod_id: str, user_val: float, ch: dict) -> str:
    ans = float(ch.get("answer", 0))
    unit = ch.get("unit", "")

    if mod_id in ("g6_tri_04", "g6_tri_area") and abs(user_val - ans * 2) <= 0.05:
        return "Ese valor es base × altura (un rectángulo). Recuerda dividir entre 2 para el triángulo."
    if mod_id in ("g6_area_05", "g6_cuad_area") and unit == "cm" and abs(user_val - ans / 2) <= 0.05:
        return "Sumaste solo dos lados (base + altura). El perímetro recorre los cuatro lados."
    if mod_id in ("g6_circ_06", "g6_circ_area") and unit == "cm" and abs(user_val - ans / 2) <= 0.05:
        return "Multiplicaste el radio por 3.14 sin duplicarlo para usar el diámetro."
    if mod_id == "g7_esc_04" and 0 < user_val < ans:
        return "Al multiplicar los lados por k, el área crece por k², no solo por k."
    if mod_id == "g7_comp_05" and user_val > ans:
        return "Revisa el triángulo de la figura compuesta: divide (base × altura) entre 2."
    if mod_id == "g11_opt_01" and abs(user_val - ans * 4) <= 0.05:
        return "Dividiste el perímetro entre 2; divídelo entre 4 para hallar el lado del cuadrado óptimo."
    return f"No coincide todavía. Pista: {ch['hint']}"


def _clean_step_heading(raw_title: str) -> str:
    return re.sub(r"^\d+[\.\)\-]\s*", "", (raw_title or "").strip())


def main(page: ft.Page):
    page.title = "GeoMath Tech · Matemáticas y Geometría"
    page.bgcolor = BG_DARK
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 16
    page.window.width = 520
    page.window.height = 840

    state = {
        "accounts": {},
        "active_user": None,
        "firebase_url": FIREBASE_URL,
        "pending_push": [],
        "pending_delete": [],
        "current_view": "splash",
    }

    def load_data():
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    saved = json.load(f)
                if "accounts" in saved:
                    raw_accs = saved.get("accounts", {})
                    norm_accs = {}
                    for k, v in raw_accs.items():
                        acc = ensure_account_schema(v)
                        acc["role"] = normalize_role_name(acc.get("role"))
                        norm_accs[k] = acc
                    state["accounts"] = norm_accs
                    state["active_user"] = saved.get("active_user")
                    state["pending_push"] = saved.get("pending_push", [])
                    state["pending_delete"] = saved.get("pending_delete", [])
            except Exception:
                pass

    def save_data():
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "accounts": state["accounts"],
                        "active_user": state["active_user"],
                        "pending_push": state["pending_push"],
                        "pending_delete": state["pending_delete"],
                    },
                    f,
                    ensure_ascii=False,
                    indent=2,
                )
        except Exception:
            pass

    def _refresh_current_view():
        for acc in state["accounts"].values():
            acc["role"] = normalize_role_name(acc.get("role"))
        view = state.get("current_view")
        if view == "admin":
            show_admin_panel()
        elif view == "professor":
            show_professor_panel()
        elif view == "student":
            show_student_home()

    def on_background_sync_update():
        if hasattr(page, "run_task"):
            async def _ui_sync():
                _refresh_current_view()

            try:
                page.run_task(_ui_sync)
                return
            except Exception:
                pass
        _refresh_current_view()

    sync_manager = AutoSyncManager(state, save_data, on_remote_update=on_background_sync_update, interval_sec=12)

    def mark_account_dirty(acc: dict):
        if not acc or not acc.get("name"):
            return
        ensure_account_schema(acc)
        acc["role"] = normalize_role_name(acc.get("role"))
        acc["updated_at"] = time.time()
        uname = acc["name"]
        if uname not in state["pending_push"]:
            state["pending_push"].append(uname)
        save_data()
        sync_manager.trigger_now()

    load_data()
    sync_manager.start()

    def ensure_default_student():
        uname = state.get("active_user")
        acc = state["accounts"].get(uname) if uname else None
        if acc:
            ensure_account_schema(acc)
            acc["role"] = normalize_role_name(acc.get("role"))
            return acc

        students = [
            ensure_account_schema(a)
            for a in state["accounts"].values()
            if normalize_role_name(a.get("role")) == "Estudiante"
        ]
        if students:
            state["active_user"] = students[0]["name"]
            save_data()
            return students[0]

        default_stu = ensure_account_schema({
            "name": "Estudiante",
            "pin": "0000",
            "role": "Estudiante",
            "grade": "6°",
            "class_name": "Curso Libre",
            "class_code": "",
            "teacher_user": "",
            "xp": 0,
            "mastered": [],
            "failed": [],
            "attempts": {},
            "exercise_progress": {},
            "quick_done": False,
            "quick_score": 0,
            "updated_at": time.time(),
        })
        state["accounts"]["Estudiante"] = default_stu
        state["active_user"] = "Estudiante"
        save_data()
        return default_stu

    def current_account():
        uname = state.get("active_user")
        acc = state["accounts"].get(uname) if uname else None
        if acc:
            ensure_account_schema(acc)
            acc["role"] = normalize_role_name(acc.get("role"))
        return acc

    def has_admin():
        return any(normalize_role_name(acc.get("role")) == "Administrador" for acc in state["accounts"].values())

    def get_professors():
        return [acc for acc in state["accounts"].values() if normalize_role_name(acc.get("role")) == "Profesor"]

    def find_professor_by_code(code: str):
        clean = (code or "").strip().upper()
        for acc in get_professors():
            if (acc.get("class_code") or "").upper() == clean:
                return acc
        return None

    def show_toast(msg: str):
        sb = ft.SnackBar(content=ft.Text(msg, color=TEXT_MAIN), bgcolor=BG_ELEVATED)
        if hasattr(page, "open"):
            page.open(sb)
        else:
            page.snack_bar = sb
            sb.open = True
            page.update()

    # ======================================================================
    # MENÚ LATERAL IZQUIERDO (CON FUNDAMENTOS EN DESARROLLO)
    # ======================================================================
    def handle_drawer_select(e):
        idx = e.control.selected_index
        close_drawer()
        acc = current_account()

        if idx == 0:  # Estudiante (Cursos 6° a 11°)
            if acc and acc["role"] == "Estudiante":
                show_student_home()
            else:
                show_student_profile_access()
        elif idx == 1:  # Fundamentos (Aritmética, Álgebra y más - En desarrollo)
            show_fundamentals_screen()
        elif idx == 2:  # Profesor
            if acc and acc["role"] == "Profesor":
                show_professor_panel()
            else:
                show_role_login("Profesor")
        elif idx == 3:  # Administrador
            if acc and acc["role"] == "Administrador":
                show_admin_panel()
            else:
                show_role_login("Administrador")
        elif idx == 4:  # Proyectar en clase (En desarrollo)
            show_toast("Proyectar en clase: función en desarrollo para próximas versiones.")
        elif idx == 5:  # Modelo Pedagógico y DBA
            show_pedagogy_screen()
        elif idx == 6:  # Acerca de
            show_about_screen()
        elif idx == 7:  # Respaldo sin conexión
            show_transfer_screen(from_login=(acc is None))
        elif idx == 8:  # Volver a Estudiante
            exit_to_student()

    nav_drawer = ft.NavigationDrawer(
        bgcolor=BG_CARD,
        indicator_color=BG_ELEVATED,
        on_change=handle_drawer_select,
        controls=[],
    )
    page.drawer = nav_drawer

    def refresh_drawer():
        acc = current_account()
        view = state.get("current_view")

        selected_idx = None
        if view in ("student", "activity", "review", "quick", "student_switch"):
            selected_idx = 0
        elif view == "fundamentals":
            selected_idx = 1
        elif view in ("professor", "login_Profesor"):
            selected_idx = 2
        elif view in ("admin", "login_Administrador"):
            selected_idx = 3
        elif view == "pedagogy":
            selected_idx = 5
        elif view == "about":
            selected_idx = 6
        elif view == "transfer":
            selected_idx = 7

        user_title = acc["name"] if acc else "Estudiante"
        user_role = (
            f"{acc['role']} · Grado {acc['grade']}"
            if (acc and acc["role"] == "Estudiante")
            else (acc["role"] if acc else "Estudiante")
        )
        sync_txt = sync_manager.status_label()

        drawer_header = ft.Container(
            bgcolor=BG_PANEL,
            padding=pad_hv(16, 18),
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Row(
                        spacing=12,
                        controls=[
                            build_app_logo(48),
                            ft.Column(
                                spacing=2,
                                expand=True,
                                controls=[
                                    ft.Text("GeoMath Tech", size=17, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                    ft.Text(user_title, size=13, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text(user_role, size=11, color=TEXT_SUB),
                                ],
                            ),
                        ],
                    ),
                    ft.Row(
                        spacing=6,
                        controls=[
                            ft.Container(
                                width=8,
                                height=8,
                                border_radius=4,
                                bgcolor=ACCENT_GREEN if sync_manager.online else ACCENT_AMBER,
                            ),
                            ft.Text(sync_txt, size=11, color=TEXT_SUB),
                        ],
                    ),
                ],
            ),
        )

        destinations = [
            ft.NavigationDrawerDestination(
                icon=ft.Icons.SCHOOL_OUTLINED,
                selected_icon=ft.Icons.SCHOOL,
                label="Estudiante · Cursos 6.° a 11.°",
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.AUTO_STORIES_OUTLINED,
                selected_icon=ft.Icons.AUTO_STORIES,
                label="Fundamentos (En desarrollo)",
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.CAST_FOR_EDUCATION_OUTLINED,
                selected_icon=ft.Icons.CAST_FOR_EDUCATION,
                label="Profesor",
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.ADMIN_PANEL_SETTINGS_OUTLINED,
                selected_icon=ft.Icons.ADMIN_PANEL_SETTINGS,
                label="Administrador",
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.PRESENT_TO_ALL_OUTLINED,
                selected_icon=ft.Icons.PRESENT_TO_ALL,
                label="Proyectar en clase (En desarrollo)",
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.MENU_BOOK_OUTLINED,
                selected_icon=ft.Icons.MENU_BOOK,
                label="Modelo Pedagógico y DBA",
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.INFO_OUTLINE,
                selected_icon=ft.Icons.INFO,
                label="Acerca de",
            ),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.SYNC_LOCK_OUTLINED,
                selected_icon=ft.Icons.SYNC_LOCK,
                label="Respaldo sin conexión",
            ),
        ]
        if acc and acc.get("role") in ("Profesor", "Administrador"):
            destinations.append(
                ft.NavigationDrawerDestination(
                    icon=ft.Icons.LOGOUT,
                    selected_icon=ft.Icons.LOGOUT,
                    label="Volver a Estudiante",
                )
            )

        nav_drawer.selected_index = selected_idx
        nav_drawer.controls = [
            drawer_header,
            ft.Divider(color=BORDER_COL, height=1),
            *destinations,
        ]
        page.drawer = nav_drawer

    def open_drawer(e=None):
        refresh_drawer()
        nav_drawer.open = True
        page.update()
        if hasattr(page, "show_drawer"):
            try:
                res = page.show_drawer()
                if asyncio.iscoroutine(res) and hasattr(page, "run_task"):
                    async def _run_show():
                        try:
                            await res
                        except Exception:
                            pass

                    page.run_task(_run_show)
            except Exception:
                pass

    def close_drawer():
        nav_drawer.open = False
        page.update()
        if hasattr(page, "close_drawer"):
            try:
                res = page.close_drawer()
                if asyncio.iscoroutine(res) and hasattr(page, "run_task"):
                    async def _run_close():
                        try:
                            await res
                        except Exception:
                            pass

                    page.run_task(_run_close)
            except Exception:
                pass

    def set_native_appbar(title: str, subtitle: str = "", actions: list = None):
        refresh_drawer()
        title_col = [ft.Text(title, size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN)]
        if subtitle:
            title_col.append(ft.Text(subtitle, size=11, color=TEXT_SUB))

        page.appbar = ft.AppBar(
            leading=ft.IconButton(
                icon=ft.Icons.MENU,
                icon_color=TEXT_MAIN,
                tooltip="Abrir menú izquierdo",
                on_click=open_drawer,
            ),
            title=ft.Column(spacing=0, controls=title_col),
            bgcolor=BG_CARD,
            elevation=0,
            actions=actions or [],
        )

    def render_centered(controls_list: list, max_width: int = 580):
        page.controls.clear()
        page.add(
            ft.Container(
                width=max_width,
                content=ft.Column(spacing=16, controls=controls_list),
            )
        )
        page.update()

    # ======================================================================
    # PANTALLA 0: BIENVENIDA
    # ======================================================================
    def show_splash_screen():
        state["current_view"] = "splash"
        page.appbar = None
        splash_status = ft.Text("Toca para continuar", size=11, color=TEXT_MUTED)

        def go_start():
            try:
                acc = ensure_default_student()
                route_by_role(acc)
            except Exception as ex:
                traceback.print_exc()
                splash_status.value = f"Error al iniciar: {ex}"
                splash_status.color = ACCENT_RED
                page.update()

        splash_card = ft.Container(
            bgcolor=BG_CARD,
            border_radius=18,
            padding=pad_hv(24, 42),
            on_click=lambda e: go_start(),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
                controls=[
                    build_app_logo(96),
                    ft.Text("GeoMath Tech", size=24, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                    ft.Text(
                        "Matemáticas y Geometría · Grados 6.° a 11.°",
                        size=13,
                        color=TEXT_SUB,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Container(height=12),
                    ft.ProgressBar(width=180, color=ACCENT_BLUE, bgcolor=BG_PANEL),
                    ft.Container(height=28),
                    ft.Divider(color=BORDER_COL),
                    ft.Text("Desarrollado por", size=11, color=TEXT_MUTED),
                    ft.Text("Jhojan Sebastian Pasachoa", size=14, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                    splash_status,
                ],
            ),
        )
        render_centered([ft.Container(height=32), splash_card], max_width=460)

        async def auto_advance_async():
            await asyncio.sleep(1.8)
            if state.get("current_view") == "splash":
                go_start()

        if hasattr(page, "run_task"):
            page.run_task(auto_advance_async)

    # ======================================================================
    # NUEVA PANTALLA: FUNDAMENTOS (ARITMÉTICA, ÁLGEBRA Y MÁS · EN DESARROLLO)
    # ======================================================================
    def show_fundamentals_screen():
        state["current_view"] = "fundamentals"
        set_native_appbar("Fundamentos", "Biblioteca libre sin restricciones de grado · En desarrollo")

        roadmap_areas = [
            {
                "area": "1. Aritmética desde cero",
                "status": "En desarrollo",
                "desc": "Números naturales, enteros y racionales, ley de los signos, jerarquía de operaciones, criterios de divisibilidad, MCM y MCD, fracciones visuales, decimales y porcentajes.",
            },
            {
                "area": "2. Álgebra elemental",
                "status": "En desarrollo",
                "desc": "Traducción del lenguaje cotidiano al algebraico, reducción de términos semejantes, ecuaciones de primer grado con balanzas interactivas, potenciación, radicación y factorización.",
            },
            {
                "area": "3. Geometría intuitiva y medida",
                "status": "En desarrollo",
                "desc": "Punto, recta, segmento, semirrecta, medición de ángulos, construcción de polígonos regulares, perímetros, áreas de figuras compuestas y volumen de sólidos.",
            },
            {
                "area": "4. Razonamiento proporcional y estadística",
                "status": "En desarrollo",
                "desc": "Razones y proporciones, regla de tres simple directa e inversa, lectura e interpretación de tablas y gráficos, medidas de tendencia central y probabilidad básica.",
            },
        ]

        area_items = []
        for item in roadmap_areas:
            area_items.append(
                ft.Container(
                    border=_left_accent_border(ACCENT_AMBER, 3),
                    bgcolor=BG_CARD,
                    border_radius=10,
                    padding=pad_hv(14, 12),
                    content=ft.Column(
                        spacing=4,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(item["area"], size=14.5, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                    ft.Container(
                                        bgcolor=BG_PANEL,
                                        border_radius=8,
                                        padding=pad_hv(8, 3),
                                        content=ft.Text(item["status"], size=10.5, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                                    ),
                                ],
                            ),
                            ft.Text(item["desc"], size=12.5, color=TEXT_SUB),
                        ],
                    ),
                )
            )

        render_centered(
            [
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        make_text_btn("← Volver a cursos", lambda e: show_student_home(), color=ACCENT_BLUE),
                        ft.Text("Módulo independiente · En desarrollo", size=11, color=ACCENT_AMBER, weight=ft.FontWeight.BOLD),
                    ],
                ),
                ft.Text("Fundamentos Matemáticos Libres", size=22, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.Text(
                    "Esta sección reunirá explicaciones claras y simuladores paso a paso sobre las bases esenciales "
                    "de la matemática (aritmética, álgebra, geometría y razonamiento), sin depender de un curso o DBA específico. "
                    "Ideal para reforzar vacíos desde cualquier grado.",
                    size=13.5,
                    color="#CBD5E1",
                ),
                *area_items,
                ft.Container(height=8),
                make_btn("Explorar cursos disponibles (6.° a 11.°)", lambda e: show_student_home(), bgcolor=ACCENT_PRIMARY, color="white", height=42),
            ]
        )

    # ======================================================================
    # ACCESO POR ROL DESDE EL MENÚ IZQUIERDO
    # ======================================================================
    def show_student_profile_access(selected_user: str = None):
        state["current_view"] = "student_switch"
        set_native_appbar("Perfil de Estudiante", "Selecciona o cambia tu cuenta")

        student_accounts = [
            ensure_account_schema(acc)
            for acc in state["accounts"].values()
            if normalize_role_name(acc.get("role")) == "Estudiante"
        ]

        if not student_accounts:
            ensure_default_student()
            show_student_home()
            return

        if not selected_user or selected_user not in [a["name"] for a in student_accounts]:
            selected_user = student_accounts[0]["name"]

        tiles = []
        for acc in student_accounts:
            sub = f"Grado {acc['grade']} · {acc.get('xp', 0)} pts · Prof. {acc.get('teacher_user') or 'Curso Libre'}"
            tiles.append(
                account_tile(
                    acc["name"],
                    sub,
                    selected_user == acc["name"],
                    lambda e, u=acc["name"]: show_student_profile_access(u),
                )
            )

        pin_input = ft.TextField(
            label=f"PIN de {selected_user} (0000 para perfil libre)",
            password=True,
            can_reveal_password=True,
            bgcolor=BG_PANEL,
            border_radius=10,
        )
        err_lbl = ft.Text("", size=12, color=ACCENT_RED, weight=ft.FontWeight.BOLD)

        def enter_student(e):
            acc = state["accounts"].get(selected_user)
            if not acc:
                return
            expected_pin = str(acc.get("pin", "0000"))
            entered = (pin_input.value or "").strip()
            if expected_pin != "0000" and entered != expected_pin:
                err_lbl.value = "PIN incorrecto. Verifica con tu Administrador."
                page.update()
                return
            state["active_user"] = selected_user
            save_data()
            show_student_home()

        render_centered(
            [
                ft.Container(
                    bgcolor=BG_CARD,
                    border_radius=16,
                    padding=18,
                    content=ft.Column(
                        spacing=12,
                        controls=[
                            ft.Text("Cuentas de Estudiante", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                            *tiles,
                            pin_input,
                            err_lbl,
                            make_btn("Entrar como Estudiante", enter_student, bgcolor=ACCENT_PRIMARY, color="white", width=460, height=44),
                        ],
                    ),
                )
            ],
            max_width=480,
        )

    def show_role_login(role_name: str, selected_user: str = None):
        role_name = normalize_role_name(role_name)
        if role_name == "Estudiante":
            show_student_profile_access(selected_user)
            return

        state["current_view"] = f"login_{role_name}"
        set_native_appbar(f"Acceso {role_name}", "Autenticación desde menú izquierdo")

        if role_name == "Administrador" and not has_admin():
            c_name = ft.TextField(label="Nombre del Administrador", value="Jhojan Pasachoa", bgcolor=BG_PANEL, border_radius=10)
            c_pin = ft.TextField(label="PIN de seguridad (4 dígitos)", value="1234", password=True, can_reveal_password=True, bgcolor=BG_PANEL, border_radius=10)
            err_txt = ft.Text("", size=12, color=ACCENT_RED, weight=ft.FontWeight.BOLD)

            def init_admin(e):
                n = (c_name.value or "").strip()
                pin = (c_pin.value or "").strip()
                if not n or len(pin) < 4:
                    err_txt.value = "Escribe un nombre y un PIN de al menos 4 caracteres."
                    page.update()
                    return
                acc = ensure_account_schema({
                    "name": n,
                    "pin": pin,
                    "role": "Administrador",
                    "grade": "6°",
                    "class_name": "Administración",
                    "class_code": "",
                    "teacher_user": "",
                    "xp": 0,
                    "mastered": [],
                    "failed": [],
                    "attempts": {},
                    "exercise_progress": {},
                    "quick_done": False,
                    "quick_score": 0,
                    "updated_at": time.time(),
                })
                state["accounts"][n] = acc
                state["active_user"] = n
                mark_account_dirty(acc)
                show_admin_panel()

            render_centered(
                [
                    ft.Container(
                        bgcolor=BG_CARD,
                        border_radius=16,
                        padding=18,
                        content=ft.Column(
                            spacing=12,
                            controls=[
                                ft.Text("Configurar cuenta Administrador", size=17, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                ft.Text("Crea la cuenta principal para gestionar profesores y estudiantes.", size=12, color=TEXT_SUB),
                                c_name,
                                c_pin,
                                err_txt,
                                make_btn("Crear y entrar como Administrador", init_admin, bgcolor=ACCENT_PRIMARY, color="white", width=460, height=44),
                                make_outline_btn("Volver a Estudiante", lambda e: exit_to_student()),
                            ],
                        ),
                    )
                ],
                max_width=480,
            )
            return

        role_accounts = [
            ensure_account_schema(acc)
            for acc in state["accounts"].values()
            if normalize_role_name(acc.get("role")) == role_name
        ]

        if role_accounts and (not selected_user or selected_user not in [a["name"] for a in role_accounts]):
            selected_user = role_accounts[0]["name"]

        tiles = []
        for acc in role_accounts:
            sub = (
                f"Clase: {acc.get('class_name')} · Código: {acc.get('class_code')}"
                if role_name == "Profesor"
                else "Gestión institucional"
            )
            tiles.append(
                account_tile(
                    acc["name"],
                    sub,
                    selected_user == acc["name"],
                    lambda e, u=acc["name"]: show_role_login(role_name, u),
                )
            )

        pin_input = ft.TextField(
            label=f"PIN de {selected_user}" if selected_user else "PIN de acceso",
            password=True,
            can_reveal_password=True,
            bgcolor=BG_PANEL,
            border_radius=10,
            visible=bool(role_accounts),
        )
        login_err = ft.Text("", size=12, color=ACCENT_RED, weight=ft.FontWeight.BOLD)

        def do_login(e):
            if not selected_user:
                return
            acc = state["accounts"].get(selected_user)
            if not acc:
                return
            if (pin_input.value or "").strip() != str(acc.get("pin", "")):
                login_err.value = "PIN incorrecto. Verifica con el Administrador."
                page.update()
                return
            state["active_user"] = selected_user
            save_data()
            sync_manager.trigger_now()
            route_by_role(ensure_account_schema(acc))

        controls = [
            ft.Text(f"Ingresar como {role_name}", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
        ]
        if tiles:
            controls.extend(tiles)
            controls.extend([
                pin_input,
                login_err,
                make_btn("Ingresar", do_login, bgcolor=ACCENT_PRIMARY, color="white", width=460, height=44),
            ])
        else:
            controls.append(
                ft.Container(
                    bgcolor=BG_PANEL,
                    border_radius=12,
                    padding=14,
                    content=ft.Text(
                        f"No hay cuentas de {role_name} creadas aún. Ingresa primero a Administrador desde el menú izquierdo para crearlas.",
                        size=12,
                        color=TEXT_SUB,
                    ),
                )
            )
        controls.append(make_outline_btn("Volver a Estudiante", lambda e: exit_to_student()))

        render_centered(
            [
                ft.Container(
                    bgcolor=BG_CARD,
                    border_radius=16,
                    padding=18,
                    content=ft.Column(spacing=12, controls=controls),
                )
            ],
            max_width=480,
        )

    def route_by_role(acc: dict):
        role = normalize_role_name(acc.get("role"))
        if role == "Administrador":
            show_admin_panel()
        elif role == "Profesor":
            show_professor_panel()
        else:
            show_student_home()

    def exit_to_student(e=None):
        state["active_user"] = None
        ensure_default_student()
        show_student_home()

    # ======================================================================
    # PANTALLA: MODELO PEDAGÓGICO Y DBA
    # ======================================================================
    def show_pedagogy_screen(selected_grade: str = "6°"):
        state["current_view"] = "pedagogy"
        set_native_appbar("Modelo Pedagógico y DBA", "Referentes curriculares oficiales (MEN)")

        pillar_items = [
            ft.Column(
                spacing=3,
                controls=[
                    ft.Text(pil["phase"], size=13, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                    ft.Text(pil["detail"], size=12, color=TEXT_SUB),
                ],
            )
            for pil in PEDAGOGICAL_PILLARS
        ]

        grade_btns = ft.Row(
            wrap=True,
            spacing=6,
            controls=[
                make_btn(
                    g,
                    lambda e, gr=g: show_pedagogy_screen(gr),
                    bgcolor=ACCENT_PRIMARY if selected_grade == g else BG_PANEL,
                    color="white",
                    height=34,
                )
                for g in ["6°", "7°", "8°", "9°", "10°", "11°"]
            ],
        )

        dba_items = [
            ft.Container(
                border=_left_accent_border(ACCENT_AMBER, 3),
                padding=pad_hv(12, 6),
                content=ft.Column(
                    spacing=3,
                    controls=[
                        ft.Text(entry["dba"], size=12, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                        ft.Text(entry["statement"], size=12.5, color=TEXT_MAIN),
                        ft.Text(f"Temas relacionados: {entry['modules']}", size=11, color=TEXT_SUB),
                    ],
                ),
            )
            for entry in DBA_BY_GRADE.get(selected_grade, [])
        ]

        source_items = [
            ft.Column(
                spacing=2,
                controls=[
                    ft.Text(f"• {src['title']} ({src['year']})", size=12, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                    ft.Text(f"{src['entity']} · {src['reference']}", size=11, color=TEXT_SUB),
                ],
            )
            for src in PEDAGOGICAL_SOURCES
        ]

        render_centered(
            [
                ft.Text("Enfoque Didáctico de GeoMath Tech", size=18, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                *pillar_items,
                ft.Divider(color=BORDER_COL),
                ft.Text("Derechos Básicos de Aprendizaje (DBA)", size=18, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                grade_btns,
                *dba_items,
                ft.Divider(color=BORDER_COL),
                ft.Text("Fuentes Curriculares Oficiales", size=15, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                *source_items,
            ]
        )

    # ======================================================================
    # PANTALLA: ACERCA DE LA APLICACIÓN Y DESARROLLADOR
    # ======================================================================
    def show_about_screen():
        state["current_view"] = "about"
        set_native_appbar("Acerca de", "Información de la aplicación")

        render_centered(
            [
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        build_app_logo(84),
                        ft.Text("GeoMath Tech", size=22, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                        ft.Text("Herramienta de Apoyo en Clase · Grados 6.° a 11.°", size=12, color=ACCENT_BLUE, weight=ft.FontWeight.BOLD),
                        ft.Text(
                            "Aplicación educativa diseñada para fortalecer el pensamiento matemático y geométrico "
                            "en el aula mediante visualización interactiva y práctica gradual por niveles.",
                            size=13,
                            color=TEXT_SUB,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
                ft.Divider(color=BORDER_COL),
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=8,
                    controls=[
                        ft.Text("Autor y Desarrollador", size=12, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                        build_developer_avatar(92),
                        ft.Text("Jhojan Sebastian Pasachoa", size=17, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                        ft.Text(
                            "Diseño pedagógico, arquitectura de software, simuladores geométricos y alineación curricular con los DBA del MEN.",
                            size=12,
                            color=TEXT_SUB,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
            ],
            max_width=500,
        )

    # ======================================================================
    # PANTALLA: RESPALDO MANUAL SIN CONEXIÓN
    # ======================================================================
    def show_transfer_screen(from_login: bool = False):
        state["current_view"] = "transfer"
        set_native_appbar("Respaldo sin conexión", "Transferencia mediante código GMT")

        acc = current_account()
        my_code = encode_account_backup(acc) if acc else ""
        code_box = ft.TextField(
            label="Tu código de respaldo",
            value=my_code,
            multiline=True,
            min_lines=2,
            max_lines=4,
            bgcolor=BG_PANEL,
            border_radius=10,
            visible=bool(acc),
        )
        import_box = ft.TextField(
            label="Pega aquí un código GMT-...",
            multiline=True,
            min_lines=2,
            max_lines=4,
            bgcolor=BG_PANEL,
            border_radius=10,
        )
        status_txt = ft.Text("", size=12, weight=ft.FontWeight.BOLD)

        def do_import(e):
            imported = decode_account_backup(import_box.value)
            if not imported:
                status_txt.value = "Código inválido. Asegúrate de pegarlo completo empezando por GMT-"
                status_txt.color = ACCENT_RED
                page.update()
                return
            uname = imported["name"]
            state["accounts"][uname] = imported
            state["active_user"] = uname
            mark_account_dirty(imported)
            status_txt.value = f"Perfil '{uname}' cargado con {imported.get('xp', 0)} pts."
            status_txt.color = ACCENT_GREEN
            page.update()

        def go_back(e):
            acc_now = current_account() or ensure_default_student()
            route_by_role(acc_now)

        render_centered(
            [
                ft.Text("Sincronización alternativa", size=18, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.Text(
                    "Si trabajas en un entorno sin internet, copia tu código GMT para guardar tu avance o pégalo en otro equipo.",
                    size=13,
                    color=TEXT_SUB,
                ),
                code_box,
                ft.Divider(color=BORDER_COL),
                ft.Text("Importar perfil desde código:", size=13, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                import_box,
                status_txt,
                make_btn("Cargar perfil y entrar", do_import, bgcolor=ACCENT_PRIMARY, color="white", width=460, height=42),
                make_outline_btn("Volver", go_back),
            ],
            max_width=500,
        )

    # ======================================================================
    # PANTALLA 2: PANEL DEL ADMINISTRADOR
    # ======================================================================
    def show_admin_panel(create_role: str = "Profesor", selected_grade: str = "6°"):
        state["current_view"] = "admin"
        admin = current_account()
        if not admin or normalize_role_name(admin.get("role")) != "Administrador":
            show_role_login("Administrador")
            return

        set_native_appbar("Administrador", f"Sesión: {admin['name']}")

        role_btns = ft.Row(
            spacing=8,
            controls=[
                make_btn(
                    "Crear Profesor",
                    lambda e: show_admin_panel("Profesor", selected_grade),
                    bgcolor=ACCENT_PRIMARY if create_role == "Profesor" else BG_PANEL,
                    color="white",
                    expand=True,
                ),
                make_btn(
                    "Crear Estudiante",
                    lambda e: show_admin_panel("Estudiante", selected_grade),
                    bgcolor=ACCENT_PRIMARY if create_role == "Estudiante" else BG_PANEL,
                    color="white",
                    expand=True,
                ),
            ],
        )

        grade_chips = ft.Row(
            wrap=True,
            spacing=6,
            controls=[
                make_btn(
                    g,
                    lambda e, gr=g: show_admin_panel(create_role, gr),
                    bgcolor=ACCENT_PRIMARY if selected_grade == g else BG_PANEL,
                    color="white",
                    height=34,
                )
                for g in ["6°", "7°", "8°", "9°", "10°", "11°"]
            ],
        )

        new_name = ft.TextField(label="Nombre completo", bgcolor=BG_PANEL, border_radius=10)
        new_pin = ft.TextField(label="PIN de acceso (4 dígitos)", value="1234", bgcolor=BG_PANEL, border_radius=10)

        prof_class_name = ft.TextField(
            label="Nombre de la clase",
            value=f"{selected_grade} Grupo A",
            bgcolor=BG_PANEL,
            border_radius=10,
            visible=(create_role == "Profesor"),
        )
        prof_class_code = ft.TextField(
            label="Código de enlace de clase",
            value=f"CLS-{random.randint(100, 999)}",
            bgcolor=BG_PANEL,
            border_radius=10,
            visible=(create_role == "Profesor"),
        )

        profs = get_professors()
        prof_opts = [
            ft.dropdown.Option(key=p["name"], text=f"{p['name']} · {p['class_name']} ({p['class_code']})")
            for p in profs
        ] or [ft.dropdown.Option(key="", text="Sin profesor (crea uno primero)")]

        stu_teacher_dd = ft.Dropdown(
            label="Profesor al que queda enlazado",
            value=prof_opts[0].key,
            bgcolor=BG_PANEL,
            border_radius=10,
            options=prof_opts,
            visible=(create_role == "Estudiante"),
        )

        feedback_txt = ft.Text("", size=12, weight=ft.FontWeight.BOLD)

        def create_account(e):
            n = (new_name.value or "").strip()
            pin = (new_pin.value or "").strip()

            if not n:
                feedback_txt.value = "Escribe el nombre de la persona."
                feedback_txt.color = ACCENT_RED
                page.update()
                return
            if n in state["accounts"]:
                feedback_txt.value = "Ya existe una cuenta con ese nombre."
                feedback_txt.color = ACCENT_RED
                page.update()
                return
            if len(pin) < 4:
                feedback_txt.value = "El PIN debe tener al menos 4 caracteres."
                feedback_txt.color = ACCENT_RED
                page.update()
                return

            if create_role == "Profesor":
                c_name = (prof_class_name.value or f"Clase {selected_grade}").strip()
                c_code = (prof_class_code.value or f"CLS-{random.randint(100, 999)}").strip().upper()
                acc = ensure_account_schema({
                    "name": n,
                    "pin": pin,
                    "role": "Profesor",
                    "grade": selected_grade,
                    "class_name": c_name,
                    "class_code": c_code,
                    "teacher_user": "",
                    "xp": 0,
                    "mastered": [],
                    "failed": [],
                    "attempts": {},
                    "exercise_progress": {},
                    "quick_done": False,
                    "quick_score": 0,
                    "updated_at": time.time(),
                })
            else:
                t_user = stu_teacher_dd.value or ""
                t_acc = state["accounts"].get(t_user)
                c_code = t_acc["class_code"] if t_acc else ""
                c_name = t_acc["class_name"] if t_acc else f"Grado {selected_grade}"
                acc = ensure_account_schema({
                    "name": n,
                    "pin": pin,
                    "role": "Estudiante",
                    "grade": selected_grade,
                    "class_name": c_name,
                    "class_code": c_code,
                    "teacher_user": t_user,
                    "xp": 0,
                    "mastered": [],
                    "failed": [],
                    "attempts": {},
                    "exercise_progress": {},
                    "quick_done": False,
                    "quick_score": 0,
                    "updated_at": time.time(),
                })

            state["accounts"][n] = acc
            mark_account_dirty(acc)
            show_admin_panel(create_role, selected_grade)

        account_cards = []
        for uname, acc in state["accounts"].items():
            if normalize_role_name(acc.get("role")) == "Administrador" or uname == "Estudiante":
                continue

            def delete_acc(e, target=uname):
                state["accounts"].pop(target, None)
                if target in state["pending_push"]:
                    state["pending_push"].remove(target)
                if target not in state["pending_delete"]:
                    state["pending_delete"].append(target)
                save_data()
                sync_manager.trigger_now()
                show_admin_panel(create_role, selected_grade)

            if normalize_role_name(acc.get("role")) == "Profesor":
                linked_count = sum(
                    1
                    for s in state["accounts"].values()
                    if normalize_role_name(s.get("role")) == "Estudiante" and s.get("class_code") == acc.get("class_code")
                )
                sub_info = f"Profesor · Grado {acc['grade']} · {acc['class_name']} · Código: {acc['class_code']} · {linked_count} alumnos"
            else:
                t_label = acc.get("teacher_user") or "Sin profesor enlazado"
                sub_info = f"Estudiante · Grado {acc['grade']} · Prof. {t_label} ({acc.get('class_code') or 'Sin código'})"

            account_cards.append(
                ft.Container(
                    bgcolor=BG_PANEL,
                    border_radius=12,
                    padding=12,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=2,
                                expand=True,
                                controls=[
                                    ft.Text(f"{acc['name']}  ·  PIN: {acc['pin']}", size=13, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                    ft.Text(sub_info, size=11, color=TEXT_SUB),
                                ],
                            ),
                            ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color=ACCENT_RED, tooltip="Eliminar cuenta", on_click=delete_acc),
                        ],
                    ),
                )
            )

        if not account_cards:
            account_cards.append(ft.Text("Aún no has creado cuentas de Profesores o Estudiantes.", size=12, color=TEXT_SUB))

        render_centered(
            [
                ft.Text("Registrar nueva cuenta", size=17, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                role_btns,
                ft.Text("Grado asignado:", size=12, color=TEXT_SUB),
                grade_chips,
                new_name,
                new_pin,
                prof_class_name,
                prof_class_code,
                stu_teacher_dd,
                feedback_txt,
                make_btn(f"Crear cuenta de {create_role}", create_account, bgcolor=ACCENT_PRIMARY, color="white", width=520, height=44),
                ft.Divider(color=BORDER_COL),
                ft.Text("Cuentas registradas", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                *account_cards,
            ]
        )

    # ======================================================================
    # PANTALLA 3: PANEL DEL PROFESOR
    # ======================================================================
    def show_professor_panel(grade_filter: str = "Todos", expanded_student: str = None):
        state["current_view"] = "professor"
        prof = current_account()
        if not prof or normalize_role_name(prof.get("role")) != "Profesor":
            show_role_login("Profesor")
            return

        class_code = prof.get("class_code", "")
        set_native_appbar("Panel Docente", f"{prof.get('class_name')} · Código {class_code}")

        all_linked = [
            ensure_account_schema(s)
            for s in state["accounts"].values()
            if normalize_role_name(s.get("role")) == "Estudiante" and s.get("class_code") == class_code
        ]

        linked_students = [
            s for s in all_linked if grade_filter == "Todos" or s.get("grade") == grade_filter
        ]

        filter_chips = ft.Row(
            wrap=True,
            spacing=6,
            controls=[
                make_btn(
                    gf,
                    lambda e, g_sel=gf: show_professor_panel(g_sel, expanded_student),
                    bgcolor=ACCENT_PRIMARY if grade_filter == gf else BG_PANEL,
                    color="white",
                    height=34,
                )
                for gf in ["Todos", "6°", "7°", "8°", "9°", "10°", "11°"]
            ],
        )

        student_cards = []
        total_pct_sum = 0

        for stu in linked_students:
            s_mods = get_grade_modules(stu["grade"])
            total_m = max(1, len(s_mods))
            done_ids = stu.get("mastered", [])
            failed_ids = stu.get("failed", [])
            done_count = sum(1 for m in s_mods if m["id"] in done_ids)
            pct = round((done_count / total_m) * 100)
            total_pct_sum += pct

            attempts_map = stu.get("attempts", {})
            ok_sum = sum(v.get("ok", 0) for v in attempts_map.values())
            fail_sum = sum(v.get("fail", 0) for v in attempts_map.values())
            tot_att = ok_sum + fail_sum
            acc_rate = f"{round((ok_sum / tot_att) * 100)}% ({ok_sum}/{tot_att})" if tot_att > 0 else "Sin intentos"

            done_titles = [m["topic"] for m in s_mods if m["id"] in done_ids]
            failed_titles = [m["topic"] for m in s_mods if m["id"] in failed_ids]
            diag_str = f"{stu['quick_score']}/3" if stu.get("quick_done") else "Pendiente"

            is_open = expanded_student == stu["name"]
            detail_rows = []
            if is_open:
                for m in s_mods:
                    m_att = attempts_map.get(m["id"], {"ok": 0, "fail": 0})
                    st_lbl = "Completado" if m["id"] in done_ids else ("Por reforzar" if m["id"] in failed_ids else "Pendiente")
                    detail_rows.append(
                        ft.Text(
                            f"• {m['topic']} ({m.get('dba_ref', '')}): {st_lbl} · Aciertos: {m_att.get('ok', 0)} · Fallos: {m_att.get('fail', 0)}",
                            size=11,
                            color=TEXT_SUB,
                        )
                    )

            student_cards.append(
                ft.Container(
                    bgcolor=BG_PANEL,
                    border_radius=12,
                    padding=14,
                    on_click=lambda e, target=stu["name"]: show_professor_panel(
                        grade_filter, None if expanded_student == target else target
                    ),
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(f"{stu['name']} · Grado {stu['grade']}", size=14, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                    ft.Text(f"{stu.get('xp', 0)} pts", size=13, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                                ],
                            ),
                            ft.ProgressBar(value=done_count / total_m, color=ACCENT_BLUE, bgcolor=BG_DARK),
                            ft.Text(
                                f"Avance: {done_count}/{total_m} ({pct}%) · Precisión: {acc_rate} · Diagnóstico: {diag_str}",
                                size=11,
                                color=TEXT_SUB,
                            ),
                            ft.Text(
                                f"Aprobados: {', '.join(done_titles) if done_titles else 'Ninguno'}",
                                size=11,
                                color=ACCENT_BLUE,
                            ),
                            ft.Text(
                                f"Por reforzar: {', '.join(failed_titles) if failed_titles else 'Sin dificultades'}",
                                size=11,
                                color=ACCENT_AMBER if failed_titles else TEXT_MUTED,
                            ),
                            *detail_rows,
                            ft.Text("Ocultar detalle ▲" if is_open else "Ver detalle por tema y DBA ▼", size=11, color=TEXT_MUTED),
                        ],
                    ),
                )
            )

        avg_progress = round(total_pct_sum / len(linked_students)) if linked_students else 0

        if not student_cards:
            student_cards.append(
                ft.Container(
                    bgcolor=BG_PANEL,
                    border_radius=12,
                    padding=14,
                    content=ft.Text(
                        f"No hay estudiantes en este filtro. Comparte tu código de clase ({class_code}) para enlazar alumnos.",
                        size=12,
                        color=TEXT_SUB,
                    ),
                )
            )

        render_centered(
            [
                ft.Container(
                    bgcolor=BG_CARD,
                    border_radius=14,
                    padding=14,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                        controls=[
                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text(str(len(linked_students)), size=20, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("Estudiantes", size=11, color=TEXT_SUB),
                                ],
                            ),
                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text(f"{avg_progress}%", size=20, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                    ft.Text("Avance promedio", size=11, color=TEXT_SUB),
                                ],
                            ),
                            ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text(class_code, size=18, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                                    ft.Text("Código clase", size=11, color=TEXT_SUB),
                                ],
                            ),
                        ],
                    ),
                ),
                ft.Text("Seguimiento individual", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                filter_chips,
                *student_cards,
            ]
        )

    # ======================================================================
    # PANTALLA 4: VISTA PRINCIPAL DEL ESTUDIANTE (ETAPA 1 + ETAPA 2)
    # ======================================================================
    def show_student_home():
        state["current_view"] = "student"
        stu = current_account()
        if not stu or normalize_role_name(stu.get("role")) != "Estudiante":
            stu = ensure_default_student()

        grade = stu["grade"]
        route = GRADE_ROUTES.get(grade, GRADE_ROUTES["6°"])
        mods = get_grade_modules(grade)
        mastered_list = stu.get("mastered", [])
        failed_list = stu.get("failed", [])
        ex_prog_map = stu.get("exercise_progress", {})
        mastered_count = sum(1 for m in mods if m["id"] in mastered_list)

        xp_badge = ft.Container(
            bgcolor=BG_PANEL,
            border_radius=10,
            padding=pad_hv(10, 5),
            margin=_margin_right(10),
            content=ft.Text(f"{stu.get('xp', 0)} pts", size=12, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
        )
        set_native_appbar(
            f"Grado {grade}",
            f"{stu['name']} · {mastered_count}/{len(mods)} completados",
            actions=[xp_badge],
        )

        def switch_grade(new_g: str):
            stu["grade"] = new_g
            save_data()
            show_student_home()

        grade_bar = ft.Column(
            spacing=8,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("Selecciona el curso:", size=12, weight=ft.FontWeight.BOLD, color=TEXT_SUB),
                        make_text_btn("Cambiar cuenta", lambda e: show_student_profile_access(), color=ACCENT_BLUE),
                    ],
                ),
                ft.Row(
                    wrap=True,
                    spacing=6,
                    controls=[
                        make_btn(
                            g,
                            lambda e, gr=g: switch_grade(gr),
                            bgcolor=ACCENT_PRIMARY if grade == g else BG_PANEL,
                            color="white",
                            height=34,
                        )
                        for g in ["6°", "7°", "8°", "9°", "10°", "11°"]
                    ],
                ),
            ],
        )

        link_box = []
        if not stu.get("class_code"):
            code_in = ft.TextField(label="Código de clase de tu profesor (opcional)", bgcolor=BG_PANEL, border_radius=10, expand=True)
            link_msg = ft.Text("", size=11, color=ACCENT_RED)

            def link_code(e):
                prof_acc = find_professor_by_code(code_in.value)
                if not prof_acc:
                    link_msg.value = "Código no encontrado. Pídelo a tu profesor."
                    page.update()
                    return
                stu["class_code"] = prof_acc["class_code"]
                stu["class_name"] = prof_acc["class_name"]
                stu["teacher_user"] = prof_acc["name"]
                mark_account_dirty(stu)
                show_student_home()

            link_box.append(
                ft.Column(
                    spacing=6,
                    controls=[
                        ft.Row(controls=[code_in, make_btn("Enlazar clase", link_code, bgcolor=BG_PANEL, color=ACCENT_BLUE)]),
                        link_msg,
                    ],
                )
            )

        review_box = []
        pending_mods = [m for m in mods if m["id"] in failed_list]
        if pending_mods:
            topics_str = ", ".join(m["topic"] for m in pending_mods[:3])
            review_box.append(
                ft.Container(
                    border=_left_accent_border(ACCENT_AMBER, 3),
                    padding=pad_hv(12, 8),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=2,
                                expand=True,
                                controls=[
                                    ft.Text("Temas para repasar", size=13, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                                    ft.Text(topics_str, size=11, color=TEXT_SUB),
                                ],
                            ),
                            make_outline_btn("Repasar", lambda e: show_review_session(pending_mods[:3]), color=ACCENT_AMBER, border_color=ACCENT_AMBER),
                        ],
                    ),
                )
            )

        def build_mod_row(m: dict, number_label: str):
            done = m["id"] in mastered_list
            total_ex = len(get_module_exercises(m["id"]))
            saved_idx = min(total_ex, max(0, int(ex_prog_map.get(m["id"], 0))))
            status_line = (
                f"Completado · {total_ex} ejercicios"
                if done
                else (f"En curso · Ejercicio {saved_idx + 1} de {total_ex}" if saved_idx > 0 else f"{total_ex} ejercicios")
            )
            return ft.Container(
                bgcolor=BG_CARD,
                border_radius=12,
                padding=pad_hv(14, 12),
                on_click=lambda e, mod=m: show_activity_detail(mod),
                content=ft.Row(
                    spacing=12,
                    controls=[
                        ft.Container(
                            width=34,
                            height=34,
                            border_radius=17,
                            bgcolor=ACCENT_BLUE if done else BG_PANEL,
                            alignment=center_align(),
                            content=ft.Text(
                                "✓" if done else number_label,
                                size=12,
                                weight=ft.FontWeight.BOLD,
                                color=BG_DARK if done else TEXT_MAIN,
                            ),
                        ),
                        ft.Column(
                            spacing=2,
                            expand=True,
                            controls=[
                                ft.Text(m["title"], size=14, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                                ft.Text(f"{m.get('dba_ref', m['tag'])} · {status_line}", size=11, color=TEXT_SUB),
                            ],
                        ),
                        ft.Icon(ft.Icons.CHEVRON_RIGHT, color=TEXT_MUTED, size=20),
                    ],
                ),
            )

        stage1_mods = [m for m in mods if m.get("stage") == 1]
        stage2_mods = [m for m in mods if m.get("stage") != 1]

        modules_flow = []
        if stage1_mods:
            modules_flow.extend([
                ft.Container(height=4),
                ft.Text("Etapa 1 · Conceptos previos y fundamentos visuales", size=14.5, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER),
                ft.Text(
                    "Domina primero las ideas base, definiciones y propiedades visuales antes de pasar a las aplicaciones.",
                    size=12,
                    color=TEXT_SUB,
                ),
                *[build_mod_row(m, f"B{i}") for i, m in enumerate(stage1_mods, start=1)],
                ft.Divider(color=BORDER_COL, height=12),
                ft.Text("Etapa 2 · Módulos de aplicación y DBA", size=14.5, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                ft.Text(
                    "Aplica los conceptos previos en situaciones problema, cálculos y ejercicios progresivos.",
                    size=12,
                    color=TEXT_SUB,
                ),
                *[build_mod_row(m, str(i)) for i, m in enumerate(stage2_mods, start=1)],
            ])
        else:
            modules_flow.extend([build_mod_row(m, str(i)) for i, m in enumerate(mods, start=1)])

        quick_action = (
            make_text_btn(
                f"Diagnóstico ({stu.get('quick_score', 0)}/3)" if stu.get("quick_done") else "Diagnóstico inicial",
                lambda e: show_quick_level(),
                color=ACCENT_AMBER,
            )
            if grade in QUICK_TEST_BANK
            else ft.Container()
        )

        render_centered(
            [
                grade_bar,
                *link_box,
                *review_box,
                ft.Divider(color=BORDER_COL, height=4),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(route["badge"], size=11, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                        quick_action,
                    ],
                ),
                ft.Text(route["title"], size=18, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.Text(route["purpose"], size=13, color=TEXT_SUB),
                *modules_flow,
            ]
        )

    # ======================================================================
    # PANTALLA: REPASO DE TEMAS PENDIENTES
    # ======================================================================
    def show_review_session(pending_mods: list):
        state["current_view"] = "review"
        stu = current_account() or ensure_default_student()
        set_native_appbar("Repaso de temas", f"Grado {stu['grade']}")

        cards = []
        for m in pending_mods:
            ch = gen_challenge(m["id"], force_dynamic=True)
            inp = ft.TextField(label=f"Tu respuesta ({ch['unit'] or 'número o fracción'})", bgcolor=BG_PANEL, border_radius=10)
            fb = ft.Text("", size=12, weight=ft.FontWeight.BOLD)

            def check_item(e, mod_obj=m, ch_obj=ch, box=inp, lbl=fb):
                ensure_account_schema(stu)
                val = parse_math_answer(box.value)
                if val is None:
                    lbl.value = "Escribe un número válido (por ejemplo 12, 0.75 o 3/4)."
                    lbl.color = ACCENT_AMBER
                    page.update()
                    return

                att = stu["attempts"].setdefault(mod_obj["id"], {"ok": 0, "fail": 0})
                if abs(val - ch_obj["answer"]) <= 0.05:
                    att["ok"] += 1
                    if mod_obj["id"] in stu["failed"]:
                        stu["failed"].remove(mod_obj["id"])
                    if mod_obj["id"] not in stu["mastered"]:
                        stu["mastered"].append(mod_obj["id"])
                    stu["xp"] = stu.get("xp", 0) + 15
                    mark_account_dirty(stu)
                    lbl.value = f"¡Bien hecho! (+15 pts). {ch_obj['explanation']}"
                    lbl.color = ACCENT_GREEN
                else:
                    att["fail"] += 1
                    mark_account_dirty(stu)
                    lbl.value = diagnose_error(mod_obj["id"], val, ch_obj)
                    lbl.color = ACCENT_RED
                page.update()

            cards.append(
                ft.Column(
                    spacing=8,
                    horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    controls=[
                        ft.Text(m["topic"], size=12, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                        ft.Text(ch["prompt"], size=14, color=TEXT_MAIN),
                        inp,
                        make_btn("Comprobar", check_item, bgcolor=ACCENT_PRIMARY, color="white"),
                        fb,
                        ft.Divider(color=BORDER_COL),
                    ],
                )
            )

        render_centered(
            [
                ft.Row(controls=[make_text_btn("← Volver al curso", lambda e: show_student_home(), color=ACCENT_BLUE)]),
                *cards,
            ]
        )

    # ======================================================================
    # PANTALLA 5: LECCIÓN EDITORIAL FLUIDA CON ENLACES INTERACTIVOS
    # ======================================================================
    def show_activity_detail(mod: dict):
        state["current_view"] = "activity"
        stu = current_account() or ensure_default_student()
        set_native_appbar(mod["topic"], f"Grado {mod['grade']} · +{mod['xp']} pts")

        grade_mods = get_grade_modules(mod["grade"])
        curr_idx = next((i for i, item in enumerate(grade_mods) if item["id"] == mod["id"]), 0)
        next_mod = grade_mods[curr_idx + 1] if curr_idx + 1 < len(grade_mods) else None

        exercises_bank = get_module_exercises(mod["id"])
        total_ex = len(exercises_bank)
        saved_ex_idx = min(total_ex - 1, max(0, int(stu.get("exercise_progress", {}).get(mod["id"], 0))))

        sim_params = dict(mod["params"])
        ch_state = {
            "idx": saved_ex_idx,
            "dynamic": False,
            "data": gen_challenge(mod["id"], ex_index=saved_ex_idx, force_dynamic=False),
        }

        canvas_ctrl = cv.Canvas(
            shapes=build_canvas_shapes(mod["sim_type"], sim_params, w=440, h=250),
            width=440,
            height=250,
        )

        explore_status = ft.Text("", size=12.5)

        def refresh_explore_badge():
            checker = mod.get("mission_check")
            if callable(checker) and checker(sim_params):
                explore_status.value = "✓ ¡Logrado! Ya cumpliste el reto visual con la figura."
                explore_status.color = ACCENT_GREEN
            else:
                explore_status.value = mod.get("explore", "Mueve los controles para ver cómo cambia la figura.")
                explore_status.color = TEXT_SUB

        refresh_explore_badge()

        slider_refs = {}
        sliders = []
        for spec_item in get_sliders_spec(mod["sim_type"], sim_params):
            key, lbl, mn, mx, val = spec_item[:5]
            step = spec_item[5] if len(spec_item) > 5 else 1
            val_txt = ft.Text(f"{lbl}: {val}", size=12, color=TEXT_MAIN, weight=ft.FontWeight.W_600)
            sl_ctrl = ft.Slider(
                min=mn,
                max=mx,
                divisions=max(1, int((mx - mn) / step)),
                value=val,
                active_color=ACCENT_PRIMARY,
                expand=True,
            )

            def apply_slider_val(new_val, k=key, label_str=lbl, t_ctrl=val_txt, s_ctrl=sl_ctrl, lo=mn, hi=mx):
                v = max(int(lo), min(int(hi), round(new_val)))
                sim_params[k] = v
                s_ctrl.value = v
                t_ctrl.value = f"{label_str}: {v}"
                canvas_ctrl.shapes = build_canvas_shapes(mod["sim_type"], sim_params, w=440, h=250)
                refresh_explore_badge()
                page.update()

            sl_ctrl.on_change = lambda e, fn=apply_slider_val: fn(e.control.value)
            btn_minus = make_btn("-", lambda e, k=key, st=step, fn=apply_slider_val: fn(sim_params[k] - st), bgcolor=BG_PANEL, color=TEXT_MAIN, width=36, height=32)
            btn_plus = make_btn("+", lambda e, k=key, st=step, fn=apply_slider_val: fn(sim_params[k] + st), bgcolor=BG_PANEL, color=TEXT_MAIN, width=36, height=32)

            slider_refs[key] = (sl_ctrl, val_txt, lbl)
            sliders.append(
                ft.Row(
                    spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(width=130, content=val_txt),
                        btn_minus,
                        sl_ctrl,
                        btn_plus,
                    ],
                )
            )

        def set_simulator_state(new_p: dict, notify_label: str = None):
            for k, v in new_p.items():
                sim_params[k] = v
                if k in slider_refs:
                    sl_c, t_c, l_s = slider_refs[k]
                    sl_c.value = v
                    t_c.value = f"{l_s}: {v}"
            canvas_ctrl.shapes = build_canvas_shapes(mod["sim_type"], sim_params, w=440, h=250)
            refresh_explore_badge()
            page.update()
            if notify_label:
                show_toast(f"Figura ajustada: {notify_label}")

        preset_btns = [
            make_outline_btn(pr["label"], lambda e, p=pr["params"]: set_simulator_state(p), color=ACCENT_BLUE, height=34)
            for pr in mod.get("presets", [])
        ]

        # LECTURA EDITORIAL CONTINUA CON ENLACES DIRECTOS AL SIMULADOR
        context_text = mod.get("context", "")
        steps_list = mod.get("steps", [])
        rule_text = mod.get("rule", "")
        mistake_text = mod.get("mistake", "")

        stage_badge_txt = (
            "Etapa 1 · Concepto previo"
            if mod.get("stage") == 1
            else ("Etapa 2 · Aplicación DBA" if mod.get("stage") == 2 else mod.get("dba_ref", mod["tag"]))
        )

        lesson_flow = [
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    make_text_btn("← Volver al curso", lambda e: show_student_home(), color=ACCENT_BLUE),
                    ft.Text(stage_badge_txt, size=11, color=ACCENT_AMBER if mod.get("stage") == 1 else TEXT_MUTED, weight=ft.FontWeight.BOLD),
                ],
            ),
            ft.Text(mod["title"], size=22, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
            ft.Text(context_text, size=14, color="#CBD5E1"),
        ]

        for st in steps_list:
            clean_h = _clean_step_heading(st["title"])
            step_controls = [
                ft.Text(clean_h, size=15.5, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                ft.Text(st["detail"], size=13.5, color="#CBD5E1"),
            ]
            if st.get("try_params"):
                lbl_try = st.get("try_label", "Ver este caso en la figura de abajo")
                step_controls.append(
                    ft.Container(
                        padding=pad_hv(2, 2),
                        on_click=lambda e, p=st["try_params"], l=lbl_try: set_simulator_state(p, l),
                        content=ft.Text(f"↳ {lbl_try}", size=12.5, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                    )
                )
            lesson_flow.append(ft.Column(spacing=4, controls=step_controls))

        if rule_text or mistake_text:
            note_items = []
            if rule_text:
                note_items.append(
                    ft.Text(rule_text, size=13, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE)
                )
            if mistake_text:
                note_items.append(
                    ft.Text(f"Para no confundirse: {mistake_text[0].lower() + mistake_text[1:]}", size=12.5, color="#CBD5E1")
                )
            lesson_flow.append(
                ft.Container(
                    border=_left_accent_border(ACCENT_BLUE, 3),
                    bgcolor="#0F172A",
                    padding=pad_hv(14, 10),
                    content=ft.Column(spacing=5, controls=note_items),
                )
            )

        # FIGURA INTERACTIVA INTEGRADA EN LA LECTURA
        lesson_flow.extend([
            ft.Divider(color=BORDER_COL, height=16),
            ft.Text("Experimenta con la figura", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
            explore_status,
            ft.Row(wrap=True, spacing=6, controls=preset_btns) if preset_btns else ft.Container(),
            ft.Container(alignment=center_align(), content=canvas_ctrl),
            *sliders,
        ])

        # PREGUNTAS DE COMPRENSIÓN
        warmups_list = mod.get("warmups", [])
        if warmups_list:
            lesson_flow.append(ft.Divider(color=BORDER_COL, height=16))
            lesson_flow.append(ft.Text("Comprueba la idea antes de practicar", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN))
            for w_item in warmups_list:
                w_fb = ft.Text("", size=12.5, weight=ft.FontWeight.BOLD)
                w_btns = []
                for opt_i, opt_label in enumerate(w_item["opts"]):
                    def check_warmup(e, chosen=opt_i, item=w_item, fb_lbl=w_fb):
                        if chosen == item["ok"]:
                            fb_lbl.value = f"✓ {item['fb']}"
                            fb_lbl.color = ACCENT_GREEN
                        else:
                            fb_lbl.value = "No exactamente, vuelve a mirar la figura de arriba e inténtalo."
                            fb_lbl.color = ACCENT_RED
                        page.update()

                    w_btns.append(make_outline_btn(opt_label, check_warmup, height=36))

                lesson_flow.append(
                    ft.Column(
                        spacing=8,
                        controls=[
                            ft.Text(w_item["q"], size=13.5, color=TEXT_MAIN),
                            ft.Row(wrap=True, spacing=6, controls=w_btns),
                            w_fb,
                        ],
                    )
                )

        # ZONA DE PRÁCTICA CONTINUA
        level_lbl = ft.Text(ch_state["data"].get("level", f"Ejercicio 1 de {total_ex}"), size=12, weight=ft.FontWeight.BOLD, color=ACCENT_AMBER)
        ex_progress_bar = ft.ProgressBar(value=(ch_state["idx"] + 1) / max(1, total_ex), color=ACCENT_BLUE, bgcolor=BG_PANEL)
        prompt_txt = ft.Text(ch_state["data"]["prompt"], size=14.5, color=TEXT_MAIN)
        ans_input = ft.TextField(
            label=f"Escribe tu respuesta ({ch_state['data']['unit'] or 'número o fracción'})",
            bgcolor=BG_PANEL,
            border_radius=10,
        )
        challenge_fb = ft.Text("", size=12.5, weight=ft.FontWeight.BOLD)

        def refresh_exercise_card():
            ch = ch_state["data"]
            if ch_state["dynamic"]:
                level_lbl.value = "Ejemplo con valores nuevos"
                ex_progress_bar.value = 1.0
            else:
                level_lbl.value = ch.get("level", f"Ejercicio {ch_state['idx'] + 1} de {total_ex}")
                ex_progress_bar.value = (ch_state["idx"] + 1) / max(1, total_ex)
            prompt_txt.value = ch["prompt"]
            ans_input.label = f"Escribe tu respuesta ({ch['unit'] or 'número o fracción'})"
            ans_input.value = ""
            challenge_fb.value = ""
            page.update()

        def prev_exercise(e):
            if ch_state["dynamic"]:
                ch_state["dynamic"] = False
            elif ch_state["idx"] > 0:
                ch_state["idx"] -= 1
            ch_state["data"] = gen_challenge(mod["id"], ex_index=ch_state["idx"], force_dynamic=False)
            refresh_exercise_card()

        def next_exercise(e):
            if ch_state["dynamic"]:
                ch_state["dynamic"] = False
            elif ch_state["idx"] + 1 < total_ex:
                ch_state["idx"] += 1
            ch_state["data"] = gen_challenge(mod["id"], ex_index=ch_state["idx"], force_dynamic=False)
            refresh_exercise_card()

        def new_variant(e):
            ch_state["dynamic"] = True
            ch_state["data"] = gen_challenge(mod["id"], force_dynamic=True)
            refresh_exercise_card()

        calc_state = {"expr": ""}
        calc_display = ft.Text("0", size=22, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE)

        def calc_press(ch_key: str):
            if ch_key == "C":
                calc_state["expr"] = ""
                calc_display.value = "0"
            elif ch_key == "=":
                try:
                    safe_expr = calc_state["expr"].replace("×", "*").replace("÷", "/")
                    res = eval(safe_expr, {"__builtins__": None}, {})
                    res_str = str(round(float(res), 4)).rstrip("0").rstrip(".")
                    calc_state["expr"] = res_str
                    calc_display.value = res_str or "0"
                except Exception:
                    calc_display.value = "Error"
                    calc_state["expr"] = ""
            else:
                calc_state["expr"] += ch_key
                calc_display.value = calc_state["expr"]
            page.update()

        calc_rows = [
            ft.Row(
                spacing=6,
                controls=[
                    make_btn(
                        k,
                        lambda e, key_val=k: calc_press(key_val),
                        bgcolor=BG_PANEL if k.isdigit() or k == "." else BG_ELEVATED,
                        color=ACCENT_AMBER if k in ("÷", "×", "-", "+") else (ACCENT_RED if k == "C" else TEXT_MAIN),
                        expand=True,
                        height=40,
                    )
                    for k in row_keys
                ],
            )
            for row_keys in [["7", "8", "9", "÷"], ["4", "5", "6", "×"], ["1", "2", "3", "-"], ["C", "0", ".", "+"]]
        ]

        def _apply_calc_and_close():
            if calc_display.value not in ("0", "Error", ""):
                ans_input.value = calc_display.value
            calc_sheet.open = False
            page.update()

        calc_sheet = ft.BottomSheet(
            bgcolor=BG_CARD,
            content=ft.Container(
                padding=18,
                content=ft.Column(
                    tight=True,
                    spacing=8,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text("Calculadora", size=14, weight=ft.FontWeight.BOLD, color=TEXT_SUB),
                                calc_display,
                            ],
                        ),
                        *calc_rows,
                        ft.Row(
                            spacing=8,
                            controls=[
                                make_btn("= Calcular", lambda e: calc_press("="), bgcolor=BG_ELEVATED, color=TEXT_MAIN, expand=True, height=40),
                                make_btn(
                                    "Usar resultado",
                                    lambda e: _apply_calc_and_close(),
                                    bgcolor=ACCENT_PRIMARY,
                                    color="white",
                                    expand=True,
                                    height=40,
                                ),
                            ],
                        ),
                    ],
                ),
            ),
        )

        def open_calculator(e):
            if calc_sheet not in page.overlay:
                page.overlay.append(calc_sheet)
            calc_sheet.open = True
            page.update()

        def check_challenge(e):
            ensure_account_schema(stu)
            val = parse_math_answer(ans_input.value)
            if val is None:
                challenge_fb.value = "Escribe un número válido (ej. 12, 0.75 o 3/4)."
                challenge_fb.color = ACCENT_AMBER
                page.update()
                return

            att = stu["attempts"].setdefault(mod["id"], {"ok": 0, "fail": 0})
            ch = ch_state["data"]

            if abs(val - ch["answer"]) <= 0.05:
                att["ok"] += 1
                if not ch_state["dynamic"]:
                    prev_p = int(stu["exercise_progress"].get(mod["id"], 0))
                    if ch_state["idx"] + 1 > prev_p:
                        stu["exercise_progress"][mod["id"]] = ch_state["idx"] + 1

                completed_all = int(stu["exercise_progress"].get(mod["id"], 0)) >= total_ex
                first_master = mod["id"] not in stu["mastered"]

                if first_master and (completed_all or ch_state["idx"] >= 2):
                    stu["mastered"].append(mod["id"])
                    stu["xp"] = stu.get("xp", 0) + mod["xp"]
                    gain = mod["xp"]
                else:
                    stu["xp"] = stu.get("xp", 0) + 10
                    gain = 10

                if mod["id"] in stu["failed"]:
                    stu["failed"].remove(mod["id"])

                mark_account_dirty(stu)
                challenge_fb.value = f"✓ ¡Correcto! (+{gain} pts). {ch['explanation']}"
                challenge_fb.color = ACCENT_GREEN
            else:
                att["fail"] += 1
                if mod["id"] not in stu["failed"]:
                    stu["failed"].append(mod["id"])
                mark_account_dirty(stu)
                challenge_fb.value = diagnose_error(mod["id"], val, ch)
                challenge_fb.color = ACCENT_RED
            page.update()

        def go_next_module(e):
            try:
                page.scroll_to(offset=0, duration=200)
            except Exception:
                pass
            if next_mod:
                show_activity_detail(next_mod)
            else:
                show_student_home()

        lesson_flow.extend([
            ft.Divider(color=BORDER_COL, height=16),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text("Practica paso a paso", size=16, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                    ft.Row(
                        spacing=2,
                        controls=[
                            make_text_btn("Calculadora", open_calculator, color=ACCENT_AMBER),
                            make_text_btn("Otro ejemplo", new_variant, color=ACCENT_BLUE),
                        ],
                    ),
                ],
            ),
            level_lbl,
            ex_progress_bar,
            prompt_txt,
            ans_input,
            ft.Row(
                spacing=8,
                controls=[
                    make_btn("Comprobar respuesta", check_challenge, bgcolor=ACCENT_PRIMARY, color="white", expand=True, height=42),
                    make_outline_btn(
                        "Ver pista",
                        lambda e: (
                            setattr(challenge_fb, "value", f"Pista: {ch_state['data']['hint']}"),
                            setattr(challenge_fb, "color", ACCENT_AMBER),
                            page.update(),
                        ),
                        height=42,
                    ),
                ],
            ),
            challenge_fb,
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    make_outline_btn("← Anterior", prev_exercise, height=36),
                    make_outline_btn("Siguiente →", next_exercise, height=36),
                ],
            ),
            ft.Divider(color=BORDER_COL, height=16),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column(
                        spacing=2,
                        expand=True,
                        controls=[
                            ft.Text("Siguiente tema" if next_mod else "Fin del recorrido", size=11, color=TEXT_MUTED),
                            ft.Text(
                                next_mod["title"] if next_mod else "Completaste todos los temas de este curso.",
                                size=13,
                                weight=ft.FontWeight.BOLD,
                                color=TEXT_MAIN,
                            ),
                        ],
                    ),
                    make_btn(
                        "Continuar →" if next_mod else "Ir al inicio",
                        go_next_module,
                        bgcolor=ACCENT_PRIMARY,
                        color="white",
                        height=40,
                    ),
                ],
            ),
            ft.Container(height=16),
        ])

        render_centered(lesson_flow, max_width=580)

    # ======================================================================
    # PANTALLA 6: DIAGNÓSTICO INICIAL
    # ======================================================================
    def show_quick_level():
        state["current_view"] = "quick"
        stu = current_account() or ensure_default_student()
        grade = stu["grade"]
        set_native_appbar("Diagnóstico inicial", f"Grado {grade}")
        qs = QUICK_TEST_BANK.get(grade, QUICK_TEST_BANK["6°"])

        groups = []
        q_cards = []
        for idx, item in enumerate(qs):
            rg = ft.RadioGroup(
                content=ft.Column(
                    spacing=4,
                    controls=[ft.Radio(value=str(i), label=opt) for i, opt in enumerate(item["opts"])],
                )
            )
            groups.append(rg)
            q_cards.append(
                ft.Column(
                    spacing=8,
                    controls=[
                        ft.Text(f"{idx + 1}. {item['q']}", size=14, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                        rg,
                        ft.Divider(color=BORDER_COL),
                    ],
                )
            )

        def finish_quick(e):
            score = sum(1 for i, item in enumerate(qs) if groups[i].value == str(item["ok"]))
            stu["quick_done"] = True
            stu["quick_score"] = score
            mark_account_dirty(stu)
            show_student_home()

        render_centered(
            [
                ft.Row(controls=[make_text_btn("← Volver al curso", lambda e: show_student_home(), color=ACCENT_BLUE)]),
                *q_cards,
                make_btn("Guardar resultado", finish_quick, bgcolor=ACCENT_PRIMARY, color="white", width=520, height=44),
            ]
        )

    show_splash_screen()


if __name__ == "__main__":
    os.makedirs(ASSETS_DIR, exist_ok=True)
    if hasattr(ft, "run"):
        ft.run(main, assets_dir="assets")
    else:
        ft.app(main, assets_dir="assets")