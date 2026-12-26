"""3 Men. 1 Pit. Who Gets Out?  python3 pit_film.py stills <dir> t1 t2 ...  |  render <out.mp4> <frame_a> <frame_b>
Needs BRAND=<dir> (../../then-the-bell-rang/build/brand_en.sh with Q="Which one|are you?") and PLATES=<dir> for the painted plates. 120 bpm grid."""
from pit import *
DUR, CARD = 46.0, 42.0; F.CARD = CARD
TA, MO, DI = 480, 415, 355
def big(c, s, t, t0, t1, y, *a, **k): F.big(c, s, t, t0, t1, y + 56, *a, **k)   # clear of the corner logo and its handle bar
Z0 = dict(hipo=(0, 0), lean=0, hands=((-3, 26), (4, 26)), feet=((-5, 0), (5, 0)), tilt=0, hoff=(0, 0), elbow=(1, 1), knee=(-1, -1), toes=(0, 0))
def Q(**k): return dict(Z0, **k)
def go(tr, t):
    if t <= tr[0][0]: return dict(tr[0][1])
    for (a, p), (b, q) in zip(tr, tr[1:]):
        if t < b: return blend(p, q, ease((t - a) / (b - a)))
    return dict(tr[-1][1])
def giggle(p, t, ph=0.0, a=1.0): s = math.sin(t * 17 + ph); return dict(p, lean=p['lean'] + 3 * a * s, hoff=(p['hoff'][0], p['hoff'][1] + 1.3 * a * s), hipo=(p['hipo'][0], p['hipo'][1] + .9 * a * abs(s)))
def breathe(p, t, a=1.0): s = math.sin(t * 3.2); return dict(p, hoff=(p['hoff'][0], p['hoff'][1] + .5 * a * s), hipo=(p['hipo'][0], p['hipo'][1] + .35 * a * s))
STD, AKI, HYP, LA1, LA2, C0, C1 = Q(**STAND), Q(**AKIMBO), Q(**HYPE), Q(**LAUGH), Q(**BEND), Q(**CHOP0), Q(**CHOP1)
SITB = Q(hipo=(-6, 36), lean=-6, hands=((9, 21), (10, 20)), feet=((17, 0), (22, 0)), knee=(-1, -1), tilt=10)          # sits on the ground, knees up
SITSAD = Q(hipo=(-6, 36), lean=14, hands=((17, 12), (18, 13)), feet=((16, 0), (21, 0)), tilt=26, hoff=(2, 1.5))
BACK = Q(hands=((-12, -8), (10, 12)), elbow=(-1, 1), feet=((-7, 0), (12, -5)), toes=(-30, -40), tilt=-10)            # flat on the back (with rot -90)
FLAIL = Q(hands=((14, -17), (-13, -16)), elbow=(1, -1), feet=((-12, -8), (13, -12)), toes=(30, -20), tilt=-20, lean=-8)
def onstairs(p, kb=0): return dict(p, feet=((p['feet'][0][0], p['feet'][0][1]), (p['feet'][1][0] + 3, p['feet'][1][1])))
def chop(t, hits, side=0):
    """Pose for a row of blows; side = 1 when he works on a stair (front foot one ledge higher is not needed: he stands on one ledge)."""
    nx = next((h for h in hits if h >= t - .16), None); 
    if nx is None: return dict(C0)
    u = t - nx
    if u >= 0: return dict(C1) if u < .08 else blend(C1, C0, ease((u - .08) / .10))
    k = K(u, -.09, .09); return blend(C0, C1, k * k) if u > -.09 else dict(C0)
def tag(c, s, t, t0, x, y, v=(255, 255, 255), size=40):
    if t < t0: return
    f = skia.Font(BLACK, size); k = min(1, (t - t0) / .12); z = 1.6 - .6 * k; w = f.measureText(s); c.save(); c.resetMatrix(); c.translate(x, y); c.scale(z, z); r = skia.RRect.MakeRectXY(skia.Rect(-w / 2 - 20, -size * .95, w / 2 + 20, size * .38), 12, 12); c.drawRRect(r, fill((10, 10, 18), 225 * k)); c.drawString(s, -w / 2, 0, f, fill(v, 255 * k)); c.restore()
GOLD, BLUE, GREEN = (255, 196, 70), (104, 190, 255), (128, 226, 140)


