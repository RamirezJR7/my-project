"""baba-261 full film. python3 film.py stills <dir> t1 t2 ...  |  python3 film.py render <out.mp4> <frame_a> <frame_b>
Needs BRAND=<dir> made by tools/jr_brand (layers/, wmanim/wm_intro, wmanim/wm_ident)."""
from scenes import *
import glob
DUR = 64.0
BRAND = os.environ.get('BRAND', 'brand'); CARD = 59.3
# (source start, source end, film start) of every voice phrase; the words are untouched, only pauses are longer
VOICE = [(0, 3.3, .6), (3.55, 5.4, 4.15), (6.35, 9.0, 7.05), (9.27, 13.2, 10.15), (13.75, 16.1, 14.85), (16.33, 20.8, 17.65), (21.62, 24.35, 23.15), (24.88, 27.5, 26.6),
         (28.37, 30.05, 30.95), (30.65, 32.45, 33.25), (33.05, 36.5, 36.05), (37.33, 39.8, 40.75), (40.27, 41.7, 44.05), (42.42, 46.2, 51.0), (46.78, 49.81, 57.0)]
SUBS = [(.6, 1.9, "LAST LAP."), (1.95, 3.8, "AND I'M ON THE GROUND."), (4.2, 6.2, "EVERYONE WENT PAST ME."), (7.1, 9.7, "AS A CHILD, I USED TO STARE\nAT ONE BICYCLE."),
        (10.2, 12.4, "FATHER ONLY ASKED\nTHE PRICE."), (12.6, 14.4, "HE SAID NOTHING MORE."), (14.9, 17.2, "FROM THE NEXT DAY,\nHE STOPPED TAKING THE BUS."),
        (17.7, 18.55, "IN SUN."), (18.6, 19.45, "IN RAIN."), (19.5, 20.7, "AT NIGHT."), (20.75, 22.2, "HE WALKED TO WORK."), (23.2, 26.0, "EVERY DAY,\nMOTHER DREW ONE LINE\nON THE WALL."),
        (26.7, 29.3, "AFTER 261 DAYS,\nTHE BICYCLE CAME HOME."), (31.0, 32.9, "I FELL ON THE VERY FIRST DAY."), (33.3, 35.5, "FATHER DIDN'T PULL ME UP."), (36.1, 37.6, "FALLING IS NOT LOSING."), (37.75, 39.7, "NOT GETTING UP IS."),
        (40.8, 43.4, "THAT IS WHY\nMY NUMBER IS 261."), (44.1, 45.6, "I GOT UP."), (51.1, 53.2, "THE FIRST PERSON I SAW\nAT THE FINISH LINE..."), (53.4, 55.3, "...WAS MY FATHER."), (57.05, 57.95, "COME."), (58.0, 59.3, "TODAY WE WALK HOME\nTOGETHER.")]
