"""Generate a sleek, minimal luxury Brand Presplash (1920x1080 RGB) for Nocturne of Glass Bells."""

from __future__ import annotations

import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PROJECT_ROOT = Path(r"C:\Users\Seven\Desktop\模型测试\nocturne-of-glass-bells--视觉小说")
FONTS_DIR = PROJECT_ROOT / "game" / "fonts"
OUT_JPG = PROJECT_ROOT / "android-presplash.jpg"

W, H = 1920, 1080


def build_background() -> Image.Image:
    """Deep midnight-obsidian gradient (#070910 -> #101524) with subtle warm gold aura behind crest."""
    y = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
    x = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]

    # Vertical gradient from #070910 (top/bottom edges) to #101524 (center band)
    # Using a smooth bell curve vertically and subtle horizontal darkening toward edges
    v_curve = np.maximum(0.0, np.sin(np.pi * np.clip((y - 0.05) / 0.90, 0.0, 1.0))) ** 1.15
    h_vignette = 1.0 - 0.55 * ((x - 0.5) * 2.0) ** 2
    base_t = np.clip(v_curve * h_vignette, 0.0, 1.0)

    c0 = np.array([7.0, 9.0, 16.0], dtype=np.float32)     # #070910
    c1 = np.array([16.0, 21.0, 36.0], dtype=np.float32)   # #101524
    rgb = c0[None, None, :] + (c1 - c0)[None, None, :] * base_t[:, :, None]

    # Subtle radial midnight-indigo + champagne-gold halo behind the geometric crest (cx=0.5, cy=0.37)
    dx = (x - 0.5) * (W / H)
    dy = y - 0.37
    dist = np.sqrt(dx * dx + dy * dy)

    indigo_glow = np.exp(-(dist ** 2) / (2.0 * 0.34 ** 2))
    gold_aura = np.exp(-(dist ** 2) / (2.0 * 0.16 ** 2))

    rgb[:, :, 0] += indigo_glow * 8.0 + gold_aura * 22.0
    rgb[:, :, 1] += indigo_glow * 11.0 + gold_aura * 17.0
    rgb[:, :, 2] += indigo_glow * 24.0 + gold_aura * 9.0

    # Soft outer corner vignette
    dx_v = (x - 0.5) * 2.0
    dy_v = (y - 0.5) * 2.0
    vig = np.clip(1.0 - 0.28 * (dx_v ** 2 + dy_v ** 2), 0.55, 1.0)
    rgb *= vig[:, :, None]

    # Ultra-fine dithering noise to eliminate 8-bit gradient banding
    rng = np.random.default_rng(2026)
    rgb += rng.uniform(-0.45, 0.45, size=rgb.shape).astype(np.float32)

    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), mode="RGB")


def draw_diamond(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, fill=None, outline=None, width: int = 2) -> None:
    pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    draw.polygon(pts, fill=fill, outline=outline, width=width)