def three(c, t, tl=0.0):
    """The three of them on the floor, small talk poses."""
    man(c, 'talent', -270, 96, TA, t, **breathe(AKI, t)); j = abs(math.sin(t * 7.8)); man(c, 'motiv', 20, 110 - 46 * j, MO, t, **dict(HYP, feet=((-7, -3 * j), (7, -3 * j)), toes=(24 * j, 24 * j))); return man(c, 'disc', 285, 104, DI, t, **breathe(dict(STD, tilt=-14), t))


# ---- scenes: f(canvas, t since start, T length, absolute time)
def s01(c, t, T, A):   # straight down into the hole
    k = t / T; r = random.Random(4); cx, cy = 540, 1090; c.drawPaint(fill((80, 134, 66))); n = 15; z = 1 + .30 * ease(k); spin = 3 * k
    for i in range(n):
        d = 1 + i * .62; R = 1130 / d * z ** (1 + i * .02); lv = 1 - i / n; ox, oy = cx + 10 * math.sin(i * 1.7), cy - 8 * i; q = random.Random(i); m = 34
        p = smooth([(ox + R * q.uniform(.93, 1.05) * math.cos(6.283 * j / m + spin * .01), oy + R * .98 * q.uniform(.93, 1.05) * math.sin(6.283 * j / m)) for j in range(m)])
        v = mix((26, 30, 50), (214, 172, 128), lv ** 2.2) if i else (92, 146, 74); c.drawPath(p, stroke(INK, 10 * lv + 3)); c.drawPath(p, grad((ox - R, oy - R), (ox + R, oy + R), [C(dark(v, .62)), C(v), C(mix(v, (255, 236, 200), .25))])); c.save(); c.clipPath(p, doAntiAlias=True)
        for _ in range(34): a = q.uniform(0, 6.283); e = R * q.uniform(.80, 1.0); w = R * .16; c.save(); c.translate(ox + e * math.cos(a), oy + e * math.sin(a)); c.rotate(math.degrees(a)); c.drawOval(skia.Rect(-w * .3, -w * .6, w * .3, w * .6), fill(q.choice([dark(v, .72), mix(v, (255, 240, 214), .20)]), 110, 3)); c.restore()
        c.restore()
    R = 150 * z; ox, oy = cx, cy - 8 * n; c.drawCircle(ox, oy, R, fill((132, 128, 140))); glow(c, ox, oy, 300 * z, (214, 226, 255), 120)
    if t > .0: g = random.Random(2); [c.drawPath(pth([(x, y), (x + 9, y - 60 - 40 * g.random()), (x + 18, y)], True), fill(g.choice([(86, 142, 64), (120, 176, 84), (58, 104, 54)]))) for x, y in [(g.uniform(-20, 1100), g.choice([g.uniform(-10, 40), g.uniform(1890, 1960)])) for _ in range(120)]]
    c.save(); c.translate(ox, oy + 60 * z); c.scale(.26 * z, .26 * z)
    cast(c, lambda q: three(q, A), (232, 232, 240), (540, 800, 900, (255, 240, 210), 40), .2, sh=((-270, 96, 120), (20, 110, 100), (285, 104, 90))); c.restore()
    u = K(t, 1.9, .9); 0 < u < 1 and chips(c, 830 - 260 * u, 260 + 760 * u * u, .2, 1.4 * (1 - .7 * u), 3, 5); big(c, '3 MEN.|*1 PIT.*', t, -.2, T, 400, 150, slam=False)


def s02(c, t, T, A):
    view(c, 1.18 + .08 * t / T, 10, -330); shaft(c, A, 95); o = actors(c, lambda q: three(q, A), sh=((-270, 98, 130), (20, 112, 105), (285, 106, 95)))
    big(c, 'WHO|*GETS OUT?*', t, 0, T, 420, 132); [tag(c, n, t, a, x, y, v, 38) for n, a, x, y, v in (('TALENT', .5, 205, 890, GOLD), ('MOTIVATION', 1.0, 540, 945, BLUE), ('DISCIPLINE', 1.5, 865, 1035, GREEN))]


