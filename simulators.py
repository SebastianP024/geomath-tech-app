"""
============================================================================
GEOMATH TECH v6.0 — MOTORES DE SIMULACIÓN GEOMÉTRICA E INTERACTIVA
Compatible con Flet 0.80+ (flet.canvas) · Con detección geométrica en vivo
============================================================================
"""

import inspect
import math
import flet as ft
import flet.canvas as cv

_CV_TEXT_PARAMS = set(inspect.signature(cv.Text.__init__).parameters.keys())


def _cv_text(x: float, y: float, text_str: str, size: int = 12, color: str = "#F8FAFC", bold: bool = False):
    style = ft.TextStyle(
        size=size,
        color=color,
        weight=ft.FontWeight.BOLD if bold else ft.FontWeight.NORMAL,
    )
    if "value" in _CV_TEXT_PARAMS:
        return cv.Text(x=x, y=y, value=str(text_str), style=style)
    if "text" in _CV_TEXT_PARAMS:
        return cv.Text(x=x, y=y, text=str(text_str), style=style)
    return cv.Text(x, y, str(text_str), style)


def _stroke(color: str, width: float = 2.0):
    return ft.Paint(color=color, stroke_width=width, style=ft.PaintingStyle.STROKE)


def _fill(color: str):
    return ft.Paint(color=color, style=ft.PaintingStyle.FILL)


def _poly(points: list, fill_color: str = None, stroke_color: str = "#38BDF8", stroke_w: float = 2.0):
    shapes = []
    if not points:
        return shapes
    elements = [cv.Path.MoveTo(points[0][0], points[0][1])]
    for px, py in points[1:]:
        elements.append(cv.Path.LineTo(px, py))
    elements.append(cv.Path.Close())
    if fill_color:
        shapes.append(cv.Path(elements=elements, paint=_fill(fill_color)))
    if stroke_color:
        shapes.append(cv.Path(elements=elements, paint=_stroke(stroke_color, stroke_w)))
    return shapes


