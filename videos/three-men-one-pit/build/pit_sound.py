"""Sound for "3 Men. 1 Pit.": heavy drum score made here (the user agreed for this video) + real recordings.
python3 pit_sound.py <sfx dir> <out.wav>   (effects: vidIQ sound library, not in the repo)"""
import sys, wave, subprocess
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.ndimage import maximum_filter1d, uniform_filter1d
SR, DUR = 48000, 46.0; n = int(DUR * SR); T = np.arange(n) / SR; D = sys.argv[1]; rng = np.random.default_rng(7)
flt = lambda x, f, k, o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
env = lambda pts: np.interp(T, [p[0] for p in pts], [p[1] for p in pts])
def rec(name): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/{name}.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def fade(s, a=.005, b=.06): s = s.copy(); a = max(1, int(a * SR)); b = min(len(s), max(1, int(b * SR))); s[:a] *= np.linspace(0, 1, a); s[-b:] *= np.linspace(1, 0, b); return s
def cut(name, a=0, b=None, fi=.005, fo=.08): s = rec(name); return fade(s[int(a * SR):int(b * SR) if b else None], fi, fo)
fx, amb = np.zeros(n), np.zeros(n)
def put(s, at, g, bus=None):
    bus = fx if bus is None else bus; j = int(at * SR)
    if j < 0: s = s[-j:]; j = 0
    q = min(len(s), n - j); bus[j:j + q] += s[:q] / np.abs(s).max() * g   # g = peak
def onset(s, th=.35): return int(np.argmax(np.abs(s) > th * np.abs(s).max()))
def hit(name, at, g, a=0, b=None, fo=.12): s = cut(name, a, b, .003, fo); put(s, at - onset(s) / SR, g)   # first loud moment falls exactly on `at`
def loop(name, a, b, at0, at1, g, x=.6):
    s = fade(rec(name)[int(a * SR):int(b * SR)], x, x); t = at0
    while t < at1 - x: q = s[:int((at1 - t) * SR)]; put(fade(q, .01, x) if len(q) < len(s) else s, t, g, amb); t += (b - a) - x
BLOWS = []
TAKES = [('tap2', 0, .5), ('chisel2', 0, .45), ('tap2', .72, 1.3), ('chisela', .45, 1.0), ('tap2', 1.55, 2.2), ('chisela', 1.45, 2.0), ('tap2', 4.0, 4.5)]
def carve(at, g, v):
    """Stone on stone: a real chisel blow, a little of a real rock knock, and a few crumbs falling. The drums step back for it."""
    nm, a, b = TAKES[v % len(TAKES)]; hit(nm, at, g, a, b, .2); hit('rock', at, g * .45, 0, .25); put(cut('debris', 2.5, 3.1, .01, .3), at + .09, g * .16); BLOWS.append(at)

loop('cave1', .2, 9, 0, 11, .10); loop('wind', .2, 7.8, 0, 3.4, .16); hit('rock', 1.9, .14); hit('rock', 2.35, .10, 0, .3); hit('rock', 2.75, .06, 0, .3)
put(cut('gravwalk', .1, .9, .02, .3), 5.85, .14); hit('swing', 6.27, .34); put(cut('wind', 5.6, 7.4, .3, .4), 6.3, .16); hit('mat1', 7.5, .85); put(cut('debris', 2.45, 3.6, .01, .4), 7.55, .22); put(cut('man1', 0, 1.2, .01, .4), 7.8, .20); BLOWS.append(7.5)
put(cut('yell', fo=.2), 8.52, .30); put(cut('gravrun', .1, 1.25, .02, .1), 8.5, .32); put(cut('gravel', .1, .7, .01, .1), 9.45, .20); put(cut('slide', .1, 1.2, .02, .3), 9.95, .42); hit('fall1', 10.55, .70); BLOWS.append(10.55)
for i, a in enumerate((11.5, 12, 12.5)): carve(a, .62 + .05 * i, i)
put(cut('man2', 0, 2.3, .01, .5), 13.0, .42); put(cut('man1', .1, 1.9, .01, .5), 13.45, .34); loop('cave1', 1, 9.4, 13, 21, .06)
put(cut('snore', fo=.3), 15.15, .16); put(cut('gasp', fo=.3), 15.95, .08)
for i in range(7): carve(17.5 + .5 * i, .50 + .03 * i, i + 3)
hit('thunder', 20.55, .40, 1.2, 4.2, 1.2); loop('rain1', .3, 9.2, 20.4, 25.5, .20); carve(21.0, .7, 1); hit('rock', 21.5, .60); put(cut('debris', 2.45, 4.6, .003, .8), 21.5, .40); put(cut('wind', 5.2, 7.6, .2, .1), 21.6, .34)
hit('mat1', 22.85, 1.0); hit('mud1', 22.87, .50); BLOWS.append(22.85); put(cut('debris', 5, 7, .05, .8), 23.0, .16)
put(cut('man2', .2, 1.7, .01, .5), 24.0, .30); put(cut('man1', .1, 1.4, .01, .4), 24.4, .26)
hit('heart', 25.55, .42, 0, .62); hit('mud2', 25.98, .30, 0, .5); put(cut('gravel', 5.0, 5.5, .02, .2), 25.95, .12); carve(27.0, .80, 0); carve(27.5, .92, 1)
for i in range(10): carve(28 + .5 * i, .58 + .02 * i, i)
loop('rain1', 1, 6, 30, 31.1, .10, .2); put(cut('cloth', .2, 1.5, .05, .4), 33.55, .16); put(cut('pant', fo=.4), 33.3, .15); put(cut('gravwalk', .1, .8, .02, .3), 34.3, .10)
loop('wind', .2, 5, 33.0, 36, .13); loop('birds', .3, 9, 33.2, 35.7, .16); loop('birds', 1.0, 9.4, 37.4, 42.6, .10); put(cut('gravwalk', .1, 3.0, .02, .4), 40.1, .10); hit('click', 44.62, .14)