K = lambda t, a, d: max(0.0, min(1.0, (t - a) / d))
lerp = lambda a, b, k: tuple(lerp(x, y, k) for x, y in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * k
pose = lambda a, b, k: {n: lerp(a[n], b[n], k) for n in a}
NAVY = ((224, 232, 255), .38); GOLD = ((255, 238, 212), .42)


def walk(ph, stride=13, lift=6, arms=9):
    """One walk cycle per unit of ph. Ground speed = stride*2/.55 units per cycle."""
    ft, to = [], []
    for i in (0, 1):
        q = (ph + i * .5) % 1
        if q < .55: ft.append((stride * (1 - 2 * q / .55), 0)); to.append(26 * K(q, .4, .15))
        else: u = (q - .55) / .45; ft.append((-stride + 2 * stride * ease(u), -lift * math.sin(math.pi * u))); to.append(26 * (1 - u * 2) if u < .5 else -14 * math.sin(math.pi * (u - .5) * 2))
    s = math.sin(2 * math.pi * (ph + .1)); return dict(feet=tuple(ft), toes=tuple(to), hands=((arms * s, 26.5), (-arms * s, 26.5)), hipo=(0, 2.4 + .8 * math.cos(4 * math.pi * ph)))
SPEED = lambda stride=13: 2 * stride / .55


def lit(c, d, tint, light, dim): im, o = cast_layer(d, tint, light, dim); return im, o
def shadow(c, x, y, w, a=170, v=(6, 6, 14)): c.drawOval(skia.Rect(x - w, y - 18, x + w, y + 24), fill(v, a, 13))
def night_set(c, t=0, off=0.0):
    tile(c, night_far(), 300 + off * .05); tile(c, night_mid(), 60 + off * .62); c.drawRect(skia.Rect(0, 900, W, 1180), grad((0, 900), (0, 1180), [C((96, 124, 172), 0), C((96, 124, 172), 74)])); tile(c, road(), 200 + off); return lamps(c, 60 + off * .62)
def ripples(c, t, n=46):
    r = random.Random(2)
    for _ in range(n): x, y, ph = r.uniform(40, 1050), r.uniform(1200, 1850), r.random(); u = (t * 1.4 + ph) % 1; q = 6 + 26 * u; c.drawOval(skia.Rect(x - q, y - q * .25, x + q, y + q * .25), stroke((190, 208, 240), 1.6, 130 * (1 - u)))
def dust(c, t, n=36, seed=5):
    r = random.Random(seed)
    for _ in range(n): x, y, p = r.uniform(0, W), r.uniform(460, 1550), r.uniform(0, 6.28); c.drawCircle(x + 22 * math.sin(t * .5 + p), y - 14 * math.sin(t * .37 + p), r.uniform(1.5, 4), fill((255, 224, 160), r.uniform(50, 140), 1.5))


KNEEL = dict(hipo=(-12, 23.5), lean=34, hands=((1, 28), (12.5, 17)), feet=((-32, 0), (13, 0)), tilt=26, hoff=(2.2, 2.2), toes=(62, 0))
STAND = dict(hipo=(0, 0), lean=3, hands=((-3, 27), (6, 26)), feet=((-7, 0), (7, 0)), tilt=2, hoff=(0, 0), toes=(0, 0))
def downed_bike(q, x, y, rot, sc=128): q.save(); q.translate(x, y); q.rotate(-6); q.scale(1, .50); q.skew(-.38, 0); bike(q, 0, 0, sc, 'son', rot, .9); q.restore()


# ---- each scene: f(t since scene start, T length) -> (image, head (x, y, r) or None, camera (zoom, cx, cy))
def s01(t, T):
    s = surf(); c = s.getCanvas(); night_set(c)
    for i, (x, y, r) in enumerate(((880, 1174, 34), (965, 1168, 27))):
        k = t / T; x += 110 * k; y -= 12 * k; r *= 1 - .45 * k; im, _ = cast_layer(lambda q: rider(q, 'rival', x - r, y, r, t + i), (60, 76, 116)); c.drawImage(im, 0, 0); glow(c, x - r * .6, y - 2.4 * r, 58, (255, 40, 40), 230); c.drawCircle(x - r * .6, y - 2.4 * r, 5, fill((255, 120, 110)))
    b = math.sin(t * 3.6); p = dict(KNEEL, lean=34 + 1.6 * b, hoff=(2.2, 2.2 - .5 * b), tilt=26 + 1.5 * b); rot = 5.5 * (1 - math.exp(-t * .7))
    im, hd = cast_layer(lambda q: (downed_bike(q, 545, 1400, rot), person(q, 'teen', 290, 1335, 640, back=0, **p)[0])[1], NAVY[0], (580, 470, 1700, (225, 235, 255), 24), NAVY[1])
    shadow(c, 300, 1326, 240); shadow(c, 800, 1388, 260); reflect(c, im, 1396, .22); c.drawImage(im, 0, 0); ripples(c, t); rain(c, t, 190, a=110); return s, hd, (1.0 + .10 * t / T, 420, 1150)


def s02(t, T):
    s = surf(); c = s.getCanvas(); night_set(c, 0, -330); hdr = []
    for i, (ch, t0, y, r) in enumerate((('rival2', .15, 1215, 104), ('rival', .62, 1235, 112), ('rival3', 1.05, 1222, 106), ('rival', 1.55, 1212, 100))):
        x = -620 + (t - t0) * 1500
        if -650 < x < W + 200:
            im, _ = cast_layer(lambda q: rider(q, ch, x, y, r, t + i * .3, 1.7, 13, 0, .3), NAVY[0], (700, 470, 1700, (225, 235, 255), 24), NAVY[1]); m = skia.Paint(); m.setImageFilter(skia.ImageFilters.Blur(5, .1)); reflect(c, im, y + 3, .25); c.drawImage(im, 0, 0, SO, m); spray(c, x, y, r, t, i, 1.3); spray(c, x + 2.9 * r, y, r, t, i + 9)
    k = ease(K(t, .5, 1.3)); p = dict(KNEEL, tilt=26 - 30 * k, hoff=(2.2 - k, 2.2 - 1.6 * k), lean=34 - 5 * k)
    im, hd = cast_layer(lambda q: person(q, 'teen', 400, 1400, 700, back=0, **p)[0], NAVY[0], (500, 470, 1700, (225, 235, 255), 24), NAVY[1]); shadow(c, 390, 1390, 260); reflect(c, im, 1404, .25); c.drawImage(im, 0, 0); ripples(c, t); rain(c, t + 2, 190, a=110, wind=.08); return s, hd, (1.16 - .06 * t / T, 480, 1180)


def shop_set(c, t):
    c.drawImage(shop_bg(), 0, 0); im, _ = cast_layer(lambda q: bike(q, 520, 1140, 118, 'plain', .4, .5, plate=False), (255, 236, 206)); c.drawOval(skia.Rect(400, 1126, 1010, 1158), fill((50, 26, 12), 150, 12)); c.drawImage(im, 0, 0)
    c.save(); c.translate(700, 908); c.rotate(-6 + 3 * math.sin(t * 1.7)); c.drawLine(0, 0, 0, 58, stroke((70, 44, 30), 3)); rr = skia.RRect.MakeRectXY(skia.Rect(-62, 58, 62, 128), 7, 7); c.drawRRect(rr, stroke(INK, 5)); c.drawRRect(rr, fill((250, 240, 214))); f = skia.Font(BOLD, 33); c.drawString('8,500', -46, 105, f, fill((130, 44, 30))); c.restore()
    for x in (300, 610, 930): q = skia.Path(); q.moveTo(x, 590); q.lineTo(x + 70, 590); q.lineTo(x - 210, 1190); q.lineTo(x - 300, 1190); q.close(); c.drawPath(q, fill((255, 246, 220), 22, 5, M.kScreen))
    c.drawLine(690, 540, 690, 640, stroke((40, 24, 16), 6)); fl = 1 + .04 * math.sin(t * 9) * math.sin(t * 2.3); glow(c, 690, 664, 560, (255, 196, 96), 150 * fl); glow(c, 690, 664, 120, (255, 236, 180), 255); c.drawCircle(690, 664, 23, fill((255, 250, 226)))
def shop_scene(t, T, dad, ask=0.0, look=0.0):
    s = surf(); c = s.getCanvas(); shop_set(c, t); o = []
    def d(q):
        if dad is not None:
            k = K(dad, 0, 1.5); x = -150 + 340 * k; w = walk(k * 340 / (SPEED() * 8), arms=6) if k < 1 else dict(feet=((-5, 0), (5, 1)), toes=(0, 0), hands=((8, 23), (15.5, 25)), hipo=(0, 0))
            if k < 1: w['hipo'] = lerp(w['hipo'], (0, 0), K(k, .85, .15)); w['hands'] = lerp(w['hands'], ((8, 23), (15.5, 25)), ease(K(k, .7, .3)))
            o.append(person(q, 'father', x, 1420, 800, lean=2 + 3 * ask, tilt=2 + 14 * look, back=.1, elbow=(-1, -1), hoff=(1.2 * look, 1.0 * look), **w)[0])
        b = math.sin(t * 2.2); up = 0 if dad is None else -8 * K(dad, 1.4, .5); o.append(person(q, 'child', 366, 1440, 480, lean=8 + b, hands=((14, 2 + .6 * b), (17, 7)), feet=((-4, 0), (4, 1)), tilt=-6 + up + 1.5 * b, hoff=(1, 0), back=.05)[0])
    im, _ = cast_layer(d, GOLD[0], (690, 664, 1500, (255, 220, 150), 24), GOLD[1])
    for x, w in ((200, 130), (380, 100)): (dad is None and x == 200) or shadow(c, x, 1430, w, 150, (24, 12, 6))
    c.drawImage(im, 0, 0); c.drawRect(skia.Rect(0, 1262, W, H), grad((690, 1262), (500, H), [C((255, 186, 96), 60), C((255, 186, 96), 0)], None, M.kScreen)); dust(c, t); return s, o[0]
def s03(t, T): s, h = shop_scene(t, T, None); return s, h, (1.42 - .14 * ease(t / T), 560, 1080)
def s04(t, T): s, h = shop_scene(t + 3.4, T, t + .5, K(t, 1.2, .5) * (1 - K(t, 2.6, .5)), ease(K(t, 2.6, .8))); return s, h, (1.0 + .05 * t / T, 420, 1050)


@lru_cache(None)
def town_sky():
    s = surf(); c = s.getCanvas(); c.drawPaint(grad((0, 0), (0, 1250), [C((150, 106, 72)), C((214, 164, 110)), C((250, 214, 156))])); r = random.Random(14)
    for _ in range(24): c.drawOval(skia.Rect.MakeXYWH(r.uniform(-200, W), r.uniform(120, 760), r.uniform(200, 520), r.uniform(30, 90)), fill((255, 226, 176), 60, 26))
    return painterly(s.makeImageSnapshot(), 41, jit=7)
@lru_cache(None)
def town():
    """Row of old houses with doors, windows and trees, period 2160, transparent sky."""
    w = 2160; s = surf(w, H); c = s.getCanvas(); c.clear(0); r = random.Random(17); x = 0; hs = []
    while x < w - 120: ww = min(r.randint(230, 380), w - x); ww = w - x if w - x - ww < 200 else ww; hs.append((x, ww, r.randint(420, 760), r.choice([(148, 102, 68), (170, 122, 84), (126, 86, 60), (158, 128, 96)]))); x += ww
    for x, ww, hh, v in hs:
        c.drawRect(skia.Rect.MakeXYWH(x, 1240 - hh, ww, hh), grad((0, 1240 - hh), (0, 1240), [C(mix(v, (255, 220, 170), .15)), C(dark(v, .72))])); c.drawRect(skia.Rect.MakeXYWH(x - 8, 1240 - hh - 18, ww + 16, 26), fill(dark(v, .55)))
        for wy in range(1240 - hh + 60, 1010, 170):
            for wx in range(int(x + 40), int(x + ww - 90), 115): c.drawRect(skia.Rect.MakeXYWH(wx, wy, 62, 92), fill(dark(v, .5))); c.drawRect(skia.Rect.MakeXYWH(wx + 6, wy + 6, 50, 80), fill((92, 74, 62))); c.drawLine(wx + 31, wy + 6, wx + 31, wy + 86, stroke(dark(v, .5), 5))
        c.drawRect(skia.Rect.MakeXYWH(x + ww / 2 - 48, 1050, 96, 190), fill(dark(v, .42)))
    c.drawRect(skia.Rect(0, 1228, w, 1262), fill((96, 66, 46))); return s.makeImageSnapshot()
@lru_cache(None)
def lane():
    w = 1620; s = surf(w, H); c = s.getCanvas(); c.drawPaint(grad((0, 1250), (0, H), [C((176, 130, 88)), C((134, 94, 64)), C((66, 44, 32))])); r = random.Random(18)
    for _ in range(120): x, y = r.uniform(0, w), 1270 + 640 * r.random(); L = r.uniform(30, 170); [c.drawOval(skia.Rect.MakeXYWH(x + o, y, L, r.uniform(4, 12)), fill(r.choice([(110, 76, 52), (204, 158, 110)]), 90, 4)) for o in (-w, 0, w)]
    im = painterly(s.makeImageSnapshot(), 19, True, ((1500, 200, 24, .3), (3000, 110, 9, .3)), 0, 7); q = surf(w, H); cc = q.getCanvas(); cc.clear(0); cc.clipRect(skia.Rect(0, 1255, w, H)); cc.drawImage(im, 0, 0); return q.makeImageSnapshot()
def town_set(c, off, mode=0.0):
    """mode 0 sun, 1 rain, 2 night."""
    c.drawImage(town_sky(), 0, 0); 
    if mode == 0: glow(c, 820, 560, 620, (255, 224, 150), 190); c.drawCircle(820, 560, 66, fill((255, 246, 214)))
    tile(c, town(), off * .7); tile(c, lane(), off); tint = [(255, 250, 240), (150, 140, 138), (74, 118, 250)][int(mode)]; p = skia.Paint(Color=C(tint)); p.setBlendMode(M.kModulate); c.drawPaint(p)
    if mode == 2:
        c.drawPaint(fill((10, 18, 46), 255, 0, M.kScreen)); r = random.Random(3); o = (off * .7) % 2160
        for i in range(16): x = r.uniform(0, 2160) - o; x += 2160 if x < -200 else 0; y = r.uniform(700, 980); glow(c, x, y, 90, (255, 196, 110), 150); c.drawRect(skia.Rect.MakeXYWH(x - 20, y - 30, 40, 60), fill((255, 214, 140), 220))
def bus(c, x, y):
    b = skia.RRect.MakeRectXY(skia.Rect(x, y - 420, x + 860, y - 60), 46, 46); c.drawRRect(b, stroke(INK, 14)); c.drawRRect(b, grad((0, y - 420), (0, y - 60), [C((226, 190, 132)), C((186, 92, 54)), C((146, 66, 42))], [0, .5, .56])); c.drawRect(skia.Rect(x + 14, y - 206, x + 846, y - 190), fill((244, 222, 176)))
    for i in range(5): w = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 44 + i * 134, y - 372, 112, 128), 12, 12); c.drawRRect(w, stroke(INK, 7)); c.drawRRect(w, grad((0, y - 372), (0, y - 244), [C((255, 232, 176)), C((170, 140, 112))])); c.drawCircle(x + 100 + i * 134, y - 282, 24, fill((90, 66, 54))); c.drawRect(skia.Rect.MakeXYWH(x + 74 + i * 134, y - 262, 52, 18), fill((90, 66, 54)))
    d = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 726, y - 372, 96, 290), 10, 10); c.drawRRect(d, stroke(INK, 7)); c.drawRRect(d, fill((132, 104, 86)))
    for wx in (170, 640): c.drawCircle(x + wx, y - 52, 62, fill(INK)); c.drawCircle(x + wx, y - 52, 28, fill((168, 160, 152)))