def get_sliders_spec(sim_type: str, params: dict) -> list:
    if sim_type in ("triangle", "triangle_inequality", "triangle_sides", "triangle_area"):
        if "a" in params and "b" in params and "c" in params:
            return [
                ("a", "Lado base a", 2, 12, params.get("a", 6), 1),
                ("b", "Lado izquierdo b", 2, 12, params.get("b", 6), 1),
                ("c", "Lado derecho c", 2, 12, params.get("c", 6), 1),
            ]
        return [
            ("base", "Base (u)", 2, 12, params.get("base", 6), 1),
            ("h", "Altura (u)", 2, 8, params.get("h", 4), 1),
        ]
    if sim_type == "number_line":
        return [
            ("start", "Posición inicial", -10, 10, params.get("start", -3), 1),
            ("delta", "Desplazamiento", -10, 10, params.get("delta", 7), 1),
        ]
    if sim_type == "fraction_bar":
        return [
            ("num", "Numerador", 1, 16, params.get("num", 3), 1),
            ("den", "Denominador", 2, 12, params.get("den", 4), 1),
        ]
    if sim_type == "protractor":
        return [
            ("angle", "Abertura (°)", 5, 180, params.get("angle", 60), 5),
        ]
    if sim_type == "grid_area":
        return [
            ("w", "Base (u)", 2, 10, params.get("w", 5), 1),
            ("h", "Altura (u)", 2, 8, params.get("h", 4), 1),
            ("skew", "Inclinación", 0, 3, params.get("skew", 0), 1),
        ]
    if sim_type == "circle_pi":
        return [
            ("r", "Radio r (cm)", 1, 8, params.get("r", 3), 1),
        ]
    if sim_type == "prism_3d":
        return [
            ("l", "Largo (u)", 1, 8, params.get("l", 4), 1),
            ("w", "Ancho (u)", 1, 8, params.get("w", 3), 1),
            ("h", "Alto (u)", 1, 8, params.get("h", 2), 1),
        ]
    if sim_type == "balance_scale":
        return [
            ("coef", "Coeficiente (a)", 1, 5, params.get("coef", 2), 1),
            ("x_val", "Valor de x", 1, 10, params.get("x_val", 4), 1),
            ("extra", "Constante (+b)", 0, 10, params.get("extra", 3), 1),
        ]
    if sim_type == "bar_chart":
        return [
            ("d1", "Dato 1", 1, 12, params.get("d1", 4), 1),
            ("d2", "Dato 2", 1, 12, params.get("d2", 6), 1),
            ("d3", "Dato 3", 1, 12, params.get("d3", 8), 1),
            ("d4", "Dato 4", 1, 12, params.get("d4", 6), 1),
        ]
    if sim_type == "proportion_graph":
        specs = [
            ("k", "Pendiente / razón k", 1, 12, params.get("k", 3), 1),
            ("x", "Valor x", 1, 8, params.get("x", 4), 1),
        ]
        if "b" in params:
            specs.append(("b", "Corte inicial b", 0, 10, params.get("b", 0), 1))
        return specs
    if sim_type == "transform_plane":
        return [
            ("dx", "Traslación X", -4, 4, params.get("dx", 2), 1),
            ("dy", "Traslación Y", -4, 4, params.get("dy", 1), 1),
            ("mode", "Modo (0=Trasl, 1=Refl, 2=Rot)", 0, 2, params.get("mode", 0), 1),
        ]
    if sim_type == "composite_polygon":
        return [
            ("base", "Base (u)", 2, 10, params.get("base", 6), 1),
            ("h_rect", "Altura rectángulo", 1, 6, params.get("h_rect", 3), 1),
            ("h_tri", "Altura triángulo", 1, 6, params.get("h_tri", 4), 1),
        ]
    if sim_type == "pythagoras_trig":
        return [
            ("a", "Cateto a", 2, 12, params.get("a", 3), 1),
            ("b", "Cateto b", 2, 12, params.get("b", 4), 1),
        ]
    if sim_type in ("cartesian", "coordinate_plane"):
        return [
            ("x", "Coordenada X", -6, 6, params.get("x", 3), 1),
            ("y", "Coordenada Y", -5, 5, params.get("y", 2), 1),
        ]
    specs = []
    for k, v in params.items():
        if isinstance(v, (int, float)):
            specs.append((k, k.capitalize(), 1, max(12, int(v) + 5), int(v), 1))
    return specs