def draw_filigree_frame(draw: ImageDraw.ImageDraw, s: int) -> None:
    """Subtle golden-ivory geometric filigree frame (drawn at supersample scale s)."""
    w, h = W * s, H * s
    m1 = 52 * s
    m2 = 68 * s
    gold_outer = (205, 173, 114, 115)
    gold_inner = (232, 211, 168, 62)
    gold_accent = (232, 204, 146, 175)
    ivory_dot = (246, 234, 205, 195)

    # Outer & inner hairline frames
    draw.rectangle([m1, m1, w - m1, h - m1], outline=gold_outer, width=2 * s)
    draw.rectangle([m2, m2, w - m2, h - m2], outline=gold_inner, width=1 * s)

    # Corner ornaments (4 corners)
    corners = [
        (m1, m1, 1, 1),
        (w - m1, m1, -1, 1),
        (m1, h - m1, 1, -1),
        (w - m1, h - m1, -1, -1),
    ]
    arm = 64 * s
    in_off = 16 * s
    for cx, cy, dx, dy in corners:
        # Reinforced gold corner L-brackets
        draw.line([(cx, cy), (cx + dx * arm, cy)], fill=gold_accent, width=3 * s)
        draw.line([(cx, cy), (cx, cy + dy * arm)], fill=gold_accent, width=3 * s)
        # Inner bracket
        ix, iy = cx + dx * in_off, cy + dy * in_off
        draw.line([(ix, iy), (ix + dx * (arm - 20 * s), iy)], fill=gold_outer, width=2 * s)
        draw.line([(ix, iy), (ix, iy + dy * (arm - 20 * s))], fill=gold_outer, width=2 * s)
        # Diagonal miter & tiny diamond finial
        draw.line([(cx, cy), (cx + dx * 28 * s, cy + dy * 28 * s)], fill=gold_outer, width=1 * s)
        draw_diamond(draw, cx + dx * 28 * s, cy + dy * 28 * s, 6 * s, fill=ivory_dot)
        # End-cap dots on outer arms
        draw_diamond(draw, cx + dx * arm, cy, 4 * s, fill=gold_accent)
        draw_diamond(draw, cx, cy + dy * arm, 4 * s, fill=gold_accent)

    # Top-center and bottom-center delicate medallions
    for my in (m1, h - m1):
        draw_diamond(draw, w // 2, my, 8 * s, fill=ivory_dot)
        draw_diamond(draw, w // 2 - 26 * s, my, 4 * s, fill=gold_accent)
        draw_diamond(draw, w // 2 + 26 * s, my, 4 * s, fill=gold_accent)


def draw_glass_bell_crest(draw: ImageDraw.ImageDraw, s: int) -> None:
    """Minimalist geometric glass-bell crest centered at (960, 390)."""
    cx, cy = 960 * s, 390 * s

    gold_bright = (239, 214, 158, 240)
    gold_mid = (204, 170, 108, 185)
    gold_soft = (182, 152, 98, 95)
    glass_facet = (210, 224, 245, 72)
    glass_highlight = (245, 236, 212, 165)

    # 1. Outer astrolabe / clockwork halo rings
    r_out = 158 * s
    r_mid = 144 * s
    draw.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], outline=gold_soft, width=2 * s)
    draw.ellipse([cx - r_mid, cy - r_mid, cx + r_mid, cy + r_mid], outline=gold_mid, width=1 * s)

    # 12 subtle radial clock ticks around the halo
    for i in range(12):
        ang = math.radians(i * 30 - 90)
        r0 = (146 if i % 3 == 0 else 150) * s
        r1 = 162 * s
        x0, y0 = cx + math.cos(ang) * r0, cy + math.sin(ang) * r0
        x1, y1 = cx + math.cos(ang) * r1, cy + math.sin(ang) * r1
        draw.line([(x0, y0), (x1, y1)], fill=gold_bright if i % 3 == 0 else gold_mid, width=(3 if i % 3 == 0 else 2) * s)

    # 13th celestial diamond at 12 o'clock
    draw_diamond(draw, cx, cy - 174 * s, 9 * s, fill=gold_bright)

    # 2. Geometric rotated diamond frame behind the bell
    r_dia = 124 * s
    draw_diamond(draw, cx, cy, r_dia, outline=gold_soft, width=2 * s)

    # 3. Minimalist Faceted Glass Bell Silhouette
    # Crown ring at top of bell
    crown_y = cy - 92 * s
    draw.ellipse([cx - 12 * s, crown_y - 12 * s, cx + 12 * s, crown_y + 12 * s], outline=gold_bright, width=3 * s)
    draw.line([(cx, crown_y + 12 * s), (cx, crown_y + 24 * s)], fill=gold_bright, width=3 * s)

    # Bell body polygon (symmetric sleek gothic-crystal bell profile)
    bell_profile_right = [
        (0, -68),
        (26, -62),
        (46, -42),
        (56, -12),
        (66, 24),
        (88, 56),
        (96, 66),
    ]
    pts_right = [(cx + dx * s, cy + dy * s) for dx, dy in bell_profile_right]
    pts_left = [(cx - dx * s, cy + dy * s) for dx, dy in reversed(bell_profile_right[1:])]
    bell_poly = pts_right + pts_left

    # Subtle translucent glass fill inside the bell
    draw.polygon(bell_poly, fill=(26, 36, 58, 120), outline=gold_bright, width=4 * s)

    # Inner crystalline prism facets (clean geometric stained-glass lines)
    apex = (cx, cy - 68 * s)
    mid_top = (cx, cy - 22 * s)
    lip_l1 = (cx - 46 * s, cy + 66 * s)
    lip_r1 = (cx + 46 * s, cy + 66 * s)
    lip_c = (cx, cy + 66 * s)
    shoulder_l = (cx - 46 * s, cy - 42 * s)
    shoulder_r = (cx + 46 * s, cy - 42 * s)
    waist_l = (cx - 56 * s, cy - 12 * s)
    waist_r = (cx + 56 * s, cy - 12 * s)

    # Subtle upper-left crystal highlight facet
    draw.polygon([apex, shoulder_l, waist_l, mid_top], fill=(215, 228, 248, 26))
    # Subtle lower-right warm gold reflection facet
    draw.polygon([mid_top, waist_r, lip_r1, lip_c], fill=(235, 206, 146, 22))

    # Crisp internal facet hairlines
    for p1, p2 in [
        (apex, lip_c),
        (mid_top, lip_l1),
        (mid_top, lip_r1),
        (shoulder_l, mid_top),
        (shoulder_r, mid_top),
        (waist_l, waist_r),
    ]:
        draw.line([p1, p2], fill=glass_facet, width=2 * s)

    # Bell lower rim double-band
    draw.line([(cx - 96 * s, cy + 66 * s), (cx + 96 * s, cy + 66 * s)], fill=gold_bright, width=4 * s)
    draw.line([(cx - 82 * s, cy + 54 * s), (cx + 82 * s, cy + 54 * s)], fill=gold_mid, width=2 * s)

    # Hanging crystal clapper pearl
    draw.line([(cx, cy + 66 * s), (cx, cy + 84 * s)], fill=gold_bright, width=3 * s)
    draw_diamond(draw, cx, cy + 92 * s, 11 * s, fill=glass_highlight, outline=gold_bright, width=2 * s)

    # Subtle twin resonance arcs flanking the bell
    for r_arc, alpha in [(112, 130), (128, 70)]:
        bbox = [cx - r_arc * s, cy - r_arc * s, cx + r_arc * s, cy + r_arc * s]
        col = (232, 204, 146, alpha)
        draw.arc(bbox, start=-24, end=24, fill=col, width=2 * s)
        draw.arc(bbox, start=156, end=204, fill=col, width=2 * s)


def draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    cx: float,
    cy: float,
    tracking: float,
    fill: tuple[int, int, int, int],
    shadow_fill: tuple[int, int, int, int] | None = None,
    shadow_offset: tuple[float, float] = (0, 3),
) -> None:
    """Draw horizontally centered text with crisp custom letter-spacing (tracking)."""
    widths = [draw.textlength(ch, font=font) for ch in text]
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    bbox = font.getbbox(text)
    text_h = bbox[3] - bbox[1]
    x = cx - total_w / 2.0
    y = cy - text_h / 2.0 - bbox[1]

    for ch, w in zip(text, widths):
        if shadow_fill is not None:
            draw.text((x + shadow_offset[0], y + shadow_offset[1]), ch, font=font, fill=shadow_fill)
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + tracking