def s03(c, t, T, A):   # TALENT: one giant jump
    up, land = .75, 2.0; crouch = Q(lean=30, hipo=(-6, 20), hands=((-16, 14), (-18, 10)), feet=((-9, 0), (9, 0)), tilt=10); leap = Q(lean=8, hands=((9, -24), (15, -23)), feet=((-13, -4), (3, 6)), toes=(48, 40), tilt=-24); k = K(t, up, land - up); y = -1050 * 4 * k * (1 - k) if 0 < k < 1 else 0
    sk = shake(t, land, 40, .5); view(c, 1.12, 40, -300 + y * .86, sk['dx'], sk['dy']); shaft(c, A, 90)
    if t < land: p = go([(0, AKI), (.25, AKI), (.62, crouch), (up + .1, leap), (1.35, leap), (1.62, FLAIL), (land, FLAIL)], t); rot = -90 * ease(K(t, 1.4, land - 1.4))
    else: p, rot = dict(BACK), -90; y = -22 * abs(math.sin(math.pi * K(t, land, .22))) * (t < land + .22)
    def d(q): man(q, 'motiv', 330, 60, MO * .94, A, face=-1, **HYP); return man(q, 'talent', 40 + 150 * K(t, 1.4, .6), 110 + y - (46 if rot < -60 else 0), TA, A, rot=rot, **p)
    actors(c, d, sh=((40, 110, 130 * (1 - .6 * min(1, -y / 900))), (330, 60, 95)))
    if up < t < up + .7: [c.drawLine(40 + x, 110 + y + 150 + 60 * i, 40 + x, 110 + y + 420 + 90 * i, stroke((236, 242, 255), 7, 120 * (1 - k))) for i, x in enumerate((-120, -60, 70, 130))]
    puff(c, 40, 115, t - up, 200); puff(c, 120, 120, t - land, 330, 5); big(c, 'DAY 1.', t, 0, .8, 420, 150); quote(c, '"EASY."', t, .1, 1.35, 420, 560, 84); big(c, '*NOPE.*', t, land, T, 420, 160)


def s04(c, t, T, A):   # MOTIVATION: runs at the wall
    a, b, e = .95, 1.45, 2.05; sk = shake(t, e, 26, .35); view(c, 1.12, 210, -330 - 190 * ease(K(t, a, .4)) + 190 * ease(K(t, b, .55)), sk['dx'], sk['dy']); shaft(c, A, 80); 
    if t < a: x, y, rot, p = lerp(-420, 555, t / a), 108, 0, Q(**runp(t * 17, 1.05, 18)); p['hands'] = (p['hands'][0], p['hands'][1])
    elif t < b: k = K(t, a, b - a); x, y, rot, p = 600, 60 - 640 * math.sin(k * math.pi / 2), -78 * min(1, k * 4), Q(**runp(t * 21, .9, 4)); x = lerp(555, edge(1, y) - 14, min(1, k * 4))
    elif t < e: k = K(t, b, e - b); x, y, rot, p = lerp(edge(1, -580) - 14, 530, ease(k)), -580 + 690 * k * k, -78 + 70 * min(1, k * 1.8), blend(FLAIL, Q(**dict(HYPE, hands=((20, -14), (16, -20)), elbow=(1, 1))), .5)
    else: x, y, rot, p = 530, 112, 0, giggle(dict(SITB, tilt=24), t, 0, .25); 
    def d(q): man(q, 'talent', -120, 50, TA * .96, A, **giggle(LA1, A)); return man(q, 'motiv', x, y, MO, A, rot=rot, face=1 if t < e else -1, **p)
    actors(c, d, sh=((-120, 52, 130), (x if t < a or t > e else 560, 112, 100)))
    if b < t < e: r = random.Random(int(t * 30)); [c.drawLine(x + 60 + r.uniform(-20, 20), y - 380 - r.uniform(0, 160), x + 60 + r.uniform(-20, 20), y - 200, stroke((214, 218, 232), 6, 120)) for _ in range(5)]
    [puff(c, lerp(-420, 555, q / a), 112, t - q, 60, int(q * 10)) for q in (.1, .3, .5, .7)]; puff(c, 540, 115, t - e, 260, 8); chips(c, 625, -150, t - b - .15, 1.1, 4); quote(c, '"LET\'S GOOO!"', t, 0, b, 480, 560, 84); big(c, '*NOPE.*', t, e, T, 420, 160)


