"""The pit: one tall painted world (floor y = 0, rim y = -5600) with a stair of 100 ledges that zigzags up the back wall."""
import os, sys, pitmen
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'then-the-bell-rang', 'build'))   # its film.py, not the one of baba-261
import film as F
from film import *
from pitmen import *
from pitmen import man, sub, step
RIM, WALL = -5600, 640; X0, X1, Y0, Y1 = -1000, 1000, -6900, 760
CACHE = os.environ.get('PLATES', '/tmp')


def ledge(k):   # middle of ledge k (1..100) and walking direction there
    f, j = divmod(k - 1, 20); d = 1 if f % 2 == 0 else -1; return d * (-470 + 49.5 * j), -56 * k, d
def edge(side, y, r=None):   # inner face of the side walls
    q = y / 170; return side * (WALL + 46 * math.sin(q * 1.3 + side) + 26 * math.sin(q * 3.1 + 2 * side) + (120 * max(0, 1 - abs(y - RIM) / 420) ** 2))


def world(c, xa, xb, ya, yb):
    """Vector drawing of the pit in world units."""
    r = random.Random(11); lin = lambda y: max(0, min(1, y / RIM)); shade = lambda y, k=1.0: tuple(v * k for v in mix(mix((34, 40, 64), (92, 108, 142), min(1, lin(y) * 1.5)), (206, 176, 138), max(0, lin(y) - .62) / .38 * .8))
    c.drawRect(skia.Rect(xa, ya, xb, RIM + 20), grad((0, RIM), (0, ya), [C((255, 226, 168)), C((255, 200, 140)), C((126, 178, 220)), C((66, 122, 186))], [0, .16, .55, 1]))
    glow(c, 60, RIM - 500, 1100, (255, 236, 184), 235); c.drawCircle(60, RIM - 520, 150, fill((255, 250, 226), 255, 6))
    for x, y, w in ((-620, -900, 420), (520, -1010, 520), (-200, -1180, 360), (900, -760, 300)): [c.drawOval(skia.Rect.MakeXYWH(x + w * dx - w * .3, RIM + y + dy, w * .6, w * .2), fill((255, 240, 220), 120, 22)) for dx, dy in ((0, 0), (.22, -26), (-.24, 8), (.42, 12))]
    for h, v, a in ((190, (120, 140, 150), .5), (110, (84, 112, 98), 1)): p = [(xa, RIM + 40)] + [(x, RIM - h * (.6 + .4 * math.sin(x / 210 + h)) - 12 * math.sin(x / 47)) for x in range(int(xa), int(xb) + 40, 40)] + [(xb, RIM + 40)]; c.drawPath(pth(p, True), fill(v))
    ys = list(range(RIM, 1, 200)); c.save(); c.clipRect(skia.Rect(xa, RIM, xb, yb)); c.drawRect(skia.Rect(-1100, RIM, 1100, 30), grad((0, RIM), (0, 0), [C(shade(y)) for y in ys], [i / (len(ys) - 1) for i in range(len(ys))]))
    for _ in range(620):   # stones in the back wall
        y = r.uniform(RIM + 60, 0); x = r.uniform(-780, 780); w, h = r.uniform(70, 260), r.uniform(34, 110); k = r.choice([.80, .88, 1.10, 1.2]); n = r.randint(5, 7); p = smooth([(x + w * .5 * math.cos(6.283 * i / n) * r.uniform(.75, 1.1), y + h * .5 * math.sin(6.283 * i / n) * r.uniform(.75, 1.1)) for i in range(n)]); c.drawPath(p, fill(shade(y, k), 150, 3)); c.save(); c.translate(0, -3); c.drawPath(p, stroke(shade(y, 1.35), 2.5, 60)); c.restore()
    for _ in range(90):   # cracks
        x, y = r.uniform(-640, 640), r.uniform(RIM + 100, -60); q = [(x, y)]
        for _k in range(5): x += r.uniform(-46, 46); y += r.uniform(20, 70); q.append((x, y))
        c.drawPath(pth(q), stroke(shade(y, .5), r.uniform(2, 5), 170))
    for i in range(11): y = -500 * i - 260; c.drawPath(smooth([(-800, y + 30), (-300, y - 26), (200, y + 24), (800, y - 18)], False), stroke(shade(y, .72), 30, 90, 14))
    c.restore()
    c.drawRect(skia.Rect(-1100, -8, 1100, yb), grad((0, 0), (0, 420), [C((96, 88, 92)), C((52, 48, 60)), C((18, 18, 28))])); c.drawOval(skia.Rect(-520, 10, 520, 250), fill((150, 146, 150), 110, 60))
    for _ in range(90): x, y = r.uniform(-700, 700), 8 + 330 * r.random() ** 1.6; w = r.uniform(12, 60) * (1 + y / 260); p = smooth([(x - w * .5, y), (x - w * .3, y - w * .36), (x + w * .2, y - w * .42), (x + w * .5, y - w * .05), (x + w * .1, y + w * .10)]); c.drawPath(p, fill(r.choice([(126, 120, 128), (74, 70, 84), (104, 98, 108)]))); c.drawPath(p, stroke((26, 24, 36), 3, 130))
    for side in (-1, 1):   # side walls and the ground around the pit
        f = [(edge(side, y) + side * r.uniform(-18, 18), y) for y in range(RIM, int(yb) + 140, 70)]; w = pth(f + [(side * 40000, yb + 200), (side * 40000, RIM - 10), (side * 900, RIM - 14)], True); hh = [RIM, RIM * .72, RIM * .35, 0, yb]; c.drawPath(w, grad((0, RIM), (0, yb), [C((142, 100, 70)), C((78, 66, 74)), C((36, 38, 58)), C((24, 26, 42)), C((10, 11, 20))], [0, .2, .55, .85, 1])); c.save(); c.clipPath(w, doAntiAlias=True)
        for _ in range(420): y = r.uniform(RIM, yb); x = side * r.uniform(WALL - 60, max(1100, xb)); q = r.uniform(50, 170); k = lin(min(0, y)); c.drawOval(skia.Rect.MakeXYWH(x - q / 2, y, q, q * .5), fill(mix((16, 18, 32), (120, 84, 60), k ** 2) if r.random() < .5 else mix((56, 62, 88), (184, 136, 96), k ** 2), 120, 4))
        c.restore(); c.drawPath(pth(f), stroke(INK, 16)); c.save(); c.translate(-side * 5, -3); c.drawPath(pth(f), grad((0, RIM), (0, 0), [C((255, 220, 170)), C((150, 160, 190)), C((70, 80, 112))]) if 0 else stroke((176, 184, 208), 5, 150)); c.restore()
    for side in (-1, 1): c.drawPath(pth([(side * 540, RIM + 30), (side * 40000, RIM + 60), (side * 40000, RIM - 34), (side * 760, RIM - 30), (side * 600, RIM - 16)], True), fill((78, 128, 66)))
    c.drawPath(pth([(-620, RIM + 18), (620, RIM + 18), (620, RIM - 12), (-620, RIM - 12)], True), fill((88, 140, 72)))
    for _ in range(900): x = r.uniform(xa, xb); b = RIM + (16 if abs(x) < 620 else -20) + r.uniform(-4, 22); L = r.uniform(18, 52); c.drawPath(pth([(x - 5, b), (x + r.uniform(-14, 14), b - L), (x + 5, b)], True), fill(r.choice([(110, 168, 78), (62, 112, 58), (150, 196, 96), (84, 140, 66)])))
    for x, L in ((-560, 420), (-505, 260), (585, 520), (500, 230), (-300, 150), (250, 190)): c.drawPath(smooth([(x, RIM + 10), (x + 16, RIM + L * .4), (x - 12, RIM + L * .7), (x + 8, RIM + L)], False), stroke((70, 52, 40), 7)); [c.drawOval(skia.Rect.MakeXYWH(x + r.uniform(-26, 10), RIM + L * k, 26, 15), fill((92, 146, 74))) for k in (.2, .45, .7, .95)]


