"""Music bed + SFX stems for sundarban-na-thakle (JR 3D short). Then: python3 mix.py voice.wav music.wav sfx.wav"""
import numpy as np, subprocess, wave

SR = 48000
DUR = 3564 / 30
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
def rain(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(lp_fast(noise(d), 7000), 1800) * 0.5 * np.minimum(1, t / 0.5) * np.minimum(1, (d - t) / 0.5)).astype(np.float32)
def wind(d, seed=1):
    n = int(d * SR); t = np.arange(n) / SR
    m = 0.45 + 0.35 * np.sin(2 * np.pi * 0.23 * t + seed) ** 2 + 0.2 * np.sin(2 * np.pi * 0.61 * t + 2 * seed) ** 2
    return (lp_fast(noise(d), 600) * m * 1.6 * np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)).astype(np.float32)
def growl(d=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    am = 0.6 + 0.4 * np.sin(2 * np.pi * 22 * t)
    return (lp_fast(noise(d), 280) * am * 2.2 * np.sin(np.pi * t / d)).astype(np.float32)
def hum(d, f0=55):
    n = int(d * SR); t = np.arange(n) / SR
    return (lp_fast(((np.mod(t * f0, 1) < 0.5).astype(np.float32) - 0.5), 300) * 0.5 * np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)).astype(np.float32)
