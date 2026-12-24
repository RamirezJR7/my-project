"""Then the Bell Rang: full film. python3 film.py stills <dir> t1 t2 ...  |  python3 film.py render <out.mp4> <frame_a> <frame_b>
Needs BRAND=<dir> made by brand_en.sh. Cuts, blows and words sit on a 120 bpm grid (0.5 s)."""
from sets import *
DUR, CARD = 64.0, 60.0
BRAND = os.environ.get('BRAND', 'brand'); BLACK = skia.Typeface.MakeFromFile(FONT + 'Inter-Black.otf')
HB, CH = 'hb', 'champ'
def body(k):   # hero's build: 0 = day 1, 1 = day 1,000
    a, b = BOX['hero'], BOX['hero2']; BOX['hb'] = dict(b, **{n: a[n] + (b[n] - a[n]) * k for n in ('w', 'wa', 'aw', 'lw', 'head')})
body(1); BOX['champ_b'] = dict(BOX['champ'], glove=None)


def act(tr, t):
    """tr = [(time, pose dict)]; eased interpolation between key poses."""
    if t <= tr[0][0]: return dict(tr[0][1])
    for (a, p), (b, q) in zip(tr, tr[1:]):
        if t < b: return blend(p, q, ease((t - a) / (b - a)))
    return dict(tr[-1][1])
def cam(c, z=1.0, cx=540, cy=960, dx=0.0, dy=0.0, rot=0.0, clamp=True):
    if clamp: hw, hh = 540 / z, 960 / z; cx = min(max(cx, OX + hw + 24), OX + BW - hw - 24); cy = min(max(cy, OY + hh + 24), OY + BH - hh - 24)
    c.translate(540 + dx, 960 + dy); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy)
def shake(t, t0, amp=26, d=.42):
    u = t - t0
    if not 0 <= u < d: return dict(dx=0.0, dy=0.0)
    e = amp * (1 - u / d) ** 2; return dict(dx=e * math.sin(u * 95), dy=e * math.cos(u * 78))
def cast(c, draw, tint=(236, 226, 224), light=(540, 300, 1700, (255, 226, 180), 40), dim=.40, sh=()):
    """Characters on their own lit layer, using the camera already on c."""
    for x, y, w in sh: c.drawOval(skia.Rect(x - w, y - 20, x + w, y + 24), fill((8, 8, 20), 165, 13))
    m = c.getTotalMatrix(); im, o = cast_layer(lambda q: (q.concat(m), draw(q))[1], tint, light, dim); c.save(); c.resetMatrix(); c.drawImage(im, 0, 0); c.restore(); return o
def man(c, ch, p, h, x, y, face=1, rot=0, **k):
    p = dict(p); x += p.pop('x', 0); y += p.pop('y', 0); rot = p.pop('rot', rot)
    if not rot: return boxer(c, ch, x, y, h, face=face, **p, **k)
    c.save(); c.translate(x, y); c.rotate(rot); r = boxer(c, ch, 0, 0, h, face=face, **p, **k); c.restore(); a = math.radians(rot); T = lambda q: (x + q[0] * math.cos(a) - q[1] * math.sin(a), y + q[0] * math.sin(a) + q[1] * math.cos(a), *q[2:]); return tuple(T(q) for q in r)
def XP(**k): return dict(P(**{n: v for n, v in k.items() if n not in ('x', 'y', 'rot')}), x=k.get('x', 0), y=k.get('y', 0), rot=k.get('rot', 0))


def lines(c, x, y, a, n=30, r0=230, seed=1, v=(255, 255, 255)):
    r = random.Random(seed)
    for _ in range(n): th = r.uniform(0, 6.283); r1 = r0 * r.uniform(.9, 1.5); L = r.uniform(300, 1100); w = r.uniform(5, 17); q = (math.cos(th), math.sin(th)); c.drawPath(pth([(x + q[0] * r1, y + q[1] * r1), (x + q[0] * (r1 + L) - q[1] * w, y + q[1] * (r1 + L) + q[0] * w), (x + q[0] * (r1 + L) + q[1] * w, y + q[1] * (r1 + L) - q[0] * w)], True), fill(v, a))
def impact(c, x, y, u, s=1.0, seed=1):
    """Burst at the contact point, u = seconds since contact."""
    if not 0 <= u < .55: return
    r = random.Random(seed); k = min(1, u / .10)
    if u < .22:
        n = 11; pts = [(x + (R * (1.0 if j % 2 else .42)) * math.cos(j * math.pi / n), y + (R * (1.0 if j % 2 else .42)) * math.sin(j * math.pi / n)) for j in range(2 * n) for R in [s * 118 * (.55 + .45 * k) * r.uniform(.75, 1.2)]]; a = 255 * (1 - K(u, .07, .10)); c.drawPath(pth(pts, True), stroke(INK, 10, a)); c.drawPath(pth(pts, True), fill((255, 244, 214), a)); glow(c, x, y, 420 * s, (255, 190, 110), 200 * (1 - u / .22)); lines(c, x, y, 120 * (1 - u / .22), seed=seed)
    for _ in range(26): th, sp = r.uniform(0, 6.283), r.uniform(300, 1300) * s; px, py = x + math.cos(th) * sp * u, y + math.sin(th) * sp * u + 900 * u * u; c.drawCircle(px, py, r.uniform(2.5, 8) * s, fill((226, 240, 255), 230 * (1 - u / .55)))
def trail(c, pts, w, v=(255, 255, 255), a=120):
    """Tapered swoosh through the last fist positions (old to new)."""
    n = len(pts); [c.drawLine(*p, *q, stroke(v, w * (i + 1) / n, a * (i + 1) / n, 5)) for i, (p, q) in enumerate(zip(pts, pts[1:]))]
def dust(c, x, y, u, w=260, seed=3):
    if not 0 < u < 1.4: return
    r = random.Random(seed); [c.drawCircle(x + s_ * (40 + w * r.uniform(.3, 1.2) * (1 - math.exp(-3 * u))), y - r.uniform(0, 90) * u, r.uniform(18, 60) * (.5 + u), fill((214, 220, 234), 85 * (1 - u / 1.4), 16)) for _ in range(13) for s_ in (1, -1)]


