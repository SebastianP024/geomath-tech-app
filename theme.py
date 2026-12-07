"""
============================================================================
GEOMATH TECH v6.0 — TEMA VISUAL Y COMPONENTES REUTILIZABLES (FLET 0.80+)
============================================================================
"""

import flet as ft

# Paleta oscura de alto contraste
BG_DARK = "#0B1120"
BG_CARD = "#111827"
BG_PANEL = "#1E293B"
BG_ELEVATED = "#273549"
BORDER_COL = "#334155"

TEXT_MAIN = "#F8FAFC"
TEXT_SUB = "#94A3B8"
TEXT_MUTED = "#64748B"

ACCENT_BLUE = "#38BDF8"
ACCENT_PRIMARY = "#2563EB"
ACCENT_AMBER = "#FBBF24"
ACCENT_GREEN = "#34D399"
ACCENT_GREEN_BG = "#064E3B"
ACCENT_RED = "#F87171"
ACCENT_RED_BG = "#7F1D1D"


def pad_hv(h: float, v: float):
    if hasattr(ft, "Padding") and hasattr(ft.Padding, "symmetric"):
        return ft.Padding.symmetric(horizontal=h, vertical=v)
    return ft.padding.symmetric(horizontal=h, vertical=v)


def center_align():
    if hasattr(ft, "Alignment") and hasattr(ft.Alignment, "CENTER"):
        return ft.Alignment.CENTER
    return ft.alignment.center


def border_all(width: float = 1, color: str = BORDER_COL):
    if hasattr(ft, "Border") and hasattr(ft.Border, "all"):
        return ft.Border.all(width, color)
    return ft.border.all(width, color)


def _button_shape(radius: int = 10):
    if hasattr(ft, "RoundedRectangleBorder"):
        return ft.RoundedRectangleBorder(radius=radius)
    return None


def make_btn(label: str, on_click=None, **kwargs):
    btn_cls = getattr(ft, "Button", None) or getattr(ft, "ElevatedButton", None)
    bgcolor = kwargs.pop("bgcolor", ACCENT_PRIMARY)
    color = kwargs.pop("color", "white")
    kwargs.pop("border_color", None)

    style = kwargs.pop("style", None)
    if style is None and hasattr(ft, "ButtonStyle"):
        style = ft.ButtonStyle(
            bgcolor=bgcolor,
            color=color,
            shape=_button_shape(10),
        )

    return btn_cls(
        label,
        on_click=on_click,
        bgcolor=bgcolor,
        color=color,
        style=style,
        **kwargs,
    )


def make_outline_btn(label: str, on_click=None, **kwargs):
    btn_cls = getattr(ft, "OutlinedButton", None) or getattr(ft, "Button", None)
    color = kwargs.pop("color", TEXT_MAIN)
    border_color = kwargs.pop("border_color", BORDER_COL)
    kwargs.pop("bgcolor", None)

    style = kwargs.pop("style", None)
    if style is None and hasattr(ft, "ButtonStyle"):
        side = ft.BorderSide(1, border_color) if hasattr(ft, "BorderSide") else None
        style = ft.ButtonStyle(
            color=color,
            side=side,
            shape=_button_shape(10),
        )

    return btn_cls(
        label,
        on_click=on_click,
        style=style,
        **kwargs,
    )


def make_text_btn(label: str, on_click=None, **kwargs):
    btn_cls = getattr(ft, "TextButton", None) or getattr(ft, "Button", None)
    color = kwargs.pop("color", ACCENT_BLUE)
    kwargs.pop("bgcolor", None)
    kwargs.pop("border_color", None)

    style = kwargs.pop("style", None)
    if style is None and hasattr(ft, "ButtonStyle"):
        style = ft.ButtonStyle(color=color)

    return btn_cls(
        label,
        on_click=on_click,
        style=style,
        **kwargs,
    )


def role_selector_card(title: str, subtitle: str, icon, selected: bool, on_click):
    return ft.Container(
        expand=True,
        bgcolor=BG_ELEVATED if selected else BG_PANEL,
        border=border_all(1.5 if selected else 1, ACCENT_BLUE if selected else BORDER_COL),
        border_radius=12,
        padding=pad_hv(8, 10),
        on_click=on_click,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=4,
            controls=[
                ft.Icon(icon, size=22, color=ACCENT_BLUE if selected else TEXT_SUB),
                ft.Text(
                    title,
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT_MAIN if selected else TEXT_SUB,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    subtitle,
                    size=10,
                    color=TEXT_MUTED,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        ),
    )


def account_tile(name: str, subtitle: str, selected: bool, on_click):
    return ft.Container(
        bgcolor=BG_ELEVATED if selected else BG_PANEL,
        border=border_all(1.5 if selected else 1, ACCENT_BLUE if selected else BORDER_COL),
        border_radius=12,
        padding=12,
        on_click=on_click,
        content=ft.Row(
            spacing=12,
            controls=[
                ft.Container(
                    width=36,
                    height=36,
                    border_radius=18,
                    bgcolor=ACCENT_PRIMARY if selected else BG_CARD,
                    alignment=center_align(),
                    content=ft.Text(
                        (name[:1] or "?").upper(),
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color="white",
                    ),
                ),
                ft.Column(
                    spacing=2,
                    expand=True,
                    controls=[
                        ft.Text(name, size=14, weight=ft.FontWeight.BOLD, color=TEXT_MAIN),
                        ft.Text(subtitle, size=11, color=TEXT_SUB),
                    ],
                ),
                ft.Icon(
                    ft.Icons.CHECK_CIRCLE if selected else ft.Icons.RADIO_BUTTON_UNCHECKED,
                    color=ACCENT_BLUE if selected else TEXT_MUTED,
                    size=20,
                ),
            ],
        ),
    )