# ---- score, 120 bpm, D minor -> D major feel at the rim
def add(b, s, at, g=1.0):
    j = int(at * SR); q = min(len(s), n - j)
    if q > 0 and j >= 0: b[j:j + q] += s[:q] * g
def tt(L): return np.arange(int(L * SR)) / SR
def kick(): t = tt(.5); return np.tanh(2.2 * np.sin(2 * np.pi * (46 * t + 5.2 * (1 - np.exp(-t * 32)))) * np.exp(-t * 8)) * np.minimum(1, t * 900)
def taiko(f=68, d=5): t = tt(1.1); return np.tanh(1.8 * np.sin(2 * np.pi * (f * t + 2.6 * (1 - np.exp(-t * 24)))) * np.exp(-t * d)) + .35 * flt(rng.normal(size=len(t)), [180, 1400], 'bandpass') * np.exp(-t * 34)
def snare(): t = tt(.4); return .8 * flt(rng.normal(size=len(t)), [900, 7000], 'bandpass') * np.exp(-t * 17) + .7 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 24)
def hat(): t = tt(.09); return flt(rng.normal(size=len(t)), 6500, 'highpass') * np.exp(-t * 60)
def bass(m, L): t = tt(L); f = hz(m); x = sum(np.sin(2 * np.pi * f * h * t * d) / h for h in range(1, 9) for d in (.997, 1.003)); return flt(np.tanh(x * 1.6), 620, 'lowpass') * np.minimum(1, t * 200) * np.minimum(1, (L - t) / .03)
def brass(ms, L): t = tt(L); x = sum(np.sin(2 * np.pi * hz(m) * h * t * d + h) / h ** 1.1 for m in ms for h in range(1, 10) for d in (.996, 1, 1.004)); return flt(np.tanh(x * .45), 1900, 'lowpass') * np.minimum(1, t / .04) * np.exp(-t * 1.1) * np.minimum(1, (L - t) / .08)
def pad(ms, L): t = tt(L); return flt(sum(np.sin(2 * np.pi * hz(m) * h * t * d) / h ** 1.6 for m in ms for h in (1, 2, 3, 4) for d in (.997, 1.003)), 1400, 'lowpass') * np.minimum(1, t / .5) * np.minimum(1, (L - t) / .5)
dr, ms_ = np.zeros(n), np.zeros(n); KI, SN, HA, TA, TB = kick(), snare(), hat(), taiko(), taiko(48, 3.2); CH = [(38, (62, 65, 69)), (34, (58, 62, 65)), (41, (60, 65, 69)), (36, (60, 64, 67))]
def drums(a, b, lv, g=1.0):
    k = 0; t = a
    while t < b - 1e-6:
        s = k % 16
        if s in ((0, 8) if lv == 1 else (0, 6, 8, 14) if lv == 2 else (0, 3, 6, 8, 11, 14)): add(dr, KI, t, .9 * g)
        if lv >= 2 and s in (4, 12): add(dr, SN, t, .55 * g)
        if lv >= 3 and s in (2, 5, 10, 13, 15): add(dr, TA, t, .45 * g)
        if lv >= 2 and s % 2 == 0: add(dr, HA, t, .16 * g)
        k += 1; t = a + k * .125
def riff(a, b, g=1.0):
    k = 0; t = a
    while t < b - 1e-6: r = CH[int((t - a) / 2) % 4][0]; add(ms_, bass(r + (0, 0, 12, 0, 0, 3 if r == 38 else 0, 0, 12)[k % 8], .205), t, .30 * g); k += 1; t = a + k * .25
