"""Music bed + SFX stems for bijoy-dibos-1971 (JR 3D short). Then: python3 mix.py audio/voice.wav music.wav sfx.wav"""
import numpy as np, subprocess, wave, json as _j0
_R0=_j0.load(open('work2/remap_shots.json'))
TS = lambda t: float(np.interp(t * 30, _R0['old'], _R0['new'])) / 30

SR = 48000
DUR = 2637 / 30
N = int(DUR * SR)
rng = np.random.default_rng(7)
t_all = np.arange(N) / SR

def load_voice():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "voice.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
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
def drone(t0, t1, root=38):
    d = t1 - t0; n = int(d * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * midi(root) * t) + 0.5 * np.sin(2 * np.pi * midi(root + 7) * t) + 0.25 * np.sin(2 * np.pi * midi(root + 12) * t * 1.002)
    s = lp_fast((s * np.minimum(1, t / 0.8) * np.clip((d - t) / 1.0, 0, 1)).astype(np.float32), 500); place(music, s, t0, 0.45)
def drone(t0, t1, root=38):
    d = t1 - t0; n = int(d * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * midi(root) * t) + 0.5 * np.sin(2 * np.pi * midi(root + 7) * t) + 0.25 * np.sin(2 * np.pi * midi(root + 12) * t * 1.002)
    s = lp_fast((s * np.minimum(1, t / 0.8) * np.clip((d - t) / 1.0, 0, 1)).astype(np.float32), 500); place(music, s, t0, 0.45)
tension(0.0, TS(15.0), 45)
tension(TS(15.1), TS(38.8), 43)
tension(TS(38.9), TS(53.2), 45)
calm(TS(53.3), TS(72.6))
calm(TS(72.7), 84.4, 64)
drone(84.5, DUR, 45)
# ---------------- sfx ----------------
sfx = np.zeros(N, np.float32)
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def thunk(f0=90, d=0.3):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f0 * t * (1 + 0.6 * np.exp(-t * 40))) * np.exp(-t * 14) + lp_fast(noise(d), 1200) * np.exp(-t * 30) * 0.5).astype(np.float32)
def rumble(d):
    n = int(d * SR); t = np.arange(n) / SR
    s = lp_fast(noise(d), 160) * 3 * np.minimum(1, t / 0.15) * np.exp(-t / (d * 0.45))
    return s.astype(np.float32)
def crash(d=1.2):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n, np.float32)
    for k in range(14):
        tk = rng.uniform(0, d * 0.6); i = int(tk * SR); g = thunk(rng.uniform(60, 160), 0.35) * rng.uniform(0.3, 0.9)
        s[i:i + len(g)] += g[: n - i]
    s += lp_fast(noise(d), 2500) * np.exp(-t * 3) * 0.25
    return s
def cuckoo():
    out = []
    for f, d in [(740, 0.16), (587, 0.24)]:
        n = int(d * SR); t = np.arange(n) / SR
        out.append(np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.01) * np.exp(-t * 6)); out.append(np.zeros(int(0.06 * SR)))
    return np.concatenate(out).astype(np.float32)
def scrape(d=0.8):
    n = int(d * SR); t = np.arange(n) / SR
    s = noise(d) * (0.5 + 0.5 * np.sin(2 * np.pi * 13 * t)) * np.sin(np.pi * t / d)
    s = hp_fast(lp_fast(s, 5000), 1500)
    ring = np.sin(2 * np.pi * 1870 * t) * np.exp(-t * 3) * 0.2
    return (s * 0.6 + ring).astype(np.float32)
def ting():
    n = int(1.2 * SR); t = np.arange(n) / SR
    return (sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in [(2093, 4), (3136, 6), (4186, 8)]) * 0.3).astype(np.float32)
def sting():
    n = int(2.0 * SR); t = np.arange(n) / SR
    low = np.sin(2 * np.pi * 41 * t) * np.exp(-t * 1.5) * 1.2
    hit = lp_fast(noise(2.0), 900) * np.exp(-t * 6) * 0.8
    s = low + hit
    return s.astype(np.float32)
def creak(d=0.6, f0=140):
    n = int(d * SR); t = np.arange(n) / SR
    rate = f0 * (1 + 0.35 * np.sin(2 * np.pi * 1.3 * t / d))
    ph = np.cumsum(rate) / SR; pulses = (np.mod(ph, 1) < 0.08).astype(np.float32)
    s = lp_fast(pulses * (0.6 + 0.4 * rng.random(n).astype(np.float32)), 2200) * np.sin(np.pi * t / d)
    return hp_fast(s, 200) * 2.5