def _load(name, make):
    p = f'{CACHE}/{name}.png'
    if not os.path.exists(p): im = make(); q = f'{p}.{os.getpid()}'; im.save(q, skia.kPNG); os.replace(q, p)
    return skia.Image.open(p).convert(skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
@lru_cache(None)
def plate_tall():
    def mk(): s = surf(X1 - X0, Y1 - Y0); c = s.getCanvas(); c.translate(-X0, -Y0); world(c, X0, X1, Y0, Y1); return painterly(s.makeImageSnapshot(), 4, jit=8, passes=((1100, 110, 38, .34), (3200, 58, 17, .36), (3800, 28, 7, .36)))
    return _load('pit_tall', mk)
WZ = .245
@lru_cache(None)
def plate_wide():
    def mk(): s = surf(); c = s.getCanvas(); c.translate(540, 1640); c.scale(WZ, WZ); world(c, -2300, 2300, -6900, 1300); return painterly(s.makeImageSnapshot(), 6, jit=6, passes=((1500, 60, 22, .3), (5200, 26, 8, .34)))
    return _load('pit_wide', mk)


def view(c, z, x, y, dx=0.0, dy=0.0, rot=0.0):
    """Camera: world point (x, y) in the middle of the frame."""
    hw = 540 / z; x = max(X0 + hw + 20, min(X1 - hw - 20, x)) if hw < 960 else 0; y = max(min(y, Y1 - 960 / z - 20), Y0 + 960 / z + 20); c.translate(540 + dx, 960 + dy); c.rotate(rot); c.scale(z, z); c.translate(-x, -y); c.drawImage(plate_tall(), X0, Y0, SO)
def stairs(c, n, last=1.0, skip=()):
    m = c.getTotalMatrix()
    for k in range(1, n + 1):
        x, y, d = ledge(k); sy = m.mapXY(x, y).y()
        if -80 < sy < H + 80 and k not in skip: step(c, x, y, 56, d, last if k == n else 1.0)
MOODS = {'day': None, 'dusk': ((255, 186, 140), .62), 'night': ((86, 112, 190), .85), 'storm': ((74, 92, 150), .95), 'dawn': ((255, 222, 200), .55)}
def mood(c, name):
    if MOODS[name]: v, k = MOODS[name]; p = skia.Paint(Color=C(mix((255, 255, 255), v, k))); p.setBlendMode(M.kModulate); c.save(); c.resetMatrix(); c.drawPaint(p); c.restore()
def shaft(c, t, a=70, v=(220, 232, 255), x=560, w=300):
    c.save(); c.resetMatrix(); cone(c, x + 40, -200, x - 40, 1900, w * .55, w * 1.5, v, a, 46); r = random.Random(8)
    for i in range(46): px = x + r.uniform(-1.4, 1.4) * w + 26 * math.sin(t * .8 + i); py = (r.uniform(0, H) + t * r.uniform(12, 40)) % H; c.drawCircle(px, py, r.uniform(1.2, 3.4), fill((255, 250, 230), r.uniform(40, 150) * min(1, a / 60)))
    c.restore()
TINT = dict(day=(244, 246, 252), dusk=(246, 206, 180), night=(178, 192, 232), storm=(176, 190, 230), dawn=(255, 244, 232))
def actors(c, draw, m='day', sh=(), lx=560, ly=300, dim=.30, a=46): return cast(c, draw, TINT[m], (lx, ly, 1900, (255, 236, 200) if m != 'night' else (190, 210, 255), a), dim, sh)


def chips(c, x, y, u, s=1.0, seed=1, n=16):
    """Sparks and stone chips from a blow."""
    if not 0 <= u < .7: return
    r = random.Random(seed)
    if u < .14: k = 1 - u / .14; glow(c, x, y, 190 * s, (255, 206, 120), 230 * k); [c.drawLine(x + 14 * s * math.cos(a), y + 14 * s * math.sin(a), x + (50 + 60 * (1 - k)) * s * math.cos(a), y + (50 + 60 * (1 - k)) * s * math.sin(a), stroke((255, 240, 190), 6 * s * k + 1)) for a in (3.4, 3.9, 4.4, 4.9, 5.5, 2.9)]
    for _ in range(n): a = r.uniform(3.3, 6.1); v = r.uniform(160, 620) * s; q = r.uniform(3, 10) * s; px, py = x + math.cos(a) * v * u, y + math.sin(a) * v * u + 1100 * s * u * u; c.save(); c.translate(px, py); c.rotate(r.uniform(0, 360) + 500 * u); p = pth([(-q, -q * .5), (q * .6, -q * .7), (q, q * .5), (-q * .5, q * .7)], True); c.drawPath(p, stroke(INK, 2.5 * s)); c.drawPath(p, fill(r.choice([(196, 206, 226), (132, 142, 168)]))); c.restore()
def puff(c, x, y, u, w=200, seed=3, v=(190, 186, 190)):
    if not 0 < u < 1.3: return
    r = random.Random(seed); [c.drawCircle(x + s_ * (20 + w * r.uniform(.3, 1.2) * (1 - math.exp(-3.4 * u))), y - r.uniform(0, 110) * u, r.uniform(16, 56) * (.5 + u), fill(v, 105 * (1 - u / 1.3), 13)) for _ in range(12) for s_ in (1, -1)]