def big(c, s, t, t0, t1, y, size=118, v=(255, 255, 255), x=507, slam=True, fit=880):
    """Large on-screen line: slams in, leaves quickly. '|' = new line, *word* = accent colour."""
    if not t0 - 1e-6 <= t < t1: return
    u = t - t0; k = min(1, u / .13) if slam else 1; al = min(1, u / .05 + .25) * (1 - K(t, t1 - .1, .1)) if slam else 1; z = 1.55 - .55 * (1 - (1 - k) ** 3); jig = 7 * max(0, 1 - u / .3)
    c.save(); c.resetMatrix(); c.translate(x + jig * math.sin(u * 90), y + jig * math.cos(u * 77)); c.scale(z, z); ls = s.split('|')
    for i, ln in enumerate(ls):
        parts = [(w, j % 2) for j, w in enumerate(ln.split('*')) if w]; f = skia.Font(BLACK, size); w = sum(f.measureText(p) for p, _ in parts)
        if w > fit: f = skia.Font(BLACK, size * fit / w); w = fit
        yy = i * f.getSize() * 1.02; xx = -w / 2
        for p, acc in parts:
            c.drawString(p, xx, yy + 6, f, stroke((4, 2, 8), 22, 150 * al, 9)); c.drawString(p, xx, yy, f, stroke((10, 8, 14), f.getSize() * .10, 255 * al)); c.drawString(p, xx, yy, f, fill(RED if acc else v, 255 * al)); xx += f.measureText(p)
    c.restore()
def quote(c, s, t, t0, t1, x, y, size=58):
    if t0 <= t < t1: c.save(); c.resetMatrix(); subtitle(c, s, x, y, min(K(t, t0, .12), 1 - K(t, t1 - .12, .12)), size, 2.6); c.restore()


HG = XP(**GUARD); CG = XP(hands=((-9, 17), (15, -6)), lean=-4, tilt=-8, feet=((-9, 0), (10, 0)))         # guard; champion with one arm behind his back
CG2 = XP(hands=((16, -4), (13, -2)), lean=6, feet=((-12, 0), (12, 0)), hipo=(0, 2.5))
SLUMP = XP(hands=((3, 25), (1, 26)), tilt=10, lean=3, feet=((-5, 0), (6, 0)), hoff=(1, .8)); PROUD = XP(hands=((9, 22), (-3, 24)), lean=-4, tilt=-8, feet=((-9, 0), (10, 0)))
UPARMS = XP(hands=((15, -20), (-15, -19)), elbow=(1, -1), lean=-3, tilt=-14, feet=((-9, 0), (10, 0)))
def bob(p, t, a=1.0, w=9.0): s = math.sin(t * w); return dict(p, hipo=(p['hipo'][0] + a * .8 * math.sin(t * w / 2), p['hipo'][1] + a * (1 + s) * .9), hoff=(p['hoff'][0], p['hoff'][1] + a * .5 * s))


# ---- scenes: f(canvas, t since start, T length, absolute time)
def s01(c, t, T, A):
    cam(c, 1.02 + .10 * t / T, 540, 1010); arena(c, t); s = math.sin(t * 13)
    def d(q): man(q, CH, dict(PROUD, lean=-7 + 2.5 * s, hoff=(-1, .8 * s), hands=((7, 17), (9 + .5 * s, 19))), 850, 730, 1440, -1); man(q, HB, dict(SLUMP, tilt=10 + 2 * math.sin(t * 2)), 500, 265, 1455)
    cast(c, d, sh=((265, 1455, 120), (730, 1440, 210))); big(c, 'THEY *LAUGHED*|AT HIM.', t, -.2, T, 430, 112, slam=False)


def s02(c, t, T, A):
    cam(c, 1.12 - .05 * t / T, 560 + 30 * t / T, 900, rot=-2.2 + 1.2 * t / T); c.drawImage(hall(), OX, OY); crowd(c, t); c.drawRect(skia.Rect(OX, 1180, OX + BW, 2100), fill((26, 12, 22), 170, 40)); s = lambda p: math.sin(t * 16 + p)
    def d(q):
        for i, x, y, h, f, st, ph in ((4, 1075, 1950, 960, -1, 2, 2), (2, 850, 1990, 930, -1, 3, 1), (1, 235, 2010, 1120, 1, 1, 4)):
            a = LAF[st]; man(q, f'fan{i}', dict(a, lean=a['lean'] + 3.5 * s(ph), hoff=(a['hoff'][0], a['hoff'][1] + 1.6 * s(ph)), hipo=(a['hipo'][0], a['hipo'][1] + abs(s(ph)))), h, x, y, f, phone=st == 3)
    cast(c, d, light=(540, 1500, 1500, (255, 210, 160), 46)); quote(c, '"GO HOME, KID."', t, .25, T, 560, 560, 72)


def s03(c, t, T, A):
    cam(c, 1.05 + .10 * t / T, 560, 1000); arena(c, t + 3); w = 2.2 * math.sin(t * 9); bk = max(0, math.sin((t - .5) * 8)) if .5 < t < 2 else 0
    p = act([(0, UPARMS), (.45, XP(hands=((-10, 17), (22, 2)), lean=-7, tilt=-12, feet=((-9, 0), (10, 0)))), (T, XP(hands=((-10, 17), (23, 4)), lean=-9, tilt=-14, feet=((-9, 0), (10, 0))))], t); p['hands'] = (p['hands'][0], (p['hands'][1][0] - 5 * bk, p['hands'][1][1] - 2 * bk)); p['lean'] += w * .5
    cast(c, lambda q: man(q, CH, p, 1130, 610, 1700, -1), sh=((610, 1700, 280),)); quote(c, '"ONE HAND IS ENOUGH."', t, .4, T, 470, 560, 66)