def build_canvas_shapes(sim_type: str, params: dict, w: float = 440, h: float = 250) -> list:
    shapes = [
        cv.Rect(x=0, y=0, width=w, height=h, border_radius=12, paint=_fill("#0F172A")),
    ]

    # 1. TRIÁNGULOS CON DETECTOR VIVO DE LADOS, ÁNGULOS Y ALTURA EXTERIOR
    if sim_type in ("triangle", "triangle_inequality", "triangle_sides", "triangle_area") or (
        "a" in params and "b" in params and "c" in params
    ):
        if "a" in params and "b" in params and "c" in params:
            a = max(1, int(params.get("a", 6)))
            b = max(1, int(params.get("b", 6)))
            c = max(1, int(params.get("c", 6)))
            sides = sorted([a, b, c])
            can_close = (sides[0] + sides[1]) > sides[2]

            if can_close:
                cos_A = max(-1.0, min(1.0, (a * a + b * b - c * c) / (2.0 * a * b)))
                cos_B = max(-1.0, min(1.0, (a * a + c * c - b * b) / (2.0 * a * c)))
                cos_C = max(-1.0, min(1.0, (b * b + c * c - a * a) / (2.0 * b * c)))

                ang_A = round(math.degrees(math.acos(cos_A)))
                ang_B = round(math.degrees(math.acos(cos_B)))
                ang_C = max(1, 180 - ang_A - ang_B)

                sin_A = math.sqrt(max(0.0, 1.0 - cos_A * cos_A))
                h_units = b * sin_A

                min_x_u = min(0.0, b * cos_A)
                max_x_u = max(float(a), b * cos_A)
                span_x_u = max(1.0, max_x_u - min_x_u)

                scale_x = (w - 120) / span_x_u
                scale_y = (h - 94) / max(1.0, h_units)
                scale = min(23.0, scale_x, scale_y)

                ox = (w - span_x_u * scale) / 2.0 - min_x_u * scale
                oy = h - 38

                p1 = (ox, oy)
                p2 = (ox + a * scale, oy)
                p3 = (ox + b * cos_A * scale, oy - h_units * scale)

                shapes.extend(_poly([p1, p2, p3], fill_color="#1E3A8A", stroke_color="#38BDF8", stroke_w=2.5))

                # Si la altura cae fuera de la base (triángulo obtusángulo en A o B), dibujar extensión de base
                if p3[0] < p1[0]:
                    shapes.append(cv.Line(p3[0], oy, p1[0], oy, paint=_stroke("#64748B", 1.5)))
                elif p3[0] > p2[0]:
                    shapes.append(cv.Line(p2[0], oy, p3[0], oy, paint=_stroke("#64748B", 1.5)))

                shapes.append(cv.Line(p3[0], p3[1], p3[0], oy, paint=_stroke("#FBBF24", 1.5)))
                for vx, vy in (p1, p2, p3):
                    shapes.append(cv.Circle(vx, vy, 4.5, paint=_fill("#38BDF8")))

                shapes.append(_cv_text((p1[0] + p2[0]) / 2 - 14, oy + 8, f"a = {a}", size=11, color="#94A3B8", bold=True))
                shapes.append(_cv_text((p1[0] + p3[0]) / 2 - 38, (p1[1] + p3[1]) / 2 - 8, f"b = {b}", size=11, color="#38BDF8", bold=True))
                shapes.append(_cv_text((p2[0] + p3[0]) / 2 + 8, (p2[1] + p3[1]) / 2 - 8, f"c = {c}", size=11, color="#34D399", bold=True))

                if a == b == c:
                    side_type = "Equilátero"
                elif a == b or b == c or a == c:
                    side_type = "Isósceles"
                else:
                    side_type = "Escaleno"

                if sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2:
                    ang_type = "Rectángulo"
                elif sides[0] ** 2 + sides[1] ** 2 < sides[2] ** 2:
                    ang_type = "Obtusángulo"
                else:
                    ang_type = "Acutángulo"

                sp = (a + b + c) / 2.0
                area = round(math.sqrt(max(0.0, sp * (sp - a) * (sp - b) * (sp - c))), 2)
                shapes.append(
                    _cv_text(16, 12, f"Detectado: {side_type} {ang_type}   ·   Área ≈ {area} u²", size=12, color="#34D399", bold=True)
                )
                shapes.append(
                    _cv_text(16, 30, f"Ángulos internos: {ang_A}° + {ang_B}° + {ang_C}° = 180°", size=11, color="#FBBF24")
                )
            else:
                scale = min(23.0, (w - 90) / max(a, 1))
                ox = (w - a * scale) / 2.0
                oy = h - 44
                p1 = (ox, oy)
                p2 = (ox + a * scale, oy)
                ang_rad = math.radians(30)
                pb = (ox + b * scale * math.cos(ang_rad), oy - b * scale * math.sin(ang_rad))
                pc = (p2[0] - c * scale * math.cos(ang_rad), oy - c * scale * math.sin(ang_rad))

                shapes.append(cv.Line(p1[0], p1[1], p2[0], p2[1], paint=_stroke("#64748B", 3.5)))
                shapes.append(cv.Line(p1[0], p1[1], pb[0], pb[1], paint=_stroke("#F87171", 3)))
                shapes.append(cv.Line(p2[0], p2[1], pc[0], pc[1], paint=_stroke("#FBBF24", 3)))
                shapes.append(cv.Circle(pb[0], pb[1], 4.5, paint=_fill("#F87171")))
                shapes.append(cv.Circle(pc[0], pc[1], 4.5, paint=_fill("#FBBF24")))

                shapes.append(_cv_text((p1[0] + p2[0]) / 2 - 14, oy + 10, f"a = {a}", size=11, color="#94A3B8", bold=True))
                shapes.append(_cv_text(pb[0] - 12, pb[1] - 20, f"b = {b}", size=11, color="#F87171", bold=True))
                shapes.append(_cv_text(pc[0] - 12, pc[1] - 20, f"c = {c}", size=11, color="#FBBF24", bold=True))
                deficit = sides[2] - (sides[0] + sides[1])
                shapes.append(
                    _cv_text(
                        16,
                        12,
                        f"No alcanza a cerrar: {sides[0]} + {sides[1]} = {sides[0] + sides[1]} ≤ {sides[2]}",
                        size=12,
                        color="#F87171",
                        bold=True,
                    )
                )
                shapes.append(
                    _cv_text(16, 30, f"Los dos lados cortos necesitan superar {sides[2]} (faltan > {deficit} u)", size=11, color="#CBD5E1")
                )
        else:
            base = int(params.get("base", 6))
            bh = int(params.get("h", 4))
            cell = 22
            ox = 80
            oy = h - 38
            p1 = (ox, oy)
            p2 = (ox + base * cell, oy)
            p3 = (ox + (base * cell) / 2, oy - bh * cell)
            # Rectángulo envolvente tenue para mostrar que el triángulo es la mitad
            shapes.append(cv.Rect(ox, oy - bh * cell, base * cell, bh * cell, paint=_stroke("#334155", 1.5)))
            shapes.extend(_poly([p1, p2, p3], fill_color="#065F46", stroke_color="#34D399", stroke_w=2.5))
            shapes.append(cv.Line(p3[0], p3[1], p3[0], oy, paint=_stroke("#FBBF24", 2)))
            area = round((base * bh) / 2, 1)
            shapes.append(_cv_text(18, 12, f"Triángulo = mitad del rectángulo ({base}×{bh} = {base*bh} u²)", size=12, color="#34D399", bold=True))
            shapes.append(_cv_text(18, 30, f"Área del triángulo = ({base} × {bh}) ÷ 2 = {area} u²", size=11, color="#FBBF24"))

    # 2. RECTA NUMÉRICA CON DETECTOR DE DIRECCIÓN Y DISTANCIA AL CERO
    elif sim_type == "number_line":
        start = int(params.get("start", -3))
        delta = int(params.get("delta", 7))
        end_val = start + delta
        cy = h * 0.58
        margin = 28
        span = w - 2 * margin
        min_v, max_v = -12, 12
        step_px = span / (max_v - min_v)

        def to_x(val):
            clamped = max(min_v, min(max_v, val))
            return margin + (clamped - min_v) * step_px

        shapes.append(cv.Line(margin, cy, w - margin, cy, paint=_stroke("#64748B", 2)))
        for v in range(min_v, max_v + 1, 2):
            tx = to_x(v)
            shapes.append(cv.Line(tx, cy - 6, tx, cy + 6, paint=_stroke("#38BDF8" if v == 0 else "#94A3B8", 2 if v == 0 else 1.5)))
            shapes.append(_cv_text(tx - 8, cy + 12, str(v), size=10, color="#38BDF8" if v == 0 else "#94A3B8", bold=(v == 0)))

        x0 = to_x(start)
        x1 = to_x(end_val)
        shapes.append(cv.Line(x0, cy - 28, x1, cy - 28, paint=_stroke("#38BDF8", 3)))
        shapes.append(cv.Circle(x0, cy, 6, paint=_fill("#FBBF24")))
        shapes.append(cv.Circle(x1, cy, 7, paint=_fill("#34D399")))
        dir_txt = "Avanza a la derecha (+)" if delta > 0 else ("Retrocede a la izquierda (-)" if delta < 0 else "Sin desplazamiento")
        shapes.append(_cv_text(16, 12, f"{start} ({delta:+d}) = {end_val}   ·   {dir_txt}", size=12.5, color="#38BDF8", bold=True))
        shapes.append(_cv_text(16, 30, f"Distancia al cero |{end_val}| = {abs(end_val)} unidades", size=11, color="#FBBF24"))

    # 3. FRACCIONES CON DETECTOR DE NÚMERO MIXTO Y SIMPLIFICACIÓN
    elif sim_type == "fraction_bar":
        num = max(1, int(params.get("num", 3)))
        den = max(1, int(params.get("den", 4)))
        pct = round((num / den) * 100, 1)
        g = math.gcd(num, den)
        s_num, s_den = num // g, den // g

        bar_x, bar_y, bar_w, bar_h = 30, 86, w - 60, 54
        total_cells = max(den, num)
        cell_w = bar_w / total_cells
        for i in range(total_cells):
            cx = bar_x + i * cell_w
            filled = i < num
            shapes.append(
                cv.Rect(
                    x=cx + 1,
                    y=bar_y,
                    width=max(2, cell_w - 2),
                    height=bar_h,
                    border_radius=4,
                    paint=_fill("#2563EB" if filled else "#1E293B"),
                )
            )
            shapes.append(
                cv.Rect(
                    x=cx + 1,
                    y=bar_y,
                    width=max(2, cell_w - 2),
                    height=bar_h,
                    border_radius=4,
                    paint=_stroke("#38BDF8" if filled else "#475569", 1.5),
                )
            )
        shapes.append(_cv_text(20, 14, f"Fracción: {num}/{den}   ·   Decimal: {round(num/den, 3)}   ·   {pct}%", size=12.5, color="#38BDF8", bold=True))
        if num < den:
            tipo = "Propia (< 1 unidad)"
        elif num == den:
            tipo = "Unitaria (= 1 unidad completa)"
        else:
            q, r = divmod(num, den)
            mix_str = f"{q} enteros" if r == 0 else f"{q} entero(s) y {r}/{den}"
            tipo = f"Impropia (> 1) → Mixto: {mix_str}"

        simp_txt = f"Simplificada: {s_num}/{s_den}" if g > 1 else "Irreducible"
        shapes.append(_cv_text(20, 160, f"{tipo}   ·   {simp_txt}", size=11.5, color="#FBBF24", bold=True))

    # 4. TRANSPORTADOR DE ÁNGULOS CON COMPLEMENTO Y SUPLEMENTO EN VIVO
    elif sim_type == "protractor":
        ang = max(5, min(180, int(params.get("angle", 60))))
        cx, cy = w * 0.5, h * 0.78
        r = 115
        shapes.append(cv.Arc(cx - r, cy - r, r * 2, r * 2, math.pi, math.pi, use_center=False, paint=_stroke("#475569", 2)))
        shapes.append(cv.Line(cx - r, cy, cx + r, cy, paint=_stroke("#94A3B8", 2)))
        rad = math.radians(ang)
        ex = cx + r * math.cos(rad)
        ey = cy - r * math.sin(rad)
        shapes.append(cv.Line(cx, cy, ex, ey, paint=_stroke("#38BDF8", 3.5)))
        shapes.append(cv.Arc(cx - 38, cy - 38, 76, 76, -rad, rad, use_center=False, paint=_stroke("#FBBF24", 2.5)))
        shapes.append(cv.Circle(cx, cy, 5, paint=_fill("#FBBF24")))
        kind = "Agudo (< 90°)" if ang < 90 else ("Recto (= 90°)" if ang == 90 else ("Obtuso (> 90°)" if ang < 180 else "Llano (= 180°)"))
        comp_txt = f"{90 - ang}°" if ang <= 90 else "No aplica"
        shapes.append(_cv_text(18, 12, f"Abertura: {ang}°   ·   Clasificación: {kind}", size=12.5, color="#38BDF8", bold=True))
        shapes.append(_cv_text(18, 30, f"Complemento (para 90°): {comp_txt}   ·   Suplemento (para 180°): {180 - ang}°", size=11, color="#FBBF24"))

    # 5. CUADRILÁTEROS CON DETECTOR DE CUADRADO / RECTÁNGULO / ROMBOIDE
    elif sim_type == "grid_area":
        bw = int(params.get("w", 5))
        bh = int(params.get("h", 4))
        skew = int(params.get("skew", 0))
        cell = 20
        ox = 80
        oy = h - 38
        p1 = (ox, oy)
        p2 = (ox + bw * cell, oy)
        p3 = (ox + (bw + skew) * cell, oy - bh * cell)
        p4 = (ox + skew * cell, oy - bh * cell)
        shapes.extend(_poly([p1, p2, p3, p4], fill_color="#1D4ED8", stroke_color="#38BDF8", stroke_w=2.5))
        if skew == 0 and bw == bh:
            fig_name = "Cuadrado perfecto"
        elif skew == 0:
            fig_name = "Rectángulo"
        else:
            fig_name = "Romboide (paralelogramo inclinado)"
        shapes.append(_cv_text(18, 12, f"Figura: {fig_name}   ·   Área = {bw} × {bh} = {bw * bh} u²", size=12.5, color="#38BDF8", bold=True))
        if skew == 0:
            shapes.append(_cv_text(18, 30, f"Perímetro = {2 * (bw + bh)} u", size=11, color="#FBBF24"))
        else:
            shapes.append(_cv_text(18, 30, "Al inclinar manteniendo base y altura, el área no cambia", size=11, color="#FBBF24"))

    elif sim_type == "circle_pi":
        r = int(params.get("r", 3))
        cx, cy = w * 0.5, h * 0.56
        px_r = 12 + r * 9
        shapes.append(cv.Circle(cx, cy, px_r, paint=_fill("#1E3A8A")))
        shapes.append(cv.Circle(cx, cy, px_r, paint=_stroke("#38BDF8", 2.5)))
        shapes.append(cv.Line(cx, cy, cx + px_r, cy, paint=_stroke("#FBBF24", 2.5)))
        shapes.append(cv.Circle(cx, cy, 4, paint=_fill("#FBBF24")))
        circ = round(2 * 3.14 * r, 2)
        area = round(3.14 * r * r, 2)
        shapes.append(_cv_text(16, 12, f"Radio r = {r} cm  |  Diámetro d = {2*r} cm", size=12, color="#38BDF8", bold=True))
        shapes.append(_cv_text(16, 30, f"Perímetro L ≈ {circ} cm   ·   Área A ≈ {area} cm²", size=11.5, color="#FBBF24"))

    elif sim_type == "prism_3d":
        l = int(params.get("l", 4))
        bw = int(params.get("w", 3))
        bh = int(params.get("h", 2))
        s = 16
        dx, dy = bw * 8, bw * 6
        ox, oy = 125, h - 42
        lw, lh = l * s, bh * s
        shapes.append(cv.Rect(ox, oy - lh, lw, lh, paint=_fill("#1D4ED8")))
        shapes.append(cv.Rect(ox, oy - lh, lw, lh, paint=_stroke("#38BDF8", 2)))
        top_pts = [(ox, oy - lh), (ox + dx, oy - lh - dy), (ox + lw + dx, oy - lh - dy), (ox + lw, oy - lh)]
        shapes.extend(_poly(top_pts, fill_color="#2563EB", stroke_color="#38BDF8", stroke_w=2))
        side_pts = [(ox + lw, oy - lh), (ox + lw + dx, oy - lh - dy), (ox + lw + dx, oy - dy), (ox + lw, oy)]
        shapes.extend(_poly(side_pts, fill_color="#1E40AF", stroke_color="#38BDF8", stroke_w=2))
        vol = l * bw * bh
        sup = 2 * (l * bw + l * bh + bw * bh)
        kind_3d = "Cubo perfecto" if (l == bw == bh) else "Prisma rectangular"
        shapes.append(_cv_text(18, 12, f"{kind_3d} ({l}×{bw}×{bh})   ·   Volumen = {vol} u³", size=12.5, color="#38BDF8", bold=True))
        shapes.append(_cv_text(18, 30, f"Área de la base = {l * bw} u²   ·   Área superficial total = {sup} u²", size=11, color="#FBBF24"))

    elif sim_type == "balance_scale":
        coef = int(params.get("coef", 2))
        x_val = int(params.get("x_val", 4))
        extra = int(params.get("extra", 3))
        total = coef * x_val + extra
        cx = w * 0.5
        shapes.append(cv.Line(cx, 85, cx, 195, paint=_stroke("#64748B", 4)))
        shapes.append(cv.Line(70, 105, w - 70, 105, paint=_stroke("#38BDF8", 3)))
        shapes.append(cv.Rect(65, 72, 115, 30, border_radius=6, paint=_fill("#1E3A8A")))
        shapes.append(_cv_text(78, 79, f"{coef}x + {extra}", size=13, color="#38BDF8", bold=True))
        shapes.append(cv.Rect(w - 180, 72, 115, 30, border_radius=6, paint=_fill("#065F46")))
        shapes.append(_cv_text(w - 145, 79, str(total), size=13, color="#34D399", bold=True))
        shapes.append(_cv_text(18, 16, f"Equilibrio: {coef}x + {extra} = {total}   →   x = ({total} - {extra}) ÷ {coef} = {x_val}", size=12, color="#FBBF24", bold=True))

    elif sim_type == "bar_chart":
        vals = [int(params.get("d1", 4)), int(params.get("d2", 6)), int(params.get("d3", 8)), int(params.get("d4", 6))]
        mean_v = round(sum(vals) / 4, 2)
        s_vals = sorted(vals)
        med_v = round((s_vals[1] + s_vals[2]) / 2, 2)
        base_y = h - 34
        for idx, v in enumerate(vals):
            bx = 70 + idx * 84
            bh = v * 12
            shapes.append(cv.Rect(bx, base_y - bh, 46, bh, border_radius=6, paint=_fill("#2563EB")))
            shapes.append(_cv_text(bx + 16, base_y - bh - 18, str(v), size=12, color="#38BDF8", bold=True))
            shapes.append(_cv_text(bx + 12, base_y + 6, f"D{idx+1}", size=11, color="#94A3B8"))
        shapes.append(_cv_text(18, 14, f"Media = {mean_v}   ·   Mediana = {med_v}   ·   Rango = {max(vals)-min(vals)}", size=12, color="#FBBF24", bold=True))

    elif sim_type == "proportion_graph":
        k = int(params.get("k", 3))
        xv = int(params.get("x", 4))
        inv = int(params.get("inv", 0))
        b_val = int(params.get("b", 0))
        yv = round(k / xv, 2) if inv else (k * xv + b_val)
        ox, oy = 48, h - 32
        shapes.append(cv.Line(ox, 36, ox, oy, paint=_stroke("#64748B", 2)))
        shapes.append(cv.Line(ox, oy, w - 24, oy, paint=_stroke("#64748B", 2)))
        pts = []
        for xi in range(1, 9):
            yi = (k / xi) if inv else (k * xi + b_val)
            px = ox + xi * 42
            py = max(42, oy - min(155, yi * 4))
            pts.append((px, py))
            if xi == xv:
                shapes.append(cv.Circle(px, py, 6, paint=_fill("#FBBF24")))
        for i in range(len(pts) - 1):
            shapes.append(cv.Line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], paint=_stroke("#38BDF8", 2.5)))
        if inv:
            mode_lbl = f"Inversa: y = {k}/x"
        elif b_val == 0:
            mode_lbl = f"Proporcional directa: y = {k}x"
        else:
            mode_lbl = f"Función afín creciente: y = {k}x + {b_val}"
        shapes.append(_cv_text(18, 12, f"{mode_lbl}   |   Para x = {xv} → y = {yv}", size=12.5, color="#38BDF8", bold=True))

    elif sim_type == "transform_plane":
        dx = int(params.get("dx", 2))
        dy = int(params.get("dy", 1))
        mode = int(params.get("mode", 0))
        cx, cy = w * 0.5, h * 0.56
        s = 16
        shapes.append(cv.Line(20, cy, w - 20, cy, paint=_stroke("#475569", 1.5)))
        shapes.append(cv.Line(cx, 34, cx, h - 16, paint=_stroke("#475569", 1.5)))
        orig = [(1, 1), (3, 1), (1, 3)]
        if mode == 0:
            trans = [(px + dx, py + dy) for px, py in orig]
            lbl = f"Traslación ({dx:+d}, {dy:+d}): conserva forma y tamaño"
        elif mode == 1:
            trans = [(-px, py) for px, py in orig]
            lbl = "Reflexión respecto al eje Y: invierte signo de X (-x, y)"
        else:
            trans = [(-py, px) for px, py in orig]
            lbl = "Rotación 90° antihoraria: (-y, x)"
        shapes.extend(_poly([(cx + x * s, cy - y * s) for x, y in orig], fill_color="#1E3A8A", stroke_color="#38BDF8", stroke_w=2))
        shapes.extend(_poly([(cx + x * s, cy - y * s) for x, y in trans], fill_color="#065F46", stroke_color="#34D399", stroke_w=2))
        shapes.append(_cv_text(18, 12, lbl, size=12, color="#FBBF24", bold=True))

    elif sim_type == "composite_polygon":
        base = int(params.get("base", 6))
        hr = int(params.get("h_rect", 3))
        ht = int(params.get("h_tri", 4))
        s = 18
        ox, oy = 105, h - 32
        rw, rh, th = base * s, hr * s, ht * s
        shapes.append(cv.Rect(ox, oy - rh, rw, rh, paint=_fill("#1D4ED8")))
        shapes.append(cv.Rect(ox, oy - rh, rw, rh, paint=_stroke("#38BDF8", 2)))
        tri_pts = [(ox, oy - rh), (ox + rw, oy - rh), (ox + rw / 2, oy - rh - th)]
        shapes.extend(_poly(tri_pts, fill_color="#065F46", stroke_color="#34D399", stroke_w=2))
        a_rect = base * hr
        a_tri = round((base * ht) / 2, 1)
        shapes.append(_cv_text(16, 12, f"A_rect = {a_rect} + A_tri = {a_tri}  →  Total = {a_rect + a_tri} u²", size=12, color="#38BDF8", bold=True))

    elif sim_type == "pythagoras_trig":
        a = int(params.get("a", 3))
        b = int(params.get("b", 4))
        c = round(math.hypot(a, b), 2)
        s = 13
        ox, oy = 130, h - 36
        p1 = (ox, oy)
        p2 = (ox + b * s, oy)
        p3 = (ox, oy - a * s)
        shapes.extend(_poly([p1, p2, p3], fill_color="#1E3A8A", stroke_color="#38BDF8", stroke_w=2.5))
        shapes.append(_cv_text(16, 14, f"Catetos: a = {a}, b = {b}   →   Hipotenusa c = {c}", size=13, color="#38BDF8", bold=True))

    elif sim_type in ("cartesian", "coordinate_plane"):
        px_v = int(params.get("x", 3))
        py_v = int(params.get("y", 2))
        cx, cy = w * 0.5, h * 0.55
        s = 16
        shapes.append(cv.Line(24, cy, w - 24, cy, paint=_stroke("#64748B", 1.5)))
        shapes.append(cv.Line(cx, 34, cx, h - 16, paint=_stroke("#64748B", 1.5)))
        gx = cx + px_v * s
        gy = cy - py_v * s
        shapes.append(cv.Line(gx, cy, gx, gy, paint=_stroke("#38BDF8", 1.5)))
        shapes.append(cv.Line(cx, gy, gx, gy, paint=_stroke("#38BDF8", 1.5)))
        shapes.append(cv.Circle(gx, gy, 6, paint=_fill("#FBBF24")))
        quad = (
            "Cuadrante I (+, +)"
            if px_v > 0 and py_v > 0
            else (
                "Cuadrante II (-, +)"
                if px_v < 0 and py_v > 0
                else (
                    "Cuadrante III (-, -)"
                    if px_v < 0 and py_v < 0
                    else ("Cuadrante IV (+, -)" if px_v > 0 and py_v < 0 else "Sobre un eje")
                )
            )
        )
        shapes.append(_cv_text(18, 12, f"Punto P({px_v}, {py_v})   ·   {quad}", size=12.5, color="#38BDF8", bold=True))

    return shapes