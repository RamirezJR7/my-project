"""Original sound for baba-261 (numpy): rain, tyres on a wet road, lamp whooshes, soft piano + pad, voice mix with ducking.
python3 sound.py <voice.wav> <voice_start_s> <seconds> <out.wav>"""
import sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, resample_poly
SR = 48000; rng = np.random.default_rng(261)


def flt(x, f, kind): return sosfilt(butter(2, f, kind, fs=SR, output='sos'), x)
def rms(x): return np.sqrt(np.mean(x[np.abs(x) > 1e-3] ** 2)) if (np.abs(x) > 1e-3).any() else 1.0
def level(x, db): return x * 10 ** (db / 20) / rms(x)
def rain(n):
    x = flt(rng.normal(size=n), [900, 9000], 'bandpass') * .6 + flt(rng.normal(size=n), 420, 'lowpass') * .7
    d = np.zeros(n); d[rng.integers(0, n, int(n / SR * 90))] = rng.uniform(.3, 1, int(n / SR * 90)); k = np.exp(-np.arange(900) / 110) * np.sin(2 * np.pi * 2300 * np.arange(900) / SR)
    return x / rms(x) + np.convolve(d, k)[:n] * 2.2
def tyres(n):
    t = np.arange(n) / SR; x = flt(rng.normal(size=n), [300, 2600], 'bandpass') * (1 + .35 * np.sin(2 * np.pi * 1.65 * 2 * t)); c = np.zeros(n)
    for i in range(int(n / SR * 26)): j = int(i / 26 * SR); c[j:j + 60] += rng.normal(size=min(60, n - j)) * .5  # chain
    return x / rms(x) + flt(c, 2500, 'highpass') * 1.5
def whoosh(n, at, L=.8):
    x = np.zeros(n); m = int(L * SR); e = np.sin(np.pi * np.arange(m) / m) ** 3; w = flt(rng.normal(size=m), [250, 1500], 'bandpass') * e; j = max(0, int((at - L / 2) * SR)); x[j:j + m] += w[:max(0, min(m, n - j))]; return x
def music(n):
    """Slow minor piano notes over a warm pad (Am F C G), no drums."""
    x = np.zeros(n + SR * 6); t6 = np.arange(SR * 5) / SR; hz = lambda m: 440 * 2 ** ((m - 69) / 12); ch = [(45, 57, 60, 64), (41, 57, 60, 65), (48, 55, 60, 64), (43, 55, 59, 62)]; bar = 2.8
    for b in range(int(n / SR / bar) + 1):
        c = ch[b % 4]; m = int((bar + 1) * SR); tt = np.arange(m) / SR; e = np.minimum(1, tt / .9) * np.minimum(1, (bar + 1 - tt) / 1.0); j = int(b * bar * SR); p = sum(np.sin(2 * np.pi * hz(k) * d * tt) for k in c for d in (.998, 1, 1.002)) * e * .05
        q = min(m, len(x) - j); x[j:j + q] += p[:q]
        for i, k in enumerate((c[1] + 12, c[2] + 12, c[3] + 12, c[2] + 12)):
            a = int((b * bar + i * bar / 4) * SR); f = hz(k); v = sum(np.sin(2 * np.pi * f * h * t6) * g * np.exp(-t6 * (1.1 + .6 * h)) for h, g in ((1, .5), (2, .16), (3, .06))) * np.minimum(1, t6 * 180); q = min(len(v), len(x) - a)
            if q > 0: x[a:a + q] += v[:q] * .42
    return x[:n]
def load(p):
    with wave.open(p) as w: r = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    return resample_poly(a, SR, r)


if __name__ == '__main__':
    v, at, dur, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; n = int(dur * SR); voice = np.zeros(n); a = level(load(v), -18); j = int(at * SR); q = min(len(a), n - j); voice[j:j + q] = a[:q]
    env = np.convolve(np.abs(voice), np.ones(9600) / 9600, 'same'); duck = 1 - .45 * np.clip(env / .05, 0, 1)
    period = 810 / (1150 * .62); wh = sum(whoosh(n, k * period + .13) for k in range(int(dur / period) + 1))
    bed = level(rain(n), -37) + level(tyres(n), -40) + wh / np.abs(wh).max() * .035; fade = np.minimum(1, np.minimum(np.arange(n) / (.25 * SR), (n - np.arange(n)) / (.5 * SR)))
    x = (voice + (bed + level(music(n), -32)) * duck) * fade; x = np.tanh(x * 1.0); x *= min(1, .84 / np.abs(x).max())
    pan = np.roll(bed, 337) * duck * fade * .25; st = np.stack([x + pan, x - pan], 1)
    with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