def fall_pose(t, a, b, p0, rot, dx, lift):
    """Knocked off the feet at a, lands on the back at b."""
    k = K(t, a, b - a); lie = XP(hands=((-12, -8), (10, 12)), elbow=(-1, 1), feet=((-7, 0), (12, -5)), toes=(-30, -40), tilt=-10); p = blend(p0, lie, min(1, k * 1.6)); bnc = 34 * math.sin(math.pi * K(t, b, .24)); p['rot'] = rot * (k ** 1.25); p['x'] = p0['x'] + dx * k; p['y'] = p0['y'] - lift * math.sin(math.pi * k) - bnc * (t > b) - 30 * k; return p
def s04(c, t, T, A):
    hit = 1.5; u = t - hit; t2 = t if u < 0 else hit + max(0, u - .10); sk = shake(t, hit, 40, .5); s2 = shake(t, 2.24, 24, .35); cx = 540 - 190 * ease(K(t, 1.7, .5)); cam(c, 1.06 + .16 * ease(K(t, .9, .55)) - .20 * K(t, 1.7, .5), cx, 1050, sk['dx'] + s2['dx'], sk['dy'] + s2['dy']); arena(c, t + 6)
    cp = act([(0, CG), (1.2, dict(CG, x=30, lean=-10, hands=((-9, 17), (-4, 6)))), (1.5, dict(CG, x=-105, lean=20, hands=((-9, 17), (27, 7)), tilt=6)), (1.9, dict(CG, x=-60, lean=8)), (2.5, UPARMS), (T, UPARMS)], t2)
    if t < 1.1: cp = bob(cp, t, .7, 7)
    elif t > 2.6: cp['lean'] += 3 * math.sin(t * 13); cp['hoff'] = (0, .8 * math.sin(t * 13))
    h0 = dict(HG, x=0); hp = bob(h0, t, 1, 11) if t2 <= hit else fall_pose(t2, hit, 2.24, dict(HG, lean=-14, tilt=-40, x=-10), -90, -20, 90)
    def d(q): a = man(q, CH, cp, 820, 740, 1425, -1); b = man(q, HB, hp, 520, 370, 1450); return a, b
    o = cast(c, d, sh=((740 + cp['x'], 1425, 200), (370 - 200 * K(t2, hit, .7), 1450, 120 + 130 * K(t2, hit, .7)))); 
    if 1.3 < t < 1.6: trail(c, [(o[0][1][0] + 40 * j, o[0][1][1] - 5 * j) for j in range(8, -1, -1)], 70)
    impact(c, 455, 1090, u, 1.25); dust(c, 170, 1440, t - 2.24); big(c, 'ROUND *1.*', t, 0, 1.4, 440, 150)


def s05(c, t, T, A):
    k = ease(K(t, 1.7, 1.8)); cam(c, 1.0 + .55 * k, 540 + 30 * k, 1130 + 20 * k); arena(c, t * .3 + 8, 0, dim=.66); cone(c, 540, -100, 540, 1500, 60, 430, (220, 226, 255), 120, 40)
    lo = XP(**dict(KNEEL, lean=30, hands=((10, 25), (12, 20)), tilt=30, hoff=(2, 2))); up = XP(**dict(KNEEL, lean=14, hands=((14, 14), (17, 9)), tilt=16, hoff=(2, 1.6))); p = act([(0, lo), (1.6, lo), (2.6, up), (T, up)], t); br = math.sin(t * 4); p['lean'] += 1.4 * br
    cast(c, lambda q: man(q, HB, p, 760, 520, 1470), (226, 226, 240), (560, 500, 1300, (230, 236, 255), 46), .5, ((520, 1470, 290),))
    for i, w in enumerate('123'): big(c, w + '...', t, .5 * i, .5 * i + .5, 520, 210, RED if i == 2 else (255, 255, 255))
    big(c, 'THEY NEVER|SAW *THIS.*', t, 1.75, T, 420, 116)


def run(ph, st=17, lift=17):
    ft, to = [], []
    for i in (0, 1):
        q = (ph + i * .5) % 1
        if q < .4: u = q / .4; ft.append((st * (1 - 2 * u), 0)); to.append(34 * K(u, .7, .3))
        else: u = (q - .4) / .6; ft.append((-st + 2 * st * ease(u), -lift * math.sin(math.pi * min(1, u * 1.15)) ** .8 if u * 1.15 < 1 else 0)); to.append(70 * (1 - u * 1.6) if u < .62 else -12)
    s = math.sin(2 * math.pi * (ph + .12)); return XP(feet=tuple(ft), toes=tuple(to), hands=((3 + 11 * s, 11 - 5 * s), (3 - 11 * s, 11 + 5 * s)), hipo=(0, 1.5 - 2.6 * abs(math.sin(2 * math.pi * (ph + .05)))), lean=11, tilt=6)
def split(c, t, top, bot, a, b, at=.5):
    """Champion's life above, hero's below. The hero's half slams in at `at` and slowly takes over."""
    y = 1990 - (1990 - 830) * (1 - (1 - K(t, at, .22)) ** 3) - 22 * K(t, at + .3, 3); sl = 46; sk = shake(t, at + .1, 20)
    c.save(); c.translate(sk['dx'], sk['dy']); c.save(); c.clipPath(pth([(-60, -60), (1140, -60), (1140, y - sl), (-60, y + sl)], True), doAntiAlias=True); z = 1 + .35 * (y - 830) / 1090 if y > 830 else 1; c.translate(540, 640 + 620 * (z - 1)); c.scale(z, z); c.translate(-540, -640); top(c, t); c.restore()
    if t >= at: c.save(); c.clipPath(pth([(-60, y + sl), (1140, y - sl), (1140, 2000), (-60, 2000)], True), doAntiAlias=True); c.translate(0, y - 830); bot(c, t); c.restore(); c.drawLine(-60, y + sl, 1140, y - sl, stroke((8, 6, 12), 26)); c.drawLine(-60, y + sl, 1140, y - sl, stroke((250, 250, 250), 10))
    c.restore(); big(c, a, t, .08, 9, 396, 100); big(c, b, t, at + .1, 9, 990, 122)