def s05(t, T):
    s = surf(); c = s.getCanvas(); wt = max(0, t - 1.35); off = 500 + wt * SPEED() * 7.6 * .55; town_set(c, off); go = 260 * max(0, t - .35) ** 2.4; bus(c, 330 + go + 0 - (off - 500), 1330)
    for i in range(7): u = (t * 1.3 + i / 7) % 1; c.drawCircle(310 + go - 90 * u - (off - 500), 1290 - 60 * u, 16 + 46 * u, fill((120, 96, 80), 100 * (1 - u) * K(t, .3, .3), 10))
    px = 900 - (off - 500); c.drawPath(pth([(px, 1390), (px, 860)]), stroke(INK, 16)); c.drawPath(pth([(px, 1390), (px, 860)]), stroke((108, 84, 70), 8)); rr = skia.RRect.MakeRectXY(skia.Rect(px - 66, 800, px + 66, 890), 12, 12); c.drawRRect(rr, stroke(INK, 9)); c.drawRRect(rr, fill((206, 108, 62))); f = skia.Font(BOLD, 44); c.drawString('BUS', px - f.measureText('BUS') / 2, 861, f, fill((255, 246, 226)))
    k = ease(K(t, 1.2, .4)); w = walk(.55 * wt + .27, arms=7); p = pose(dict(STAND, hipo=(0, 0)), dict(w, lean=4, tilt=6, hoff=(.5, .3)), k)
    im, hd = cast_layer(lambda q: person(q, 'father', 330, 1440, 760, back=.08, **p)[0], (255, 240, 220), (820, 560, 1700, (255, 226, 170), 24), .34); shadow(c, 340, 1430, 130, 150, (40, 20, 10)); c.drawImage(im, 0, 0); return s, hd, (1.06, 480, 1150)


