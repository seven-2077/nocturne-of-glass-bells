"""Procedural Musical BGM & Gothic SFX Synthesizer for Nocturne of Glass Bells.
Outputs 44.1 kHz, 16-bit Stereo PCM WAV files with seamless circular reverb looping.
"""
from __future__ import annotations

import math
from pathlib import Path
import wave
import numpy as np
from scipy import signal

SR = 44100
ROOT = Path(r"C:\Users\Seven\Desktop\模型测试\nocturne-of-glass-bells")
BGM_DIR = ROOT / "game" / "audio" / "bgm"
SFX_DIR = ROOT / "game" / "audio" / "sfx"
BGM_DIR.mkdir(parents=True, exist_ok=True)
SFX_DIR.mkdir(parents=True, exist_ok=True)

NOTE_MAP = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
            "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def note_freq(name: str) -> float:
    """Convert e.g. 'D4', 'Bb3', 'F#5' to Hz (A4 = 440)."""
    if len(name) >= 2 and name[1] in ("#", "b"):
        pitch, octv = name[:2], int(name[2:])
    else:
        pitch, octv = name[:1], int(name[1:])
    midi = 12 * (octv + 1) + NOTE_MAP[pitch]
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def save_wav(path: Path, stereo: np.ndarray, target_rms_db: float = -15.0, peak_limit: float = 0.92, is_oneshot: bool = False) -> None:
    """Normalize smoothly, soft-clip peaks if needed, and write 16-bit stereo WAV."""
    data = np.asarray(stereo, dtype=np.float64)
    if data.ndim == 1:
        data = np.stack([data, data], axis=1)
    if is_oneshot:
        # 1.5ms micro fade-in & 60ms cosine tail fade-out for zero-pop playback
        fin = min(len(data) // 4, int(0.0015 * SR))
        fout = min(len(data) // 2, int(0.060 * SR))
        if fin > 1:
            data[:fin] *= np.linspace(0.0, 1.0, fin)[:, None]
        if fout > 1:
            data[-fout:] *= (0.5 * (1.0 + np.cos(np.linspace(0.0, math.pi, fout))))[:, None]
    # Remove DC offset
    data -= np.mean(data, axis=0, keepdims=True)
    rms = np.sqrt(np.mean(data ** 2)) + 1e-12
    target_rms = 10.0 ** (target_rms_db / 20.0)
    gain = target_rms / rms
    peak = np.max(np.abs(data)) * gain
    if peak > peak_limit:
        gain *= peak_limit / peak
    data = np.tanh(data * gain * 1.05) / np.tanh(1.05) * 0.98
    pcm = np.clip(data * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    final_rms = 20.0 * math.log10(np.sqrt(np.mean((pcm / 32767.0) ** 2)) + 1e-12)
    final_peak = 20.0 * math.log10(np.max(np.abs(pcm / 32767.0)) + 1e-12)
    dur = len(pcm) / SR
    print(f"  -> {path.name:26s} | {dur:5.2f}s | RMS {final_rms:6.2f} dB | Peak {final_peak:6.2f} dB")


def lowpass(buf: np.ndarray, cutoff: float, order: int = 2) -> np.ndarray:
    b, a = signal.butter(order, min(cutoff / (SR * 0.5), 0.95), btype="low")
    return signal.lfilter(b, a, buf, axis=0)


def bandpass(buf: np.ndarray, low: float, high: float, order: int = 2) -> np.ndarray:
    b, a = signal.butter(order, [max(low / (SR * 0.5), 0.001), min(high / (SR * 0.5), 0.95)], btype="band")
    return signal.lfilter(b, a, buf, axis=0)


def schroeder_reverb_loop(dry: np.ndarray, wet: float = 0.28, decay: float = 0.72) -> np.ndarray:
    """Apply smooth stereo comb+allpass reverb over 2 wrapped cycles and return cycle 2 for 100% seamless loops."""
    n = len(dry)
    doubled = np.concatenate([dry, dry], axis=0)
    out = np.zeros_like(doubled)
    comb_delays_l = [1557, 1617, 1491, 1422]
    comb_delays_r = [1580, 1640, 1514, 1445]
    for ch, delays in enumerate([comb_delays_l, comb_delays_r]):
        acc = np.zeros(len(doubled), dtype=np.float64)
        x = doubled[:, ch]
        for d in delays:
            # y[n] = x[n] + g * lp(y[n-d]) approximated cleanly via damped comb
            b = np.zeros(d + 1)
            b[d] = 1.0
            a = np.zeros(d + 1)
            a[0] = 1.0
            a[d] = -decay * 0.88
            c_out = signal.lfilter(b, a, x)
            acc += lowpass(c_out, 4200.0, order=1)
        acc *= 0.25
        # 2 allpass diffusers
        for d, g in [(225, 0.5), (556, 0.5)]:
            b = np.zeros(d + 1)
            b[0] = -g
            b[d] = 1.0
            a = np.zeros(d + 1)
            a[0] = 1.0
            a[d] = -g
            acc = signal.lfilter(b, a, acc)
        out[:, ch] = doubled[:, ch] * (1.0 - wet * 0.35) + acc * wet

    # Extract 2nd cycle so reverb tail from end of cycle 1 smoothly enters start of cycle 2
    looped = out[n:2 * n].copy()
    return looped


def schroeder_reverb_oneshot(dry: np.ndarray, wet: float = 0.30, decay: float = 0.68) -> np.ndarray:
    out = np.zeros_like(dry)
    for ch, delays in enumerate([[1557, 1617, 1491], [1580, 1640, 1514]]):
        acc = np.zeros(len(dry), dtype=np.float64)
        x = dry[:, ch]
        for d in delays:
            b = np.zeros(d + 1)
            b[d] = 1.0
            a = np.zeros(d + 1)
            a[0] = 1.0
            a[d] = -decay
            acc += lowpass(signal.lfilter(b, a, x), 4800.0, order=1)
        out[:, ch] = x * (1.0 - wet * 0.25) + acc * (wet / 3.0)
    return out


def pan_stereo(mono: np.ndarray, pan: float = 0.0) -> np.ndarray:
    """pan in [-1.0, 1.0]."""
    ang = (np.clip(pan, -1.0, 1.0) + 1.0) * math.pi / 4.0
    return np.stack([mono * math.cos(ang), mono * math.sin(ang)], axis=1)


# --- Instrument Synthesizers ---

def synth_piano(freq: float, dur: float, vel: float = 0.7) -> np.ndarray:
    n = max(1, int((dur + 0.8) * SR))
    t = np.arange(n) / SR
    att = np.minimum(1.0, t / 0.008)
    rel_start = max(0.05, dur - 0.04)
    rel = np.where(t > rel_start, np.exp(-(t - rel_start) * 5.2), 1.0)
    sig = np.zeros(n, dtype=np.float64)
    inharm = 0.00018 * (freq / 261.6)
    partials = [(1, 1.0, 1.15), (2, 0.52, 1.85), (3, 0.26, 2.7), (4, 0.14, 3.8), (5, 0.06, 5.2)]
    for k, amp, d_rate in partials:
        fk = freq * k * math.sqrt(1.0 + inharm * k * k)
        if fk > SR * 0.42:
            continue
        env = np.exp(-t * d_rate * (0.7 + 0.0012 * freq))
        sig += amp * env * np.sin(2.0 * math.pi * fk * t + (k * 0.37))
    # Soft hammer felt transient
    thump = np.exp(-t * 140.0) * np.sin(2.0 * math.pi * min(freq * 1.5, 420.0) * t) * 0.12
    sig = (sig * 0.55 + thump) * att * rel * vel
    pan = np.clip((math.log2(max(freq, 60.0) / 261.6)) * 0.18, -0.55, 0.55)
    return pan_stereo(sig, pan)


def synth_glass_bell(freq: float, dur: float, vel: float = 0.7) -> np.ndarray:
    n = max(1, int((dur + 1.4) * SR))
    t = np.arange(n) / SR
    att = np.minimum(1.0, t / 0.004)
    # Modal crystal bell ratios
    modes = [
        (1.000, 1.00, 1.1),
        (2.000, 0.45, 1.9),
        (2.756, 0.20, 4.6),
        (4.000, 0.11, 6.8),
        (5.404, 0.05, 10.5),
    ]
    sig = np.zeros(n, dtype=np.float64)
    for ratio, amp, decay in modes:
        f = freq * ratio
        if f > SR * 0.44:
            continue
        vib = 0.0015 * np.sin(2.0 * math.pi * 4.8 * t) if ratio == 1.0 else 0.0
        sig += amp * np.exp(-t * decay) * np.sin(2.0 * math.pi * f * (t + vib))
    # Subtle glassy strike sparkle
    strike = np.exp(-t * 95.0) * np.sin(2.0 * math.pi * min(freq * 4.0, 9000.0) * t) * 0.12
    mono = (sig * 0.52 + strike) * att * vel
    pan = np.clip((math.log2(max(freq, 120.0) / 523.25)) * 0.25, -0.6, 0.6)
    return pan_stereo(mono, pan)


def synth_music_box(freq: float, dur: float, vel: float = 0.65) -> np.ndarray:
    n = max(1, int((dur + 0.9) * SR))
    t = np.arange(n) / SR
    att = np.minimum(1.0, t / 0.0025)
    sig = (
        1.0 * np.exp(-t * 2.1) * np.sin(2.0 * math.pi * freq * t)
        + 0.34 * np.exp(-t * 4.2) * np.sin(2.0 * math.pi * freq * 2.0 * t)
        + 0.14 * np.exp(-t * 8.5) * np.sin(2.0 * math.pi * freq * 3.005 * t)
        + 0.07 * np.exp(-t * 16.0) * np.sin(2.0 * math.pi * min(freq * 5.2, 11000.0) * t)
    )
    mono = sig * 0.5 * att * vel
    pan = np.clip((math.log2(max(freq, 200.0) / 659.25)) * 0.28, -0.6, 0.6)
    return pan_stereo(mono, pan)


def synth_organ(freq: float, dur: float, vel: float = 0.55) -> np.ndarray:
    n = max(1, int((dur + 0.4) * SR))
    t = np.arange(n) / SR
    att = np.minimum(1.0, t / 0.09)
    rel = np.where(t > dur, np.exp(-(t - dur) * 6.5), 1.0)
    # 16', 8', 4', 2' gentle flute-principal pipes
    pipes = [(0.5, 0.32), (1.0, 0.72), (2.0, 0.38), (3.0, 0.14), (4.0, 0.09)]
    trem = 1.0 + 0.025 * np.sin(2.0 * math.pi * 4.2 * t)
    sig_l = np.zeros(n, dtype=np.float64)
    sig_r = np.zeros(n, dtype=np.float64)
    for mult, amp in pipes:
        f = freq * mult
        if f > 4800.0:
            continue
        sig_l += amp * np.sin(2.0 * math.pi * f * 0.9992 * t + 0.2)
        sig_r += amp * np.sin(2.0 * math.pi * f * 1.0008 * t + 0.9)
    st = np.stack([sig_l, sig_r], axis=1)
    st = lowpass(st, 3200.0, order=2)
    return st * (att * rel * trem * vel * 0.32)[:, None]


def synth_strings(freq: float, dur: float, vel: float = 0.55, fast: bool = False) -> np.ndarray:
    n = max(1, int((dur + 0.6) * SR))
    t = np.arange(n) / SR
    att_t = 0.04 if fast else 0.32
    att = np.minimum(1.0, t / att_t)
    rel = np.where(t > dur, np.exp(-(t - dur) * (7.0 if fast else 3.2)), 1.0)
    # 3-voice ensemble band-limited sawtooth (first 10 harmonics)
    l_sig = np.zeros(n, dtype=np.float64)
    r_sig = np.zeros(n, dtype=np.float64)
    vib = 0.0022 * np.sin(2.0 * math.pi * 5.1 * t)
    for det, pl, pr in [(-0.0035, 0.85, 0.35), (0.0, 0.6, 0.6), (0.0038, 0.35, 0.85)]:
        f0 = freq * (1.0 + det)
        voice = np.zeros(n, dtype=np.float64)
        for h in range(1, 9):
            fh = f0 * h
            if fh > 5500.0:
                break
            voice += (1.0 / (h ** 1.15)) * np.sin(2.0 * math.pi * fh * (t + vib) + h * 0.4)
        l_sig += voice * pl
        r_sig += voice * pr
    st = lowpass(np.stack([l_sig, r_sig], axis=1), 2400.0 if not fast else 3200.0, order=2)
    return st * (att * rel * vel * 0.24)[:, None]


def synth_cello(freq: float, dur: float, vel: float = 0.65) -> np.ndarray:
    n = max(1, int((dur + 0.5) * SR))
    t = np.arange(n) / SR
    att = np.minimum(1.0, t / 0.14)
    rel = np.where(t > dur, np.exp(-(t - dur) * 4.5), 1.0)
    vib = 0.003 * np.sin(2.0 * math.pi * 4.9 * t) * np.minimum(1.0, t / 0.35)
    sig = np.zeros(n, dtype=np.float64)
    for h in range(1, 10):
        sig += (1.0 / (h ** 1.05)) * np.sin(2.0 * math.pi * freq * h * (t + vib))
    sig = lowpass(sig, 1150.0, order=2) * att * rel * vel * 0.42
    return pan_stereo(sig, -0.18)


def synth_pizz(freq: float, dur: float = 0.4, vel: float = 0.65) -> np.ndarray:
    n = max(1, int(0.65 * SR))
    t = np.arange(n) / SR
    att = np.minimum(1.0, t / 0.004)
    sig = (
        np.exp(-t * 6.5) * np.sin(2.0 * math.pi * freq * t)
        + 0.45 * np.exp(-t * 14.0) * np.sin(2.0 * math.pi * freq * 2.0 * t)
        + 0.20 * np.exp(-t * 25.0) * np.sin(2.0 * math.pi * freq * 3.0 * t)
    )
    sig = lowpass(sig, 1600.0, order=2) * att * vel * 0.55
    return pan_stereo(sig, 0.15)


def synth_timpani(freq: float = 82.4, vel: float = 0.75) -> np.ndarray:
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    pitch_env = freq * (1.0 + 0.38 * np.exp(-t * 36.0))
    phase = np.cumsum(2.0 * math.pi * pitch_env / SR)
    sig = (
        np.exp(-t * 3.4) * np.sin(phase)
        + 0.35 * np.exp(-t * 6.5) * np.sin(phase * 1.5)
        + 0.15 * np.exp(-t * 11.0) * np.sin(phase * 1.98)
    )
    sig = lowpass(sig, 450.0, order=2) * np.minimum(1.0, t / 0.005) * vel * 0.85
    return pan_stereo(sig, -0.05)


def synth_clock_tick(accent: bool = False, vel: float = 0.32) -> np.ndarray:
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    f = 2200.0 if accent else 1650.0
    sig = np.exp(-t * 85.0) * (np.sin(2.0 * math.pi * f * t) + 0.4 * np.sin(2.0 * math.pi * f * 1.72 * t))
    return pan_stereo(sig * vel, 0.32 if accent else -0.32)


def add_event(mix: np.ndarray, sample: np.ndarray, start_sec: float, loop_len: int) -> None:
    """Place event into circular loop buffer so long tails wrap cleanly around loop boundary."""
    idx = int(round(start_sec * SR)) % loop_len
    slen = len(sample)
    if idx + slen <= loop_len:
        mix[idx:idx + slen] += sample
    else:
        part1 = loop_len - idx
        mix[idx:] += sample[:part1]
        rem = slen - part1
        if rem <= loop_len:
            mix[:rem] += sample[part1:]
        else:
            mix[:loop_len] += sample[part1:part1 + loop_len]


# --- 8 Seamless Loopable BGMs ---

def build_bgm_title():
    # D minor, 72 BPM, 8 bars = 26.6667 s
    bpm = 72.0
    beat = 60.0 / bpm
    bars = 8
    loop_len = int(round(bars * 4 * beat * SR))
    mix = np.zeros((loop_len, 2), dtype=np.float64)

    prog = [
        ("D3", ["D4", "F4", "A4", "D5", "F5", "A4", "D5", "E5"]),
        ("Bb2", ["Bb3", "D4", "F4", "Bb4", "D5", "F4", "Bb4", "C5"]),
        ("G2", ["G3", "Bb3", "D4", "G4", "Bb4", "D4", "G4", "A4"]),
        ("A2", ["A3", "C#4", "E4", "A4", "C#5", "E4", "G4", "E4"]),
        ("D3", ["D4", "F4", "A4", "D5", "A5", "F5", "D5", "A4"]),
        ("C3", ["C4", "E4", "G4", "C5", "G5", "E5", "C5", "G4"]),
        ("Bb2", ["Bb3", "D4", "F4", "Bb4", "F5", "D5", "Bb4", "F4"]),
        ("A2", ["A3", "C#4", "E4", "A4", "E5", "C#5", "A4", "E4"]),
    ]
    melody = [
        (0.0, "A5", 1.5), (1.5, "G5", 0.5), (2.0, "F5", 2.0),
        (4.0, "F5", 1.5), (5.5, "E5", 0.5), (6.0, "D5", 2.0),
        (8.0, "D5", 1.5), (9.5, "E5", 0.5), (10.0, "F5", 1.0), (11.0, "G5", 1.0),
        (12.0, "E5", 3.5),
        (16.0, "A5", 1.5), (17.5, "Bb5", 0.5), (18.0, "A5", 1.0), (19.0, "F5", 1.0),
        (20.0, "G5", 1.5), (21.5, "E5", 0.5), (22.0, "C5", 2.0),
        (24.0, "D5", 1.5), (25.5, "F5", 0.5), (26.0, "E5", 1.0), (27.0, "D5", 1.0),
        (28.0, "C#5", 3.5),
    ]

    for b_idx, (bass, arp) in enumerate(prog):
        b_start = b_idx * 4.0 * beat
        # Deep cathedral organ fifth & bass piano
        add_event(mix, synth_organ(note_freq(bass), 3.8 * beat, 0.42), b_start, loop_len)
        add_event(mix, synth_organ(note_freq(arp[2]), 3.8 * beat, 0.25), b_start, loop_len)
        add_event(mix, synth_piano(note_freq(bass), 3.6 * beat, 0.65), b_start, loop_len)
        for i, nname in enumerate(arp):
            add_event(mix, synth_music_box(note_freq(nname), 0.7 * beat, 0.48), b_start + i * 0.5 * beat, loop_len)

    for b_pos, mnote, mdur in melody:
        add_event(mix, synth_piano(note_freq(mnote), mdur * beat, 0.62), b_pos * beat, loop_len)
        if b_pos in (0.0, 16.0, 24.0):
            add_event(mix, synth_glass_bell(note_freq(mnote), mdur * beat, 0.35), b_pos * beat, loop_len)

    save_wav(BGM_DIR / "bgm_title.wav", schroeder_reverb_loop(mix, wet=0.34, decay=0.76), target_rms_db=-15.0)


def build_bgm_daily_snow():
    # F major, 80 BPM, 8 bars = 24.0 s
    bpm = 80.0
    beat = 60.0 / bpm
    bars = 8
    loop_len = int(round(bars * 4 * beat * SR))
    mix = np.zeros((loop_len, 2), dtype=np.float64)

    chords = [
        ("F3", ["C4", "F4", "A4"]),
        ("C3", ["G3", "C4", "E4"]),
        ("D3", ["A3", "D4", "F4"]),
        ("Bb2", ["F3", "Bb3", "D4"]),
        ("G2", ["D3", "G3", "Bb3"]),
        ("C3", ["G3", "Bb3", "E4"]),
        ("F3", ["C4", "F4", "A4"]),
        ("C3", ["G3", "C4", "E4"]),
    ]
    mel = [
        (0.0, "A4", 1.0), (1.0, "C5", 1.0), (2.0, "F5", 1.5), (3.5, "E5", 0.5),
        (4.0, "C5", 2.0), (6.0, "G4", 1.5), (7.5, "A4", 0.5),
        (8.0, "A4", 1.0), (9.0, "D5", 1.0), (10.0, "F5", 1.5), (11.5, "E5", 0.5),
        (12.0, "D5", 2.5), (15.0, "C5", 1.0),
        (16.0, "Bb4", 1.0), (17.0, "D5", 1.0), (18.0, "G5", 1.5), (19.5, "F5", 0.5),
        (20.0, "E5", 2.0), (22.0, "C5", 1.0), (23.0, "G4", 1.0),
        (24.0, "A4", 1.5), (25.5, "Bb4", 0.5), (26.0, "C5", 2.0),
        (28.0, "G4", 2.0), (30.0, "A4", 2.0),
    ]
    for b, (bass, triad) in enumerate(chords):
        bs = b * 4.0 * beat
        add_event(mix, synth_strings(note_freq(triad[0]), 3.9 * beat, 0.24), bs, loop_len)
        add_event(mix, synth_strings(note_freq(triad[2]), 3.9 * beat, 0.22), bs, loop_len)
        pat = [bass, triad[0], triad[1], triad[2], triad[1], triad[0], triad[2], triad[1]]
        for i, nn in enumerate(pat):
            add_event(mix, synth_piano(note_freq(nn), 0.7 * beat, 0.42 if i > 0 else 0.56), bs + i * 0.5 * beat, loop_len)

    for pos, nn, dur in mel:
        add_event(mix, synth_piano(note_freq(nn), dur * beat, 0.66), pos * beat, loop_len)
        if pos % 8.0 == 0.0:
            add_event(mix, synth_glass_bell(note_freq(nn) * 2.0, 1.5 * beat, 0.20), pos * beat, loop_len)

    save_wav(BGM_DIR / "bgm_daily_snow.wav", schroeder_reverb_loop(mix, wet=0.26, decay=0.68), target_rms_db=-15.0)


def build_bgm_mystery_corridor():
    # C minor, 76 BPM, 8 bars = 25.263 s
    bpm = 76.0
    beat = 60.0 / bpm
    bars = 8
    loop_len = int(round(bars * 4 * beat * SR))
    mix = np.zeros((loop_len, 2), dtype=np.float64)

    bass_seq = ["C2", "C2", "Eb2", "G2", "Ab1", "Ab1", "G1", "B1"]
    bell_drops = [
        (0.5, "G5"), (2.5, "Eb5"), (4.0, "C6"), (6.5, "B5"),
        (8.5, "G5"), (10.0, "F5"), (12.5, "Eb5"), (14.0, "D5"),
        (16.5, "Ab5"), (18.5, "G5"), (20.0, "Eb5"), (22.5, "C5"),
        (24.5, "D5"), (26.5, "B4"), (28.0, "G5"), (30.5, "F#5"),
    ]
    for b, bnote in enumerate(bass_seq):
        bs = b * 4.0 * beat
        add_event(mix, synth_cello(note_freq(bnote), 3.7 * beat, 0.55), bs, loop_len)
        add_event(mix, synth_strings(note_freq(bnote) * 2.0, 3.8 * beat, 0.22), bs, loop_len)
        for sub in (0.0, 1.5, 2.0, 3.5):
            add_event(mix, synth_pizz(note_freq(bnote) * 2.0, 0.35, 0.52), bs + sub * beat, loop_len)

    for pos, bn in bell_drops:
        add_event(mix, synth_glass_bell(note_freq(bn), 1.8 * beat, 0.42), pos * beat, loop_len)

    save_wav(BGM_DIR / "bgm_mystery_corridor.wav", schroeder_reverb_loop(mix, wet=0.38, decay=0.78), target_rms_db=-15.2)


def build_bgm_investigation():
    # A minor, 96 BPM, 12 bars = 30.0 s
    bpm = 96.0
    beat = 60.0 / bpm
    bars = 12
    loop_len = int(round(bars * 4 * beat * SR))
    mix = np.zeros((loop_len, 2), dtype=np.float64)

    prog = ["A2", "F2", "D2", "E2", "A2", "G2", "F2", "E2", "D2", "C2", "B1", "E2"]
    chord_tones = {
        "A2": ["A3", "C4", "E4"], "F2": ["F3", "A3", "C4"], "D2": ["D3", "F3", "A3"],
        "E2": ["E3", "G#3", "B3"], "G2": ["G3", "B3", "D4"], "C2": ["C3", "E3", "G3"], "B1": ["B2", "D3", "F3"],
    }
    for b, root in enumerate(prog):
        bs = b * 4.0 * beat
        tri = chord_tones[root]
        # Clockwork 8th-note tick-tock
        for i in range(8):
            add_event(mix, synth_clock_tick(accent=(i % 2 == 0), vel=0.22 if i % 2 == 0 else 0.14), bs + i * 0.5 * beat, loop_len)
        # Pizzicato groove
        for sub, nn in [(0.0, root), (1.0, tri[1]), (1.5, root), (2.0, tri[2]), (3.0, tri[0])]:
            add_event(mix, synth_pizz(note_freq(nn), 0.35, 0.58), bs + sub * beat, loop_len)
        # Clear analytical piano melody fragments
        if b % 2 == 0:
            notes = [(0.0, tri[2], 0.8), (1.0, tri[1], 0.8), (2.0, tri[0], 1.2)]
        else:
            notes = [(0.0, tri[1], 0.8), (1.5, tri[2], 0.8), (2.5, tri[0], 1.2)]
        for off, nn, dur in notes:
            add_event(mix, synth_piano(note_freq(nn) * 2.0, dur * beat, 0.56), bs + off * beat, loop_len)

    save_wav(BGM_DIR / "bgm_investigation.wav", schroeder_reverb_loop(mix, wet=0.22, decay=0.62), target_rms_db=-14.8)


def build_bgm_trial_debate():
    # E minor, 116 BPM, 16 bars = 33.103 s
    bpm = 116.0
    beat = 60.0 / bpm
    bars = 16
    loop_len = int(round(bars * 4 * beat * SR))
    mix = np.zeros((loop_len, 2), dtype=np.float64)

    prog = [
        ("E2", ["E3", "G3", "B3"]), ("E2", ["E3", "G3", "B3"]),
        ("C2", ["C3", "E3", "G3"]), ("A2", ["A3", "C4", "E4"]),
        ("D2", ["D3", "F#3", "A3"]), ("G2", ["G3", "B3", "D4"]),
        ("F#2", ["F#3", "A3", "C4"]), ("B1", ["B2", "D#3", "F#3"]),
    ] * 2

    mel_bars = [
        (0.0, "E5", 1.5), (1.5, "F#5", 0.5), (2.0, "G5", 1.0), (3.0, "B4", 1.0),
        (4.0, "E5", 1.5), (5.5, "D#5", 0.5), (6.0, "E5", 2.0),
        (8.0, "G5", 1.5), (9.5, "F#5", 0.5), (10.0, "E5", 1.0), (11.0, "C5", 1.0),
        (12.0, "A4", 2.0), (14.0, "E5", 2.0),
        (16.0, "F#5", 1.5), (17.5, "E5", 0.5), (18.0, "D5", 2.0),
        (20.0, "G5", 1.5), (21.5, "F#5", 0.5), (22.0, "D5", 2.0),
        (24.0, "C5", 1.5), (25.5, "B4", 0.5), (26.0, "A4", 2.0),
        (28.0, "B4", 2.0), (30.0, "D#5", 2.0),
    ]

    for b, (bass, tri) in enumerate(prog):
        bs = b * 4.0 * beat
        # Gothic Baroque Organ bass & chords
        add_event(mix, synth_organ(note_freq(bass), 3.6 * beat, 0.52), bs, loop_len)
        add_event(mix, synth_organ(note_freq(tri[1]), 1.8 * beat, 0.35), bs, loop_len)
        add_event(mix, synth_organ(note_freq(tri[2]), 1.8 * beat, 0.35), bs + 2.0 * beat, loop_len)
        # Timpani accents
        add_event(mix, synth_timpani(note_freq(bass), 0.72), bs, loop_len)
        if b % 2 == 1:
            add_event(mix, synth_timpani(note_freq(bass), 0.45), bs + 2.5 * beat, loop_len)
        # Driving 16th/8th string ostinato
        for i in range(8):
            nn = tri[i % 3]
            add_event(mix, synth_strings(note_freq(nn), 0.35 * beat, 0.38, fast=True), bs + i * 0.5 * beat, loop_len)
            add_event(mix, synth_pizz(note_freq(nn) * 2.0, 0.25, 0.32), bs + (i * 0.5 + 0.25) * beat, loop_len)

    # Repeat melody twice over 16 bars
    for rep in (0.0, 32.0):
        for pos, nn, dur in mel_bars:
            add_event(mix, synth_piano(note_freq(nn), dur * beat, 0.65), (pos + rep) * beat, loop_len)
            if rep > 0:
                add_event(mix, synth_strings(note_freq(nn), dur * beat, 0.42, fast=True), (pos + rep) * beat, loop_len)

    save_wav(BGM_DIR / "bgm_trial_debate.wav", schroeder_reverb_loop(mix, wet=0.25, decay=0.65), target_rms_db=-14.2)


def build_bgm_synesthesia():
    # F# minor / crystalline harmonic pad, 64 BPM, 8 bars = 30.0 s
    bpm = 64.0
    beat = 60.0 / bpm
    bars = 8
    loop_len = int(round(bars * 4 * beat * SR))
    mix = np.zeros((loop_len, 2), dtype=np.float64)

    pads = [
        (["F#3", "C#4", "A4", "E5"], "F#5"),
        (["D3", "A3", "F#4", "E5"], "A5"),
        (["B2", "F#3", "D4", "A4"], "C#6"),
        (["C#3", "G#3", "E4", "B4"], "G#5"),
    ] * 2

    for b, (voicing, shimmer) in enumerate(pads):
        bs = b * 4.0 * beat
        for v in voicing:
            add_event(mix, synth_strings(note_freq(v), 3.9 * beat, 0.32), bs, loop_len)
        # Floating glass harmonics
        for k, sub in enumerate([0.0, 1.25, 2.5, 3.25]):
            f = note_freq(shimmer) * (1.0 if k % 2 == 0 else 0.75)
            add_event(mix, synth_glass_bell(f, 2.4 * beat, 0.34), bs + sub * beat, loop_len)

    save_wav(BGM_DIR / "bgm_synesthesia.wav", schroeder_reverb_loop(mix, wet=0.42, decay=0.80), target_rms_db=-15.5)


def build_bgm_tragedy_confession():
    # G minor, 66 BPM, 8 bars = 29.091 s
    bpm = 66.0
    beat = 60.0 / bpm
    bars = 8
    loop_len = int(round(bars * 4 * beat * SR))
    mix = np.zeros((loop_len, 2), dtype=np.float64)

    prog = [
        ("G2", ["G3", "Bb3", "D4", "F4"]),
        ("Eb2", ["Eb3", "G3", "Bb3", "D4"]),
        ("C2", ["C3", "Eb3", "G3", "Bb3"]),
        ("D2", ["D3", "F#3", "A3", "C4"]),
    ] * 2
    mel = [
        (0.0, "D5", 2.0), (2.0, "Bb4", 1.5), (3.5, "C5", 0.5),
        (4.0, "D5", 1.5), (5.5, "Eb5", 0.5), (6.0, "G4", 2.0),
        (8.0, "Bb4", 1.5), (9.5, "A4", 0.5), (10.0, "G4", 2.0),
        (12.0, "F#4", 3.5),
        (16.0, "G5", 2.0), (18.0, "F5", 1.0), (19.0, "D5", 1.0),
        (20.0, "Eb5", 2.0), (22.0, "Bb4", 2.0),
        (24.0, "C5", 1.5), (25.5, "D5", 0.5), (26.0, "Eb5", 1.5), (27.5, "C5", 0.5),
        (28.0, "D5", 3.5),
    ]
    for b, (bass, arp) in enumerate(prog):
        bs = b * 4.0 * beat
        add_event(mix, synth_piano(note_freq(bass), 3.8 * beat, 0.65), bs, loop_len)
        for i, nn in enumerate(arp):
            add_event(mix, synth_piano(note_freq(nn), 1.6 * beat, 0.45), bs + (i + 0.5) * 0.8 * beat, loop_len)
        # Swelling cello enters strongly in second half
        add_event(mix, synth_cello(note_freq(bass) * 2.0, 3.8 * beat, 0.35 if b < 4 else 0.68), bs, loop_len)
        if b >= 4:
            add_event(mix, synth_strings(note_freq(arp[2]), 3.8 * beat, 0.32), bs, loop_len)

    for pos, nn, dur in mel:
        add_event(mix, synth_piano(note_freq(nn), dur * beat, 0.72), pos * beat, loop_len)

    save_wav(BGM_DIR / "bgm_tragedy_confession.wav", schroeder_reverb_loop(mix, wet=0.30, decay=0.72), target_rms_db=-15.0)


def build_bgm_dawn_true():
    # D major hopeful radiant climax, 84 BPM, 12 bars = 34.286 s
    bpm = 84.0
    beat = 60.0 / bpm
    bars = 12
    loop_len = int(round(bars * 4 * beat * SR))
    mix = np.zeros((loop_len, 2), dtype=np.float64)

    prog = [
        ("D3", ["D4", "F#4", "A4"]),
        ("A2", ["E4", "A4", "C#5"]),
        ("B2", ["D4", "F#4", "B4"]),
        ("G2", ["D4", "G4", "B4"]),
        ("D3", ["D4", "F#4", "A4"]),
        ("E2", ["E4", "G4", "B4"]),
        ("A2", ["E4", "G4", "C#5"]),
        ("D3", ["F#4", "A4", "D5"]),
        ("G2", ["D4", "G4", "B4"]),
        ("A2", ["E4", "A4", "C#5"]),
        ("A2", ["D4", "G4", "A4"]),
        ("D3", ["D4", "F#4", "A4"]),
    ]
    mel = [
        (0.0, "F#5", 1.5), (1.5, "G5", 0.5), (2.0, "A5", 2.0),
        (4.0, "E5", 1.5), (5.5, "F#5", 0.5), (6.0, "A5", 2.0),
        (8.0, "D5", 1.5), (9.5, "E5", 0.5), (10.0, "F#5", 2.0),
        (12.0, "G5", 2.0), (14.0, "B5", 2.0),
        (16.0, "A5", 2.0), (18.0, "F#5", 2.0),
        (20.0, "G5", 1.5), (21.5, "F#5", 0.5), (22.0, "E5", 2.0),
        (24.0, "E5", 2.0), (26.0, "A5", 2.0),
        (28.0, "F#5", 3.5),
        (32.0, "B5", 1.5), (33.5, "A5", 0.5), (34.0, "G5", 2.0),
        (36.0, "A5", 1.5), (37.5, "G5", 0.5), (38.0, "E5", 2.0),
        (40.0, "D5", 2.0), (42.0, "E5", 2.0),
        (44.0, "F#5", 3.5),
    ]
    for b, (bass, tri) in enumerate(prog):
        bs = b * 4.0 * beat
        add_event(mix, synth_cello(note_freq(bass), 3.9 * beat, 0.50), bs, loop_len)
        for tn in tri:
            add_event(mix, synth_strings(note_freq(tn), 3.9 * beat, 0.34), bs, loop_len)
        arp = [bass, tri[0], tri[1], tri[2], tri[1], tri[0], tri[2], tri[1]]
        for i, nn in enumerate(arp):
            add_event(mix, synth_piano(note_freq(nn), 0.9 * beat, 0.52), bs + i * 0.5 * beat, loop_len)

    for pos, nn, dur in mel:
        add_event(mix, synth_piano(note_freq(nn), dur * beat, 0.68), pos * beat, loop_len)
        add_event(mix, synth_glass_bell(note_freq(nn), dur * beat, 0.34), pos * beat, loop_len)

    save_wav(BGM_DIR / "bgm_dawn_true.wav", schroeder_reverb_loop(mix, wet=0.32, decay=0.74), target_rms_db=-14.5)


# --- 18 Procedural SFX ---

def build_all_sfx():
    rng = np.random.default_rng(20261206)

    # 1-5: sfx_bell_1..5 (C5, D5, E5, G5, A5)
    for idx, note in enumerate(["C5", "D5", "E5", "G5", "A5"], start=1):
        dry = synth_glass_bell(note_freq(note), 1.4, vel=0.85)
        wet = schroeder_reverb_oneshot(dry, wet=0.35, decay=0.70)
        save_wav(SFX_DIR / f"sfx_bell_{idx}.wav", wet, target_rms_db=-14.0, is_oneshot=True)

    # 6: sfx_clock_13.wav (deep cracked cathedral bell)
    n = int(4.5 * SR)
    t = np.arange(n) / SR
    att = np.minimum(1.0, t / 0.008)
    # Ominous D2 fundamental + slightly cracked minor-third & tritone upper partials
    f0 = note_freq("D2")
    partials = [(1.0, 1.0, 0.65), (1.5, 0.55, 0.9), (2.015, 0.65, 1.1), (2.38, 0.42, 1.5), (3.02, 0.35, 1.8), (4.24, 0.25, 2.5)]
    sig = np.zeros(n, dtype=np.float64)
    for r, a, d in partials:
        sig += a * np.exp(-t * d) * np.sin(2.0 * math.pi * f0 * r * t)
    # Slow ominous beat modulation (cracked bell wobble)
    wobble = 1.0 + 0.14 * np.sin(2.0 * math.pi * 2.1 * t)
    impact = np.exp(-t * 45.0) * rng.normal(0, 0.35, n)
    impact = lowpass(impact, 900.0)
    mono = (sig * wobble * 0.6 + impact) * att
    dry = np.stack([mono, mono * 0.98], axis=1)
    save_wav(SFX_DIR / "sfx_clock_13.wav", schroeder_reverb_oneshot(dry, wet=0.38, decay=0.76), target_rms_db=-12.5, is_oneshot=True)

    # 7: sfx_objection.wav (silver tuning-fork clang + sub bass hit)
    n = int(1.3 * SR)
    t = np.arange(n) / SR
    sub = np.exp(-t * 7.5) * np.sin(2.0 * math.pi * (110.0 * np.exp(-t * 14.0) + 46.0) * t)
    fork = (
        np.exp(-t * 2.8) * np.sin(2.0 * math.pi * 880.0 * t)
        + 0.55 * np.exp(-t * 4.5) * np.sin(2.0 * math.pi * 1318.5 * t)
        + 0.40 * np.exp(-t * 9.0) * np.sin(2.0 * math.pi * 2637.0 * t)
    )
    burst = np.exp(-t * 60.0) * rng.normal(0, 0.35, n)
    st = pan_stereo(sub * 0.85 + fork * 0.55 + burst, 0.0)
    save_wav(SFX_DIR / "sfx_objection.wav", schroeder_reverb_oneshot(st, wet=0.25, decay=0.60), target_rms_db=-11.5, is_oneshot=True)

    # 8: sfx_glass_shatter.wav (crisp multi-shard glass breakage)
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    noise = bandpass(rng.normal(0, 1.0, n), 1800.0, 9500.0, order=2)
    burst_env = np.exp(-t * 32.0) + 0.45 * np.exp(-np.maximum(0, t - 0.05) * 20.0)
    shards_l = np.zeros(n)
    shards_r = np.zeros(n)
    for k in range(18):
        t0 = float(rng.uniform(0.0, 0.48))
        idx0 = int(t0 * SR)
        f = float(rng.uniform(2200.0, 7400.0))
        tt = np.arange(n - idx0) / SR
        ping = np.exp(-tt * rng.uniform(12.0, 26.0)) * np.sin(2.0 * math.pi * f * tt) * 0.24
        if k % 2 == 0:
            shards_l[idx0:] += ping
            shards_r[idx0:] += ping * 0.4
        else:
            shards_r[idx0:] += ping
            shards_l[idx0:] += ping * 0.4
    st = np.stack([noise * burst_env * 0.55 + shards_l, noise * burst_env * 0.55 + shards_r], axis=1)
    save_wav(SFX_DIR / "sfx_glass_shatter.wav", schroeder_reverb_oneshot(st, wet=0.28, decay=0.58), target_rms_db=-13.0, is_oneshot=True)

    # 9: sfx_prism_activate.wav (crystalline harmonic sweep)
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    env = np.sin(math.pi * np.clip(t / 1.55, 0.0, 1.0)) ** 1.2
    sweep_f = 330.0 * (2.0 ** (t * 1.4))
    phase = np.cumsum(2.0 * math.pi * sweep_f / SR)
    shimmer = np.sin(phase) * 0.4 + 0.3 * np.sin(phase * 1.5)
    chord = (
        synth_glass_bell(note_freq("F#5"), 1.0, 0.45)[:n]
        + synth_glass_bell(note_freq("C#6"), 1.0, 0.35)[:n]
    )
    st = pan_stereo(shimmer * env * 0.4, 0.0) + chord
    save_wav(SFX_DIR / "sfx_prism_activate.wav", schroeder_reverb_oneshot(st, wet=0.40, decay=0.72), target_rms_db=-14.0, is_oneshot=True)

    # 10: sfx_evidence_get.wav (noble triad bell flourish)
    n = int(1.6 * SR)
    mix = np.zeros((n, 2))
    for i, nn in enumerate(["D5", "F#5", "A5", "D6"]):
        s = synth_glass_bell(note_freq(nn), 0.9, 0.65)
        idx = int(i * 0.08 * SR)
        mlen = min(len(s), n - idx)
        mix[idx:idx + mlen] += s[:mlen]
    save_wav(SFX_DIR / "sfx_evidence_get.wav", schroeder_reverb_oneshot(mix, wet=0.35, decay=0.68), target_rms_db=-13.5, is_oneshot=True)

    # 11: sfx_page_turn.wav (crisp parchment turn)
    n = int(0.42 * SR)
    t = np.arange(n) / SR
    env = np.sin(math.pi * np.clip(t / 0.36, 0.0, 1.0)) ** 1.6 * np.exp(-t * 4.2)
    rustle = bandpass(rng.normal(0, 1.0, n), 1100.0, 4600.0, order=2) * env
    save_wav(SFX_DIR / "sfx_page_turn.wav", pan_stereo(rustle, 0.12), target_rms_db=-17.0, is_oneshot=True)

    # 12: sfx_heartbeat.wav (lub-dub low double pulse)
    n = int(1.15 * SR)
    t = np.arange(n) / SR
    def thump(t0, f_base, amp):
        dt = np.maximum(0.0, t - t0)
        mask = (t >= t0).astype(float)
        f = f_base + 32.0 * np.exp(-dt * 42.0)
        return mask * amp * np.exp(-dt * 15.0) * np.sin(2.0 * math.pi * f * dt)
    hb = lowpass(thump(0.04, 48.0, 1.0) + thump(0.28, 42.0, 0.72), 210.0, order=2)
    save_wav(SFX_DIR / "sfx_heartbeat.wav", pan_stereo(hb, 0.0), target_rms_db=-13.0, is_oneshot=True)

    # 13: sfx_gavel.wav (mahogany desk tap + crisp metallic fork edge)
    n = int(0.75 * SR)
    t = np.arange(n) / SR
    wood = np.exp(-t * 24.0) * np.sin(2.0 * math.pi * (165.0 + 180.0 * np.exp(-t * 80.0)) * t)
    click = np.exp(-t * 140.0) * rng.normal(0, 0.4, n)
    ring = 0.25 * np.exp(-t * 6.5) * np.sin(2.0 * math.pi * 1174.6 * t)
    st = pan_stereo(wood * 0.8 + click * 0.5 + ring, 0.0)
    save_wav(SFX_DIR / "sfx_gavel.wav", schroeder_reverb_oneshot(st, wet=0.22, decay=0.55), target_rms_db=-12.5, is_oneshot=True)

    # 14: sfx_ui_hover.wav (feather-light glass tick)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    s = np.minimum(1.0, t / 0.002) * np.exp(-t * 58.0) * np.sin(2.0 * math.pi * 1760.0 * t)
    save_wav(SFX_DIR / "sfx_ui_hover.wav", pan_stereo(s, 0.0), target_rms_db=-22.0, peak_limit=0.25, is_oneshot=True)

    # 15: sfx_ui_click.wav (crisp delicate glass/gold tap)
    n = int(0.14 * SR)
    t = np.arange(n) / SR
    s = np.minimum(1.0, t / 0.002) * (
        0.7 * np.exp(-t * 48.0) * np.sin(2.0 * math.pi * 1318.5 * t)
        + 0.35 * np.exp(-t * 75.0) * np.sin(2.0 * math.pi * 2637.0 * t)
    )
    save_wav(SFX_DIR / "sfx_ui_click.wav", pan_stereo(s, 0.0), target_rms_db=-18.0, peak_limit=0.45, is_oneshot=True)

    # 16: sfx_bell_correct.wav (triumphant ascending C5-E5-G5-C6 chime)
    n = int(2.3 * SR)
    mix = np.zeros((n, 2))
    for i, nn in enumerate(["C5", "E5", "G5", "C6"]):
        s = synth_glass_bell(note_freq(nn), 1.4, 0.72)
        idx = int(i * 0.12 * SR)
        mlen = min(len(s), n - idx)
        mix[idx:idx + mlen] += s[:mlen]
    save_wav(SFX_DIR / "sfx_bell_correct.wav", schroeder_reverb_oneshot(mix, wet=0.38, decay=0.72), target_rms_db=-13.5, is_oneshot=True)

    # 17: sfx_bell_wrong.wav (gentle dissonant glass clink)
    n = int(1.0 * SR)
    s1 = synth_glass_bell(note_freq("F#4"), 0.5, 0.65)[:n]
    s2 = synth_glass_bell(note_freq("G4"), 0.5, 0.65)[:n]
    mix = (s1 + s2) * 0.6
    save_wav(SFX_DIR / "sfx_bell_wrong.wav", schroeder_reverb_oneshot(mix, wet=0.24, decay=0.55), target_rms_db=-15.0, is_oneshot=True)

    # 18: sfx_snow_wind.wav (6.0s seamless winter breeze)
    n = int(6.0 * SR)
    t = np.arange(n) / SR
    # Generate wrapped pink-ish noise
    raw_l = rng.normal(0, 1.0, n * 2)
    raw_r = rng.normal(0, 1.0, n * 2)
    w_l = bandpass(raw_l, 160.0, 950.0, order=2)[n:]
    w_r = bandpass(raw_r, 180.0, 1050.0, order=2)[n:]
    swell = 0.55 + 0.45 * np.sin(2.0 * math.pi * t / 3.0)
    st = np.stack([w_l * swell, w_r * (1.15 - swell * 0.3)], axis=1)
    # 50ms crossfade at seam for seamless loop if played as ambient
    fade = int(0.05 * SR)
    ramp = np.linspace(0.0, 1.0, fade)[:, None]
    st[:fade] = st[:fade] * ramp + st[-fade:] * (1.0 - ramp)
    save_wav(SFX_DIR / "sfx_snow_wind.wav", st, target_rms_db=-19.0)

    # 19 (bonus): sfx_fire_crackle.wav (archive library fire & popping embers)
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    roar = lowpass(rng.normal(0, 1.0, n), 380.0, order=2) * 0.55
    crack = np.zeros(n)
    for _ in range(34):
        idx0 = int(rng.integers(0, n - int(0.06 * SR)))
        lt = np.arange(int(0.04 * SR)) / SR
        pop = np.exp(-lt * rng.uniform(90.0, 220.0)) * rng.normal(0, 0.8, len(lt))
        crack[idx0:idx0 + len(lt)] += bandpass(pop, 1200.0, 6200.0, order=2)
    st_fire = np.stack([roar + crack * 0.8, roar * 0.9 + np.roll(crack, 190) * 0.8], axis=1)
    save_wav(SFX_DIR / "sfx_fire_crackle.wav", st_fire, target_rms_db=-16.0, is_oneshot=True)

    # 20 (bonus): sfx_cello_snap.wav (dramatic snapped A-string whip + cello body thud)
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    f_whip = 440.0 + 980.0 * np.exp(-t * 24.0)
    phase = np.cumsum(2.0 * math.pi * f_whip / SR)
    twang = np.exp(-t * 14.0) * (np.sin(phase) + 0.6 * np.sin(phase * 2.1))
    snap = np.exp(-t * 110.0) * bandpass(rng.normal(0, 1.0, n), 1500.0, 8000.0)
    wood = np.exp(-t * 22.0) * np.sin(2.0 * math.pi * 140.0 * t) * 0.6
    st_snap = pan_stereo(twang * 0.75 + snap * 0.85 + wood, 0.0)
    save_wav(SFX_DIR / "sfx_cello_snap.wav", schroeder_reverb_oneshot(st_snap, wet=0.28, decay=0.60), target_rms_db=-12.5, is_oneshot=True)

    # 21 (bonus): sfx_cylinder_play.wav (brass clockwork wind-up + warm phonograph crackle)
    n = int(1.8 * SR)
    t = np.arange(n) / SR
    clicks = np.zeros(n)
    for k in range(7):
        idx0 = int((0.06 + k * 0.085) * SR)
        tt = np.arange(int(0.03 * SR)) / SR
        clicks[idx0:idx0 + len(tt)] += np.exp(-tt * 140.0) * np.sin(2.0 * math.pi * (1400.0 + k * 90.0) * tt)
    hiss = bandpass(rng.normal(0, 0.14, n), 900.0, 4200.0, order=2) * np.clip((t - 0.55) / 0.25, 0.0, 1.0)
    hum = np.sin(2.0 * math.pi * 110.0 * t) * 0.08 * np.clip((t - 0.55) / 0.25, 0.0, 1.0)
    st_cyl = pan_stereo(clicks * 0.6 + hiss + hum, 0.0)
    save_wav(SFX_DIR / "sfx_cylinder_play.wav", st_cyl, target_rms_db=-17.0, is_oneshot=True)


def main():
    import sys
    if "--sfx-only" not in sys.argv:
        print("=== Synthesizing 8 Seamless Loopable BGMs ===")
        build_bgm_title()
        build_bgm_daily_snow()
        build_bgm_mystery_corridor()
        build_bgm_investigation()
        build_bgm_trial_debate()
        build_bgm_synesthesia()
        build_bgm_tragedy_confession()
        build_bgm_dawn_true()
    print("=== Synthesizing 18 Gothic & Musical SFX ===")
    build_all_sfx()
    print("All audio assets generated successfully!")


if __name__ == "__main__":
    main()
