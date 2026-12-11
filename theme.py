"""
============================================================================
GEOMATH TECH v6.0 — SISTEMA VISUAL MÓVIL DE AULA Y ACCESIBILIDAD DUA
100 % compatible con Flet 0.80+ (Python 3.14) y versiones anteriores.
============================================================================
"""

import flet as ft

BG_DARK = "#0B1120"
BG_SURFACE = "#0F172A"
BG_CARD = "#1E293B"
BG_CARD_ALT = "#162033"

BORDER_SUBTLE = "#334155"
PRIMARY = "#2563EB"
PRIMARY_LIGHT = "#3B82F6"
CYAN = "#38BDF8"
EMERALD = "#10B981"
AMBER = "#F59E0B"
ROSE = "#F43F5E"
PURPLE = "#8B5CF6"

TEXT_PRIMARY = "#F8FAFC"
TEXT_SECONDARY = "#94A3B8"
TEXT_MUTED = "#64748B"

MOBILE_MAX_WIDTH = 430

DEFAULT_A11Y = {
    "font_scale": 1.0,       # 1.0 = Normal, 1.15 = Grande, 1.30 = Extra grande
    "easy_read": False,      # Lectura cómoda (interlineado amplio)
    "high_contrast": False,  # Alto contraste visual
    "simple_canvas": False,  # Simulador sin sobrecarga sensorial
    "voice_readout": False,  # Lectura en voz alta
}


# --------------------------------------------------------------------------
# ADAPTADORES UNIVERSALES DE LAYOUT (FLET 0.80+ Y ANTERIORES)
# --------------------------------------------------------------------------
def pad_all(v: float):
    if hasattr(ft, "Padding") and hasattr(ft.Padding, "all"):
        return ft.Padding.all(v)
    return ft.padding.all(v)


def pad_sym(horizontal: float = 0, vertical: float = 0):
    if hasattr(ft, "Padding") and hasattr(ft.Padding, "symmetric"):
        return ft.Padding.symmetric(horizontal=horizontal, vertical=vertical)
    return ft.padding.symmetric(horizontal=horizontal, vertical=vertical)


def margin_sym(horizontal: float = 0, vertical: float = 0):
    if hasattr(ft, "Margin") and hasattr(ft.Margin, "symmetric"):
        return ft.Margin.symmetric(horizontal=horizontal, vertical=vertical)
    return ft.margin.symmetric(horizontal=horizontal, vertical=vertical)


def border_all(width: float = 1, color: str = BORDER_SUBTLE):
    if hasattr(ft, "Border") and hasattr(ft.Border, "all"):
        return ft.Border.all(width, color)
    return ft.border.all(width, color)


def border_only(left=None, top=None, right=None, bottom=None):
    if hasattr(ft, "Border") and hasattr(ft.Border, "only"):
        return ft.Border.only(left=left, top=top, right=right, bottom=bottom)
    return ft.border.only(left=left, top=top, right=right, bottom=bottom)


def align_center():
    if hasattr(ft, "Alignment"):
        return getattr(ft.Alignment, "CENTER", ft.Alignment(0, 0))
    return ft.alignment.center


def align_top_center():
    if hasattr(ft, "Alignment"):
        return getattr(ft.Alignment, "TOP_CENTER", ft.Alignment(0, -1))
    return ft.alignment.top_center


def resolve_icon(name: str):
    icons_ns = getattr(ft, "Icons", getattr(ft, "icons", None))
    if icons_ns is None:
        return None
    return getattr(icons_ns, name, getattr(icons_ns, name.upper(), None))


def normalize_a11y(a11y: dict | None = None) -> dict:
    cfg = dict(DEFAULT_A11Y)
    if isinstance(a11y, dict):
        cfg.update({k: v for k, v in a11y.items() if k in DEFAULT_A11Y})
    return cfg


def scaled(size: float, a11y: dict | None = None) -> float:
    cfg = normalize_a11y(a11y)
    return round(size * float(cfg.get("font_scale", 1.0)), 1)


def get_a11y_tokens(a11y: dict | None = None) -> dict:
    cfg = normalize_a11y(a11y)
    hc = bool(cfg["high_contrast"])
    easy = bool(cfg["easy_read"])

    return {
        "bg_dark": "#030712" if hc else BG_DARK,
        "bg_surface": "#0B1120" if hc else BG_SURFACE,
        "bg_card": "#111827" if hc else BG_CARD,
        "bg_card_alt": "#0F172A" if hc else BG_CARD_ALT,
        "border": "#60A5FA" if hc else BORDER_SUBTLE,
        "border_width": 1.6 if hc else 1.0,
        "text_primary": "#FFFFFF" if hc else TEXT_PRIMARY,
        "text_secondary": "#E2E8F0" if hc else TEXT_SECONDARY,
        "text_muted": "#CBD5E1" if hc else TEXT_MUTED,
        "line_height": 1.65 if easy else 1.4,
        "card_padding": 18 if easy else 14,
        "section_gap": 14 if easy else 10,
    }


def section_badge(text: str, color: str = CYAN, a11y: dict | None = None) -> ft.Container:
    return ft.Container(
        content=ft.Text(
            text.upper(),
            size=scaled(10.5, a11y),
            weight=ft.FontWeight.W_700,
            color=color,
        ),
        padding=pad_sym(horizontal=9, vertical=4),
        border_radius=6,
        bgcolor="#162238",
        border=border_all(1, color),
    )


