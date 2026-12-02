#!/usr/bin/env python3
"""The demo's soundtrack: an original 30-second, 128 BPM electronic dance track.

Everything is synthesised here with NumPy (kick, clap, hats, bass, supersaw chords,
arpeggio, risers and impacts). No samples, loops or third-party audio are used, so
the track is covered by this repository's MIT licence like the rest of the code.

At 128 BPM one bar is 1.875 s and 16 bars are exactly 30 s. The arrangement follows
the scene's cuts, which sit on the same grid:

    bar 0-2   intro, filter opening      the prompt, README and facts.json   0.000 s
    bar 3     impact, groove             render sweep, the gate              5.625 s
    bar 6     build: snare roll, riser                                       11.250 s
    bar 7     drop                       the 43 largest chains               13.125 s
    bar 9     crash                      all chains tracked                  16.875 s
    bar 11    crash                      posts on X                          20.625 s
    bar 12.5  lead out                   source check                        23.438 s
    bar 14    final drop                 end card                            26.250 s
    bar 15    last chord, fade

    python3 examples/post-quantum-tracker/music.py --out audio.wav
"""

from __future__ import annotations

import argparse
import wave
from pathlib import Path

import numpy as np

SR = 48000
BPM = 128
BEAT = 60 / BPM
BAR = 4 * BEAT
BARS = 16
DUR = BARS * BAR
N = int(round(DUR * SR))
RNG = np.random.default_rng(128)

# A minor, i-VI-III-VII (Am F C G), one chord per bar
CHORDS = [[57, 60, 64, 69], [57, 60, 65, 69], [55, 60, 64, 67], [55, 59, 62, 67]]
ROOTS = [33, 29, 36, 31]


def hz(m):
    return 440.0 * 2 ** ((np.asarray(m, dtype=float) - 69) / 12)


def at(sec):
    return int(round(sec * SR))


def place(buf, sig, sec, gain=1.0):
    i = at(sec)
    if i >= buf.shape[-1]:
        return
    j = min(buf.shape[-1], i + sig.shape[-1])
    buf[..., i:j] += gain * sig[..., : j - i]


def edges(sig, ms=5.0):
    """Short fade in and out so cut notes don't click."""
    k = min(at(ms / 1000), sig.shape[-1] // 2)
    ramp = np.sin(np.linspace(0, np.pi / 2, k)) ** 2
    sig = sig.copy()
    sig[..., :k] *= ramp
    sig[..., sig.shape[-1] - k:] *= ramp[::-1]
    return sig


def noise(n):
    return RNG.uniform(-1, 1, n)


def spectral(sig, gain_of_freq):
    """Filter by multiplying the spectrum (zero-phase, static)."""
    spec = np.fft.rfft(sig, axis=-1)
    f = np.fft.rfftfreq(sig.shape[-1], 1 / SR)
    return np.fft.irfft(spec * gain_of_freq(f), n=sig.shape[-1], axis=-1)


def lp(fc, order=4):
    return lambda f: 1 / np.sqrt(1 + (f / fc) ** (2 * order))


def hp(fc, order=4):
    return lambda f: 1 / np.sqrt(1 + (fc / np.maximum(f, 1e-3)) ** (2 * order))


def bp(lo, hi):
    return lambda f: hp(lo, 2)(f) * lp(hi, 2)(f)


def sweep_lp(sig, fc_at, frame=2048, hop=512):
    """Time-varying low-pass: overlap-add STFT, cutoff fc_at(seconds) per frame."""
    sig = np.atleast_2d(sig)
    n = sig.shape[-1]
    win = np.hanning(frame)
    out = np.zeros_like(sig)
    norm = np.zeros(n)
    f = np.fft.rfftfreq(frame, 1 / SR)
    pad = np.concatenate([sig, np.zeros((sig.shape[0], frame))], axis=-1)
    for s in range(0, n, hop):
        seg = pad[:, s : s + frame] * win
        g = lp(max(60.0, fc_at((s + frame / 2) / SR)), 3)(f)
        y = np.fft.irfft(np.fft.rfft(seg, axis=-1) * g, n=frame, axis=-1) * win
        e = min(n, s + frame)
        out[:, s:e] += y[:, : e - s]
        norm[s:e] += win[: e - s] ** 2
    return out / np.maximum(norm, 1e-6)


def saw(freq, n, phase0=0.0):
    """Band-limited sawtooth (PolyBLEP)."""
    dt = freq / SR
    ph = (phase0 + dt * np.arange(n)) % 1.0
    y = 2 * ph - 1
    lo = ph < dt
    t1 = ph[lo] / dt
    y[lo] -= t1 + t1 - t1 * t1 - 1
    hi = ph > 1 - dt
    t2 = (ph[hi] - 1) / dt
    y[hi] -= t2 * t2 + t2 + t2 + 1
    return y


def reverb(sig, seconds=1.4, decay=4.5, seed=7):
    """Stereo reverb from decorrelated exponentially decaying noise."""
    r = np.random.default_rng(seed)
    n = at(seconds)
    tt = np.arange(n) / SR
    irs = [r.standard_normal(n) * np.exp(-tt * decay) for _ in range(2)]
    irs = [spectral(ir, bp(250, 7000)) for ir in irs]
    irs = [ir / np.sqrt(np.sum(ir**2)) for ir in irs]
    mono = sig.mean(axis=0) if sig.ndim == 2 else sig
    m = mono.shape[-1] + n
    size = 1 << int(np.ceil(np.log2(m)))
    spec = np.fft.rfft(mono, size)
    return np.stack([np.fft.irfft(spec * np.fft.rfft(ir, size), size)[: mono.shape[-1]] for ir in irs])


# ---------- one-shot instruments ----------

def kick():
    n = at(0.42)
    tt = np.arange(n) / SR
    f = 50 + 150 * np.exp(-tt * 30)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 10.0)
    click = spectral(noise(n), bp(1800, 6000)) * np.exp(-tt * 300) * 0.9
    return np.tanh(2.2 * body) * 0.8 + click


