"""Lays the 3D shots, weather, dust, text, logos and the follow card together.  python3 film3.py stills <dir> t ... | render <out.mp4> <a> <b>
Needs SHOTS=<out dir of shots3.py>, BRAND, PLATES (as ../build/pit_film.py, whose text, timing, logo and card code is used here)."""
import os, sys, json, functools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../build')
import pit_film as V; from pit_film import *
from PIL import Image as PI
from scipy.ndimage import gaussian_filter
SH = os.environ['SHOTS']; big = V.big
@functools.lru_cache(6)
def plate(n): return np.asarray(PI.open(f'{SH}/{n}/plate.png').convert('RGB').resize((W, H) if not crop(n) else (W, round((crop(n)[1] - crop(n)[0]) * H)), PI.LANCZOS))
@functools.lru_cache(40)
def crop(n): d = f'{SH}/{n}'; j = next(x for x in sorted(os.listdir(d)) if x.endswith('.json')); return json.load(open(f'{d}/{j}'))['crop']
def soft(r, p, le, ri, to, bo, d=170):
    """A cast shadow that runs out of the rendered part fades out there instead of ending in a straight line; people and stones keep their edge."""
    q = (r + 6) / (p + 6); lo, hi = q.min(-1), q.max(-1); sh = gaussian_filter(((hi < 1.03) & (lo > .28) & (hi - lo < .16)).astype(np.float32), 5); sh = np.clip((sh - .55) / .35, 0, 1); h, w = sh.shape; X = np.full(w, d, np.float32); Y = np.full(h, d, np.float32); a, b = np.arange(w), np.arange(h)
    if le: X = np.minimum(X, a)
    if ri: X = np.minimum(X, w - 1 - a)
    if to: Y = np.minimum(Y, b)
    if bo: Y = np.minimum(Y, h - 1 - b)
    k = np.clip(np.minimum(X[None], Y[:, None]) / d, 0, 1); return 1 - sh * (1 - k * k * (3 - 2 * k))
@functools.lru_cache(4)
def pic(n, f):
    """Picture of shot n at film frame f: where the new render differs from the still plate it wins, elsewhere the plate stays, so rock never flickers."""
    d = f'{SH}/{n}'; j = json.load(open(f'{d}/{f:05d}.json')); im = PI.open(f'{d}/{f:05d}.png').convert('RGB')
    if j['box'] is None: return np.asarray(im.resize((W, H), PI.LANCZOS)), j
    b = plate(n).copy(); y0 = round(j['crop'][0] * H) if j['crop'] else 0; bx = j['box']; x, y = round(bx[0] * W), round(bx[1] * H) - y0; r = np.asarray(im).astype(np.float32); h, w = min(r.shape[0], b.shape[0] - y), min(r.shape[1], b.shape[1] - x); r = r[:h, :w]; p = b[y:y + h, x:x + w].astype(np.float32)
    m = gaussian_filter(np.abs(r - p).max(-1), 2.0); m = np.clip((m - 5) / 8, 0, 1); m = gaussian_filter(m, 1.2); e = np.ones((h, w), np.float32); k = np.linspace(0, 1, 14); x and np.multiply(e[:, :14], k, e[:, :14]); y and np.multiply(e[:14], k[:, None], e[:14]); x + w < b.shape[1] and np.multiply(e[:, -14:], k[::-1], e[:, -14:]); y + h < b.shape[0] and np.multiply(e[-14:], k[::-1][:, None], e[-14:]); m = (m * e * soft(r, p, x > 0, x + w < b.shape[1] - 1, y > 0, y + h < b.shape[0] - 1))[..., None]; b[y:y + h, x:x + w] = (p * (1 - m) + r * m + .5).astype(np.uint8); return b, j
def fnum(n, t, t0, ev=1): a = sorted(int(x[:5]) for x in os.listdir(f'{SH}/{n}') if x[0].isdigit() and x.endswith('.json')); f = int(round(t * FPS)); f = max(a[0], min(a[-1], f)); return f if ev == 1 else a[0] + (f - a[0]) // ev * ev
def show(c, n, A, z=1.0, cx=540, cy=960, dx=0, dy=0, rot=0):
    """The shot with a gentle push of the finished picture (z) and shake; leaves the canvas in picture coordinates."""
    a, j = pic(n, fnum(n, A, 0)); z *= 1.012 + (abs(dx) + abs(dy)) / 700; c.translate(cx + dx, cy + dy); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy); c.drawImage(img(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])), 0, 0, SO); return j
