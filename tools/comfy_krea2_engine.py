#!/usr/bin/env python3
"""
ComfyUI Krea2 Production Engine for <Nocturne of Glass Bells>
Strictly locks Krea2 core models (krea2_turbo_nvfp4 + qwen3vl_4b + qwen_image_vae),
supports multi-LoRA chaining, 4x-UltraSharp upscaling, RMBG-2.0 alpha cutout,
and sequential RTX 5060 8GB-safe execution.
"""
import argparse
import io
import json
import os
import random
import shutil
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from PIL import Image

COMFY_URL = "http://127.0.0.1:8188"
COMFY_OUTPUT_DIR = r"D:\Project Software\ComfyUI-aki\ComfyUI-aki-v3.2\ComfyUI\output"

# Fixed Krea2 core models (DO NOT CHANGE)
CORE_UNET = "krea2_turbo_nvfp4.safetensors"
CORE_CLIP = "qwen3vl_4b_fp8_scaled.safetensors"
CORE_VAE = "qwen_image_vae.safetensors"
CORE_UPSCALER = "4x-UltraSharp.pth"

# Curated LoRA presets from user's ComfyUI loras library
LORA_PRESETS = {
    # Gothic anime sprite preset A: crisp gothic trial style + melancholy + anime boost
    "sprite_gothic_a": [
        ("【Krea2】魔法少女ノ魔女裁判-樱羽艾玛& 二阶堂希罗.safetensors", 0.30),
        ("【Krea2】Artist Style-dead purity.safetensors", 0.42),
        ("【Krea2】 MelancholyKrea2 - 忧郁.safetensors", 0.30),
        ("【Krea2】better-anime-style-更优动漫风.safetensors", 0.35),
    ],
    # Gothic anime sprite preset B: sharper cel/anime lineart + trial flair + aesthetic
    "sprite_gothic_b": [
        ("【Krea2】魔法少女ノ魔女裁判-樱羽艾玛& 二阶堂希罗.safetensors", 0.38),
        ("【Krea2】 - BArtstyle-KREA2-V2-1024.safetensors", 0.35),
        ("【Krea2】 MelancholyKrea2 - 忧郁.safetensors", 0.28),
        ("【Krea2】Aesthetic Quality Modifiers - Masterpiece.safetensors", 0.35),
    ],
    # Gothic anime sprite preset C: pure refined anime + dead purity + Onineko gothic elegance
    "sprite_gothic_c": [
        ("【Krea2&Anima】Style - Onineko.safetensors", 0.35),
        ("【Krea2】Artist Style-dead purity.safetensors", 0.40),
        ("【Krea2】better-anime-style-更优动漫风.safetensors", 0.40),
        ("【Krea2】魔法少女ノ魔女裁判-樱羽艾玛& 二阶堂希罗.safetensors", 0.25),
    ],
    # Gothic baroque interior/night background
    "bg_gothic_night": [
        ("【Krea2】baroque-dreamscape-oil-巴洛克梦境油画.safetensors", 0.42),
        ("【Krea2】amber-glow-deep-blue-深蓝底琥珀光晕.safetensors", 0.35),
        ("【Krea2】 藤ちょこ(藤原) - Artist Style.safetensors", 0.30),
        ("【Krea2】Aesthetic Quality Modifiers - Masterpiece.safetensors", 0.35),
    ],
    # Cold snowy mist / glass corridor background
    "bg_gothic_snow": [
        ("【Krea2】blue-fog-amber-glow-蓝雾琥珀光.safetensors", 0.38),
        ("【Krea2】 藤ちょこ(藤原) - Artist Style.safetensors", 0.35),
        ("【Krea2】 MelancholyKrea2 - 忧郁.safetensors", 0.30),
        ("【Krea2】Aesthetic Quality Modifiers - Masterpiece.safetensors", 0.35),
    ],
    # Dramatic fire / trial / crimson lighting background
    "bg_gothic_dramatic": [
        ("【Krea2】blazing-backlit-ember-炽烈逆光余烬.safetensors", 0.40),
        ("【Krea2】baroque-dreamscape-oil-巴洛克梦境油画.safetensors", 0.40),
        ("【Krea2】Aesthetic Quality Modifiers - Masterpiece.safetensors", 0.35),
    ],
    # Dawn / hope / luminous glass background
    "bg_dawn_hope": [
        ("【Krea2】AURORAL Nostalgia · 极光旧梦.safetensors", 0.45),
        ("【Krea2】 藤ちょこ(藤原) - Artist Style.safetensors", 0.35),
        ("【Krea2】airy-anime-watercolor-轻盈动漫水彩.safetensors", 0.25),
        ("【Krea2】Aesthetic Quality Modifiers - Masterpiece.safetensors", 0.35),
    ],
    # Cinematic Event CG (dramatic anime gothic illustration)
    "cg_gothic": [
        ("【Krea2】魔法少女ノ魔女裁判-樱羽艾玛& 二阶堂希罗.safetensors", 0.28),
        ("【Krea2】Artist Style-dead purity.safetensors", 0.35),
        ("【Krea2】 MelancholyKrea2 - 忧郁.safetensors", 0.35),
        ("【Krea2】 藤ちょこ(藤原) - Artist Style.safetensors", 0.30),
        ("【Krea2】Aesthetic Quality Modifiers - Masterpiece.safetensors", 0.40),
    ],
    "cg_dawn": [
        ("【Krea2】AURORAL Nostalgia · 极光旧梦.safetensors", 0.42),
        ("【Krea2】魔法少女ノ魔女裁判-樱羽艾玛& 二阶堂希罗.safetensors", 0.22),
        ("【Krea2】 藤ちょこ(藤原) - Artist Style.safetensors", 0.35),
        ("【Krea2】better-anime-style-更优动漫风.safetensors", 0.30),
    ],
}


