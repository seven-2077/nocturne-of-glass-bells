"""Regenerate 14-piece dry, organic, tactile Galgame UI SFX suite (ZERO ringing sine waves / ZERO eerie glass beeps).

Sound design philosophy:
  - Click / Hover / Tab / Slider / Toggle / Back / Page / Gallery:
      100% physical wood, felt-pad, parchment, and brass-latch transients (< 45ms for click/hover/slider/toggle).
      Zero pure sine-wave oscillators, zero high-pitched ringing tails!
  - Confirm / Save / Load / Choice / Music Play / Notify:
      Warm Karplus-Strong physical-modeling muted wooden kalimba / nylon acoustic plucks
      strictly in the warm mid-low register (196 Hz - 494 Hz, low-pass filtered < 1800 Hz, fast natural damping).
"""

from __future__ import annotations

import math
import subprocess
from pathlib import Path
import wave
import numpy as np

SR = 44100
SFX_DIR = Path(r"D:\Work\09-flagship--大型制作项目\nocturne-of-glass-bells--视觉小说\game\audio\sfx")


def write_ogg(name: str, stereo: np.ndarray, peak_target: float = 0.42) -> None:
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    peak = float(np.max(np.abs(stereo))) + 1e-9
    audio = np.clip(stereo * (peak_target / peak), -0.96, 0.96)
    # 3ms smooth fade-out tail to prevent any digital end-click
    fade_n = min(int(0.003 * SR), len(audio))
    if fade_n > 0:
        audio[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)[:, None]
    pcm = (audio * 32767.0).astype(np.int16)
    wav_path = SFX_DIR / f"{name}.tmp.wav"
    ogg_path = SFX_DIR / f"{name}.ogg"
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav_path), "-c:a", "libvorbis", "-q:a", "6", str(ogg_path)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    wav_path.unlink(missing_ok=True)
    dur_ms = len(audio) * 1000.0 / SR
    print(f"  [UI SFX] {ogg_path.name:24s} {dur_ms:5.0f}ms ({ogg_path.stat().st_size / 1024:4.1f} KB)")


def _one_pole_lp(x: np.ndarray, cutoff_hz: float) -> np.ndarray:
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    dt = 1.0 / SR
    alpha = dt / (rc + dt)
    out = np.empty_like(x, dtype=np.float64)
    prev = 0.0
    for i in range(len(x)):
        prev = prev + alpha * (x[i] - prev)
        out[i] = prev
    return out


def _band_noise(dur: float, hp_hz: float, lp_hz: float, decay: float, attack_ms: float = 0.8, seed: int = 42) -> np.ndarray:
    """Bandpass-filtered dry noise burst for tactile mechanical clicks, felt taps, and parchment rustles."""
    n = max(1, int(dur * SR))
    rng = np.random.default_rng(seed)
    raw = rng.normal(0.0, 1.0, n)
    lp = _one_pole_lp(_one_pole_lp(raw, lp_hz), lp_hz * 1.15)
    bp = lp - _one_pole_lp(lp, hp_hz)
    t = np.arange(n) / SR
    env = np.minimum(1.0, t / (attack_ms * 0.001)) * np.exp(-t * decay)
    return bp * env


def _wood_thump(dur: float, f_start: float, f_end: float, drop_ms: float, decay: float) -> np.ndarray:
    """Ultra-short damped physical wood-body impulse (sounds like walnut wood / lubricated keycap bottom-out, NOT a beep)."""
    n = max(1, int(dur * SR))
    t = np.arange(n) / SR
    freq = f_end + (f_start - f_end) * np.exp(-t / (drop_ms * 0.001))
    phase = 2.0 * math.pi * np.cumsum(freq) / SR
    env = np.minimum(1.0, t / 0.0008) * np.exp(-t * decay)
    # Softly saturated damped wood knock (no sustained harmonic ring)
    body = np.tanh(1.3 * np.sin(phase)) * env
    return _one_pole_lp(body, 1400.0)