def carve_close(c, t, A, hits, n0, m, z=1.75, mudk=0.0, zoom=.0, text=True, off=(0, -190), look=0, amb=46):
    """He stands on ledge n0 (0 = floor) and cuts n0 + 1, n0 + 2 ... one per blow in hits; returns the hit point."""
    done = sum(t >= h for h in hits); k = n0; x, y, d = ledge(k) if k else (ledge(1)[0] - 62, 0, 1); nx, ny, _ = ledge(k + 1); p = chop(t, hits); last = [h for h in hits if t >= h]; u = t - last[-1] if last else 9; sk = shake(t, last[-1], 12, .22) if last else dict(dx=0, dy=0)
    view(c, z + zoom, x + 40 * d + off[0], y + off[1], sk['dx'], sk['dy']); return x, y, d, nx, ny, p, done, u


def s05(c, t, T, A):   # DISCIPLINE: one ledge
    hits = (.5, 1.0, 1.5); x, y, d, nx, ny, p, done, u = carve_close(c, t, A, hits, 0, 'day', 1.85, zoom=.12 * t / T, off=(30, -190)); 
    if done: stairs(c, 1, (.45, .75, 1)[done - 1]) if done == 3 else step(c, nx, ny, 56 * (.4 + .25 * done), 1, 1)
    shaft(c, A, 70, x=620); o = actors(c, lambda q: man(q, 'disc', x - 28, 22, DI, A, **p), sh=((x - 20, 24, 90),), lx=700); chips(c, nx - 6, ny + 4, u, .8, done); big(c, 'ONE|*STEP.*', t, 0, T, 420, 140)


def s06(c, t, T, A):   # they laugh
    view(c, 1.13, -40, -270, rot=-1.5 + t); stairs(c, 1); shaft(c, A, 60, x=420)
    def d(q): man(q, 'disc', -400, 40, DI, A, **dict(STD, tilt=12)); man(q, 'talent', 90, 130, TA * 1.12, A, face=-1, **giggle(Q(**POINT), A)); man(q, 'motiv', 380, 150, MO * 1.12, A, face=-1, **giggle(LA2, A, 2))
    actors(c, d, sh=((-400, 42, 90), (90, 132, 150), (380, 152, 130))); quote(c, '"ONE STEP? HAHA!"', t, .1, T, 507, 480, 74)


def panel(c, i, u, draw):
    """Horizontal third of the frame; u = seconds since it slid in."""
    if u < 0: return
    k = 1 - (1 - min(1, u / .16)) ** 3; x = (1 - k) * (1080 if i % 2 else -1080); y0, y1 = (0, 560, 960)[i], (560, 960, 1920)[i]; r = skia.Rect(0, y0, W, y1); s = surf(); q = s.getCanvas(); q.save(); q.clipRect(r); draw(q, y0, y1); q.restore(); c.drawImage(s.makeImageSnapshot(), x, 0)
    for y in ((y0,) if i == 0 else (y0,)): i and c.drawRect(skia.Rect(x, y - 7, x + W, y + 7), fill((10, 10, 16)))
def s07(c, t, T, A):   # three stripes, days go by
    c.drawPaint(fill((10, 10, 16)))
    def top(q, a, b): q.save(); q.translate(0, -960 + 330); view(q, 1.2, -150, -40); mood(q, 'dusk'); actors(q, lambda z: man(z, 'talent', 60, 66, TA, A, rot=-90, **dict(BACK, hands=((-7, -13), (3, 20 + math.sin(A * 3))), elbow=(-1, 1), feet=((-6, 0), (9, -3)))), 'dusk', sh=((-150, 74, 260),)); q.restore()
    def mid(q, a, b): q.save(); q.translate(0, -960 + 760); view(q, 1.15, 160, -30); mood(q, 'day'); actors(q, lambda z: man(z, 'motiv', 300, 110, MO, A, face=-1, **breathe(SITSAD, A)), sh=((300, 112, 130),)); q.restore()
    day = 2 if t < 3 else min(46, int(2 + 44 * ease(K(t, 3, 2.4)))); hits = [2.5 + .5 * i for i in range(7)]
    def low(q, a, b):
        n = day; x, y, d = ledge(n); last = [h for h in hits if t >= h]; u = t - last[-1] if last else 9; sk = shake(t, last[-1], 9, .2) if last else dict(dx=0, dy=0); m = 'day' if n % 6 < 4 else 'night'; q.save(); q.translate(0, 590); view(q, 1.45, x + 60 * d, y - 90, sk['dx'], sk['dy']); mood(q, m); stairs(q, n + (u < .3)); p = chop(t, hits)
        actors(q, lambda z: man(z, 'disc', x - 4 * d, y - 4, DI, A, face=d, mud=min(.5, n / 90), **dict(p, feet=((-7, 0), (6, 0)))), m); chips(q, x + 50 * d, y - 52, u, .8, n); q.restore()
    panel(c, 0, t, top); panel(c, 1, t - .75, mid); panel(c, 2, t - 1.5, low)
    if t > .15: quote(c, '"TOMORROW."', t, .15, T, 740, 380, 60)
    if t > .9: quote(c, '"NOT IN THE MOOD."', t, .9, T, 330, 660, 48)
    if t > 1.5: big(c, 'ONE MORE|*STEP.*', t, 1.6, 3.0, 1050, 96)
    if t >= 3: big(c, f'DAY *{day}*', 1, 0, 9, 1090, 124)


