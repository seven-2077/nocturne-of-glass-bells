#!/usr/bin/env python3
"""Import Flow Music downloaded tracks (mp3/wav/flac) from raw_bgm_import/ into game/audio/bgm/ as normalized OGG."""
import glob
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT, "raw_bgm_import")
DST_DIR = os.path.join(ROOT, "game", "audio", "bgm")

EXPECTED = [
    "bgm_title",
    "bgm_daily_snow",
    "bgm_mystery_corridor",
    "bgm_investigation",
    "bgm_trial_debate",
    "bgm_synesthesia",
    "bgm_tragedy_confession",
    "bgm_dawn_true",
]


def main():
    os.makedirs(SRC_DIR, exist_ok=True)
    found = 0
    for name in EXPECTED:
        matches = []
        for ext in ("mp3", "wav", "flac", "m4a", "ogg"):
            matches.extend(glob.glob(os.path.join(SRC_DIR, f"{name}.{ext}")))
        if not matches:
            continue
        src = matches[0]
        dst = os.path.join(DST_DIR, f"{name}.ogg")
        cmd = [
            "ffmpeg", "-y", "-i", src,
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-c:a", "libvorbis", "-q:a", "6",
            dst,
        ]
        print(f"[IMPORT] {os.path.basename(src)} -> {dst}")
        subprocess.run(cmd, check=True)
        found += 1
    if found == 0:
        print(f"No tracks found in {SRC_DIR}. Put bgm_*.mp3/wav there and rerun.")
    else:
        print(f"Imported {found} Flow Music track(s) successfully.")


if __name__ == "__main__":
    main()
