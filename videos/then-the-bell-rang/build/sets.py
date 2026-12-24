"""Backgrounds for "Then the Bell Rang": arena + ring, crowd, bedroom, party, photo wall, gym, locker room, rooftop."""
from boxers import *
from scenes import painterly, night_far, night_mid, road, tile, lamps, ease
from functools import lru_cache
M = skia.BlendMode; SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
BW, BH, OX, OY = 1700, 2420, -310, -300      # painted plates are larger than the frame so the camera can move
RED, GOLD_ = (232, 44, 38), (255, 196, 70)
K = lambda t, a, d: max(0.0, min(1.0, (t - a) / d))


def plate(draw, seed, jit=8, **k):
    s = surf(BW, BH); c = s.getCanvas(); c.translate(-OX, -OY); draw(c); return painterly(s.makeImageSnapshot(), seed, jit=jit, **k)
def cone(c, x0, y0, x1, y1, w0, w1, v, a, blur=24):
    p = pth([(x0 - w0, y0), (x0 + w0, y0), (x1 + w1, y1), (x1 - w1, y1)], True); q = grad((x0, y0), (x1, y1), [C(v, a), C(v, a * .35), C(v, 0)], [0, .55, 1], M.kScreen); q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)); c.drawPath(p, q)


@lru_cache(None)
def hall():
    def d(c):
        c.drawPaint(grad((0, OY), (0, 1200), [C((12, 9, 20)), C((38, 18, 34)), C((104, 36, 40)), C((150, 66, 46))], [0, .4, .82, 1])); r = random.Random(3)
        for _ in range(46): x, y = r.uniform(OX, OX + BW), r.uniform(80, 900); c.drawOval(skia.Rect.MakeXYWH(x - 200, y - 40, 400, r.uniform(60, 130)), fill(r.choice([(70, 24, 38), (24, 12, 28), (120, 48, 44)]), 70, 34))
        for x in range(-260, 1400, 190): c.drawLine(x, 150, x + 95, 210, stroke((40, 32, 46), 9)); c.drawLine(x + 95, 210, x + 190, 150, stroke((40, 32, 46), 9))
        c.drawLine(OX, 150, OX + BW, 150, stroke((52, 42, 56), 14)); c.drawLine(OX, 210, OX + BW, 210, stroke((44, 34, 48), 10))
        for x in range(-230, 1400, 190): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 34, 204, 68, 34), 8, 8), fill((255, 240, 206)))
    return plate(d, 5)


@lru_cache(None)
def canvas_floor():
    """Ring floor and apron, from y=1120 down (transparent above)."""
    def d(c): c.drawPaint(grad((0, 1120), (0, OY + BH), [C((150, 164, 186)), C((112, 126, 152)), C((52, 58, 82))], [0, .35, 1])); r = random.Random(9); [c.drawOval(skia.Rect.MakeXYWH(r.uniform(OX, OX + BW) - 160, 1130 + 800 * r.random(), 320, 26), fill(r.choice([(176, 188, 206), (92, 104, 132)]), 46, 9)) for _ in range(60)]
    im = plate(d, 6, passes=((1500, 260, 26, .3), (3600, 150, 9, .3))); s = surf(BW, BH); c = s.getCanvas(); c.clear(0); c.translate(-OX, -OY); c.clipRect(skia.Rect(OX, 1120, OX + BW, OY + BH)); c.drawImage(im, OX, OY)
    L = logo(); c.save(); c.translate(540, 1330); c.scale(1, .34); c.skew(-.12, 0); w = 640; c.drawImageRect(L, skia.Rect.MakeXYWH(-w / 2, -120, w, w * L.height() / L.width()), SO, skia.Paint(Alphaf=.30)); c.restore()
    c.drawRect(skia.Rect(OX, 1120, OX + BW, 1130), fill((214, 60, 50))); return s.makeImageSnapshot()


