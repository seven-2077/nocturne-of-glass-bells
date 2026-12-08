"""Instantiate static Chinese variable fonts and copy Georgia serif fonts for Ren'Py."""
from pathlib import Path
import shutil
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageDraw, ImageFont

WIN_FONTS = Path(r"C:\Windows\Fonts")
OUT_FONTS = Path(r"C:\Users\Seven\Desktop\模型测试\nocturne-of-glass-bells\game\fonts")
OUT_FONTS.mkdir(parents=True, exist_ok=True)


def instantiate_ttf(src_name: str, out_name: str, wght: int) -> Path:
    src = WIN_FONTS / src_name
    dst = OUT_FONTS / out_name
    print(f"Loading {src} -> {dst} (wght={wght})...")
    font = TTFont(str(src))
    static_font = instantiateVariableFont(font, {"wght": wght}, inplace=True)
    # Update OS/2 usWeightClass and fsSelection for clean style matching
    if "OS/2" in static_font:
        static_font["OS/2"].usWeightClass = wght
        if wght >= 700:
            static_font["OS/2"].fsSelection |= 1 << 5  # BOLD
            static_font["OS/2"].fsSelection &= ~(1 << 6)  # not REGULAR
        else:
            static_font["OS/2"].fsSelection &= ~(1 << 5)
            static_font["OS/2"].fsSelection |= 1 << 6  # REGULAR
    static_font.save(str(dst))
    print(f"  Saved {dst.name}: {dst.stat().st_size / (1024*1024):.2f} MB")
    return dst


def copy_static(src_name: str, out_name: str) -> Path:
    src = WIN_FONTS / src_name
    dst = OUT_FONTS / out_name
    shutil.copy2(src, dst)
    print(f"Copied {dst.name}: {dst.stat().st_size / 1024:.1f} KB")
    return dst


def check_glyph_coverage(ttf_path: Path, sample_chars: str) -> list[str]:
    font = TTFont(str(ttf_path))
    cmap = font.getBestCmap() or {}
    missing = [ch for ch in sample_chars if ord(ch) not in cmap]
    return missing


def main() -> None:
    targets = [
        ("NotoSerifSC-VF.ttf", "NotoSerifSC-Regular.ttf", 450),
        ("NotoSerifSC-VF.ttf", "NotoSerifSC-Bold.ttf", 700),
        ("NotoSansSC-VF.ttf", "NotoSansSC-Regular.ttf", 450),
        ("NotoSansSC-VF.ttf", "NotoSansSC-Bold.ttf", 700),
    ]
    created = []
    for src, dst, wght in targets:
        created.append(instantiate_ttf(src, dst, wght))

    for gf in ["georgia.ttf", "georgiab.ttf", "georgiai.ttf"]:
        copy_static(gf, gf)

    test_str = (
        "琉璃钟楼的终夜审诗 Nocturne of Glass Bells "
        "ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ 1234567890 "
        "「当第十三声钟响落下，雪雾之中唯有音叉仍记得谎言的频率。」"
        "—…·♪♫◆◇✦✧▸⚖"
        "白银奏 霜月栞 琉璃音 雾岛凛 纱夜 圣塞西莉亚"
    )
    for p in created:
        missing = check_glyph_coverage(p, test_str)
        print(f"Coverage [{p.name}]: missing={missing}")

    # Visual render check using Pillow (FreeType)
    img = Image.new("RGBA", (1400, 420), (11, 14, 23, 255))
    draw = ImageDraw.Draw(img)
    y = 24
    samples = [
        ("NotoSerifSC-Regular.ttf", 34, "Serif Regular (450): 琉璃钟楼的终夜审诗 —— 「白银奏，听见了吗？」", (240, 236, 226, 255)),
        ("NotoSerifSC-Bold.ttf", 36, "Serif Bold (700): 审诗圆桌·指证异议！第十三声主钟鸣响", (212, 175, 106, 255)),
        ("NotoSansSC-Regular.ttf", 28, "Sans Regular (450): [物证簿 04/12] [心律共鸣 82%] [自动播放 / 历史记录]", (127, 216, 232, 255)),
        ("NotoSansSC-Bold.ttf", 28, "Sans Bold (700): ACT I · 圣塞西莉亚钟楼庭院 · 23:47", (220, 230, 242, 255)),
        ("georgia.ttf", 32, "Georgia Regular: ACT IV — NOCTURNE OF GLASS BELLS (I · II · III · IV)", (212, 175, 106, 255)),
        ("georgiab.ttf", 32, "Georgia Bold: XII : XIII — FINALE / VERITAS IN RESONANTIA", (240, 236, 226, 255)),
    ]
    for fname, sz, txt, col in samples:
        fnt = ImageFont.truetype(str(OUT_FONTS / fname), sz)
        draw.text((36, y), txt, font=fnt, fill=col)
        y += 62

    verify_path = Path(r"C:\Users\Seven\Desktop\模型测试\nocturne-of-glass-bells\tools\_font_verify.png")
    img.save(str(verify_path))
    print(f"Saved visual font verification sheet to {verify_path}")


if __name__ == "__main__":
    main()