def s06(t, T):
    ph = t * .95; off = 1300 + t * .95 * SPEED() * 8; mode = 0 if t < .95 else 1 if t < 1.85 else 2; s = surf(); c = s.getCanvas(); town_set(c, off, mode)
    p = dict(walk(ph), lean=[3, 11, 7][mode], tilt=[2, 20, 13][mode], hoff=[(0, 0), (1.4, 1.2), (1, .8)][mode])
    if mode == 0: tint, li, dm = (255, 240, 220), (820, 560, 1700, (255, 226, 170), 24), .3
    elif mode == 1: tint, li, dm = (206, 200, 200), None, .3
    else:
        tint, li, dm = (196, 208, 244), (560, 700, 1500, (255, 214, 150), 24), .4; r = 760 - ((off * .7) % 900); c.drawLine(r, 1250, r, 640, stroke((18, 20, 34), 12)); glow(c, r, 630, 520, (255, 190, 100), 130); glow(c, r, 630, 90, (255, 236, 180), 255); c.save(); c.translate(r, 1400); c.scale(1, .2); glow(c, 0, 0, 420, (255, 190, 100), 90); c.restore()
    im, hd = cast_layer(lambda q: person(q, 'father', 500, 1440, 800, back=.08, **p)[0], tint, li, dm); shadow(c, 510, 1432, 150, 150, (24, 12, 6) if mode == 0 else (6, 8, 18))
    if mode: reflect(c, im, 1446, .18)
    c.drawImage(im, 0, 0)
    if mode == 1: rain(c, t, 230, (226, 214, 200), 120)
    return s, hd, (1.05, 520, 1150)


def tally(c, n, x0=92, y0=452, a=220):
    r = random.Random(9)
    for i in range(int(n)):
        g, k = divmod(i, 5); x = x0 + (g % 6) * 60 + k * 9; y = y0 + (g // 6) * 58; j = (r.uniform(-1.5, 1.5), r.uniform(-2, 2), r.uniform(-4, 4))
        if k < 4: c.drawLine(x + j[0], y, x + j[1], y + 42 + j[2], stroke((66, 38, 26), 4.6, a))
        else: c.drawLine(x - 42, y + 38, x - 3, y + 5, stroke((66, 38, 26), 4.6, a))
def home_set(c, t, n):
    c.drawImage(home_bg(), 0, 0); c.save(); c.clipRect(skia.Rect(800, 640, W, 1296)); rain(c, t, 230, a=130); c.restore(); tally(c, n); sw = 9 * math.sin(t * 1.3); c.drawLine(520, 0, 520 + sw, 372, stroke((36, 22, 16), 6)); x = 520 + sw
    glow(c, x, 410, 900, (255, 190, 92), 120); glow(c, x, 410, 190, (255, 232, 170), 255); c.drawCircle(x, 410, 32, fill((255, 250, 226))); c.drawRect(skia.Rect(x - 16, 362, x + 16, 388), fill((50, 34, 26)))
def lunchbox(q, h): x, y = h; q.drawPath(smooth([(x - 34, y + 26), (x - 20, y - 4), (x + 20, y - 4), (x + 34, y + 26)], False), stroke(INK, 7)); rr = skia.RRect.MakeRectXY(skia.Rect(x - 46, y + 22, x + 46, y + 100), 10, 10); q.drawRRect(rr, stroke(INK, 11)); q.drawRRect(rr, grad((x - 46, 0), (x + 46, 0), [C((214, 214, 208)), C((140, 142, 146))])); q.drawLine(x - 44, y + 56, x + 44, y + 56, stroke(INK, 4))
def s07(t, T):
    n = 60 + 180 * ease(K(t, .7, 2.9)); s = surf(); c = s.getCanvas(); home_set(c, t, n); o = {}
    k = K(t, .9, 1.7); x = 1240 - 330 * k; w = walk(k * 330 / (SPEED(11) * 8), 11, 4, 5) if k < 1 else dict(feet=((-7, 0), (6, 0)), toes=(0, 0), hands=((-1, 28), (2, 28)), hipo=(0, 0)); w['hands'] = (w['hands'][0], (2, 28)); g = math.sin(t * 13) * (1 - K(t, 3.4, .4))
    def d(q):
        a = person(q, 'father', x, 1392, 800, face=-1, lean=9, tilt=20, back=.1, hoff=(1.5, 1.5), **w); lunchbox(q, a[1])
        m = person(q, 'mother', 600, 1385, 730, face=-1, lean=-1, hands=((-2, 27), (17, -20 + 2.2 * g)), feet=((-4, 0), (5, 0)), tilt=-10 + 2 * g, back=0); q.drawLine(m[1][0], m[1][1], m[1][0] - 20, m[1][1] - 16, stroke(INK, 10)); o['m'] = m[0]
        person(q, 'child', 236, 1448, 440, hands=((-2, 24), (22, -8 + 2 * math.sin(t * 5))), feet=((-4, 0), (4, 0)), tilt=-14, lean=-2, back=0)
    im, _ = cast_layer(d, GOLD[0], (520, 410, 1600, (255, 220, 150), 24), GOLD[1])
    for x_, y_, w_ in ((x, 1398, 130), (605, 1396, 130), (236, 1452, 95)): shadow(c, x_, y_, w_, 160, (24, 12, 6))
    c.drawImage(im, 0, 0); dust(c, t); h = o['m']; return s, (h[0] + 90, h[1] - 10, h[2]), (1.0 + .04 * t / T, 500, 1000)


def s08(t, T):
    s = surf(); c = s.getCanvas(); home_set(c, t, 261); k = ease(K(t, .1, 2.2)); bx = 1500 - 590 * k; o = {}; j = K(t, 1.2, 2.6); hop = abs(math.sin(j * math.pi * 3)) * 46 * (0 < j < 1); up = ease(K(t, 1.0, .3))
    d_ = 590 * k; w = walk(d_ / (SPEED(11) * 7.8), 11, 4, 0) if k < .995 else dict(feet=((-6, 0), (6, 0)), toes=(0, 0), hipo=(0, 0)); w.pop('hands', 0)
    def d(q):
        q.save(); q.translate(2 * bx, 0); q.scale(-1, 1); q.translate(0, 0); bike(q, bx, 1372, 122, 'plain', d_ / 122, .6, plate=False); q.restore()  # rear wheel at bx, front to the left
        person(q, 'father', bx + 60, 1392, 780, face=-1, lean=8, tilt=2 + 8 * math.sin(t), back=.08, hands=((16, 21), (17, 21)), **w)
        o['m'] = person(q, 'mother', 345, 1392, 700, face=1, hands=((9, -1), (8, -2)), feet=((-4, 0), (5, 0)), tilt=8, lean=2, back=0)[0]
        o['c'] = person(q, 'child', 140, 1462 - hop, 440, hands=lerp(((-2, 24), (6, 24)), ((-14, -19), (15, -19)), up), elbow=(-1, 1), feet=((-5, 0), (5, 0)) if hop < 8 else ((-7, -3), (3, -5)), tilt=-8, back=0)[0]
    im, _ = cast_layer(d, GOLD[0], (520, 410, 1600, (255, 220, 150), 24), GOLD[1])
    for x_, y_, w_ in ((bx + 60, 1398, 130), (bx - 180, 1378, 210), (345, 1400, 125), (140, 1466, 95 - hop * .5)): shadow(c, x_, y_, w_, 160, (24, 12, 6))
    c.drawImage(im, 0, 0); dust(c, t); m = o['m']; return s, m, (1.0 + .05 * t / T, 480, 1080)


@lru_cache(None)
def yard_bg():
    s = surf(); c = s.getCanvas(); c.drawImage(town_sky(), 0, 0); glow(c, 760, 900, 760, (255, 214, 130), 170); c.drawCircle(760, 930, 78, fill((255, 240, 200))); r = random.Random(23)
    ridge(c, 1080, 90, grad((0, 960), (0, 1250), [C((176, 126, 82)), C((206, 156, 104))]), 5, W)
    for _ in range(16): x = r.uniform(0, W); h = r.uniform(120, 260); c.drawLine(x, 1240, x, 1240 - h, stroke((92, 60, 40), 9)); [c.drawCircle(x + r.uniform(-46, 46), 1240 - h + r.uniform(-40, 40), r.uniform(28, 52), fill(r.choice([(132, 104, 58), (110, 86, 50), (156, 122, 66)]))) for _ in range(9)]
    c.drawRect(skia.Rect(0, 1160, W, 1260), fill((128, 88, 58)))
    for x in range(0, W, 62): c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 4, 1090, 52, 180), 8, 8), fill(r.choice([(150, 106, 70), (138, 96, 62), (162, 116, 78)])))
    c.drawRect(skia.Rect(0, 1255, W, H), grad((0, 1255), (0, H), [C((190, 142, 94)), C((140, 98, 64)), C((70, 46, 34))])); return painterly(s.makeImageSnapshot(), 24, jit=8)