def build_workflow(
    prompt_text: str,
    width: int,
    height: int,
    seed: int,
    loras: list,
    filename_prefix: str,
    steps: int = 8,
    cfg: float = 1.0,
    sampler: str = "euler",
    scheduler: str = "simple",
    upscale: bool = True,
    rmbg: bool = False,
    input_image_name: str = None,
    denoise: float = 1.0,
):
    """Build ComfyUI API prompt dict using locked Krea2 core models."""
    g = {
        "1": {
            "class_type": "UNETLoader",
            "inputs": {"unet_name": CORE_UNET, "weight_dtype": "default"},
        },
        "2": {
            "class_type": "CLIPLoader",
            "inputs": {"clip_name": CORE_CLIP, "type": "krea2", "device": "default"},
        },
        "3": {
            "class_type": "VAELoader",
            "inputs": {"vae_name": CORE_VAE},
        },
    }

    # Chain LoRAs onto model output
    model_ref = ["1", 0]
    nid = 10
    for lora_name, strength in loras:
        if strength == 0:
            continue
        g[str(nid)] = {
            "class_type": "LoraLoaderModelOnly",
            "inputs": {
                "model": model_ref,
                "lora_name": lora_name,
                "strength_model": float(strength),
            },
        }
        model_ref = [str(nid), 0]
        nid += 1

    # Positive & ZeroOut Negative conditioning
    g["40"] = {
        "class_type": "CLIPTextEncode",
        "inputs": {"clip": ["2", 0], "text": prompt_text},
    }
    g["41"] = {
        "class_type": "ConditioningZeroOut",
        "inputs": {"conditioning": ["40", 0]},
    }

    # Latent source: txt2img or img2img
    if input_image_name and denoise < 1.0:
        g["42"] = {
            "class_type": "LoadImage",
            "inputs": {"image": input_image_name},
        }
        g["43"] = {
            "class_type": "VAEEncode",
            "inputs": {"pixels": ["42", 0], "vae": ["3", 0]},
        }
        latent_ref = ["43", 0]
    else:
        g["42"] = {
            "class_type": "EmptyLatentImage",
            "inputs": {"width": int(width), "height": int(height), "batch_size": 1},
        }
        latent_ref = ["42", 0]

    # KSampler
    g["50"] = {
        "class_type": "KSampler",
        "inputs": {
            "model": model_ref,
            "positive": ["40", 0],
            "negative": ["41", 0],
            "latent_image": latent_ref,
            "seed": int(seed),
            "steps": int(steps),
            "cfg": float(cfg),
            "sampler_name": sampler,
            "scheduler": scheduler,
            "denoise": float(denoise),
        },
    }

    # VAEDecode
    g["51"] = {
        "class_type": "VAEDecode",
        "inputs": {"samples": ["50", 0], "vae": ["3", 0]},
    }
    img_ref = ["51", 0]

    # Optional RMBG-2.0 cutout BEFORE upscale (faster & cleaner on 8GB VRAM) or AFTER
    if rmbg:
        g["55"] = {
            "class_type": "RMBG",
            "inputs": {
                "image": img_ref,
                "model": "RMBG-2.0",
                "sensitivity": 1.0,
                "process_res": 1024,
                "mask_blur": 0,
                "mask_offset": 0,
                "invert_output": False,
                "refine_foreground": True,
                "unload_model": True,
                "background": "Alpha",
                "background_color": "#ffffff",
            },
        }
        # Save both raw (for debug/QA) and cutout
        g["59"] = {
            "class_type": "SaveImage",
            "inputs": {"images": img_ref, "filename_prefix": filename_prefix + "_raw"},
        }
        g["60"] = {
            "class_type": "SaveImage",
            "inputs": {"images": ["55", 0], "filename_prefix": filename_prefix + "_cutout"},
        }
        return g

    # Optional 4x-UltraSharp + 0.5x lanczos (= 2x crisp upscale) for BGs and CGs
    if upscale:
        g["52"] = {
            "class_type": "UpscaleModelLoader",
            "inputs": {"model_name": CORE_UPSCALER},
        }
        g["53"] = {
            "class_type": "ImageUpscaleWithModel",
            "inputs": {"upscale_model": ["52", 0], "image": img_ref},
        }
        g["54"] = {
            "class_type": "ImageScaleBy",
            "inputs": {
                "image": ["53", 0],
                "upscale_method": "lanczos",
                "scale_by": 0.5,
            },
        }
        img_ref = ["54", 0]

    g["60"] = {
        "class_type": "SaveImage",
        "inputs": {"images": img_ref, "filename_prefix": filename_prefix},
    }
    return g


