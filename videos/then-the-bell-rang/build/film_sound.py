"""Sound for "Then the Bell Rang": heavy drum score made here (this video only, the user agreed) + real recorded effects.
python3 film_sound.py <sfx dir> <out.wav>   (effects: vidIQ sound library, not in the repo; names are in the cue list below)"""
import sys, wave, subprocess
import numpy as np
from scipy.signal import butter, sosfilt
SR, DUR = 48000, 64.0; n = int(DUR * SR); T = np.arange(n) / SR; D = sys.argv[1]; rng = np.random.default_rng(7); BEAT = .5
flt = lambda x, f, k, o=2: sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
env = lambda pts: np.interp(T, [p[0] for p in pts], [p[1] for p in pts])


# ---- recorded effects
def rec(name): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/{name}.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def fade(s, a=.005, b=.06): s = s.copy(); a = max(1, int(a * SR)); b = min(len(s), max(1, int(b * SR))); s[:a] *= np.linspace(0, 1, a); s[-b:] *= np.linspace(1, 0, b); return s
def cut(name, a=0, b=None, fi=.005, fo=.08): s = rec(name); return fade(s[int(a * SR):int(b * SR) if b else None], fi, fo)
fx = np.zeros(n); amb = np.zeros(n)
def put(s, at, g, bus=None):
    bus = fx if bus is None else bus; j = int(at * SR)
    if j < 0: s = s[-j:]; j = 0
    q = min(len(s), n - j); bus[j:j + q] += s[:q] / np.abs(s).max() * g   # g = peak
def onset(s, th=.35): return int(np.argmax(np.abs(s) > th * np.abs(s).max()))
def hit(name, at, g, a=0, b=None, fo=.12, low=0):
    """Place a recording so that its first loud moment falls exactly on `at`."""
    s = cut(name, a, b, .003, fo); s = s + low * flt(s, 140, 'lowpass') if low else s; put(s, at - onset(s) / SR, g)
BLOWS = []
def punch(at, g, v=0, head=False, tail=.0):
    """A gloved punch: tight thud of a real heavy bag + the leather of a real glove, short and dry. No bass boost, no concrete, no floor fall.
    v = variant (which bag take, a few % of pitch) so that no two blows are the same; the drums step back while it lands."""
    def take(name, a, b, sp, fo): s = cut(name, a, b, .001, fo); s = s[onset(s, .2):]; return np.interp(np.arange(0, len(s) - 1, sp), np.arange(len(s)), s)
    sp = (1, .93, 1.06, .97, 1.1, .9)[v % 6]; unit = lambda s: s / np.abs(s).max()
    thud = unit(take(('bag2', 'bag1')[v % 2], 0, .20, sp, .12)); body = unit(flt(take('glove1', 0, .16 + tail, sp * 1.08, .13 + tail * .8), 90, 'highpass')); skin = unit(flt(take('glove2', 0, .12, sp * .82, .08), 5200 if head else 3000, 'lowpass'))
    out = np.zeros(max(len(thud), len(body), len(skin)) + 200)
    for s, k, d in ((skin, .62 if head else .38, 0), (thud, .75, 40), (body, .55, 90)): out[d:d + len(s)] += s * k
    put(flt(out, 55, 'highpass'), at, g); BLOWS.append(at)
def loop(name, a, b, at0, at1, g, x=.6):
    s = fade(rec(name)[int(a * SR):int(b * SR)], x, x); t = at0
    while t < at1 - x: q = s[:int((at1 - t) * SR)]; put(fade(q, .01, x) if len(q) < len(s) else s, t, g, amb); t += (b - a) - x