def flat(c, f): c.save(); c.resetMatrix(); f(); c.restore()
def dustp(c, x, y, u, s=1.0, seed=1, v=(206, 184, 156), a=105, n=9, life=1.1, up=60):
    if not 0 <= u < life: return
    r = random.Random(seed); k = u / life
    for i in range(n): q = r.uniform(-1, 1); R_ = s * (34 + 95 * (1 - (1 - k) ** 2)) * r.uniform(.6, 1.2); c.drawCircle(x + q * s * (60 + 210 * (1 - (1 - k) ** 2.4)), y - s * up * r.random() * (1 - (1 - k) ** 2) - 6, R_, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x + q * s * (60 + 210 * (1 - (1 - k) ** 2.4)), y - s * up * .5 * k), R_ * 1.15, [skia.Color(*v, int(a * (1 - k) ** 1.5 * r.uniform(.5, 1))), skia.Color(*v, 0)])))
def beam(c, A, x0, x1, y1, w0, w1, a=34, v=(255, 236, 200)):
    """Sunlight in dusty air, with floating motes."""
    p = skia.Path(); p.moveTo(x0 - w0, -20); p.lineTo(x0 + w0, -20); p.lineTo(x1 + w1, y1); p.lineTo(x1 - w1, y1); p.close(); c.drawPath(p, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 46), Shader=skia.GradientShader.MakeLinear([(0, 0), (0, y1)], [skia.Color(*v, a), skia.Color(*v, int(a * .15))]))); r = random.Random(5)
    for i in range(34): k = (r.random() + A * r.uniform(.008, .03)) % 1; x = lerp(x0, x1, k) + r.uniform(-1, 1) * lerp(w0, w1, k) + 14 * math.sin(A * r.uniform(.3, .9) + i); c.drawCircle(x, k * y1, r.uniform(1.2, 3.2), fill((255, 244, 220), int(90 * r.random() * math.sin(math.pi * k)), 1))
def wet(c, A, n=150, a=95): flat(c, lambda: rain(c, A, n, a=a))
def push(t, T, a=.05, b=0.0): return 1 + b + a * t / T
def s01(c, t, T, A): show(c, 's01', A); flat(c, lambda: big(c, '3 MEN.|*1 PIT.*', t, -.2, T, 300, 150, slam=False))
def s02(c, t, T, A):
    z = push(t, T, .045); j = show(c, 's02', A, z, 160, 800); beam(c, A, 700, 460, 1500, 150, 430, 30); flat(c, lambda: big(c, 'WHO|*GETS OUT?*', t, 0, T, 380, 132))
    for (x, y), n, a, v in zip(j['tags'], ('TALENT', 'MOTIVATION', 'DISCIPLINE'), (.5, 1.0, 1.5), (GOLD, BLUE, GREEN)): X = 160 + (x * W - 160) * z * 1.012; Y = 800 + (y * H - 800) * z * 1.012; w = 36; tag(c, n, t, a, min(max(X, 150), 850), Y - 118 - (24 if n == 'MOTIVATION' else 0), v, w)
def s03(c, t, T, A):
    up, land = .77, 2.0; s = shake(t, land, 34, .45); show(c, 's03', A, push(t, T, .03), 480, 1300, s['dx'], s['dy']); beam(c, A, 640, 430, 1550, 120, 420, 26); dustp(c, 400, 1590, t - up, .8, 2); dustp(c, 520, 1600, t - land, 1.7, 5, a=150, n=16); flat(c, lambda: (big(c, 'DAY 1.', t, 0, .8, 380, 150), quote(c, '"EASY."', t, .1, 1.0, 507, 590, 84), big(c, '*NOPE.*', t, land, T, 420, 160)))
def s04(c, t, T, A):
    e = 2.05; s = shake(t, e, 24, .35); show(c, 's04', A, push(t, T, .03), 640, 1100, s['dx'], s['dy']); beam(c, A, 560, 380, 1500, 130, 420, 24); [dustp(c, x, 1420, t - q, .45, i, a=70, n=5) for i, (q, x) in enumerate(((.22, 180), (.45, 330), (.68, 480), (.9, 600)))]; dustp(c, 700, 1400, t - e, 1.2, 8, a=130, n=12); flat(c, lambda: (quote(c, '"LET\'S GOOO!"', t, 0, 1.45, 480, 520, 84), big(c, '*NOPE.*', t, e, T, 420, 160)))
