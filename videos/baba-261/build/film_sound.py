"""Full sound of baba-261: user's voice (only pauses moved), original music, and real recorded effects (no synthesized effects).
python3 film_sound.py <voice.wav> <sfx dir> <out.wav>   (effects: vidIQ sound library, not in the repo; names are in the cue list below)"""
import sys, re, ast, os, subprocess
from sound import *
from scipy.ndimage import uniform_filter1d
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'film.py')).read(); VOICE = ast.literal_eval(re.search(r'^VOICE = (\[.*?\])$', src, re.S | re.M).group(1)); DUR = 64.0; n = int(DUR * SR); T = np.arange(n) / SR; D = sys.argv[2]


def env(pts): return np.interp(T, [p[0] for p in pts], [p[1] for p in pts])
def rec(name): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/{name}.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def fade(s, a=.01, b=.06): s = s.copy(); a = int(a * SR); b = int(b * SR); s[:a] *= np.linspace(0, 1, a); s[-b:] *= np.linspace(1, 0, b); return s
def cut(name, a=0, b=None, fi=.01, fo=.06): s = rec(name); return fade(s[int(a * SR):int(b * SR) if b else None], fi, fo)
def loop(name, x=1.0):
    s = rec(name)[int(.2 * SR):-int(.2 * SR)]; f = int(x * SR); r = np.sqrt(np.linspace(0, 1, f)); out = np.zeros(n + len(s)); j = 0
    while j < n: p = s.copy(); p[:f] *= r if j else 1; p[-f:] *= r[::-1]; out[j:j + len(p)] += p; j += len(s) - f
    return out[:n]
fx = np.zeros(n)
def put(s, at, g): j = int(at * SR); q = min(len(s), n - j); fx[j:j + q] += s[:q] / np.abs(s).max() * g   # g = peak
def hits(name, k, L=.42):
    """The k loudest separate steps of a recording, in time order."""
    s = rec(name); e = np.abs(s).copy(); o = []
    while len(o) < k and e.max() > .05: i = int(e.argmax()); o.append(i); e[max(0, i - int(.3 * SR)):i + int(.3 * SR)] = 0
    return [fade(s[max(0, i - int(.05 * SR)):i + int(L * SR)], .01, .15) for i in sorted(o)]
def steps(name, k, times, g): S = hits(name, k); [put(S[i % len(S)], at - .05, g * (1, .8, .92, .85)[i % 4]) for i, at in enumerate(times)]


v = level(load(sys.argv[1]), -18); voice = np.zeros(n)
for a, b, at in VOICE: s = fade(v[int(a * SR):int(b * SR)], .02, .02); j = int(at * SR); q = min(len(s), n - j); voice[j:j + q] += s[:q]
wet = env([(0, 1), (6.5, 1), (7, 0), (18.3, 0), (18.4, .9), (19.2, .9), (19.35, 0), (41.8, 0), (43, 1), (50.5, 1), (51, .55), (56, .4), (59, .3), (62.5, .2), (64, 0)])
bed = level(loop('rain1'), -35) * wet + level(loop('rain2'), -44) * env([(0, 0), (22.3, 0), (22.8, 1), (30.4, 1), (30.8, 0)]) + level(loop('birds'), -44) * env([(0, 0), (14.4, 0), (15, 1), (18.2, 1), (18.4, 0), (30.6, 0), (31.2, 1), (40, 1), (40.6, 0)]) + level(loop('crickets'), -45) * env([(0, 0), (19.2, 0), (19.5, 1), (22.2, 1), (22.6, 0)])
put(cut('fly2', 0, 1.9, .05, 1.2), .05, .05); put(cut('thunder', .9, 3.4, .1, 1.2), 1.9, .10)      # fallen bike's wheel, far thunder
put(cut('fly1'), 4.6, .20); put(cut('wheel2', .8), 4.75, .20)                                       # rivals ride past
put(cut('shopbell', fo=.5), 6.75, .07); steps('walk', 6, (10.23, 10.85), .13)
put(cut('bus', 2.4, 5.95, .3, .5), 14.5, .22); steps('walk', 6, (16.37, 17.28, 17.93), .14); steps('puddle1', 5, (18.45, 18.98), .15); steps('walk', 6, (19.5, 20.03, 20.56, 21.08, 21.61, 22.14), .13)
put(cut('chalk1'), 23.15, .10); steps('floor', 6, (24.13, 24.95), .09); steps('floor', 6, (27.15, 27.54, 27.96, 28.45), .08); put(cut('bell', 0, 1.0, .005, .3), 28.6, .09)
steps('dirt', 6, (30.99, 31.27, 31.56), .11); put(cut('fly2', 0, 1.3, .1, .2), 30.8, .045); put(cut('fall', .9), 32.17, .30); put(cut('clatter'), 32.22, .16); put(cut('slide', 0, 1.2, .01, .6), 32.3, .08)
put(cut('cloth', .2, 1.5, .05, .4), 35.95, .07); put(cut('air'), 40.9, .07); put(cut('thunder', .9, 4.2, .1, 1.5), 42.3, .22); put(cut('cloth', .2, 1.5, .05, .4), 44.2, .08)
put(cut('gear'), 45.85, .16); put(cut('wheel2', .8), 47.75, .18); put(cut('cheer1', fo=.4), 52.2, .22); put(cut('cheer3', fo=.4), 52.85, .15); put(cut('cheer2', fo=.5), 53.7, .10)
steps('puddle1', 5, (54.0, 54.6), .10); put(cut('cloth', .2, 1.8, .05, .6), 54.75, .08); steps('puddle1', 5, [56.3 + .806 * i for i in range(1, 5)], .07); put(cut('click'), 62.08, .10)
m = level(music(n), -30) * env([(0, .25), (6, .3), (7, .9), (32, 1), (32.4, .35), (36, .5), (40.5, .8), (43.5, .8), (45.8, 1.35), (52, 1.6), (56, 1.25), (60, 1.1), (62.2, 1), (64, 0)])
t = uniform_filter1d(np.abs(voice), 14400, mode='constant'); duck = 1 - .5 * np.clip(t / .05, 0, 1)
side = np.roll(bed, 337) * .25; mid = voice + (bed + m) * duck + fx * (1 - .35 * np.clip(t / .05, 0, 1)); end = np.minimum(1, np.minimum(T / .1, (DUR - T) / .5)); st = np.stack([(mid + side) * end, (mid - side) * end], 1); pk = np.abs(st).max(); st *= min(1, .84 / pk)
print('peak', round(pk, 3), 'voice', round(np.abs(voice).max(), 3), 'effects', round(np.abs(fx).max(), 3))
with wave.open(sys.argv[3], 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
