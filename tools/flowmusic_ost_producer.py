"""Automated Flow Music 12-Track Commercial OST Producer for Nocturne of Glass Bells (v2.2)."""

from __future__ import annotations

import argparse
import json
import os
import random
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, r"D:\Project Software\flowmusic-auto-album-factory")
from scripts.config_loader import CHROME_PROFILE_DIR, get_playwright_proxy
from playwright.sync_api import sync_playwright

PROJECT_ROOT = Path(r"D:\Work\09-flagship--大型制作项目\nocturne-of-glass-bells--视觉小说")
RAW_DIR = PROJECT_ROOT / "raw_bgm_import"
OUT_BGM_DIR = PROJECT_ROOT / "game" / "audio" / "bgm"
STATE_PATH = RAW_DIR / "producer_state.json"

TRACKS = [
    {
        "id": "bgm_intro_overture",
        "cn_title": "序幕 · 琉璃钟楼开幕诗篇",
        "target_sec": 60,
        "loop_crossfade": 0.0,
        "prompt": (
            "Instrumental anime visual novel opening overture, luminous poetic gothic orchestral score, "
            "D minor to F major, 92 BPM. Opens immediately with sparkling crystal celesta, harp arpeggios, "
            "and tender grand piano melody evoking falling moonlit snow, swelling gracefully into soaring "
            "lyrical strings, warm french horns, and shimmering bell chimes. Romantic, breathtaking, "
            "melancholic yet radiant and heroic like a Makoto Shinkai meets gothic mystery anime opening. "
            "Warm lush studio concert hall mix, zero horror dissonance, no scary drones, no vocals."
        ),
    },
    {
        "id": "bgm_title",
        "cn_title": "主菜单 · 终夜审诗之夜",
        "target_sec": 135,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental Japanese gothic mystery visual novel main menu waltz theme, D minor, 76 BPM. "
            "Delicate crystal glass celesta and music box intro blooming into expressive solo felt piano, "
            "noble cathedral pipe organ warm sustained harmonies, sweeping melancholic violin and cello "
            "melody, subtle shimmering chime accents. Poignant, refined, luminous midnight cathedral beauty, "
            "emotional and memorable main motif, clean concert reverb, no vocals."
        ),
    },
    {
        "id": "bgm_daily_snow",
        "cn_title": "雪雾日常 · 寂静白昼",
        "target_sec": 125,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental Japanese visual novel winter daily life BGM, F major, 82 BPM. "
            "Warm intimate felt piano playing a gentle waltz-like melody, soft plucked concert harp, "
            "tender string quartet pads, occasional delicate crystalline wind chime sparkles. "
            "Peaceful, bittersweet nostalgic warmth inside a snowbound academy corridor, cozy uncluttered "
            "midrange ideal behind dialogue, clean studio recording, no vocals."
        ),
    },
    {
        "id": "bgm_tea_parlor",
        "cn_title": "温室茶会 · 暖灯蔷薇",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental elegant European chamber music for anime visual novel conservatory tea parlor, "
            "G major, 88 BPM. Charming acoustic piano, graceful baroque flute melody, warm pizzicato and "
            "bowed cello, light acoustic guitar and soft harpsichord touches. Cozy golden lantern glow, "
            "sweet refined gothic academy afternoon tea atmosphere, gentle smile mood, crisp warm mix, no vocals."
        ),
    },
    {
        "id": "bgm_mystery_corridor",
        "cn_title": "共鸣长廊 · 午夜暗流",
        "target_sec": 125,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental sophisticated gothic mystery anime soundtrack, C minor, 78 BPM. "
            "Refined rhythmic cello ostinato, glistening high-register solo piano motif, delicate celesta "
            "echoes, faint antique pocket-watch pendulum tick, lush dark velvet string pads. "
            "Elegant midnight intrigue inside a stained-glass cathedral, atmospheric intellectual suspense "
            "without harsh horror scares or ugly dissonance, dialogue-friendly balance, no vocals."
        ),
    },
    {
        "id": "bgm_investigation",
        "cn_title": "音骸搜证 · 钟摆推理",
        "target_sec": 125,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental clever Victorian-anime detective investigation BGM, A minor, 104 BPM. "
            "Crisp playful pizzicato strings, nimble harpsichord and piano counter-melodies, steady "
            "antique clockwork tick percussion, light walking cello bassline, occasional glockenspiel sparks. "
            "Stylish, inquisitive, sharp deduction momentum like Ace Attorney or Danganronpa investigation "
            "in gothic academy style, bright clean mix, no vocals."
        ),
    },
    {
        "id": "bgm_synesthesia",
        "cn_title": "视音棱镜 · 伪音共振",
        "target_sec": 115,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental ethereal anime puzzle and soundwave perception BGM, B minor, 86 BPM. "
            "Shimmering glass harmonica and crystal bell harmonics, dreamy floating ambient synth pads, "
            "delicate minimalist arpeggiated electric piano, subtle warm pulse bassline. "
            "Translucent surreal sensation of stepping inside glowing colored soundwaves and frozen snow time "
            "to uncover hidden resonance, hypnotic and crystal-clear, no vocals."
        ),
    },
    {
        "id": "bgm_trial_debate",
        "cn_title": "审诗圆桌 · 辩论交锋",
        "target_sec": 135,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental high-stakes anime courtroom debate and gothic witch trial theme, E minor, 134 BPM. "
            "Driving baroque pipe organ counterpoint, razor-sharp staccato violin and cello sixteenth-note "
            "ostinato, urgent orchestral percussion and timpani, virtuoso solo violin trading fierce melodies "
            "with grand piano, occasional bright cathedral bell strikes. Electrifying intellectual duel, "
            "relentless stylish momentum, punchy studio symphonic mix, no vocals."
        ),
    },
    {
        "id": "bgm_trial_climax",
        "cn_title": "真相击碎 · 终极指证",
        "target_sec": 135,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental epic anime courtroom climax and breakthrough theme, F-sharp minor to A major, 142 BPM. "
            "Explosive symphonic gothic rock orchestra, heroic soaring lead violin and electric cello, "
            "dramatic grand piano octaves, triumphant brass fanfare, rapid orchestral drums, shining crystal "
            "chimes breaking through the darkness. Exhilarating turning point of exposing the final truth, "
            "passionate, cathartic, high-energy anime masterpiece, no vocals."
        ),
    },
    {
        "id": "bgm_tragedy_confession",
        "cn_title": "焚谱泣音 · 悲情自白",
        "target_sec": 135,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental deeply emotional tragic anime visual novel confession soundtrack, G minor, 66 BPM. "
            "Expressive weeping solo cello carrying an aching heartbreaking melody over slow arpeggiated "
            "grand piano chords, gradually joined by warm sorrowful orchestral string swells and delicate "
            "solo violin counterpoint. Intimate, tear-jerking, poetic grief and forgiveness, lush cinematic "
            "hall acoustics, no vocals."
        ),
    },
    {
        "id": "bgm_moonlight_bond",
        "cn_title": "月下心律 · 少女羁绊",
        "target_sec": 125,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental romantic bittersweet anime visual novel nocturne for moonlit confession and deep "
            "friendship, E-flat major, 74 BPM. Luminous solo piano nocturne, tender expressive solo violin "
            "and warm acoustic harp, soft string ensemble swells, tiny crystalline glass bell overtones. "
            "Heartfelt, serene, starry winter rooftop atmosphere full of trust and quiet tenderness, "
            "pristine mix, no vocals."
        ),
    },
    {
        "id": "bgm_dawn_true",
        "cn_title": "破晓第五和弦 · 终夜之外",
        "target_sec": 145,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental transcendent hopeful anime visual novel true ending finale, D major, 90 BPM. "
            "Begins with radiant crystalline bells and bright soaring piano melody, blossoming into a "
            "glorious sweeping orchestral string, harp, and warm woodwind climax with uplifting timpani "
            "swells and shimmering chimes. Dawn sunlight pouring through shattered stained glass and melting "
            "snow, emotional salvation and brand new beginning, cinematic studio perfection, no vocals."
        ),
    },
    {
        "id": "bgm_academy_morning",
        "cn_title": "冬日晨钟 · 学院新晓",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental bright uplifting anime conservatory morning theme, C major, 96 BPM. "
            "Sparkling acoustic piano, cheerful flute and oboe interplay, warm pizzicato strings, "
            "soft acoustic guitar strums and delicate glockenspiel highlights. Sunlight streaming through "
            "tall stained glass windows onto fresh snow, hopeful, gentle, cozy everyday charm, "
            "clean modern anime soundtrack mix, zero dark or eerie elements, no vocals."
        ),
    },
    {
        "id": "bgm_library_waltz",
        "cn_title": "古籍书阁 · 午后圆舞曲",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental graceful classical-anime library waltz in 3/4 time, A major, 86 BPM. "
            "Delicate chamber harpsichord, warm legato cello, sweet clarinet melody, soft acoustic harp "
            "arpeggios, cozy crackling fireplace warmth. Refined, scholarly, serene and slightly nostalgic, "
            "dialogue-friendly studio mix, zero horror dissonance, no vocals."
        ),
    },
    {
        "id": "bgm_starlight_rooftop",
        "cn_title": "星夜天台 · 琉璃八音盒",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental dreamy Japanese visual novel starry rooftop ballad, F major, 72 BPM. "
            "Crystal music box and celesta opening, tender grand piano chords, warm sweeping strings, "
            "soft solo viola countermelody. Intimate, pure, romantic winter night sky under distant stars, "
            "zero eerie drones, lush clean studio master, no vocals."
        ),
    },
    {
        "id": "bgm_silver_duet",
        "cn_title": "双琴合奏 · 银色和弦",
        "target_sec": 125,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental emotional anime chamber duet for piano and solo cello, G major, 80 BPM. "
            "Expressive intertwining grand piano and rich singing cello melody, gentle string quartet "
            "support in the chorus. Heartwarming bond of reconciliation and shared music, bittersweet yet "
            "radiant and comforting, crisp acoustic concert hall mix, no vocals."
        ),
    },
    {
        "id": "bgm_truth_resolve",
        "cn_title": "破晓前奏 · 坚定誓言",
        "target_sec": 125,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental heroic emotional anime orchestral determination theme, D major, 114 BPM. "
            "Driving rhythmic piano ostinato, soaring triumphant violin section, warm brass french horns, "
            "crisp snare and timpani momentum. Brave, luminous, inspiring resolve before the final truth, "
            "zero horror or dark dissonant chords, clean cinematic mix, no vocals."
        ),
    },
    {
        "id": "bgm_afterglow_epilogue",
        "cn_title": "雪霁余晖 · 钟楼尾声",
        "target_sec": 125,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental serene heartwarming anime visual novel ending credits theme, E major, 78 BPM. "
            "Fingerstyle acoustic guitar, warm upright piano, gentle flute and lush comforting string "
            "ensemble, soft chime sparkles. Peaceful closure, golden winter sunset glow, grateful smile "
            "after a long night, pristine studio mix, no vocals."
        ),
    },
    {
        "id": "bgm_char_shiori",
        "cn_title": "栞之主题 · 银雪与失律音叉",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental poetic anime character theme for a calm observant gothic girl, E major, 84 BPM. "
            "Crystal celesta and delicate solo piano melody, expressive warm violin, subtle ticking pocket watch "
            "and soft chamber strings. Clear, sincere, melancholic yet quietly brave winter snow atmosphere, "
            "clean studio soundtrack, zero horror dissonance, no vocals."
        ),
    },
    {
        "id": "bgm_char_saya",
        "cn_title": "纱夜之主题 · 温室白山茶",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental pure lyrical anime character theme for a gentle conservatory soprano, F major, 76 BPM. "
            "Singing solo cello and warm grand piano, graceful flute countermelody, lush harp glissandos and "
            "velvet string choir. Serene, healing, sunlit camellia conservatory mood, clean studio mix, no vocals."
        ),
    },
    {
        "id": "bgm_char_rin",
        "cn_title": "凛之主题 · 琥珀怀表与红茶",
        "target_sec": 115,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental charming witty anime character theme for a sharp tsundere academy girl, D major, 108 BPM. "
            "Crisp pizzicato strings, playful harpsichord and bright acoustic piano, lively oboe and flute "
            "banter. Clever, brisk, endearing European academy afternoon mood, clean studio mix, no vocals."
        ),
    },
    {
        "id": "bgm_char_rion",
        "cn_title": "璃音之主题 · 星尘竖琴曲",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental ethereal dreamy anime character theme for a mysterious daydreaming girl, E-flat major, 74 BPM. "
            "Sparkling concert harp arpeggios, delicate music box, warm glassy celesta and floating string harmonics. "
            "Gentle, starry, whimsical and comforting without any scary darkness, clean studio mix, no vocals."
        ),
    },
    {
        "id": "bgm_char_kanade",
        "cn_title": "奏之主题 · 暖阳绯樱华尔兹",
        "target_sec": 115,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental bright heartfelt anime character waltz for a warm energetic violin girl, A major, 102 BPM. "
            "Soaring joyful solo violin, rhythmic acoustic guitar, sparkling grand piano and warm brass accents. "
            "Sunny, encouraging, full of life and affectionate energy, pristine studio mix, no vocals."
        ),
    },
    {
        "id": "bgm_chapel_sunbeam",
        "cn_title": "圣堂晨曦 · 彩窗虹光",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental radiant cathedral morning theme for anime visual novel, C major, 80 BPM. "
            "Warm majestic pipe organ playing gentle major chords, shimmering chimes, lyrical strings and harp. "
            "Peaceful sanctuary bathed in rainbow stained-glass sunlight, uplifting and noble, no vocals."
        ),
    },
    {
        "id": "bgm_rainy_window",
        "cn_title": "融雪听窗 · 炉火私语",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental cozy lo-fi orchestral anime winter indoor theme, B-flat major, 72 BPM. "
            "Warm felt piano, gentle nylon acoustic guitar, soft mellow cello pads, delicate celesta drops. "
            "Intimate fireside conversation while snow melts outside the window, relaxing and tender, no vocals."
        ),
    },
    {
        "id": "bgm_memory_musicbox",
        "cn_title": "旧日八音盒 · 童谣残响",
        "target_sec": 115,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental nostalgic childhood music box lullaby for anime visual novel, F major, 76 BPM. "
            "Pure antique music box melody joined gently by warm felt piano, soft acoustic harp and tender strings. "
            "Bittersweet precious childhood memories, pure and heartwarming, zero creepy horror, no vocals."
        ),
    },
    {
        "id": "bgm_grand_concert",
        "cn_title": "圣夜协奏曲 · 五重奏华章",
        "target_sec": 125,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental sweeping romantic classical anime chamber quintet concerto, G major, 112 BPM. "
            "Virtuosic grand piano, expressive violin, warm cello, sparkling harp and lyrical flute in glorious "
            "harmony. Celebratory, passionate, luminous winter gala finale, clean concert hall mix, no vocals."
        ),
    },
    {
        "id": "bgm_spring_thaw",
        "cn_title": "冬去春来 · 钟声新章",
        "target_sec": 120,
        "loop_crossfade": 2.0,
        "prompt": (
            "Instrumental fresh hopeful spring-awakening anime soundtrack, D major, 98 BPM. "
            "Bright acoustic piano, gentle acoustic guitar, uplifting strings, sparkling glockenspiel and woodwinds. "
            "Melting snow, cherry blossom breeze, smiling new chapter ahead, clean studio mix, no vocals."
        ),
    },
]