def hitdust(c, t, hits, x, y, s=.7, v=(206, 184, 156)): [dustp(c, x, y, t - h, s, i + 3, v, 120, 7, .7, 90) for i, h in enumerate(hits)]
def last(t, hits, a=11): h = [q for q in hits if t >= q - 1e-6]; return shake(t, h[-1], a, .2) if h else dict(dx=0, dy=0)
def s05(c, t, T, A): h = (.5, 1.0, 1.5); s = last(t, h, 14); show(c, 's05', A, push(t, T, .07), 640, 980, s['dx'], s['dy']); hitdust(c, t, h, 730, 1080); flat(c, lambda: big(c, 'ONE|*STEP.*', t, 0, T, 290, 108))
def s06(c, t, T, A): show(c, 's06', A, push(t, T, .04), 600, 1000); beam(c, A, 420, 300, 1500, 130, 380, 24); flat(c, lambda: quote(c, '"ONE STEP? HAHA!"', t, .1, T, 507, 500, 74))
LOWS = [('s07c', 16.5), ('s07d', 18.25), ('s07e', 18.75), ('s07f', 19.25), ('s07g', 19.75)]
def s07(c, t, T, A):
    c.drawPaint(fill((9, 8, 8)))
    def stripe(n, y0, h, i, u, z=1.0, s=None, ev=1):
        if u < 0:                                                                          # waiting in the dark until its moment
            a, _ = pic(n, 0 + fnum(n, 0, 0)); c.save(); c.clipRect(skia.Rect(0, y0, W, y0 + h)); c.translate(0, y0); c.drawImage(img(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])), 0, 0, SO); c.drawRect(skia.Rect(0, 0, W, h), fill((6, 6, 9), 205)); c.restore(); return
        k = 1 - (1 - min(1, u / .16)) ** 3; a, _ = pic(n, fnum(n, A, 0, ev)); c.save(); c.translate((1 - k) * (1080 if i % 2 else -1080), 0); c.clipRect(skia.Rect(0, y0, W, y0 + h)); s and c.translate(s['dx'], s['dy']); py = 0 if i == 2 else h / 2; c.translate(540, y0 + py); c.scale(z, z); c.translate(-540, -py); c.drawImage(img(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])), 0, 0, SO); c.restore()
    stripe('s07a', 0, 560, 0, t, 1.03 + .03 * t / T, None, 2); stripe('s07b', 560, 400, 1, t - .75, 1.03 + .03 * t / T, None, 2); hits = [2.5 + .5 * i for i in range(7)]; n, t0 = [q for q in LOWS if A >= q[1] - 1e-6][-1] if t >= 1.5 else LOWS[0]; s = last(t, hits, 12); stripe(n, 960, 960, 2, t - 1.5, 1.04 + .05 * (A - t0), s); t >= 1.5 and hitdust(c, t, hits[:-1], 640, 1560, .6)
    c.drawRect(skia.Rect(0, 554, W, 566), fill((9, 8, 8))); c.drawRect(skia.Rect(0, 954, W, 966), fill((9, 8, 8))); dy = 2 if t < 3 else min(46, int(2 + 44 * ease(K(t, 3, 2.4))))
    if t > .15: quote(c, '"TOMORROW."', t, .15, T, 712, 300, 56)
    if t > .9: quote(c, '"NOT IN THE MOOD."', t, .9, T, 292, 680, 44)
    if t > 1.5: big(c, 'ONE|MORE|*STEP.*', t, 1.6, 3.0, 1060, 88, x=205)
    if t >= 3: big(c, f'DAY|*{dy}*', 1, 0, 9, 1070, 118, x=200)
COLD = (150, 164, 190)
def s08(c, t, T, A):
    if t < 1.1: s = shake(t, 1.0, 22, .3) if t >= 1.0 else last(t, (.5,), 12); show(c, 's08a', A, push(t, 1.1, .05), 560, 980, s['dx'], s['dy']); hitdust(c, t, (.5,), 660, 1010, .6, COLD); dustp(c, 540, 1130, t - 1.0, .9, 4, COLD, 140, 10); wet(c, A, 170, 105); flat(c, lambda: big(c, 'DAY *47.*', t, 0, 1.0, 420, 150))
    elif t < 1.85: u = t - 1.1; show(c, 's08b', A, 1 + .10 * u, 540, 900, 3 * math.sin(A * 60), 3 * math.cos(A * 47), -3 * u); wet(c, A, 120, 90)
    else: land = 2.35; s = shake(t, land, 56, .6); show(c, 's08c', A, 1.02, 480, 1250, s['dx'], s['dy']); dustp(c, 380, 1270, t - land, 2.0, 9, (132, 136, 150), 150, 18, 1.3); wet(c, A, 160, 105)
def s09(c, t, T, A): show(c, 's09', A, push(t, T, .05), 520, 1000); wet(c, A, 150, 100); flat(c, lambda: (big(c, 'HE FELL.', t, 0, 1.0, 420, 150), quote(c, '"TOLD YOU. HAHA!"', t, 1.0, T, 480, 500, 72)))
def s10(c, t, T, A):
    if t < 1: show(c, 's10a', A, push(t, 1, .06), 620, 1100); dustp(c, 780, 1250, t - .48, .5, 3, a=80, n=5); flat(c, lambda: big(c, 'DAY|*48.*', t, 0, 1.0, 395, 104, x=180))
    else: h = (1.5, 2.0); s = last(t, h, 20); show(c, 's10b', A, push(t - 1, 1.5, .08), 640, 960, s['dx'], s['dy']); hitdust(c, t, h, 730, 1010, .8); flat(c, lambda: big(c, 'HE CUT IT|*AGAIN.*', t, 1.0, T, 292, 112))