def post_json(endpoint: str, payload: dict):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        f"{COMFY_URL}{endpoint}",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_json(endpoint: str):
    with urllib.request.urlopen(f"{COMFY_URL}{endpoint}", timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def wait_for_prompt(prompt_id: str, timeout_sec: int = 300):
    t0 = time.time()
    while time.time() - t0 < timeout_sec:
        hist = get_json(f"/history/{prompt_id}")
        if prompt_id in hist:
            rec = hist[prompt_id]
            status = rec.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError(f"ComfyUI execution error: {json.dumps(status, ensure_ascii=False)}")
            if rec.get("outputs"):
                return rec
        time.sleep(1.5)
    raise TimeoutError(f"Prompt {prompt_id} timed out after {timeout_sec}s")


def upload_image(local_path: str, dest_name: str = None):
    """Upload an image to ComfyUI input/ folder for img2img."""
    if dest_name is None:
        dest_name = os.path.basename(local_path)
    boundary = "----AntigravityBoundary7MA4YWxkTrZu0gW"
    with open(local_path, "rb") as f:
        img_bytes = f.read()
    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="image"; filename="{dest_name}"\r\n'
        f"Content-Type: image/png\r\n\r\n"
    ).encode("utf-8") + img_bytes + (
        f"\r\n--{boundary}\r\n"
        f'Content-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'
        f"--{boundary}--\r\n"
    ).encode("utf-8")
    req = urllib.request.Request(
        f"{COMFY_URL}/upload/image",
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def postprocess_and_save(src_path: str, dst_path: str, mode: str):
    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    im = Image.open(src_path)
    if mode in ("bg", "cg"):
        im = im.convert("RGB")
        if im.size != (1920, 1080):
            # Center-crop to 16:9 if slightly off, then Lanczos resize to 1920x1080
            tw, th = 1920, 1080
            target_ratio = tw / th
            w, h = im.size
            cur_ratio = w / h
            if cur_ratio > target_ratio + 0.005:
                nw = int(h * target_ratio)
                left = (w - nw) // 2
                im = im.crop((left, 0, left + nw, h))
            elif cur_ratio < target_ratio - 0.005:
                nh = int(w / target_ratio)
                top = (h - nh) // 2
                im = im.crop((0, top, w, top + nh))
            im = im.resize((tw, th), Image.Resampling.LANCZOS)
        im.save(dst_path, "PNG", optimize=True)
    elif mode == "sprite":
        im = im.convert("RGBA")
        # Clean near-zero alpha noise (<10)
        alpha = im.getchannel("A")
        bbox = alpha.point(lambda p: 255 if p > 12 else 0).getbbox()
        if bbox:
            # Keep bottom aligned to frame, add clean margin at top/sides
            x0, y0, x1, y1 = bbox
            cropped = im.crop((x0, y0, x1, y1))
            # Fit height to ~960px inside a uniform 920x1040 transparent canvas, bottom-aligned
            target_h = 980
            scale = target_h / cropped.height
            nw = int(cropped.width * scale)
            nh = target_h
            if nw > 900:
                scale = 900 / cropped.width
                nw = 900
                nh = int(cropped.height * scale)
            resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)
            canvas = Image.new("RGBA", (920, 1040), (0, 0, 0, 0))
            paste_x = (920 - nw) // 2
            paste_y = 1040 - nh
            canvas.paste(resized, (paste_x, paste_y), resized)
            canvas.save(dst_path, "PNG", optimize=True)
        else:
            im.save(dst_path, "PNG", optimize=True)
    else:
        shutil.copy2(src_path, dst_path)


