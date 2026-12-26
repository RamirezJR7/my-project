"""Music bed + SFX stems for lobon-udhao (JR 3D short). Then: python3 mix.py voice.wav music.wav sfx.wav"""
import numpy as np, subprocess, wave

SR = 48000
DUR = 2296 / 30
N = int(DUR * SR)
rng = np.random.default_rng(7)
t_all = np.arange(N) / SR

def load_voice():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    v = np.frombuffer(raw, np.float32).copy()
    out = np.zeros(N, np.float32); out[:min(N, len(v))] = v[:N]; return out

def env(n, a=0.005, r=0.2, sus=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)
    return e

def lp(x, k):  # one-pole low-pass, k in (0,1)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y

def lp_fast(x, cutoff):
    # FFT brick-ish low-pass (fast, fine for beds)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4); return np.fft.irfft(X, len(x)).astype(np.float32)

def hp_fast(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 - 1 / (1 + (f / cutoff) ** 4); return np.fft.irfft(X, len(x)).astype(np.float32)

def place(buf, sig, t0, gain=1.0):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if i < N and j > i: buf[i:j] += sig[: j - i] * gain

midi = lambda m: 440 * 2 ** ((m - 69) / 12)


# ---------------- music: soft piano + pads (jr-motion: calm, few drums) ----------------
music = np.zeros(N, np.float32)
def piano(f, dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum((0.55 ** k) * np.sin(2 * np.pi * f * (k + 1) * t + 0.002 * k) for k in range(5))
    return (s * np.minimum(1, t / 0.004) * np.exp(-t * 2.2)).astype(np.float32)
def pad(fs, dur, cut=900):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f in fs:
        for dt in (-0.12, 0.0, 0.12): s += np.sin(2 * np.pi * (f + dt) * t) + 0.3 * np.sin(4 * np.pi * (f + dt) * t)
    a = np.minimum(1, t / 0.8) * np.clip((dur - t) / 0.8, 0, 1)
    return lp_fast((s * a).astype(np.float32), cut) / len(fs) / 3
CALM = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55]), (55, [55, 59, 62])]   # Am F C G
def calm(t0, t1, bpm=72):
    beat = 60 / bpm; bar = 0; tt = t0
    while tt < t1 - 0.5:
        root, ch = CALM[bar % 4]
        place(music, pad([midi(m) for m in ch], min(beat * 4 + 0.6, t1 - tt)), tt, 0.5)
        place(music, piano(midi(root - 12), 2.4), tt, 0.35)
        for b, m in enumerate([ch[0] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 12]):
            if tt + b * beat < t1 - 0.3: place(music, piano(midi(m), 1.4), tt + b * beat, 0.16)
        bar += 1; tt += beat * 4
def tension(t0, t1, root=45):
    d = t1 - t0; n = int(d * SR); t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * midi(root) * t) + 0.6 * np.sin(2 * np.pi * midi(root + 3) * t) + 0.4 * np.sin(2 * np.pi * midi(root + 7) * t))
    pulse = 0.65 + 0.35 * np.sin(2 * np.pi * 1.1 * t) ** 2
    s = lp_fast((s * pulse * np.minimum(1, t / 1.5) * np.clip((d - t) / 1.2, 0, 1)).astype(np.float32), 700)
    place(music, s, t0, 0.35)
    beat = 60 / 66; k = 0
    while t0 + k * beat < t1 - 0.5: place(music, piano(midi(root + 12 + [0, 3, 7, 3][k % 4]), 1.2), t0 + k * beat, 0.08); k += 1
# ---------------- arrangement: calm -> tension under the science -> silence at the collapse -> warm calm ----------------
calm(0.0, 22.6); tension(22.4, 47.0, 45); calm(51.0, DUR, 72)
# ---------------- sfx: real recordings only (vidIQ library, free) ----------------
sfx = np.zeros(N, np.float32)
D = "sfx/"
def clip(name, lowpass=None):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", D + name + ".wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    if lowpass: x = lp_fast(x, lowpass)
    w = int(0.05 * SR); n = len(x) // w; r = np.sqrt((x[: n * w].reshape(n, w) ** 2).mean(1) + 1e-12)
    keep = r[r > r.max() * 0.1]; return x / np.sqrt((keep ** 2).mean())
def bed(name, f0, f1, g, fi=0.4, fo=0.4, lowpass=None):
    x = clip(name, lowpass); n = int((f1 - f0) / 30 * SR); xf = int(0.5 * SR); out = np.zeros(n + len(x), np.float32); p = 0
    ramp = np.linspace(0, 1, xf)
    while p < n:
        y = x.copy(); y[-xf:] *= ramp[::-1]
        if p: y[:xf] *= ramp
        out[p:p + len(y)] += y[: len(out) - p]; p += len(y) - xf
    out = out[:n]; t = np.arange(n) / SR
    place(sfx, out * np.clip(t / fi, 0, 1) * np.clip((n / SR - t) / fo, 0, 1), f0 / 30, g)
def hit(name, f, g, lowpass=None, dur=None):
    x = clip(name, lowpass)
    if dur: n = min(len(x), int(dur * SR)); x = x[:n] * np.clip((n - np.arange(n)) / (0.25 * SR), 0, 1)
    k = min(1.0, 1.0 / (g * np.abs(x).max()))   # cap single peaks so the bed can sit at half of the voice
    place(sfx, x, f / 30, g * k)

hit("shaker", 2, 0.40, dur=1.6)
hit("heart", 64, 0.42, dur=1.1)
bed("stir", 118, 172, 0.22, 0.1, 0.3)
hit("clink", 196, 0.30)
hit("clink2", 262, 0.30)
hit("pop2", 318, 0.20); hit("pop2", 354, 0.20); hit("clink2", 400, 0.30)
hit("bell", 428, 0.34)
bed("sea", 529, 675, 0.34, 0.3, 0.2); hit("gull", 545, 0.24)
bed("under", 675, 879, 0.30, 0.2, 0.3); bed("bubbles", 757, 830, 0.24, 0.3, 0.4)
hit("inflate", 772, 0.22, dur=2.6)
bed("rumble", 950, 1046, 0.26, 0.4, 0.6, 700); hit("sand", 1018, 0.28)
bed("heart2", 1062, 1150, 0.26, 0.3, 0.3)
hit("clatter", 1158, 0.14, 1500, dur=0.8)
bed("heart2", 1240, 1376, 0.34, 0.3, 0.3)
hit("powerdown", 1364, 0.34)
hit("clink", 1428, 0.50)
bed("birds", 1526, 1691, 0.24, 0.5, 0.4); hit("sand", 1610, 0.26)
bed("rain", 1691, 1846, 0.28, 0.4, 0.4)
hit("pour", 1782, 0.34, dur=1.6)
hit("riser", 1846, 0.10, 700)
hit("ding", 1905, 0.26); hit("pop", 1950, 0.26)
hit("sand", 2042, 0.30); hit("clink2", 2100, 0.34)
bed("village", 1947, 2296, 0.18, 0.6, 1.0)
def save(p, x):
    x = x / max(1e-6, np.abs(x).max()) * 0.9
    with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
save("music.wav", music); save("sfx.wav", sfx)