def snap():
    d = 0.5; n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(noise(d), 800) * np.exp(-t * 18) * 1.4 + np.pad(thunk(120, 0.4), (0, n - int(0.4 * SR))) * 0.6).astype(np.float32)
def splash(d=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    s = lp_fast(noise(d), 4000) * (np.exp(-t * 4) * np.minimum(1, t / 0.01)) + lp_fast(noise(d), 400) * np.exp(-t * 7) * 1.5
    return s.astype(np.float32)
def whoosh(d=0.5):
    n = int(d * SR); t = np.arange(n) / SR
    return (lp_fast(noise(d), 1500) * np.sin(np.pi * t / d) ** 2 * 0.6).astype(np.float32)
def snore(d=1.1):
    n = int(d * SR); t = np.arange(n) / SR
    buzz = (np.mod(np.cumsum(60 + 25 * np.sin(np.pi * t / d)) / SR, 1) < 0.3).astype(np.float32)
    return (lp_fast(buzz * 0.5 + noise(d) * 0.15, 700) * np.sin(np.pi * t / d) ** 2).astype(np.float32)
def leaves(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(lp_fast(noise(d), 6000), 2500) * (0.3 + 0.3 * np.sin(2 * np.pi * 0.7 * t) ** 2) * np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)).astype(np.float32)
def water(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (lp_fast(noise(d), 900) * 0.5 + hp_fast(lp_fast(noise(d), 3000), 1200) * 0.15 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.4 * t))).astype(np.float32)


def tick():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return (hp_fast(noise(0.05), 2000) * np.exp(-t * 120) * 0.8).astype(np.float32)
def pop_():
    n = int(0.18 * SR); t = np.arange(n) / SR; f = 500 + 900 * np.exp(-t * 30)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) * 0.6).astype(np.float32)
def buzz():
    n = int(0.35 * SR); t = np.arange(n) / SR
    return (lp_fast((np.mod(t * 140, 1) < 0.5).astype(np.float32) - 0.5, 1400) * np.exp(-t * 6) * 0.7).astype(np.float32)
def boing():
    n = int(0.9 * SR); t = np.arange(n) / SR; f = 180 * (1 + 0.35 * np.sin(2 * np.pi * 7 * t) * np.exp(-t * 3))
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.5) * 0.7).astype(np.float32)
def rattle(d):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n, np.float32)
    for k in range(int(d * 22)):
        i = int(rng.uniform(0, d - 0.06) * SR); g = ting()[: int(0.06 * SR)] * np.exp(-np.arange(int(0.06 * SR)) / SR * 60) * rng.uniform(0.2, 0.6); s[i:i + len(g)] += g
    return s
def chirp():
    n = int(0.25 * SR); t = np.arange(n) / SR; f = 3200 + 1400 * np.sin(2 * np.pi * 9 * t)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.25) * 0.25).astype(np.float32)
def street_amb(d):
    n = int(d * SR); t = np.arange(n) / SR
    s = lp_fast(noise(d), 500) * 0.35
    for k in range(int(d / 2.5)):
        tt = rng.uniform(0, d - 0.4); i = int(tt * SR); m = int(0.12 * SR); tb = np.arange(m) / SR
        s[i:i + m] += (np.sin(2 * np.pi * 2300 * tb) * (np.mod(tb * 28, 1) < 0.5) * 0.18).astype(np.float32)   # rickshaw bell
    return s.astype(np.float32)
import json as _j
_R=_j.load(open('work2/remap_shots.json'))
def unmap(g): return float(np.interp(g, _R['old'], _R['new']))
F = lambda f: unmap(f) / 30
TS = lambda t: unmap(t * 30) / 30
def rain(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(lp_fast(noise(d), 7000), 1800) * 0.5 * np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.2)).astype(np.float32)
def engine(d, f0=42):
    n = int(d * SR); t = np.arange(n) / SR
    s = lp_fast(((np.mod(t * f0, 1) < 0.35).astype(np.float32) - 0.35) + noise(d) * 0.3, 300) * np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
    return (s * 1.6).astype(np.float32)
def cough():
    out = np.zeros(int(0.9 * SR), np.float32)
    for k, t0 in enumerate([0.0, 0.32]):
        d = 0.22; n = int(d * SR); t = np.arange(n) / SR
        g = hp_fast(lp_fast(noise(d), 1800), 300) * np.minimum(1, t / 0.01) * np.exp(-t * 14) * 1.3; i = int(t0 * SR); out[i:i + n] += g
    return out
