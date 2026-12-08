"""Rebuild 7 Investigation & Courtroom Accusation SFX (CPU-only, numpy + ffmpeg libvorbis -q:a 6).

Replaces eerie/creepy sounds with crisp, exhilarating, heroic baroque courtroom & detective SFX:
  - sfx_evidence_get.ogg     : bright crystalline harp/celesta discovery flourish + crisp accent
  - sfx_objection.ogg        : heroic baroque brass chord stab + decisive snare/timpani impact
  - sfx_gavel.ogg            : authoritative resonant oak gavel knock on courtroom sounding block
  - sfx_prism_activate.ogg   : sparkling crystalline tuning-fork prism harmonic sweep
  - sfx_bell_wrong.ogg       : clean, non-creepy muted-brass/marimba two-note miss cadence
  - sfx_clock_13.ogg         : noble, majestic baroque carillon bell chime + clockwork escapement click
  - sfx_heartbeat.ogg        : clean, tight acoustic timpani double-pulse (zero horror sub-bass drone)
"""

from __future__ import annotations

import math
import subprocess
from pathlib import Path
import wave
import numpy as np

SR = 44100
SFX_DIR = Path(r"D:\Work\09-flagship--大型制作项目\nocturne-of-glass-bells--视觉小说\game\audio\sfx")


def write_ogg(name: str, stereo: np.ndarray, peak_target: float = 0.72) -> None:
    SFX_DIR.mkdir(parents=True, exist_ok=True)
    peak = float(np.max(np.abs(stereo))) + 1e-9
    audio = np.clip(stereo * (peak_target / peak), -0.98, 0.98)
    # Short 3ms fade-out tail to guarantee zero click at end of buffer
    fade_n = min(int(0.004 * SR), len(audio))
    if fade_n > 0:
        fade = np.linspace(1.0, 0.0, fade_n)[:, None]
        audio[-fade_n:] *= fade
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
    print(f"  [SFX] {ogg_path.name:24s} ({ogg_path.stat().st_size / 1024:5.1f} KB)")


def _one_pole_lp(x: np.ndarray, cutoff_hz: float) -> np.ndarray:
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    dt = 1.0 / SR
    alpha = dt / (rc + dt)
    out = np.empty_like(x)
    prev = 0.0
    for i in range(len(x)):
        prev = prev + alpha * (x[i] - prev)
        out[i] = prev
    return out


def _band_noise(dur: float, lp_hz: float, hp_hz: float, decay: float, seed: int = 101) -> np.ndarray:
    n = int(dur * SR)
    rng = np.random.default_rng(seed)
    raw = rng.normal(0.0, 1.0, n)
    lp = _one_pole_lp(raw, lp_hz)
    bp = lp - _one_pole_lp(lp, hp_hz)
    t = np.arange(n) / SR
    env = np.minimum(1.0, t / 0.0012) * np.exp(-t * decay)
    return bp * env


def _crystal_note(freq: float, dur: float, decay: float = 5.5, sparkle: float = 0.45) -> np.ndarray:
    """Pure, luminous celesta / crystal-harp note with zero eerie inharmonic beating."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    attack = np.minimum(1.0, t / 0.0025)
    sig = (
        1.00 * np.sin(2 * math.pi * freq * t) * np.exp(-t * decay)
        + 0.42 * np.sin(2 * math.pi * (freq * 2.0) * t) * np.exp(-t * (decay * 1.45))
        + sparkle * 0.22 * np.sin(2 * math.pi * (freq * 3.0) * t) * np.exp(-t * (decay * 2.1))
        + sparkle * 0.10 * np.sin(2 * math.pi * (freq * 4.0) * t) * np.exp(-t * (decay * 2.9))
    )
    return sig * attack


def _brass_voice(freq: float, dur: float, attack_s: float = 0.018, decay: float = 3.2) -> np.ndarray:
    """Bright, heroic baroque orchestral horn/trumpet harmonic voice."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    # Subtle heroic pitch scoop (+0.8% -> 0% over first 25ms)
    pitch_mult = 1.0 - 0.012 * np.exp(-t / 0.018)
    phase = 2.0 * math.pi * freq * np.cumsum(pitch_mult) / SR
    # Brass harmonic richness (sawtooth-like warm brass partials)
    sig = np.zeros(n)
    weights = [1.00, 0.72, 0.56, 0.38, 0.26, 0.16, 0.09, 0.05]
    for k, w in enumerate(weights, start=1):
        # Higher brass harmonics bloom slightly later and decay slightly faster
        h_env = np.minimum(1.0, t / (attack_s * (1.0 + 0.18 * k))) * np.exp(-t * (decay * (1.0 + 0.12 * (k - 1))))
        sig += w * np.sin(k * phase) * h_env
    # Gentle warm saturation for cohesive brass punch
    return np.tanh(sig * 0.85)


