"""Key frames for baba-261. Every scene is a function of t (seconds) -> RGB array. python3 scenes.py <outdir> [names]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
from functools import lru_cache
M = skia.BlendMode; SO = skia.SamplingOptions(skia.FilterMode.kLinear)
GY = 1300  # road contact line of the hero


def ridge(c, y, amp, col, seed, w, step=60, close=H):
    r = random.Random(seed); f = [(r.uniform(.5, 1), r.randint(1, 5), r.uniform(0, 6.28)) for _ in range(5)]
    pts = [(x, y - amp * sum(a * math.sin(2 * math.pi * k * x / w + p) / k ** .6 for a, k, p in f) / 2) for x in range(0, w + 1, step)]
    p = smooth(pts, False); p.lineTo(w, close); p.lineTo(0, close); p.close(); c.drawPath(p, col)


def pine(c, x, y, h, v):
    p = skia.Path(); p.moveTo(x, y - h); n = 7
    for s in (1, -1):
        pts = [(x + s * h * .20 * (i / n) * (1 if i % 2 else .62), y - h + h * .95 * i / n) for i in range(1, n + 1)]
        for q in (pts if s == 1 else pts[::-1]): p.lineTo(*q)
    p.close(); c.drawPath(p, fill(v))


@lru_cache(None)
def night_far():
    w = 1600; s = surf(w, H); c = s.getCanvas(); c.drawPaint(grad((0, 0), (0, 1150), [C((12, 19, 44)), C((26, 45, 88)), C((66, 98, 150)), C((112, 142, 186))], [0, .45, .85, 1])); r = random.Random(4)
    for _ in range(34): x, y = r.uniform(0, w), r.uniform(60, 700); [c.drawOval(skia.Rect.MakeXYWH(x + ox - 260, y - 50, 520, r.uniform(60, 130)), fill(r.choice([(28, 44, 82), (14, 22, 48), (40, 60, 100)]), 90, 34)) for ox in (-w, 0, w)]
    ridge(c, 870, 130, grad((0, 700), (0, 1100), [C((44, 68, 114)), C((84, 114, 160))]), 2, w); ridge(c, 985, 90, grad((0, 880), (0, 1130), [C((28, 46, 84)), C((62, 90, 136))]), 7, w)
    for _ in range(170):  # town lights
        x, y = r.uniform(0, w), 1085 - abs(r.gauss(0, 34)); v = r.choice([(255, 214, 150), (255, 236, 200), (170, 206, 255)]); c.drawCircle(x, y, r.uniform(1.5, 4.5), fill(v, r.uniform(90, 230)))
    return painterly(s.makeImageSnapshot(), 5, True)


@lru_cache(None)
def night_mid():
    """Transparent mid layer: pines + guard rail + lamp posts (period 1620)."""
    w = 1620; s = surf(w, H); c = s.getCanvas(); c.clear(0); r = random.Random(12)
    for _ in range(46): x = r.uniform(0, w); hh = r.uniform(150, 430); v = r.choice([(10, 18, 38), (14, 25, 50), (18, 32, 60)]); [pine(c, x + o, 1130, hh, v) for o in (-w, 0, w)]
    a = skia.Rect(0, 1095, w, 1160); c.drawRect(a, fill((13, 21, 42)))
    for x in range(0, w, 135): c.drawRect(skia.Rect.MakeXYWH(x, 1062, 14, 84), fill((40, 50, 74)))
    c.drawRect(skia.Rect(0, 1064, w, 1098), grad((0, 1064), (0, 1098), [C((126, 142, 172)), C((74, 88, 118)), C((44, 54, 80))]))
    for x in (420, 1230):
        c.drawPath(smooth([(x, 1140), (x, 620), (x + 14, 500), (x + 90, 462), (x + 190, 462)], False), stroke((9, 13, 27), 17)); c.drawPath(smooth([(x + 3, 1140), (x + 3, 620), (x + 17, 503), (x + 92, 466)], False), stroke((62, 78, 110), 4))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 150, 452, 120, 22), 10, 10), fill((12, 16, 30)))
    return s.makeImageSnapshot()


@lru_cache(None)
def soft(name, sg):
    """Horizontally motion-blurred seamless copy of a tile."""
    im = globals()[name](); w = im.width(); big = surf(w * 3, H); p = skia.Paint(); p.setImageFilter(skia.ImageFilters.Blur(sg, .1)); q = surf(w * 3, H); [q.getCanvas().drawImage(im, i * w, 0) for i in range(3)]; big.getCanvas().drawImage(q.makeImageSnapshot(), 0, 0, SO, p); s = surf(w, H); s.getCanvas().drawImage(big.makeImageSnapshot(), -w, 0); return s.makeImageSnapshot()


@lru_cache(None)
def road(warm=0):
    w = 1620; s = surf(w, H); c = s.getCanvas(); c.clear(0); c.clipRect(skia.Rect(0, 1140, w, H)); c.drawPaint(grad((0, 1140), (0, H), [C((66, 88, 132)), C((42, 58, 96)), C((18, 26, 50))], [0, .3, 1])); r = random.Random(8)
    for _ in range(90):  # wet sheen
        x, y = r.uniform(0, w), 1150 + 720 * r.random() ** 1.4; L = r.uniform(120, 420); v = r.choice([(92, 120, 168), (60, 82, 126), (16, 24, 46)]); [c.drawOval(skia.Rect.MakeXYWH(x + o - L / 2, y, L, r.uniform(4, 16)), fill(v, 80, 6)) for o in (-w, 0, w)]
    im = painterly(s.makeImageSnapshot(), 9, True, ((1500, 260, 26, .3), (3600, 150, 9, .32)), 0, 7); s = surf(w, H); c = s.getCanvas(); c.clear(0); c.clipRect(skia.Rect(0, 1140, w, H)); c.drawImage(im, 0, 0)
    c.drawRect(skia.Rect(0, 1140, w, 1152), fill((150, 168, 200), 170))
    for x in range(0, w, 540): c.drawPath(pth([(x + 40, 1545), (x + 330, 1545), (x + 300, 1580), (x + 0, 1580)], True), fill((206, 214, 230), 165))
    return s.makeImageSnapshot()


def tile(c, im, off, paint=None):
    w = im.width(); x = -(off % w)
    while x < W: c.drawImage(im, x, 0, SO, paint); x += w


def lamps(c, off, per=810, x0=420):
    x = x0 + 210 - (off % per); out = []
    while x < W + 700:
        if x > -700:
            p = skia.Path(); p.moveTo(x - 44, 474); p.lineTo(x + 44, 474); p.lineTo(x + 430, 1340); p.lineTo(x - 430, 1340); p.close(); q = grad((0, 474), (0, 1340), [C((190, 212, 255), 92), C((150, 180, 240), 34), C((140, 170, 230), 0)], [0, .5, 1], M.kScreen); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)); c.drawPath(p, q)
            glow(c, x, 478, 260, (176, 204, 255), 190); c.drawOval(skia.Rect(x - 56, 468, x + 56, 488), fill((250, 252, 255))); c.save(); c.translate(x, 1330); c.scale(1, .22); glow(c, 0, 0, 480, (150, 184, 246), 105); c.restore(); out.append(x)
        x += per
    return out


def spray(c, x, y, R, t, seed, a=1.0):
    r = random.Random(seed)
    for i in range(60):
        life = .45; ph = (t / life + r.random()) % 1; an = math.radians(r.uniform(150, 212)); v = r.uniform(180, 620); px = x + math.cos(an) * v * ph * life * 1.5; py = y - 8 - abs(math.sin(an) + .25) * v * ph * life + 420 * (ph * life) ** 2
        if py < y + 14: c.drawCircle(px, py, r.uniform(1.4, 5) * (1 - ph * .5), fill((214, 228, 252), 190 * (1 - ph) * a))
    c.drawOval(skia.Rect(x - 1.5 * R, y - .42 * R, x + .1 * R, y + .05 * R), fill((190, 208, 240), 46 * a, 22))


def race(t, text='NOT TODAY.', gap=None):
    V = 1150; off = V * t; s = surf(); c = s.getCanvas(); tile(c, night_far(), off * .05); tile(c, soft('night_mid', 7), off * .62); c.drawRect(skia.Rect(0, 900, W, 1180), grad((0, 900), (0, 1180), [C((96, 124, 172), 0), C((96, 124, 172), 74)]))
    tile(c, soft('road', 18), off); xs = lamps(c, off * .62); lx = min(xs, key=lambda q: abs(q - 540)) if xs else 540
    k = ease(min(1, max(0, (t - .4) / 4.2))) if gap is None else gap; R = 134
    for ch, x, y, r, st, cad, sd in (('rival', 450 - 500 * k + 8 * math.sin(t * 2.1), 1218, 112, .15, 1.35, 5), ('teen', 120 + 270 * k + 10 * math.sin(t * 1.7), GY, R, .55, 1.65, 3)):
        near = .5 + .5 * math.exp(-((lx - 540) / 420) ** 2)
        im, hd = cast_layer(lambda q: rider(q, ch, x, y, r, t + (0 if ch == 'teen' else .3), cad, 9.5, 0, st), (224, 232, 255), (lx, 470, 1700, (225, 235, 255), 26 * near), .40)
        c.drawOval(skia.Rect(x - r, y - 10, x + 4 * r, y + 20), fill((4, 7, 18), 170, 10)); reflect(c, im, y + 3, .30); spray(c, x, y, r, t, sd); spray(c, x + 2.9 * r, y, r, t, sd + 1, .6); c.drawImage(im, 0, 0)
    rain(c, t, 170, wind=.22)
    if text: say(c, text, hd, 40)
    brand(c); return grade(s.makeImageSnapshot(), int(t * 30), .62)


def ease(u): return .5 - .5 * math.cos(math.pi * max(0, min(1, u)))


def fallen(t=0):
    s = surf(); c = s.getCanvas(); tile(c, night_far(), 300); tile(c, night_mid(), 60); c.drawRect(skia.Rect(0, 900, W, 1180), grad((0, 900), (0, 1180), [C((96, 124, 172), 0), C((96, 124, 172), 74)])); tile(c, road(), 200); lamps(c, 60)
    for x, y, r in ((905, 1172, 30), (985, 1166, 24)):  # riders disappearing up the road
        im, _ = cast_layer(lambda q: rider(q, 'rival', x - r, y, r, .3, spin=True), (60, 76, 116)); c.drawImage(im, 0, 0); glow(c, x - r * .6, y - 2.4 * r, 60, (255, 40, 40), 230); c.drawCircle(x - r * .6, y - 2.4 * r, 5, fill((255, 120, 110)))
    def d(q):
        q.save(); q.translate(545, 1400); q.rotate(-6); q.scale(1, .50); q.skew(-.38, 0); bike(q, 0, 0, 128, 'son', .5, .9); q.restore()
        return person(q, 'teen', 290, 1335, 640, hipo=(-12, 23.5), lean=34, hands=((1, 28), (12.5, 17)), feet=((-32, 0), (13, 0)), elbow=(1, 1), tilt=26, back=0, hoff=(2.2, 2.2), toes=(62, 0))
    im, (hd, _) = cast_layer(d, (224, 232, 255), (580, 470, 1700, (225, 235, 255), 24), .38)
    c.drawOval(skia.Rect(130, 1300, 640, 1352), fill((4, 7, 18), 190, 16)); c.drawOval(skia.Rect(520, 1366, 1060, 1420), fill((4, 7, 18), 180, 16)); reflect(c, im, 1396, .22); c.drawImage(im, 0, 0); r = random.Random(2)
    for _ in range(46): x, y = r.uniform(60, 1040), r.uniform(1200, 1800); q = r.uniform(6, 26); c.drawOval(skia.Rect(x - q, y - q * .25, x + q, y + q * .25), stroke((190, 208, 240), 1.6, r.uniform(40, 130)))
    rain(c, t + .37, 190, a=110); say(c, "LAST LAP.\nAND I'M ON THE GROUND.", hd, 40); brand(c); return grade(s.makeImageSnapshot(), 7, .62)


WARM = [(66, 42, 26), (128, 88, 56), (178, 132, 88)]


@lru_cache(None)
def shop_bg():
    s = surf(); c = s.getCanvas(); c.drawPaint(grad((0, 0), (0, 1400), [C((58, 38, 26)), C((112, 78, 52)), C((134, 96, 64))])); r = random.Random(3)
    for j in range(36):  # brick wall
        for i in range(-1, 11): v = mix((104, 70, 46), (142, 100, 66), r.random()); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(i * 112 + (j % 2) * 56, j * 38, 106, 33), 4, 4), fill(v, 150))
    c.drawRect(skia.Rect(0, 330, W, 430), fill((74, 44, 28))); 
    for i in range(12): c.drawPath(pth([(i * 90, 420), (i * 90 + 90, 420), (i * 90 + 90 + (i - 5) * 6, 520), (i * 90 + (i - 6) * 6, 520)], True), fill((132, 58, 38) if i % 2 else (98, 44, 32)))
    c.drawRect(skia.Rect(0, 516, W, 540), fill((30, 18, 12), 120, 8)); c.drawRect(skia.Rect(150, 560, W, 1220), fill((52, 32, 20))); c.drawRect(skia.Rect(176, 586, W, 1194), grad((0, 586), (0, 1194), [C((255, 214, 138)), C((236, 176, 100)), C((186, 122, 66))]))
    for x, y, w, h in ((230, 640, 150, 14), (840, 640, 220, 14)): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill((110, 70, 40)))
    for x in (250, 300, 350, 870, 930, 1000): hh = r.uniform(24, 44); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 16, 640 - hh, 34, hh), 5, 5), fill(r.choice([(150, 84, 50), (118, 102, 70), (170, 120, 70)])))
    c.drawRect(skia.Rect(176, 1130, W, 1194), fill((120, 74, 42))); c.drawRect(skia.Rect(0, 1220, W, 1262), fill((60, 38, 26)))
    c.drawRect(skia.Rect(0, 1262, W, H), grad((0, 1262), (0, H), [C((122, 90, 64)), C((84, 58, 40)), C((40, 26, 20))]))
    for y in (1330, 1450, 1640): c.drawLine(0, y, W, y, stroke((58, 38, 28), 5, 150))
    for x in range(-600, 1800, 260): c.drawLine(540 + (x - 540) * .7, 1262, 540 + (x - 540) * 1.9, H, stroke((58, 38, 28), 5, 130))
    return painterly(s.makeImageSnapshot(), 21, jit=9)


def shop(t=0):
    s = surf(); c = s.getCanvas(); c.drawImage(shop_bg(), 0, 0); im, _ = cast_layer(lambda q: bike(q, 520, 1140, 118, 'plain', .4, .5, plate=False), (255, 236, 206)); c.drawOval(skia.Rect(400, 1126, 1010, 1158), fill((50, 26, 12), 150, 12)); c.drawImage(im, 0, 0)
    c.save(); c.translate(690, 1000); c.rotate(-8); c.drawLine(10, -36, 24, -92, stroke((70, 44, 30), 3)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-86, -36, 40, 34), 7, 7), stroke(INK, 5)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-86, -36, 40, 34), 7, 7), fill((250, 240, 214))); f = skia.Font(BOLD, 33); c.drawString('8,500', -73, 12, f, fill((130, 44, 30))); c.restore()
    for x in (300, 610, 930): q = skia.Path(); q.moveTo(x, 590); q.lineTo(x + 70, 590); q.lineTo(x - 210, 1190); q.lineTo(x - 300, 1190); q.close(); c.drawPath(q, fill((255, 246, 220), 22, 5, M.kScreen))
    c.drawLine(690, 540, 690, 640, stroke((40, 24, 16), 6)); glow(c, 690, 664, 560, (255, 196, 96), 150); glow(c, 690, 664, 120, (255, 236, 180), 255); c.drawCircle(690, 664, 23, fill((255, 250, 226)))
    def d(q):
        a = person(q, 'father', 190, 1420, 800, lean=2, hands=((8, 23), (15.5, 25)), feet=((-5, 0), (5, 1)), elbow=(-1, -1), tilt=16, back=.35)
        b = person(q, 'child', 366, 1440, 480, lean=8, hands=((14, 2), (17, 7)), feet=((-4, 0), (4, 1)), elbow=(1, 1), tilt=-6, hoff=(1, 0)); return a, b
    im, (a, b) = cast_layer(d, (255, 238, 212), (690, 664, 1500, (255, 220, 150), 24), .42)
    for x, w in ((200, 150), (380, 110)): c.drawOval(skia.Rect(x - w, 1408, x + w * .8, 1456), fill((24, 12, 6), 170, 14))
    c.drawImage(im, 0, 0); c.drawRect(skia.Rect(0, 1262, W, H), grad((690, 1262), (500, H), [C((255, 186, 96), 60), C((255, 186, 96), 0)], None, M.kScreen)); r = random.Random(5)
    for _ in range(40): c.drawCircle(r.uniform(150, W), r.uniform(560, 1500), r.uniform(1.5, 4), fill((255, 224, 160), r.uniform(50, 150), 1.5))
    say(c, "HOW MUCH\nFOR THAT ONE?", a[0], 60); brand(c); return grade(s.makeImageSnapshot(), 11, .5, (1.03, 1.0, .95), .6)


@lru_cache(None)
def home_bg():
    s = surf(); c = s.getCanvas(); c.drawPaint(grad((0, 0), (0, 1300), [C((84, 56, 36)), C((166, 122, 82)), C((186, 140, 96))])); r = random.Random(6)
    for _ in range(36): c.drawOval(skia.Rect.MakeXYWH(r.uniform(-80, W), r.uniform(100, 1250), r.uniform(80, 320), r.uniform(40, 150)), fill(r.choice([(150, 106, 70), (200, 156, 110), (122, 84, 56)]), 70, 22))
    c.drawRect(skia.Rect(770, 610, W, 1300), fill((60, 38, 26))); c.drawRect(skia.Rect(800, 640, W, 1300), grad((0, 640), (0, 1300), [C((16, 24, 50)), C((36, 52, 88))]))
    c.drawRect(skia.Rect(0, 1255, 770, 1300), fill((92, 60, 40))); c.drawRect(skia.Rect(0, 1300, W, H), grad((0, 1300), (0, H), [C((138, 94, 60)), C((86, 56, 38)), C((40, 26, 20))]))
    for x in range(-900, 2200, 170): c.drawLine(540 + (x - 540) * .72, 1300, 540 + (x - 540) * 1.9, H, stroke((70, 44, 30), 5, 150))
    return painterly(s.makeImageSnapshot(), 31, jit=8)


def home(t=0, n=186):
    s = surf(); c = s.getCanvas(); c.drawImage(home_bg(), 0, 0); c.save(); c.clipRect(skia.Rect(800, 640, W, 1296)); rain(c, .4, 260, a=150); c.restore(); r = random.Random(9)
    for i in range(n):  # tally marks: one per day he walked
        g, k = divmod(i, 5); x = 92 + (g % 5) * 78 + k * 12; y = 452 + (g // 5) * 62
        if k < 4: c.drawLine(x + r.uniform(-1.5, 1.5), y, x + r.uniform(-2, 2), y + 42 + r.uniform(-4, 4), stroke((66, 38, 26), 4.6, 220))
        else: c.drawLine(x - 56, y + 40, x - 4, y + 6, stroke((66, 38, 26), 4.6, 220))
    c.drawLine(520, 0, 520, 372, stroke((36, 22, 16), 6)); glow(c, 520, 410, 900, (255, 190, 92), 120); glow(c, 520, 410, 190, (255, 232, 170), 255); c.drawCircle(520, 410, 32, fill((255, 250, 226))); c.drawRect(skia.Rect(504, 362, 536, 388), fill((50, 34, 26)))
    def d(q):
        a = person(q, 'father', 900, 1392, 800, face=-1, lean=11, hands=((-1, 28), (2, 28)), feet=((-7, 0), (6, 0)), elbow=(1, 1), tilt=22, back=.12, hoff=(1.5, 1.5))
        hx_, hy_ = a[1]; q.drawPath(smooth([(hx_ - 34, hy_ + 26), (hx_ - 20, hy_ - 4), (hx_ + 20, hy_ - 4), (hx_ + 34, hy_ + 26)], False), stroke(INK, 7)); rr = skia.RRect.MakeRectXY(skia.Rect(hx_ - 46, hy_ + 22, hx_ + 46, hy_ + 100), 10, 10); q.drawRRect(rr, stroke(INK, 11)); q.drawRRect(rr, grad((hx_ - 46, 0), (hx_ + 46, 0), [C((214, 214, 208)), C((140, 142, 146))])); q.drawLine(hx_ - 44, hy_ + 56, hx_ + 44, hy_ + 56, stroke(INK, 4))
        m = person(q, 'mother', 540, 1385, 730, face=-1, lean=-1, hands=((-2, 27), (17, -20)), feet=((-4, 0), (5, 0)), elbow=(1, 1), tilt=-10)
        k = person(q, 'child', 236, 1448, 440, hipo=(0, 0), hands=((-2, 24), (22, -8)), feet=((-4, 0), (4, 0)), elbow=(1, 1), tilt=-14, lean=-2); q.drawLine(m[1][0], m[1][1], m[1][0] - 20, m[1][1] - 16, stroke(INK, 10)); return a, m, k
    im, (a, m, k) = cast_layer(d, (255, 238, 212), (520, 410, 1600, (255, 220, 150), 24), .42)
    for x, w in ((890, 150), (545, 140), (236, 100)): c.drawOval(skia.Rect(x - w, 1376 + (56 if x == 236 else 0), x + w, 1420 + (56 if x == 236 else 0)), fill((24, 12, 6), 170, 14))
    c.drawImage(im, 0, 0)
    c.drawOval(skia.Rect(800, 1398, 1010, 1430), fill((150, 176, 220), 70, 5))
    for _ in range(36): c.drawCircle(r.uniform(60, W), r.uniform(460, 1500), r.uniform(1.5, 4), fill((255, 224, 160), r.uniform(50, 140), 1.5))
    say(c, "DAY 186.\nHE WALKED AGAIN.", a[0], -20); brand(c); return grade(s.makeImageSnapshot(), 13, .5, (1.03, 1.0, .95), .6)


def walkhome(t=0):
    s = surf(); c = s.getCanvas(); tile(c, night_far(), 900); tile(c, night_mid(), -190); c.drawRect(skia.Rect(0, 900, W, 1180), grad((0, 900), (0, 1180), [C((96, 124, 172), 0), C((96, 124, 172), 74)])); tile(c, road(), 700); lamps(c, -190); glow(c, 820, 478, 700, (255, 204, 130), 70)
    def d(q):
        bike(q, 432, 1322, 142, 'son', .3, .5); f = person(q, 'father', 350, 1335, 800, lean=4, hands=((-6, 26), (25, 5)), feet=((-13, 1), (11, 0)), elbow=(1, 1), tilt=6, back=.3, toes=(24, 0))
        p = person(q, 'teen', 625, 1345, 720, lean=5, hands=((21, 15), (21, 16)), feet=((12, 0), (-12, 2)), elbow=(1, 1), tilt=-12, toes=(0, 28), hoff=(-1, 0)); sx, sy = p[0][0] - 12, p[0][1] + p[0][2] + 18
        q.drawPath(smooth([(sx - 14, sy), (sx + 10, sy + 70), (sx + 26, sy + 116), (sx + 34, sy + 60), (sx + 22, sy)], False), stroke((40, 90, 170), 8)); q.drawCircle(sx + 26, sy + 132, 23, fill(INK)); q.drawCircle(sx + 26, sy + 132, 18, fill((250, 200, 74))); return f, p
    im, (f, p) = cast_layer(d, (232, 234, 250), (820, 470, 1700, (255, 232, 196), 26), .38)
    c.drawOval(skia.Rect(170, 1316, 1040, 1362), fill((4, 7, 18), 180, 16)); reflect(c, im, 1342, .3); c.drawImage(im, 0, 0); rain(c, .8, 60, a=60)
    say(c, "COME.\nTODAY WE WALK HOME TOGETHER.", f[0], 80); brand(c); return grade(s.makeImageSnapshot(), 17, .62)


def cast_sheet(t=0):
    s = surf(); c = s.getCanvas(); c.drawPaint(grad((0, 0), (0, H), [C((34, 44, 70)), C((58, 72, 104)), C((30, 38, 60))])); c.drawImage(painterly(s.makeImageSnapshot(), 2, jit=5), 0, 0); f = skia.Font(BOLD, 30); g = skia.Font(CAP, 23)
    def name(x, y, a, b): c.drawString(a, x - f.measureText(a) / 2, y, f, fill((255, 255, 255))); c.drawString(b, x - g.measureText(b) / 2, y + 34, g, fill((190, 202, 226)))
    for y in (720, 1250, 1740): c.drawOval(skia.Rect(60, y - 14, 1020, y + 18), fill((8, 12, 26), 120, 14))
    person(c, 'father', 170, 720, 560, hands=((-4, 27), (4, 27))); person(c, 'mother', 420, 720, 515, hands=((9, 20), (10, 21)), elbow=(-1, -1)); person(c, 'teen', 665, 720, 505, hands=((-4, 27), (4, 27))); person(c, 'child', 900, 720, 340, hands=((-3, 23), (22, -8)), elbow=(1, 1))
    name(150, 775, 'FATHER', 'cap, grey clothes'); name(410, 775, 'MOTHER', 'bun, mauve, apron'); name(665, 775, 'SON (TEEN)', 'orange jersey'); name(915, 775, 'SON (CHILD)', 'grey-blue shirt')
    rider(c, 'teen', 140, 1250, 80, .12, spin=False); rider(c, 'rival', 660, 1250, 80, .42, spin=False); name(260, 1305, 'SON RACING', 'red-brown bike, 261'); name(780, 1305, 'RIVAL', 'teal + white, teal helmet')
    person(c, 'teen', 170, 1740, 340, hipo=(-12, 23.5), lean=34, hands=((1, 28), (12.5, 17)), feet=((-32, 0), (13, 0)), elbow=(1, 1), tilt=26, back=0, hoff=(2.2, 2.2), toes=(62, 0)); person(c, 'teen', 440, 1740, 330, hands=((-19, -20), (19, -20)), elbow=(-1, 1), feet=((-9, 0), (9, 0)), tilt=-16); person(c, 'father', 680, 1740, 350, lean=12, hands=((2, 27), (5, 27)), tilt=24, back=.12, hoff=(1.5, 1.5)); person(c, 'mother', 890, 1740, 330, hands=((13, -4), (12, -5)), elbow=(1, 1), tilt=20, lean=3)
    for x, n in ((170, 'fallen'), (440, 'victory'), (680, 'tired'), (890, 'worried')): c.drawString(n, x - g.measureText(n) / 2, 1812, g, fill((190, 202, 226)))
    f = skia.Font(BOLD, 40); c.drawString('BABA-261  ·  CHARACTER SHEET', 60, 100, f, fill((255, 255, 255))); return arr(s.makeImageSnapshot())[..., :3]


ALL = dict(sheet=cast_sheet, fallen=fallen, race=lambda: race(3.6), shop=shop, home=home, walkhome=walkhome)
if __name__ == '__main__':
    from PIL import Image
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k in (sys.argv[2:] or ALL): Image.fromarray(ALL[k]()).save(f'{out}/{k}.png'); print(k, flush=True)
