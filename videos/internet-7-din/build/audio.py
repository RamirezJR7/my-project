"""Music bed + SFX stems for internet-7-din (JR 3D short). Then: python3 mix.py audio/voice.wav music.wav sfx.wav"""
import numpy as np, subprocess, wave

SR = 48000
DUR = 2935 / 30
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
def whine(d, f0=620):
    n = int(d * SR); t = np.arange(n) / SR; f = f0 * (1 + 0.04 * np.sin(2 * np.pi * 5.5 * t) + 0.03 * np.sin(2 * np.pi * 0.7 * t))
    ph = np.cumsum(f) / SR; s = (np.mod(ph, 1) - 0.5).astype(np.float32)
    amp = (0.5 + 0.5 * np.sin(2 * np.pi * 0.45 * t + 1) ** 2) * np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.3)
    return (lp_fast(s, 2600) * amp * 0.5).astype(np.float32)
def crickets(d):
    n = int(d * SR); t = np.arange(n) / SR
    gate = (np.mod(t * 3.1, 1) < 0.35) * (np.mod(t * 48, 1) < 0.5)
    return (np.sin(2 * np.pi * 4400 * t) * gate * 0.12 * np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)).astype(np.float32)
F = lambda f: f / 30
def notif(f=1320):
    n = int(0.16 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 18) * 0.5 + np.sin(2 * np.pi * f * 1.5 * t) * np.exp(-t * 26) * 0.3).astype(np.float32)
def errbeep():
    out = []
    for f in (440, 330):
        n = int(0.16 * SR); t = np.arange(n) / SR; out.append(((np.mod(t * f, 1) < 0.5) - 0.5) * np.exp(-t * 5) * 0.5); out.append(np.zeros(int(0.04 * SR)))
    return lp_fast(np.concatenate(out).astype(np.float32), 2500)
def engine(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (lp_fast(noise(d), 220) * 2.2 * (0.8 + 0.2 * np.sin(2 * np.pi * 9 * t)) * np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)).astype(np.float32)
def ring(d=2.0):
    n = int(d * SR); t = np.arange(n) / SR
    g = ((np.mod(t, 1.0) < 0.4)).astype(np.float32)
    return (np.sin(2 * np.pi * 480 * t) * 0.3 + np.sin(2 * np.pi * 620 * t) * 0.3) * g * 0.6
def murmur(d):
    s = np.zeros(int(d * SR), np.float32)
    for k in range(int(d * 3)):
        tt = rng.uniform(0, d - 0.5); i = int(tt * SR); m = int(0.45 * SR); tb = np.arange(m) / SR
        f = rng.uniform(110, 220) * (1 + 0.1 * np.sin(2 * np.pi * rng.uniform(3, 6) * tb))
        v = lp_fast(((np.mod(np.cumsum(f) / SR, 1) < 0.4).astype(np.float32) - 0.4), 900) * np.sin(np.pi * tb / 0.45) * rng.uniform(0.15, 0.3)
        s[i:i + m] += v[: len(s) - i]
    return s
# ---------------- music ----------------
tension(0.0, 3.4, 45)
calm(3.4, 9.4)
calm(9.4, 17.0)
tension(17.0, 32.8, 43)
calm(32.8, 44.2)
tension(44.2, 58.8, 45)
calm(58.8, 64.0)
tension(64.0, 68.0, 43)
calm(68.0, DUR)
# ---------------- sfx ----------------
place(sfx, street_amb(3.3), 0.0, 0.35); place(sfx, errbeep(), 0.05, 0.6); place(sfx, sting(), 0.0, 0.45)
place(sfx, whoosh(0.5), F(98), 0.5)
for k in range(4): place(sfx, notif(880), F(100 + k * 12), 0.25)
place(sfx, thunk(70, 0.4), F(165), 0.8); place(sfx, whoosh(0.4), F(188), 0.5)
for k in range(10): place(sfx, tick(), F(196 + k * 6), 0.5)
place(sfx, pop_(), F(252), 0.7)
place(sfx, pop_(), F(288), 0.6); place(sfx, pop_(), F(330), 0.6); place(sfx, notif(), F(395), 0.6)
place(sfx, street_amb(5.8), F(511), 0.35); place(sfx, murmur(5.8), F(511), 0.5); place(sfx, errbeep(), F(600), 0.6); place(sfx, thunk(90, 0.3), F(638), 0.7)
place(sfx, errbeep(), F(769), 0.7); place(sfx, pop_(), F(772), 0.6)
place(sfx, street_amb(5.5), F(815), 0.3); place(sfx, thunk(110, 0.3), F(887), 0.7)
place(sfx, street_amb(6.0), F(982), 0.4); place(sfx, errbeep(), F(1040), 0.6); place(sfx, pop_(), F(1092), 0.7); place(sfx, pop_(), F(1118), 0.7)
place(sfx, murmur(5.5), F(1161), 0.6); place(sfx, crickets(5.5), F(1161), 0.25)
for a in (1166, 1196, 1236, 1262, 1286): place(sfx, pop_(), F(a), 0.55)
place(sfx, crickets(7.1), F(1327), 0.3); place(sfx, pop_(), F(1372), 0.6); place(sfx, errbeep(), F(1440), 0.7)
for k in range(10): place(sfx, tick(), F(1460) + k * 0.33, 0.5)
place(sfx, sting(), F(1490), 0.6)
for k in range(12): place(sfx, tick(), F(1600) + k * 0.25, 0.45)
place(sfx, thunk(80, 0.4), F(1690), 0.8)
for k in range(3): place(sfx, chirp(), F(1765) + k * 1.4, 0.35)
place(sfx, ring(1.2), F(1772), 0.5); place(sfx, pop_(), F(1801), 0.6); place(sfx, notif(), F(1845), 0.6); place(sfx, errbeep(), F(1878), 0.6)
for k in range(2): place(sfx, chirp(), F(1925) + k * 1.6, 0.3)
place(sfx, engine(7.5), F(2039), 0.35); place(sfx, pop_(), F(2130), 0.6); place(sfx, whoosh(0.4), F(2180), 0.5); place(sfx, ting(), F(2215), 0.45)
place(sfx, engine(3.2), F(2265), 0.7); place(sfx, pop_(), F(2268), 0.6); place(sfx, thunk(100, 0.3), F(2300), 0.6); place(sfx, thunk(70, 0.4), F(2335), 0.8)
place(sfx, street_amb(1.5), F(2360), 0.3); place(sfx, ting(), F(2372), 0.5)
place(sfx, crickets(5.5), F(2405), 0.25)
for k in range(28): place(sfx, notif(1100 + (k % 5) * 110), F(2442) + k * 0.13 * (1 - k / 40), 0.35)
place(sfx, whoosh(0.6), F(2571), 0.4)
for a in (2615, 2635, 2655, 2675): place(sfx, pop_(), F(a), 0.6)
place(sfx, ting(), F(2700), 0.45); place(sfx, pop_(), F(2835), 0.6)
def save(name, x):
    pcm = (np.clip(x / max(1e-6, np.abs(x).max()) * 0.9, -1, 1) * 32767).astype(np.int16)
    with wave.open(name, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
save("music.wav", music); save("sfx.wav", sfx); print("stems ok", DUR)