def _add_stereo(mix: np.ndarray, mono: np.ndarray, offset_s: float, pan: float = 0.0, gain: float = 1.0) -> None:
    idx = int(offset_s * SR)
    if idx >= len(mix):
        return
    ln = min(len(mono), len(mix) - idx)
    if ln <= 0:
        return
    l_gain = gain * math.sqrt(0.5 * (1.0 - max(-1.0, min(1.0, pan))))
    r_gain = gain * math.sqrt(0.5 * (1.0 + max(-1.0, min(1.0, pan))))
    mix[idx:idx + ln, 0] += mono[:ln] * l_gain
    mix[idx:idx + ln, 1] += mono[:ln] * r_gain


def _add_short_hall(stereo: np.ndarray, wet: float = 0.18) -> np.ndarray:
    """Clean, bright wooden courtroom early reflections (short & crisp, never murky)."""
    out = stereo.copy()
    taps = [
        (0.019, 0.42, 0.30),
        (0.037, 0.24, 0.36),
        (0.058, 0.22, 0.18),
        (0.083, 0.14, 0.16),
    ]
    n = len(stereo)
    for delay_s, g_l, g_r in taps:
        d = int(delay_s * SR)
        if d < n:
            out[d:, 0] += stereo[:n - d, 1] * (g_l * wet)
            out[d:, 1] += stereo[:n - d, 0] * (g_r * wet)
    return out


def build_sfx_evidence_get() -> None:
    """Crisp, exhilarating detective discovery chime (D major 9 sparkling flourish)."""
    dur = 1.10
    mix = np.zeros((int(dur * SR), 2))
    # Crisp mechanical clasp / parchment snap at t=0
    snap = _band_noise(0.07, 4200.0, 900.0, 75.0, seed=11)
    _add_stereo(mix, snap, 0.0, pan=0.0, gain=0.28)
    # Bright ascending baroque harp/celesta flourish (D5 -> F#5 -> A5 -> D6 -> E6 -> F#6)
    notes = [
        (587.33, 0.000, -0.22, 0.68, 0.85, 5.2),
        (739.99, 0.055,  0.18, 0.65, 0.80, 5.0),
        (880.00, 0.110, -0.14, 0.72, 0.85, 4.6),
        (1174.66, 0.165, 0.16, 0.80, 0.90, 3.8),
        (1318.51, 0.220, -0.08, 0.60, 0.75, 4.2),
        (1479.98, 0.270, 0.06, 0.90, 0.95, 3.4),
    ]
    for freq, off, pan, gain, ndur, dec in notes:
        _add_stereo(mix, _crystal_note(freq, ndur, decay=dec, sparkle=0.55), off, pan=pan, gain=gain)
    # Warm supporting D4 + A4 harmonic foundation (short & bright)
    _add_stereo(mix, _crystal_note(293.66, 0.55, decay=6.5, sparkle=0.25), 0.0, pan=-0.1, gain=0.35)
    _add_stereo(mix, _crystal_note(440.00, 0.55, decay=6.0, sparkle=0.25), 0.055, pan=0.1, gain=0.32)
    write_ogg("sfx_evidence_get", _add_short_hall(mix, wet=0.20), peak_target=0.72)