def generate_one(
    mode: str,
    prompt: str,
    out_path: str,
    preset: str = None,
    loras: list = None,
    seed: int = None,
    width: int = None,
    height: int = None,
    steps: int = 8,
    upscale: bool = None,
    rmbg: bool = None,
    raw_save_path: str = None,
    input_image: str = None,
    denoise: float = 1.0,
):
    if seed is None or seed < 0:
        seed = random.randint(100000, 9999999999)
    if loras is None:
        loras = LORA_PRESETS.get(preset, [])
    if mode in ("bg", "cg"):
        width = width or 1344
        height = height or 768
        upscale = True if upscale is None else upscale
        rmbg = False if rmbg is None else rmbg
    elif mode == "sprite":
        width = width or 832
        height = height or 1216
        upscale = False if upscale is None else upscale
        rmbg = True if rmbg is None else rmbg
    else:
        width = width or 1024
        height = height or 1024
        upscale = False if upscale is None else upscale
        rmbg = False if rmbg is None else rmbg

    uploaded_name = None
    if input_image and denoise < 1.0:
        res = upload_image(input_image)
        uploaded_name = res.get("name", os.path.basename(input_image))

    prefix = f"Nocturne/{mode}_{os.path.splitext(os.path.basename(out_path))[0]}"
    wf = build_workflow(
        prompt_text=prompt,
        width=width,
        height=height,
        seed=seed,
        loras=loras,
        filename_prefix=prefix,
        steps=steps,
        upscale=upscale,
        rmbg=rmbg,
        input_image_name=uploaded_name,
        denoise=denoise,
    )

    t0 = time.time()
    resp = post_json("/prompt", {"prompt": wf})
    pid = resp["prompt_id"]
    rec = wait_for_prompt(pid, timeout_sec=360)
    elapsed = time.time() - t0

    outputs = rec.get("outputs", {})
    main_imgs = outputs.get("60", {}).get("images", [])
    if not main_imgs:
        raise RuntimeError(f"No output images in node 60 for {pid}")
    info = main_imgs[0]
    sub = info.get("subfolder", "")
    fname = info["filename"]
    src_path = os.path.join(COMFY_OUTPUT_DIR, sub, fname) if sub else os.path.join(COMFY_OUTPUT_DIR, fname)

    postprocess_and_save(src_path, out_path, mode)

    if raw_save_path and "59" in outputs:
        rinfo = outputs["59"]["images"][0]
        rsub = rinfo.get("subfolder", "")
        rsrc = os.path.join(COMFY_OUTPUT_DIR, rsub, rinfo["filename"]) if rsub else os.path.join(COMFY_OUTPUT_DIR, rinfo["filename"])
        os.makedirs(os.path.dirname(raw_save_path), exist_ok=True)
        shutil.copy2(rsrc, raw_save_path)

    print(f"[OK] {out_path} | seed={seed} | {elapsed:.1f}s | preset={preset}")
    return {"out_path": out_path, "seed": seed, "elapsed": elapsed, "src_path": src_path}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mode", required=True, choices=["bg", "cg", "sprite", "raw"])
    p.add_argument("--prompt", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--preset", default="sprite_gothic_a")
    p.add_argument("--seed", type=int, default=-1)
    p.add_argument("--width", type=int, default=0)
    p.add_argument("--height", type=int, default=0)
    p.add_argument("--steps", type=int, default=8)
    p.add_argument("--raw-out", default="")
    p.add_argument("--no-upscale", action="store_true")
    p.add_argument("--no-rmbg", action="store_true")
    p.add_argument("--input-image", default="")
    p.add_argument("--denoise", type=float, default=1.0)
    args = p.parse_args()

    generate_one(
        mode=args.mode,
        prompt=args.prompt,
        out_path=args.out,
        preset=args.preset,
        seed=args.seed if args.seed >= 0 else None,
        width=args.width or None,
        height=args.height or None,
        steps=args.steps,
        upscale=False if args.no_upscale else None,
        rmbg=False if args.no_rmbg else None,
        raw_save_path=args.raw_out or None,
        input_image=args.input_image or None,
        denoise=args.denoise,
    )


if __name__ == "__main__":
    main()
