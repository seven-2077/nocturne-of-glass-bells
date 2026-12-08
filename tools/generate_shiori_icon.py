"""Generate 3 iconic Shiori (白鹭栞) Mascot / 看板娘 App Icon candidates via ComfyUI Krea2."""

from __future__ import annotations

import subprocess
import sys
import time
import urllib.request
from pathlib import Path
from PIL import Image

PROJ_ROOT = Path(r"D:\Work\09-flagship--大型制作项目\nocturne-of-glass-bells--视觉小说")
sys.path.insert(0, str(PROJ_ROOT / "tools"))
import comfy_krea2_engine as krea

COMFY_BAT_DIR = Path(r"D:\Project Software\ComfyUI-aki\ComfyUI-aki-v3.2")
COMFY_PY = COMFY_BAT_DIR / "venv" / "Scripts" / "python.exe"
COMFY_MAIN = COMFY_BAT_DIR / "ComfyUI" / "main.py"
OUT_DIR = Path(r"C:\Users\Seven\Desktop\白鹭栞_看板娘图标_3版候选")

ICON_LORAS = [
    ("【Krea2】Artist Style-dead purity.safetensors", 0.36),
    ("【Krea2】 藤ちょこ(藤原) - Artist Style.safetensors", 0.34),
    ("【Krea2】better-anime-style-更优动漫风.safetensors", 0.32),
    ("【Krea2】Aesthetic Quality Modifiers - Masterpiece.safetensors", 0.42),
]

CANDIDATES = [
    {
        "name": "Icon1_冰蓝回眸浅笑_看板娘.png",
        "prefix": "icon_shiori_01",
        "seed": 2026120781,
        "prompt": (
            "Masterpiece mobile anime game app icon, iconic close-up bust portrait of a stunning teenage anime mascot girl "
            "centered cleanly in the frame, long luminous silver-white hair with soft bangs, sparkling jewel-like ice-blue eyes "
            "gazing warmly at the viewer with a subtle enchanting smile, delicate porcelain face, refined dark-navy and gold "
            "gothic academy collar, glowing sapphire-and-amber stained-glass bokeh halo behind her head, crisp golden backlit "
            "hair rim light, vibrant high-contrast anime key visual polish readable at small icon size, no text, no watermark, no border."
        ),
    },
    {
        "name": "Icon2_彩窗逆光侧颜_唯美版.png",
        "prefix": "icon_shiori_02",
        "seed": 2026120782,
        "prompt": (
            "Masterpiece luxury anime visual novel app icon, dramatic close-up three-quarter portrait of a breathtaking silver-haired "
            "anime heroine centered in frame, radiant crystal-clear ice-blue eyes with prismatic catchlights, translucent hair strands "
            "catching dazzling golden dawn god-rays against deep midnight blue stained-glass bokeh, floating luminous stardust motes "
            "and tiny snowflakes, crisp clean anime lineart, Makoto Shinkai meets Fujichoko luminescence, no text, no watermark."
        ),
    },
    {
        "name": "Icon3_银音叉微倾_灵动看板娘.png",
        "prefix": "icon_shiori_03",
        "seed": 2026120783,
        "prompt": (
            "Masterpiece Japanese gacha anime game app icon, charismatic close-up portrait of a graceful silver-white haired girl "
            "centered neatly, head tilted slightly with a confident gentle smile, holding a sleek glowing silver tuning fork near her cheek, "
            "vivid sapphire-blue eyes sparkling with light, deep navy ribbon and ivory lace collar, shimmering turquoise-gold aurora "
            "and crystal chime sparkles in soft background bokeh, ultra-clean iconic silhouette, no text, no watermark."
        ),
    },
]


def is_comfy_up() -> bool:
    try:
        with urllib.request.urlopen(f"{krea.COMFY_URL}/system_stats", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


def start_comfy() -> subprocess.Popen | None:
    if is_comfy_up():
        return None
    proc = subprocess.Popen(
        [str(COMFY_PY), str(COMFY_MAIN), "--listen", "127.0.0.1", "--port", "8188", "--lowvram"],
        cwd=str(COMFY_BAT_DIR / "ComfyUI"),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(90):
        if is_comfy_up():
            return proc
        time.sleep(1.5)
    proc.terminate()
    raise RuntimeError("ComfyUI failed to start")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    proc = start_comfy()
    try:
        for c in CANDIDATES:
            wf = krea.build_workflow(
                prompt_text=c["prompt"],
                width=1024,
                height=1024,
                seed=c["seed"],
                loras=ICON_LORAS,
                filename_prefix=c["prefix"],
                steps=10,
                cfg=1.0,
                upscale=False,
                rmbg=False,
            )
            pid = krea.post_json("/prompt", {"prompt": wf})["prompt_id"]
            out_file = krea.wait_for_prompt(pid, timeout=240)
            src = Path(krea.COMFY_OUTPUT_DIR) / out_file
            dst = OUT_DIR / c["name"]
            with Image.open(src) as im:
                im.convert("RGB").resize((1024, 1024), Image.Resampling.LANCZOS).save(dst, "PNG", optimize=True)
            print(f"[SAVED ICON CANDIDATE] {dst}", flush=True)
    finally:
        if proc is not None:
            proc.terminate()
            try:
                proc.wait(timeout=10)
            except Exception:
                proc.kill()


if __name__ == "__main__":
    main()