def build_sfx_objection() -> None:
    """Heroic, punchy baroque courtroom orchestral accusation hit!"""
    dur = 1.05
    mix = np.zeros((int(dur * SR), 2))
    n_imp = int(0.24 * SR)
    t_imp = np.arange(n_imp) / SR

    # 1. Tight, punchy orchestral timpani + wood-rim crack (fast decay, zero sub-bass drone)
    pitch_drop = 148.0 * np.exp(-t_imp * 18.0) + 92.0
    timp_phase = 2.0 * math.pi * np.cumsum(pitch_drop) / SR
    timpani = np.sin(timp_phase) * np.minimum(1.0, t_imp / 0.002) * np.exp(-t_imp * 14.0)
    crack = _band_noise(0.11, 5600.0, 1100.0, 48.0, seed=22)
    _add_stereo(mix, timpani, 0.0, pan=0.0, gain=0.95)
    _add_stereo(mix, crack, 0.0, pan=0.0, gain=0.65)

    # 2. Bright, triumphant heroic D-major brass chord stab (D4, A4, D5, F#5, A5)
    brass_chord = [
        (293.66, -0.28, 0.72, 3.6),
        (440.00,  0.26, 0.68, 3.5),
        (587.33, -0.16, 0.85, 3.3),
        (739.99,  0.18, 0.78, 3.4),
        (880.00,  0.00, 0.70, 3.6),
    ]
    for freq, pan, gain, dec in brass_chord:
        _add_stereo(mix, _brass_voice(freq, 0.88, attack_s=0.014, decay=dec), 0.006, pan=pan, gain=gain)

    # 3. Crisp metallic chime / brass accent sparkle on top
    _add_stereo(mix, _crystal_note(1174.66, 0.62, decay=5.5, sparkle=0.65), 0.008, pan=-0.12, gain=0.42)
    _add_stereo(mix, _crystal_note(1760.00, 0.50, decay=6.8, sparkle=0.60), 0.012, pan=0.14, gain=0.30)
    shimmer = _band_noise(0.32, 9000.0, 3400.0, 13.0, seed=29)
    _add_stereo(mix, shimmer, 0.005, pan=0.08, gain=0.22)

    write_ogg("sfx_objection", _add_short_hall(mix, wet=0.22), peak_target=0.82)


def build_sfx_gavel() -> None:
    """Decisive, authoritative resonant oak gavel knock on wooden courtroom sounding block."""
    dur = 0.62
    mix = np.zeros((int(dur * SR), 2))

    def single_knock(dur_k: float, seed: int) -> np.ndarray:
        n = int(dur_k * SR)
        t = np.arange(n) / SR
        # Sharp hardwood transient crack
        crack = _band_noise(dur_k, 4800.0, 750.0, 82.0, seed=seed) * 0.75
        # Resonant solid oak block formants (crisp woody body, no low horror boom)
        wood_body = (
            1.00 * np.sin(2 * math.pi * 315.0 * t + 0.15 * np.exp(-t * 90.0)) * np.exp(-t * 28.0)
            + 0.78 * np.sin(2 * math.pi * 645.0 * t) * np.exp(-t * 34.0)
            + 0.45 * np.sin(2 * math.pi * 1190.0 * t) * np.exp(-t * 48.0)
            + 0.22 * np.sin(2 * math.pi * 1920.0 * t) * np.exp(-t * 65.0)
        ) * np.minimum(1.0, t / 0.001)
        # Warm desk thump (145 Hz fast decay)
        desk = 0.45 * np.sin(2 * math.pi * 145.0 * t) * np.exp(-t * 32.0) * np.minimum(1.0, t / 0.0015)
        return np.tanh((crack + wood_body + desk) * 1.15)

    # Authoritative double-knock (strong primary strike + crisp confirming tap, classic courtroom gavel!)
    _add_stereo(mix, single_knock(0.32, seed=31), 0.000, pan=-0.04, gain=1.00)
    _add_stereo(mix, single_knock(0.36, seed=37), 0.205, pan=0.04, gain=0.86)
    write_ogg("sfx_gavel", _add_short_hall(mix, wet=0.24), peak_target=0.80)


def _karplus_strong(freq: float, dur: float, damp: float = 0.992, seed: int = 101) -> np.ndarray:
    """Warm physical-modeling plucked acoustic string (nylon harp / wooden kalimba, zero sine beep)."""
    n = int(dur * SR)
    period = max(2, int(round(SR / freq)))
    rng = np.random.default_rng(seed)
    # Soft warm-filtered noise burst to excite the string naturally
    exc = _one_pole_lp(rng.normal(0.0, 1.0, period), 1400.0)
    exc = exc - np.mean(exc)
    buf = np.zeros(n + period, dtype=np.float64)
    buf[:period] = exc
    for i in range(period, n + period):
        buf[i] = damp * 0.5 * (buf[i - period] + buf[i - period - 1])
    out = buf[period:]
    t = np.arange(n) / SR
    # Smooth warm wooden-body decay envelope
    env = np.minimum(1.0, t / 0.004) * np.exp(-t * 4.8)
    return _one_pole_lp(out * env, 2200.0)