SIT = dict(hipo=(0, 31.5), lean=-6, hands=((8, 13), (9, 14)), feet=((22, 0), (25, 0)), tilt=24, hoff=(1.5, 1), toes=(-40, -40))
def puff(c, x, y, u, n=16):
    r = random.Random(8)
    if 0 < u < 1:
        for _ in range(n): a = r.uniform(math.pi, 2 * math.pi); d = r.uniform(60, 300) * ease(u ** .6); c.drawCircle(x + math.cos(a) * d * 1.3, y + math.sin(a) * d * .5, r.uniform(26, 70) * (.6 + u), fill((226, 184, 134), 170 * (1 - u) * min(1, u * 4), 9))
def s09(t, T):
    s = surf(); c = s.getCanvas(); c.drawImage(yard_bg(), 0, 0); tf = 1.35; o = {}; v = 300; bx = 60 + v * min(t, tf); fx = 30 + v * min(t, .75) + (0 if t < .75 else 70 * ease(K(t, .75, .5))); wob = math.sin(t * 11) * 4 * K(t, .5, .6)
    def d(q):
        run = t < .9; w = walk(t * 1.75, 17, 9, 0) if run else dict(feet=((-7, 0), (7, 0)), toes=(0, 0), hipo=(0, 0)); w.pop('hands', 0); rch = ease(K(t, 2.6, .5)) * (1 - ease(K(t, 3.4, .5)))
        h = person(q, 'father', fx, 1400, 780, lean=16 if run else 3 + 4 * rch, tilt=8 + 8 * K(t, 1.6, .5), back=.08, hands=((14, 20), (22, 18)) if t < .7 else lerp(((-3, 27), (4, 27)), ((-3, 27), (17, 20)), rch), **w)[0]; o['f'] = h
        if t < tf + .22: o['c'] = rider(q, 'child', bx + 90, 1428, 88, t, 1.1, v / 88, wob + 62 * K(t, tf, .22) ** 2, plate=False)
        else: downed_plain(q, 640, 1486, 104, 3 + 5 * (1 - math.exp(-(t - tf)))); o['c'] = person(q, 'child', 545, 1470, 450, back=0, **SIT)[0]
    im, _ = cast_layer(d, (255, 238, 214), (760, 930, 1500, (255, 222, 160), 26), .36)
    for x_, y_, w_ in ((fx, 1392, 130), (560 if t > tf else bx + 210, 1462 if t > tf else 1424, 190)): shadow(c, x_, y_, w_, 140, (50, 26, 12))
    c.drawImage(im, 0, 0); puff(c, 610, 1470, K(t, tf + .12, .9)); q = 14 * math.exp(-(t - tf - .2) * 7) * math.sin(t * 70) if t > tf + .2 else 0; dust(c, t)
    return s, o['f'], (1.04, 500 + q, 1180 + q)
def downed_plain(q, x, y, R, rot): q.save(); q.translate(x, y); q.rotate(-5); q.scale(1, .5); q.skew(-.38, 0); bike(q, 0, 0, R, 'plain', rot, .9, plate=False); q.restore()
def s10(t, T):
    s = surf(); c = s.getCanvas(); c.drawImage(yard_bg(), 0, 0); o = {}; b = math.sin(t * 2.4); k = ease(K(t, .1, .7)); up = ease(K(t, 1.9, .7)); st = ease(K(t, 3.0, 1.1)); crouch = dict(hipo=(-10, 23.5), lean=14, hands=((4, 27), (25, 10)), feet=((-30, 0), (14, 0)), tilt=12, hoff=(1, .8), toes=(62, 0)); start = dict(STAND, hands=((-3, 27), (6, 26)))
    child = pose(dict(SIT), dict(SIT, tilt=-16, hoff=(0, 0), lean=0), up); child = pose(child, dict(hipo=(0, 0), lean=0, hands=((-3, 24), (4, 24)), feet=((-4, 0), (5, 0)), tilt=-12, hoff=(0, 0), toes=(0, 0)), st)
    def d(q):
        downed_plain(q, 700, 1500, 104, 6); o['f'] = person(q, 'father', 330, 1450, 800, back=.06, **pose(start, crouch, k))[0]; person(q, 'child', 690, 1475, 450, face=-1, back=0, **child)
    im, _ = cast_layer(d, (255, 238, 214), (760, 930, 1500, (255, 222, 160), 26), .36); shadow(c, 320, 1446, 200, 140, (50, 26, 12)); shadow(c, 690, 1470, 150, 140, (50, 26, 12)); c.drawImage(im, 0, 0); dust(c, t); return s, o['f'], (1.10 + .12 * ease(t / T), 500, 1220)