def _karplus_pluck(freq: float, dur: float, damp: float = 0.986, lp_hz: float = 1650.0, decay_rate: float = 9.0, seed: int = 101) -> np.ndarray:
    """Physical-modeling muted wooden kalimba / nylon string pluck (warm, organic, zero synthetic sine tail)."""
    n = max(1, int(dur * SR))
    period = max(2, int(round(SR / freq)))
    rng = np.random.default_rng(seed)
    exc = _one_pole_lp(rng.normal(0.0, 1.0, period), 1200.0)
    exc -= np.mean(exc)
    buf = np.zeros(n + period, dtype=np.float64)
    buf[:period] = exc
    for i in range(period, n + period):
        buf[i] = damp * 0.5 * (buf[i - period] + buf[i - period - 1])
    out = buf[period:]
    t = np.arange(n) / SR
    env = np.minimum(1.0, t / 0.003) * np.exp(-t * decay_rate)
    return _one_pole_lp(out * env, lp_hz)


def _place(mix: np.ndarray, mono: np.ndarray, offset_s: float, pan: float = 0.0, gain: float = 1.0) -> None:
    idx = int(offset_s * SR)
    if idx >= len(mix):
        return
    ln = min(len(mono), len(mix) - idx)
    if ln <= 0:
        return
    l_g = gain * math.sqrt(0.5 * (1.0 - max(-1.0, min(1.0, pan))))
    r_g = gain * math.sqrt(0.5 * (1.0 + max(-1.0, min(1.0, pan))))
    mix[idx:idx + ln, 0] += mono[:ln] * l_g
    mix[idx:idx + ln, 1] += mono[:ln] * r_g