def build_sfx_prism_activate() -> None:
    """Warm, organic muted acoustic harp/kalimba chord (zero high-pitched eerie sine waves)."""
    dur = 0.58
    mix = np.zeros((int(dur * SR), 2))
    # Gentle wooden finger-brush transient
    brush = _band_noise(0.045, 1800.0, 400.0, 85.0, seed=41)
    _add_stereo(mix, brush, 0.0, pan=0.0, gain=0.18)

    # Warm mid-register Dmaj9 acoustic harp/kalimba strum (strictly <= 660 Hz, warm & cozy)
    notes = [
        (293.66, 0.000, -0.14, 0.72, 401),  # D4
        (369.99, 0.028,  0.10, 0.62, 402),  # F#4
        (440.00, 0.056, -0.08, 0.65, 403),  # A4
        (554.37, 0.084,  0.14, 0.50, 404),  # C#5
        (659.25, 0.112,  0.00, 0.42, 405),  # E5
    ]
    for freq, off, pan, gain, seed in notes:
        _add_stereo(mix, _karplus_strong(freq, 0.45, damp=0.990, seed=seed), off, pan=pan, gain=gain)

    write_ogg("sfx_prism_activate", _add_short_hall(mix, wet=0.08), peak_target=0.45)


def build_sfx_bell_wrong() -> None:
    """Clean, refined classical two-note 'miss' cadence (muted brass/marimba, zero horror)."""
    dur = 0.48
    mix = np.zeros((int(dur * SR), 2))
    # Brisk, clean descending F4 -> D4 woody marimba + soft muted horn tone
    tap1 = _band_noise(0.06, 2200.0, 400.0, 90.0, seed=51)
    tap2 = _band_noise(0.07, 1900.0, 350.0, 85.0, seed=53)
    _add_stereo(mix, tap1, 0.000, pan=-0.08, gain=0.25)
    _add_stereo(mix, tap2, 0.130, pan=0.08, gain=0.28)

    # Warm woody marimba tones (clean harmonic ratios, rapid tidy decay)
    n1 = _crystal_note(349.23, 0.18, decay=13.5, sparkle=0.12)  # F4
    n2 = _crystal_note(293.66, 0.30, decay=9.5, sparkle=0.10)   # D4
    b1 = _brass_voice(349.23, 0.15, attack_s=0.008, decay=14.0) * 0.25
    b2 = _brass_voice(293.66, 0.28, attack_s=0.010, decay=10.5) * 0.28

    _add_stereo(mix, n1, 0.000, pan=-0.10, gain=0.72)
    _add_stereo(mix, b1, 0.000, pan=-0.10, gain=0.45)
    _add_stereo(mix, n2, 0.130, pan=0.10, gain=0.80)
    _add_stereo(mix, b2, 0.130, pan=0.10, gain=0.50)

    write_ogg("sfx_bell_wrong", _add_short_hall(mix, wet=0.12), peak_target=0.62)


def build_sfx_clock_13() -> None:
    """Majestic, noble baroque carillon clocktower bell chime + crisp escapement latch."""
    dur = 2.35
    mix = np.zeros((int(dur * SR), 2))

    # 1. Crisp mechanical clockwork escapement click-latch right before strike (t=0.00, 0.065)
    tick1 = _band_noise(0.035, 5200.0, 1400.0, 130.0, seed=61)
    tick2 = _band_noise(0.045, 4400.0, 1100.0, 110.0, seed=62)
    _add_stereo(mix, tick1, 0.000, pan=-0.12, gain=0.26)
    _add_stereo(mix, tick2, 0.065, pan=0.12, gain=0.32)

    # 2. Noble tuned carillon bronze-and-crystal bell strike at t=0.11 (D4 = 293.66 Hz, pure major harmonic series)
    strike_t = 0.11
    n_b = int((dur - strike_t) * SR)
    t = np.arange(n_b) / SR
    f0 = 293.66  # D4 — warm, grand, regal
    attack = np.minimum(1.0, t / 0.003)

    # Pure consonant carillon bell partials (major third 2.5x instead of spooky minor third 2.4x!)
    bell = (
        0.55 * np.sin(2 * math.pi * (f0 * 0.5) * t) * np.exp(-t * 1.45)   # warm D3 hum
        + 1.00 * np.sin(2 * math.pi * (f0 * 1.0) * t) * np.exp(-t * 1.75)  # D4 prime
        + 0.48 * np.sin(2 * math.pi * (f0 * 2.0) * t) * np.exp(-t * 2.35)  # D5 nominal
        + 0.34 * np.sin(2 * math.pi * (f0 * 2.5) * t) * np.exp(-t * 2.85)  # F#5 bright major tierce
        + 0.28 * np.sin(2 * math.pi * (f0 * 3.0) * t) * np.exp(-t * 3.30)  # A5 quint
        + 0.18 * np.sin(2 * math.pi * (f0 * 4.0) * t) * np.exp(-t * 4.20)  # D6 super-octave
        + 0.10 * np.sin(2 * math.pi * (f0 * 5.0) * t) * np.exp(-t * 5.20)  # F#6 crystalline top
    ) * attack

    # Crisp bronze hammer strike transient
    hammer = _band_noise(0.08, 4200.0, 900.0, 65.0, seed=67)
    _add_stereo(mix, hammer, strike_t, pan=0.0, gain=0.40)
    _add_stereo(mix, bell, strike_t, pan=-0.05, gain=0.90)
    # Subtle crystalline overtone echo on right channel for wide cathedral grandeur
    _add_stereo(mix, _crystal_note(f0 * 2.0, 1.8, decay=2.4, sparkle=0.45), strike_t + 0.006, pan=0.18, gain=0.28)

    write_ogg("sfx_clock_13", _add_short_hall(mix, wet=0.28), peak_target=0.76)