loop('laugh1', .2, 6.0, -.3, 5.6, .34); loop('laugh2', .2, 5.0, 2.7, 8.7, .26); loop('stadium', .3, 8, 0, 12.6, .10); loop('laugh1', .2, 6.0, 10.7, 13.4, .32); loop('laugh2', .1, 4, 32.5, 34.9, .13)
put(cut('roar1', fo=.5), 5.7, .22); hit('gong2', 8.5, .42, fo=.6)
hit('swing', 9.92, .12); punch(10.0, .85, 2, True, .12); put(cut('ooh', fo=.4), 10.05, .16); hit('body2', 10.74, .50, 0, .45, low=.8)
for i, a in enumerate((12.5, 13.4, 14.3, 15.2)): put(cut('heart', .0, .62, .003, .1), a, .50)                       # slow heartbeat, one pair each
put(cut('pant', fo=.3), 14.6, .10); put(cut('cloth', .2, 1.5, .05, .4), 14.8, .10)
put(cut('snore', fo=.2), 16.6, .13); loop('rain1', .3, 9.2, 17.0, 20.6, .10); loop('puddle1', .1, 2.9, 17.1, 20.5, .20, .1); put(cut('pant2', fo=.2), 18.6, .10); hit('thunder', 17.05, .22, 1.2, 4.2, 1.2)
loop('chant', .1, 5.0, 20.45, 21.3, .15, .2)
for i, a in enumerate((21.5, 22, 22.5, 23, 23.5, 24)): punch(a, .60 + .03 * i, i); put(cut('chain', .1, .5, .02, .2), a + .06, .05)
for a in (25.0, 26.0, 27.1): hit('shutter2', a, .15, 0, .8)
for a in (25.4, 26.6, 27.6): put(cut('cloth', .2, 1.2, .05, .3), a, .12)
for i in range(3): put(cut('pant', fo=.2), 28.9 + 1.15 * i, .08 + .02 * i)
put(cut('cloth', .2, 1.5, .05, .4), 33.4, .12); hit('floor', 34.2, .16, 0, .5); put(cut('gasp', fo=.5), 34.5, .20); loop('murmur', .4, 8, 34.3, 41.4, .05)
for i in range(3): hit('swing', 37.36 + 1.25 * i, .40, fo=.15); put(cut('ooh', .1, 1.4, .05, .5), 37.55 + 1.25 * i, .10 + .03 * i)
for i, (a, s) in enumerate(((42, 0), (43.5, 1), (45, 0), (46, 0), (47, 1))): hit('swing', a - .09, .10, fo=.1); punch(a, .80 + .03 * i, i, bool(s), .05); i % 2 and put(cut('ooh', .1, 1.0, .03, .4), a + .12, .09)
loop('murmur', .4, 8, 41, 49.3, .07)
hit('swing', 48.88, .18); punch(49, 1.0, 5, True, .22); put(cut('gasp', fo=.6), 49.35, .22); hit('body2', 51.66, .75, 0, .5, low=1.6); hit('thunder', 51.7, .12, 1.9, 3.2, .8)
put(cut('clap1', fo=.3), 53.5, .16); put(cut('roar2', .2, 6.5, .2, 1.5), 54.0, .46); put(cut('roar3', 1.6, 4.9, .1, .6), 54.6, .36); put(cut('cheer1', fo=.5), 55.0, .24); put(cut('clap', fo=.3), 56.4, .22); put(cut('roar1', fo=.8), 57.0, .22); hit('gong', 58.5, .20); hit('click', 62.62, .14)


# ---- score, 120 bpm, D minor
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
        s = k % 16   # sixteenths of a two-second bar
        if s in ((0, 8) if lv == 1 else (0, 6, 8, 14) if lv == 2 else (0, 3, 6, 8, 11, 14)): add(dr, KI, t, .9 * g)
        if lv >= 2 and s in (4, 12): add(dr, SN, t, .55 * g)
        if lv >= 3 and s in (2, 5, 10, 13, 15): add(dr, TA, t, .45 * g)
        if lv >= 2 and s % 2 == 0: add(dr, HA, t, .16 * g)
        k += 1; t = a + k * .125
def riff(a, b, g=1.0, dens=8):
    k = 0; t = a
    while t < b - 1e-6: r = CH[int((t - a) / 2) % 4][0]; pat = (0, 0, 12, 0, 0, 3 if r == 38 else 0, 0, 12)[k % 8]; add(ms_, bass(r + pat, 2 / dens * .82), t, .30 * g); k += 1; t = a + k * 2 / dens