def crackle(d):
    n = int(d * SR); s = np.zeros(n, np.float32)
    for k in range(int(d * 30)):
        i = int(rng.uniform(0, d - 0.02) * SR); m = int(0.012 * SR); s[i:i + m] += hp_fast(noise(0.012), 2000)[:m] * rng.uniform(0.2, 0.8)
    return s + lp_fast(noise(d), 400) * 0.3
def clock(d):
    s = np.zeros(int(d * SR), np.float32); k = 0
    while k * 0.5 < d - 0.06: g = tick(); i = int(k * 0.5 * SR); s[i:i + len(g)] += g * (1.0 if k % 2 else 0.6); k += 1
    return s
F = lambda f: f / 30
def cannon():
    d = 1.4; n = int(d * SR); t = np.arange(n) / SR
    return (lp_fast(noise(d), 220) * 3.0 * np.exp(-t * 3.5) + np.sin(2 * np.pi * 48 * t) * np.exp(-t * 4) * 1.2).astype(np.float32)
def scribble(d=0.7):
    n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(lp_fast(noise(d), 5000), 1500) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.sin(np.pi * t / d) * 0.8).astype(np.float32)
def crowd(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (lp_fast(noise(d), 900) * 0.6 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.5 * t)) * np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)).astype(np.float32)
def cheer(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(lp_fast(noise(d), 3500), 300) * 1.1 * np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.8)).astype(np.float32)
for k in range(9): place(sfx, tick(), 0.2 + k * 0.5, 0.4)
place(sfx, whoosh(0.6), F(134), 0.5); place(sfx, crowd(10.3), F(137), 0.4); place(sfx, pop_(), F(299), 0.8)
place(sfx, whoosh(0.4), F(448), 0.5); place(sfx, leaves(4.0), F(451), 0.4); place(sfx, pop_(), F(470), 0.7)
place(sfx, water(1.6), F(576), 0.4); place(sfx, whoosh(0.4), F(620), 0.4); place(sfx, leaves(3.0), F(623), 0.5)
for k in range(5): place(sfx, chirp(), F(640) + k * 0.5, 0.25)
place(sfx, whoosh(0.4), F(710), 0.4); place(sfx, pop_(), F(889), 0.8); place(sfx, ting(), F(890), 0.3)
place(sfx, whoosh(1.2), F(955), 0.5); place(sfx, whoosh(1.2), F(1040), 0.5); place(sfx, pop_(), F(986), 0.7); place(sfx, pop_(), F(1086), 0.8)
place(sfx, whoosh(0.4), F(1158), 0.4); place(sfx, crowd(15.0), F(1161), 0.45); place(sfx, thunk(90, 0.3), F(1225), 0.7); place(sfx, pop_(), F(1226), 0.6); place(sfx, pop_(), F(1280), 0.6)
place(sfx, scribble(0.8), F(1418), 0.9); place(sfx, sting(), F(1425), 0.35)
for k in range(12): place(sfx, tick(), F(1470) + k * 0.17, 0.5)
place(sfx, thunk(80, 0.35), F(1530), 0.8)
place(sfx, cheer(6.0), F(1596), 0.8); place(sfx, ting(), F(1668), 0.6); place(sfx, pop_(), F(1668), 0.7)
place(sfx, whoosh(0.5), F(1783), 0.5); for_k = [place(sfx, chirp(), F(1790) + k * 0.6, 0.3) for k in range(4)]; place(sfx, pop_(), F(1836), 0.7)
for k in range(31): place(sfx, cannon(), F(1960) + k * 3.4 / 30, 0.35 if k % 4 else 0.55)
place(sfx, whoosh(0.5), F(2073), 0.5); place(sfx, pop_(), F(2103), 0.7)
for k in range(4): place(sfx, chirp(), F(2090) + k * 0.7, 0.3)
place(sfx, whoosh(0.4), F(2178), 0.4); place(sfx, crowd(15.0), F(2181), 0.15); place(sfx, ting(), F(2299), 0.4)
place(sfx, whoosh(1.0), F(2400), 0.5); place(sfx, cheer(4.0), F(2420), 0.4); place(sfx, pop_(), F(2437), 0.8)
def save(name, x):
    pcm = (np.clip(x / max(1e-6, np.abs(x).max()) * 0.9, -1, 1) * 32767).astype(np.int16)
    with wave.open(name, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
save("music.wav", music); save("sfx.wav", sfx); print("stems ok", DUR)