def load_state() -> dict:
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    return {"downloaded": {}, "errors": []}


def save_state(st: dict) -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(st, ensure_ascii=False, indent=2), encoding="utf-8")


def find_existing_raw(track_id: str) -> Path | None:
    for ext in (".wav", ".mp3", ".flac", ".m4a", ".ogg"):
        p = RAW_DIR / f"{track_id}{ext}"
        if p.exists() and p.stat().st_size > 150_000:
            return p
    return None


def get_session_more_buttons(page) -> list:
    """Return visible 'More options for ...' buttons inside the main session area (y < 780, excluding bottom player bar)."""
    result = []
    btns = page.locator("button[aria-label^='More options for ']").all()
    for b in btns:
        try:
            if not b.is_visible():
                continue
            box = b.bounding_box()
            if not box:
                continue
            # Exclude bottom persistent player bar (around y > 820) and left sidebar (x < 250)
            if box["x"] > 240 and box["y"] < 790:
                result.append((box["y"], b))
        except Exception:
            continue
    result.sort(key=lambda t: t[0])
    return [b for _, b in result]


def generate_single_track(page, track: dict, timeout_sec: int = 240) -> Path:
    tid = track["id"]
    print(f"\n=== [{tid}] {track['cn_title']} ===", flush=True)

    # 1. Start a fresh session for 100% clean song isolation
    new_btn = page.locator("a:has-text('New session'), button:has-text('New session')").first
    new_btn.click()
    time.sleep(2.5)

    # 2. Open Compose panel if not already open
    sound_box = page.locator("textarea[aria-label='Sound description']").first
    if not sound_box.is_visible():
        comp_btn = page.locator("button[aria-label='Open compose panel'], button[aria-label='Toggle compose panel']").first
        comp_btn.wait_for(state="visible", timeout=15000)
        comp_btn.click()
        time.sleep(1.5)
        sound_box.wait_for(state="visible", timeout=15000)

    # 3. Ensure Instrumental mode switch is ON
    inst_sw = page.locator("button[role='switch'][aria-label='Toggle instrumental mode']").first
    inst_sw.wait_for(state="visible", timeout=10000)
    checked = inst_sw.get_attribute("aria-checked")
    if checked != "true":
        inst_sw.click()
        time.sleep(0.5)
        print(f"  Instrumental toggle -> {inst_sw.get_attribute('aria-checked')}", flush=True)
    else:
        print("  Instrumental toggle already ON", flush=True)

    # 4. Fill Sound description
    sound_box.click()
    sound_box.fill("")
    time.sleep(0.2)
    sound_box.fill(track["prompt"])
    time.sleep(0.8)

    # 5. Click Generate
    gen_btn = page.locator("button:has-text('Generate')").last
    gen_btn.wait_for(state="visible", timeout=10000)
    deadline_en = time.time() + 10
    while not gen_btn.is_enabled() and time.time() < deadline_en:
        time.sleep(0.3)
    if not gen_btn.is_enabled():
        raise RuntimeError("Generate button stayed disabled after filling Sound description!")

    gen_btn.click()
    time.sleep(2.5)
    # If new session was still hydrating on first click and starter cards remain, click once more
    try:
        if page.locator("text='What do you want to create?'").first.is_visible(timeout=500) and gen_btn.is_enabled():
            print("  Starter cards still visible after first click, clicking Generate again...", flush=True)
            gen_btn.click()
    except Exception:
        pass
    print("  Clicked Generate! Waiting for rendered song card...", flush=True)

    # 6. Wait for song card 'More options for ...' to appear inside session body
    deadline = time.time() + timeout_sec
    more_btn = None
    last_log = 0.0
    while time.time() < deadline:
        # Check for credit/error toast
        body_lower = page.locator("body").inner_text().lower()
        if "out of credits" in body_lower or "insufficient credits" in body_lower:
            raise RuntimeError("Flow Music reported insufficient credits!")

        btns = get_session_more_buttons(page)
        if btns:
            # Wait a couple seconds to ensure rendering & audio URL are finalized
            more_btn = btns[-1]
            aria_name = more_btn.get_attribute("aria-label") or ""
            print(f"  Detected rendered track card: {aria_name}", flush=True)
            time.sleep(4.0)
            break

        if time.time() - last_log > 15:
            print(f"  ...still rendering ({int(timeout_sec - (deadline - time.time()))}s left)", flush=True)
            last_log = time.time()
        time.sleep(2.5)

    if not more_btn:
        err_shot = RAW_DIR / f"err_{tid}_timeout.png"
        RAW_DIR.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(err_shot))
        raise RuntimeError(f"Timeout waiting for track card ({err_shot.name})")

    # 7. Open More menu -> Download -> choose WAV (fallback MP3)
    more_btn.scroll_into_view_if_needed()
    more_btn.click()
    time.sleep(1.0)

    dl_item = page.locator("[role='menuitem']:has-text('Download')").first
    dl_item.wait_for(state="visible", timeout=8000)
    # Hover first (often opens submenu) and/or click
    dl_item.hover()
    time.sleep(0.8)

    # Look for format submenu items (WAV / MP3 / Audio)
    fmt_candidates = [
        "[role='menuitem']:has-text('WAV')",
        "[role='menuitem']:has-text('MP3')",
        "button:has-text('WAV')",
        "button:has-text('MP3')",
    ]
    chosen_fmt = None
    for sel in fmt_candidates:
        loc = page.locator(sel).first
        try:
            if loc.is_visible(timeout=500):
                chosen_fmt = loc
                break
        except Exception:
            continue

    if not chosen_fmt:
        # Try clicking Download in case submenu opens on click or triggers direct download
        try:
            with page.expect_download(timeout=15000) as dl_info:
                dl_item.click()
                time.sleep(0.8)
                for sel in fmt_candidates:
                    loc = page.locator(sel).first
                    try:
                        if loc.is_visible(timeout=500):
                            loc.click()
                            break
                    except Exception:
                        continue
            download = dl_info.value
        except Exception as e:
            # Capture submenu screenshot for diagnosis
            sub_shot = RAW_DIR / f"err_{tid}_dlmenu.png"
            page.screenshot(path=str(sub_shot))
            raise RuntimeError(f"Download click failed: {e} (saved {sub_shot.name})") from e
    else:
        fmt_label = chosen_fmt.inner_text().strip()
        print(f"  Downloading format: {fmt_label}", flush=True)
        with page.expect_download(timeout=90000) as dl_info:
            chosen_fmt.click()
        download = dl_info.value

    suggested = download.suggested_filename or f"{tid}.mp3"
    ext = Path(suggested).suffix.lower() or ".mp3"
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RAW_DIR / f"{tid}{ext}"
    download.save_as(str(out_path))
    size_mb = out_path.stat().st_size / (1024 * 1024)
    print(f"  [SAVED] {out_path.name} ({size_mb:.2f} MB, original={suggested})", flush=True)
    return out_path


