"""Procedural Gothic Nocturne UI, Particle, Evidence Icon, and Ren'Py GUI Skin Generator.
Target resolution: 1920x1080.
Palette:
  Obsidian Base:   #0B0E17
  Deep Slate Blue: #121829
  Gilded Gold:     #D4AF6A / #F0D28A / #8C6E39
  Glass Ice Cyan:  #7FD8E8 / #C2F3FC
  Crimson Accent:  #A82840 / #D6405C
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
import shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(r"C:\Users\Seven\Desktop\模型测试\nocturne-of-glass-bells")
UI_DIR = ROOT / "game" / "images" / "ui"
ORNAMENTS_DIR = UI_DIR / "ornaments"
WITCH_DIR = UI_DIR / "witch"
ITEMS_DIR = ROOT / "game" / "images" / "items"
GUI_DIR = ROOT / "game" / "gui"
RAW_DIR = ROOT / "raw_renders"

for d in [
    UI_DIR,
    ORNAMENTS_DIR,
    WITCH_DIR,
    ITEMS_DIR,
    RAW_DIR,
    GUI_DIR,
    GUI_DIR / "overlay",
    GUI_DIR / "button",
    GUI_DIR / "bar",
    GUI_DIR / "scrollbar",
    GUI_DIR / "slider",
]:
    d.mkdir(parents=True, exist_ok=True)

# Palette tuples
OBSIDIAN = (11, 14, 23)
SLATE_BLUE = (18, 25, 42)
GOLD = (212, 175, 106)
GOLD_BRIGHT = (242, 212, 142)
GOLD_DARK = (132, 102, 52)
CYAN = (127, 216, 232)
CYAN_BRIGHT = (205, 246, 255)
CRIMSON = (168, 40, 64)
CRIMSON_BRIGHT = (224, 68, 96)
IVORY = (240, 236, 226)


def make_gradient_rgba(w: int, h: int, top_rgba, bot_rgba, horiz_edge_fade: float = 0.0) -> Image.Image:
    """Create smooth vertical RGBA gradient with optional horizontal edge transparency."""
    y = np.linspace(0.0, 1.0, h)[:, None]
    top = np.array(top_rgba, dtype=np.float32)
    bot = np.array(bot_rgba, dtype=np.float32)
    arr = top * (1.0 - y) + bot * y
    arr = np.broadcast_to(arr[:, None, :], (h, w, 4)).copy()
    if horiz_edge_fade > 0.0:
        x = np.linspace(-1.0, 1.0, w)[None, :]
        edge = np.clip((1.0 - np.abs(x)) / horiz_edge_fade, 0.0, 1.0)
        # smoothstep
        edge = edge * edge * (3.0 - 2.0 * edge)
        arr[:, :, 3] *= edge
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")


def chamfer_points(x0: float, y0: float, x1: float, y1: float, c: float) -> list[tuple[float, float]]:
    return [
        (x0 + c, y0),
        (x1 - c, y0),
        (x1, y0 + c),
        (x1, y1 - c),
        (x1 - c, y1),
        (x0 + c, y1),
        (x0, y1 - c),
        (x0, y0 + c),
    ]


def draw_diamond(draw: ImageDraw.ImageDraw, cx: float, cy: float, rx: float, ry: float, fill=None, outline=None, width: int = 1):
    pts = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
    draw.polygon(pts, fill=fill, outline=outline)
    if outline and width > 1:
        draw.line(pts + [pts[0]], fill=outline, width=width)


def draw_star_4(draw: ImageDraw.ImageDraw, cx: float, cy: float, r_outer: float, r_inner: float, fill):
    pts = []
    for i in range(8):
        ang = i * math.pi / 4.0 - math.pi / 2.0
        r = r_outer if i % 2 == 0 else r_inner
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def draw_tuning_fork_ornament(draw: ImageDraw.ImageDraw, cx: float, cy: float, scale: float, color, horizontal: bool = True):
    """Draw a delicate gothic tuning-fork & diamond filigree motif."""
    s = scale
    if horizontal:
        # stem + U-prongs pointing left or right? Symmetrical double-diamond + prongs
        draw.line([(cx - 18 * s, cy), (cx + 18 * s, cy)], fill=color, width=max(1, int(2 * s)))
        draw_diamond(draw, cx, cy, 6 * s, 6 * s, fill=color)
        draw.arc([cx - 12 * s, cy - 8 * s, cx + 12 * s, cy + 8 * s], 0, 360, fill=color, width=max(1, int(1.5 * s)))
    else:
        draw.line([(cx, cy - 18 * s), (cx, cy + 18 * s)], fill=color, width=max(1, int(2 * s)))
        draw_diamond(draw, cx, cy, 6 * s, 6 * s, fill=color)


def draw_gothic_corner(draw: ImageDraw.ImageDraw, x: float, y: float, dx: int, dy: int, size: float, gold_col, cyan_col, w: int = 2):
    """Draw an intricate gothic pointed-arch corner filigree with diamond & tuning-fork tips."""
    s = size
    # L-bracket with pointed tip
    p1 = (x + dx * s, y)
    p0 = (x, y)
    p2 = (x, y + dy * s)
    draw.line([p1, p0, p2], fill=gold_col, width=w)
    # Inner chamfered arch curve
    inner = (x + dx * s * 0.28, y + dy * s * 0.28)
    draw.line([(x + dx * s * 0.72, y), inner, (x, y + dy * s * 0.72)], fill=gold_col, width=max(1, w - 1))
    # Corner jewel diamond
    draw_diamond(draw, x + dx * s * 0.18, y + dy * s * 0.18, s * 0.14, s * 0.14, fill=cyan_col, outline=gold_col, width=1)
    # Filigree prong tips
    draw_diamond(draw, x + dx * s, y, s * 0.08, s * 0.08, fill=gold_col)
    draw_diamond(draw, x, y + dy * s, s * 0.08, s * 0.08, fill=gold_col)


def add_glow_layer(base: Image.Image, draw_fn, blur_radius: float = 8.0) -> Image.Image:
    """Premultiplied-then-unpremultiplied Gaussian glow so transparent edges never darken/gray out."""
    glow = Image.new("RGBA", base.size, (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    draw_fn(gdraw)
    arr = np.array(glow, dtype=np.float32)
    a = arr[:, :, 3:4] / 255.0
    premul = np.concatenate([arr[:, :, :3] * a, arr[:, :, 3:4]], axis=2)
    # Blur each channel via PIL for speed
    blurred_ch = []
    for c in range(4):
        ch_img = Image.fromarray(np.clip(premul[:, :, c], 0, 255).astype(np.uint8), "L")
        ch_blur = ch_img.filter(ImageFilter.GaussianBlur(blur_radius))
        blurred_ch.append(np.array(ch_blur, dtype=np.float32))
    ba = np.maximum(blurred_ch[3], 1e-4)
    rgb = np.stack([
        np.clip(blurred_ch[0] * (255.0 / ba), 0, 255),
        np.clip(blurred_ch[1] * (255.0 / ba), 0, 255),
        np.clip(blurred_ch[2] * (255.0 / ba), 0, 255),
    ], axis=2)
    out_arr = np.concatenate([rgb, np.clip(blurred_ch[3], 0, 255)[:, :, None]], axis=2).astype(np.uint8)
    return Image.alpha_composite(base, Image.fromarray(out_arr, "RGBA"))


def composite_draw(base: Image.Image, draw_fn) -> Image.Image:
    """Draw onto a transparent overlay and alpha-composite onto base so semi-transparent strokes blend cleanly."""
    ov = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(ov))
    return Image.alpha_composite(base, ov)


def generate_textbox():
    """1920x290 ornate baroque obsidian textbox: subtle gilded musical stave watermark, rose filigree corners, twin-winged tuning fork pendant."""
    S = 2
    W, H = 1920 * S, 290 * S
    mx, my_top, my_bot = 80 * S, 26 * S, 20 * S
    # Gothic pointed-arch subtle crown at top center
    box = [
        (mx + 26 * S, my_top),
        (W * 0.5 - 120 * S, my_top),
        (W * 0.5, my_top - 10 * S),
        (W * 0.5 + 120 * S, my_top),
        (W - mx - 26 * S, my_top),
        (W - mx, my_top + 24 * S),
        (W - mx, H - my_bot - 22 * S),
        (W - mx - 24 * S, H - my_bot),
        (mx + 24 * S, H - my_bot),
        (mx, H - my_bot - 22 * S),
        (mx, my_top + 24 * S),
    ]

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(box, fill=255)

    # Translucent stained-glass obsidian-indigo body (center alpha ~0.58, subtle bottom anchor)
    yy, xx = np.mgrid[0:H, 0:W]
    xn = xx / float(W)
    yn = yy / float(H)
    edge_x = np.clip((1.0 - np.abs(xn * 2.0 - 1.0)) / 0.05, 0.0, 1.0)
    edge_x = edge_x * edge_x * (3.0 - 2.0 * edge_x)
    g_arr = np.zeros((H, W, 4), dtype=np.float32)
    # Subtle jewel-tone stained-glass ambiance: cyan tint left -> plum indigo mid -> deep crimson hint right
    g_arr[:, :, 0] = 10 + 18 * np.clip((xn - 0.55) / 0.45, 0.0, 1.0) + 6 * (1.0 - yn)
    g_arr[:, :, 1] = 14 + 18 * np.clip((0.45 - xn) / 0.45, 0.0, 1.0) * (1.0 - yn)
    g_arr[:, :, 2] = 34 + 14 * np.sin(xn * math.pi)
    base_alpha = 136.0 + 22.0 * yn  # 0.53 -> 0.62 translucent stained glass
    # Center radiant glow
    cx, cy = W * 0.5, my_top + 24 * S
    dist = np.sqrt(((xx - cx) / (W * 0.44)) ** 2 + ((yy - cy) / (H * 0.88)) ** 2)
    sheen = np.clip(1.0 - dist, 0.0, 1.0) ** 2.2
    g_arr[:, :, 0] += sheen * 16
    g_arr[:, :, 1] += sheen * 32
    g_arr[:, :, 2] += sheen * 46
    # Diagonal glass refraction streaks for crystal texture
    diag = np.sin((xn * 4.2 + yn * 1.4) * math.pi * 2.0)
    streak = np.clip((diag - 0.72) / 0.28, 0.0, 1.0) ** 1.5
    g_arr[:, :, 0] += streak * 20
    g_arr[:, :, 1] += streak * 32
    g_arr[:, :, 2] += streak * 44
    g_arr[:, :, 3] = (base_alpha + sheen * 10.0 + streak * 12.0) * edge_x
    grad = Image.fromarray(np.clip(g_arr, 0, 255).astype(np.uint8), "RGBA")

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # Outer rim shadow only so center stained-glass stays genuinely translucent (0.56~0.64)
    ImageDraw.Draw(shadow).polygon(box, outline=(4, 4, 14, 125), width=18 * S)
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(10 * S)))

    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body.paste(grad, (0, 0), mask)
    img = Image.alpha_composite(img, body)

    # Subtle faint gilded musical stave & notes watermark across stained glass
    def draw_stave_watermark(dr):
        stave_y0 = my_top + 88 * S
        for k in range(5):
            sy = stave_y0 + k * 14 * S
            dr.line([(mx + 140 * S, sy), (W - mx - 140 * S, sy)], fill=(242, 203, 120, 32), width=max(1, S))
        note_positions = [
            (0.24, 1), (0.29, 3), (0.35, 2), (0.42, 0), (0.58, 2),
            (0.64, 4), (0.71, 1), (0.77, 2), (0.82, 3),
        ]
        for xf, line_i in note_positions:
            nx = int(W * xf)
            ny = int(stave_y0 + line_i * 14 * S)
            dr.ellipse([nx - 8 * S, ny - 6 * S, nx + 8 * S, ny + 6 * S], fill=(242, 203, 120, 36))
            dr.line([(nx + 7 * S, ny), (nx + 7 * S, ny - 42 * S)], fill=(242, 203, 120, 36), width=2 * S)
            dr.line([(nx + 7 * S, ny - 42 * S), (nx + 21 * S, ny - 34 * S)], fill=(92, 235, 255, 34), width=2 * S)
        for xf in (0.18, 0.50, 0.86):
            bx = int(W * xf)
            dr.line([(bx, stave_y0 - 6 * S), (bx, stave_y0 + 62 * S)], fill=(92, 235, 255, 28), width=2 * S)
        # Diagonal crystal glass facet hairlines
        dr.line([(mx + 220 * S, my_top + 6 * S), (mx + 120 * S, H - my_bot - 6 * S)], fill=(255, 255, 255, 22), width=max(1, S))
        dr.line([(W - mx - 240 * S, my_top + 6 * S), (W - mx - 340 * S, H - my_bot - 6 * S)], fill=(255, 255, 255, 18), width=max(1, S))

    img = composite_draw(img, draw_stave_watermark)

    # Jewel-tone prismatic top & bottom luminous glass edge (Ice Cyan #5CEBFF -> Gold #F2CB78 -> Crimson #E02A58)
    prism_strip = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ps_arr = np.zeros((H, W, 4), dtype=np.float32)
    t_x = np.clip((xn - (mx / W)) / (1.0 - 2.0 * (mx / W)), 0.0, 1.0)
    pr = np.where(t_x < 0.5, 92 * (1 - t_x * 2) + 242 * (t_x * 2), 242 * (1 - (t_x - 0.5) * 2) + 224 * ((t_x - 0.5) * 2))
    pg = np.where(t_x < 0.5, 235 * (1 - t_x * 2) + 203 * (t_x * 2), 203 * (1 - (t_x - 0.5) * 2) + 42 * ((t_x - 0.5) * 2))
    pb = np.where(t_x < 0.5, 255 * (1 - t_x * 2) + 120 * (t_x * 2), 120 * (1 - (t_x - 0.5) * 2) + 88 * ((t_x - 0.5) * 2))
    edge_mask = Image.new("L", (W, H), 0)
    ed = ImageDraw.Draw(edge_mask)
    ed.line([(mx + 42 * S, my_top + 2 * S), (W * 0.5 - 120 * S, my_top + 2 * S),
             (W * 0.5, my_top - 8 * S), (W * 0.5 + 120 * S, my_top + 2 * S),
             (W - mx - 42 * S, my_top + 2 * S)], fill=235, width=3 * S)
    ed.line([(mx + 56 * S, H - my_bot - 2 * S), (W - mx - 56 * S, H - my_bot - 2 * S)], fill=215, width=3 * S)
    ps_arr[:, :, 0] = pr
    ps_arr[:, :, 1] = pg
    ps_arr[:, :, 2] = pb
    ps_arr[:, :, 3] = np.array(edge_mask, dtype=np.float32)
    prism_strip = Image.fromarray(np.clip(ps_arr, 0, 255).astype(np.uint8), "RGBA")
    img = Image.alpha_composite(img, prism_strip)

    # Outer jewel-tone glow
    def draw_cyan_rim(d):
        d.line([(mx + 90 * S, my_top + 2 * S), (W * 0.45, my_top + 2 * S)], fill=(92, 235, 255, 165), width=4 * S)
        d.line([(W * 0.55, my_top + 2 * S), (W - mx - 90 * S, my_top + 2 * S)], fill=(224, 42, 88, 165), width=4 * S)
        draw_star_4(d, W // 2, my_top - 10 * S, 18 * S, 4 * S, (180, 245, 255, 220))
        draw_star_4(d, W // 2, H - my_bot, 14 * S, 4 * S, (242, 212, 142, 190))

    img = add_glow_layer(img, draw_cyan_rim, blur_radius=7 * S)

    draw = ImageDraw.Draw(img)
    # Double gold gothic pointed-arch borders
    draw.polygon(box, outline=GOLD + (235,), width=2 * S)
    inner_box = chamfer_points(mx + 8 * S, my_top + 8 * S, W - mx - 8 * S, H - my_bot - 8 * S, 18 * S)
    draw.polygon(inner_box, outline=GOLD_DARK + (175,), width=max(1, S))

    # Four-corner rose lace filigree (cyan tint left, crimson tint right)
    def draw_rose_corner(cx_p, cy_p, dx, dy, gem_col):
        draw_gothic_corner(draw, cx_p, cy_p, dx, dy, 40 * S, GOLD_BRIGHT + (240,), gem_col, w=2 * S)
        rx, ry = cx_p + dx * 20 * S, cy_p + dy * 20 * S
        for a_deg in (0, 60, 120, 180, 240, 300):
            ar = math.radians(a_deg)
            px, py = rx + 8 * S * math.cos(ar), ry + 8 * S * math.sin(ar)
            draw.ellipse([px - 5 * S, py - 5 * S, px + 5 * S, py + 5 * S], outline=GOLD + (205,), width=max(1, S))
        draw.arc([rx - 22 * S, ry - 22 * S, rx + 22 * S, ry + 22 * S], 0, 360, fill=GOLD_DARK + (165,), width=max(1, S))

    c_off_x, c_off_y = mx + 18 * S, my_top + 18 * S
    c_off_x2, c_off_y2 = W - mx - 18 * S, H - my_bot - 18 * S
    draw_rose_corner(c_off_x, c_off_y, 1, 1, (92, 235, 255, 235))
    draw_rose_corner(c_off_x2, c_off_y, -1, 1, (224, 42, 88, 235))
    draw_rose_corner(c_off_x, c_off_y2, 1, -1, (92, 235, 255, 235))
    draw_rose_corner(c_off_x2, c_off_y2, -1, -1, (224, 42, 88, 235))

    # Top center pointed-arch crest
    draw_star_4(draw, W // 2, my_top - 10 * S, 12 * S, 3 * S, CYAN_BRIGHT + (245,))
    draw_diamond(draw, W // 2 - 48 * S, my_top, 9 * S, 4 * S, fill=GOLD_BRIGHT + (225,))
    draw_diamond(draw, W // 2 + 48 * S, my_top, 9 * S, 4 * S, fill=GOLD_BRIGHT + (225,))

    # Bottom-center symmetrical twin-winged tuning-fork pendant
    pcx, pcy = W // 2, H - my_bot
    for sign in (-1, 1):
        wing = [
            (pcx + sign * 12 * S, pcy - 2 * S),
            (pcx + sign * 86 * S, pcy - 10 * S),
            (pcx + sign * 64 * S, pcy + 2 * S),
            (pcx + sign * 48 * S, pcy + 6 * S),
            (pcx + sign * 24 * S, pcy + 8 * S),
        ]
        draw.polygon(wing, fill=(38, 30, 20, 235), outline=GOLD_BRIGHT + (245,), width=2 * S)
        draw.line([(pcx + sign * 18 * S, pcy), (pcx + sign * 68 * S, pcy - 5 * S)], fill=CYAN + (200,), width=max(1, S))
    # Mini tuning fork at exact center bottom lock
    draw.line([(pcx, pcy + 2 * S), (pcx, pcy + 14 * S)], fill=GOLD_BRIGHT + (255,), width=2 * S)
    draw.arc([pcx - 7 * S, pcy - 6 * S, pcx + 7 * S, pcy + 4 * S], 0, 180, fill=CYAN_BRIGHT + (245,), width=2 * S)
    draw.line([(pcx - 6 * S, pcy - 1 * S), (pcx - 6 * S, pcy - 13 * S)], fill=CYAN_BRIGHT + (245,), width=2 * S)
    draw.line([(pcx + 6 * S, pcy - 1 * S), (pcx + 6 * S, pcy - 13 * S)], fill=CYAN_BRIGHT + (245,), width=2 * S)
    draw_diamond(draw, pcx, pcy, 6 * S, 6 * S, fill=GOLD_BRIGHT + (255,), outline=CYAN_BRIGHT + (255,), width=max(1, S))

    out = img.resize((1920, 290), Image.Resampling.LANCZOS)
    out.save(UI_DIR / "textbox_bg.png")
    out.save(GUI_DIR / "textbox.png")


def generate_namebox():
    """420x68 translucent jewel-tone crimson-gold-cyan beveled gothic nameplate."""
    S = 2
    W, H = 420 * S, 68 * S
    pad_x, pad_y = 10 * S, 6 * S
    poly = chamfer_points(pad_x, pad_y, W - pad_x, H - pad_y, 14 * S)

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).polygon(poly, outline=(6, 4, 16, 130), width=10 * S)
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(5 * S)))

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    yy, xx = np.mgrid[0:H, 0:W]
    xn = xx / float(W)
    yn = yy / float(H)
    nb_arr = np.zeros((H, W, 4), dtype=np.float32)
    # Translucent indigo-plum glass with warm crimson left blush & ice-cyan right tint
    nb_arr[:, :, 0] = 36 * (1 - xn) + 14 * xn
    nb_arr[:, :, 1] = 14 * (1 - xn) + 26 * xn
    nb_arr[:, :, 2] = 44 * (1 - xn) + 52 * xn
    nb_arr[:, :, 3] = 178 + 18 * yn
    grad = Image.fromarray(np.clip(nb_arr, 0, 255).astype(np.uint8), "RGBA")
    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body.paste(grad, (0, 0), mask)
    img = Image.alpha_composite(img, body)

    # Jewel-tone gradient border (Crimson #E02A58 -> Gold #F2CB78 -> Ice Cyan #5CEBFF)
    rmask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(rmask).polygon(poly, outline=255, width=3 * S)
    rim_arr = np.zeros((H, W, 4), dtype=np.float32)
    rim_arr[:, :, 0] = np.where(xn < 0.5, 224 * (1 - xn * 2) + 242 * (xn * 2), 242 * (1 - (xn - 0.5) * 2) + 92 * ((xn - 0.5) * 2))
    rim_arr[:, :, 1] = np.where(xn < 0.5, 42 * (1 - xn * 2) + 203 * (xn * 2), 203 * (1 - (xn - 0.5) * 2) + 235 * ((xn - 0.5) * 2))
    rim_arr[:, :, 2] = np.where(xn < 0.5, 88 * (1 - xn * 2) + 120 * (xn * 2), 120 * (1 - (xn - 0.5) * 2) + 255 * ((xn - 0.5) * 2))
    rim_arr[:, :, 3] = np.array(rmask, dtype=np.float32)
    img = Image.alpha_composite(img, Image.fromarray(np.clip(rim_arr, 0, 255).astype(np.uint8), "RGBA"))

    def _nb_detail(draw):
        inner = chamfer_points(pad_x + 5 * S, pad_y + 5 * S, W - pad_x - 5 * S, H - pad_y - 5 * S, 11 * S)
        draw.polygon(inner, outline=(242, 203, 120, 155), width=max(1, S))
        # Left crimson rose diamond, right ice cyan star
        draw_diamond(draw, pad_x + 22 * S, H // 2, 6 * S, 8 * S, fill=(224, 42, 88, 240), outline=GOLD_BRIGHT + (255,), width=max(1, S))
        draw_star_4(draw, W - pad_x - 22 * S, H // 2, 9 * S, 3 * S, (92, 235, 255, 245))
    img = composite_draw(img, _nb_detail)

    out = img.resize((420, 68), Image.Resampling.LANCZOS)
    out.save(UI_DIR / "namebox_bg.png")
    out.save(GUI_DIR / "namebox.png")


def generate_choice_buttons():
    """980x78 jewel-tone contrast gothic stained-glass choice buttons (idle & hover)."""
    S = 2
    W, H = 980 * S, 78 * S
    for state in ("idle", "hover"):
        pad_x, pad_y = 14 * S, 8 * S
        poly = chamfer_points(pad_x, pad_y, W - pad_x, H - pad_y, 20 * S)
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))

        if state == "hover":
            def glow_fn(d):
                d.polygon(poly, outline=(92, 235, 255, 225), width=8 * S)
                d.line([(pad_x + 40 * S, H // 2), (W - pad_x - 40 * S, H // 2)], fill=(224, 42, 88, 175), width=14 * S)
            img = add_glow_layer(img, glow_fn, blur_radius=8.5 * S)

        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).polygon(poly, fill=255)
        yy, xx = np.mgrid[0:H, 0:W]
        xn = xx / float(W)
        yn = yy / float(H)
        c_arr = np.zeros((H, W, 4), dtype=np.float32)
        if state == "idle":
            # Translucent midnight indigo glass (alpha ~166)
            c_arr[:, :, 0] = 14 + 10 * (1 - yn)
            c_arr[:, :, 1] = 18 + 14 * (1 - yn)
            c_arr[:, :, 2] = 44 + 12 * np.sin(xn * math.pi)
            c_arr[:, :, 3] = 166 + 14 * yn
        else:
            # Bold crimson velvet -> twilight indigo jewel contrast (alpha ~224)
            c_arr[:, :, 0] = 74 * (1 - np.abs(xn * 2 - 1) * 0.55) + 18 * yn
            c_arr[:, :, 1] = 14 + 26 * np.abs(xn * 2 - 1)
            c_arr[:, :, 2] = 38 + 38 * np.abs(xn * 2 - 1)
            c_arr[:, :, 3] = 224 + 14 * (1 - yn)
        grad = Image.fromarray(np.clip(c_arr, 0, 255).astype(np.uint8), "RGBA")

        body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        body.paste(grad, (0, 0), mask)
        img = Image.alpha_composite(img, body)

        def _draw_choice_rim(draw):
            if state == "idle":
                draw.polygon(poly, outline=(212, 175, 106, 220), width=2 * S)
                inner = chamfer_points(pad_x + 6 * S, pad_y + 6 * S, W - pad_x - 6 * S, H - pad_y - 6 * S, 15 * S)
                draw.polygon(inner, outline=(92, 235, 255, 155), width=max(1, S))
                # Left crimson diamond + right cyan star
                draw_diamond(draw, pad_x + 36 * S, H // 2, 8 * S, 8 * S, fill=(224, 42, 88, 220), outline=GOLD + (230,), width=max(1, S))
                draw_star_4(draw, W - pad_x - 36 * S, H // 2, 10 * S, 3 * S, (92, 235, 255, 220))
            else:
                draw.polygon(poly, outline=(92, 235, 255, 255), width=3 * S)
                inner = chamfer_points(pad_x + 6 * S, pad_y + 6 * S, W - pad_x - 6 * S, H - pad_y - 6 * S, 15 * S)
                draw.polygon(inner, outline=(242, 203, 120, 240), width=2 * S)
                # Twin glowing gold stars & crimson-cyan edge wings
                draw_star_4(draw, pad_x + 36 * S, H // 2, 13 * S, 3.6 * S, (242, 203, 120, 255))
                draw_star_4(draw, pad_x + 36 * S, H // 2, 7 * S, 1.8 * S, (255, 255, 255, 255))
                draw_star_4(draw, W - pad_x - 36 * S, H // 2, 13 * S, 3.6 * S, (92, 235, 255, 255))
                draw_star_4(draw, W - pad_x - 36 * S, H // 2, 7 * S, 1.8 * S, (255, 255, 255, 255))
                draw.line([(pad_x + 56 * S, H // 2), (pad_x + 98 * S, H // 2)], fill=(242, 203, 120, 230), width=2 * S)
                draw.line([(W - pad_x - 56 * S, H // 2), (W - pad_x - 98 * S, H // 2)], fill=(92, 235, 255, 230), width=2 * S)
        img = composite_draw(img, _draw_choice_rim)

        out = img.resize((980, 78), Image.Resampling.LANCZOS)
        out.save(UI_DIR / f"choice_{state}.png")
        out.save(GUI_DIR / "button" / f"choice_{state}_background.png")


def generate_generic_buttons():
    """320x62 general UI buttons (idle, hover, selected) + Ren'Py button skins."""
    S = 2
    W, H = 320 * S, 62 * S
    for state in ("idle", "hover", "selected", "insensitive"):
        pad_x, pad_y = 6 * S, 5 * S
        poly = chamfer_points(pad_x, pad_y, W - pad_x, H - pad_y, 12 * S)
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if state in ("hover", "selected"):
            glow_col = CYAN + (200,) if state == "hover" else GOLD_BRIGHT + (190,)
            img = add_glow_layer(img, lambda d: d.polygon(poly, outline=glow_col, width=6 * S), blur_radius=6 * S)

        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).polygon(poly, fill=255)
        if state == "idle":
            grad = make_gradient_rgba(W, H, (16, 22, 38, 225), (10, 14, 24, 235))
            b_col, in_col, pip_col = GOLD_DARK + (225,), (70, 90, 120, 120), GOLD + (180,)
        elif state == "hover":
            grad = make_gradient_rgba(W, H, (28, 52, 78, 240), (14, 26, 46, 245))
            b_col, in_col, pip_col = GOLD_BRIGHT + (255,), CYAN_BRIGHT + (220,), CYAN_BRIGHT + (255,)
        elif state == "selected":
            grad = make_gradient_rgba(W, H, (48, 36, 28, 240), (24, 18, 22, 245))
            b_col, in_col, pip_col = GOLD_BRIGHT + (255,), CYAN + (200,), GOLD_BRIGHT + (255,)
        else:
            grad = make_gradient_rgba(W, H, (16, 18, 26, 140), (10, 12, 18, 150))
            b_col, in_col, pip_col = (90, 82, 70, 120), (60, 66, 78, 80), (90, 90, 95, 110)

        body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        body.paste(grad, (0, 0), mask)
        img = Image.alpha_composite(img, body)
        draw = ImageDraw.Draw(img)
        draw.polygon(poly, outline=b_col, width=2 * S)
        inner = chamfer_points(pad_x + 4 * S, pad_y + 4 * S, W - pad_x - 4 * S, H - pad_y - 4 * S, 9 * S)
        draw.polygon(inner, outline=in_col, width=1 * S)
        draw_diamond(draw, pad_x + 18 * S, H // 2, 4 * S, 5 * S, fill=pip_col)
        draw_diamond(draw, W - pad_x - 18 * S, H // 2, 4 * S, 5 * S, fill=pip_col)

        out = img.resize((320, 62), Image.Resampling.LANCZOS)
        if state in ("idle", "hover", "selected"):
            out.save(UI_DIR / f"btn_{state}.png")
        if state == "idle":
            out.save(GUI_DIR / "button" / "idle_background.png")
            out.save(GUI_DIR / "button" / "quick_idle_background.png")
        elif state == "hover":
            out.save(GUI_DIR / "button" / "hover_background.png")
            out.save(GUI_DIR / "button" / "quick_hover_background.png")
        elif state == "selected":
            out.save(GUI_DIR / "button" / "selected_idle_background.png")
            out.save(GUI_DIR / "button" / "selected_hover_background.png")
        elif state == "insensitive":
            out.save(GUI_DIR / "button" / "insensitive_background.png")


def generate_panel_dark():
    """1400x840 gothic obsidian gold-filigree main panel + smaller 9-slice frame."""
    W, H = 1400, 840
    mx, my = 18, 18
    poly = chamfer_points(mx, my, W - mx, H - my, 28)

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).polygon(poly, fill=(0, 0, 0, 200))
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(12)))

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    grad = make_gradient_rgba(W, H, (14, 19, 32, 238), (8, 10, 18, 245))
    # Subtle rose-window radial sheen in center
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.sqrt(((xx - W * 0.5) / (W * 0.45)) ** 2 + ((yy - H * 0.42) / (H * 0.48)) ** 2)
    glow_m = np.clip(1.0 - dist, 0.0, 1.0) ** 2.2
    arr = np.array(grad, dtype=np.float32)
    arr[:, :, 0] += glow_m * 14
    arr[:, :, 1] += glow_m * 24
    arr[:, :, 2] += glow_m * 36
    grad = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")

    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body.paste(grad, (0, 0), mask)
    img = Image.alpha_composite(img, body)

    # Subtle faint concentric geometric rosette watermark inside panel (alpha-composited!)
    def draw_watermark(dr):
        for r in (160, 240, 320):
            dr.ellipse([W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r], outline=(127, 216, 232, 26), width=1)
        for k in range(12):
            ang = k * math.pi / 6
            dr.line([(W // 2 + 120 * math.cos(ang), H // 2 + 120 * math.sin(ang)),
                     (W // 2 + 320 * math.cos(ang), H // 2 + 320 * math.sin(ang))], fill=(212, 175, 106, 24), width=1)
        dr.line([(mx + 140, my + 2), (W - mx - 140, my + 2)], fill=CYAN + (165,), width=2)

    img = composite_draw(img, draw_watermark)
    draw = ImageDraw.Draw(img)
    draw.polygon(poly, outline=GOLD + (235,), width=3)
    inner = chamfer_points(mx + 10, my + 10, W - mx - 10, H - my - 10, 22)
    draw.polygon(inner, outline=GOLD_DARK + (190,), width=1)

    draw_gothic_corner(draw, mx + 22, my + 22, 1, 1, 46, GOLD_BRIGHT + (240,), CYAN + (220,), w=2)
    draw_gothic_corner(draw, W - mx - 22, my + 22, -1, 1, 46, GOLD_BRIGHT + (240,), CYAN + (220,), w=2)
    draw_gothic_corner(draw, mx + 22, H - my - 22, 1, -1, 46, GOLD_BRIGHT + (240,), CYAN + (220,), w=2)
    draw_gothic_corner(draw, W - mx - 22, H - my - 22, -1, -1, 46, GOLD_BRIGHT + (240,), CYAN + (220,), w=2)
    draw_star_4(draw, W // 2, my, 12, 4, CYAN_BRIGHT + (230,))
    draw_diamond(draw, W // 2, H - my, 10, 6, fill=GOLD + (220,))

    img.save(UI_DIR / "panel_dark.png")

    # Also build clean 9-slice gui/frame.png (320x320) & gui/confirm_frame.png (760x360)
    for out_name, fw, fh in [("frame.png", 320, 320), ("confirm_frame.png", 760, 360)]:
        fimg = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        fpoly = chamfer_points(8, 8, fw - 8, fh - 8, 16)
        fmask = Image.new("L", (fw, fh), 0)
        ImageDraw.Draw(fmask).polygon(fpoly, fill=255)
        fgrad = make_gradient_rgba(fw, fh, (15, 20, 34, 240), (9, 12, 20, 246))
        fimg.paste(fgrad, (0, 0), fmask)
        fd = ImageDraw.Draw(fimg)
        fd.polygon(fpoly, outline=GOLD + (235,), width=2)
        fd.polygon(chamfer_points(14, 14, fw - 14, fh - 14, 12), outline=GOLD_DARK + (170,), width=1)
        draw_gothic_corner(fd, 20, 20, 1, 1, 24, GOLD_BRIGHT + (225,), CYAN + (200,), w=2)
        draw_gothic_corner(fd, fw - 20, 20, -1, 1, 24, GOLD_BRIGHT + (225,), CYAN + (200,), w=2)
        draw_gothic_corner(fd, 20, fh - 20, 1, -1, 24, GOLD_BRIGHT + (225,), CYAN + (200,), w=2)
        draw_gothic_corner(fd, fw - 20, fh - 20, -1, -1, 24, GOLD_BRIGHT + (225,), CYAN + (200,), w=2)
        fimg.save(GUI_DIR / out_name)


def generate_evidence_cards():
    """360x140 evidence card frames (idle & hover)."""
    S = 2
    W, H = 360 * S, 140 * S
    for state in ("idle", "hover"):
        pad = 8 * S
        poly = chamfer_points(pad, pad, W - pad, H - pad, 14 * S)
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if state == "hover":
            img = add_glow_layer(img, lambda d: d.polygon(poly, outline=CYAN + (210,), width=7 * S), blur_radius=7 * S)
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).polygon(poly, fill=255)
        grad = make_gradient_rgba(
            W, H,
            (22, 30, 48, 232) if state == "idle" else (28, 46, 70, 242),
            (11, 15, 25, 242),
        )
        body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        body.paste(grad, (0, 0), mask)
        img = Image.alpha_composite(img, body)
        draw = ImageDraw.Draw(img)
        draw.polygon(poly, outline=(GOLD if state == "idle" else GOLD_BRIGHT) + (235,), width=2 * S)
        draw.polygon(chamfer_points(pad + 5 * S, pad + 5 * S, W - pad - 5 * S, H - pad - 5 * S, 10 * S),
                     outline=(GOLD_DARK if state == "idle" else CYAN_BRIGHT) + (180,), width=1 * S)
        # Left square icon bezel
        sq = chamfer_points(pad + 14 * S, pad + 14 * S, pad + 110 * S, H - pad - 14 * S, 8 * S)
        draw.polygon(sq, fill=(8, 11, 19, 220), outline=GOLD + (200,), width=2 * S)
        draw_diamond(draw, W - pad - 16 * S, pad + 16 * S, 5 * S, 5 * S, fill=CYAN + (220,) if state == "hover" else GOLD + (160,))

        img.resize((360, 140), Image.Resampling.LANCZOS).save(UI_DIR / f"evidence_card_{state}.png")


def generate_hotspots():
    """110x110 investigation hotspot compass ring & checked gold seal."""
    S = 3
    W, H = 110 * S, 110 * S
    cx, cy = W // 2, H // 2

    # 1. hotspot_ring.png (glowing cyan compass)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    def glow_ring(d):
        d.ellipse([cx - 38 * S, cy - 38 * S, cx + 38 * S, cy + 38 * S], outline=CYAN + (230,), width=5 * S)
        d.ellipse([cx - 12 * S, cy - 12 * S, cx + 12 * S, cy + 12 * S], fill=CYAN_BRIGHT + (210,))
    img = add_glow_layer(img, glow_ring, blur_radius=6 * S)
    d = ImageDraw.Draw(img)
    d.ellipse([cx - 38 * S, cy - 38 * S, cx + 38 * S, cy + 38 * S], outline=CYAN_BRIGHT + (245,), width=2 * S)
    d.ellipse([cx - 28 * S, cy - 28 * S, cx + 28 * S, cy + 28 * S], outline=GOLD_BRIGHT + (210,), width=2 * S)
    for k in range(4):
        ang = k * math.pi / 2
        px, py = cx + 40 * S * math.cos(ang), cy + 40 * S * math.sin(ang)
        draw_diamond(d, px, py, 6 * S, 6 * S, fill=GOLD_BRIGHT + (255,), outline=CYAN_BRIGHT + (255,), width=1 * S)
    draw_star_4(d, cx, cy, 14 * S, 4 * S, CYAN_BRIGHT + (245,))
    img.resize((110, 110), Image.Resampling.LANCZOS).save(UI_DIR / "hotspot_ring.png")

    # 2. hotspot_checked.png (warm gold seal)
    img2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img2 = add_glow_layer(img2, lambda dr: dr.ellipse([cx - 34 * S, cy - 34 * S, cx + 34 * S, cy + 34 * S], outline=GOLD + (170,), width=4 * S), blur_radius=5 * S)
    d2 = ImageDraw.Draw(img2)
    d2.ellipse([cx - 32 * S, cy - 32 * S, cx + 32 * S, cy + 32 * S], fill=(22, 18, 14, 175), outline=GOLD_BRIGHT + (235,), width=2 * S)
    d2.ellipse([cx - 24 * S, cy - 24 * S, cx + 24 * S, cy + 24 * S], outline=GOLD_DARK + (190,), width=1 * S)
    # Crisp check mark inside
    d2.line([(cx - 12 * S, cy + 1 * S), (cx - 3 * S, cy + 10 * S), (cx + 14 * S, cy - 10 * S)], fill=GOLD_BRIGHT + (255,), width=4 * S)
    img2.resize((110, 110), Image.Resampling.LANCZOS).save(UI_DIR / "hotspot_checked.png")


def generate_scale_parts():
    """Generate scale_beam.png (640x160), scale_pan.png (150x180), scale_pillar.png (160x360)."""
    S = 2

    # 1. scale_beam.png (640x160)
    W, H = 640 * S, 160 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cx, cy = W // 2, int(H * 0.54)
    img = add_glow_layer(img, lambda d: draw_star_4(d, cx, cy, 22 * S, 6 * S, CYAN + (220,)), blur_radius=7 * S)
    d = ImageDraw.Draw(img)
    # Ornate arched beam wings
    beam_pts = [
        (36 * S, cy - 6 * S),
        (cx - 80 * S, cy - 18 * S),
        (cx, cy - 32 * S),
        (cx + 80 * S, cy - 18 * S),
        (W - 36 * S, cy - 6 * S),
        (W - 28 * S, cy + 4 * S),
        (cx + 85 * S, cy + 2 * S),
        (cx, cy + 16 * S),
        (cx - 85 * S, cy + 2 * S),
        (28 * S, cy + 4 * S),
    ]
    d.polygon(beam_pts, fill=(44, 34, 22, 245), outline=GOLD_BRIGHT + (255,), width=3 * S)
    # Central spire pointer above fulcrum
    d.polygon([(cx, 12 * S), (cx + 12 * S, cy - 26 * S), (cx - 12 * S, cy - 26 * S)], fill=GOLD + (250,), outline=GOLD_BRIGHT + (255,), width=2 * S)
    # Filigree inner rib
    d.line([(48 * S, cy - 2 * S), (cx - 40 * S, cy - 8 * S), (cx + 40 * S, cy - 8 * S), (W - 48 * S, cy - 2 * S)], fill=GOLD_BRIGHT + (200,), width=2 * S)
    # Fulcrum crystal jewel
    draw_diamond(d, cx, cy - 4 * S, 16 * S, 16 * S, fill=CYAN_BRIGHT + (245,), outline=GOLD_BRIGHT + (255,), width=2 * S)
    # End hooks
    for hx in (34 * S, W - 34 * S):
        d.ellipse([hx - 10 * S, cy - 4 * S, hx + 10 * S, cy + 16 * S], outline=GOLD_BRIGHT + (255,), width=3 * S)
        draw_diamond(d, hx, cy - 8 * S, 7 * S, 7 * S, fill=GOLD_BRIGHT + (255,))
    img.resize((640, 160), Image.Resampling.LANCZOS).save(UI_DIR / "scale_beam.png")

    # 2. scale_pan.png (150x180)
    W, H = 150 * S, 180 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    top_x, top_y = W // 2, 10 * S
    rim_y = H - 46 * S
    # Hanging chains
    d.ellipse([top_x - 8 * S, top_y - 4 * S, top_x + 8 * S, top_y + 12 * S], outline=GOLD_BRIGHT + (255,), width=2 * S)
    d.line([(top_x, top_y + 10 * S), (16 * S, rim_y)], fill=GOLD + (235,), width=2 * S)
    d.line([(top_x, top_y + 10 * S), (W - 16 * S, rim_y)], fill=GOLD + (235,), width=2 * S)
    d.line([(top_x, top_y + 10 * S), (top_x, rim_y + 4 * S)], fill=GOLD_DARK + (190,), width=2 * S)
    # Gothic dish/pan
    dish = [(10 * S, rim_y), (W - 10 * S, rim_y), (W - 26 * S, rim_y + 24 * S), (top_x, rim_y + 34 * S), (26 * S, rim_y + 24 * S)]
    d.polygon(dish, fill=(18, 26, 44, 235), outline=GOLD_BRIGHT + (255,), width=3 * S)
    d.line([(16 * S, rim_y + 3 * S), (W - 16 * S, rim_y + 3 * S)], fill=CYAN + (200,), width=2 * S)
    draw_diamond(d, top_x, rim_y + 34 * S, 6 * S, 8 * S, fill=GOLD_BRIGHT + (255,))
    img.resize((150, 180), Image.Resampling.LANCZOS).save(UI_DIR / "scale_pan.png")

    # 3. scale_pillar.png (160x360)
    W, H = 160 * S, 360 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cx = W // 2
    img = add_glow_layer(img, lambda dr: draw_diamond(dr, cx, int(H * 0.44), 18 * S, 32 * S, fill=CYAN + (180,)), blur_radius=8 * S)
    d = ImageDraw.Draw(img)
    # Pedestal base
    base_pts = [(16 * S, H - 16 * S), (W - 16 * S, H - 16 * S), (W - 28 * S, H - 52 * S), (28 * S, H - 52 * S)]
    d.polygon(base_pts, fill=(24, 20, 22, 245), outline=GOLD_BRIGHT + (245,), width=3 * S)
    d.polygon([(34 * S, H - 52 * S), (W - 34 * S, H - 52 * S), (cx + 18 * S, H - 90 * S), (cx - 18 * S, H - 90 * S)],
              fill=(36, 28, 22, 245), outline=GOLD + (235,), width=2 * S)
    # Central spire shaft
    d.polygon([(cx - 14 * S, H - 90 * S), (cx + 14 * S, H - 90 * S), (cx + 9 * S, 54 * S), (cx - 9 * S, 54 * S)],
              fill=(30, 26, 28, 245), outline=GOLD + (240,), width=2 * S)
    # Top gothic cradle finial
    d.polygon([(cx, 12 * S), (cx + 22 * S, 54 * S), (cx - 22 * S, 54 * S)], fill=(48, 36, 24, 245), outline=GOLD_BRIGHT + (255,), width=2 * S)
    draw_diamond(d, cx, int(H * 0.44), 12 * S, 24 * S, fill=CYAN_BRIGHT + (225,), outline=GOLD_BRIGHT + (255,), width=2 * S)
    img.resize((160, 360), Image.Resampling.LANCZOS).save(UI_DIR / "scale_pillar.png")


def generate_glass_bells():
    """180x260 translucent stained-glass gothic bell in 3 states: idle, glow, active."""
    S = 3
    W, H = 180 * S, 260 * S
    cx = W // 2

    bell_poly = [
        (cx - 14 * S, 64 * S),
        (cx + 14 * S, 64 * S),
        (cx + 34 * S, 86 * S),
        (cx + 42 * S, 134 * S),
        (cx + 62 * S, 188 * S),
        (cx + 70 * S, 206 * S),
        (cx - 70 * S, 206 * S),
        (cx - 62 * S, 188 * S),
        (cx - 42 * S, 134 * S),
        (cx - 34 * S, 86 * S),
    ]

    for state in ("idle", "glow", "active"):
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))

        if state in ("glow", "active"):
            def bloom_fn(dr):
                if state == "active":
                    dr.ellipse([cx - 82 * S, 80 * S, cx + 82 * S, 238 * S], outline=CYAN_BRIGHT + (220,), width=8 * S)
                    dr.polygon(bell_poly, fill=(140, 235, 250, 175))
                else:
                    dr.polygon(bell_poly, fill=(110, 205, 230, 115))
            img = add_glow_layer(img, bloom_fn, blur_radius=(14 if state == "active" else 10) * S)

        # Bell glass fill
        glass = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glass)
        fill_col = {
            "idle": (88, 162, 192, 135),
            "glow": (122, 214, 238, 175),
            "active": (185, 245, 255, 215),
        }[state]
        gd.polygon(bell_poly, fill=fill_col)

        # Inner specular vertical glass highlights
        gd.polygon([
            (cx - 22 * S, 84 * S),
            (cx - 10 * S, 84 * S),
            (cx - 28 * S, 198 * S),
            (cx - 46 * S, 198 * S),
        ], fill=(230, 252, 255, 110 if state == "idle" else 170))
        gd.polygon([
            (cx + 18 * S, 96 * S),
            (cx + 26 * S, 96 * S),
            (cx + 46 * S, 196 * S),
            (cx + 36 * S, 196 * S),
        ], fill=(212, 175, 106, 65 if state == "idle" else 120))
        img = Image.alpha_composite(img, glass)

        d = ImageDraw.Draw(img)
        # Crown suspension chain & gold finial
        d.line([(cx, 0), (cx, 38 * S)], fill=GOLD + (230,), width=3 * S)
        d.ellipse([cx - 12 * S, 36 * S, cx + 12 * S, 60 * S], outline=GOLD_BRIGHT + (255,), width=3 * S)
        d.rectangle([cx - 18 * S, 56 * S, cx + 18 * S, 66 * S], fill=GOLD + (245,), outline=GOLD_BRIGHT + (255,), width=1 * S)

        # Crystal clapper inside & hanging below skirt
        d.line([(cx, 110 * S), (cx, 218 * S)], fill=GOLD_BRIGHT + (220,), width=2 * S)
        draw_diamond(d, cx, 224 * S, 10 * S, 14 * S,
                     fill=(CYAN_BRIGHT if state != "idle" else CYAN) + (245,),
                     outline=GOLD_BRIGHT + (255,), width=2 * S)

        # Bell outline & gothic etched bands
        outline_col = GOLD_BRIGHT + (240,) if state != "active" else (255, 244, 210, 255)
        d.polygon(bell_poly, outline=outline_col, width=3 * S)
        d.line([(cx - 56 * S, 184 * S), (cx + 56 * S, 184 * S)], fill=GOLD_BRIGHT + (210,), width=2 * S)
        d.line([(cx - 38 * S, 128 * S), (cx + 38 * S, 128 * S)], fill=CYAN_BRIGHT + (180,), width=1 * S)
        draw_star_4(d, cx, 154 * S, 14 * S, 4 * S, GOLD_BRIGHT + (240,))

        if state == "active":
            # Soundwave resonance arcs
            for rr in (76 * S, 92 * S):
                d.arc([cx - rr, 140 * S - rr * 0.5, cx + rr, 140 * S + rr * 0.5], 150, 210, fill=CYAN_BRIGHT + (210,), width=2 * S)
                d.arc([cx - rr, 140 * S - rr * 0.5, cx + rr, 140 * S + rr * 0.5], -30, 30, fill=CYAN_BRIGHT + (210,), width=2 * S)

        img.resize((180, 260), Image.Resampling.LANCZOS).save(UI_DIR / f"bell_{state}.png")


def generate_prism_frame():
    """1680x540 synesthesia acoustic waveform prism observation frame."""
    W, H = 1680, 540
    mx, my = 20, 20
    poly = chamfer_points(mx, my, W - mx, H - my, 26)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img = add_glow_layer(img, lambda d: d.polygon(poly, outline=CYAN + (190,), width=8), blur_radius=10)

    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    grad = make_gradient_rgba(W, H, (8, 14, 26, 205), (5, 9, 17, 218))
    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body.paste(grad, (0, 0), mask)
    img = Image.alpha_composite(img, body)

    def draw_grid(dr):
        for gx in range(mx + 80, W - mx, 80):
            dr.line([(gx, my + 16), (gx, H - my - 16)], fill=(127, 216, 232, 34), width=1)
        for gy in range(my + 50, H - my, 50):
            dr.line([(mx + 16, gy), (W - mx - 16, gy)], fill=(127, 216, 232, 34), width=1)
        dr.line([(mx + 24, H // 2), (W - mx - 24, H // 2)], fill=(127, 216, 232, 95), width=2)
        for tx in range(mx + 60, W - mx - 50, 20):
            tick_h = 12 if (tx - mx) % 100 == 0 else 6
            dr.line([(tx, my + 8), (tx, my + 8 + tick_h)], fill=GOLD + (185,), width=1)
            dr.line([(tx, H - my - 8), (tx, H - my - 8 - tick_h)], fill=GOLD + (185,), width=1)

    img = composite_draw(img, draw_grid)
    d = ImageDraw.Draw(img)

    d.polygon(poly, outline=CYAN_BRIGHT + (225,), width=3)
    d.polygon(chamfer_points(mx + 8, my + 8, W - mx - 8, H - my - 8, 20), outline=GOLD + (200,), width=1)
    draw_gothic_corner(d, mx + 18, my + 18, 1, 1, 38, GOLD_BRIGHT + (240,), CYAN_BRIGHT + (235,), w=2)
    draw_gothic_corner(d, W - mx - 18, my + 18, -1, 1, 38, GOLD_BRIGHT + (240,), CYAN_BRIGHT + (235,), w=2)
    draw_gothic_corner(d, mx + 18, H - my - 18, 1, -1, 38, GOLD_BRIGHT + (240,), CYAN_BRIGHT + (235,), w=2)
    draw_gothic_corner(d, W - mx - 18, H - my - 18, -1, -1, 38, GOLD_BRIGHT + (240,), CYAN_BRIGHT + (235,), w=2)

    img.save(UI_DIR / "prism_frame.png")


def generate_particles():
    """Snow (48x48), Glass Shard (64x64), Gold Dust (40x40)."""
    # 1. particle_snow.png (48x48)
    S = 3
    W = 48 * S
    yy, xx = np.mgrid[0:W, 0:W]
    cx = W / 2.0
    r = np.sqrt((xx - cx) ** 2 + (yy - cx) ** 2) / (W * 0.45)
    halo = np.clip(1.0 - r, 0.0, 1.0) ** 2.2
    core = np.clip(1.0 - r * 2.2, 0.0, 1.0) ** 1.5
    arr = np.zeros((W, W, 4), dtype=np.float32)
    arr[:, :, 0] = 225 + 30 * core
    arr[:, :, 1] = 245 + 10 * core
    arr[:, :, 2] = 255
    arr[:, :, 3] = np.clip(halo * 200 + core * 220, 0, 255)
    snow = Image.fromarray(arr.astype(np.uint8), "RGBA")
    sd = ImageDraw.Draw(snow)
    for k in range(6):
        ang = k * math.pi / 3
        sd.line([(cx, cx), (cx + 15 * S * math.cos(ang), cx + 15 * S * math.sin(ang))], fill=(255, 255, 255, 190), width=1 * S)
    snow.resize((48, 48), Image.Resampling.LANCZOS).save(UI_DIR / "particle_snow.png")

    # 2. particle_shard.png (64x64)
    W = 64 * S
    shard = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    pts = [(28 * S, 6 * S), (50 * S, 24 * S), (38 * S, 58 * S), (14 * S, 36 * S)]
    shard = add_glow_layer(shard, lambda d: d.polygon(pts, outline=CYAN + (170,), width=4 * S), blur_radius=4 * S)
    d = ImageDraw.Draw(shard)
    d.polygon(pts, fill=(175, 238, 250, 165), outline=CYAN_BRIGHT + (245,), width=2 * S)
    d.polygon([(28 * S, 6 * S), (38 * S, 30 * S), (14 * S, 36 * S)], fill=(235, 252, 255, 195))
    d.line([(28 * S, 6 * S), (38 * S, 58 * S)], fill=GOLD_BRIGHT + (160,), width=1 * S)
    shard.resize((64, 64), Image.Resampling.LANCZOS).save(UI_DIR / "particle_shard.png")

    # 3. particle_gold_dust.png (40x40)
    W = 40 * S
    yy, xx = np.mgrid[0:W, 0:W]
    cx = W / 2.0
    r = np.sqrt((xx - cx) ** 2 + (yy - cx) ** 2) / (W * 0.45)
    halo = np.clip(1.0 - r, 0.0, 1.0) ** 2.6
    arr = np.zeros((W, W, 4), dtype=np.float32)
    arr[:, :, 0] = 248
    arr[:, :, 1] = 216
    arr[:, :, 2] = 140
    arr[:, :, 3] = np.clip(halo * 245, 0, 255)
    dust = Image.fromarray(arr.astype(np.uint8), "RGBA")
    draw_star_4(ImageDraw.Draw(dust), cx, cx, 11 * S, 2.5 * S, (255, 246, 210, 240))
    dust.resize((40, 40), Image.Resampling.LANCZOS).save(UI_DIR / "particle_gold_dust.png")

    # 4. particle_rose_petal.png (52x52): dark velvet crimson rose petal with gilded rim highlight
    S = 3
    W = 52 * S
    petal = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    # Sculpted curved petal polygon
    p_pts = [
        (26 * S, 6 * S), (38 * S, 11 * S), (45 * S, 24 * S),
        (41 * S, 38 * S), (28 * S, 47 * S), (15 * S, 41 * S),
        (9 * S, 26 * S), (15 * S, 13 * S), (23 * S, 10 * S),
    ]
    pm = Image.new("L", (W, W), 0)
    ImageDraw.Draw(pm).polygon(p_pts, fill=255)
    yy, xx = np.mgrid[0:W, 0:W]
    grad_p = np.zeros((W, W, 4), dtype=np.float32)
    t_y = yy / float(W)
    t_x = xx / float(W)
    grad_p[:, :, 0] = 132 + 98 * (1 - t_y) + 22 * (1 - t_x)
    grad_p[:, :, 1] = 16 + 34 * (1 - t_y)
    grad_p[:, :, 2] = 42 + 48 * (1 - t_y)
    grad_p[:, :, 3] = 235
    p_body = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    p_body.paste(Image.fromarray(np.clip(grad_p, 0, 255).astype(np.uint8), "RGBA"), (0, 0), pm)
    petal = add_glow_layer(petal, lambda d: d.polygon(p_pts, fill=(224, 42, 88, 120)), blur_radius=3 * S)
    petal = Image.alpha_composite(petal, p_body)
    def _petal_veins(d):
        d.line(p_pts + [p_pts[0]], fill=(242, 203, 120, 175), width=max(2, int(1.3 * S)))
        d.line([(26 * S, 45 * S), (25 * S, 16 * S)], fill=(255, 160, 180, 115), width=max(1, S))
        d.line([(26 * S, 36 * S), (37 * S, 20 * S)], fill=(255, 160, 180, 95), width=max(1, S))
        d.line([(25 * S, 35 * S), (15 * S, 21 * S)], fill=(255, 160, 180, 95), width=max(1, S))
    petal = composite_draw(petal, _petal_veins)
    petal.resize((52, 52), Image.Resampling.LANCZOS).save(UI_DIR / "particle_rose_petal.png")

    # 5. particle_music_note.png (44x44): luminous ice-cyan & gold beamed eighth-note mote
    W = 44 * S
    note = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    def _note_shape(d, col_main, col_acc, w_extra=0):
        d.ellipse([7 * S, 27 * S, 19 * S, 37 * S], fill=col_main)
        d.ellipse([23 * S, 24 * S, 35 * S, 34 * S], fill=col_main)
        d.line([(18 * S, 31 * S), (18 * S, 10 * S)], fill=col_acc, width=(3 + w_extra) * S)
        d.line([(34 * S, 28 * S), (34 * S, 7 * S)], fill=col_acc, width=(3 + w_extra) * S)
        d.polygon([(17 * S, 9 * S), (35 * S, 6 * S), (35 * S, 12 * S), (17 * S, 15 * S)], fill=col_acc)
    note = add_glow_layer(note, lambda d: _note_shape(d, (92, 235, 255, 200), (242, 203, 120, 200), w_extra=1), blur_radius=4 * S)
    note = composite_draw(note, lambda d: _note_shape(d, (165, 246, 255, 255), (246, 218, 148, 255)))
    note.resize((44, 44), Image.Resampling.LANCZOS).save(UI_DIR / "particle_music_note.png")

    # 6. particle_prism_shard.png (48x48): cyan/crimson/phantom-violet refracting shard
    W = 48 * S
    ps = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    tri_cyan = [(24 * S, 4 * S), (42 * S, 21 * S), (22 * S, 25 * S)]
    tri_lilac = [(24 * S, 4 * S), (22 * S, 25 * S), (9 * S, 24 * S)]
    tri_crim = [(9 * S, 24 * S), (22 * S, 25 * S), (24 * S, 44 * S)]
    tri_hi = [(22 * S, 25 * S), (42 * S, 21 * S), (24 * S, 44 * S)]
    ps = add_glow_layer(ps, lambda d: d.polygon([(24 * S, 4 * S), (42 * S, 21 * S), (24 * S, 44 * S), (9 * S, 24 * S)], outline=(92, 235, 255, 195), width=4 * S), blur_radius=4 * S)
    def _prism_facets(d):
        d.polygon(tri_cyan, fill=(92, 235, 255, 195))
        d.polygon(tri_lilac, fill=(185, 124, 255, 195))
        d.polygon(tri_crim, fill=(224, 42, 88, 185))
        d.polygon(tri_hi, fill=(215, 246, 255, 205))
        d.polygon([(24 * S, 4 * S), (42 * S, 21 * S), (24 * S, 44 * S), (9 * S, 24 * S)], outline=(242, 203, 120, 230), width=max(1, S))
    ps = composite_draw(ps, _prism_facets)
    ps.resize((48, 48), Image.Resampling.LANCZOS).save(UI_DIR / "particle_prism_shard.png")

    # 7. particle_witch_spark.png (40x40): dual crimson-cyan tiny 4-point magic spark
    W = 40 * S
    sp = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    sp = add_glow_layer(sp, lambda d: draw_star_4(d, W / 2, W / 2, 16 * S, 4 * S, (92, 235, 255, 230)), blur_radius=4 * S)
    def _spark_core(d):
        draw_star_4(d, W / 2, W / 2, 15 * S, 3.2 * S, (92, 235, 255, 245))
        draw_star_4(d, W / 2, W / 2, 10 * S, 2.2 * S, (224, 42, 88, 235))
        draw_star_4(d, W / 2, W / 2, 6 * S, 1.4 * S, (255, 248, 232, 255))
    sp = composite_draw(sp, _spark_core)
    sp.resize((40, 40), Image.Resampling.LANCZOS).save(UI_DIR / "particle_witch_spark.png")


def generate_vignette():
    """1920x1080 dark gothic cinematic vignette."""
    W, H = 1920, 1080
    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W * 0.5) / (W * 0.55)
    ny = (yy - H * 0.5) / (H * 0.55)
    dist = np.sqrt(nx * nx + ny * ny)
    alpha = np.clip((dist - 0.52) / 0.72, 0.0, 1.0)
    alpha = (alpha * alpha * (3.0 - 2.0 * alpha)) * 218.0
    arr = np.zeros((H, W, 4), dtype=np.uint8)
    arr[:, :, 0] = 5
    arr[:, :, 1] = 7
    arr[:, :, 2] = 13
    arr[:, :, 3] = alpha.astype(np.uint8)
    Image.fromarray(arr, "RGBA").save(UI_DIR / "vignette_dark.png")


def generate_logo_crest():
    """520x220 St. Cecilia Glass Belfry gilded crest (belfry spire + crossed tuning forks + crescent moon)."""
    S = 3
    W, H = 520 * S, 220 * S
    cx, cy = W // 2, H // 2 + 8 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    def glow_crest(d):
        d.ellipse([cx - 64 * S, cy - 64 * S, cx + 64 * S, cy + 64 * S], outline=CYAN + (190,), width=5 * S)
        draw_star_4(d, cx, cy - 18 * S, 36 * S, 7 * S, GOLD_BRIGHT + (210,))
    img = add_glow_layer(img, glow_crest, blur_radius=8 * S)

    d = ImageDraw.Draw(img)
    # Sweeping outer acanthus/gothic wing arcs
    d.arc([cx - 210 * S, cy - 70 * S, cx + 210 * S, cy + 75 * S], 15, 165, fill=GOLD + (235,), width=3 * S)
    d.arc([cx - 175 * S, cy - 55 * S, cx + 175 * S, cy + 60 * S], 195, 345, fill=GOLD_DARK + (210,), width=2 * S)

    # Central medallion ring
    d.ellipse([cx - 66 * S, cy - 66 * S, cx + 66 * S, cy + 66 * S], fill=(12, 16, 28, 220), outline=GOLD_BRIGHT + (255,), width=3 * S)
    d.ellipse([cx - 56 * S, cy - 56 * S, cx + 56 * S, cy + 56 * S], outline=CYAN + (210,), width=2 * S)

    # Crescent moon inside upper medallion
    d.ellipse([cx - 34 * S, cy - 34 * S, cx + 34 * S, cy + 34 * S], outline=GOLD_BRIGHT + (170,), width=2 * S)
    # Crossed tuning forks
    for sign in (-1, 1):
        dx = sign * 38 * S
        dy = -38 * S
        d.line([(cx - dx, cy - dy), (cx + dx * 0.4, cy + dy * 0.4)], fill=GOLD_BRIGHT + (250,), width=3 * S)
        # U-fork prongs at upper end
        px, py = cx + dx * 0.4, cy + dy * 0.4
        perp_x, perp_y = -sign * 7 * S, -7 * S
        d.line([(px + perp_x, py + perp_y), (px + dx * 0.65 + perp_x, py + dy * 0.65 + perp_y)], fill=CYAN_BRIGHT + (245,), width=2 * S)
        d.line([(px - perp_x, py - perp_y), (px + dx * 0.65 - perp_x, py + dy * 0.65 - perp_y)], fill=CYAN_BRIGHT + (245,), width=2 * S)
        d.line([(px + perp_x, py + perp_y), (px - perp_x, py - perp_y)], fill=GOLD_BRIGHT + (245,), width=2 * S)

    # Gothic belfry spire silhouette in center
    spire = [
        (cx, cy - 78 * S),
        (cx + 15 * S, cy - 26 * S),
        (cx + 22 * S, cy + 38 * S),
        (cx - 22 * S, cy + 38 * S),
        (cx - 15 * S, cy - 26 * S),
    ]
    d.polygon(spire, fill=(16, 24, 42, 245), outline=GOLD_BRIGHT + (255,), width=3 * S)
    # Rose arch & glass bell inside tower
    d.polygon([(cx, cy - 18 * S), (cx + 10 * S, cy + 4 * S), (cx + 12 * S, cy + 28 * S),
               (cx - 12 * S, cy + 28 * S), (cx - 10 * S, cy + 4 * S)],
              fill=CYAN + (220,), outline=GOLD_BRIGHT + (245,), width=2 * S)
    draw_star_4(d, cx, cy - 82 * S, 14 * S, 4 * S, CYAN_BRIGHT + (255,))

    # Side filigree stars & horizontal rules
    for sx in (-128 * S, 128 * S):
        draw_star_4(d, cx + sx, cy, 12 * S, 3 * S, GOLD_BRIGHT + (245,))
    d.line([(cx - 230 * S, cy), (cx - 146 * S, cy)], fill=GOLD + (210,), width=2 * S)
    d.line([(cx + 146 * S, cy), (cx + 230 * S, cy)], fill=GOLD + (210,), width=2 * S)
    draw_diamond(d, cx - 236 * S, cy, 8 * S, 5 * S, fill=CYAN + (235,))
    draw_diamond(d, cx + 236 * S, cy, 8 * S, 5 * S, fill=CYAN + (235,))

    img.resize((520, 220), Image.Resampling.LANCZOS).save(UI_DIR / "logo_crest.png")


def generate_evidence_icons():
    """12 distinctive 256x256 gothic medallion evidence icons ev_01.png ~ ev_12.png."""
    S = 2
    W = 256 * S
    cx = cy = W // 2

    def base_medallion(accent_col=CYAN):
        img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        oct_pts = chamfer_points(20 * S, 20 * S, W - 20 * S, W - 20 * S, 46 * S)
        img = add_glow_layer(img, lambda d: d.ellipse([54 * S, 54 * S, W - 54 * S, W - 54 * S], fill=accent_col + (75,)), blur_radius=18 * S)
        d = ImageDraw.Draw(img)
        d.polygon(oct_pts, fill=(13, 18, 32, 245), outline=GOLD_BRIGHT + (240,), width=4 * S)
        d.polygon(chamfer_points(30 * S, 30 * S, W - 30 * S, W - 30 * S, 40 * S), outline=GOLD_DARK + (190,), width=2 * S)
        d.ellipse([44 * S, 44 * S, W - 44 * S, W - 44 * S], outline=accent_col + (110,), width=2 * S)
        return img, d

    # ev_01: Broken Silver Tuning Fork (断折的纯银基准音叉)
    img, d = base_medallion(CYAN)
    d.line([(cx, cy + 16 * S), (cx, cy + 72 * S)], fill=(220, 232, 244, 255), width=8 * S)
    d.ellipse([cx - 9 * S, cy + 66 * S, cx + 9 * S, cy + 84 * S], fill=GOLD_BRIGHT + (255,))
    d.arc([cx - 26 * S, cy - 8 * S, cx + 26 * S, cy + 24 * S], 0, 180, fill=(225, 242, 255, 255), width=7 * S)
    d.line([(cx - 23 * S, cy + 8 * S), (cx - 23 * S, cy - 72 * S)], fill=(230, 248, 255, 255), width=7 * S)
    # Right prong snapped cleanly with crystalline frost crack
    d.line([(cx + 23 * S, cy + 8 * S), (cx + 23 * S, cy - 28 * S)], fill=(230, 248, 255, 255), width=7 * S)
    d.line([(cx + 30 * S, cy - 40 * S), (cx + 38 * S, cy - 72 * S)], fill=(205, 244, 255, 255), width=6 * S)
    draw_star_4(d, cx + 26 * S, cy - 34 * S, 13 * S, 3 * S, CYAN_BRIGHT + (250,))
    for r in (44 * S, 62 * S):
        d.arc([cx - r, cy - 42 * S - r * 0.5, cx + r, cy - 42 * S + r * 0.5], 150, 210, fill=CYAN_BRIGHT + (200,), width=2 * S)
        d.arc([cx - r, cy - 42 * S - r * 0.5, cx + r, cy - 42 * S + r * 0.5], -30, 30, fill=CYAN_BRIGHT + (200,), width=2 * S)
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_01.png")

    # ev_02: Shattered Glass Bell Shard (裂纹彩绘玻璃残片)
    img, d = base_medallion(CYAN_BRIGHT)
    shard1 = [(cx - 8 * S, cy - 72 * S), (cx + 48 * S, cy - 18 * S), (cx + 16 * S, cy + 68 * S), (cx - 42 * S, cy + 20 * S)]
    d.polygon(shard1, fill=(130, 220, 240, 185), outline=CYAN_BRIGHT + (255,), width=3 * S)
    d.polygon([(cx - 8 * S, cy - 72 * S), (cx + 10 * S, cy + 6 * S), (cx - 42 * S, cy + 20 * S)], fill=(215, 248, 255, 195))
    d.polygon([(cx + 38 * S, cy + 32 * S), (cx + 66 * S, cy + 44 * S), (cx + 48 * S, cy + 72 * S)], fill=(170, 235, 250, 200), outline=CYAN_BRIGHT + (255,), width=2 * S)
    draw_star_4(d, cx - 28 * S, cy - 44 * S, 16 * S, 4 * S, GOLD_BRIGHT + (245,))
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_02.png")

    # ev_03: Wax-Stained Requiem Score (沾染红蜡的《绝响谱》扉页)
    img, d = base_medallion(CRIMSON_BRIGHT)
    page = [(cx - 48 * S, cy - 64 * S), (cx + 36 * S, cy - 64 * S), (cx + 52 * S, cy - 44 * S),
            (cx + 52 * S, cy + 68 * S), (cx - 48 * S, cy + 68 * S)]
    d.polygon(page, fill=(235, 224, 198, 235), outline=GOLD_DARK + (255,), width=3 * S)
    for row in (-32 * S, 14 * S):
        for k in range(5):
            yy = cy + row + k * 7 * S
            d.line([(cx - 34 * S, yy), (cx + 38 * S, yy)], fill=(80, 66, 52, 180), width=2 * S)
    d.ellipse([cx - 22 * S, cy - 22 * S, cx - 6 * S, cy - 10 * S], fill=(35, 28, 24, 240))
    d.line([(cx - 7 * S, cy - 16 * S), (cx - 7 * S, cy - 52 * S)], fill=(35, 28, 24, 240), width=3 * S)
    d.ellipse([cx + 10 * S, cy + 16 * S, cx + 34 * S, cy + 40 * S], fill=CRIMSON + (245,))
    d.ellipse([cx + 2 * S, cy + 30 * S, cx + 16 * S, cy + 44 * S], fill=CRIMSON_BRIGHT + (235,))
    d.line([(cx + 18 * S, cy + 28 * S), (cx + 32 * S, cy + 10 * S)], fill=(25, 22, 28, 255), width=3 * S)
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_03.png")

    # ev_04: Scorched Brass Bell Pin (焦痕黄铜钟栓)
    img, d = base_medallion(GOLD)
    d.ellipse([cx - 50 * S, cy - 26 * S, cx - 4 * S, cy + 20 * S], fill=(42, 30, 18, 220), outline=GOLD_BRIGHT + (255,), width=6 * S)
    d.line([(cx - 4 * S, cy - 3 * S), (cx + 66 * S, cy - 3 * S)], fill=GOLD_BRIGHT + (255,), width=8 * S)
    d.rectangle([cx + 18 * S, cy - 14 * S, cx + 32 * S, cy + 16 * S], fill=GOLD + (245,), outline=GOLD_BRIGHT + (255,), width=2 * S)
    d.polygon([(cx + 52 * S, cy - 3 * S), (cx + 68 * S, cy - 16 * S), (cx + 68 * S, cy + 10 * S)], fill=GOLD_BRIGHT + (255,))
    img = composite_draw(img, lambda dr: dr.ellipse([cx - 10 * S, cy - 18 * S, cx + 24 * S, cy + 14 * S], fill=(12, 10, 10, 130)))
    d = ImageDraw.Draw(img)
    draw_star_4(d, cx - 27 * S, cy - 3 * S, 11 * S, 4 * S, CRIMSON_BRIGHT + (235,))
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_04.png")

    # ev_05: Antique Copper Phonograph Cylinder (克莱因首席的留声铜筒)
    img, d = base_medallion(GOLD_BRIGHT)
    cyl = [(cx - 44 * S, cy - 34 * S), (cx + 44 * S, cy - 34 * S), (cx + 44 * S, cy + 36 * S), (cx - 44 * S, cy + 36 * S)]
    d.polygon(cyl, fill=(148, 92, 54, 245), outline=GOLD_BRIGHT + (255,), width=3 * S)
    d.ellipse([cx - 44 * S, cy - 48 * S, cx + 44 * S, cy - 20 * S], fill=(184, 124, 74, 250), outline=GOLD_BRIGHT + (255,), width=3 * S)
    d.ellipse([cx - 44 * S, cy + 22 * S, cx + 44 * S, cy + 50 * S], fill=(116, 70, 40, 245), outline=GOLD_BRIGHT + (255,), width=3 * S)
    d.ellipse([cx - 14 * S, cy - 40 * S, cx + 14 * S, cy - 28 * S], fill=OBSIDIAN + (255,), outline=GOLD + (235,), width=2 * S)
    for gy in range(-14, 22, 8):
        d.arc([cx - 42 * S, cy + gy * S - 10 * S, cx + 42 * S, cy + gy * S + 14 * S], 0, 180, fill=CYAN_BRIGHT + (195,), width=2 * S)
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_05.png")

    # ev_06: Charred Academy Roster Page (焦黑的旧乐院名册残页)
    img, d = base_medallion(CRIMSON)
    charred = [(cx - 48 * S, cy - 62 * S), (cx + 42 * S, cy - 60 * S), (cx + 50 * S, cy + 12 * S),
               (cx + 34 * S, cy + 62 * S), (cx - 16 * S, cy + 52 * S), (cx - 48 * S, cy + 64 * S)]
    d.polygon(charred, fill=(198, 178, 146, 235), outline=(72, 48, 30, 255), width=4 * S)
    # Charred ember corner
    d.polygon([(cx + 18 * S, cy + 22 * S), (cx + 50 * S, cy + 12 * S), (cx + 34 * S, cy + 62 * S)], fill=(38, 26, 22, 235))
    for ly in (-34 * S, -14 * S, 6 * S):
        d.line([(cx - 32 * S, cy + ly), (cx + 26 * S, cy + ly)], fill=(54, 42, 34, 210), width=4 * S)
    # Crossed-out "Part Zero" crimson slash
    d.line([(cx - 34 * S, cy + 28 * S), (cx + 16 * S, cy + 28 * S)], fill=CRIMSON + (245,), width=5 * S)
    d.line([(cx - 34 * S, cy + 24 * S), (cx + 16 * S, cy + 32 * S)], fill=(25, 18, 18, 240), width=3 * S)
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_06.png")

    # ev_07: Charred Bell Chronicle Tome (《铸钟残录》残卷)
    img, d = base_medallion(CYAN)
    d.rectangle([cx - 52 * S, cy - 60 * S, cx + 48 * S, cy + 62 * S], fill=(64, 34, 42, 245), outline=GOLD_BRIGHT + (255,), width=4 * S)
    d.line([(cx - 36 * S, cy - 60 * S), (cx - 36 * S, cy + 62 * S)], fill=GOLD + (235,), width=3 * S)
    # Silver clasp & bell emblem on cover
    d.rectangle([cx + 34 * S, cy - 10 * S, cx + 54 * S, cy + 12 * S], fill=(215, 228, 240, 255), outline=GOLD_BRIGHT + (255,), width=2 * S)
    d.polygon([(cx + 4 * S, cy - 28 * S), (cx + 22 * S, cy + 18 * S), (cx - 14 * S, cy + 18 * S)], fill=CYAN + (210,), outline=GOLD_BRIGHT + (255,), width=2 * S)
    d.polygon([(cx + 12 * S, cy + 38 * S), (cx + 48 * S, cy + 26 * S), (cx + 48 * S, cy + 62 * S)], fill=(26, 18, 16, 235))
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_07.png")

    # ev_08: Wax-Sealed Letter (绯樱家蜡封密信)
    img, d = base_medallion(CRIMSON)
    d.rectangle([cx - 60 * S, cy - 40 * S, cx + 60 * S, cy + 44 * S], fill=(228, 216, 194, 240), outline=GOLD_DARK + (255,), width=3 * S)
    d.line([(cx - 60 * S, cy - 40 * S), (cx, cy + 6 * S), (cx + 60 * S, cy - 40 * S)], fill=(140, 118, 92, 230), width=3 * S)
    d.ellipse([cx - 18 * S, cy - 8 * S, cx + 18 * S, cy + 28 * S], fill=CRIMSON + (255,), outline=CRIMSON_BRIGHT + (255,), width=2 * S)
    draw_star_4(d, cx, cy + 10 * S, 10 * S, 3 * S, GOLD_BRIGHT + (245,))
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_08.png")

    # ev_09: Snapped Cello A-String (崩断的染血大提琴A弦)
    img, d = base_medallion(GOLD)
    d.polygon([(cx - 48 * S, cy - 54 * S), (cx + 48 * S, cy - 54 * S), (cx + 24 * S, cy + 56 * S), (cx - 24 * S, cy + 56 * S)],
              fill=(96, 54, 34, 240), outline=GOLD_BRIGHT + (245,), width=3 * S)
    for sx in (-20 * S, -6 * S, 8 * S):
        d.line([(cx + sx, cy - 64 * S), (cx + sx * 0.6, cy + 64 * S)], fill=(235, 240, 245, 235), width=2 * S)
    d.arc([cx + 10 * S, cy - 30 * S, cx + 52 * S, cy + 28 * S], 250, 120, fill=CRIMSON_BRIGHT + (255,), width=3 * S)
    # Pale lavender hair strand intertwined
    d.arc([cx - 6 * S, cy - 12 * S, cx + 44 * S, cy + 44 * S], 180, 350, fill=(205, 172, 242, 245), width=3 * S)
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_09.png")

    # ev_10: Part Zero Conductor Manuscript (「第零声部」指挥手稿)
    img, d = base_medallion(CYAN_BRIGHT)
    d.polygon([(cx - 52 * S, cy - 56 * S), (cx + 44 * S, cy - 64 * S), (cx + 52 * S, cy + 56 * S), (cx - 44 * S, cy + 64 * S)],
              fill=(232, 226, 210, 240), outline=GOLD_BRIGHT + (255,), width=3 * S)
    for ly in (-28 * S, -10 * S, 8 * S, 26 * S):
        d.line([(cx - 32 * S, cy + ly), (cx + 34 * S, cy + ly - 4 * S)], fill=(70, 86, 118, 190), width=2 * S)
    # Silver thread ribbon & glowing cyan diamond note
    d.line([(cx - 48 * S, cy + 2 * S), (cx + 48 * S, cy - 4 * S)], fill=CYAN_BRIGHT + (255,), width=4 * S)
    draw_star_4(d, cx, cy - 10 * S, 20 * S, 5 * S, CYAN_BRIGHT + (255,))
    draw_diamond(d, cx, cy - 10 * S, 8 * S, 8 * S, fill=GOLD_BRIGHT + (255,))
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_10.png")

    # ev_11: Faded Black Lace Egret Ribbon (褪色的幼年黑蕾丝发带)
    img, d = base_medallion(CYAN)
    # Twin gothic bow loops + flowing ribbon tails
    d.polygon([(cx, cy - 8 * S), (cx - 56 * S, cy - 42 * S), (cx - 48 * S, cy + 14 * S)],
              fill=(28, 32, 46, 245), outline=GOLD_BRIGHT + (240,), width=3 * S)
    d.polygon([(cx, cy - 8 * S), (cx + 56 * S, cy - 42 * S), (cx + 48 * S, cy + 14 * S)],
              fill=(28, 32, 46, 245), outline=GOLD_BRIGHT + (240,), width=3 * S)
    d.polygon([(cx - 8 * S, cy), (cx - 42 * S, cy + 66 * S), (cx - 18 * S, cy + 60 * S)],
              fill=(24, 28, 40, 245), outline=(185, 205, 224, 220), width=2 * S)
    d.polygon([(cx + 8 * S, cy), (cx + 42 * S, cy + 66 * S), (cx + 18 * S, cy + 60 * S)],
              fill=(24, 28, 40, 245), outline=(185, 205, 224, 220), width=2 * S)
    # Silver embroidered egret/star center knot
    draw_diamond(d, cx, cy - 8 * S, 13 * S, 13 * S, fill=CYAN_BRIGHT + (245,), outline=GOLD_BRIGHT + (255,), width=3 * S)
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_11.png")

    # ev_12: Gold Dust Chladni Verdict Rubbing (金粉判词拓片)
    img, d = base_medallion(GOLD_BRIGHT)
    d.rectangle([cx - 52 * S, cy - 58 * S, cx + 52 * S, cy + 58 * S], fill=(22, 24, 34, 245), outline=GOLD_BRIGHT + (245,), width=3 * S)
    # Chladni acoustic wave symmetry
    d.ellipse([cx - 38 * S, cy - 38 * S, cx + 38 * S, cy + 38 * S], outline=GOLD_BRIGHT + (240,), width=3 * S)
    d.ellipse([cx - 20 * S, cy - 20 * S, cx + 20 * S, cy + 20 * S], outline=CYAN + (220,), width=2 * S)
    d.line([(cx - 42 * S, cy), (cx + 42 * S, cy)], fill=GOLD_BRIGHT + (220,), width=2 * S)
    d.line([(cx, cy - 42 * S), (cx, cy + 42 * S)], fill=GOLD_BRIGHT + (220,), width=2 * S)
    draw_star_4(d, cx, cy, 18 * S, 5 * S, GOLD_BRIGHT + (255,))
    img.resize((256, 256), Image.Resampling.LANCZOS).save(ITEMS_DIR / "ev_12.png")


def generate_renpy_gui_extras():
    """Generate remaining Ren'Py standard GUI files in game/gui/ so zero assets are missing."""
    # 1. Fallback main_menu.png (1920x1080) - Atmospheric midnight stained-glass belfry
    W, H = 1920, 1080
    yy, xx = np.mgrid[0:H, 0:W]
    grad = make_gradient_rgba(W, H, (8, 12, 24, 255), (16, 24, 42, 255))
    arr = np.array(grad, dtype=np.float32)
    # Moon / rose window aura at upper-right
    mx, my = W * 0.64, H * 0.36
    dist = np.sqrt(((xx - mx) / 480.0) ** 2 + ((yy - my) / 480.0) ** 2)
    aura = np.clip(1.0 - dist, 0.0, 1.0) ** 2.2
    arr[:, :, 0] += aura * 45
    arr[:, :, 1] += aura * 88
    arr[:, :, 2] += aura * 115
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    bd = ImageDraw.Draw(bg)
    # Subtle gothic bell tower silhouette & arched rose window
    bd.polygon([(W * 0.56, H), (W * 0.58, H * 0.24), (W * 0.64, H * 0.08), (W * 0.70, H * 0.24), (W * 0.72, H)],
               fill=(7, 9, 16, 235), outline=GOLD_DARK + (120,), width=2)
    bd.ellipse([mx - 120, my - 120, mx + 120, my + 120], fill=(22, 44, 68, 220), outline=GOLD + (160,), width=3)
    for k in range(8):
        ang = k * math.pi / 4
        bd.line([(mx, my), (mx + 120 * math.cos(ang), my + 120 * math.sin(ang))], fill=GOLD_DARK + (130,), width=2)
    bg.save(GUI_DIR / "main_menu.png")

    # 2. game_menu.png (1920x1080)
    gm = make_gradient_rgba(W, H, (9, 12, 22, 255), (14, 20, 34, 255))
    gd = ImageDraw.Draw(gm)
    gd.rectangle([24, 24, W - 24, H - 24], outline=GOLD_DARK + (130,), width=2)
    gd.rectangle([34, 34, W - 34, H - 34], outline=(127, 216, 232, 45), width=1)
    gm.save(GUI_DIR / "game_menu.png")

    # 3. Overlays
    # overlay/main_menu.png: left gradient vignette for menu readability
    x_norm = np.linspace(0.0, 1.0, W)[None, :]
    left_a = np.clip(1.0 - x_norm / 0.42, 0.0, 1.0) ** 1.4 * 205.0
    ov_mm = np.zeros((H, W, 4), dtype=np.uint8)
    ov_mm[:, :, 0], ov_mm[:, :, 1], ov_mm[:, :, 2] = 6, 9, 16
    ov_mm[:, :, 3] = np.broadcast_to(left_a, (H, W)).astype(np.uint8)
    Image.fromarray(ov_mm, "RGBA").save(GUI_DIR / "overlay" / "main_menu.png")

    # overlay/game_menu.png
    ov_gm = Image.new("RGBA", (W, H), (6, 9, 16, 210))
    ImageDraw.Draw(ov_gm).line([(420, 60), (420, H - 60)], fill=GOLD_DARK + (140,), width=2)
    ov_gm.save(GUI_DIR / "overlay" / "game_menu.png")

    # overlay/confirm.png
    Image.new("RGBA", (W, H), (5, 7, 13, 185)).save(GUI_DIR / "overlay" / "confirm.png")

    # 4. nvl.png (1920x1080)
    nvl = Image.new("RGBA", (W, H), (8, 11, 19, 215))
    nd = ImageDraw.Draw(nvl)
    nd.line([(260, 40), (260, H - 40)], fill=GOLD_DARK + (150,), width=2)
    nd.line([(W - 260, 40), (W - 260, H - 40)], fill=GOLD_DARK + (150,), width=2)
    nvl.save(GUI_DIR / "nvl.png")

    # 5. notify.png (460x72) & skip.png (320x64)
    for fname, pw, ph in [("notify.png", 460, 72), ("skip.png", 320, 64)]:
        p = chamfer_points(4, 4, pw - 4, ph - 4, 12)
        im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        mk = Image.new("L", (pw, ph), 0)
        ImageDraw.Draw(mk).polygon(p, fill=255)
        gr = make_gradient_rgba(pw, ph, (18, 25, 42, 232), (10, 14, 24, 240))
        im.paste(gr, (0, 0), mk)
        dr = ImageDraw.Draw(im)
        dr.polygon(p, outline=GOLD + (225,), width=2)
        draw_diamond(dr, 22, ph // 2, 5, 5, fill=CYAN_BRIGHT + (240,))
        im.save(GUI_DIR / fname)

    # 6. Save/Load slots (410x285)
    for st in ("idle", "hover"):
        sw, sh = 410, 285
        sp = chamfer_points(4, 4, sw - 4, sh - 4, 14)
        sim = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
        if st == "hover":
            sim = add_glow_layer(sim, lambda d: d.polygon(sp, outline=CYAN + (210,), width=6), blur_radius=6)
        smk = Image.new("L", (sw, sh), 0)
        ImageDraw.Draw(smk).polygon(sp, fill=255)
        sgr = make_gradient_rgba(sw, sh, (20, 28, 46, 228) if st == "idle" else (28, 44, 68, 240), (11, 14, 24, 240))
        sim.paste(sgr, (0, 0), smk)
        sdr = ImageDraw.Draw(sim)
        sdr.polygon(sp, outline=(GOLD if st == "idle" else GOLD_BRIGHT) + (235,), width=2)
        sdr.polygon(chamfer_points(10, 10, sw - 10, sh - 10, 10), outline=(GOLD_DARK if st == "idle" else CYAN) + (165,), width=1)
        sim.save(GUI_DIR / "button" / f"slot_{st}_background.png")

    # 7. Check & Radio buttons (46x48 aligned to ysize=48, left_padding=48)
    for name, checked in [("check_foreground.png", False), ("check_selected_foreground.png", True)]:
        im = Image.new("RGBA", (46, 48), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        draw_diamond(d, 24, 24, 11, 11, fill=(14, 19, 32, 230), outline=GOLD + (235,), width=2)
        if checked:
            draw_diamond(d, 24, 24, 6, 6, fill=CYAN_BRIGHT + (255,))
        im.save(GUI_DIR / "button" / name)

    for name, checked in [("radio_foreground.png", False), ("radio_selected_foreground.png", True)]:
        im = Image.new("RGBA", (46, 48), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse([13, 13, 35, 35], fill=(14, 19, 32, 230), outline=GOLD + (235,), width=2)
        if checked:
            d.ellipse([18, 18, 30, 30], fill=CYAN_BRIGHT + (255,))
        im.save(GUI_DIR / "button" / name)

    # 8. Bars, Scrollbars, Sliders
    def make_bar(w, h, fill_col, border_col):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([1, 1, w - 2, h - 2], radius=min(w, h) // 3, fill=fill_col, outline=border_col, width=2)
        return im

    make_bar(240, 32, (28, 92, 116, 245), CYAN_BRIGHT + (240,)).save(GUI_DIR / "bar" / "left.png")
    make_bar(240, 32, (12, 16, 28, 220), GOLD_DARK + (180,)).save(GUI_DIR / "bar" / "right.png")
    make_bar(32, 240, (28, 92, 116, 245), CYAN_BRIGHT + (240,)).save(GUI_DIR / "bar" / "top.png")
    make_bar(32, 240, (12, 16, 28, 220), GOLD_DARK + (180,)).save(GUI_DIR / "bar" / "bottom.png")

    for kind in ("scrollbar", "slider"):
        # horizontal bar
        make_bar(240, 18, (12, 16, 28, 210), GOLD_DARK + (170,)).save(GUI_DIR / kind / "horizontal_idle_bar.png")
        make_bar(240, 18, (18, 26, 44, 230), GOLD + (220,)).save(GUI_DIR / kind / "horizontal_hover_bar.png")
        # vertical bar
        make_bar(18, 240, (12, 16, 28, 210), GOLD_DARK + (170,)).save(GUI_DIR / kind / "vertical_idle_bar.png")
        make_bar(18, 240, (18, 26, 44, 230), GOLD + (220,)).save(GUI_DIR / kind / "vertical_hover_bar.png")

        if kind == "scrollbar":
            make_bar(36, 18, GOLD + (210,), GOLD_BRIGHT + (240,)).save(GUI_DIR / kind / "horizontal_idle_thumb.png")
            make_bar(36, 18, CYAN_BRIGHT + (235,), GOLD_BRIGHT + (255,)).save(GUI_DIR / kind / "horizontal_hover_thumb.png")
            make_bar(18, 36, GOLD + (210,), GOLD_BRIGHT + (240,)).save(GUI_DIR / kind / "vertical_idle_thumb.png")
            make_bar(18, 36, CYAN_BRIGHT + (235,), GOLD_BRIGHT + (255,)).save(GUI_DIR / kind / "vertical_hover_thumb.png")
        else:
            # Diamond gem slider thumb
            for orient, fname in [("h", "horizontal_idle_thumb.png"), ("h", "horizontal_hover_thumb.png"),
                                  ("v", "vertical_idle_thumb.png"), ("v", "vertical_hover_thumb.png")]:
                is_hover = "hover" in fname
                th = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
                td = ImageDraw.Draw(th)
                draw_diamond(td, 16, 16, 12, 12,
                             fill=(CYAN_BRIGHT if is_hover else GOLD) + (250,),
                             outline=GOLD_BRIGHT + (255,), width=2)
                th.save(GUI_DIR / kind / fname)

    # 9. Window icon (256x256)
    S = 2
    wi = Image.new("RGBA", (256 * S, 256 * S), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wi)
    wd.rounded_rectangle([12 * S, 12 * S, 244 * S, 244 * S], radius=48 * S, fill=OBSIDIAN + (255,), outline=GOLD_BRIGHT + (255,), width=6 * S)
    wd.ellipse([44 * S, 44 * S, 212 * S, 212 * S], outline=CYAN + (220,), width=4 * S)
    bell = [(128 * S, 56 * S), (156 * S, 86 * S), (186 * S, 180 * S), (70 * S, 180 * S), (100 * S, 86 * S)]
    wd.polygon(bell, fill=(105, 198, 224, 210), outline=GOLD_BRIGHT + (255,), width=4 * S)
    draw_star_4(wd, 128 * S, 124 * S, 22 * S, 6 * S, GOLD_BRIGHT + (255,))
    draw_diamond(wd, 128 * S, 194 * S, 10 * S, 14 * S, fill=CYAN_BRIGHT + (255,), outline=GOLD_BRIGHT + (255,), width=2 * S)
    wi.resize((256, 256), Image.Resampling.LANCZOS).save(GUI_DIR / "window_icon.png")

    # 10. Copy bubble.png and thoughtbubble.png from SDK if present so nothing ever warns
    sdk_gui = Path(r"D:\Project Software\Renpy_SDK\renpy-8.5.3-sdk\gui\game\gui")
    for bname in ("bubble.png", "thoughtbubble.png"):
        if (sdk_gui / bname).exists():
            shutil.copy2(sdk_gui / bname, GUI_DIR / bname)


def generate_baroque_ornaments():
    """Generate all bespoke baroque gothic ornaments in game/images/ui/ornaments/ and slider gem."""
    S = 2

    # 1. ornaments/textbox_corner_glow.png (180x140)
    W, H = 180 * S, 140 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    def corner_glow(dr):
        dr.line([(20 * S, 20 * S), (150 * S, 20 * S)], fill=CYAN + (210,), width=5 * S)
        dr.line([(20 * S, 20 * S), (20 * S, 114 * S)], fill=CYAN + (210,), width=5 * S)
        draw_star_4(dr, 34 * S, 34 * S, 18 * S, 5 * S, CYAN_BRIGHT + (235,))
    img = add_glow_layer(img, corner_glow, blur_radius=8 * S)
    d = ImageDraw.Draw(img)
    draw_gothic_corner(d, 20 * S, 20 * S, 1, 1, 86 * S, GOLD_BRIGHT + (245,), CYAN_BRIGHT + (240,), w=2 * S)
    # Pointed lace scroll arcs & rose trefoil
    d.arc([20 * S, 20 * S, 108 * S, 96 * S], 180, 270, fill=GOLD + (220,), width=2 * S)
    d.arc([28 * S, 28 * S, 86 * S, 76 * S], 180, 280, fill=CYAN + (200,), width=2 * S)
    for k in range(5):
        ang = math.radians(20 + k * 20)
        px, py = 20 * S + 56 * S * math.cos(ang), 20 * S + 48 * S * math.sin(ang)
        d.ellipse([px - 4 * S, py - 4 * S, px + 4 * S, py + 4 * S], outline=GOLD_BRIGHT + (215,), width=S)
    draw_star_4(d, 34 * S, 34 * S, 11 * S, 3 * S, CYAN_BRIGHT + (255,))
    img.resize((180, 140), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "textbox_corner_glow.png")

    # 2. ornaments/textbox_gear.png (120x120) - skeletonized clockwork escapement gear
    W, H = 120 * S, 120 * S
    cx = cy = W // 2
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img = add_glow_layer(img, lambda dr: dr.ellipse([cx - 42 * S, cy - 42 * S, cx + 42 * S, cy + 42 * S], outline=GOLD + (130,), width=5 * S), blur_radius=5 * S)
    d = ImageDraw.Draw(img)
    # 16 gear teeth
    n_teeth = 16
    pts = []
    for i in range(n_teeth * 4):
        ang = i * (2 * math.pi / (n_teeth * 4))
        r = (52 if (i % 4 in (1, 2)) else 44) * S
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(138, 106, 56, 190), outline=GOLD_BRIGHT + (245,), width=2 * S)
    # Cut out inner annulus cleanly via alpha mask
    cut_mask = Image.new("L", (W, H), 255)
    cd = ImageDraw.Draw(cut_mask)
    cd.ellipse([cx - 35 * S, cy - 35 * S, cx + 35 * S, cy + 35 * S], fill=0)
    # Re-add 6 delicate baroque spokes + hub
    cd.ellipse([cx - 14 * S, cy - 14 * S, cx + 14 * S, cy + 14 * S], fill=255)
    for k in range(6):
        ang = k * math.pi / 3.0
        x1, y1 = cx + 12 * S * math.cos(ang), cy + 12 * S * math.sin(ang)
        x2, y2 = cx + 37 * S * math.cos(ang), cy + 37 * S * math.sin(ang)
        cd.line([(x1, y1), (x2, y2)], fill=255, width=4 * S)
    arr = np.array(img)
    arr[:, :, 3] = np.minimum(arr[:, :, 3], np.array(cut_mask))
    img = Image.fromarray(arr, "RGBA")
    d = ImageDraw.Draw(img)
    d.ellipse([cx - 36 * S, cy - 36 * S, cx + 36 * S, cy + 36 * S], outline=GOLD + (235,), width=2 * S)
    d.ellipse([cx - 14 * S, cy - 14 * S, cx + 14 * S, cy + 14 * S], outline=GOLD_BRIGHT + (250,), width=2 * S)
    draw_diamond(d, cx, cy, 8 * S, 8 * S, fill=CYAN_BRIGHT + (245,), outline=GOLD_BRIGHT + (255,), width=S)
    img.resize((120, 120), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "textbox_gear.png")

    # 3. ornaments/ctc_fork.png (48x48)
    S3 = 3
    W = 48 * S3
    cx = cy = W // 2
    img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    img = add_glow_layer(img, lambda dr: draw_star_4(dr, cx, cy - 2 * S3, 18 * S3, 6 * S3, CYAN + (220,)), blur_radius=5 * S3)
    d = ImageDraw.Draw(img)
    d.line([(cx, cy + 5 * S3), (cx, cy + 17 * S3)], fill=GOLD_BRIGHT + (255,), width=3 * S3)
    d.arc([cx - 8 * S3, cy - 3 * S3, cx + 8 * S3, cy + 7 * S3], 0, 180, fill=CYAN_BRIGHT + (255,), width=3 * S3)
    d.line([(cx - 7 * S3, cy + 2 * S3), (cx - 7 * S3, cy - 15 * S3)], fill=CYAN_BRIGHT + (255,), width=3 * S3)
    d.line([(cx + 7 * S3, cy + 2 * S3), (cx + 7 * S3, cy - 15 * S3)], fill=CYAN_BRIGHT + (255,), width=3 * S3)
    draw_diamond(d, cx, cy - 10 * S3, 4 * S3, 6 * S3, fill=GOLD_BRIGHT + (255,))
    draw_diamond(d, cx, cy + 18 * S3, 3 * S3, 3 * S3, fill=GOLD_BRIGHT + (255,))
    img.resize((48, 48), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "ctc_fork.png")

    # 4. 7 Voice-Part Circular Gilded Emblems (96x96)
    def make_emblem(fname, rim_col, draw_motif_fn):
        S3 = 3
        W = 96 * S3
        cx = cy = W // 2
        img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        img = add_glow_layer(img, lambda dr: dr.ellipse([10 * S3, 10 * S3, W - 10 * S3, W - 10 * S3], outline=rim_col + (185,), width=5 * S3), blur_radius=5 * S3)
        d = ImageDraw.Draw(img)
        d.ellipse([10 * S3, 10 * S3, W - 10 * S3, W - 10 * S3], fill=(12, 16, 28, 244), outline=GOLD_BRIGHT + (250,), width=3 * S3)
        d.ellipse([16 * S3, 16 * S3, W - 16 * S3, W - 16 * S3], outline=rim_col + (210,), width=2 * S3)
        for k in range(4):
            a = k * math.pi / 2.0
            draw_diamond(d, cx + 38 * S3 * math.cos(a), cy + 38 * S3 * math.sin(a), 3 * S3, 3 * S3, fill=GOLD_BRIGHT + (245,))
        draw_motif_fn(d, cx, cy, S3)
        img.resize((96, 96), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / fname)

    def m_shiori(d, cx, cy, s):
        # Silver egret wing + tuning fork
        d.polygon([(cx - 24 * s, cy + 14 * s), (cx - 18 * s, cy - 18 * s), (cx - 4 * s, cy - 6 * s), (cx - 10 * s, cy + 18 * s)],
                  fill=(220, 240, 255, 220), outline=CYAN_BRIGHT + (250,), width=s)
        d.line([(cx + 6 * s, cy + 4 * s), (cx + 6 * s, cy + 22 * s)], fill=GOLD_BRIGHT + (255,), width=3 * s)
        d.arc([cx - 4 * s, cy - 6 * s, cx + 16 * s, cy + 8 * s], 0, 180, fill=CYAN_BRIGHT + (255,), width=3 * s)
        d.line([(cx - 3 * s, cy + 1 * s), (cx - 3 * s, cy - 22 * s)], fill=CYAN_BRIGHT + (255,), width=3 * s)
        d.line([(cx + 15 * s, cy + 1 * s), (cx + 15 * s, cy - 22 * s)], fill=CYAN_BRIGHT + (255,), width=3 * s)
        draw_star_4(d, cx + 6 * s, cy - 16 * s, 7 * s, 2 * s, (255, 255, 255, 255))

    def m_saya(d, cx, cy, s):
        # Crimson rose + gothic choir cross
        d.line([(cx, cy - 24 * s), (cx, cy + 24 * s)], fill=GOLD_BRIGHT + (240,), width=3 * s)
        d.line([(cx - 18 * s, cy - 6 * s), (cx + 18 * s, cy - 6 * s)], fill=GOLD_BRIGHT + (240,), width=3 * s)
        for ang in (0, 72, 144, 216, 288):
            ar = math.radians(ang)
            px, py = cx + 8 * s * math.cos(ar), cy - 4 * s + 8 * s * math.sin(ar)
            d.ellipse([px - 8 * s, py - 8 * s, px + 8 * s, py + 8 * s], fill=(168, 36, 66, 245), outline=(235, 110, 134, 230), width=s)
        d.ellipse([cx - 6 * s, cy - 10 * s, cx + 6 * s, cy + 2 * s], fill=CRIMSON_BRIGHT + (255,))

    def m_rin(d, cx, cy, s):
        # Bronze gear + miniature pipe organ tubes
        for idx, (ox, h) in enumerate([(-14, 34), (-5, 44), (5, 44), (14, 34)]):
            d.rectangle([cx + (ox - 3) * s, cy - (h // 2) * s, cx + (ox + 3) * s, cy + 18 * s],
                        fill=(216, 178, 102, 230), outline=GOLD_BRIGHT + (255,), width=s)
        d.ellipse([cx - 14 * s, cy - 2 * s, cx + 14 * s, cy + 26 * s], fill=(38, 28, 18, 235), outline=GOLD_BRIGHT + (255,), width=3 * s)
        draw_diamond(d, cx, cy + 12 * s, 5 * s, 5 * s, fill=(230, 184, 106, 255))

    def m_rion(d, cx, cy, s):
        # Crescent moon + harp frame & strings
        d.ellipse([cx - 22 * s, cy - 22 * s, cx + 22 * s, cy + 22 * s], outline=(201, 166, 242, 255), width=4 * s)
        d.ellipse([cx - 12 * s, cy - 20 * s, cx + 24 * s, cy + 16 * s], fill=(12, 16, 28, 255))
        for hx in (-4 * s, 3 * s, 10 * s):
            d.line([(cx + hx, cy - 14 * s), (cx + hx, cy + 18 * s)], fill=GOLD_BRIGHT + (235,), width=2 * s)
        d.arc([cx - 12 * s, cy - 20 * s, cx + 22 * s, cy + 22 * s], 240, 100, fill=GOLD_BRIGHT + (255,), width=3 * s)

    def m_kanade(d, cx, cy, s):
        # Cello silhouette + cherry blossom petals
        d.ellipse([cx - 16 * s, cy - 18 * s, cx + 16 * s, cy + 22 * s], fill=(134, 42, 62, 240), outline=GOLD_BRIGHT + (255,), width=2 * s)
        d.line([(cx, cy - 24 * s), (cx, cy + 24 * s)], fill=GOLD_BRIGHT + (245,), width=2 * s)
        for sign in (-1, 1):
            d.arc([cx + sign * 4 * s - 5 * s, cy - 8 * s, cx + sign * 4 * s + 5 * s, cy + 12 * s], 0, 180, fill=(255, 210, 220, 250), width=2 * s)
        for ang in (30, 150, 270):
            ar = math.radians(ang)
            px, py = cx + 16 * s * math.cos(ar), cy + 16 * s * math.sin(ar)
            draw_diamond(d, px, py, 5 * s, 7 * s, fill=(255, 132, 152, 245))

    def m_klein(d, cx, cy, s):
        # Ice hourglass
        d.line([(cx - 16 * s, cy - 22 * s), (cx + 16 * s, cy - 22 * s)], fill=GOLD_BRIGHT + (255,), width=3 * s)
        d.line([(cx - 16 * s, cy + 22 * s), (cx + 16 * s, cy + 22 * s)], fill=GOLD_BRIGHT + (255,), width=3 * s)
        d.polygon([(cx - 14 * s, cy - 20 * s), (cx + 14 * s, cy - 20 * s), (cx, cy)], fill=(155, 220, 245, 195), outline=CYAN_BRIGHT + (255,), width=2 * s)
        d.polygon([(cx, cy), (cx + 14 * s, cy + 20 * s), (cx - 14 * s, cy + 20 * s)], fill=(215, 232, 246, 220), outline=CYAN_BRIGHT + (255,), width=2 * s)

    def m_mirror(d, cx, cy, s):
        # Shattered prism mirror diamond + fracture rays
        draw_diamond(d, cx, cy, 20 * s, 26 * s, fill=(135, 232, 255, 210), outline=(255, 255, 255, 255), width=2 * s)
        d.line([(cx - 12 * s, cy - 10 * s), (cx + 14 * s, cy + 8 * s)], fill=(12, 18, 30, 255), width=2 * s)
        d.line([(cx + 8 * s, cy - 16 * s), (cx - 10 * s, cy + 16 * s)], fill=(12, 18, 30, 255), width=2 * s)
        draw_star_4(d, cx, cy, 12 * s, 3 * s, (255, 255, 255, 255))

    make_emblem("emblem_shiori.png", CYAN, m_shiori)
    make_emblem("emblem_saya.png", (224, 90, 120), m_saya)
    make_emblem("emblem_rin.png", (230, 184, 106), m_rin)
    make_emblem("emblem_rion.png", (201, 166, 242), m_rion)
    make_emblem("emblem_kanade.png", (255, 122, 138), m_kanade)
    make_emblem("emblem_klein.png", (184, 224, 246), m_klein)
    make_emblem("emblem_mirror.png", (124, 232, 255), m_mirror)

    # 5. ornaments/menu_clock_dial.png (680x680) - semi-transparent gothic astrolabe clock ring
    W = H = 680 * S
    cx = cy = W // 2
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    def dial_glow(dr):
        dr.ellipse([cx - 280 * S, cy - 280 * S, cx + 280 * S, cy + 280 * S], outline=GOLD + (110,), width=6 * S)
        dr.ellipse([cx - 190 * S, cy - 190 * S, cx + 190 * S, cy + 190 * S], outline=CYAN + (120,), width=4 * S)
    img = add_glow_layer(img, dial_glow, blur_radius=9 * S)

    def draw_dial(dr):
        for r, col, wd in [(312, GOLD + (160,), 2), (296, GOLD_DARK + (135,), 1), (240, GOLD + (150,), 2),
                           (186, CYAN + (140,), 2), (110, GOLD_DARK + (125,), 1)]:
            dr.ellipse([cx - r * S, cy - r * S, cx + r * S, cy + r * S], outline=col, width=wd * S)
        # 60 minute ticks + 12 cardinal Roman hour markers
        for k in range(60):
            ang = k * (2 * math.pi / 60.0) - math.pi / 2.0
            r1 = (296 if k % 5 == 0 else 304) * S
            r2 = 312 * S
            col = GOLD_BRIGHT + (210,) if k % 5 == 0 else GOLD_DARK + (125,)
            dr.line([(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)),
                     (cx + r2 * math.cos(ang), cy + r2 * math.sin(ang))], fill=col, width=(2 if k % 5 == 0 else 1) * S)
        for h in range(12):
            ang = h * (2 * math.pi / 12.0) - math.pi / 2.0
            rx, ry = cx + 268 * S * math.cos(ang), cy + 268 * S * math.sin(ang)
            if h == 0:
                draw_star_4(dr, rx, ry, 18 * S, 5 * S, CYAN_BRIGHT + (220,))
            else:
                draw_diamond(dr, rx, ry, 7 * S, 11 * S if h % 3 == 0 else 7 * S,
                             fill=(CYAN if h % 3 == 0 else GOLD_BRIGHT) + (185,))
            # Rosette spoke
            dr.line([(cx + 110 * S * math.cos(ang), cy + 110 * S * math.sin(ang)),
                     (cx + 240 * S * math.cos(ang), cy + 240 * S * math.sin(ang))], fill=(212, 175, 106, 65), width=1 * S)
        # Intersecting gothic squares (astrolabe 8-point geometry)
        for rot in (0.0, math.pi / 4.0):
            sq = [(cx + 186 * S * math.cos(rot + k * math.pi / 2), cy + 186 * S * math.sin(rot + k * math.pi / 2)) for k in range(4)]
            dr.polygon(sq, outline=(127, 216, 232, 85), width=2 * S)
        # Delicate clock hands near 11:55
        for ang_deg, rlen, col in [(-95, 150, GOLD_BRIGHT + (180,)), (-115, 225, CYAN_BRIGHT + (190,))]:
            ar = math.radians(ang_deg)
            dr.line([(cx, cy), (cx + rlen * S * math.cos(ar), cy + rlen * S * math.sin(ar))], fill=col, width=3 * S)
        draw_star_4(dr, cx, cy, 24 * S, 6 * S, GOLD_BRIGHT + (210,))

    img = composite_draw(img, draw_dial)
    img.resize((680, 680), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "menu_clock_dial.png")

    # 6. ornaments/menu_arch_frame.png (520x960) - gothic pointed-arch cathedral tracery frame
    W, H = 520 * S, 960 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    arch = [
        (W // 2, 20 * S),
        (W - 44 * S, 118 * S),
        (W - 24 * S, 210 * S),
        (W - 24 * S, H - 36 * S),
        (W - 48 * S, H - 18 * S),
        (48 * S, H - 18 * S),
        (24 * S, H - 36 * S),
        (24 * S, 210 * S),
        (44 * S, 118 * S),
    ]
    img = add_glow_layer(img, lambda dr: dr.polygon(arch, outline=CYAN + (140,), width=5 * S), blur_radius=7 * S)
    def draw_arch(dr):
        dr.polygon(arch, fill=(8, 12, 22, 130), outline=GOLD + (225,), width=2 * S)
        inner_arch = [
            (W // 2, 34 * S),
            (W - 54 * S, 124 * S),
            (W - 34 * S, 214 * S),
            (W - 34 * S, H - 44 * S),
            (W - 54 * S, H - 28 * S),
            (54 * S, H - 28 * S),
            (34 * S, H - 44 * S),
            (34 * S, 214 * S),
            (54 * S, 124 * S),
        ]
        dr.polygon(inner_arch, outline=CYAN + (145,), width=S)
        # Cathedral lancet cross-bar & rose tracery above navigation
        dr.line([(34 * S, 364 * S), (W - 34 * S, 364 * S)], fill=GOLD_DARK + (175,), width=2 * S)
        draw_star_4(dr, W // 2, 364 * S, 14 * S, 4 * S, CYAN_BRIGHT + (220,))
        draw_star_4(dr, W // 2, 20 * S, 14 * S, 4 * S, CYAN_BRIGHT + (240,))
        draw_diamond(dr, W // 2, H - 18 * S, 12 * S, 6 * S, fill=GOLD_BRIGHT + (235,))
        # Delicate side vertical tracery pins
        for sx in (34 * S, W - 34 * S):
            for py in (220 * S, 364 * S, 620 * S, 890 * S):
                draw_diamond(dr, sx, py, 5 * S, 8 * S, fill=GOLD_BRIGHT + (225,))
    img = composite_draw(img, draw_arch)
    img.resize((520, 960), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "menu_arch_frame.png")

    # 7. ornaments/settings_card.png (450x620)
    W, H = 450 * S, 620 * S
    poly = chamfer_points(10 * S, 18 * S, W - 10 * S, H - 14 * S, 20 * S)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img = add_glow_layer(img, lambda dr: dr.polygon(poly, outline=CYAN + (110,), width=5 * S), blur_radius=6 * S)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    grad = make_gradient_rgba(W, H, (16, 23, 40, 218), (9, 12, 22, 232))
    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body.paste(grad, (0, 0), mask)
    img = Image.alpha_composite(img, body)
    def draw_card_deco(dr):
        dr.polygon(poly, outline=GOLD + (220,), width=2 * S)
        dr.polygon(chamfer_points(18 * S, 26 * S, W - 18 * S, H - 22 * S, 14 * S), outline=GOLD_DARK + (155,), width=S)
        # Top pointed crown divider & rose watermark
        dr.line([(36 * S, 84 * S), (W - 36 * S, 84 * S)], fill=GOLD + (175,), width=S)
        dr.ellipse([W // 2 - 90 * S, H // 2 - 90 * S, W // 2 + 90 * S, H // 2 + 90 * S], outline=(127, 216, 232, 20), width=S)
        draw_gothic_corner(dr, 24 * S, 32 * S, 1, 1, 28 * S, GOLD_BRIGHT + (225,), CYAN + (210,), w=2 * S)
        draw_gothic_corner(dr, W - 24 * S, 32 * S, -1, 1, 28 * S, GOLD_BRIGHT + (225,), CYAN + (210,), w=2 * S)
        draw_gothic_corner(dr, 24 * S, H - 28 * S, 1, -1, 28 * S, GOLD_BRIGHT + (225,), CYAN + (210,), w=2 * S)
        draw_gothic_corner(dr, W - 24 * S, H - 28 * S, -1, -1, 28 * S, GOLD_BRIGHT + (225,), CYAN + (210,), w=2 * S)
        draw_star_4(dr, W // 2, 18 * S, 14 * S, 4 * S, CYAN_BRIGHT + (240,))
        draw_diamond(dr, W // 2, H - 14 * S, 10 * S, 6 * S, fill=GOLD_BRIGHT + (235,))
    img = composite_draw(img, draw_card_deco)
    img.resize((450, 620), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "settings_card.png")

    # 8. ornaments/settings_scale_bar.png (64x620)
    W, H = 64 * S, 620 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    def draw_scale_bar(dr):
        cx = W // 2
        dr.line([(cx, 24 * S), (cx, H - 24 * S)], fill=GOLD_DARK + (190,), width=2 * S)
        dr.line([(cx - 10 * S, 24 * S), (cx - 10 * S, H - 24 * S)], fill=CYAN + (70,), width=S)
        dr.line([(cx + 10 * S, 24 * S), (cx + 10 * S, H - 24 * S)], fill=CYAN + (70,), width=S)
        for y in range(40 * S, H - 36 * S, 16 * S):
            is_maj = ((y // S - 40) % 64 == 0)
            span = 18 * S if is_maj else 8 * S
            col = GOLD_BRIGHT + (220,) if is_maj else CYAN + (145,)
            dr.line([(cx - span, y), (cx + span, y)], fill=col, width=(2 if is_maj else 1) * S)
            if is_maj:
                draw_diamond(dr, cx, y, 5 * S, 5 * S, fill=CYAN_BRIGHT + (235,), outline=GOLD_BRIGHT + (255,), width=S)
        draw_star_4(dr, cx, 20 * S, 10 * S, 3 * S, CYAN_BRIGHT + (240,))
        draw_star_4(dr, cx, H - 20 * S, 10 * S, 3 * S, GOLD_BRIGHT + (240,))
    img = composite_draw(img, draw_scale_bar)
    img.resize((64, 620), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "settings_scale_bar.png")

    # 9. ornaments/slider_thumb_gem.png (36x36) + sync to gui/slider/*_thumb.png
    W = 36 * S
    cx = cy = W // 2
    img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    img = add_glow_layer(img, lambda dr: draw_diamond(dr, cx, cy, 13 * S, 13 * S, fill=CYAN + (220,)), blur_radius=4 * S)
    d = ImageDraw.Draw(img)
    draw_diamond(d, cx, cy, 13 * S, 13 * S, fill=CYAN_BRIGHT + (248,), outline=GOLD_BRIGHT + (255,), width=2 * S)
    draw_diamond(d, cx, cy, 7 * S, 7 * S, fill=(245, 252, 255, 250), outline=GOLD + (235,), width=S)
    gem_out = img.resize((36, 36), Image.Resampling.LANCZOS)
    gem_out.save(ORNAMENTS_DIR / "slider_thumb_gem.png")
    for fname in ("horizontal_hover_thumb.png", "vertical_hover_thumb.png"):
        gem_out.save(GUI_DIR / "slider" / fname)
    # Idle slider thumb (warm gold-cyan jewel)
    img_i = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    di = ImageDraw.Draw(img_i)
    draw_diamond(di, cx, cy, 12 * S, 12 * S, fill=GOLD + (245,), outline=GOLD_BRIGHT + (255,), width=2 * S)
    draw_diamond(di, cx, cy, 6 * S, 6 * S, fill=CYAN + (235,))
    gem_idle = img_i.resize((36, 36), Image.Resampling.LANCZOS)
    for fname in ("horizontal_idle_thumb.png", "vertical_idle_thumb.png"):
        gem_idle.save(GUI_DIR / "slider" / fname)

    # 10. ornaments/save_slot_ornament.png (410x265) - lace corners + top bookmark ribbon overlay
    W, H = 410 * S, 265 * S
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    def draw_slot_orn(dr):
        draw_gothic_corner(dr, 12 * S, 12 * S, 1, 1, 26 * S, GOLD_BRIGHT + (225,), CYAN + (210,), w=2 * S)
        draw_gothic_corner(dr, W - 12 * S, 12 * S, -1, 1, 26 * S, GOLD_BRIGHT + (225,), CYAN + (210,), w=2 * S)
        draw_gothic_corner(dr, 12 * S, H - 12 * S, 1, -1, 26 * S, GOLD_BRIGHT + (225,), CYAN + (210,), w=2 * S)
        draw_gothic_corner(dr, W - 12 * S, H - 12 * S, -1, -1, 26 * S, GOLD_BRIGHT + (225,), CYAN + (210,), w=2 * S)
        # Top-center bookmark ribbon
        bx = W // 2
        rib = [(bx - 16 * S, 0), (bx + 16 * S, 0), (bx + 16 * S, 30 * S), (bx, 20 * S), (bx - 16 * S, 30 * S)]
        dr.polygon(rib, fill=CRIMSON + (225,), outline=GOLD_BRIGHT + (245,), width=2 * S)
        draw_diamond(dr, bx, 10 * S, 4 * S, 4 * S, fill=GOLD_BRIGHT + (255,))
    img = composite_draw(img, draw_slot_orn)
    img.resize((410, 265), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "save_slot_ornament.png")

    # 11. ornaments/history_timeline_node.png (32x32)
    W = 32 * S
    cx = cy = W // 2
    img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    img = add_glow_layer(img, lambda dr: draw_diamond(dr, cx, cy, 10 * S, 10 * S, fill=CYAN + (210,)), blur_radius=3 * S)
    d = ImageDraw.Draw(img)
    draw_diamond(d, cx, cy, 10 * S, 10 * S, fill=(14, 22, 38, 245), outline=GOLD_BRIGHT + (255,), width=2 * S)
    draw_diamond(d, cx, cy, 5 * S, 5 * S, fill=CYAN_BRIGHT + (255,))
    img.resize((32, 32), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / "history_timeline_node.png")

    # 12. 7 Distinct Page Header Ornamental Ribbons (1200x90)
    def make_header_ribbon(fname, center_motif_fn, accent=CYAN):
        W, H = 1200 * S, 90 * S
        cx, cy = W // 2, H // 2
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        img = add_glow_layer(img, lambda dr: dr.ellipse([cx - 46 * S, cy - 32 * S, cx + 46 * S, cy + 32 * S], outline=accent + (180,), width=4 * S), blur_radius=6 * S)
        def draw_rib(dr):
            # Symmetrical double gilded filigree wings
            dr.line([(60 * S, cy), (cx - 72 * S, cy)], fill=GOLD + (215,), width=2 * S)
            dr.line([(cx + 72 * S, cy), (W - 60 * S, cy)], fill=GOLD + (215,), width=2 * S)
            dr.line([(160 * S, cy - 10 * S), (cx - 110 * S, cy - 10 * S)], fill=GOLD_DARK + (145,), width=S)
            dr.line([(cx + 110 * S, cy - 10 * S), (W - 160 * S, cy - 10 * S)], fill=GOLD_DARK + (145,), width=S)
            dr.line([(160 * S, cy + 10 * S), (cx - 110 * S, cy + 10 * S)], fill=GOLD_DARK + (145,), width=S)
            dr.line([(cx + 110 * S, cy + 10 * S), (W - 160 * S, cy + 10 * S)], fill=GOLD_DARK + (145,), width=S)
            for sx in (60 * S, W - 60 * S):
                draw_diamond(dr, sx, cy, 8 * S, 5 * S, fill=accent + (235,), outline=GOLD_BRIGHT + (255,), width=S)
            for sx in (cx - 160 * S, cx + 160 * S):
                draw_star_4(dr, sx, cy, 10 * S, 3 * S, GOLD_BRIGHT + (240,))
            # Center octagonal plaque
            plaque = chamfer_points(cx - 64 * S, cy - 32 * S, cx + 64 * S, cy + 32 * S, 14 * S)
            dr.polygon(plaque, fill=(11, 15, 26, 235), outline=GOLD_BRIGHT + (245,), width=2 * S)
            center_motif_fn(dr, cx, cy, S)
        img = composite_draw(img, draw_rib)
        img.resize((1200, 90), Image.Resampling.LANCZOS).save(ORNAMENTS_DIR / fname)

    def h_settings(dr, cx, cy, s):
        # Crossed tuning forks + central gear
        dr.ellipse([cx - 16 * s, cy - 16 * s, cx + 16 * s, cy + 16 * s], outline=GOLD_BRIGHT + (245,), width=2 * s)
        for sign in (-1, 1):
            dr.line([(cx - sign * 26 * s, cy + 18 * s), (cx + sign * 26 * s, cy - 18 * s)], fill=CYAN_BRIGHT + (245,), width=2 * s)
        draw_star_4(dr, cx, cy, 11 * s, 3 * s, CYAN_BRIGHT + (255,))

    def h_save(dr, cx, cy, s):
        # Antique score scroll + wax seal
        dr.rectangle([cx - 28 * s, cy - 18 * s, cx + 28 * s, cy + 18 * s], fill=(224, 212, 188, 225), outline=GOLD_DARK + (245,), width=2 * s)
        for dy in (-9, 0, 9):
            dr.line([(cx - 20 * s, cy + dy * s), (cx + 20 * s, cy + dy * s)], fill=(90, 72, 52, 190), width=s)
        dr.ellipse([cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 10 * s], fill=CRIMSON + (250,), outline=GOLD_BRIGHT + (255,), width=2 * s)

    def h_history(dr, cx, cy, s):
        # Feather quill + music note
        dr.polygon([(cx + 28 * s, cy - 22 * s), (cx + 4 * s, cy - 6 * s), (cx - 20 * s, cy + 20 * s), (cx + 14 * s, cy + 2 * s)],
                   fill=IVORY + (235,), outline=GOLD_BRIGHT + (245,), width=2 * s)
        dr.ellipse([cx - 28 * s, cy - 6 * s, cx - 16 * s, cy + 4 * s], fill=CYAN_BRIGHT + (240,))
        dr.line([(cx - 17 * s, cy - 1 * s), (cx - 17 * s, cy - 22 * s)], fill=CYAN_BRIGHT + (240,), width=2 * s)

    def h_gallery(dr, cx, cy, s):
        # Twin stained glass rose prisms
        for dx in (-18 * s, 18 * s):
            dr.ellipse([cx + dx - 14 * s, cy - 14 * s, cx + dx + 14 * s, cy + 14 * s], outline=CYAN_BRIGHT + (225,), width=2 * s)
            draw_star_4(dr, cx + dx, cy, 10 * s, 3 * s, GOLD_BRIGHT + (245,))
        draw_diamond(dr, cx, cy, 10 * s, 18 * s, fill=CYAN + (225,), outline=GOLD_BRIGHT + (255,), width=2 * s)

    def h_evidence(dr, cx, cy, s):
        # Prism magnifying lens + Chladni ring
        dr.ellipse([cx - 20 * s, cy - 20 * s, cx + 12 * s, cy + 12 * s], fill=(60, 150, 185, 130), outline=GOLD_BRIGHT + (255,), width=3 * s)
        dr.line([(cx + 8 * s, cy + 8 * s), (cx + 26 * s, cy + 22 * s)], fill=GOLD_BRIGHT + (255,), width=4 * s)
        draw_star_4(dr, cx - 4 * s, cy - 4 * s, 9 * s, 3 * s, CYAN_BRIGHT + (255,))

    def h_bond(dr, cx, cy, s):
        # Intertwined harmonic ribbons + crescent
        dr.arc([cx - 32 * s, cy - 16 * s, cx + 6 * s, cy + 16 * s], 0, 360, fill=(224, 90, 120, 235), width=2 * s)
        dr.arc([cx - 6 * s, cy - 16 * s, cx + 32 * s, cy + 16 * s], 0, 360, fill=CYAN_BRIGHT + (235,), width=2 * s)
        draw_star_4(dr, cx, cy, 10 * s, 3 * s, GOLD_BRIGHT + (255,))

    def h_chapter(dr, cx, cy, s):
        # Clockwork astrolabe time-wheel + triple moon
        dr.ellipse([cx - 20 * s, cy - 20 * s, cx + 20 * s, cy + 20 * s], outline=GOLD_BRIGHT + (245,), width=2 * s)
        dr.ellipse([cx - 12 * s, cy - 12 * s, cx + 12 * s, cy + 12 * s], outline=CYAN + (220,), width=2 * s)
        for dx in (-38 * s, 38 * s):
            dr.ellipse([cx + dx - 7 * s, cy - 7 * s, cx + dx + 7 * s, cy + 7 * s], outline=GOLD_BRIGHT + (210,), width=2 * s)
        draw_star_4(dr, cx, cy, 12 * s, 3 * s, CYAN_BRIGHT + (255,))

    make_header_ribbon("settings_header.png", h_settings, CYAN)
    make_header_ribbon("save_header.png", h_save, GOLD_BRIGHT)
    make_header_ribbon("history_header.png", h_history, CYAN)
    make_header_ribbon("gallery_header.png", h_gallery, CYAN_BRIGHT)
    make_header_ribbon("evidence_header.png", h_evidence, GOLD_BRIGHT)
    make_header_ribbon("bond_header.png", h_bond, (224, 90, 120))
    make_header_ribbon("chapter_header.png", h_chapter, CYAN)


def build_ornaments_qa_sheet():
    """Assemble visual contact sheet raw_renders/qa_ui_ornaments_sheet.jpg for inspection."""
    from PIL import ImageFont
    W, H = 1920, 1480
    sheet = Image.new("RGB", (W, H), (10, 13, 22))
    draw = ImageDraw.Draw(sheet)
    font_path = ROOT / "game" / "fonts" / "NotoSansSC-Bold.ttf"
    try:
        fnt = ImageFont.truetype(str(font_path), 15)
    except Exception:
        fnt = ImageFont.load_default()

    def paste_rgba(rel_path, x, y, max_w=None, max_h=None, label=None):
        p = UI_DIR / rel_path
        im = Image.open(p).convert("RGBA")
        if max_w or max_h:
            im.thumbnail((max_w or im.width, max_h or im.height), Image.Resampling.LANCZOS)
        sheet.paste(im, (x, y), im)
        if label:
            draw.text((x, y + im.height + 6), label, font=fnt, fill=(212, 175, 106))

    draw.text((36, 18), "QA UI & BAROQUE ORNAMENTS SHEET — NOCTURNE OF GLASS BELLS", font=fnt, fill=(127, 216, 232))

    # Row 1: Upgraded textbox_bg.png
    paste_rgba("textbox_bg.png", 36, 54, max_w=1320, max_h=215, label="textbox_bg.png (1920x290)")
    paste_rgba("ornaments/textbox_corner_glow.png", 1390, 54, label="textbox_corner_glow (180x140)")
    paste_rgba("ornaments/textbox_gear.png", 1605, 54, label="textbox_gear (120x120)")
    paste_rgba("ornaments/ctc_fork.png", 1775, 86, label="ctc_fork (48x48)")

    # Row 2: 7 Voice Emblems + Timeline Node + Slider Thumb
    emblems = [
        "ornaments/emblem_shiori.png", "ornaments/emblem_saya.png", "ornaments/emblem_rin.png",
        "ornaments/emblem_rion.png", "ornaments/emblem_kanade.png", "ornaments/emblem_klein.png",
        "ornaments/emblem_mirror.png",
    ]
    for i, ep in enumerate(emblems):
        paste_rgba(ep, 36 + i * 168, 304, label=Path(ep).stem)
    paste_rgba("ornaments/history_timeline_node.png", 1230, 336, label="timeline_node")
    paste_rgba("ornaments/slider_thumb_gem.png", 1368, 334, label="slider_thumb_gem")
    paste_rgba("ornaments/save_slot_ornament.png", 1524, 286, max_w=350, max_h=215, label="save_slot_ornament")

    # Row 3: Clock Dial, Arch Frame, Settings Card, Scale Bar
    paste_rgba("ornaments/menu_clock_dial.png", 36, 456, max_w=330, max_h=330, label="menu_clock_dial (680x680)")
    paste_rgba("ornaments/menu_arch_frame.png", 400, 456, max_w=195, max_h=345, label="menu_arch_frame (520x960)")
    paste_rgba("ornaments/settings_card.png", 648, 456, max_w=260, max_h=345, label="settings_card (450x620)")
    paste_rgba("ornaments/settings_scale_bar.png", 948, 456, max_w=46, max_h=345, label="scale_bar")

    # Row 4: 7 Header Banners
    headers = [
        "ornaments/settings_header.png",
        "ornaments/save_header.png",
        "ornaments/history_header.png",
        "ornaments/gallery_header.png",
        "ornaments/evidence_header.png",
        "ornaments/bond_header.png",
        "ornaments/chapter_header.png",
    ]
    for idx, hp in enumerate(headers):
        col_x = 1050 if idx < 4 else 36
        row_y = (460 + idx * 96) if idx < 4 else (880 + (idx - 4) * 110)
        paste_rgba(hp, col_x, row_y, max_w=820, max_h=68, label=Path(hp).name)

    sheet.save(RAW_DIR / "qa_ui_ornaments_sheet.jpg", quality=92)
    print(f"Saved QA sheet: {RAW_DIR / 'qa_ui_ornaments_sheet.jpg'}")


def _draw_thorn_vine(draw: ImageDraw.ImageDraw, pts: list[tuple[float, float]], col, thorn_col, width: int = 2, thorn_len: float = 8.0, step: int = 2):
    """Draw a delicate gothic vine polyline with alternating pointed thorns along normals."""
    if len(pts) < 2:
        return
    draw.line(pts, fill=col, width=width, joint="curve")
    for i in range(1, len(pts) - 1, step):
        x0, y0 = pts[i - 1]
        x1, y1 = pts[i + 1]
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy)
        if ln < 1e-3:
            continue
        nx, ny = -dy / ln, dx / ln
        sign = 1.0 if ((i // step) % 2 == 0) else -1.0
        px, py = pts[i]
        tx = px + (dx / ln) * (thorn_len * 0.45) + nx * thorn_len * sign
        ty = py + (dy / ln) * (thorn_len * 0.45) + ny * thorn_len * sign
        base_b = (px - (dx / ln) * (thorn_len * 0.25), py - (dy / ln) * (thorn_len * 0.25))
        base_f = (px + (dx / ln) * (thorn_len * 0.25), py + (dy / ln) * (thorn_len * 0.25))
        draw.polygon([base_b, (tx, ty), base_f], fill=thorn_col)


def generate_witch_ui_and_android():
    """Generate witch-trial asymmetric irregular UI buttons/icons, ripples, dual-color sliders, and Android APK assets."""
    # ------------------------------------------------------------------
    # 1. Irregular Witch Seal Swallowtail Buttons (420x74 @2x supersampled)
    # ------------------------------------------------------------------
    S = 2
    BW, BH = 420 * S, 74 * S
    cx, cy = 44 * S, 37 * S
    cr = 27 * S  # left circular rune cradle radius

    # Ribbon polygon starting out of circular cradle toward pointed swallowtail tip
    ribbon_pts = [
        (cx + 12 * S, cy - 23 * S),
        (cx + 46 * S, cy - 24 * S),
        (268 * S, 13 * S),
        (411 * S, 15 * S),      # upper dagger tip
        (381 * S, 37 * S),      # deep swallowtail V-notch
        (416 * S, 61 * S),      # extended lower crescent spear tip
        (262 * S, 60 * S),
        (cx + 44 * S, cy + 24 * S),
        (cx + 12 * S, cy + 23 * S),
    ]

    for state in ("idle", "hover", "selected"):
        is_hover = state == "hover"
        is_sel = state == "selected"

        # Alpha silhouette mask = left disc + swallowtail ribbon
        sil = Image.new("L", (BW, BH), 0)
        sd = ImageDraw.Draw(sil)
        sd.polygon(ribbon_pts, fill=255)
        sd.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=255)
        # Subtle lower-left gothic spire cusp beneath cradle
        sd.polygon([(cx - 10 * S, cy + cr - 2 * S), (cx, cy + cr + 7 * S), (cx + 10 * S, cy + cr - 2 * S)], fill=255)
        sd.polygon([(cx - 10 * S, cy - cr + 2 * S), (cx, cy - cr - 7 * S), (cx + 10 * S, cy - cr + 2 * S)], fill=255)

        base = Image.new("RGBA", (BW, BH), (0, 0, 0, 0))
        if is_hover:
            def _hover_glow(gd):
                gd.polygon(ribbon_pts, outline=(196, 46, 86, 210), width=10 * S)
                gd.line([(180 * S, 15 * S), (411 * S, 15 * S), (381 * S, 37 * S), (416 * S, 61 * S)],
                        fill=(127, 224, 240, 220), width=7 * S)
                gd.ellipse([cx - cr - 2 * S, cy - cr - 2 * S, cx + cr + 2 * S, cy + cr + 2 * S],
                           outline=(242, 200, 128, 200), width=7 * S)
            base = add_glow_layer(base, _hover_glow, blur_radius=7.5 * S)
        elif is_sel:
            def _sel_glow(gd):
                gd.polygon(ribbon_pts, outline=(212, 175, 106, 175), width=7 * S)
            base = add_glow_layer(base, _sel_glow, blur_radius=5.0 * S)

        # Horizontal + vertical gradient inside silhouette
        xx = np.linspace(0.0, 1.0, BW)[None, :]
        yy = np.linspace(0.0, 1.0, BH)[:, None]
        grad = np.zeros((BH, BW, 4), dtype=np.float32)
        if is_hover:
            # Deep crimson-plum left -> luminous midnight-cyan right
            r = 46 * (1 - xx) + 18 * xx + 12 * (1 - np.abs(yy - 0.5) * 2)
            g = 14 * (1 - xx) + 46 * xx + 16 * (1 - yy)
            b = 44 * (1 - xx) + 74 * xx + 14 * yy
            a = 246 - 24 * np.clip((xx - 0.85) / 0.15, 0, 1)
        elif is_sel:
            r = 36 * (1 - xx) + 22 * xx
            g = 24 * (1 - xx) + 34 * xx
            b = 58 * (1 - xx) + 64 * xx
            a = 242 - 22 * np.clip((xx - 0.85) / 0.15, 0, 1)
        else:
            r = 22 * (1 - xx) + 10 * xx
            g = 14 * (1 - xx) + 18 * xx
            b = 38 * (1 - xx) + 36 * xx
            a = 232 - 30 * np.clip((xx - 0.85) / 0.15, 0, 1)
        grad[:, :, 0] = r
        grad[:, :, 1] = g
        grad[:, :, 2] = b
        grad[:, :, 3] = a
        grad_img = Image.fromarray(np.clip(grad, 0, 255).astype(np.uint8), "RGBA")
        fill_layer = Image.new("RGBA", (BW, BH), (0, 0, 0, 0))
        fill_layer.paste(grad_img, (0, 0), sil)
        base = Image.alpha_composite(base, fill_layer)

        # Filigree details (clean alpha composite)
        def _draw_witch_filigree(bd):
            gold_rim = (246, 218, 152, 250) if (is_hover or is_sel) else (204, 168, 102, 232)
            gold_dim = (165, 130, 72, 190)
            cyan_hi = (155, 238, 252, 240) if is_hover else (127, 216, 232, 120)
            crimson_accent = (214, 60, 92, 230) if is_hover else (150, 42, 66, 175)

            # Outer ribbon double rim + diagonal blade bevel
            bd.line(ribbon_pts + [ribbon_pts[0]], fill=gold_rim, width=2 * S)
            inner_rib = [
                (cx + 22 * S, cy - 17 * S),
                (394 * S, 20 * S),
                (371 * S, 37 * S),
                (398 * S, 55 * S),
                (cx + 22 * S, cy + 17 * S),
            ]
            bd.line(inner_rib, fill=cyan_hi if is_hover else gold_dim, width=max(1, int(1.4 * S)))

            # Delicate thorny edge barbs along top & bottom edges of ribbon
            top_vine = [(cx + 42 * S + k * 28 * S, 14 * S + (1 if k % 2 == 0 else -1) * 1.2 * S) for k in range(11)]
            _draw_thorn_vine(bd, top_vine, gold_rim, crimson_accent, width=S, thorn_len=5.5 * S, step=2)
            bot_vine = [(cx + 46 * S + k * 28 * S, 60 * S + (-1 if k % 2 == 0 else 1) * 1.2 * S) for k in range(11)]
            _draw_thorn_vine(bd, bot_vine, gold_rim, crimson_accent, width=S, thorn_len=5.0 * S, step=2)

            # Circular rune cradle on left
            bd.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(16, 11, 30, 245), outline=gold_rim, width=2 * S)
            bd.ellipse([cx - cr + 5 * S, cy - cr + 5 * S, cx + cr - 5 * S, cy + cr - 5 * S],
                       outline=cyan_hi if is_hover else gold_dim, width=S)
            # Top/Bottom gothic finial cusps
            bd.polygon([(cx - 8 * S, cy - cr + 2 * S), (cx, cy - cr - 7 * S), (cx + 8 * S, cy - cr + 2 * S)],
                       fill=crimson_accent, outline=gold_rim)
            bd.polygon([(cx - 8 * S, cy + cr - 2 * S), (cx, cy + cr + 7 * S), (cx + 8 * S, cy + cr - 2 * S)],
                       fill=crimson_accent, outline=gold_rim)
            # Crescent bracket embracing right side of cradle
            bd.arc([cx - cr + 2 * S, cy - cr + 2 * S, cx + cr + 10 * S, cy + cr - 2 * S],
                   start=-72, end=72, fill=gold_rim, width=2 * S)

            # Swallowtail notch inner jewel + hover 4-point star
            draw_diamond(bd, 372 * S, 37 * S, 5 * S, 5 * S,
                         fill=CYAN_BRIGHT + (255,) if is_hover else CRIMSON + (235,), outline=gold_rim)
            if is_hover or is_sel:
                draw_star_4(bd, 405 * S, 17 * S, 11 * S if is_hover else 8 * S, 2.8 * S, CYAN_BRIGHT + (255,))
                draw_star_4(bd, 405 * S, 17 * S, 6 * S, 1.5 * S, (255, 255, 255, 255))

        base = composite_draw(base, _draw_witch_filigree)
        base.resize((420, 74), Image.Resampling.LANCZOS).save(WITCH_DIR / f"btn_witch_{state}.png")

    # ------------------------------------------------------------------
    # 2. Seven Bespoke Witch Menu Rune Icons (44x44 @2x = 88x88)
    # ------------------------------------------------------------------
    def _new_ico():
        return Image.new("RGBA", (88, 88), (0, 0, 0, 0))

    def _finish_ico(im, name):
        im.resize((44, 44), Image.Resampling.LANCZOS).save(WITCH_DIR / name)

    # ico_start: glowing silver-cyan tuning fork + star resonance
    im = _new_ico()
    im = add_glow_layer(im, lambda d: d.line([(44, 16), (44, 72)], fill=CYAN + (210,), width=7), blur_radius=5)
    def _ico_start(d):
        d.line([(44, 44), (44, 74)], fill=GOLD_BRIGHT + (255,), width=4)
        d.arc([28, 16, 60, 50], start=0, end=180, fill=CYAN_BRIGHT + (255,), width=4)
        d.line([(28, 14), (28, 34)], fill=CYAN_BRIGHT + (255,), width=4)
        d.line([(60, 14), (60, 34)], fill=CYAN_BRIGHT + (255,), width=4)
        draw_star_4(d, 44, 24, 11, 3, (255, 250, 232, 255))
        draw_diamond(d, 44, 73, 5, 5, fill=GOLD_BRIGHT + (255,))
    _finish_ico(composite_draw(im, _ico_start), "ico_start.png")

    # ico_continue: reversed pocket watch (counter-clockwise arrow + hands)
    im = _new_ico()
    def _ico_cont(d):
        d.ellipse([20, 22, 68, 70], fill=(22, 16, 40, 220), outline=GOLD_BRIGHT + (255,), width=4)
        d.ellipse([26, 28, 62, 64], outline=CYAN + (200,), width=2)
        d.rectangle([38, 12, 50, 22], outline=GOLD_BRIGHT + (255,), width=3)
        d.arc([34, 6, 54, 20], 180, 360, fill=GOLD_BRIGHT + (255,), width=3)
        d.line([(44, 46), (44, 31)], fill=CYAN_BRIGHT + (255,), width=3)
        d.line([(44, 46), (32, 52)], fill=GOLD_BRIGHT + (255,), width=3)
        # small reverse-arrow horn on top-left
        d.polygon([(20, 30), (13, 38), (24, 40)], fill=CRIMSON_BRIGHT + (255,))
    _finish_ico(composite_draw(im, _ico_cont), "ico_continue.png")

    # ico_load: wax-sealed gothic music score scroll
    im = _new_ico()
    def _ico_load(d):
        d.rounded_rectangle([22, 16, 66, 72], radius=6, fill=(28, 22, 46, 230), outline=GOLD + (250,), width=3)
        for y in (30, 39, 48):
            d.line([(29, y), (59, y)], fill=CYAN + (185,), width=2)
        # crimson wax seal bottom-right
        d.ellipse([44, 52, 68, 76], fill=CRIMSON_BRIGHT + (255,), outline=GOLD_BRIGHT + (255,), width=2)
        draw_star_4(d, 56, 64, 7, 2, GOLD_BRIGHT + (255,))
    _finish_ico(composite_draw(im, _ico_load), "ico_load.png")

    # ico_chapter: astrolabe bell ring
    im = _new_ico()
    def _ico_chap(d):
        d.ellipse([16, 16, 72, 72], outline=GOLD_BRIGHT + (255,), width=3)
        d.ellipse([24, 24, 64, 64], outline=CYAN + (220,), width=2)
        for k in range(4):
            a = k * math.pi / 4
            d.line([(44 - 24 * math.cos(a), 44 - 24 * math.sin(a)),
                    (44 + 24 * math.cos(a), 44 + 24 * math.sin(a))], fill=GOLD + (180,), width=2)
        draw_diamond(d, 44, 44, 9, 11, fill=CYAN_BRIGHT + (245,), outline=GOLD_BRIGHT + (255,), width=2)
    _finish_ico(composite_draw(im, _ico_chap), "ico_chapter.png")

    # ico_gallery: blooming crimson thorn rose
    im = _new_ico()
    im = add_glow_layer(im, lambda d: d.ellipse([26, 20, 62, 54], fill=CRIMSON + (170,)), blur_radius=5)
    def _ico_gal(d):
        d.line([(44, 48), (44, 76)], fill=GOLD + (245,), width=3)
        d.polygon([(44, 60), (54, 56), (46, 64)], fill=GOLD_BRIGHT + (255,))
        d.polygon([(44, 67), (34, 63), (42, 71)], fill=GOLD_BRIGHT + (255,))
        d.ellipse([24, 18, 64, 52], fill=CRIMSON + (245,), outline=GOLD_BRIGHT + (245,), width=2)
        d.ellipse([30, 22, 58, 46], fill=CRIMSON_BRIGHT + (250,), outline=(255, 190, 205, 220), width=2)
        d.arc([36, 26, 52, 42], 20, 300, fill=GOLD_BRIGHT + (255,), width=2)
    _finish_ico(composite_draw(im, _ico_gal), "ico_gallery.png")

    # ico_settings: tuning gear + crescent moon
    im = _new_ico()
    def _ico_set(d):
        cx0, cy0 = 44, 44
        for k in range(8):
            ang = k * math.pi / 4
            tx, ty = cx0 + 24 * math.cos(ang), cy0 + 24 * math.sin(ang)
            d.ellipse([tx - 4, ty - 4, tx + 4, ty + 4], fill=GOLD_BRIGHT + (255,))
        d.ellipse([22, 22, 66, 66], fill=(20, 18, 38, 235), outline=GOLD_BRIGHT + (255,), width=4)
    im = composite_draw(im, _ico_set)
    # Apply crescent moon cleanly via alpha mask composite
    moon_m = Image.new("L", (88, 88), 0)
    ImageDraw.Draw(moon_m).ellipse([28, 28, 60, 60], fill=255)
    ImageDraw.Draw(moon_m).ellipse([37, 25, 67, 55], fill=0)
    moon_layer = Image.new("RGBA", (88, 88), (0, 0, 0, 0))
    moon_layer.paste(Image.new("RGBA", (88, 88), CYAN_BRIGHT + (255,)), (0, 0), moon_m)
    _finish_ico(Image.alpha_composite(im, moon_layer), "ico_settings.png")

    # ico_quit: thorn-wrapped gothic skeleton key
    im = _new_ico()
    def _ico_quit(d):
        d.ellipse([24, 14, 64, 46], outline=GOLD_BRIGHT + (255,), width=4)
        draw_diamond(d, 44, 30, 8, 8, fill=CRIMSON_BRIGHT + (245,), outline=GOLD_BRIGHT + (255,))
        d.line([(44, 46), (44, 76)], fill=GOLD_BRIGHT + (255,), width=4)
        d.line([(44, 63), (58, 63)], fill=CYAN_BRIGHT + (255,), width=4)
        d.line([(44, 72), (55, 72)], fill=GOLD_BRIGHT + (255,), width=4)
    _finish_ico(composite_draw(im, _ico_quit), "ico_quit.png")

    # ------------------------------------------------------------------
    # 3. Title Slash Ornament (720x84 @2x)
    # ------------------------------------------------------------------
    TW, TH = 720 * S, 84 * S
    slash_im = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    # Main tilted gilded blade slash from left-bottom-ish to right-top-ish
    blade_pts = [
        (16 * S, 54 * S),
        (296 * S, 41 * S),
        (360 * S, 36 * S),
        (424 * S, 37 * S),
        (706 * S, 26 * S),
        (424 * S, 43 * S),
        (360 * S, 48 * S),
        (296 * S, 47 * S),
    ]
    slash_im = add_glow_layer(
        slash_im,
        lambda d: d.line([(26 * S, 53 * S), (700 * S, 26 * S)], fill=(127, 216, 232, 165), width=6 * S),
        blur_radius=7 * S,
    )
    def _draw_slash(d):
        d.polygon(blade_pts, fill=GOLD_BRIGHT + (245,), outline=(255, 245, 215, 255))
        # Subtle inner cyan sheen line along upper blade edge
        d.line([(40 * S, 51 * S), (684 * S, 27 * S)], fill=CYAN_BRIGHT + (220,), width=max(1, S))
        # Intertwined crimson rose thorn vine wrapping horizontally along slash
        vine_pts = []
        for i in range(44):
            t = i / 43.0
            vx = (64 + t * 588) * S
            vy = (50 - t * 22 + math.sin(t * math.pi * 6.0) * 11.0) * S
            vine_pts.append((vx, vy))
        _draw_thorn_vine(d, vine_pts, (186, 48, 78, 225), GOLD + (235,), width=max(2, int(1.6 * S)), thorn_len=6.5 * S, step=3)
        # Tiny crimson rosebuds at wave crests
        for t in (0.24, 0.76):
            rx = (64 + t * 588) * S
            ry = (50 - t * 22) * S
            d.ellipse([rx - 5 * S, ry - 5 * S, rx + 5 * S, ry + 5 * S], fill=CRIMSON_BRIGHT + (250,), outline=GOLD_BRIGHT + (255,))
        # Central gothic crossguard star
        draw_star_4(d, 360 * S, 42 * S, 26 * S, 6 * S, GOLD_BRIGHT + (255,))
        draw_star_4(d, 360 * S, 42 * S, 14 * S, 3 * S, CYAN_BRIGHT + (255,))
        # Floating cyan sparkles
        for sx, sy, sr in [(140, 28, 5), (235, 62, 4), (492, 18, 5), (590, 52, 4), (668, 20, 6)]:
            draw_star_4(d, sx * S, sy * S, sr * S, sr * 0.28 * S, CYAN_BRIGHT + (235,))
    slash_im = composite_draw(slash_im, _draw_slash)
    slash_im.resize((720, 84), Image.Resampling.LANCZOS).save(WITCH_DIR / "title_slash_ornament.png")

    # ------------------------------------------------------------------
    # 4. Witch Crest Halo (520x520 @2x = 1040x1040 -> 520x520)
    # ------------------------------------------------------------------
    CW = 520 * S
    cc = CW * 0.5
    halo = Image.new("RGBA", (CW, CW), (0, 0, 0, 0))
    halo = add_glow_layer(
        halo,
        lambda d: d.ellipse([cc - 210 * S, cc - 210 * S, cc + 210 * S, cc + 210 * S], outline=(168, 40, 80, 125), width=8 * S),
        blur_radius=12 * S,
    )
    def _draw_halo(d):
        # Concentric alchemical gold & cyan rings
        for rad, col, w in [
            (238 * S, GOLD + (165,), 2 * S),
            (226 * S, CRIMSON + (145,), max(1, S)),
            (196 * S, GOLD_DARK + (155,), 2 * S),
            (158 * S, CYAN + (135,), max(1, int(1.5 * S))),
            (116 * S, GOLD + (155,), max(1, int(1.5 * S))),
            (62 * S, CYAN_BRIGHT + (165,), max(1, S)),
        ]:
            d.ellipse([cc - rad, cc - rad, cc + rad, cc + rad], outline=col, width=w)

        # 8-pointed overlapping gothic sacred star squares
        for offset in (0.0, math.pi / 4.0):
            sq = [(cc + 194 * S * math.cos(offset + k * math.pi / 2),
                   cc + 194 * S * math.sin(offset + k * math.pi / 2)) for k in range(4)]
            d.polygon(sq, outline=GOLD + (135,))
        # Radiating rose window spokes
        for k in range(16):
            ang = k * math.pi / 8.0
            r0 = 64 * S if k % 2 == 0 else 118 * S
            d.line([(cc + r0 * math.cos(ang), cc + r0 * math.sin(ang)),
                    (cc + 224 * S * math.cos(ang), cc + 224 * S * math.sin(ang))],
                   fill=GOLD_DARK + (105,), width=max(1, S))
        # 12 Lunar phase medallions around outer track (radius 212)
        for k in range(12):
            ang = k * math.pi / 6.0 - math.pi / 2.0
            mx = cc + 212 * S * math.cos(ang)
            my = cc + 212 * S * math.sin(ang)
            mr = 11 * S
            if k % 3 == 0:
                draw_star_4(d, mx, my, mr * 1.15, mr * 0.35, GOLD_BRIGHT + (210,))
            else:
                d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=CRIMSON + (185,), outline=GOLD + (210,), width=max(1, S))
                if k % 2 == 1:
                    d.ellipse([mx - mr * 0.4, my - mr, mx + mr * 1.1, my + mr], fill=(10, 8, 22, 215))
        # Central subtle gothic diamond compass
        draw_star_4(d, cc, cc, 58 * S, 16 * S, (127, 216, 232, 110))
        draw_star_4(d, cc, cc, 34 * S, 8 * S, GOLD_BRIGHT + (165,))
    halo = composite_draw(halo, _draw_halo)
    halo.resize((520, 520), Image.Resampling.LANCZOS).save(WITCH_DIR / "witch_crest_halo.png")

    # ------------------------------------------------------------------
    # 5. Click Ripple Star (128x128) & Magic Halo Ring (160x160)
    # ------------------------------------------------------------------
    RS = 128 * S
    rstar = Image.new("RGBA", (RS, RS), (0, 0, 0, 0))
    rstar = add_glow_layer(
        rstar,
        lambda d: draw_star_4(d, RS / 2, RS / 2, 54 * S, 11 * S, CYAN_BRIGHT + (235,)),
        blur_radius=8 * S,
    )
    def _draw_rstar(d):
        draw_star_4(d, RS / 2, RS / 2, 52 * S, 9 * S, GOLD_BRIGHT + (245,))
        draw_star_4(d, RS / 2, RS / 2, 36 * S, 6 * S, CYAN_BRIGHT + (255,))
        draw_star_4(d, RS / 2, RS / 2, 18 * S, 4 * S, (255, 255, 255, 255))
    rstar = composite_draw(rstar, _draw_rstar)
    rstar.resize((128, 128), Image.Resampling.LANCZOS).save(WITCH_DIR / "ripple_star.png")

    RR = 160 * S
    rring = Image.new("RGBA", (RR, RR), (0, 0, 0, 0))
    rring = add_glow_layer(
        rring,
        lambda d: d.ellipse([18 * S, 18 * S, RR - 18 * S, RR - 18 * S], outline=CYAN_BRIGHT + (225,), width=4 * S),
        blur_radius=6 * S,
    )
    def _draw_rring(d):
        d.ellipse([20 * S, 20 * S, RR - 20 * S, RR - 20 * S], outline=CYAN_BRIGHT + (245,), width=2 * S)
        d.ellipse([28 * S, 28 * S, RR - 28 * S, RR - 28 * S], outline=GOLD_BRIGHT + (210,), width=max(1, S))
        for k in range(8):
            ang = k * math.pi / 4.0
            d.line([(RR / 2 + 54 * S * math.cos(ang), RR / 2 + 54 * S * math.sin(ang)),
                    (RR / 2 + 68 * S * math.cos(ang), RR / 2 + 68 * S * math.sin(ang))],
                   fill=GOLD_BRIGHT + (240,), width=max(1, int(1.5 * S)))
    rring = composite_draw(rring, _draw_rring)
    rring.resize((160, 160), Image.Resampling.LANCZOS).save(WITCH_DIR / "ripple_ring.png")

    # ------------------------------------------------------------------
    # 6. Crimson-to-Cyan Dual-Color Mixer Slider Track (480x18 @2x)
    # ------------------------------------------------------------------
    SW, SH = 480 * S, 18 * S
    x_t = np.linspace(0.0, 1.0, SW)[None, :]
    # Active track: crimson (#C83254) -> warm gold (#E6B974) -> ice cyan (#7FD8E8)
    bar_arr = np.zeros((SH, SW, 4), dtype=np.float32)
    r_c = np.where(x_t < 0.5, 200 * (1 - x_t * 2) + 230 * (x_t * 2), 230 * (1 - (x_t - 0.5) * 2) + 127 * ((x_t - 0.5) * 2))
    g_c = np.where(x_t < 0.5, 50 * (1 - x_t * 2) + 185 * (x_t * 2), 185 * (1 - (x_t - 0.5) * 2) + 224 * ((x_t - 0.5) * 2))
    b_c = np.where(x_t < 0.5, 84 * (1 - x_t * 2) + 116 * (x_t * 2), 116 * (1 - (x_t - 0.5) * 2) + 240 * ((x_t - 0.5) * 2))
    bar_arr[:, :, 0] = r_c
    bar_arr[:, :, 1] = g_c
    bar_arr[:, :, 2] = b_c
    bar_arr[:, :, 3] = 248
    mask_bar = Image.new("L", (SW, SH), 0)
    ImageDraw.Draw(mask_bar).rounded_rectangle([2 * S, 4 * S, SW - 2 * S, SH - 4 * S], radius=5 * S, fill=255)
    bar_active = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    bar_active.paste(Image.fromarray(np.clip(bar_arr, 0, 255).astype(np.uint8), "RGBA"), (0, 0), mask_bar)
    bar_active = composite_draw(
        bar_active,
        lambda d: d.rounded_rectangle([2 * S, 4 * S, SW - 2 * S, SH - 4 * S], radius=5 * S, outline=GOLD_BRIGHT + (245,), width=max(1, S)),
    )
    bar_active.resize((480, 18), Image.Resampling.LANCZOS).save(WITCH_DIR / "slider_crimson_cyan_bar.png")

    bar_idle = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    bar_idle = composite_draw(
        bar_idle,
        lambda d: d.rounded_rectangle([2 * S, 5 * S, SW - 2 * S, SH - 5 * S], radius=4 * S,
                                      fill=(14, 12, 28, 225), outline=GOLD_DARK + (190,), width=max(1, S)),
    )
    bar_idle.resize((480, 18), Image.Resampling.LANCZOS).save(WITCH_DIR / "slider_idle_bar.png")

    # ------------------------------------------------------------------
    # 6b. Five Delicate Gothic Witch Mini-Ornaments
    # ------------------------------------------------------------------
    # mini_bell_pendant (90x180 @2x = 180x360): golden chain + bow clasp + crystal glass bell + ruby clapper
    BW_P, BH_P = 90 * S, 180 * S
    bell_im = Image.new("RGBA", (BW_P, BH_P), (0, 0, 0, 0))
    bell_im = add_glow_layer(
        bell_im,
        lambda d: d.polygon(
            [(45 * S, 64 * S), (58 * S, 76 * S), (72 * S, 134 * S), (18 * S, 134 * S), (32 * S, 76 * S)],
            fill=(127, 216, 232, 130),
        ),
        blur_radius=7 * S,
    )
    def _draw_mini_bell(d):
        cxp = 45 * S
        # Fine golden chain links from top y=0 down to bow clasp y=56
        for k in range(6):
            ly = (4 + k * 9) * S
            d.ellipse([cxp - 3.2 * S, ly, cxp + 3.2 * S, ly + 8 * S], outline=GOLD_BRIGHT + (245,), width=max(1, S))
        # Filigree bow clasp
        d.polygon([(cxp, 56 * S), (cxp - 16 * S, 48 * S), (cxp - 12 * S, 62 * S)], fill=GOLD + (235,), outline=GOLD_BRIGHT + (255,))
        d.polygon([(cxp, 56 * S), (cxp + 16 * S, 48 * S), (cxp + 12 * S, 62 * S)], fill=GOLD + (235,), outline=GOLD_BRIGHT + (255,))
        draw_diamond(d, cxp, 57 * S, 6 * S, 6 * S, fill=CRIMSON_BRIGHT + (255,), outline=GOLD_BRIGHT + (255,))
        # Translucent crystal bell skirt with curved flared lip
        bell_poly = [
            (cxp, 64 * S),
            (cxp + 14 * S, 76 * S),
            (cxp + 23 * S, 114 * S),
            (cxp + 31 * S, 135 * S),
            (cxp - 31 * S, 135 * S),
            (cxp - 23 * S, 114 * S),
            (cxp - 14 * S, 76 * S),
        ]
        d.polygon(bell_poly, fill=(104, 198, 226, 175), outline=GOLD_BRIGHT + (250,))
        # Vertical glass facet highlight & engraved gold lattice
        d.line([(cxp - 8 * S, 78 * S), (cxp - 17 * S, 130 * S)], fill=(235, 252, 255, 225), width=max(2, S))
        d.line([(cxp + 8 * S, 78 * S), (cxp + 15 * S, 130 * S)], fill=GOLD + (175,), width=max(1, S))
        d.arc([cxp - 31 * S, 127 * S, cxp + 31 * S, 143 * S], 0, 180, fill=GOLD_BRIGHT + (255,), width=2 * S)
        # Hanging crimson ruby clapper + bottom four-point star charm
        d.line([(cxp, 135 * S), (cxp, 154 * S)], fill=GOLD_BRIGHT + (245,), width=max(1, S))
        d.ellipse([cxp - 6 * S, 137 * S, cxp + 6 * S, 149 * S], fill=CRIMSON_BRIGHT + (255,), outline=GOLD_BRIGHT + (255,))
        draw_star_4(d, cxp, 162 * S, 10 * S, 3 * S, CYAN_BRIGHT + (250,))
    bell_im = composite_draw(bell_im, _draw_mini_bell)
    bell_im.resize((90, 180), Image.Resampling.LANCZOS).save(WITCH_DIR / "mini_bell_pendant.png")

    # mini_wax_seal (48x48 @2x = 96x96)
    MW = 48 * S
    wax = Image.new("RGBA", (MW, MW), (0, 0, 0, 0))
    wax = add_glow_layer(wax, lambda d: d.ellipse([8 * S, 8 * S, MW - 8 * S, MW - 8 * S], fill=CRIMSON + (140,)), blur_radius=4 * S)
    def _draw_wax(d):
        # Organic uneven wax pool + raised ring
        d.ellipse([6 * S, 7 * S, MW - 5 * S, MW - 6 * S], fill=(140, 24, 48, 248), outline=(226, 178, 108, 240), width=max(2, S))
        d.ellipse([10 * S, 10 * S, MW - 10 * S, MW - 10 * S], fill=(176, 34, 62, 248), outline=GOLD_BRIGHT + (235,), width=max(1, S))
        draw_star_4(d, MW / 2, MW / 2, 11 * S, 3.2 * S, GOLD_BRIGHT + (255,))
        d.ellipse([MW / 2 - 3.5 * S, MW / 2 - 3.5 * S, MW / 2 + 3.5 * S, MW / 2 + 3.5 * S], fill=CRIMSON_BRIGHT + (255,), outline=GOLD_BRIGHT + (255,))
    wax = composite_draw(wax, _draw_wax)
    wax.resize((48, 48), Image.Resampling.LANCZOS).save(WITCH_DIR / "mini_wax_seal.png")

    # mini_rose_bud (64x64 @2x = 128x128)
    MR = 64 * S
    rose = Image.new("RGBA", (MR, MR), (0, 0, 0, 0))
    rose = add_glow_layer(rose, lambda d: d.ellipse([18 * S, 12 * S, 46 * S, 40 * S], fill=CRIMSON + (155,)), blur_radius=5 * S)
    def _draw_rose_bud(d):
        # Curved thorny stem & gold leaves
        d.line([(32 * S, 34 * S), (32 * S, 58 * S)], fill=GOLD_BRIGHT + (245,), width=2 * S)
        d.polygon([(32 * S, 40 * S), (16 * S, 33 * S), (22 * S, 45 * S)], fill=(54, 88, 92, 235), outline=GOLD_BRIGHT + (240,))
        d.polygon([(32 * S, 40 * S), (48 * S, 33 * S), (42 * S, 45 * S)], fill=(54, 88, 92, 235), outline=GOLD_BRIGHT + (240,))
        d.polygon([(32 * S, 48 * S), (25 * S, 50 * S), (32 * S, 52 * S)], fill=GOLD_BRIGHT + (255,))
        # Layered crimson petals
        d.ellipse([17 * S, 13 * S, 47 * S, 41 * S], fill=(158, 28, 56, 250), outline=GOLD_BRIGHT + (245,), width=max(1, S))
        d.ellipse([22 * S, 15 * S, 42 * S, 37 * S], fill=(212, 52, 84, 250), outline=(255, 200, 210, 220), width=max(1, S))
        d.arc([25 * S, 17 * S, 39 * S, 31 * S], 30, 310, fill=GOLD_BRIGHT + (255,), width=max(2, S))
    rose = composite_draw(rose, _draw_rose_bud)
    rose.resize((64, 64), Image.Resampling.LANCZOS).save(WITCH_DIR / "mini_rose_bud.png")

    # mini_crescent_star (56x56 @2x = 112x112)
    MC = 56 * S
    cres_im = Image.new("RGBA", (MC, MC), (0, 0, 0, 0))
    cres_m = Image.new("L", (MC, MC), 0)
    ImageDraw.Draw(cres_m).ellipse([9 * S, 8 * S, 47 * S, 46 * S], fill=255)
    ImageDraw.Draw(cres_m).ellipse([19 * S, 5 * S, 53 * S, 39 * S], fill=0)
    cres_col = Image.new("RGBA", (MC, MC), (0, 0, 0, 0))
    cres_col.paste(Image.new("RGBA", (MC, MC), GOLD_BRIGHT + (250,)), (0, 0), cres_m)
    cres_im = add_glow_layer(cres_im, lambda d: draw_star_4(d, 35 * S, 23 * S, 13 * S, 3.5 * S, CYAN_BRIGHT + (220,)), blur_radius=5 * S)
    cres_im = Image.alpha_composite(cres_im, cres_col)
    cres_im = composite_draw(
        cres_im,
        lambda d: (
            draw_star_4(d, 35 * S, 23 * S, 12 * S, 3 * S, CYAN_BRIGHT + (255,)),
            draw_star_4(d, 35 * S, 23 * S, 6 * S, 1.5 * S, (255, 255, 255, 255)),
        ),
    )
    cres_im.resize((56, 56), Image.Resampling.LANCZOS).save(WITCH_DIR / "mini_crescent_star.png")

    # mini_hourglass (48x64 @2x = 96x128)
    HW, HH = 48 * S, 64 * S
    hg = Image.new("RGBA", (HW, HH), (0, 0, 0, 0))
    hg = add_glow_layer(hg, lambda d: d.ellipse([14 * S, 24 * S, 34 * S, 40 * S], fill=CYAN + (150,)), blur_radius=5 * S)
    def _draw_hg(d):
        # Top & bottom gilded caps + twin side pillars
        d.rounded_rectangle([8 * S, 6 * S, 40 * S, 12 * S], radius=2 * S, fill=GOLD_BRIGHT + (255,))
        d.rounded_rectangle([8 * S, 52 * S, 40 * S, 58 * S], radius=2 * S, fill=GOLD_BRIGHT + (255,))
        d.line([(12 * S, 12 * S), (12 * S, 52 * S)], fill=GOLD + (230,), width=max(2, S))
        d.line([(36 * S, 12 * S), (36 * S, 52 * S)], fill=GOLD + (230,), width=max(2, S))
        # Glass bulbs + glowing ice-cyan star sand
        d.polygon([(15 * S, 12 * S), (33 * S, 12 * S), (24 * S, 32 * S)], fill=(20, 32, 56, 200), outline=CYAN_BRIGHT + (235,))
        d.polygon([(24 * S, 32 * S), (33 * S, 52 * S), (15 * S, 52 * S)], fill=(20, 32, 56, 200), outline=CYAN_BRIGHT + (235,))
        d.polygon([(19 * S, 20 * S), (29 * S, 20 * S), (24 * S, 31 * S)], fill=CYAN_BRIGHT + (235,))
        d.polygon([(24 * S, 38 * S), (31 * S, 51 * S), (17 * S, 51 * S)], fill=GOLD_BRIGHT + (235,))
        d.line([(24 * S, 31 * S), (24 * S, 40 * S)], fill=CYAN_BRIGHT + (255,), width=max(1, S))
    hg = composite_draw(hg, _draw_hg)
    hg.resize((48, 64), Image.Resampling.LANCZOS).save(WITCH_DIR / "mini_hourglass.png")

    # ------------------------------------------------------------------
    # 6c. Five Jewel-Tone Mini Glass Bell Test Keys (100x44 RGBA)
    # ------------------------------------------------------------------
    bell_palettes = [
        (92, 235, 255),   # C5: Frost Cyan
        (224, 42, 88),    # D5: Crimson Rose
        (242, 203, 120),  # E5: Amber Gold
        (185, 124, 255),  # G5: Phantom Lilac
        (255, 93, 158),   # A5: Cherry Magenta
    ]
    KW, KH = 100 * S, 44 * S
    kpoly = chamfer_points(4 * S, 4 * S, KW - 4 * S, KH - 4 * S, 10 * S)
    for idx_b, (br, bg_c, bb) in enumerate(bell_palettes):
        for bstate in ("idle", "hover"):
            is_bh = bstate == "hover"
            kim = Image.new("RGBA", (KW, KH), (0, 0, 0, 0))
            if is_bh:
                kim = add_glow_layer(kim, lambda d, col=(br, bg_c, bb): d.polygon(kpoly, outline=col + (220,), width=6 * S), blur_radius=5 * S)
            kmask = Image.new("L", (KW, KH), 0)
            ImageDraw.Draw(kmask).polygon(kpoly, fill=255)
            kfill = Image.new("RGBA", (KW, KH), (
                int(br * (0.48 if is_bh else 0.16) + 12),
                int(bg_c * (0.48 if is_bh else 0.16) + 10),
                int(bb * (0.48 if is_bh else 0.16) + 24),
                235 if is_bh else 188,
            ))
            kbody = Image.new("RGBA", (KW, KH), (0, 0, 0, 0))
            kbody.paste(kfill, (0, 0), kmask)
            kim = Image.alpha_composite(kim, kbody)
            def _draw_key_rim(d, col=(br, bg_c, bb), bh=is_bh):
                d.polygon(kpoly, outline=col + (255 if bh else 225,), width=2 * S)
                d.line([(16 * S, 9 * S), (KW - 16 * S, 9 * S)], fill=(255, 255, 255, 165 if bh else 85), width=max(1, S))
                draw_diamond(d, 17 * S, KH // 2, 4 * S, 5 * S, fill=col + (245,))
            kim = composite_draw(kim, _draw_key_rim)
            suf = "_hover" if is_bh else ""
            kim.resize((100, 44), Image.Resampling.LANCZOS).save(WITCH_DIR / f"bell_key_{idx_b}{suf}.png")

    # ------------------------------------------------------------------
    # 7. Android Packaging Assets (Project Root)
    # ------------------------------------------------------------------
    # 7a. android-icon_background.png (432x432 RGB)
    AW = 432
    ay, ax = np.mgrid[0:AW, 0:AW]
    dist = np.sqrt(((ax - AW / 2) / (AW * 0.55)) ** 2 + ((ay - AW / 2) / (AW * 0.55)) ** 2)
    rad_glow = np.clip(1.0 - dist, 0.0, 1.0) ** 1.8
    abg = np.zeros((AW, AW, 3), dtype=np.float32)
    abg[:, :, 0] = 8 + rad_glow * 28
    abg[:, :, 1] = 7 + rad_glow * 24
    abg[:, :, 2] = 18 + rad_glow * 56
    abg_im = Image.fromarray(np.clip(abg, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    abg_im = composite_draw(
        abg_im,
        lambda d: (
            d.ellipse([48, 48, AW - 48, AW - 48], outline=(212, 175, 106, 85), width=2),
            d.ellipse([86, 86, AW - 86, AW - 86], outline=(127, 216, 232, 75), width=1),
        ),
    )
    for sx, sy, r in [(74, 92, 4), (356, 84, 5), (90, 344, 4), (344, 336, 4), (216, 42, 5)]:
        abg_im = composite_draw(abg_im, lambda d, sx=sx, sy=sy, r=r: draw_star_4(d, sx, sy, r * 2.2, r * 0.6, CYAN_BRIGHT + (165,)))
    abg_im.convert("RGB").save(ROOT / "android-icon_background.png")

    # 7b. android-icon_foreground.png (432x432 RGBA, key graphic strictly inside central 66% safe circle r<=138)
    fg = Image.new("RGBA", (AW, AW), (0, 0, 0, 0))
    # Subtle inner crest aura clipped inside central 66% safe zone
    halo_small = Image.open(WITCH_DIR / "witch_crest_halo.png").convert("RGBA").resize((296, 296), Image.Resampling.LANCZOS)
    fg.alpha_composite(halo_small, (68, 68))

    shiori_path = ROOT / "game" / "images" / "sprites" / "shiori" / "shiori_holding_fork.png"
    if shiori_path.exists():
        sp = Image.open(shiori_path).convert("RGBA")
        # Upper-body & tuning fork crop centered cleanly
        bust = sp.crop((235, 55, 685, 505)).resize((226, 226), Image.Resampling.LANCZOS)
        circ_mask = Image.new("L", (226, 226), 0)
        ImageDraw.Draw(circ_mask).ellipse([3, 3, 223, 223], fill=255)
        bust_masked = Image.new("RGBA", (226, 226), (0, 0, 0, 0))
        bust_masked.paste(bust, (0, 0), circ_mask)
        # Rich medallion backdrop
        fg = composite_draw(
            fg,
            lambda d: d.ellipse([101, 101, 331, 331], fill=(16, 20, 42, 235), outline=GOLD_BRIGHT + (250,), width=4),
        )
        fg.alpha_composite(bust_masked, (103, 103))
        fg = composite_draw(
            fg,
            lambda d: (
                d.ellipse([101, 101, 331, 331], outline=GOLD_BRIGHT + (255,), width=4),
                d.ellipse([107, 107, 325, 325], outline=CYAN_BRIGHT + (200,), width=2),
                draw_star_4(d, 216, 98, 14, 4, GOLD_BRIGHT + (255,)),
                draw_star_4(d, 216, 334, 14, 4, CYAN_BRIGHT + (255,)),
            ),
        )
    fg.save(ROOT / "android-icon_foreground.png")

    # 7c. android-presplash.jpg (1920x1080 RGB)
    PW, PH = 1920, 1080
    cg_title = ROOT / "game" / "images" / "cg" / "cg_title_main.png"
    if cg_title.exists():
        ps = Image.open(cg_title).convert("RGBA").resize((PW, PH), Image.Resampling.LANCZOS)
    else:
        ps = Image.open(GUI_DIR / "main_menu.png").convert("RGBA").resize((PW, PH), Image.Resampling.LANCZOS)
    # Atmospheric bottom-left vignette for gilded title legibility
    vx = np.linspace(0.0, 1.0, PW)[None, :]
    vy = np.linspace(0.0, 1.0, PH)[:, None]
    vig_a = np.clip((1.0 - vx / 0.65) * 0.65 + np.clip((vy - 0.55) / 0.45, 0.0, 1.0) * 0.72, 0.0, 0.88) * 235.0
    vig = np.zeros((PH, PW, 4), dtype=np.uint8)
    vig[:, :, 0], vig[:, :, 1], vig[:, :, 2] = 9, 7, 19
    vig[:, :, 3] = vig_a.astype(np.uint8)
    ps = Image.alpha_composite(ps, Image.fromarray(vig, "RGBA"))

    # Paste slash ornament & halo accent
    halo_ps = Image.open(WITCH_DIR / "witch_crest_halo.png").convert("RGBA")
    halo_ps.putalpha(halo_ps.getchannel("A").point(lambda a: int(a * 0.42)))
    ps.alpha_composite(halo_ps, (90, 520))
    slash_ps = Image.open(WITCH_DIR / "title_slash_ornament.png").convert("RGBA")
    ps.alpha_composite(slash_ps, (108, 738))

    fonts_dir = ROOT / "game" / "fonts"
    f_xinwei = ImageFont.truetype(str(fonts_dir / "STXINWEI.TTF"), 96)
    f_xingkai = ImageFont.truetype(str(fonts_dir / "STXINGKA.TTF"), 64)
    f_viv = ImageFont.truetype(str(fonts_dir / "VIVALDII.TTF"), 48)
    f_old = ImageFont.truetype(str(fonts_dir / "OLDENGL.TTF"), 32)
    def _draw_ps_text(d):
        d.text((118, 636), "琉璃钟楼", font=f_xinwei, fill=GOLD_BRIGHT + (255,), stroke_width=3, stroke_fill=(12, 8, 22, 245))
        d.text((226, 810), "的终夜审诗", font=f_xingkai, fill=CYAN_BRIGHT + (248,), stroke_width=2, stroke_fill=(10, 12, 26, 240))
        d.text((124, 888), "Nocturne of Glass Bells", font=f_viv, fill=GOLD + (235,), stroke_width=1, stroke_fill=(10, 8, 20, 220))
        d.text((1390, 992), "Loading · Tuning the Glass Belfry...", font=f_old, fill=CYAN_BRIGHT + (230,), stroke_width=2, stroke_fill=(8, 7, 18, 235))
    ps = composite_draw(ps, _draw_ps_text)
    ps.convert("RGB").save(ROOT / "android-presplash.jpg", quality=92)


def build_witch_qa_sheet():
    """Assemble visual inspection sheet raw_renders/qa_witch_ui_sheet.jpg."""
    SW, SH = 1800, 1200
    sheet = Image.new("RGB", (SW, SH), (16, 13, 28))
    d = ImageDraw.Draw(sheet)
    d.rectangle([16, 16, SW - 16, SH - 16], outline=GOLD_DARK, width=2)
    try:
        f_lbl = ImageFont.truetype(str(ROOT / "game" / "fonts" / "NotoSansSC-Bold.ttf"), 20)
    except Exception:
        f_lbl = ImageFont.load_default()
    d.text((36, 28), "Witch UI & Android Packaging Visual Proof Sheet", font=f_lbl, fill=GOLD_BRIGHT)

    def put(img_path: Path, x: int, y: int, mw: int, mh: int, caption: str):
        im = Image.open(img_path).convert("RGBA")
        scale = min(mw / im.width, mh / im.height, 1.0)
        nw, nh = max(1, int(im.width * scale)), max(1, int(im.height * scale))
        im_r = im.resize((nw, nh), Image.Resampling.LANCZOS)
        # checkerboard/dark card under alpha items
        d.rectangle([x - 4, y - 4, x + nw + 4, y + nh + 4], outline=(65, 58, 92), fill=(22, 18, 38))
        sheet.paste(im_r, (x, y), im_r)
        d.text((x, y + nh + 8), caption, font=f_lbl, fill=CYAN_BRIGHT)

    # Row 1: 3 witch irregular buttons + dual-color sliders
    for idx, st in enumerate(("idle", "hover", "selected")):
        put(WITCH_DIR / f"btn_witch_{st}.png", 40 + idx * 450, 74, 420, 74, f"btn_witch_{st}")
    put(WITCH_DIR / "slider_crimson_cyan_bar.png", 1390, 82, 360, 20, "slider_crimson_cyan_bar")
    put(WITCH_DIR / "slider_idle_bar.png", 1390, 132, 360, 20, "slider_idle_bar")

    # Row 2: 7 witch icons
    icos = ["ico_start", "ico_continue", "ico_load", "ico_chapter", "ico_gallery", "ico_settings", "ico_quit"]
    for idx, name in enumerate(icos):
        put(WITCH_DIR / f"{name}.png", 40 + idx * 145, 210, 64, 64, name)

    # Row 2 right: ripples
    put(WITCH_DIR / "ripple_star.png", 1120, 195, 128, 128, "ripple_star")
    put(WITCH_DIR / "ripple_ring.png", 1310, 185, 160, 160, "ripple_ring")

    # Row 3: title_slash_ornament + 5 mini witch ornaments
    put(WITCH_DIR / "title_slash_ornament.png", 40, 355, 760, 96, "title_slash_ornament (720x84)")
    put(WITCH_DIR / "mini_bell_pendant.png", 860, 330, 90, 150, "mini_bell")
    put(WITCH_DIR / "mini_wax_seal.png", 990, 365, 64, 64, "mini_wax_seal")
    put(WITCH_DIR / "mini_rose_bud.png", 1130, 360, 68, 68, "mini_rose_bud")
    put(WITCH_DIR / "mini_crescent_star.png", 1280, 360, 68, 68, "mini_crescent")
    put(WITCH_DIR / "mini_hourglass.png", 1430, 355, 68, 74, "mini_hourglass")

    # Row 4: witch_crest_halo + Android icons + presplash thumbnail
    put(WITCH_DIR / "witch_crest_halo.png", 40, 505, 420, 420, "witch_crest_halo (520x520)")
    put(ROOT / "android-icon_background.png", 510, 505, 220, 220, "android-bg (432)")
    put(ROOT / "android-icon_foreground.png", 780, 505, 220, 220, "android-fg (432)")
    # Composite preview of adaptive icon inside safe circle
    bg_a = Image.open(ROOT / "android-icon_background.png").convert("RGBA").resize((220, 220), Image.Resampling.LANCZOS)
    fg_a = Image.open(ROOT / "android-icon_foreground.png").convert("RGBA").resize((220, 220), Image.Resampling.LANCZOS)
    comp = Image.alpha_composite(bg_a, fg_a)
    cmask = Image.new("L", (220, 220), 0)
    ImageDraw.Draw(cmask).ellipse([24, 24, 196, 196], fill=255)
    d.rectangle([1046, 501, 1274, 729], outline=(65, 58, 92), fill=(12, 10, 20))
    sheet.paste(comp, (1050, 505), cmask)
    d.text((1050, 733), "adaptive circle safe crop", font=f_lbl, fill=GOLD_BRIGHT)

    put(ROOT / "android-presplash.jpg", 510, 810, 560, 315, "android-presplash.jpg (1920x1080)")

    out = RAW_DIR / "qa_witch_ui_sheet.jpg"
    sheet.save(out, quality=92)
    print(f"Saved Witch QA sheet: {out}")


def build_particles_contrast_sheet():
    """Assemble visual inspection sheet raw_renders/qa_particles_contrast_sheet.jpg over real CG."""
    SW, SH = 1960, 1180
    sheet = Image.new("RGB", (SW, SH), (12, 10, 24))
    # Paste real cg_title_main crop behind textbox preview so glass translucency is tested visually!
    cg_p = ROOT / "game" / "images" / "cg" / "cg_title_main.png"
    if cg_p.exists():
        cg_im = Image.open(cg_p).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
        strip = cg_im.crop((0, 620, 1920, 1060))
        sheet.paste(strip, (20, 68))

    d = ImageDraw.Draw(sheet)
    d.rectangle([16, 16, SW - 16, SH - 16], outline=GOLD_DARK, width=2)
    fonts_dir = ROOT / "game" / "fonts"
    f_lbl = ImageFont.truetype(str(fonts_dir / "NotoSansSC-Bold.ttf"), 20)
    f_xinwei = ImageFont.truetype(str(fonts_dir / "STXINWEI.TTF"), 32)
    f_old = ImageFont.truetype(str(fonts_dir / "OLDENGL.TTF"), 22)
    f_serif = ImageFont.truetype(str(fonts_dir / "NotoSerifSC-Regular.ttf"), 28)

    d.text((34, 28), "Translucent Stained-Glass Textbox, Jewel-Tone Contrast UI & 7 Particle Proof Sheet", font=f_lbl, fill=GOLD_BRIGHT)

    # Composite translucent textbox_bg + namebox_bg directly onto CG strip
    tb = Image.open(UI_DIR / "textbox_bg.png").convert("RGBA")
    nb = Image.open(UI_DIR / "namebox_bg.png").convert("RGBA")
    overlay = sheet.convert("RGBA")
    overlay.alpha_composite(tb, (20, 210))
    overlay.alpha_composite(nb, (168, 182))
    # Mock dialogue text & name with gothic fonts + shadow
    od = ImageDraw.Draw(overlay)
    od.text((210, 196), "白鹭 栞", font=f_xinwei, fill=(246, 218, 146, 255), stroke_width=2, stroke_fill=(6, 8, 18, 235))
    od.text((348, 204), "Shiori", font=f_old, fill=(140, 238, 255, 255), stroke_width=1, stroke_fill=(5, 7, 15, 225))
    od.text((192, 274), "「透过冰青与鎏金交错的琉璃窗棂，第十三声钟响在微粒光尘之中化作真实的审诗。」", font=f_serif, fill=(244, 240, 232, 255), stroke_width=2, stroke_fill=(6, 8, 18, 220))
    sheet = overlay.convert("RGB")
    d = ImageDraw.Draw(sheet)

    # Row 2: choice_idle & choice_hover contrast comparison
    c_idle = Image.open(UI_DIR / "choice_idle.png").convert("RGBA")
    c_hov = Image.open(UI_DIR / "choice_hover.png").convert("RGBA")
    ov2 = sheet.convert("RGBA")
    ov2.alpha_composite(c_idle.resize((900, 72), Image.Resampling.LANCZOS), (40, 560))
    ov2.alpha_composite(c_hov.resize((900, 72), Image.Resampling.LANCZOS), (990, 560))
    d2 = ImageDraw.Draw(ov2)
    d2.text((220, 578), "I · 追问钟塔内侧隐藏的声纹", font=f_xinwei, fill=(238, 232, 218, 255), stroke_width=2, stroke_fill=(6, 8, 18, 220))
    d2.text((1170, 578), "II · 揭露伪造的乐谱频率 (Jewel Hover)", font=f_xinwei, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(6, 8, 18, 235))

    # Row 3: 5 Jewel-Tone Bell Test Keys (idle + hover pairs)
    notes_lbl = ["C5 Frost", "D5 Crimson", "E5 Gold", "G5 Lilac", "A5 Cherry"]
    for idx_b, nl in enumerate(notes_lbl):
        bx = 44 + idx_b * 370
        ki = Image.open(WITCH_DIR / f"bell_key_{idx_b}.png").convert("RGBA")
        kh = Image.open(WITCH_DIR / f"bell_key_{idx_b}_hover.png").convert("RGBA")
        ov2.alpha_composite(ki, (bx, 680))
        ov2.alpha_composite(kh, (bx + 118, 680))
        d2.text((bx, 732), f"{nl} (idle/hover)", font=f_lbl, fill=CYAN_BRIGHT)

    # Row 4: All 7 Particles at 2x inspection scale on dark obsidian cards
    pnames = [
        "particle_snow.png", "particle_shard.png", "particle_gold_dust.png",
        "particle_rose_petal.png", "particle_music_note.png", "particle_prism_shard.png", "particle_witch_spark.png",
    ]
    for idx_p, pn in enumerate(pnames):
        px = 44 + idx_p * 268
        d2.rectangle([px, 800, px + 140, 940], fill=(16, 14, 34), outline=(85, 75, 118))
        pim = Image.open(UI_DIR / pn).convert("RGBA").resize((104, 104), Image.Resampling.LANCZOS)
        ov2.alpha_composite(pim, (px + 18, 818))
        d2.text((px, 950), pn, font=f_lbl, fill=GOLD_BRIGHT)

    ov2.convert("RGB").save(RAW_DIR / "qa_particles_contrast_sheet.jpg", quality=92)
    print(f"Saved Particles & Contrast QA sheet: {RAW_DIR / 'qa_particles_contrast_sheet.jpg'}")


def main():
    if "--contrast-only" in sys.argv:
        print("Regenerating translucent stained-glass textbox/namebox, jewel contrast choices, 5 bell keys & 7 particles...")
        generate_textbox()
        generate_namebox()
        generate_choice_buttons()
        generate_particles()
        generate_witch_ui_and_android()
        build_particles_contrast_sheet()
        build_witch_qa_sheet()
        print("Contrast & particle assets generated successfully!")
        return

    if "--witch-only" in sys.argv:
        print("Generating witch irregular UI, ripples, dual-color sliders & Android assets...")
        generate_witch_ui_and_android()
        build_witch_qa_sheet()
        print("Witch UI & Android assets generated successfully!")
        return

    print("Generating textbox & namebox...")
    generate_textbox()
    generate_namebox()
    print("Generating choice & generic buttons...")
    generate_choice_buttons()
    generate_generic_buttons()
    print("Generating panels & evidence cards...")
    generate_panel_dark()
    generate_evidence_cards()
    print("Generating hotspots, scale, bells, prism frame...")
    generate_hotspots()
    generate_scale_parts()
    generate_glass_bells()
    generate_prism_frame()
    print("Generating particles, vignette, logo crest...")
    generate_particles()
    generate_vignette()
    generate_logo_crest()
    print("Generating 12 evidence icons...")
    generate_evidence_icons()
    print("Generating Ren'Py gui/ compatibility assets...")
    generate_renpy_gui_extras()
    print("Generating baroque UI ornaments & QA contact sheet...")
    generate_baroque_ornaments()
    build_ornaments_qa_sheet()
    print("Generating witch irregular UI, ripples, dual-color sliders & Android assets...")
    generate_witch_ui_and_android()
    build_particles_contrast_sheet()
    build_witch_qa_sheet()
    print("All UI, baroque ornament, witch UI, particles & Android assets generated successfully!")


if __name__ == "__main__":
    main()
