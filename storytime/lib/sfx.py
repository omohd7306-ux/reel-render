"""sfx.py: soft cartoon sounds made in code, and a mixer. Every sound is a mono array at 48 kHz.
    import sfx
    sfx.mix("clip/mix.wav", seconds=6, voice=[(0.2, "clip/line1.wav")], fx=[(1.7, sfx.pop(.5)), (2.4, sfx.thud(.6))], bed=sfx.air(6))
"""
import json
import re
import subprocess
from pathlib import Path
import numpy as np

SR, RNG = 48000, np.random.default_rng(4)


def time(d): return np.arange(int(d * SR)) / SR
def env(t, attack, decay): return np.clip(t / attack, 0, 1) * np.exp(-np.maximum(t - attack, 0) / decay)


def band(x, lo, hi):
    """Gentle band-pass."""
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 6) / np.sqrt(1 + (f / hi) ** 6), len(x))


def noise(d, lo, hi):
    n = int(d * SR)
    x = band(RNG.standard_normal(n + 512), lo, hi)[256:256 + n]
    return x / (np.abs(x).max() + 1e-9)


def sweep(d, f0, f1, p=1.0):
    return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * (time(d) / d) ** p) / SR)


def step(v=1.0):
    t = time(.16)
    return v * (.6 * noise(.16, 90, 900) * env(t, .002, .022) + .5 * sweep(.16, 130, 70) * env(t, .002, .03))


def thud(v=1.0, d=.5):
    t = time(d)
    return v * (.55 * sweep(d, 140, 48, .4) * env(t, .002, .075) + .85 * noise(d, 45, 260) * env(t, .002, .07) + .5 * noise(d, 90, 1100) * env(t, .001, .028))


def bonk(v=1.0):
    t = time(.28)
    return v * (.7 * sweep(.28, 230, 120, .5) * env(t, .002, .05) + .3 * noise(.28, 100, 1200) * env(t, .001, .02))


def whoosh(v=1.0, d=.3):
    k = time(d) / d
    return v * (noise(d, 250, 900) * (1 - k) + noise(d, 900, 3000) * k) * np.sin(np.pi * k ** 1.6) ** 2 * .8


def pop(v=1.0):
    return v * sweep(.09, 340, 760) * env(time(.09), .004, .02)


def pluck(hz, v=1.0, d=.7):
    """Muted string, for a small tune under the clip."""
    t = time(d)
    return v * sum(np.sin(2 * np.pi * hz * k * t) * np.exp(-t * (5 + 3.2 * k)) / k ** 1.7 for k in range(1, 7)) * np.clip(t / .003, 0, 1)


def beep(v=1.0, hz=2900, d=.12):
    t = time(d)
    return v * .5 * np.sin(2 * np.pi * hz * t) * np.clip(t / .004, 0, 1) * np.clip((d - t) / .01, 0, 1)


def air(d, v=.003, lo=90, hi=1800):
    """Room tone. Always put it under the whole clip, so that pauses are quiet but never dead."""
    x = noise(d, lo, hi)
    return x / np.sqrt((x ** 2).mean()) * v


def read(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(float)


def mix(out, seconds, voice=(), fx=(), bed=None, voice_level=.9, lufs=-15):
    """voice and fx are (start in seconds, array or file). Voice stays on top. Writes stereo 48 kHz at `lufs`."""
    total = np.zeros(int(seconds * SR))

    def add(start, x, gain):
        x = read(x) if isinstance(x, (str, Path)) else np.asarray(x, float)
        i = int(start * SR)
        if not 0 <= i < len(total):
            raise ValueError(f"a sound starts at {start} s, outside the {seconds} s clip")
        x = x[:len(total) - i]
        total[i:i + len(x)] += x * gain
    for s, x in voice:
        add(s, x, voice_level)
    for s, x in fx:
        add(s, x, .35)
    add(0, air(seconds) if bed is None else bed, 1)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    pcm = np.repeat(total[:, None], 2, 1).astype(np.float32).tobytes()
    src, target = ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-"], f"loudnorm=I={lufs}:TP=-2:LRA=11"

    def measure():
        log = subprocess.run(["ffmpeg", "-hide_banner", *src, "-af", target + ":print_format=json", "-f", "null", "-"], input=pcm, check=True, capture_output=True).stderr.decode(errors="replace")
        return json.loads(re.findall(r"\{[^{}]*\}", log)[-1])
    m = measure()
    over = float(m["input_tp"]) + lufs - float(m["input_i"]) + 2      # dB by which short loud hits keep the whole clip too quiet
    if 0 < over < 40:
        limit = f"volume={-float(m['input_tp']):.2f}dB,alimiter=level=false:attack=2:release=60:limit={max(.07, 10 ** (-(over + 3) / 20)):.4f}"
        pcm = subprocess.run(["ffmpeg", "-v", "error", *src, "-af", limit, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], input=pcm, check=True, capture_output=True).stdout
        m = measure()
    seen = f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af", target + seen, "-ar", str(SR), str(out)], input=pcm, check=True)
    return out