@lru_cache(None)
def glyph_pts():
    s = surf(); c = s.getCanvas(); c.clear(0); f = skia.Font(BOLD, 400); w = f.measureText('261'); c.drawString('261', W / 2 - w / 2, 1090, f, fill((255, 255, 255))); ys, xs = np.where(arr(s.makeImageSnapshot())[..., 3] > 200); r = random.Random(61); P = []
    while len(P) < 261:
        i = r.randrange(len(xs)); q = (int(xs[i]), int(ys[i])); m = 15 if len(P) < 200 else 10
        if all((q[0] - a) ** 2 + (q[1] - b) ** 2 > m * m for a, b in P): P.append(q)
        elif r.random() < .002: P.append(q)
    return P
def s11(t, T):
    s = surf(); c = s.getCanvas(); c.drawImageRect(home_bg(), skia.Rect(0, 60, 668, 1247), skia.Rect(0, 0, W, H), SO); glow(c, 540, 300, 900, (255, 190, 92), 120); nv = ease(K(t, 1.5, 1.2))
    if nv > 0: n = surf(); night_set(n.getCanvas(), 0, t * 260); c.drawImage(n.makeImageSnapshot(), 0, 0, SO, skia.Paint(Alphaf=nv)); 
    pk = ease(K(t, 1.7, .7)); rr = skia.RRect.MakeRectXY(skia.Rect(130, 740, 950, 1150), 40, 40)
    if pk > 0: q = skia.Paint(Alphaf=pk); c.saveLayer(None, q); c.drawRRect(rr, stroke(INK, 26)); c.drawRRect(rr, fill((248, 247, 242))); [c.drawCircle(x, y, 13, fill((120, 124, 134))) for x, y in ((176, 786), (904, 786), (176, 1104), (904, 1104))]; c.restore()
    P = glyph_pts(); order = sorted(range(261), key=lambda i: P[i][0] + P[i][1] * .2)
    for n_, i in enumerate(order):
        g, k = divmod(n_, 5); x0 = 96 + (g % 9) * 102 + k * 16; y0 = 520 + (g // 9) * 132; u = ease(K(t, .35 + .7 * (n_ / 261), .85)); x1, y1 = P[i]; x = x0 + (x1 - x0) * u; y = y0 + 45 + (y1 - y0 - 45) * u - 110 * math.sin(math.pi * u); an = math.radians((90 if k < 4 else -35) + 180 * u); L = 45 + (6 - 45) * u; dx, dy = math.cos(an) * L, math.sin(an) * L
        c.drawLine(x - dx, y - dy, x + dx, y + dy, stroke(mix((66, 38, 26), INK, u), 7 + 7 * u))
    fk = ease(K(t, 2.0, .5))
    if fk > 0: f = skia.Font(BOLD, 400); c.drawString('261', W / 2 - f.measureText('261') / 2, 1090, f, fill(INK, 255 * fk))
    if nv > 0: rain(c, t, int(150 * nv), a=100)
    return s, (540, 720, 60) if t > 1.5 else (540, 505, 50), (1.0 + .05 * t / T, 540, 940)


def s12a(t, T):
    s = surf(); c = s.getCanvas(); night_set(c); k = ease(K(t, .25, 1.0)); fist = ease(K(t, 1.1, .4)); a = pose(KNEEL, dict(STAND, lean=8, tilt=8, hands=((6, 24), (14, 22))), k); a = pose(a, dict(STAND, lean=0, tilt=-4), fist)
    im, hd = cast_layer(lambda q: (downed_bike(q, 545, 1400, 5.4), person(q, 'teen', 290, 1335, 640, back=0, **a)[0])[1], NAVY[0], (580, 470, 1700, (225, 235, 255), 24), NAVY[1]); shadow(c, 300, 1326, 200); shadow(c, 800, 1388, 260); reflect(c, im, 1396, .22); c.drawImage(im, 0, 0); ripples(c, t); rain(c, t + 5, 190, a=110); return s, hd, (1.14 + .12 * t / T, 380, 1080)
def race_scene(t, k, R=134, stand=.55):
    off = 1150 * t; s = surf(); c = s.getCanvas(); tile(c, night_far(), off * .05); tile(c, soft('night_mid', 7), off * .62); c.drawRect(skia.Rect(0, 900, W, 1180), grad((0, 900), (0, 1180), [C((96, 124, 172), 0), C((96, 124, 172), 74)])); tile(c, soft('road', 18), off); xs = lamps(c, off * .62); lx = min(xs, key=lambda q: abs(q - 540)) if xs else 540
    for ch, x, y, r, st, cad, sd in (('rival', 450 - 620 * k + 8 * math.sin(t * 2.1), 1218, 112, .15, 1.35, 5), ('teen', 60 + 320 * k + 10 * math.sin(t * 1.7), GY, R, stand, 1.65 + .0 * k, 3)):
        near = .5 + .5 * math.exp(-((lx - 540) / 420) ** 2); im, hd = cast_layer(lambda q: rider(q, ch, x, y, r, t + (0 if ch == 'teen' else .3), cad, 9.5, 0, st), NAVY[0], (lx, 470, 1700, (225, 235, 255), 26 * near), .40)
        c.drawOval(skia.Rect(x - r, y - 10, x + 4 * r, y + 20), fill((4, 7, 18), 170, 10)); reflect(c, im, y + 3, .30); spray(c, x, y, r, t, sd); spray(c, x + 2.9 * r, y, r, t, sd + 1, .6); c.drawImage(im, 0, 0)
    rain(c, t, 170, wind=.22); return s, hd
def s12b(t, T): s, h = race_scene(t, .0, stand=1.0); return s, None, (2.1, 330, 1180)
def s12c(t, T): s, h = race_scene(t + 1.1, ease(K(t, .3, 3.0)), stand=.9); return s, None, (1.0 + .10 * ease(K(t, 1.8, 2)), 640, 1050)


@lru_cache(None)
def finish_bg():
    s = surf(); c = s.getCanvas(); tile(c, night_far(), 500); r = random.Random(33); c.drawRect(skia.Rect(0, 1000, W, 1170), fill((20, 28, 54)))
    for row in range(3):
        for i in range(15): x = i * 78 + (row % 2) * 38 + r.uniform(-12, 12); y = 1000 + row * 46 + r.uniform(-10, 10); v = r.choice([(46, 60, 100), (58, 72, 114), (38, 50, 86)]); c.drawCircle(x, y, 30, fill(mix(v, (170, 184, 220), .35))); c.drawOval(skia.Rect(x - 40, y + 26, x + 40, y + 150), fill(v))
    c.drawRect(skia.Rect(0, 1130, W, 1162), fill((150, 160, 190))); tile(c, road(), 120); return s.makeImageSnapshot()
def finish_set(c, t, x0=520):
    c.drawImage(finish_bg(), 0, 0)
    for x in (x0 - 330, x0 + 330): c.drawRect(skia.Rect(x - 16, 560, x + 16, 1180), grad((x - 16, 0), (x + 16, 0), [C((52, 62, 92)), C((150, 164, 200)), C((40, 48, 76))]))
    c.drawRect(skia.Rect(x0 - 372, 500, x0 + 372, 640), stroke(INK, 12)); c.drawRect(skia.Rect(x0 - 372, 500, x0 + 372, 640), fill((206, 78, 44))); f = skia.Font(BOLD, 96); c.drawString('FINISH', x0 - f.measureText('FINISH') / 2, 604, f, fill((255, 248, 236)))
    for i in range(12): x = x0 - 352 + i * 64; a = 200 + 55 * math.sin(t * 6 + i); glow(c, x, 662, 80, (255, 206, 120), a * .7); c.drawCircle(x, 662, 9, fill((255, 240, 200)))
    r = random.Random(7)
    for i in range(12): p = r.random(); u = (t * 1.1 + p) % 1; 0 < u < .08 and glow(c, r.uniform(0, W), r.uniform(980, 1120), 120, (240, 246, 255), 240)
def confetti(c, t, n=90):
    r = random.Random(12)
    for _ in range(n): x, v, p = r.uniform(0, W), r.uniform(240, 460), r.uniform(0, 6); y = -120 - r.uniform(0, 700) + v * t * 1.9; c.save(); c.translate(x + 40 * math.sin(t * 2 + p), y); c.rotate(math.degrees(t * 3 + p)); c.scale(1, abs(math.sin(t * 5 + p)) + .15); c.drawRect(skia.Rect(-9, -6, 9, 6), fill(r.choice([(255, 206, 96), (238, 112, 34), (90, 190, 200), (245, 245, 245)]), 230 if y < 1500 else 0)); c.restore()
def s13a(t, T):
    s = surf(); c = s.getCanvas(); finish_set(c, t, 620); x = -420 + 420 * t + 0 * t; ar = ease(K(t, .95, .35)); tp = 1.35; tx = 640
    im, hd = cast_layer(lambda q: rider(q, 'teen', x, 1310, 132, t, 1.0 * (1 - .4 * K(t, 1, 1)), 5, 0, .25 * (1 - ar), arms=ar), (232, 236, 252), (620, 660, 1700, (255, 226, 170), 24), .34)
    chest = x + 2.45 * 132; hit = chest > tx; wv = lambda i: 16 * math.sin(t * 14 + i)
    for px, py, hh in ((tx + 62, 1180, 270), (tx - 62, 1345, 330)): c.drawLine(px, py, px, py - hh, stroke(INK, 18)); c.drawLine(px, py, px, py - hh, stroke((206, 212, 230), 9))
    def tape(pts): p = smooth(pts, False); c.drawPath(p, stroke(INK, 30)); c.drawPath(p, stroke((255, 244, 226), 21))
    if not hit: tape([(tx + 62, 930), (tx, 990 + wv(0) * .3), (tx - 62, 1035)])
    shadow(c, x + 190, 1308, 330, 180); reflect(c, im, 1314, .3); c.drawImage(im, 0, 0)
    if hit: u = K(chest - tx, 0, 200); tape([(chest + 6, 890), (chest - 70 - 150 * u, 905 + wv(0)), (chest - 110 - 330 * u, 880 + wv(1.5)), (chest - 130 - 470 * u, 910 + wv(3))])
    if t > 1.0: confetti(c, t - 1.0)
    rain(c, t, 90, a=70); return s, None if hd[0] < 200 else hd, (1.0 + .05 * t / T, 540, 1000)
def s13b(t, T):
    s = surf(); c = s.getCanvas(); finish_set(c, t + 3, 300); k = K(t, .0, 1.5); sx = 60 + 330 * k; hug = ease(K(t, 1.35, .6)); w = walk(330 * k / (SPEED(14) * 7.0), 14, 7, 8) if k < 1 else dict(feet=((-6, 0), (6, 0)), toes=(0, 0), hipo=(0, 0), hands=((0, 26), (0, 26))); b = .6 * math.sin(t * 5) * hug; o = {}
    w['hands'] = lerp(w['hands'], ((18, 6), (21, 9)), hug); w['hipo'] = lerp(w['hipo'], (0, 0), K(k, .85, .15))
    def d(q):
        person(q, 'mother', 860, 1330, 680, face=-1, hands=((9, -1), (8, -2 + b)), feet=((-4, 0), (5, 0)), tilt=10, back=0)
        o['f'] = person(q, 'father', 600, 1345, 800, face=-1, lean=2 + 5 * hug, tilt=4 + 14 * hug, back=.06, hands=lerp(((5, 25), (12, 22)), ((22, 12), (24, 14)), hug), feet=((-6, 0), (7, 0)))[0]
        person(q, 'teen', sx, 1350, 700, lean=4 + 5 * hug, tilt=-8 + 26 * hug, back=.04, hoff=(1.5 * hug, .8 * hug), **w)
    im, _ = cast_layer(d, (238, 236, 246), (560, 660, 1700, (255, 226, 170), 26), .34)
    for x_, w_ in ((sx, 130), (600, 140), (860, 130)): shadow(c, x_, 1342, w_, 180)
    reflect(c, im, 1352, .28); c.drawImage(im, 0, 0); confetti(c, t + 1.6); rain(c, t, 80, a=60); return s, o['f'], (1.06 + .10 * ease(t / T), 560, 1030)


def s14(t, T):
    v = .62; off = -190 + 0; wx = t * v * SPEED(11) * 8; s = surf(); c = s.getCanvas(); tile(c, night_far(), 900 + wx * .05); tile(c, night_mid(), -190 + wx * .62); c.drawRect(skia.Rect(0, 900, W, 1180), grad((0, 900), (0, 1180), [C((96, 124, 172), 0), C((96, 124, 172), 74)])); tile(c, road(), 700 + wx); xs = lamps(c, -190 + wx * .62); lx = min(xs, key=lambda q: abs(q - 600))
    glow(c, lx, 478, 700, (255, 204, 130), 70); w1, w2 = walk(t * v, 11, 5, 5), walk(t * v * 8 / 7.2 + .35, 11, 5, 5); mx = math.sin(t * v * 4 * math.pi)
    def d(q):
        bike(q, 432, 1322, 142, 'son', wx / 142, .5); w1['hands'] = (w1['hands'][0], (25, 5)); f = person(q, 'father', 350, 1335, 800, lean=3, tilt=8, back=.08, **w1)[0]; w2['hands'] = ((21, 15), (21, 16)); p = person(q, 'teen', 625, 1345, 720, lean=4, tilt=-10, back=.05, **w2)[0]
        sx, sy = p[0] - 12, p[1] + p[2] + 14; q.drawPath(smooth([(sx - 14, sy), (sx + 10, sy + 70), (sx + 26 + 6 * mx, sy + 116), (sx + 34, sy + 60), (sx + 22, sy)], False), stroke((40, 90, 170), 8)); q.drawCircle(sx + 26 + 6 * mx, sy + 132, 23, fill(INK)); q.drawCircle(sx + 26 + 6 * mx, sy + 132, 18, fill((250, 200, 74))); return f
    im, f = cast_layer(d, (232, 234, 250), (lx, 470, 1700, (255, 232, 196), 26), .38); c.drawOval(skia.Rect(170, 1316, 1040, 1362), fill((4, 7, 18), 180, 16)); reflect(c, im, 1342, .3); c.drawImage(im, 0, 0); rain(c, t, 40, a=45); return s, (f[0] + 60, f[1], f[2]), (1.22 - .22 * ease(K(t, 0, 3.4)), 520, 1060)


CUTS = [(0, s01), (4.0, s02), (6.6, s03), (9.9, s04), (14.6, s05), (17.4, s06), (22.4, s07), (26.3, s08), (30.7, s09), (35.7, s10), (40.4, s11), (43.7, s12a), (45.8, s12b), (46.9, s12c), (50.7, s13a), (53.2, s13b), (56.3, s14)]
XF = {6.6: .5, 14.6: .25, 22.4: .3, 40.4: .35, 56.3: .45}  # cross-fades; every other change is a hard cut
PLACE = {s07: (760, 580), s08: (760, 560), s13a: (540, 400), s13b: (640, 345), s14: (None, 385)}  # fixed subtitle places: keep clear of the wall marks, the banner and the lamp
WARMS = {s03, s04, s05, s07, s08, s09, s10}


@lru_cache(64)
def png(p): return skia.Image.open(p).convert(skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
def shot(T, i, t):
    a, f = CUTS[i]; b = CUTS[i + 1][0] if i + 1 < len(CUTS) else DUR; s, h, (z, cx, cy) = f(t - a, b - a); o = surf(); c = o.getCanvas(); z = max(1.0, z); x = min(max(cx - W / 2 / z, 0), W - W / z); y = min(max(cy - H / 2 / z, 0), H - H / z)
    c.scale(z, z); c.translate(-x, -y); c.drawImage(s.makeImageSnapshot(), 0, 0, skia.SamplingOptions(skia.CubicResampler.Mitchell())); return o.makeImageSnapshot(), h and ((h[0] - x) * z, (h[1] - y) * z, h[2] * z), f
def follow_card(c, t):
    k = t - CARD
    if k < 0: return
    al = lambda n, a, x=0, y=0: a > 0 and c.drawImage(png(f'{BRAND}/layers/{n}.png'), x, y, SO, skia.Paint(Alphaf=min(1, a)))
    c.drawPaint(fill((0, 0, 0), 205 * K(k, 0, .5))); al('question', K(k, .15, .3)); lk = K(k, .3, .5)
    if 0 < lk < 1: al('logo', .5 * lk, 26 * (1 - lk)); al('logo', .5 * lk, -26 * (1 - lk))
    al('logo', lk); [al(f'id{i}', K(k, .8 + .15 * i, .3)) for i in range(3)]; bk = K(k, 1.4, .3); al('btn_on' if k > 2.8 else 'btn', bk); ck = ease(K(k, 1.8, .8)); k > 1.8 and al('cursor', 1, 260 * (1 - ck) + 70, 420 * (1 - ck) + 262 + (6 if 2.75 < k < 2.9 else 0))
def frame(n):
    t = n / FPS; i = max(j for j, (a, _) in enumerate(CUTS) if t >= a - 1e-6); im, h, f = shot(None, i, t); a = CUTS[i][0]; o = surf(); c = o.getCanvas(); c.drawImage(im, 0, 0); warm = 1.0 if f in WARMS else 0.0
    if f is s06: warm = 1.0 if t - a < 1.85 else 0.0
    if a in XF and t - a < XF[a]: k = 1 - ease((t - a) / XF[a]); pi, ph, pf = shot(None, i - 1, t); c.drawImage(pi, 0, 0, SO, skia.Paint(Alphaf=k)); warm = warm * (1 - k) + (pf in WARMS) * k
    for x, y, tx in SUBS:
        if x <= t < y and not (t > CARD):
            al = min(K(t, x, .18), 1 - K(t, y - .18, .18)); hh = h or (540, 520, 60); m = tx.count('\n'); base = min(1290, max(430 + m * 53, hh[1] - hh[2] * 1.75 - 16)); xx = min(max(hh[0] + 20, 300), 760)
            if f in PLACE: px, py = PLACE[f]; xx, base = px or xx, py
            subtitle(c, tx, xx, base - m * 53, al)
    L = logo(); q = skia.Paint(Alphaf=.07); c.drawImageRect(L, skia.Rect.MakeXYWH(W / 2 - 65, H / 2 - 24, 130, 130 * L.height() / L.width()), SO, q); an = None
    for at, nm in ((.8, 'wm_intro'), (16, 'wm_ident'), (32, 'wm_ident'), (48, 'wm_ident')):
        p = f'{BRAND}/wmanim/{nm}/{int(round((t - at) * 30)) + 1:03d}.png'
        if t >= at and os.path.exists(p): an = p
    if t < CARD + .4: c.drawImage(png(an), 0, 196) if an else c.drawImage(png(f'{BRAND}/wm_small.png'), 48, 276, SO, skia.Paint(Alphaf=.55))
    if 34.7 < t < 37.7: k = ease(K(t, 34.7, .4)) * (1 - ease(K(t, 37.3, .4))); c.drawImage(png(f'{BRAND}/pill.png'), W / 2 - 310, 372 - 40 * (1 - k), SO, skia.Paint(Alphaf=k))  # follow pill, about half time
    g = grade(o.makeImageSnapshot(), n, .62 - .12 * warm, (1 + .03 * warm, 1, 1 - .05 * warm), .5 + .06 * warm) if t < CARD + .6 else None
    if t >= CARD: base = img(np.dstack([g, np.full(g.shape[:2], 255, np.uint8)])) if g is not None else img(np.dstack([grade(o.makeImageSnapshot(), n, .62), np.full((H, W), 255, np.uint8)])); q = surf(); q.getCanvas().drawImage(base, 0, 0); follow_card(q.getCanvas(), t); g = arr(q.makeImageSnapshot())[..., :3].copy()
    return g


if __name__ == '__main__':
    import subprocess
    from PIL import Image
    if sys.argv[1] == 'stills':
        os.makedirs(sys.argv[2], exist_ok=True)
        for x in sys.argv[3:]: Image.fromarray(frame(int(round(float(x) * FPS)))).save(f'{sys.argv[2]}/{float(x):05.2f}.jpg', quality=90)
    else:
        out, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=1440:2560:flags=lanczos', '-c:v', 'libx264', '-crf', '22', '-preset', 'fast', '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for n in range(a, b): p.stdin.write(np.ascontiguousarray(frame(n)).tobytes())
        p.stdin.close(); sys.exit(p.wait())