def s06(c, t, T, A):
    def top(q, t):
        q.drawImage(bedroom(), OX, OY); b = 5 * math.sin(t * 2.2)
        for r_, v in ((skia.Rect(90, 640, 124, 800), (70, 38, 30)), (skia.Rect(700, 700, 730, 800), (70, 38, 30))): q.drawRect(r_, fill(v))
        q.drawRRect(skia.RRect.MakeRectXY(skia.Rect(96, 690, 730, 770), 26, 26), fill((214, 200, 190))); q.drawRRect(skia.RRect.MakeRectXY(skia.Rect(130, 640, 290, 706), 30, 30), fill((250, 244, 236)))
        cast(q, lambda z: man(z, 'champ_b', XP(hands=((3, 24), (6, 20)), rot=-90), 560, 722, 668), (255, 232, 206), dim=.2); p = smooth([(300, 690), (330, 604 - b), (430, 584 - b), (560, 594), (720, 590), (780, 690), (740, 790), (320, 786)]); q.drawPath(p, stroke(INK, 7)); q.drawPath(p, grad((0, 590), (0, 790), [C((196, 58, 62)), C((112, 26, 40))])); f = skia.Font(BLACK, 46)
        for i in range(3): u = (t * .5 + i / 3) % 1; f.setSize(26 + 34 * u); q.drawString('Z', 250 + 90 * u, 590 - 110 * u, f, fill((255, 255, 255), 230 * math.sin(math.pi * u)))
    def bot(q, t):
        ph = t * 1.55; off = t * 560 * 1.05; q.save(); q.translate(0, 190); tile(q, night_far(), 300 + off * .05); tile(q, night_mid(), 60 + off * .62); tile(q, road(), off); lamps(q, 60 + off * .62); q.restore()
        for i in range(2): u = (ph * 2 + i * .5) % 1; [q.drawCircle(500 + s_ * 90 * u * (.5 + j * .2), 1580 - 70 * math.sin(math.pi * u) * (.4 + .2 * j), 5, fill((206, 224, 255), 200 * (1 - u))) for j in range(4) for s_ in (-1, 1)]
        cast(q, lambda z: man(z, HB, run(ph), 560, 520, 1580, hood=True, wrap=True), (150, 170, 216), (760, 900, 1300, (225, 235, 255), 40), .4, ((520, 1580, 130),)); q.save(); q.translate(0, 0); rain(q, t, 170, a=120, slant=-.3); q.restore()
    split(c, t, top, bot, '4:00 AM. HE SLEPT.', '4:00 AM. *HE RAN.*')


def s07(c, t, T, A):
    def top(q, t):
        q.drawImage(club(), OX, OY); pal = ((255, 70, 180), (80, 170, 255), (255, 210, 80), (120, 255, 170))
        for i in range(6): cone(q, 90 + 180 * i, 0, 90 + 180 * i + 260 * math.sin(t * 2 + i), 820, 12, 110, pal[(i + int(A * 2)) % 4], 150)
        def d(z):
            for i, x in enumerate((60, 230, 850, 1010)): man(z, f'fan{i + 1}', dict(CHEER[i % 3], lean=7 * math.sin(t * 6.28 + i)), 330, x, 800 - 18 * abs(math.sin(t * 6.28 + i)), 1 if x < 540 else -1)
            o = man(z, 'champ_b', bob(dict(UPARMS, lean=7 * math.sin(t * 6.28)), t, 1.4, 12.56), 370, 540, 806, -1); g = o[1]; z.drawPath(pth([(g[0] - 16, g[1] - 44), (g[0] + 16, g[1] - 44), (g[0] + 11, g[1] + 6), (g[0] - 11, g[1] + 6)], True), fill((255, 206, 90)))
        cast(q, d, (236, 206, 240), dim=.25); r = random.Random(4); [q.drawRect(skia.Rect.MakeXYWH(r.uniform(0, W) + 20 * math.sin(t * 3 + i), (r.uniform(0, 900) + 260 * t) % 900, 11, 16), fill(r.choice(pal), 230)) for i in range(50)]
    def bot(q, t):
        q.drawImage(gym(), OX, OY); hits = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]; last = max([h for h in hits if h <= t] or [-9]); u = t - last; sw = 13 * math.exp(-3.2 * u) * math.cos(u * 9) if last > 0 else 0; cone(q, 620, 760, 600, 1620, 40, 420, (255, 226, 170), 90, 40)
        q.save(); q.translate(770, 700); q.rotate(-sw); [q.drawOval(skia.Rect.MakeXYWH(-7, 40 + 26 * j, 14, 24), stroke((150, 156, 170), 5)) for j in range(14)]; rr = skia.RRect.MakeRectXY(skia.Rect(-82, 400, 82, 780), 52, 40); q.drawRRect(rr, stroke(INK, 12)); q.drawRRect(rr, grad((-82, 0), (82, 0), [C((206, 66, 50)), C((140, 32, 32)), C((70, 14, 22))], [0, .5, 1])); q.drawLine(-80, 500, 80, 500, stroke((236, 226, 206), 16)); q.drawLine(-80, 690, 80, 690, stroke((30, 12, 16), 6)); q.restore()
        i = hits.index(last) if last > 0 else 0; g = HG; w0 = dict(HG, lean=-2, hands=((14, -5), (2, 2)), x=-16); far_ = dict(HG, lean=15, hands=((28, 2), (8, 0)), x=26); near_ = dict(HG, lean=18, hands=((12, -3), (28, 3)), x=30); key = [(-9, g), (.7, g)]
        for j, h in enumerate(hits): key += [(h - .13, dict(g, lean=0, x=-8)), (h, near_ if j % 2 == 0 else far_), (h + .08, near_ if j % 2 == 0 else far_), (h + .3, g)]
        o = cast(q, lambda z: man(z, HB, act(key, t), 600, 470, 1640, wrap=True), (222, 224, 236), (640, 860, 1300, (255, 226, 180), 50), .5, ((470, 1640, 150), (770, 1640, 110)))
        if last > 0: impact(q, 690, 1240, u, .62, int(last * 10))
    split(c, t, top, bot, 'HE PARTIED.', '*HE TRAINED.*')