def probe_duration(path: Path) -> float:
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(res.stdout.strip())


def master_to_ogg(raw_path: Path, track: dict) -> Path:
    """Trim silence, shape optimal BGM length, normalize -14 LUFS, encode OGG Vorbis q6."""
    OUT_BGM_DIR.mkdir(parents=True, exist_ok=True)
    out_ogg = OUT_BGM_DIR / f"{track['id']}.ogg"
    dur = probe_duration(raw_path)
    target = float(track["target_sec"])
    fade_out_dur = 2.8 if track["id"] == "bgm_intro_overture" else 2.4

    # Use up to target_sec (if raw is shorter, keep full duration minus tiny trailing dead air)
    use_dur = min(dur, target)
    fade_start = max(1.0, use_dur - fade_out_dur)

    af = (
        f"silenceremove=start_periods=1:start_duration=0.05:start_threshold=-50dB,"
        f"atrim=0:{use_dur:.2f},"
        f"afade=t=in:st=0:d=0.4,"
        f"afade=t=out:st={fade_start:.2f}:d={fade_out_dur:.2f},"
        f"loudnorm=I=-14:TP=-1.5:LRA=11"
    )
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(raw_path),
        "-vn",
        "-af",
        af,
        "-ar",
        "44100",
        "-ac",
        "2",
        "-c:a",
        "libvorbis",
        "-q:a",
        "6",
        str(out_ogg),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    final_dur = probe_duration(out_ogg)
    kb = out_ogg.stat().st_size / 1024.0
    print(f"  [MASTERED] {out_ogg.name}: raw={dur:.1f}s -> final={final_dur:.1f}s ({kb:.0f} KB)", flush=True)
    return out_ogg


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="*", help="Only process specific track IDs")
    parser.add_argument("--master-only", action="store_true", help="Only master existing raw files to OGG")
    parser.add_argument("--headless", action="store_true", default=True)
    args = parser.parse_args()

    selected = TRACKS
    if args.only:
        wanted = set(args.only)
        selected = [t for t in TRACKS if t["id"] in wanted]

    if args.master_only:
        for t in selected:
            rp = find_existing_raw(t["id"])
            if rp:
                master_to_ogg(rp, t)
            else:
                print(f"  [MISSING RAW] {t['id']}", flush=True)
        return

    state = load_state()
    proxy_cfg = get_playwright_proxy()
    print(f"Starting Flow Music OST Producer: {len(selected)} tracks | Proxy={proxy_cfg}", flush=True)

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            user_data_dir=str(CHROME_PROFILE_DIR),
            headless=args.headless,
            proxy=proxy_cfg,
            accept_downloads=True,
            viewport={"width": 1440, "height": 960},
            args=[
                "--disable-blink-features=AutomationControlled",
                "--disable-quic",
                "--force-webrtc-ip-handling-policy=disable_non_proxied_udp",
            ],
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://www.flowmusic.app", wait_until="domcontentloaded", timeout=60000)
        time.sleep(5)

        if "accounts.google.com" in page.url.lower() or "signin" in page.url.lower():
            ctx.close()
            raise RuntimeError("Flow Music login session expired! Please log in again.")

        for idx, track in enumerate(selected, 1):
            tid = track["id"]
            existing = find_existing_raw(tid)
            if existing:
                print(f"[SKIP {idx}/{len(selected)}] {tid} already downloaded ({existing.name})", flush=True)
                master_to_ogg(existing, track)
                continue

            try:
                raw_path = generate_single_track(page, track)
                state["downloaded"][tid] = str(raw_path)
                save_state(state)
                master_to_ogg(raw_path, track)
            except Exception as exc:
                msg = f"{tid}: {exc}"
                print(f"  [ERROR] {msg}", flush=True)
                state["errors"].append(msg)
                save_state(state)
                # If fatal auth/credit error, stop immediately
                if "credit" in str(exc).lower() or "login" in str(exc).lower():
                    break

            if idx < len(selected):
                cooldown = random.uniform(5.0, 9.0)
                print(f"  Cooling down {cooldown:.1f}s before next track...", flush=True)
                time.sleep(cooldown)

        ctx.close()

    print("\n=== PRODUCER SUMMARY ===", flush=True)
    ok = sum(1 for t in selected if find_existing_raw(t["id"]) is not None)
    print(f"Completed: {ok}/{len(selected)} tracks", flush=True)


if __name__ == "__main__":
    main()