SH11 = [('s11a', 55, (.5,), 660, 1000, .7), ('s11b', 63, (0, .5), 630, 700, .5), ('s11c', 74, (0, .5), 660, 1010, .7), ('s11d', 86, (0, .5), 640, 1090, .5), ('s11e', 98, (0, .5), 660, 1080, .6)]
def s11(c, t, T, A):
    i = min(4, int(t + 1e-6)); u = t - i; n, d, h, x, y, s_ = SH11[i]; d += int(u >= .5); s = last(u, h, 17); show(c, n, A, 1 + .07 * u, 580, 900, s['dx'], s['dy']); hitdust(c, u, h, x, y, s_, COLD if i == 2 else (214, 192, 162)); i == 2 and wet(c, A, 110, 80); i > 2 and flat(c, lambda: glow(c, 860, 360, 900, (255, 214, 150), 90 + 20 * i)); flat(c, lambda: big(c, f'DAY *{d + 1}*', 1, 0, 9, 330 if i == 1 else 424, 160))
def sunup(c, x, y, a=1.0): c.drawCircle(x, y, 1500, skia.Paint(BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeRadial((x, y), 1500, [skia.Color(255, 236, 196, int(235 * a)), skia.Color(255, 206, 140, int(120 * a)), skia.Color(255, 170, 90, 0)], [0, .16, 1])))
def s12(c, t, T, A): show(c, 's12', A, 1.10 - .10 * ease(t / T), 520, 1000); flat(c, lambda: (sunup(c, 900, 520, .5), c.drawPaint(fill((255, 246, 224), 225 * (1 - ease(K(t, .05, .9)))))))
def s13(c, t, T, A):
    if t < 1: show(c, 's13a', A, push(t, 1, .06), 420, 1100); flat(c, lambda: big(c, 'TALENT|*WAITED.*', t, 0, 1, 370, 132))
    elif t < 2: show(c, 's13b', A, push(t - 1, 1, .06), 620, 1100); flat(c, lambda: big(c, 'MOTIVATION|*QUIT.*', t, 1, 2, 370, 132))
    else: show(c, 's13c', A, 1.08 - .08 * ease(t - 2), 540, 1000); flat(c, lambda: (sunup(c, 180, 640, .42), big(c, 'DISCIPLINE|*CLIMBED.*', t, 2, T, 370, 132)))
def s14(c, t, T, A):
    j = show(c, 's14', A, 1.10 - .10 * ease(K(t, 0, 2.6)), 540, 700); beam(c, A, 470, 420, 1900, 200, 520, 40); n = len(j['steps']); lit = n * K(t, .15, 1.35)
    for k, (x, y) in enumerate(j['steps']):
        q = min(1, max(0, lit - k)); 
        if q: e = max(0, 1 - (lit - k) / 7); r = 64 * (1 - .72 * k / n); c.drawCircle(x * W, y * H, r * 1.5, skia.Paint(BlendMode=skia.BlendMode.kScreen, Shader=skia.GradientShader.MakeRadial((x * W, y * H), r * 1.5, [skia.Color(255, 190, 96, int((95 + 140 * e) * q)), skia.Color(255, 160, 60, 0)])))
    flat(c, lambda: (big(c, 'THE STEPS ARE|*STILL THERE.*', t, .1, 2.0, 345, 104), big(c, 'YOUR|*TURN.*', t, 2.0, T + .1, 290, 160)))
V.CUTS = [(a, globals()[f.__name__]) for a, f in V.CUTS]
_g = V.grade
V.grade = lambda im, n, *a: _g(im, n, .26, (1.01, 1, .99), .34, 1.3)
if __name__ == '__main__':
    import subprocess
    if sys.argv[1] == 'stills': os.makedirs(sys.argv[2], exist_ok=True); [PI.fromarray(V.frame(int(round(float(x) * FPS)))).save(f'{sys.argv[2]}/{float(x):05.2f}.jpg', quality=90) for x in sys.argv[3:]]
    else:
        out, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=1440:2560:flags=lanczos,unsharp=5:5:.35', '-c:v', 'libx264', '-crf', '20', '-preset', 'fast', '-maxrate', '14M', '-bufsize', '28M', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for n in range(a, b): p.stdin.write(np.ascontiguousarray(V.frame(n)).tobytes())
        p.stdin.close(); sys.exit(p.wait())