def build_all_ui_sfx() -> None:
    print("[REBUILD UI SFX] Generating 14 dry, organic, tactile UI sounds (ZERO ringing sine waves)...")

    # 1. sfx_ui_click (32ms): crisp dry walnut mechanical key-click + warm wood bottom-out
    mix = np.zeros((int(0.034 * SR), 2))
    _place(mix, _band_noise(0.018, 950.0, 2900.0, 240.0, attack_ms=0.5, seed=11), 0.000, 0.0, 0.85)
    _place(mix, _wood_thump(0.028, 310.0, 135.0, drop_ms=5.0, decay=155.0), 0.001, 0.0, 0.75)
    write_ogg("sfx_ui_click", mix, peak_target=0.40)

    # 2. sfx_ui_hover (22ms): feather-light dry felt-pad / brushed paper micro-tick
    mix = np.zeros((int(0.024 * SR), 2))
    _place(mix, _band_noise(0.018, 1200.0, 3200.0, 260.0, attack_ms=1.0, seed=17), 0.000, 0.0, 0.90)
    _place(mix, _wood_thump(0.016, 240.0, 145.0, drop_ms=4.0, decay=210.0), 0.001, 0.0, 0.35)
    write_ogg("sfx_ui_hover", mix, peak_target=0.18)

    # 3. sfx_ui_confirm (165ms): tactile wood click + warm muted wooden kalimba C4 -> G4 double-pluck
    mix = np.zeros((int(0.165 * SR), 2))
    _place(mix, _band_noise(0.016, 900.0, 2600.0, 220.0, seed=21), 0.000, -0.05, 0.45)
    _place(mix, _wood_thump(0.024, 290.0, 140.0, drop_ms=5.0, decay=160.0), 0.000, -0.05, 0.40)
    _place(mix, _karplus_pluck(261.63, 0.130, damp=0.986, lp_hz=1550.0, decay_rate=13.0, seed=22), 0.003, -0.10, 0.85)
    _place(mix, _karplus_pluck(392.00, 0.125, damp=0.987, lp_hz=1650.0, decay_rate=12.0, seed=23), 0.038, 0.10, 0.90)
    write_ogg("sfx_ui_confirm", mix, peak_target=0.44)

    # 4. sfx_ui_back (82ms): soft, reassuring dry descending felt-wood double-tap (zero ring)
    mix = np.zeros((int(0.082 * SR), 2))
    _place(mix, _band_noise(0.018, 650.0, 2000.0, 210.0, seed=31), 0.000, 0.05, 0.55)
    _place(mix, _wood_thump(0.030, 260.0, 140.0, drop_ms=6.0, decay=135.0), 0.000, 0.05, 0.80)
    _place(mix, _band_noise(0.020, 500.0, 1600.0, 190.0, seed=32), 0.032, -0.05, 0.45)
    _place(mix, _wood_thump(0.038, 190.0, 105.0, drop_ms=7.0, decay=115.0), 0.032, -0.05, 0.72)
    write_ogg("sfx_ui_back", mix, peak_target=0.36)

    # 5. sfx_ui_page (135ms): authentic crisp parchment page-turn flutter (100% shaped paper noise, zero sine)
    n = int(0.135 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(41)
    raw = rng.normal(0.0, 1.0, n)
    p1 = _one_pole_lp(raw, 3400.0) - _one_pole_lp(raw, 750.0)
    # Natural two-hump paper slide + fold envelope
    env = (
        0.75 * np.exp(-((t - 0.028) / 0.018) ** 2)
        + 1.00 * np.exp(-((t - 0.072) / 0.028) ** 2)
    ) * np.minimum(1.0, t / 0.006)
    paper = p1 * env
    # Subtle stereo sweep left -> right like turning a real book page
    mix = np.column_stack([paper * (1.0 - 0.25 * (t / 0.135)), paper * (0.75 + 0.25 * (t / 0.135))])
    write_ogg("sfx_ui_page", mix, peak_target=0.34)

    # 6. sfx_ui_save (210ms): leather-book clasp click + warm muted kalimba C4 -> E4 -> G4 triad
    mix = np.zeros((int(0.210 * SR), 2))
    _place(mix, _band_noise(0.016, 1100.0, 3100.0, 230.0, seed=51), 0.000, 0.0, 0.45)
    _place(mix, _karplus_pluck(261.63, 0.160, damp=0.987, lp_hz=1500.0, decay_rate=11.0, seed=52), 0.005, -0.14, 0.80)
    _place(mix, _karplus_pluck(329.63, 0.155, damp=0.987, lp_hz=1600.0, decay_rate=11.0, seed=53), 0.044, 0.14, 0.82)
    _place(mix, _karplus_pluck(392.00, 0.150, damp=0.988, lp_hz=1650.0, decay_rate=10.5, seed=54), 0.084, 0.00, 0.90)
    write_ogg("sfx_ui_save", mix, peak_target=0.44)

    # 7. sfx_ui_load (190ms): soft pocket-watch ratchet double-tick + warm D4 -> A4 acoustic pluck
    mix = np.zeros((int(0.190 * SR), 2))
    _place(mix, _band_noise(0.012, 1400.0, 3600.0, 290.0, seed=61), 0.000, -0.08, 0.48)
    _place(mix, _band_noise(0.012, 1300.0, 3400.0, 280.0, seed=62), 0.026, 0.08, 0.42)
    _place(mix, _karplus_pluck(293.66, 0.150, damp=0.986, lp_hz=1500.0, decay_rate=11.5, seed=63), 0.032, -0.10, 0.82)
    _place(mix, _karplus_pluck(440.00, 0.140, damp=0.987, lp_hz=1650.0, decay_rate=11.0, seed=64), 0.068, 0.10, 0.86)
    write_ogg("sfx_ui_load", mix, peak_target=0.42)

    # 8. sfx_ui_tab (46ms): snappy dry wooden index-card flick
    mix = np.zeros((int(0.046 * SR), 2))
    _place(mix, _band_noise(0.022, 1300.0, 3600.0, 200.0, attack_ms=0.6, seed=71), 0.000, -0.08, 0.78)
    _place(mix, _wood_thump(0.026, 360.0, 175.0, drop_ms=4.5, decay=150.0), 0.003, 0.08, 0.68)
    write_ogg("sfx_ui_tab", mix, peak_target=0.32)

    # 9. sfx_ui_slider (18ms): ultra-short wooden detent micro-click
    mix = np.zeros((int(0.018 * SR), 2))
    _place(mix, _band_noise(0.012, 1100.0, 2700.0, 340.0, attack_ms=0.4, seed=81), 0.000, 0.0, 0.85)
    _place(mix, _wood_thump(0.014, 280.0, 150.0, drop_ms=3.5, decay=260.0), 0.000, 0.0, 0.55)
    write_ogg("sfx_ui_slider", mix, peak_target=0.16)

    # 10. sfx_ui_toggle (42ms): crisp mechanical brass-on-wood toggle switch (two-stage latch)
    mix = np.zeros((int(0.042 * SR), 2))
    _place(mix, _band_noise(0.012, 1400.0, 3800.0, 300.0, attack_ms=0.4, seed=91), 0.000, -0.06, 0.65)
    _place(mix, _band_noise(0.016, 950.0, 2800.0, 230.0, attack_ms=0.5, seed=92), 0.015, 0.06, 0.82)
    _place(mix, _wood_thump(0.024, 330.0, 160.0, drop_ms=4.5, decay=165.0), 0.015, 0.06, 0.75)
    write_ogg("sfx_ui_toggle", mix, peak_target=0.34)

    # 11. sfx_ui_choice (125ms): warm wooden tap + gentle muted kalimba D4+A4 strum
    mix = np.zeros((int(0.125 * SR), 2))
    _place(mix, _band_noise(0.015, 950.0, 2600.0, 230.0, seed=101), 0.000, 0.0, 0.45)
    _place(mix, _wood_thump(0.022, 270.0, 130.0, drop_ms=5.0, decay=160.0), 0.000, 0.0, 0.45)
    _place(mix, _karplus_pluck(293.66, 0.115, damp=0.985, lp_hz=1550.0, decay_rate=14.0, seed=102), 0.002, -0.10, 0.80)
    _place(mix, _karplus_pluck(440.00, 0.110, damp=0.986, lp_hz=1650.0, decay_rate=14.0, seed=103), 0.018, 0.10, 0.72)
    write_ogg("sfx_ui_choice", mix, peak_target=0.38)

    # 12. sfx_ui_music_play (185ms): warm felt needle-drop thud + muted nylon G3 -> D4 -> G4 strum
    mix = np.zeros((int(0.185 * SR), 2))
    _place(mix, _wood_thump(0.028, 165.0, 88.0, drop_ms=7.0, decay=120.0), 0.000, 0.0, 0.52)
    _place(mix, _band_noise(0.022, 700.0, 2200.0, 170.0, seed=111), 0.002, 0.0, 0.25)
    _place(mix, _karplus_pluck(196.00, 0.155, damp=0.987, lp_hz=1400.0, decay_rate=11.0, seed=112), 0.018, -0.12, 0.75)
    _place(mix, _karplus_pluck(293.66, 0.145, damp=0.987, lp_hz=1550.0, decay_rate=11.5, seed=113), 0.044, 0.00, 0.78)
    _place(mix, _karplus_pluck(392.00, 0.135, damp=0.988, lp_hz=1650.0, decay_rate=11.5, seed=114), 0.070, 0.12, 0.82)
    write_ogg("sfx_ui_music_play", mix, peak_target=0.40)

    # 13. sfx_ui_gallery (62ms): crisp wooden picture-frame clasp latch (zero sine)
    mix = np.zeros((int(0.062 * SR), 2))
    _place(mix, _band_noise(0.016, 1250.0, 3500.0, 240.0, attack_ms=0.5, seed=121), 0.000, -0.08, 0.75)
    _place(mix, _wood_thump(0.024, 320.0, 155.0, drop_ms=4.5, decay=155.0), 0.001, -0.08, 0.62)
    _place(mix, _wood_thump(0.028, 220.0, 115.0, drop_ms=6.0, decay=135.0), 0.024, 0.08, 0.58)
    write_ogg("sfx_ui_gallery", mix, peak_target=0.35)

    # 14. sfx_ui_notify (185ms): warm muted wooden marimba/kalimba E4 -> B4 two-note chime
    mix = np.zeros((int(0.185 * SR), 2))
    _place(mix, _band_noise(0.014, 900.0, 2400.0, 240.0, seed=131), 0.000, -0.10, 0.35)
    _place(mix, _karplus_pluck(329.63, 0.150, damp=0.986, lp_hz=1550.0, decay_rate=11.5, seed=132), 0.002, -0.10, 0.82)
    _place(mix, _karplus_pluck(493.88, 0.135, damp=0.987, lp_hz=1650.0, decay_rate=12.0, seed=133), 0.048, 0.10, 0.85)
    write_ogg("sfx_ui_notify", mix, peak_target=0.40)

    print("[DONE] 14-piece dry organic tactile UI SFX suite built!")


if __name__ == "__main__":
    build_all_ui_sfx()
