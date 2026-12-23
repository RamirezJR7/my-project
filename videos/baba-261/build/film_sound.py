"""Full sound of baba-261: user's voice (only pauses moved), original music, rain, steps, chalk, bus, crowd. python3 film_sound.py <voice.wav> <out.wav>"""
import sys, re, ast, os
from sound import *
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'film.py')).read(); VOICE = ast.literal_eval(re.search(r'^VOICE = (\[.*?\])$', src, re.S | re.M).group(1)); DUR = 64.0; n = int(DUR * SR); T = np.arange(n) / SR


def env(pts): return np.interp(T, [p[0] for p in pts], [p[1] for p in pts])
def add(x, s, at, g=1.0): j = int(at * SR); q = min(len(s), n - j); x[j:j + q] += s[:q] * g
def hit(f, d, L=.3, noise=0.0, band=(200, 900)): t = np.arange(int(L * SR)) / SR; return (np.sin(2 * np.pi * f * t * (1 - .25 * t / L)) + noise * flt(rng.normal(size=len(t)), band, 'bandpass') * 4) * np.exp(-t * d) * np.minimum(1, t * 400)
def bell(m, L=2.2): t = np.arange(int(L * SR)) / SR; f = 440 * 2 ** ((m - 69) / 12); return sum(np.sin(2 * np.pi * f * h * t) * g * np.exp(-t * (1.6 + h)) for h, g in ((1, .5), (2.76, .2), (5.4, .08)))
v = level(load(sys.argv[1]), -18); voice = np.zeros(n)
for a, b, at in VOICE:
    s = v[int(a * SR):int(b * SR)].copy(); f = int(.02 * SR); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); add(voice, s, at)
wet = env([(0, 1), (6.5, 1), (7, 0), (18.4, 0), (18.6, .9), (19.3, .9), (19.6, .1), (22.4, .12), (26.2, .12), (26.6, 0), (41.8, 0), (43, 1), (50.5, 1), (51, .5), (56, .35), (59, .3), (62.5, .2), (64, 0)])
bed = level(rain(n), -36) * wet + level(tyres(n), -38) * env([(0, 0), (45.7, 0), (45.9, 1.3), (47, 1), (50.6, 1), (50.8, .6), (52.8, .3), (53.2, 0)])
fx = np.zeros(n); w = lambda at, L, g: np.add(fx, whoosh(n, at, L) / .35 * g, out=fx)
for at in (4.6, 5.05, 5.45, 6.0): w(at, .7, .09)
for at, L, g in ((6.65, .9, .06), (14.65, .6, .04), (22.45, .7, .04), (40.9, 1.2, .06), (45.8, .5, .08), (46.9, .6, .08), (48.3, 1.0, .07), (52.4, .8, .08), (56.4, .9, .04)): w(at, L, g)
for k in range(9): add(fx, hit(1900, 260, .03, 1), .15 + .1 * k * (1 + .22 * k), .035 * (1 - k / 10))  # freewheel clicks slowing down
step = lambda: hit(92, 30, .16, .5, (150, 700))
def steps(a, b, dt, g):
    while a < b: add(fx, step(), a, g * rng.uniform(.8, 1.1)); a += dt
steps(10.0, 11.0, .5, .045); steps(16.1, 17.4, .5, .06); steps(17.4, 22.3, .526, .065); steps(23.4, 24.9, .4, .035); steps(26.6, 28.5, .42, .035); steps(30.75, 31.5, .28, .05); steps(43.98, 45.0, .55, .05); steps(53.3, 54.6, .4, .05); steps(56.6, 63, .8, .035)
eng = flt(np.sin(2 * np.pi * np.cumsum(38 + 26 * np.clip((T - 14.9) / 1.6, 0, 1)) / SR) + .7 * rng.normal(size=n), 240, 'lowpass'); fx += level(eng, -31) * env([(14.5, 0), (14.7, .8), (15.4, 1), (16.4, .35), (17, 0)])
for i in range(20): add(fx, hit(2400, 60, .07, 1.2, (1800, 6000)), 23.1 + i * .145 + rng.uniform(-.02, .02), .022)  # chalk
for m, at in ((76, 26.9), (79, 27.05), (84, 27.2)): add(fx, bell(m), at, .055)
add(fx, bell(69), 6.8, .05); add(fx, hit(70, 13, .5, .9, (80, 600)), 32.28, .32)
for i in range(60): add(fx, hit(700 + 8 * i, 70, .06, .8), 41.0 + i * .022, .012)
add(fx, hit(58, 9, .8, .3, (60, 300)), 42.7, .28); add(fx, hit(50, 6, 1.0, .4, (50, 260)), 45.8, .22)
cr = flt(rng.normal(size=n), [500, 2400], 'bandpass') * (1 + .35 * np.sin(2 * np.pi * 5.3 * T) * np.sin(2 * np.pi * 1.7 * T)); fx += level(cr, -28) * env([(50.6, 0), (50.9, .35), (52.2, .5), (52.6, 1.25), (54, .8), (56.2, .15), (57.5, 0)])
for at in (59.9, 61.0): w(at, .5, .035)
add(fx, hit(1500, 90, .06, .6), 62.1, .06)
m = level(music(n), -30) * env([(0, .25), (6, .3), (7, .9), (32, 1), (32.4, .35), (36, .5), (40.5, .8), (43.5, .8), (45.8, 1.35), (52, 1.6), (56, 1.25), (60, 1.1), (62.2, 1), (64, 0)])
t = np.convolve(np.abs(voice), np.ones(14400) / 14400, 'same'); duck = 1 - .5 * np.clip(t / .05, 0, 1)
side = np.roll(bed, 337) * .25; mid = voice + (bed + fx * .9 + m) * duck; end = np.minimum(1, np.minimum(T / .1, (DUR - T) / .5)); st = np.stack([(mid + side) * end, (mid - side) * end], 1); pk = np.abs(st).max(); st *= min(1.35, .8 / pk)
print('peak', pk)
with wave.open(sys.argv[2], 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