def classroom_context_chip(
    class_code: str = "",
    role: str = "student",
    a11y: dict | None = None,
) -> ft.Container:
    """Indicador compacto de contexto en aula (sin puntos ni premios)."""
    if role == "teacher":
        label = f"Docente · {class_code}" if class_code else "Docente"
        accent = CYAN
        icon_name = "SCHOOL"
    elif role == "admin":
        label = "Aula"
        accent = PURPLE
        icon_name = "ADMIN_PANEL_SETTINGS"
    elif class_code:
        label = class_code
        accent = EMERALD
        icon_name = "CLASS_"
    else:
        label = "En clase"
        accent = CYAN
        icon_name = "MENU_BOOK"

    ic = resolve_icon(icon_name)
    row_items = []
    if ic:
        row_items.append(ft.Icon(ic, size=scaled(14, a11y), color=accent))
    row_items.append(
        ft.Text(
            label,
            size=scaled(11.5, a11y),
            weight=ft.FontWeight.W_600,
            color=accent,
        )
    )

    return ft.Container(
        content=ft.Row(row_items, spacing=5, tight=True),
        padding=pad_sym(horizontal=10, vertical=5),
        border_radius=18,
        bgcolor="#162238",
        border=border_all(1, "#2B4168"),
    )


def card_container(
    content: ft.Control,
    padding: int | None = None,
    border_color: str | None = None,
    bgcolor: str | None = None,
    a11y: dict | None = None,
) -> ft.Container:
    tokens = get_a11y_tokens(a11y)
    return ft.Container(
        content=content,
        padding=padding if padding is not None else tokens["card_padding"],
        border_radius=12,
        bgcolor=bgcolor or tokens["bg_card"],
        border=border_all(
            tokens["border_width"],
            border_color or tokens["border"],
        ),
    )


def info_callout(
    title: str,
    body: str,
    accent: str = CYAN,
    icon_name: str = "LIGHTBULB_OUTLINE",
    a11y: dict | None = None,
) -> ft.Container:
    tokens = get_a11y_tokens(a11y)
    ic = resolve_icon(icon_name)
    header_controls = []
    if ic:
        header_controls.append(ft.Icon(ic, size=scaled(17, a11y), color=accent))
    header_controls.append(
        ft.Text(
            title,
            size=scaled(13.5, a11y),
            weight=ft.FontWeight.W_700,
            color=accent,
            expand=True,
        )
    )

    return ft.Container(
        content=ft.Column(
            [
                ft.Row(header_controls, spacing=7),
                ft.Text(
                    body,
                    size=scaled(13, a11y),
                    color=tokens["text_primary"],
                    style=ft.TextStyle(height=tokens["line_height"]),
                ),
            ],
            spacing=5,
            tight=True,
        ),
        padding=tokens["card_padding"],
        border_radius=10,
        bgcolor=tokens["bg_card_alt"],
        border=border_only(left=ft.BorderSide(4, accent)),
    )


def primary_button(
    label: str,
    on_click,
    icon_name: str | None = None,
    bgcolor: str = PRIMARY,
    a11y: dict | None = None,
    expand: bool = False,
) -> ft.Container:
    """Botón táctil universal inmunizado contra cambios de API en Flet."""
    ic = resolve_icon(icon_name) if icon_name else None
    items = []
    if ic:
        items.append(ft.Icon(ic, size=scaled(16, a11y), color="#FFFFFF"))
    items.append(
        ft.Text(
            label,
            size=scaled(13, a11y),
            weight=ft.FontWeight.W_600,
            color="#FFFFFF",
            text_align=ft.TextAlign.CENTER,
        )
    )
    return ft.Container(
        content=ft.Row(items, spacing=6, tight=True, alignment=ft.MainAxisAlignment.CENTER),
        padding=pad_sym(horizontal=14, vertical=10),
        border_radius=10,
        bgcolor=bgcolor,
        on_click=on_click,
        expand=expand,
    )


def secondary_button(
    label: str,
    on_click,
    icon_name: str | None = None,
    a11y: dict | None = None,
    expand: bool = False,
    accent: str | None = None,
) -> ft.Container:
    """Botón secundario táctil universal para móvil."""
    tokens = get_a11y_tokens(a11y)
    txt_col = accent or tokens["text_primary"]
    ic = resolve_icon(icon_name) if icon_name else None
    items = []
    if ic:
        items.append(ft.Icon(ic, size=scaled(16, a11y), color=txt_col))
    items.append(
        ft.Text(
            label,
            size=scaled(12.5, a11y),
            weight=ft.FontWeight.W_600,
            color=txt_col,
            text_align=ft.TextAlign.CENTER,
        )
    )
    return ft.Container(
        content=ft.Row(items, spacing=6, tight=True, alignment=ft.MainAxisAlignment.CENTER),
        padding=pad_sym(horizontal=12, vertical=9),
        border_radius=10,
        bgcolor=tokens["bg_card_alt"],
        border=border_all(1, accent or tokens["border"]),
        on_click=on_click,
        expand=expand,
    )