def build_sfx_heartbeat() -> None:
    """Clean, tight acoustic timpani double-pulse (dramatic focus, zero horror sub-bass drone)."""
    dur = 1.42
    mix = np.zeros((int(dur * SR), 2))

    def pulse(f_start: float, f_end: float, p_dur: float, decay: float, seed: int) -> np.ndarray:
        n = int(p_dur * SR)
        t = np.arange(n) / SR
        freq = f_end + (f_start - f_end) * np.exp(-t * 22.0)
        phase = 2.0 * math.pi * np.cumsum(freq) / SR
        body = (
            1.00 * np.sin(phase)
            + 0.30 * np.sin(2.0 * phase) * np.exp(-t * 24.0)
        ) * np.minimum(1.0, t / 0.006) * np.exp(-t * decay)
        felt = _band_noise(p_dur, 620.0, 120.0, 42.0, seed=seed) * 0.28
        return body + felt

    # Two crisp, restrained "lub-dub" cycles (t=0.00/0.22 and t=0.72/0.94), silent between beats
    _add_stereo(mix, pulse(108.0, 74.0, 0.20, 18.0, seed=71), 0.00, pan=0.0, gain=0.95)
    _add_stereo(mix, pulse(122.0, 86.0, 0.18, 22.0, seed=72), 0.21, pan=0.0, gain=0.72)
    _add_stereo(mix, pulse(108.0, 74.0, 0.20, 18.0, seed=73), 0.72, pan=0.0, gain=0.88)
    _add_stereo(mix, pulse(122.0, 86.0, 0.18, 22.0, seed=74), 0.93, pan=0.0, gain=0.65)

    write_ogg("sfx_heartbeat", _add_short_hall(mix, wet=0.10), peak_target=0.70)


def build_sfx_snow_wind() -> None:
    """Gentle, airy, non-eerie winter snowfall breeze (soft broad air, zero howling horror drone)."""
    dur = 2.2
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(808)
    raw_l = rng.normal(0.0, 1.0, n)
    raw_r = rng.normal(0.0, 1.0, n)
    # Double low-pass for silky soft air without any resonant howling frequency
    air_l = _one_pole_lp(_one_pole_lp(raw_l, 900.0), 650.0)
    air_r = _one_pole_lp(_one_pole_lp(raw_r, 950.0), 680.0)
    # Remove sub-bass rumble (< 90 Hz)
    air_l = air_l - _one_pole_lp(air_l, 90.0)
    air_r = air_r - _one_pole_lp(air_r, 90.0)
    # Smooth bell-curve breath envelope (gentle rise & fall)
    env = np.sin(math.pi * t / dur) ** 1.6
    mix = np.column_stack([air_l * env, air_r * env])
    write_ogg("sfx_snow_wind", mix, peak_target=0.28)


def main() -> None:
    print("[REBUILD COURTROOM SFX] Generating 8 crisp, non-eerie baroque courtroom & atmosphere SFX...")
    build_sfx_evidence_get()
    build_sfx_objection()
    build_sfx_gavel()
    build_sfx_prism_activate()
    build_sfx_bell_wrong()
    build_sfx_clock_13()
    build_sfx_heartbeat()
    build_sfx_snow_wind()
    print("[DONE] All 8 courtroom/investigation/atmosphere SFX rebuilt cleanly!")


if __name__ == "__main__":
    main()