@lru_cache(None)
def ropes_im():
    s = surf(BW, 460); c = s.getCanvas(); c.clear(0); c.translate(-OX, -760)
    for y, v in ((872, (214, 48, 42)), (952, (236, 236, 240)), (1032, (52, 84, 168))):
        for xa, xb in ((OX, -100), (-100, 1180), (1180, OX + BW)): p = skia.Path(); p.moveTo(xa, y); p.quadTo((xa + xb) / 2, y + 7, xb, y); c.drawPath(p, stroke(INK, 17)); c.drawPath(p, stroke(v, 11)); c.save(); c.translate(0, -3); c.drawPath(p, stroke(mix(v, (255, 255, 255), .5), 2.5, 190)); c.restore()
    for x, v in ((-100, (200, 40, 38)), (1180, (44, 72, 158))): r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 26, 824, 52, 310), 14, 14); c.drawRRect(r, stroke(INK, 7)); c.drawRRect(r, grad((x - 26, 0), (x + 26, 0), [C(mix(v, (255, 255, 255), .25)), C(dark(v, .6))]))
    return s.makeImageSnapshot()


# crowd: state 0 laugh, 1 silent, 2 cheer
_kf = dict(hipo=(0, 0), lean=0, hands=((-3, 26), (4, 26)), feet=((-5, 0), (5, 0)), tilt=0, hoff=(0, 0), elbow=(1, 1), knee=(-1, -1), toes=(0, 0))
def P(**k): return dict(_kf, **k)
lerp = lambda a, b, k: tuple(lerp(x, y, k) for x, y in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * k
blend = lambda a, b, k: {n: lerp(a[n], b[n], k) for n in a}
LAF = [P(**LAUGH), P(**POINT), P(**BEND), P(hands=((3, 24), (18, -8)), lean=-4), P(hands=((8, 16), (23, -9)), lean=-8, tilt=-20)]
CHEER = [P(hands=((13, -22), (-13, -21)), elbow=(1, -1), tilt=-12), P(hands=((4, 4), (17, -20)), tilt=-10), P(hands=((9, -23), (-9, -23)), elbow=(1, -1), tilt=-14)]
def fan(c, i, x, y, h, face, state, t, ph, blendk=1.0, prev=0):
    def p(st):
        if st == 0: a = LAF[i % 5]; s = math.sin(t * 17 + ph); return dict(a, lean=a['lean'] + 3 * s, hoff=(a['hoff'][0], a['hoff'][1] + 1.3 * s), hipo=(a['hipo'][0], a['hipo'][1] + .9 * abs(s)))
        if st == 1: return P(hands=((-2, 26), (3, 26)), lean=1.2 * math.sin(t * 1.1 + ph), tilt=4)
        a = CHEER[i % 3]; return dict(a, lean=4 * math.sin(t * 7 + ph))
    q = blend(p(prev), p(state), ease(blendk)) if blendk < 1 else p(state); jump = 20 * abs(math.sin(t * 7.5 + ph)) * h / 330 * (blendk if state == 2 else 0)
    return boxer(c, f'fan{i % 6}', x, y - jump, h, face=face, phone=(i % 5 == 3 and state == 0 and blendk >= 1), **q)
_rows = None
def crowd(c, t, state=0, k=1.0, prev=0):
    """Three rows behind the ropes, lit from the ring. k = progress of the change from prev to state (each fan reacts at his own time)."""
    global _rows
    if _rows is None:
        r = random.Random(21); _rows = [[(r.randrange(30), x + r.uniform(-18, 18), y + r.uniform(-14, 14), h * r.uniform(.94, 1.07), 1 if x < 540 else -1, r.uniform(0, 6.28), r.uniform(0, .5)) for x in range(-290 + of, 1400, st)] for y, h, st, of in ((1000, 235, 104, 0), (1105, 300, 124, 50), (1255, 385, 150, 20))]
    for row, tint in zip(_rows, ((96, 62, 74), (138, 92, 96), (186, 134, 126))):
        s = surf(); q = s.getCanvas(); q.clear(0); q.concat(c.getTotalMatrix())
        for i, x, y, h, f, ph, dl in row: fan(q, i, x, y, h, f, state, t, ph, K(k, dl, .5), prev)
        q.resetMatrix(); pt = skia.Paint(Color=C(tint)); pt.setBlendMode(M.kModulate); q.drawPaint(pt); c.save(); c.resetMatrix(); c.drawImage(s.makeImageSnapshot(), 0, 0); c.restore()


def arena(c, t, state=0, k=1.0, prev=0, dim=0.0, ropes=True):
    c.drawImage(hall(), OX, OY); r = random.Random(8)
    for i, x in enumerate(range(-230, 1400, 190)): cone(c, x, 236, 540 + (x - 540) * .55 + 40 * math.sin(t * .8 + i), 1150, 30, 170, (255, 214, 160), 74); glow(c, x, 222, 120, (255, 226, 170), 210)
    crowd(c, t, state, k, prev)
    for _ in range(16):   # camera flashes in the stands
        x, y, p = r.uniform(-250, 1330), r.uniform(760, 1000), r.uniform(0, 3); u = (t + p) % 3
        if u < .09 and state != 1: glow(c, x, y, 110, (255, 255, 255), 230)
    c.drawImage(canvas_floor(), OX, OY)
    if ropes: c.drawImage(ropes_im(), OX, 760)
    c.save(); c.translate(540, 1400); c.scale(1, .34); glow(c, 0, 0, 760, (255, 236, 204), 92); c.restore()
    if dim: c.drawPaint(fill((6, 4, 12), 255 * dim))


@lru_cache(None)
def bedroom():
    def d(c):
        c.drawPaint(grad((0, 0), (0, 860), [C((60, 38, 54)), C((108, 64, 62)), C((70, 40, 44))])); [c.drawRect(skia.Rect.MakeXYWH(x, OY, 44, 900), fill((126, 78, 70), 50)) for x in range(OX, 1400, 110)]
        c.drawRect(skia.Rect(OX, 780, OX + BW, OY + BH), grad((0, 780), (0, 1000), [C((92, 52, 40)), C((50, 28, 28))])); glow(c, 890, 470, 460, (255, 186, 96), 190)
        c.drawRect(skia.Rect(770, 640, 980, 800), fill((74, 40, 32))); c.drawLine(890, 640, 890, 560, stroke((190, 150, 90), 12)); c.drawPath(pth([(840, 566), (940, 566), (916, 480), (864, 480)], True), fill((255, 224, 160)))
    return plate(d, 11)
@lru_cache(None)
def club():
    def d(c): c.drawPaint(grad((0, 0), (0, 860), [C((36, 14, 66)), C((120, 30, 112)), C((60, 20, 80))])); c.drawRect(skia.Rect(OX, 770, OX + BW, OY + BH), grad((0, 770), (0, 1000), [C((112, 46, 128)), C((36, 16, 54))])); r = random.Random(2); [glow(c, r.uniform(OX, 1300), r.uniform(300, 700), r.uniform(60, 170), r.choice([(255, 80, 190), (90, 160, 255), (255, 200, 80)]), 120) for _ in range(18)]
    return plate(d, 12)
@lru_cache(None)
def studio():
    def d(c): c.drawPaint(grad((0, 0), (0, 860), [C((176, 132, 60)), C((240, 200, 110)), C((190, 140, 66))])); c.drawRect(skia.Rect(OX, 770, OX + BW, OY + BH), grad((0, 770), (0, 960), [C((210, 160, 80)), C((120, 82, 44))])); glow(c, 540, 560, 560, (255, 246, 210), 170)
    return plate(d, 13)
@lru_cache(None)
def gym():
    def d(c):
        c.drawPaint(grad((0, 780), (0, 1600), [C((24, 30, 42)), C((52, 62, 78)), C((34, 40, 54))])); r = random.Random(5)
        for y in range(800, 1560, 38):
            for x in range(OX, 1400, 92): c.drawRect(skia.Rect.MakeXYWH(x + (y // 38 % 2) * 46, y, 88, 34), fill(r.choice([(58, 66, 82), (46, 54, 70), (70, 74, 86)]), 130))
        w = skia.Rect(70, 960, 330, 1220); c.drawRect(w, fill((96, 128, 176))); glow(c, 200, 1090, 330, (150, 186, 240), 150); [c.drawLine(*q, stroke((20, 24, 34), 12)) for q in ((200, 960, 200, 1220), (70, 1090, 330, 1090), (70, 960, 330, 960), (70, 1220, 330, 1220), (70, 960, 70, 1220), (330, 960, 330, 1220))]
        c.drawRect(skia.Rect(OX, 1540, OX + BW, OY + BH), grad((0, 1540), (0, 1800), [C((66, 70, 82)), C((24, 26, 36))]))
    return plate(d, 14)
@lru_cache(None)
def locker():
    def d(c):
        c.drawPaint(grad((0, 780), (0, 1700), [C((22, 26, 32)), C((48, 54, 58)), C((26, 28, 34))]))
        for x in range(-300, 1400, 150): c.drawRect(skia.Rect.MakeXYWH(x, 860, 140, 640), fill((56, 74, 80))); c.drawRect(skia.Rect.MakeXYWH(x + 112, 1160, 10, 54), fill((24, 32, 36))); [c.drawRect(skia.Rect.MakeXYWH(x + 34, 900 + 20 * k, 72, 8), fill((30, 40, 46))) for k in range(4)]
        c.drawRect(skia.Rect(OX, 1500, OX + BW, OY + BH), grad((0, 1500), (0, 1800), [C((74, 72, 72)), C((26, 26, 32))]))
    return plate(d, 15)
@lru_cache(None)
def skyline():
    s = surf(BW, BH); c = s.getCanvas(); c.clear(0); c.translate(-OX, -OY); r = random.Random(17)
    for lo, v in ((1010, (58, 58, 88)), (1130, (34, 34, 56))):
        x = OX
        while x < OX + BW:
            w, h = r.uniform(80, 170), r.uniform(120, 420); c.drawRect(skia.Rect.MakeLTRB(x, lo - h, x + w, 1400), fill(v)); [c.drawRect(skia.Rect.MakeXYWH(x + 14 + 26 * i, lo - h + 20 + 36 * j, 11, 16), fill((255, 214, 130), 210)) for i in range(int((w - 20) / 26)) for j in range(int(h / 36)) if r.random() < .3]; x += w + r.uniform(-6, 16)
    c.drawRect(skia.Rect(OX, 1290, OX + BW, 1360), fill((70, 62, 72))); c.drawRect(skia.Rect(OX, 1290, OX + BW, 1302), fill((128, 112, 118))); c.drawRect(skia.Rect(OX, 1360, OX + BW, OY + BH), grad((0, 1360), (0, 1900), [C((104, 92, 98)), C((44, 38, 50))])); return s.makeImageSnapshot()
SKY = [((14, 18, 46), (44, 52, 98)), ((92, 70, 130), (255, 150, 96)), ((94, 150, 214), (206, 226, 240)), ((120, 60, 104), (255, 118, 70))]
def rooftop(c, day):
    q = day * 4 % 4; i = int(q); k = ease(q - i); a, b = (mix(SKY[i][j], SKY[(i + 1) % 4][j], k) for j in (0, 1)); c.drawRect(skia.Rect(OX, OY, OX + BW, 1400), grad((0, 0), (0, 1250), [C(a), C(b)]))
    u = (day - .12) % 1
    if u < .72: x, y = -150 + 1400 * u / .72, 1150 - 760 * math.sin(math.pi * u / .72); glow(c, x, y, 330, (255, 214, 150), 210); c.drawCircle(x, y, 56, fill((255, 246, 214)))
    c.drawImage(skyline(), OX, OY); dk = 1 if i == 0 else 0; dk = [1 - k * .6, .4 - .4 * k, .3 * k, .3 + .7 * k][i]; c.drawPaint(fill((10, 10, 34), 120 * dk)); return dk