def clap():
    n = at(0.32)
    tt = np.arange(n) / SR
    env = np.exp(-tt * 24)
    for d in (0.0, 0.009, 0.019):
        k = tt >= d
        env[k] += 1.4 * np.exp(-(tt[k] - d) * 230)
    return spectral(noise(n), bp(1000, 4200)) * env * 0.55


def snare():
    n = at(0.2)
    tt = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 40)
    return (spectral(noise(n), bp(1500, 9000)) * np.exp(-tt * 28) + 0.5 * tone) * 0.5


def hat(open_=False):
    n = at(0.32 if open_ else 0.06)
    tt = np.arange(n) / SR
    return spectral(noise(n), hp(7500)) * np.exp(-tt * (13 if open_ else 95)) * (0.33 if open_ else 0.28)


def crash():
    n = at(2.2)
    tt = np.arange(n) / SR
    return np.stack([spectral(noise(n), hp(4200)) * np.exp(-tt * 2.1) * 0.32 for _ in range(2)])


def impact():
    n = at(1.6)
    tt = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(32 + 60 * np.exp(-tt * 6)) / SR) * np.exp(-tt * 2.6)
    return np.tanh(1.5 * boom) * 0.85 + spectral(noise(n), lp(900)) * np.exp(-tt * 5) * 0.4


def riser(seconds):
    n = at(seconds)
    tt = np.arange(n) / SR
    u = tt / seconds
    sweep = sweep_lp(noise(n), lambda s: 400 * (9000 / 400) ** min(1, s / seconds))[0]
    f = 180 * 2 ** (3 * u)
    pitch = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    return (sweep * 0.6 + pitch) * u**2.2


# ---------- tonal parts ----------

def supersaw(notes, n, cents=(-24, -14, -6, 0, 7, 15, 25), phase_seed=0):
    r = np.random.default_rng(phase_seed)
    out = np.zeros((2, n))
    for m in notes:
        for k, c in enumerate(cents):
            f = float(hz(m)) * 2 ** (c / 1200)
            v = saw(f, n, r.random())
            pan = 0.5 + 0.42 * (k - 3) / 3
            out[0] += v * np.cos(pan * np.pi / 2)
            out[1] += v * np.sin(pan * np.pi / 2)
    return out / (len(notes) * len(cents) ** 0.5)