def s08(c, t, T, A):   # day 47: the ledge breaks
    x, y, d = ledge(46); br, land = 1.0, 2.35; hits = (.5,); k = K(t, br + .12, land - br - .12); fy = (0 - y + 110) * k * k; sk = shake(t, br, 18, .3) if t < land else shake(t, land, 60, .6); follow = y - 150 + fy * .985 if t > br else y - 150; view(c, 1.5 - .35 * ease(K(t, br, .8)), lerp(x, 60, ease(K(t, br, 1.2))), min(follow, -260), sk['dx'], sk['dy']); mood(c, 'storm'); stairs(c, 46, skip=(46,) if t > br else ()); fx, yy = lerp(x, 60, K(t, br, land - br)), y + fy
    if t > br: r = random.Random(3); [(c.save(), c.translate(x + r.uniform(-60, 60) + 40 * (t - br), y + (1500 + 260 * i) * (t - br - .02 * i) ** 2), c.rotate(400 * (t - br) + 60 * i), c.drawPath(pth([(-18, -12), (14, -16), (22, 8), (-8, 16)], True), stroke(INK, 5)), c.drawPath(pth([(-18, -12), (14, -16), (22, 8), (-8, 16)], True), fill((150, 162, 190))), c.restore()) for i in range(6)]
    if t < br: p, rot = chop(t, hits), 0
    elif t < land: p, rot = blend(C0, FLAIL, K(t, br, .15)), -40 * K(t, br, .3) - 50 * K(t, br + .3, .9)
    else: p, rot = dict(BACK), -90
    actors(c, lambda q: man(q, 'disc', fx + (150 if rot < -80 else 0) * K(t, land - .2, .2), (yy if t < land else 110 - 24 * abs(math.sin(math.pi * K(t, land, .22))) * (t < land + .22)) - 4 - (30 if t >= land else 0), DI, A, face=d if t < br else 1, rot=rot, mud=.5, **p), 'storm', a=70); chips(c, x + 50 * d, y - 50, t - .5, .8, 4)
    if br < t < land: r = random.Random(int(t * 30)); c.save(); c.resetMatrix(); [c.drawLine(q, a, q, a + 420, stroke((214, 226, 255), 5, 80)) for q, a in [(r.uniform(0, W), r.uniform(-200, H)) for _ in range(26)]]; c.restore()
    puff(c, 60, 110, t - land, 340, 9, (120, 116, 130)); c.save(); c.resetMatrix(); rain(c, A, 170, a=120); c.restore(); big(c, 'DAY *47.*', t, 0, br, 420, 150)


def s09(c, t, T, A):   # they laugh again
    view(c, 1.16 + .06 * t / T, 20, -230); mood(c, 'storm'); lie = dict(BACK, hoff=(0, .4 * math.sin(A * 4)))
    def d(q): man(q, 'talent', -330, 24, TA, A, **giggle(Q(**POINT), A)); man(q, 'motiv', -120, 30, MO, A, **giggle(LA2, A, 1)); return man(q, 'disc', 400, 100, DI * 1.05, A, rot=-90, mud=1, **lie)
    actors(c, d, 'storm', sh=((-330, 26, 120), (-120, 32, 110), (260, 110, 200)), a=80); c.save(); c.resetMatrix(); rain(c, A, 150, a=110); c.restore(); big(c, 'HE FELL.', t, 0, 1.0, 420, 150); quote(c, '"TOLD YOU. HAHA!"', t, 1.0, T, 480, 480, 72)