def s08(c, t, T, A):
    def top(q, t):
        q.drawImage(studio(), OX, OY); fl = [.5, 1.5, 2.6, 3.4]; u = min([t - f for f in fl if t >= f] or [9]); a = UPARMS; b = XP(hands=((17, -11), (-17, -11)), elbow=(1, -1), lean=0, tilt=-10, feet=((-9, 0), (10, 0))); cc = XP(hands=((8, 15), (19, -9)), elbow=(1, 1), lean=-6, tilt=-10, feet=((-10, 0), (12, 0))); p = [b, cc, b, cc, a][sum(t >= f + .25 for f in fl)]
        def d(z): man(z, 'champ_b', p, 375, 540, 806, -1); man(z, 'fan2', LAF[3], 330, 140, 812, 1, phone=True); man(z, 'fan5', LAF[3], 330, 950, 812, -1, phone=True)
        cast(q, d, (255, 240, 214), dim=.2)
        if u < .3: glow(q, 230, 560, 520, (255, 255, 255), 255 * (1 - u / .3)); glow(q, 860, 560, 520, (255, 255, 255), 255 * (1 - u / .3))
    def bot(q, t):
        q.save(); z = 1.0 + .14 * K(t, 1, 3); q.translate(540, 1300); q.scale(z, z); q.translate(-540, -1300); q.drawImage(locker(), OX, OY); sw = 14 * math.sin(t * 1.3); q.drawLine(560, 700, 560 + sw, 1000, stroke((20, 20, 26), 6)); cone(q, 560 + sw, 1010, 540, 1680, 26, 460, (255, 222, 160), 150, 34); glow(q, 560 + sw, 1016, 150, (255, 236, 190), 255)
        q.drawRRect(skia.RRect.MakeRectXY(skia.Rect(230, 1452, 640, 1486), 10, 10), stroke(INK, 10)); q.drawRRect(skia.RRect.MakeRectXY(skia.Rect(230, 1452, 640, 1486), 10, 10), fill((132, 92, 62))); [q.drawRect(skia.Rect.MakeXYWH(x, 1488, 22, 152), fill((52, 50, 58))) for x in (270, 580)]
        w = t * 5.2; ex, ey = 3.2 * math.cos(w), 3.0 * math.sin(w); p = XP(hipo=(0, 17.5), lean=15, tilt=26, hoff=(2, 2), hands=((21, 11), (17 + ex, 11 + ey)), feet=((14, 0), (20, 0)))
        o = cast(q, lambda zz: man(zz, HB, p, 740, 430, 1640, wrap=True), (236, 226, 216), (560, 980, 1000, (255, 226, 170), 56), .5, ((520, 1640, 200),)); a, b = o[2], o[1]
        q.drawPath(smooth([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 26), b, (b[0] + 16, b[1] + 70 + 8 * math.sin(w)), (b[0] + 4, b[1] + 150 + 10 * math.sin(w + 1))], False), stroke(INK, 21)); q.drawPath(smooth([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 26), b, (b[0] + 16, b[1] + 70 + 8 * math.sin(w)), (b[0] + 4, b[1] + 150 + 10 * math.sin(w + 1))], False), stroke((236, 230, 218), 14))
        u = (t % 1.0) / .5
        if u < 1: q.drawOval(skia.Rect.MakeXYWH(a[0] - 5, a[1] + 26 + 360 * u * u, 10, 15), fill((176, 34, 32)))
        [q.drawOval(skia.Rect.MakeXYWH(a[0] - w_ / 2 + ox, 1642 + oy, w_, w_ * .3), fill((132, 26, 28), 210)) for w_, ox, oy in ((44, 0, 0), (20, 38, 8), (15, -34, 10))]; q.restore()
    split(c, t, top, bot, 'HE POSED.', '*HE BLED.*')


def s09(c, t, T, A):
    k = K(t, .35, 3.05); e = k ** 2.2; day = int(round(1 + 999 * e)); body(ease(k)); cyc = .06 + 9 * k ** 1.7; cam(c, 1.0 + .14 * t / T, 540, 1080, **shake(t, 3.4, 26)); dk = rooftop(c, cyc)
    r = 1.6 + 2.6 * k; ph = (t * r) % 1; n = int(t * r); g = HG; jab = dict(HG, lean=13, hands=((12, -3), (28, -2)), x=22); cr = dict(HG, lean=18, hands=((28, -3), (8, 0)), x=30); hk = dict(HG, lean=8, hands=((12, -3), (20, -17)), x=16)
    p = act([(0, g), (.28, dict(g, lean=1, x=-6)), (.45, (jab, cr, hk)[n % 3]), (.58, (jab, cr, hk)[n % 3]), (1, g)], ph) if t < 3.4 else blend(jab, HG, ease(K(t, 3.4, .3))); o = cast(c, lambda q: man(q, HB, p, 740, 460, 1560, wrap=True), mix((255, 240, 226), (140, 150, 206), dk), (300, 700, 1600, (255, 216, 160), 60 * (1 - dk)), .34, ((470, 1560, 190),)); body(1)
    if .34 < ph < .58 and t < 3.4: f = o[2 if n % 3 == 1 else 1]; trail(c, [(f[0] - 34 * j, f[1] + 5 * j) for j in range(6, -1, -1)], 60, a=90)
    big(c, f'DAY *{day:,}*', t, 0, T, 450, 150 if day < 1000 else 138, slam=t < .3)