# ---------------- music ----------------
tension(0.0, 5.0, 45)
tension(5.0, 17.4, 43)
tension(17.5, 22.9, 45)
calm(22.9, 66.2)
tension(66.2, 79.2, 43)
calm(79.2, 92.4)
tension(92.4, 100.2, 43)
calm(100.2, 107.6)
tension(108.2, DUR, 41)
# ---------------- sfx ----------------
place(sfx, water(5.0), 0.0, 0.35)
for k in range(3): place(sfx, chirp(), 0.6 + k * 0.9, 0.45)
place(sfx, whoosh(0.8), F(76), 0.7); place(sfx, thunk(70, 0.4), F(84), 0.9); place(sfx, pop_(), F(98), 0.7)
place(sfx, rain(8.7), F(152), 0.5); place(sfx, wind(8.7, 1), F(152), 0.7)
place(sfx, rumble(2.2), F(160), 0.9); place(sfx, crash(1.0), F(330), 0.5); place(sfx, ting(), F(213), 0.35)
place(sfx, pop_(), F(268), 0.7); place(sfx, thunk(80, 0.35), F(355), 0.9)
for k in range(8): place(sfx, tick(), F(420) + k * 0.4, 0.3)
place(sfx, whoosh(0.8), F(440), 0.5); place(sfx, ting(), F(491), 0.55); place(sfx, pop_(), F(451), 0.6)
place(sfx, wind(5.2, 3), F(527), 0.35)
for k in range(14): place(sfx, tick(), F(537) + k * 0.12, 0.55)
place(sfx, thunk(70, 0.4), F(592), 0.8); place(sfx, pop_(), F(600), 0.5)
place(sfx, leaves(7.7), F(684), 0.35); place(sfx, water(7.7), F(684), 0.2)
for k in range(4): place(sfx, chirp(), F(700) + k * 1.6, 0.4)
place(sfx, pop_(), F(693), 0.6); place(sfx, pop_(), F(804), 0.8); place(sfx, boing(), F(884), 0.6)
place(sfx, rain(5.7), F(916), 0.45); place(sfx, wind(5.7, 5), F(916), 0.55)
place(sfx, whoosh(2.6), F(925), 0.6); place(sfx, splash(1.4), F(1001), 0.9); place(sfx, crash(0.9), F(1003), 0.35); place(sfx, pop_(), F(1028), 0.7)
place(sfx, water(8.0), F(1087), 0.18)
for k in range(6): place(sfx, tick(), F(1095) + k * 1.1, 0.4)
place(sfx, pop_(), F(1128), 0.6); place(sfx, pop_(), F(1174), 0.6); place(sfx, pop_(), F(1194), 0.6); place(sfx, whoosh(0.8), F(1225), 0.5); place(sfx, thunk(90, 0.35), F(1270), 0.7)
place(sfx, water(7.7), F(1327), 0.25); place(sfx, pop_(), F(1434), 0.6); place(sfx, pop_(), F(1440), 0.6); place(sfx, whoosh(0.6), F(1467), 0.5); place(sfx, ting(), F(1496), 0.5)
place(sfx, water(5.5), F(1559), 0.35); place(sfx, crickets(5.5), F(1559), 0.4); place(sfx, pop_(), F(1579), 0.6); place(sfx, whoosh(1.2), F(1610), 0.4); place(sfx, pop_(), F(1649), 0.7)
place(sfx, street_amb(9.0), F(1725), 0.15); place(sfx, ting(), F(1752), 0.45); place(sfx, pop_(), F(1786), 0.7); place(sfx, pop_(), F(1882), 0.7); place(sfx, pop_(), F(1948), 0.6)
place(sfx, wind(12.7, 7), F(1994), 0.4); place(sfx, whoosh(0.8), F(2030), 0.6); place(sfx, rumble(2.6), F(2072), 0.8); place(sfx, crash(1.2), F(2140), 0.5)
for fr in (2131, 2149, 2183, 2230, 2251, 2274): place(sfx, pop_(), F(fr), 0.6)
place(sfx, splash(1.6), F(2288), 0.7); place(sfx, water(3.0), F(2290), 0.4); place(sfx, thunk(70, 0.4), F(2303), 0.6)
place(sfx, leaves(8.9), F(2376), 0.35)
for k in range(4): place(sfx, chirp(), F(2380) + k * 1.7, 0.4)
place(sfx, growl(1.2), F(2438), 0.8); place(sfx, pop_(), F(2425), 0.6); place(sfx, pop_(), F(2496), 0.6); place(sfx, splash(0.6), F(2521), 0.4); place(sfx, pop_(), F(2524), 0.5)
for k in range(3): place(sfx, boing(), F(2560) + k * 0.2, 0.35)
place(sfx, water(4.3), F(2644), 0.3); place(sfx, hum(4.3), F(2644), 0.35); place(sfx, chirp(), F(2650), 0.4); place(sfx, pop_(), F(2709), 0.8); place(sfx, ting(), F(2712), 0.4)
place(sfx, rain(7.7), F(2774), 0.5); place(sfx, wind(7.7, 9), F(2774), 0.65)
place(sfx, crash(1.4), F(2790), 0.7); place(sfx, rumble(1.6), F(2803), 0.7)
for fr in (2810, 2834, 2866): place(sfx, whoosh(0.7), F(fr) - 0.2, 0.6); place(sfx, thunk(85, 0.35), F(fr), 0.6)
place(sfx, thunk(70, 0.45), F(2915), 0.8)
place(sfx, leaves(7.6), F(3006), 0.3)
for k in range(5): place(sfx, chirp(), F(3120) + k * 0.8, 0.45)
place(sfx, pop_(), F(3008), 0.6); place(sfx, pop_(), F(3122), 0.6); place(sfx, ting(), F(3166), 0.6)
for k in range(5): place(sfx, pop_(), F(3125 + k * 8), 0.35)
place(sfx, sting(), F(3236), 0.6); place(sfx, crickets(11.0), F(3234), 0.35); place(sfx, water(11.0), F(3234), 0.2)
place(sfx, ting(), F(3285), 0.5); place(sfx, whoosh(1.6), F(3300), 0.4); place(sfx, whoosh(0.6), F(3468), 0.5)
def save(name, x):
    pcm = (np.clip(x / max(1e-6, np.abs(x).max()) * 0.9, -1, 1) * 32767).astype(np.int16)
    with wave.open(name, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
save("music.wav", music); save("sfx.wav", sfx); print("stems ok", DUR)