def s10(c, t, T, A):   # day 48: again
    kn = Q(**dict(KNEEL, hands=((8, 24), (13, 26)))); gr = dict(kn, hands=((8, 22), (17, 25)), lean=32); x0 = ledge(1)[0] - 62
    if t < 1.0: view(c, 2.7 + .25 * t, x0 + 60, -66); mood(c, 'dawn'); shaft(c, A, 60, (255, 226, 190), 640); actors(c, lambda q: man(q, 'disc', x0, 26, DI, A, mud=1, **go([(0, kn), (.45, gr), (.55, gr), (.95, dict(kn, tilt=-6, lean=16))], t)), 'dawn', sh=((x0, 28, 110),), a=60); big(c, 'DAY *48.*', t, 0, 1.0, 420, 150); return
    hits = (1.5, 2.0); x, y, d = ledge(45); u = t - 2 if t >= 2 else t - 1.5; sk = shake(t, 2.0 if t >= 2 else 1.5, 20, .3); view(c, 1.95 + .1 * t, x + 30 * d, y - 205, sk['dx'], sk['dy']); mood(c, 'dawn'); stairs(c, 45); t >= 2 and stairs(c, 46); shaft(c, A, 70, (255, 226, 190), 560)
    actors(c, lambda q: man(q, 'disc', x - 4 * d, y - 4, DI, A, face=d, mud=1, **dict(chop(t, hits), feet=((-7, 0), (6, 0)))), 'dawn', a=60); chips(c, x + 50 * d, y - 52, u, 1.1, 6, 24); big(c, 'HE CUT IT|*AGAIN.*', t, 1.0, T, 410, 132)


SHOTS = [(0, 55, 1.5, 'day', 60), (1, 63, .52, 'dusk', 60), (2, 74, 1.7, 'night', 67), (3, 86, .95, 'dawn', 78), (4, 98, 1.45, 'day', 90)]
def s11(c, t, T, A):   # the climb, one shot per second
    i, n, z, m, day = SHOTS[min(4, int(t))]; u = t - i; n += int(u >= .5); x, y, d = ledge(n); h = .5 if u >= .5 else 0; hits = (0, .5, 1.0); sk = shake(u, h, 13 * z, .22); view(c, z + .10 * u * z, x * (.8 if z > 1 else 0) + 30 * d, y - 150 + (560 if z < .6 else 0), sk['dx'], sk['dy']); mood(c, m); stairs(c, n + 1); shaft(c, A, 70 + 14 * i, (255, 232, 196) if m != 'night' else (190, 210, 255)); p = dict(chop(u, hits), feet=((-7, 0), (6, 0)))
    actors(c, lambda q: man(q, 'disc', x - 4 * d, y - 4, DI, A, face=d, mud=.6, **p), m, a=50 + 8 * i, dim=.16); chips(c, x + 50 * d, y - 52, u - h, .9 if z > .6 else 1.6, n)
    if m == 'night': c.save(); c.resetMatrix(); rain(c, A, 90, a=70); c.restore()
    big(c, f'DAY *{n + 1}*', 1, 0, 9, 420, 170)