def s10(c, t, T, A):
    k = ease(K(t, 1.0, 1.0)); cam(c, 1.34 - .24 * k + .10 * K(t, 2.3, 2.2), 400 + 130 * k, 1190 - 150 * k, **shake(t, 2.5, 18)); st = K(t, 1.7, 1.0); arena(c, t + 11, 1, st, 0, .34 * (1 - K(t, 2.2, .5))); lo = dict(XP(**KNEEL)); mid = XP(hipo=(-6, 13), lean=20, hands=((10, 16), (13, 12)), feet=((-17, 0), (12, 0)), toes=(24, 0), tilt=14); tall = XP(hands=((8, 22), (4, 25)), lean=-1, tilt=2, feet=((-9, 0), (9, 0)))
    hp = act([(0, lo), (.9, lo), (1.5, mid), (2.1, tall), (2.5, HG), (T, HG)], t); hp = bob(hp, t, .9 * K(t, 2.6, .3), 9); cp = act([(0, UPARMS), (1.6, UPARMS), (2.3, dict(PROUD, lean=2)), (3.0, dict(CG2, lean=-9, x=60, tilt=-6)), (T, dict(CG2, lean=-8, x=95))], t); cp['lean'] += 3 * math.sin(t * 13) * (1 - K(t, 1.2, .5))
    def d(q): man(q, CH, cp, 800, 800, 1400, -1); man(q, HB, hp, 640, 340, 1490)
    cast(c, d, sh=((800 + cp['x'], 1400, 200), (340, 1490, 170))); big(c, '8...', t, 0, .5, 520, 210); big(c, '9...', t, .5, 1.25, 520, 210, RED); big(c, '*MY* TURN.', t, 2.5, T, 440, 150)


def s11(c, t, T, A):
    i = min(2, int(t / 1.25)); u = t - 1.25 * i if t < 3.75 else 1.25 + t - 3.75; sl = u if u < .28 else .28 + (u - .28) * .55; cam(c, (1.16, 1.24, 1.32)[i] + .06 * u, 520, 1010 - 30 * i, rot=(-2, 2, -2.5)[i]); arena(c, t * .35 + 15, 1, dim=.30)
    wind = (dict(CG2, lean=-10, hands=((14, -2), (-6, 4)), x=20), dict(CG2, lean=-8, hands=((14, -2), (-9, -6)), x=10), dict(CG2, lean=-12, hands=((14, -2), (-8, 6)), x=20))[i]; thr = (dict(CG2, lean=24, hands=((8, 6), (28, 1)), x=-95), dict(CG2, lean=26, hands=((6, 8), (27, 9)), x=-90), dict(CG2, lean=28, hands=((6, 8), (26, -8)), x=-110))[i]
    dod = (dict(HG, lean=-24, tilt=-20, x=-30, hipo=(-2, 5), hands=((12, 2), (9, 4))), dict(HG, lean=30, tilt=22, hipo=(-8, 15), feet=((-16, 0), (13, 0)), hands=((12, -1), (11, 1)), x=20), dict(HG, lean=-30, tilt=-26, hipo=(2, 8), x=-46, hands=((12, 3), (9, 5))))[i]
    cp = act([(0, wind), (.10, wind), (.42, thr), (.62, thr), (1.0, wind)], sl); hp = act([(0, HG), (.10, HG), (.34, dod), (.66, dod), (1.0, HG)], sl); pr = [act([(0, wind), (.10, wind), (.42, thr), (.62, thr)], max(0, sl - .035 * j)) for j in range(8, -1, -1)]
    fists = []; probe = surf(8, 8).getCanvas(); [fists.append(man(probe, CH, q, 820, 730, 1430, -1)[1]) for q in pr]
    if .12 < sl < .75: trail(c, fists, 74, (255, 226, 180), 210 * (1 - K(sl, .55, .2)))
    cast(c, lambda q: (man(q, CH, cp, 820, 730, 1430, -1), man(q, HB, hp, 620, 350, 1460)), (214, 218, 238), sh=((730 + cp['x'], 1430, 200), (350 + hp['x'], 1460, 160))); big(c, '*MISS.*' if i == 2 else 'MISS.', u, .42, 9, 430, 150 + 12 * i)


BLOW = {  # hero's wind-up and blow, champion's reaction, hero x, contact point, camera
    'body': (dict(HG, lean=8, hands=((12, -3), (-8, 14)), hipo=(-4, 9), x=-30), dict(HG, lean=22, hands=((10, -2), (28, -1)), hipo=(4, 7), x=40), dict(CG2, lean=30, tilt=30, hoff=(3, 2), hands=((14, 12), (12, 14)), x=30, hipo=(-6, 2)), 395, (592, 1020), (1.42, 520, 1080, -3)),
    'head': (dict(HG, lean=-8, hands=((12, -2), (-9, 2)), x=-40), dict(HG, lean=18, hands=((6, 2), (25, -14)), hipo=(6, 0), x=62), dict(CG2, lean=-20, tilt=-40, hoff=(-3, 1), hands=((6, 12), (14, 10)), x=50), 400, (640, 860), (1.36, 560, 960, 3)),
    'cross': (dict(HG, lean=-6, hands=((-6, 4), (13, -2)), x=-40), dict(HG, lean=24, hands=((28, -4), (6, 4)), hipo=(6, 2), x=70), dict(CG2, lean=8, tilt=-10, hoff=(-4, 1), hands=((3, 18), (6, 18)), x=60), 400, (640, 935), (1.5, 570, 990, -4))}