def chords(a, b, g, f): [add(ms_, f(CH[i % 4][1], 2.0), a + 2 * i, g) for i in range(int(round((b - a) / 2)))]
# mocked: low, prowling
for i in range(5): add(dr, TB, 2.0 * i, .55 if i < 4 else .8); add(dr, TB, 2.0 * i + .75, .3)
for i in range(4): add(ms_, bass(26, 1.9), 2 * i, .30)
drums(8.5, 10, 2, .8); add(ms_, bass(26, 3.4), 12.5, .12)
# training: builds
drums(16.5, 20.5, 1, .9); riff(16.5, 20.5, .7); chords(16.5, 20.5, .035, pad); drums(20.5, 24.5, 2, 1.0); riff(20.5, 28.5, .95); chords(20.5, 28.5, .05, pad); drums(24.5, 28.5, 2, 1.05); drums(28.5, 31.5, 3, 1.05); riff(28.5, 31.5, 1.1); chords(28.5, 30.5, .10, brass)
for i in range(12): add(dr, SN, 31.5 + i * .125 / (1 + i / 12), .14 + .03 * i)
t_ = tt(2.4); add(ms_, flt(rng.normal(size=len(t_)), [500, 5000], 'bandpass') * (t_ / 2.4) ** 3, 30.1, .28)
add(dr, TB, 32.5, 1.2); add(ms_, bass(26, 2.2), 32.6, .16)
# my turn
add(dr, TB, 35.0, 1.2); add(ms_, brass((50, 57, 62), 1.9), 35.0, .20); [add(dr, TA, 36 + .25 * i, .35 + .1 * i) for i in range(4)]
for i in range(3): add(dr, TB, 37 + 1.25 * i, .8); add(ms_, bass(26 + (0, 1, 3)[i], 1.2), 37 + 1.25 * i, .30); add(dr, TA, 37.75 + 1.25 * i, .35)
[add(dr, TA, 40.75 + .125 * i, .3 + .07 * i) for i in range(10)]
# the real game
drums(42, 48, 3, 1.15); riff(42, 48, 1.25); chords(42, 48, .17, brass)
[add(dr, TA, 48 + .125 * i, .3 + .1 * i) for i in range(7)]; add(ms_, bass(26, 2.2), 49.35, .16); add(dr, TB, 51.66, 1.4)
# silence, then the crowd stands up
add(ms_, pad((50, 57, 62), 2.4), 51.9, .06); UP = [(34, (58, 62, 65, 70)), (41, (57, 60, 65, 69)), (36, (55, 60, 64, 67)), (38, (57, 62, 65, 69)), (34, (58, 62, 65, 70))]; drums(54, 60, 2, .85)
for i, (r, c) in enumerate(UP): add(ms_, bass(r, 1.95), 54 + 2 * i, .26 * (1 if i < 3 else .6)); add(ms_, pad(c, 2.3), 54 + 2 * i, .09); i < 3 and add(ms_, brass(c, 2.0), 54 + 2 * i, .13)
add(dr, TB, 60, 1.1)
mus = np.tanh(1.15 * dr) * .42 + ms_ * .85; mus *= env([(0, .42), (8.4, .42), (8.6, .75), (12.4, .75), (16.4, .75), (21, .62), (24.5, .62), (25, .8), (32, .85), (41, .8), (41.6, .5), (49, .5), (54, .8), (60, .8), (61, .7), (63.2, .4), (64, 0)])
e = np.abs(fx); w = int(.05 * SR); from scipy.ndimage import maximum_filter1d, uniform_filter1d
duck = 1 - .45 * np.clip(uniform_filter1d(maximum_filter1d(e, w), w) / .5, 0, 1)
amb *= 2.3; fx *= 1.3
for a in BLOWS: duck = duck * np.interp(T, [a - .14, a - .02, a + .16, a + .34], [1, .12, .18, 1])   # the drums leave room for the glove
room = np.zeros(n); src = fx + .5 * dr * .3
for d, g in ((.031, .20), (.047, .17), (.071, .13), (.113, .10), (.163, .07)): j = int(d * SR); room[j:] += src[:-j] * g   # arena slap-back
room = flt(room, 3200, 'lowpass'); end = np.minimum(1, np.minimum(T / .02, (DUR - T) / .5)); mid = mus * duck + fx + amb * (1 - .3 * (1 - duck)); wide = .5 * room + .3 * np.roll(amb, 911) + .10 * flt(mus, 700, 'highpass')
st = np.stack([(mid + wide) * end, (mid - .6 * wide + .4 * room) * end], 1); st = np.tanh(st * 1.05); st *= .84 / np.abs(st).max()
with wave.open(sys.argv[2], 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((st * 32767).astype(np.int16).tobytes())
r = np.sqrt(np.mean(st[:n // 24000 * 24000].reshape(-1, 24000, 2) ** 2, (1, 2))); print('rms dB per 0.5 s:', ' '.join(f'{20 * np.log10(x + 1e-9):.0f}' for x in r)); L = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); print('music', round(L(mus), 1), 'effects', round(L(fx), 1), 'crowd', round(L(amb), 1))
for a, b in ((0, 8), (8.5, 12), (17, 20), (21, 24.5), (42, 48), (54, 60)): q = slice(int(a * SR), int(b * SR)); print(f'{a}-{b}s: music {L((mus * duck)[q]):.1f} effects {L(fx[q]):.1f} crowd {L(amb[q]):.1f}')