def s12(c, t, T, A):   # the last ledge: he steps up on to the grass and straightens. No text, no drum.
    x, y, d = ledge(99); q = 99 + ease(K(t, .45, .5)) ; f = q - 99; bx, by = x + 49.5 * f - 4, y - 4 - 56 * f + 14 * f; u = DI / 100; view(c, 1.62 - .24 * ease(K(t, .4, 1.8)), x * .86 - 40 * K(t, .4, 1.8), lerp(RIM - 60, RIM - 210, ease(K(t, .3, 1.6)))); stairs(c, 100)
    lift = ease(K(t, .30, .40)); back = ease(K(t, .75, .40)); nf = (lerp(x + 16, x + 72, lift), lerp(y - 4, RIM + 8, lift) - 46 * math.sin(math.pi * lift)); ff = (lerp(x - 24, x + 22, back), lerp(y - 4, RIM + 8, back) - 40 * math.sin(math.pi * back))
    tired = Q(lean=24, hipo=(-1, 8), hands=((10, 21), (12, 22)), tilt=20); push = Q(lean=26, hipo=(2, 7), hands=((12, 18), (13, 17)), tilt=8); tall = Q(hands=((5, 24), (0, 26)), lean=-3, tilt=-14)
    p = go([(0, tired), (.35, tired), (.8, push), (1.15, dict(push, lean=14)), (1.7, tall), (T, tall)], t); p['feet'] = (((ff[0] - bx) / u, (ff[1] - by) / u), ((nf[0] - bx) / u, (nf[1] - by) / u)); glow(c, 60, RIM - 520, 1500, (255, 240, 200), 120)
    actors(c, lambda z: man(z, 'disc', bx, by, DI, A, face=1, tool=False, mud=.6, **p), 'dawn', lx=560, ly=300, dim=.2, a=90); c.save(); c.resetMatrix(); c.drawPaint(fill((255, 246, 224), 225 * (1 - ease(K(t, .05, .9))))); c.restore()


def s13(c, t, T, A):   # one line, one man, one beat
    if t < 1: view(c, 1.75 + .1 * t, -150, -100); mood(c, 'dusk'); actors(c, lambda q: man(q, 'talent', -190, 60, TA, A, **breathe(dict(SITB, tilt=-30, hoff=(-1, 0)), A)), 'dusk', sh=((-190, 62, 160),)); big(c, 'TALENT|*WAITED.*', t, 0, 1, 410, 132)
    elif t < 2:
        view(c, 1.9 + .1 * (t - 1), 120, -70); mood(c, 'dusk'); actors(c, lambda q: man(q, 'motiv', 200, 40, MO * .9, A, band=False, **breathe(SITSAD, A)), 'dusk', sh=((200, 42, 130),))
        c.save(); c.translate(-10, 128); c.rotate(-6); [(c.drawPath(z, stroke(INK, 24)), c.drawPath(z, stroke(dark(BAND, .9), 17))) for z in (smooth([(-120, 14), (-50, -16), (20, 12), (90, -8)], False), smooth([(90, -8), (128, 16), (160, 0)], False))]; c.restore(); big(c, 'MOTIVATION|*QUIT.*', t, 1, 2, 410, 132)
    else: view(c, .98 - .08 * (t - 2), 0, RIM - 300); glow(c, 60, RIM - 520, 1300, (255, 240, 200), 140); actors(c, lambda q: man(q, 'disc', 60, RIM + 8, DI * 1.15, A, tool=False, mud=.6, **go([(2, Q(hands=((5, 24), (0, 26)), feet=((-8, 0), (8, 0)))), (2.35, Q(hands=((13, -22), (-13, -21)), elbow=(1, -1), feet=((-9, 0), (9, 0)), tilt=-14)), (9, Q(hands=((13, -23), (-13, -22)), elbow=(1, -1), feet=((-9, 0), (9, 0)), tilt=-14))], t)), 'dawn', ly=700, dim=.3, a=60); big(c, 'DISCIPLINE|*CLIMBED.*', t, 2, T, 410, 132)


def s14(c, t, T, A):   # the whole pit: his hundred ledges are still there
    z = 1.16 - .16 * ease(K(t, 0, 2.6)); c.translate(540, 260); c.scale(z, z); c.translate(-540, -260); c.drawImage(plate_wide(), 0, 0); c.translate(540, 1640); c.scale(WZ, WZ); lit = int(100 * K(t, .1, 1.3))
    for k in range(1, 101):
        x, y, d = ledge(k); on = k <= lit; c.drawRect(skia.Rect(x - 27, y - 12, x + 27, y + 24), stroke(INK, 14)); c.drawRect(skia.Rect(x - 27, y - 12, x + 27, y + 24), fill((255, 226, 150) if on else (150, 162, 190))); on and k % 2 and glow(c, x, y, 120, (255, 206, 120), 70)
    k = K(t, 2.0, 2.2); s = 5 * k; n = int(s); f = s - n; a = ledge(1)[0] - 62
    def d(q):
        man(q, 'disc', 60, RIM + 8, DI * 1.35, A, mud=.4, **Q(hands=((5, 24), (0, 26)), feet=((-8, 0), (8, 0)))); man(q, 'motiv', 330, 60, MO * 1.25, A, face=-1, **SITSAD); man(q, 'talent', a + 49.5 * s + 40 * (1 - K(t, 1.6, .5)), 60 - 56 * s - 60 * K(t, 1.6, .5), TA * 1.25, A, **(Q(**runp(t * 9, .7, 6)) if t > 1.5 else dict(STD, tilt=-22)))
    actors(c, d, dim=.1); big(c, 'THE STEPS ARE|*STILL THERE.*', t, .1, 2.0, 420, 112); big(c, 'YOUR|*TURN.*', t, 2.0, T + .1, 420, 170)