def bass_note(midi, n):
    tt = np.arange(n) / SR
    f = float(hz(midi))
    env = np.minimum(1, tt / 0.004) * np.exp(-tt * 9)
    s = saw(f, n) * 0.6 + saw(f * 1.004, n) * 0.4
    s = spectral(s, lp(1900))
    sub = np.sin(2 * np.pi * f * tt)
    return edges(np.tanh(1.8 * (0.8 * s + 0.4 * sub)) * env, 3)


def pluck(midi, n):
    tt = np.arange(n) / SR
    f = float(hz(midi))
    s = saw(f, n) + 0.5 * saw(f * 2.003, n)
    return edges(spectral(s, lp(3200)) * np.exp(-tt * 14), 3)


def true_peak(sig, factor=4):
    """Peak of the signal upsampled 4x, which catches the overshoot between samples."""
    n = sig.shape[-1]
    spec = np.fft.rfft(sig, axis=-1)
    up = np.zeros(sig.shape[:-1] + (n * factor // 2 + 1,), dtype=complex)
    up[..., : spec.shape[-1]] = spec
    return float(np.max(np.abs(np.fft.irfft(up, n=n * factor, axis=-1)))) * factor


def pump(depth, release=0.21):
    """Sidechain gain: ducks on every beat and recovers over `release` seconds."""
    tt = np.arange(N) / SR
    x = np.minimum(1, (tt % BEAT) / release)
    return 1 - depth * (1 - x) ** 2


def build(out: Path):
    drums = np.zeros((2, N))
    music = np.zeros((2, N))
    fx = np.zeros((2, N))
    tt = np.arange(N) / SR
    bar_of = lambda s: int(s // BAR)

    K, CL, SN, HC, HO = kick(), clap(), snare(), hat(), hat(True)
    for b in range(BARS):
        b0 = b * BAR
        for q in range(4):
            beat = b0 + q * BEAT
            # kick: four on the floor, muffled in the intro, gone in the last beat of each build
            if b <= 13 or (b == 14) or (b == 15 and q == 0):
                if (b == 6 and q == 3) or (b == 13 and q >= 2):
                    pass
                else:
                    k = K if b >= 3 else spectral(K, lp(260 + 260 * b))
                    place(drums, np.stack([k, k]), beat, 1.0 if b >= 3 else 0.8)
            if b >= 3 and b not in (6, 15) and q in (1, 3) and not (b == 13 and q == 3):
                place(drums, np.stack([CL, CL]), beat, 1.5)
            # hats: 8ths in the intro, 16ths after; open hat on every off-beat from the groove on
            steps = 2 if b < 1 else 4
            if b < 15:
                for s in range(steps):
                    pos = beat + s * BEAT / steps
                    g = 0.55 if b < 3 else (1.0 if s % 2 else 0.6)
                    pan = 0.42 if s % 2 else 0.58
                    place(drums, np.stack([HC * (1 - pan) * 2, HC * pan * 2]), pos, g)
                if b >= 3 and b not in (6,):
                    place(drums, np.stack([HO * 0.9, HO * 1.1]), beat + BEAT / 2, 1.0)
    # snare rolls into the drops
    for start, beats, gain in ((BAR * 2 + 2 * BEAT, 2, 0.8), (BAR * 6, 4, 1.0), (BAR * 13 + 2 * BEAT, 2, 0.9)):
        span = beats * BEAT
        pos = 0.0
        while pos < span - 1e-6:
            u = pos / span
            step = BEAT / (2 if u < 0.5 else 4 if u < 0.75 else 8)
            place(drums, np.stack([SN, SN]), start + pos, gain * (0.35 + 0.65 * u))
            pos += step
    # impacts and crashes
    for b in (3, 7, 14):
        place(fx, np.stack([impact()] * 2), b * BAR, 0.9)
        place(fx, crash(), b * BAR, 1.0)
    for b in (9, 11):
        place(fx, crash(), b * BAR, 0.8)
    # risers
    place(fx, np.stack([riser(BAR)] * 2), BAR * 2, 0.7)
    place(fx, np.stack([riser(BAR)] * 2), BAR * 6, 1.0)
    place(fx, np.stack([riser(BAR / 2)] * 2), BAR * 13.5, 0.8)

    # chords
    pad = np.zeros((2, N))
    for b in range(BARS):
        n = at(BAR) + at(0.02)
        chord = CHORDS[b % 4]
        notes = chord + [chord[-1] + 12] if b >= 7 else chord
        seg = supersaw(notes, n, phase_seed=b)
        if 3 <= b <= 5:  # off-beat stabs in the groove
            gate = np.zeros(n)
            for q in range(4):
                i, j = at(q * BEAT + BEAT / 2), at(q * BEAT + BEAT / 2 + 0.2)
                gate[i:j] = edges(np.exp(-np.arange(j - i) / SR * 9), 3)
            seg = seg * gate
        if b == 15:
            seg = supersaw(CHORDS[0] + [81], at(3.0), phase_seed=99) * np.exp(-np.arange(at(3.0)) / SR * 1.2)
        place(pad, edges(seg, 8), b * BAR)
    cutoff = lambda s: (900 * (5000 / 900) ** min(1, s / (3 * BAR)) if s < 3 * BAR else
                        4500 if s < 6 * BAR else
                        1500 * (11000 / 1500) ** min(1, (s - 6 * BAR) / BAR) if s < 7 * BAR else 11000)
    pad = sweep_lp(pad, cutoff)
    level = np.where(tt < 3 * BAR, 0.8, np.where(tt < 7 * BAR, 1.1, 1.0))
    duck = np.where(tt < 3 * BAR, pump(0.35), np.where((tt >= 6 * BAR) & (tt < 7 * BAR), 1.0, pump(0.78)))
    duck = np.where(tt >= 15 * BAR, 1.0, duck)
    pad = pad * level * duck
    music += 1.05 * pad + 0.25 * reverb(pad * 0.5, 1.6, 3.6)

    # bass: off-beat 8ths in the groove, rolling 16ths in the drops
    bass = np.zeros(N)
    for b in range(3, 15):
        if b == 6:
            continue
        root = ROOTS[b % 4] + 12
        drop = b >= 7
        steps = 16 if drop else 4
        for s in range(steps):
            if drop and s % 4 == 0:
                continue  # leave the kick alone
            pos = b * BAR + (s * BAR / 16 if drop else s * BEAT + BEAT / 2)
            n = at(BAR / 16 * 0.9 if drop else BEAT / 2 * 0.9)
            m = root + (12 if drop and s % 4 == 2 else 0)
            place(bass, bass_note(m, n), pos, 0.85)
    music += np.stack([bass, bass]) * 0.62

    # lead arpeggio in the drops, with a dotted-eighth echo
    arp = np.zeros(N)
    pattern = [0, 1, 2, 3, 2, 1, 2, 3]
    for b in list(range(7, 13)) + [14]:
        chord = CHORDS[b % 4]
        for s in range(16):
            pos = b * BAR + s * BAR / 16
            if b == 12 and pos >= 12.5 * BAR:
                break
            m = chord[pattern[s % 8]] + 12
            place(arp, pluck(m, at(0.2)), pos, 0.5 if s % 4 else 0.7)
    echo = np.zeros((2, N))
    d = at(BEAT * 0.75)
    echo[0, d:] += arp[:-d] * 0.38
    echo[1, 2 * d:] += arp[: -2 * d] * 0.22
    music += (np.stack([arp, arp]) + echo) * 0.62 * pump(0.5)

    # mix and master
    mix = drums * 0.95 + music + fx * 0.85
    tilt = lambda f: hp(28, 2)(f) * (0.72 + 0.28 * hp(110, 2)(f)) * (1 + 0.45 * hp(2500, 2)(f) * lp(11000, 2)(f))
    mix = spectral(mix, tilt)
    fade = np.minimum(1, tt / 0.03) * np.minimum(1, (DUR - tt) / 0.8)
    mix = mix * fade
    mix = np.tanh(1.5 * mix / np.max(np.abs(mix))) / np.tanh(1.5)
    mix = spectral(mix, lp(16000, 6))
    mix = mix / true_peak(mix) * 10 ** (-2.5 / 20)  # true peak at -2.5 dBTP, so AAC encoding doesn't clip
    pcm = (np.clip(mix, -1, 1) * 32767).astype("<i2").T.copy()
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    rms = 20 * np.log10(np.sqrt(np.mean(mix**2)))
    print(f"{out.resolve()}  {DUR:.3f} s  {BPM} BPM  stereo {SR} Hz  RMS {rms:.1f} dBFS  true peak -2.5 dBTP")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", type=Path, required=True)
    build(p.parse_args().out)


if __name__ == "__main__":
    main()