def duel(c, u, kind, A, z=1.0, pre=CG2):
    """u = seconds from contact (negative: wind-up)."""
    wu, bl, re, hx, (ix, iy), (cz, cx, cy, rot) = BLOW[kind]; v = u if u < 0 else max(0, u - .09); sk = shake(u, 0, 46 * z, .45); cam(c, cz + .10 * K(u, 0, .5) + .04 * z, cx, cy, sk['dx'], sk['dy'], rot); arena(c, A, 1, dim=.12)
    hp = act([(-.5, HG), (-.16, wu), (0, bl), (.14, bl), (.55, HG), (9, HG)], v); hp = bob(hp, A, .8 * K(abs(v), .4, .3), 12); cp = act([(-.4, pre), (0, dict(pre, hands=((14, 0), (11, 2)))), (.12, re), (.6, dict(re, lean=re['lean'] * .6)), (1.2, dict(pre, lean=10, x=30, hands=((12, 8), (9, 10))))], v)
    o = cast(c, lambda q: (man(q, CH, cp, 800, 730, 1420, -1), man(q, HB, hp, 640, hx - 60, 1455)), sh=((730 + cp['x'], 1420, 200), (hx - 60 + hp['x'], 1455, 170))); f = o[1][2 if kind == 'cross' else 1]
    if -.14 < u < .12: trail(c, [(f[0] - 44 * j, f[1] + (10 if kind != 'body' else 4) * j) for j in range(8, -1, -1)], 74, (255, 210, 190), 150)
    impact(c, *((f[0] + 38, f[1]) if u < .1 else (ix, iy)), u, 1.15 * z, {'body': 1, 'head': 2, 'cross': 3}[kind]); return f
HITS = [(.75, 'body', '4:00 AM.'), (2.25, 'head', '1,000 DAYS.'), (3.75, 'cross', 'EVERY.'), (4.75, 'body', 'SINGLE.'), (5.75, 'head', '*LAUGH.*')]
def s12(c, t, T, A):
    i = max([j for j, (h, _, _) in enumerate(HITS) if t >= h - .30] or [0]); h, kind, w = HITS[i]; duel(c, t - h, kind, A, 1 + .10 * i); nx = HITS[i + 1][0] - .30 if i < 4 else T; big(c, w, t, h, nx, 440 if i == 1 else 398, 144 + (26 if i > 2 else 0))
def s13(c, t, T, A):
    hit = 1.0; u = t - hit; sl = u if u < 0 else max(0, u - .16) * .42; land = 1.05; sk = shake(t, hit, 60, .6); lt = hit + .16 + land / .42; s2 = shake(t, lt, 34, .5); k = K(u, .1, 2.2); cam(c, 1.30 - .43 * ease(k), 420 + 390 * ease(k), 980 + 90 * k, sk['dx'] + s2['dx'], sk['dy'] + s2['dy'], 3 * (1 - k)); arena(c, 40 + t * .3, 1, dim=.22)
    wu = dict(HG, lean=20, tilt=16, hipo=(-6, 16), feet=((-15, 0), (13, 0)), hands=((12, -2), (4, 22)), x=0); up = dict(HG, lean=-4, tilt=-14, hipo=(4, -2), feet=((-12, 0), (9, -3)), toes=(40, 20), hands=((6, 12), (15, -23)), x=70); hp = act([(0, HG), (.75, wu), (hit, up), (hit + 1.2, up), (hit + 2.0, dict(XP(hands=((6, 23), (3, 25)), lean=0, tilt=4, feet=((-9, 0), (9, 0))), x=50))], t)
    st = dict(CG2, lean=12, tilt=10, hands=((8, 16), (8, 18)), x=-20); cp = act([(0, st), (hit, st)], t) if u < .16 else fall_pose(sl, 0, land, dict(CG2, lean=-16, tilt=-50, hoff=(-3, 1), hands=((-6, 8), (-9, 2)), x=0), 90, 20, 170)
    def d(q): a = man(q, CH, cp, 800, 570, 1420, -1); return a, man(q, HB, hp, 640, 250, 1455)
    o = cast(c, d, sh=((590 + 310 * K(sl, 0, land), 1420, 200 + 130 * K(sl, 0, land)), (250 + hp['x'], 1455, 170))); f = o[1][1]
    if -.14 < u < .2: trail(c, [(f[0] - 6 * j * j * .6, f[1] + 46 * j) for j in range(8, -1, -1)], 84, (255, 210, 190), 170)
    impact(c, f[0] + 20, f[1] - 30, u, 1.7, 5); dust(c, 920, 1410, t - lt, 420)


def s14(c, t, T, A):
    k = K(t, 1.6, 1.0); cam(c, .88 + .05 * t / T, 710, 1040); arena(c, t + 20, 2 if t >= 1.6 else 1, k if t >= 1.6 else 1, 1); tall = XP(hands=((6, 23), (3, 25)), lean=0, tilt=0, feet=((-9, 0), (9, 0))); hp = act([(0, tall), (2.4, tall), (3.0, XP(hands=((-2, 25), (12, -24)), lean=-2, tilt=-14, feet=((-9, 0), (9, 0)))), (T, XP(hands=((-2, 25), (12, -25)), lean=-2, tilt=-14, feet=((-9, 0), (9, 0))))], t); lie = fall_pose(9, 0, 1, XP(), 90, 0, 0)
    def d(q): man(q, CH, dict(lie, x=0, lean=.8 * math.sin(t * 3)), 780, 520, 1440, -1); man(q, HB, hp, 690, 290, 1530)
    cast(c, d, sh=((880, 1440, 360), (290, 1530, 170)))
    if t > 1.8: r = random.Random(6); [c.drawRect(skia.Rect.MakeXYWH(r.uniform(-100, 1150) + 26 * math.sin(t * 3 + i), 150 + (r.uniform(-1500, 0) + 620 * (t - 1.8)), 13, 19), fill(r.choice([(255, 206, 80), (255, 255, 255), RED]), 235)) for i in range(150)]
    big(c, "WHO'S|LAUGHING|*NOW?*", t, .25, T, 392, 122)