CUTS = [(0, s01), (3, s02), (5.5, s03), (8.5, s04), (11, s05), (13, s06), (15, s07), (20.5, s08), (23.5, s09), (25.5, s10), (28, s11), (33, s12), (35.5, s13), (38.5, s14)]
FLASH = [(5.5, .7), (7.5, .6), (22.85, 1), (27.5, .8), (28, .8), (29, .7), (30, .7), (31, .7), (32, .8), (32.5, .9), (37.5, .8)]; RGBS = [(7.5, 14), (10.55, 10), (22.85, 28), (27.5, 12), (32.5, 18)]
def frame(n):
    t = n / FPS; i = max(j for j, (a, _) in enumerate(CUTS) if t >= a - 1e-6); a, f = CUTS[i]; b = CUTS[i + 1][0] if i + 1 < len(CUTS) else CARD; tt = min(t, CARD + .4); o = surf(); c = o.getCanvas(); c.clear(skia.ColorBLACK); c.save(); f(c, tt - a, b - a, tt); c.restore()
    if t < CARD:
        L = logo(); c.drawImageRect(L, skia.Rect.MakeXYWH(W / 2 - 65, H / 2 - 24, 130, 130 * L.height() / L.width()), SO, skia.Paint(Alphaf=.07)); an = None
        for at, nm in ((.8, 'wm_intro'), (13.2, 'wm_ident'), (23.6, 'wm_ident'), (29.0, 'wm_ident')):
            p = f'{BRAND}/wmanim/{nm}/{int(round((t - at) * 30)) + 1:03d}.png'
            if t >= at and os.path.exists(p): an = p
        c.drawImage(png(an), 0, WMY) if an else c.drawImage(png(f'{BRAND}/wm_small.png'), 48, 80 + WMY, SO, skia.Paint(Alphaf=.55))
    if 25.7 < t < 28.0: k = ease(K(t, 25.7, .3)) * (1 - ease(K(t, 27.7, .3))); c.drawImage(png(f'{BRAND}/pill.png'), 507 - 310, 1236 + 40 * (1 - k), SO, skia.Paint(Alphaf=k))
    for x, k in FLASH:
        if 0 <= t - x < .16: c.drawPaint(fill((255, 250, 240), 110 * k * (1 - (t - x) / .16) ** 1.5))
    g = grade(o.makeImageSnapshot(), n, .50, (1.02, 1, .99), .46)
    for x, px in RGBS:
        u = t - x
        if 0 <= u < .3: d = int(px * (1 - u / .3)); g = g.copy(); g[..., 0] = np.roll(g[..., 0], d, 1); g[..., 2] = np.roll(g[..., 2], -d, 1)
    if t >= CARD: q = surf(); q.getCanvas().drawImage(img(np.dstack([g, np.full((H, W), 255, np.uint8)])), 0, 0); follow_card(q.getCanvas(), t); g = arr(q.makeImageSnapshot())[..., :3].copy()
    return g


if __name__ == '__main__':
    import subprocess
    from PIL import Image
    if sys.argv[1] == 'stills':
        os.makedirs(sys.argv[2], exist_ok=True)
        for x in sys.argv[3:]: Image.fromarray(frame(int(round(float(x) * FPS)))).save(f'{sys.argv[2]}/{float(x):05.2f}.jpg', quality=90)
    else:
        out, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=1440:2560:flags=lanczos', '-c:v', 'libx264', '-crf', '21', '-preset', 'fast', '-maxrate', '12M', '-bufsize', '24M', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for n in range(a, b): p.stdin.write(np.ascontiguousarray(frame(n)).tobytes())
        p.stdin.close(); sys.exit(p.wait())