def build_presplash() -> None:
    bg = build_background().convert("RGBA")

    # Supersampled 2x vector/typography layer for razor-sharp anti-aliasing
    s = 2
    layer = Image.new("RGBA", (W * s, H * s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)

    draw_filigree_frame(draw, s)
    draw_glass_bell_crest(draw, s)

    # Elegant horizontal divider with central diamond below crest
    div_y = 612 * s
    cx = 960 * s
    draw.line([(cx - 260 * s, div_y), (cx - 24 * s, div_y)], fill=(208, 176, 116, 140), width=2 * s)
    draw.line([(cx + 24 * s, div_y), (cx + 260 * s, div_y)], fill=(208, 176, 116, 140), width=2 * s)
    draw_diamond(draw, cx, div_y, 7 * s, fill=(242, 221, 172, 225))
    draw_diamond(draw, cx - 264 * s, div_y, 3 * s, fill=(208, 176, 116, 165))
    draw_diamond(draw, cx + 264 * s, div_y, 3 * s, fill=(208, 176, 116, 165))

    # Fonts from project's game/fonts/
    cn_font = ImageFont.truetype(str(FONTS_DIR / "NotoSerifSC-Bold.ttf"), 58 * s)
    en_font = ImageFont.truetype(str(FONTS_DIR / "CASTELAR.TTF"), 30 * s)
    sub_font = ImageFont.truetype(str(FONTS_DIR / "georgia.ttf"), 17 * s)

    # Main Chinese serif title
    draw_tracked_text(
        draw,
        "琉璃钟楼的终夜审诗",
        cn_font,
        cx=cx,
        cy=690 * s,
        tracking=14 * s,
        fill=(242, 219, 168, 250),
        shadow_fill=(4, 5, 10, 210),
        shadow_offset=(0, 4 * s),
    )

    # English luxury serif title
    draw_tracked_text(
        draw,
        "NOCTURNE OF GLASS BELLS",
        en_font,
        cx=cx,
        cy=772 * s,
        tracking=9 * s,
        fill=(206, 178, 124, 232),
        shadow_fill=(4, 5, 10, 190),
        shadow_offset=(0, 3 * s),
    )

    # Minimal bottom chamber imprint
    draw_tracked_text(
        draw,
        "ST. CECILIA CHAMBER WORKS",
        sub_font,
        cx=cx,
        cy=946 * s,
        tracking=6 * s,
        fill=(146, 134, 112, 175),
        shadow_fill=None,
    )

    # Soft bloom copy of the crest + title for subtle luxury sheen
    layer_1x = layer.resize((W, H), Image.Resampling.LANCZOS)
    glow = layer_1x.filter(ImageFilter.GaussianBlur(radius=6))
    # Reduce glow alpha softly
    r, g, b, a = glow.split()
    a = a.point(lambda p: int(p * 0.24))
    glow = Image.merge("RGBA", (r, g, b, a))

    composed = Image.alpha_composite(bg, glow)
    composed = Image.alpha_composite(composed, layer_1x)
    final_rgb = composed.convert("RGB")

    final_rgb.save(OUT_JPG, format="JPEG", quality=95, subsampling=0, optimize=True)
    print(f"[PRESPLASH] Saved {OUT_JPG} ({final_rgb.size}, {final_rgb.mode}, {OUT_JPG.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    build_presplash()