def chords(a, b, g, f): [add(ms_, f(CH[i % 4][1], min(2.0, b - a - 2 * i)), a + 2 * i, g) for i in range(int(np.ceil((b - a) / 2)))]
add(dr, TB, 0, 1.0); add(ms_, bass(26, 2.8), 0, .24); add(ms_, pad((50, 57, 62), 3.2), 0, .04); add(dr, TB, 1.5, .5); [add(dr, TA, 2.5 + .125 * i, .25 + .1 * i) for i in range(4)]
add(dr, TB, 3, 1.1); [(add(dr, TB, a, .9), add(ms_, bass(m, .45), a, .30)) for a, m in ((3.5, 26), (4, 29), (4.5, 31))]; [add(dr, TA, 5 + .125 * i, .3 + .1 * i) for i in range(4)]
drums(5.5, 6.25, 1, .8); riff(5.5, 6.25, .7); add(ms_, brass((50, 57, 62), .9), 6.25, .10); add(ms_, bass(26, 1.0), 7.55, .14)
drums(8.5, 9.95, 3, .75); riff(8.5, 9.95, .85); add(ms_, bass(26, .4), 10.6, .14)
add(ms_, bass(26, 1.9), 11, .16); add(ms_, bass(26, 1.9), 13, .20); add(dr, TB, 13, .5); add(dr, TB, 14, .4)
drums(15, 16.5, 1, .55); riff(15, 16.5, .5); drums(16.5, 20.5, 2, .9); riff(16.5, 20.5, .9); chords(16.5, 20.5, .05, pad)
add(dr, TB, 20.5, 1.2); add(ms_, bass(26, .95), 20.5, .26)   # storm; the fall has no drum: only wind, then the landing
add(ms_, pad((38, 45, 50), 2.6), 23.2, .05); add(dr, TB, 26.5, .7); add(ms_, bass(26, 1.4), 26.5, .22); [add(dr, TA, 27.5 + .125 * i, .3 + .12 * i) for i in range(4)]
drums(28, 33, 3, 1.15); riff(28, 33, 1.2); chords(28, 33, .15, brass); t_ = tt(2.0); add(ms_, flt(rng.normal(size=len(t_)), [500, 5000], 'bandpass') * (t_ / 2) ** 3, 31, .26)
add(ms_, pad((50, 57, 62, 66), 2.6), 33.3, .045)
[(add(dr, TB, a, 1.2), add(ms_, brass(c, .95), a, .17), add(ms_, bass(m, .9), a, .28)) for a, m, c in ((35.5, 34, (58, 62, 65)), (36.5, 36, (60, 64, 67)), (37.5, 38, (62, 66, 69, 74)))]
UP = [(38, (57, 62, 66, 69)), (43, (59, 62, 67, 71)), (38, (57, 62, 66, 74)), (38, (57, 62, 66, 69))]; drums(38.5, 42, 2, .85)
for i, (r, c) in enumerate(UP): add(ms_, bass(r, 1.95), 38.5 + 2 * i, .24 * (1 if i < 2 else .5)); add(ms_, pad(c, 2.3), 38.5 + 2 * i, .09); i < 2 and add(ms_, brass(c, 2.0), 38.5 + 2 * i, .13)
add(dr, TB, 42, 1.0)
mus = np.tanh(1.15 * dr) * .42 + ms_ * .85; mus *= env([(0, .7), (15, .7), (16.5, .72), (20.5, .8), (28, .85), (33, .9), (33.1, .8), (42, .8), (43, .7), (45.2, .4), (46, 0)])
e = np.abs(fx); w = int(.05 * SR); duck = 1 - .40 * np.clip(uniform_filter1d(maximum_filter1d(e, w), w) / .5, 0, 1)
for a in BLOWS: duck = duck * np.interp(T, [a - .10, a - .015, a + .10, a + .22], [1, .22, .30, 1])   # room for the real blow
amb *= 1.8; fx *= 1.35; pit = env([(0, 1), (32.9, 1), (33.2, .15), (35.4, .15), (35.5, 1), (37.4, 1), (37.5, .2), (46, .2)]); room = np.zeros(n); src = fx * pit
for d, g in ((.043, .26), (.079, .22), (.127, .18), (.191, .14), (.283, .10), (.397, .07)): j = int(d * SR); room[j:] += src[:-j] * g   # the echo of a deep hole; none outside
room = flt(room, 2800, 'lowpass'); end = np.minimum(1, np.minimum(T / .02, (DUR - T) / .5)); mid = mus * duck + fx + amb; wide = .5 * room + .3 * np.roll(amb, 911) + .10 * flt(mus, 700, 'highpass')
st = np.stack([(mid + wide) * end, (mid - .6 * wide + .4 * room) * end], 1); st = np.tanh(st * 1.05); st *= .84 / np.abs(st).max()
with wave.open(sys.argv[2], 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((st * 32767).astype(np.int16).tobytes())
r = np.sqrt(np.mean(st[:n // 24000 * 24000].reshape(-1, 24000, 2) ** 2, (1, 2))); print('rms dB per 0.5 s:', ' '.join(f'{20 * np.log10(x + 1e-9):.0f}' for x in r))
env5 = lambda a, b: 20 * np.log10(np.sqrt(np.mean(st[int(a * SR):int(b * SR)] ** 2)) + 1e-9); print('blow vs just before (dB):', ' '.join(f'{a}:{env5(a, a + .05) - env5(a - .07, a - .015):+.0f}' for a in BLOWS))