def s15(c, t, T, A):
    cam(c, 1.0 + .08 * ease(K(t, 0, 4)), 545, 1000); arena(c, t + 25, 2); r = random.Random(6); k = ease(K(t, 1.0, 1.1))
    reach = dict(XP(hipo=(4, 8), lean=26, tilt=18, hands=((-4, 24), (25, 13)), feet=((-13, 0), (11, 0)))); hold = dict(XP(hipo=(0, 1), lean=3, tilt=-6, hands=((-2, 25), (25, 3)), feet=((-9, 0), (9, 0)))); kn = dict(XP(**dict(KNEEL, hands=((8, 22), (24, 2)), lean=16, tilt=-10)), x=20); up = dict(XP(hands=((-3, 25), (22, 17)), lean=6, tilt=20, hoff=(1.5, 1.5), feet=((-9, 0), (9, 0))), x=0)
    hp = act([(0, HG and XP(hands=((-2, 25), (4, 25)), lean=2, feet=((-9, 0), (9, 0)))), (.6, reach), (1.0, reach), (2.1, hold), (T, hold)], t); cp = act([(0, dict(kn, hands=((8, 22), (12, 18)), tilt=24)), (.5, dict(kn, hands=((8, 22), (12, 18)), tilt=24)), (.95, kn), (2.1, up), (T, up)], t)
    probe = surf(8, 8).getCanvas(); g = man(probe, HB, hp, 640, 330, 1470)[1]; sc = 8.0; ax = lambda p: man(probe, CH, p, 800, 745, 1430, -1)[1]
    if t > .85:   # the champion's glove stays in the hero's glove
        for _ in range(3): q = ax(cp); w = K(t, .85, .2); cp['hands'] = (cp['hands'][0], (cp['hands'][1][0] - (g[0] + 62 - q[0]) / sc * w, cp['hands'][1][1] + (g[1] - q[1]) / sc * w))
    cast(c, lambda z: (man(z, CH, cp, 800, 745, 1430, -1), man(z, HB, hp, 640, 330, 1470)), sh=((745, 1430, 210), (330, 1470, 170))); [c.drawRect(skia.Rect.MakeXYWH(r.uniform(-100, 1150) + 26 * math.sin(t * 3 + i), 100 + (r.uniform(0, 1500) + 420 * t) % 1500, 13, 19), fill(r.choice([(255, 206, 80), (255, 255, 255), RED]), 220)) for i in range(70)]
    big(c, 'LET THEM|LAUGH.', t, .25, 2.0, 420, 132); big(c, 'THEN|*SHOW THEM.*', t, 2.0, CARD - 56.5 + .1, 400, 128)


CUTS = [(0, s01), (3, s02), (5.5, s03), (8.5, s04), (12.5, s05), (16.5, s06), (20.5, s07), (24.5, s08), (28.5, s09), (32.5, s10), (37, s11), (41.25, s12), (48, s13), (52.5, s14), (56.5, s15)]
FLASH = [(10.0, .9), (16.5, 1), (32.5, 1), (42, .7), (43.5, .7), (45, .8), (46, .8), (47, 1), (49, 1)]; RGBS = [(10.0, 16), (42, 14), (43.5, 14), (45, 16), (46, 18), (47, 24), (49, 30)]
@lru_cache(64)
def png(p): return skia.Image.open(p).convert(skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
def follow_card(c, t):
    k = t - CARD; al = lambda n, a, x=0, y=0: a > 0 and c.drawImage(png(f'{BRAND}/layers/{n}.png'), x, y, SO, skia.Paint(Alphaf=min(1, a)))
    c.drawPaint(fill((0, 0, 0), 214 * K(k, 0, .4))); al('question', K(k, .15, .3)); lk = K(k, .3, .5)
    if 0 < lk < 1: al('logo', .5 * lk, 26 * (1 - lk)); al('logo', .5 * lk, -26 * (1 - lk))
    al('logo', lk); [al(f'id{i}', K(k, .8 + .15 * i, .3)) for i in range(3)]; al('btn_on' if k > 2.6 else 'btn', K(k, 1.3, .3)); ck = ease(K(k, 1.6, .8)); k > 1.6 and al('cursor', 1, 260 * (1 - ck) + 70, 420 * (1 - ck) + 262 + (6 if 2.55 < k < 2.7 else 0))
def frame(n):
    t = n / FPS; i = max(j for j, (a, _) in enumerate(CUTS) if t >= a - 1e-6); a, f = CUTS[i]; b = CUTS[i + 1][0] if i + 1 < len(CUTS) else DUR; body(.45 if t < 16 else 1); o = surf(); c = o.getCanvas(); c.clear(skia.ColorBLACK); c.save(); f(c, t - a, b - a, t) if t < CARD + .5 else s15(c, CARD + .5 - a, b - a, CARD + .5); c.restore()
    if t < CARD:
        L = logo(); c.drawImageRect(L, skia.Rect.MakeXYWH(W / 2 - 65, H / 2 - 24, 130, 130 * L.height() / L.width()), SO, skia.Paint(Alphaf=.07)); an = None
        for at, nm in ((.8, 'wm_intro'), (10.0, 'wm_ident'), (32.5, 'wm_ident'), (48.1, 'wm_ident')):
            p = f'{BRAND}/wmanim/{nm}/{int(round((t - at) * 30)) + 1:03d}.png'
            if t >= at and os.path.exists(p): an = p
        c.drawImage(png(an), 0,WMY) if an else c.drawImage(png(f'{BRAND}/wm_small.png'), 48, 80 + WMY, SO, skia.Paint(Alphaf=.55))
    if 29.2 < t < 32.3: k = ease(K(t, 29.2, .35)) * (1 - ease(K(t, 31.95, .35))); c.drawImage(png(f'{BRAND}/pill.png'), 507 - 310, 560 + 40 * (1 - k), SO, skia.Paint(Alphaf=k))
    for x, k in FLASH:
        if 0 <= t - x < .16: c.drawPaint(fill((255, 250, 240), 120 * k * (1 - (t - x) / .16) ** 1.5))
    g = grade(o.makeImageSnapshot(), n, .50, (1.03, 1, .98), .50)
    for x, px in RGBS:
        u = t - x
        if 0 <= u < .3: d = int(px * (1 - u / .3)); g = g.copy(); g[..., 0] = np.roll(g[..., 0], d, 1); g[..., 2] = np.roll(g[..., 2], -d, 1)
    if t >= CARD: q = surf(); q.getCanvas().drawImage(img(np.dstack([g, np.full((H, W), 255, np.uint8)])), 0, 0); follow_card(q.getCanvas(), t); g = arr(q.makeImageSnapshot())[..., :3].copy()
    return g
WMY = 196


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
