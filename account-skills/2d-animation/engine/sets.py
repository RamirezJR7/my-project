"""Reusable sets. Each set draws its static background and returns an info dict:
floor (feet y for s=1 characters), lights (for night()), ambient, bulbs (add_light after night)."""
import math, random
import skia
from .kit import *

AMBIENT = dict(night='#4C5CA0', dusk='#9C7FA6', day='#F2EEE8')
_r = random.Random(7)
STARS = [(_r.uniform(-300, W + 300), _r.uniform(-200, 760), _r.choice((1.6, 2.0, 2.6, 3.2)), _r.uniform(0, 6)) for _ in range(130)]
SPECK = [(_r.uniform(-200, W + 200), _r.uniform(-100, H + 100), _r.uniform(1.5, 4.5), _r.uniform(40, 110)) for _ in range(300)]


def sky(c, time, h=860, x0=-2000, x1=W + 2000):
    top, bot = dict(night=('#0A1136', '#24338A'), dusk=('#3A2A6A', '#F09A6A'), day=('#5FB2EE', '#CDEBFA'))[time]
    c.drawRect(skia.Rect(x0, -1500, x1, H + 1500), sp(linear(0, 0, 0, h, [hx(top), hx(bot)])))


def stars(c):
    for (sx, sy, r, ph) in STARS: c.drawCircle(sx, sy, r, fp('#E8ECFF', 150 + 90 * math.sin(ph)))


def moon(c, x, y, r=50):
    for k, a in ((3.0, 16), (2.2, 22), (1.55, 30)): c.drawCircle(x, y, r * k, fp('#C9D4FF', a))
    c.drawCircle(x, y, r, fp('#F3EDD3')); c.drawCircle(x - r * .3, y - r * .25, r * .16, fp('#D9D2B4')); c.drawCircle(x + r * .25, y + r * .3, r * .22, fp('#DDD6B8'))


def sun(c, x, y, r=60):
    for k, a in ((3.2, 20), (2.2, 34), (1.5, 60)): c.drawCircle(x, y, r * k, fp('#FFF3B0', a))
    circ(c, x, y, r, '#FFE27A', LW * .8)


def cloud(c, x, y, s, v='#2C3B80', a=255):
    p = skia.Path()
    for dx, dy, r in ((-70, 8, 34), (-30, -14, 46), (22, -6, 40), (64, 10, 30)): p.addCircle(x + dx * s, y + dy * s, r * s)
    p.addRect(skia.Rect(x - 100 * s, y + 8 * s, x + 92 * s, y + 40 * s)); c.drawPath(p, fp(v, a))


def block(c, x, w, h, base, seed, time, lit=.4, lw=LW, body=None, roof=None):
    r = random.Random(seed); top = base - h
    pal = dict(night=('#1C2658', '#131A42', '#263272'), dusk=('#5A4070', '#3E2C55', '#6E5288'), day=('#D9C6A5', '#9E6B4A', '#8FB5D0'))[time]
    body = body or [pal[0], '#C7B08F', '#B8C4CF', '#D7A98A'][seed % 4] if time == 'day' else body or pal[0]
    rect(c, x, top, x + w, base + 600, body, lw)
    poly(c, [(x - 8, top), (x + 16, top - 40), (x + w - 16, top - 40), (x + w + 8, top)], roof or pal[1], lw)
    cols = max(2, int((w - 30) // 46)); rows = int((h - 30) // 62); gap = (w - cols * 22) / (cols + 1)
    for j in range(rows):
        for i in range(cols):
            wx, wy = x + gap + i * (22 + gap), top + 26 + j * 62; on = r.random() < lit and time != 'day'
            rect(c, wx, wy, wx + 22, wy + 36, '#F2D88C' if on else pal[2], lw * .5)
            if on: c.drawRect(skia.Rect(wx - 8, wy - 8, wx + 30, wy + 44), fp('#FFD98A', 34, blur=7))


def far_city(c, base, time, seed=3):
    v = dict(night='#1A2560', dusk='#5C4A7E', day='#9DB8D2')[time]; r = random.Random(seed); x = -400
    while x < W + 400:
        w = r.uniform(90, 200); h = r.uniform(120, 260)
        c.drawRect(skia.Rect(x, base - h, x + w, base + 300), fp(v)); c.drawRect(skia.Rect(x + 10, base - h - 26, x + w - 10, base - h), fp(v))
        if time != 'day':
            for j in range(int(h // 50)):
                for i in range(int(w // 40)):
                    if r.random() < .3: c.drawRect(skia.Rect(x + 12 + i * 40, base - h + 16 + j * 50, x + 24 + i * 40, base - h + 36 + j * 50), fp('#E9CF86', 200))
        x += w + r.uniform(-6, 10)


def city_view(c, x0, y0, x1, y1, time, seed=5):
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
    sky(c, time, y1, x0, x1)
    if time == 'night': stars(c); moon(c, x0 + 100, y0 + 84, 30)
    elif time == 'day': sun(c, x1 - 120, y0 + 100, 40); cloud(c, x0 + 230, y0 + 150, .7, '#FFFFFF', 230)
    blur_begin(c, 1.6); c.save(); c.translate(x0, y0 + 160); c.scale(.5, .5); far_city(c, 800, time, seed); c.restore(); c.restore()
    w = x1 - x0
    for k, (fx, fw, fh) in enumerate(((.0, .23, .28), (.26, .2, .4), (.62, .22, .33), (.86, .2, .46))):
        block(c, x0 + fx * w, fw * w, fh * (y1 - y0), y1, seed * 10 + k, time, lw=LW * .7)
    for k in (0, 1):
        px = x0 + 100 + k * 150
        c.drawPath(skia.Path.Polygon([(px, y0), (px + 60 - k * 30, y0), (px - 190 + 60 - k * 30, y1), (px - 190, y1)], True), fp('#FFFFFF', 15))
    c.restore()


def window(c, x0, y0, x1, y1, time, frame='#3B2416', seed=5, curtains='#93222B'):
    city_view(c, x0, y0, x1, y1, time, seed)
    for (a, b, cc, d) in ((x0 - 22, y0 - 22, x1 + 22, y0), (x0 - 22, y1, x1 + 22, y1 + 22), (x0 - 22, y0, x0, y1), (x1, y0, x1 + 22, y1)):
        rect(c, a, b, cc, d, frame, LW * .8)
    mx = (x0 + x1) / 2; my = y0 + (y1 - y0) * .38
    line(c, mx, y0, mx, y1, 14, INK); line(c, mx, y0, mx, y1, 7, frame); line(c, x0, my, x1, my, 14, INK); line(c, x0, my, x1, my, 7, frame)
    rect(c, x0 - 44, y1 + 22, x1 + 44, y1 + 48, shade(frame, 1.3), LW * .8)
    if curtains:
        line(c, x0 - 110, y0 - 36, x1 + 110, y0 - 36, 12, INK); line(c, x0 - 110, y0 - 36, x1 + 110, y0 - 36, 6, '#C9A04A')
        for (cx0, cx1) in ((x0 - 96, x0 - 14), (x1 + 14, x1 + 96)):
            poly(c, [(cx0, y0 - 36), (cx1, y0 - 36), (cx1 + 8, y1 + 60), (cx0 - 10, y1 + 60)], curtains, LW)
            for k in (1, 2, 3): c.drawLine(cx0 + k * (cx1 - cx0) / 4, y0 - 30, cx0 - 6 + k * (cx1 - cx0 + 14) / 4, y1 + 54, ink(4, shade(curtains, .75)))
    p = skia.Path(); p.addRect(skia.Rect(x0, y0, x1, y1)); return p


# ---------------------------------------------------------------- small set dressing
def wall_clock(c, x, y, r=62):
    circ(c, x, y, r, '#F4EFE2', LW); line(c, x, y, x, y - r * .68, LW * .8); line(c, x, y, x + r * .45, y + r * .2, LW * .8); c.drawCircle(x, y, 5, fp(INK))


def calendar(c, x, y, top='MAY', big='12'):
    rect(c, x, y, x + 140, y + 170, '#F7F3E8', LW); rect(c, x, y, x + 140, y + 48, '#C8242C', LW)
    label(c, top, x + 70, y + 38, fit_size(top, 38, 120), CREAM, align='center', skew=-0.1); label(c, big, x + 70, y + 130, fit_size(big, 64, 120), INK, align='center', skew=-0.1)


def frame_pic(c, x, y, w=170, h=210):
    rect(c, x, y, x + w, y + h, '#C39A45', LW); rect(c, x + 18, y + 18, x + w - 18, y + h - 18, '#EFE6CE', LW * .6)
    poly(c, [(x + 26, y + h - 28), (x + 60, y + h - 100), (x + 86, y + h - 60), (x + 114, y + h - 120), (x + w - 26, y + h - 28)], '#9DB7A6', LW * .5)
    c.drawCircle(x + w - 58, y + 54, 13, fp('#E9B44C'))


def banker_lamp(c, x, y):
    oval(c, x - 58, y - 16, x + 58, y + 6, '#D0A548', LW * .8); line(c, x, y - 8, x, y - 118, 12, INK); line(c, x, y - 8, x, y - 118, 6, '#E3BC5C')
    sh = skia.Path(); sh.moveTo(x - 116, y - 112); sh.cubicTo(x - 96, y - 196, x + 96, y - 196, x + 116, y - 112); sh.close(); shape(c, sh, '#2FA25E', LW)
    hl = skia.Path(); hl.moveTo(x - 82, y - 138); hl.quadTo(x - 50, y - 172, x - 4, y - 174); c.drawPath(hl, ink(7, '#8FE0AE'))
    oval(c, x - 104, y - 122, x + 104, y - 100, '#FFF3B8', LW * .7)
    for i in range(6):
        a = math.radians(60 + i * 12); c.drawLine(x + 70 * math.cos(a), y - 96, x + 150 * math.cos(a), y - 96 + 84 * math.sin(a), ink(2.4, '#FFF6D0', 110))


def old_phone(c, x, y):
    oval(c, x - 44, y - 16, x + 44, y + 6, '#1E1E26', LW * .8); line(c, x, y - 8, x, y - 110, 16, INK); line(c, x, y - 8, x, y - 110, 8, '#2C2C38')
    circ(c, x + 4, y - 122, 20, '#2C2C38', LW * .8); circ(c, x + 12, y - 122, 9, '#14141A', LW * .5)
    line(c, x - 6, y - 76, x - 38, y - 86, LW * .8); rect(c, x - 62, y - 128, x - 36, y - 50, '#2C2C38', LW * .8, r=10)


def monitor(c, x, y, glow='#7FD0FF'):
    rect(c, x - 20, y - 70, x + 20, y, '#3A3A46', LW * .8); rect(c, x - 70, y - 10, x + 70, y + 4, '#3A3A46', LW * .8)
    rect(c, x - 170, y - 260, x + 170, y - 60, '#2A2A34', LW, r=10); rect(c, x - 150, y - 244, x + 150, y - 78, glow, LW * .6, r=4)
    for i in range(5): c.drawRect(skia.Rect(x - 130, y - 220 + i * 28, x - 130 + (180 - i * 23) % 240 + 40, y - 208 + i * 28), fp('#FFFFFF', 150))


def plant(c, x, y, s=1.0):
    poly(c, [(x - 46 * s, y - 90 * s), (x + 46 * s, y - 90 * s), (x + 34 * s, y), (x - 34 * s, y)], '#B5653A', LW)
    for a_ in (-70, -35, 0, 30, 60):
        fr = skia.Path(); fr.moveTo(x, y - 90 * s); fr.quadTo(x + a_ * 1.2 * s, y - 250 * s, x + a_ * 2.6 * s, y - (280 - abs(a_)) * s)
        c.drawPath(fr, ink(24 * s, INK)); c.drawPath(fr, ink(13 * s, '#3E9A56'))


def rug(c, x0, y0, x1, y1, v='#7E2A30'):
    oval(c, x0, y0, x1, y1, v, LW * .8); c.drawOval(skia.Rect(x0 + 40, y0 + 14, x1 - 40, y1 - 14), ink(6, '#C39A45'))


def street_lamp(c, x, y_base, y_top):
    line(c, x, y_base, x, y_top, 22, INK); line(c, x, y_base, x, y_top, 11, '#2B2D3C'); rect(c, x - 22, y_base - 26, x + 22, y_base + 4, '#2B2D3C', LW * .8)
    poly(c, [(x - 40, y_top + 4), (x + 40, y_top + 4), (x + 26, y_top - 72), (x - 26, y_top - 72)], '#FFF0B4', LW)
    poly(c, [(x - 48, y_top - 72), (x + 48, y_top - 72), (x, y_top - 112)], '#2B2D3C', LW); line(c, x - 40, y_top + 4, x + 40, y_top + 4, LW)


# ---------------------------------------------------------------- sets
WALLS = dict(green=('#2F5449', '#2A4C42'), blue=('#2E3E66', '#283759'), plum=('#4A2F52', '#412948'), teal=('#22545A', '#1E4A50'),
             sand=('#C9A97A', '#B9986A'), grey=('#4A4E5A', '#41454F'), cream=('#E8DCC0', '#DACDAE'), brick=('#8A4A3A', '#7A3F31'))


def set_office(c, o):
    time = o.get('time', 'night'); wall, stripe = WALLS.get(o.get('wall', 'green'), WALLS['green'])
    c.drawRect(skia.Rect(-900, -600, W + 900, 820), fp(wall))
    for i in range(-14, 48): c.drawLine(i * 62, -600, i * 62, 650, ink(10, stripe))
    c.drawRect(skia.Rect(-900, 650, W + 900, 820), fp('#4E3020'))
    for i in range(-5, 16): rect(c, i * 190 + 24, 676, i * 190 + 170, 796, '#462A1B', LW * .6)
    line(c, -900, 650, W + 900, 650, LW); c.drawRect(skia.Rect(-900, 820, W + 900, H + 600), fp('#6A4429'))
    for i in range(1, 9): c.drawLine(-900, 820 + i * i * 6.5, W + 900, 820 + i * i * 6.5, ink(3, '#553520'))
    line(c, -900, 820, W + 900, 820, LW)
    win = window(c, 150, 96, 800, 640, time, seed=o.get('seed', 5))
    (jr_framed(c, 1075, 290, 200) if o.get('jr') else frame_pic(c, 990, 190)); wall_clock(c, 1330, 250); calendar(c, 1500, 170, *(o.get('calendar', 'MAY 12').split(' ', 1) + ['12'])[:2])
    rect(c, 1430, 560, 1610, 800, '#7A2228', LW, r=26)
    c.drawOval(skia.Rect(1160, 1030, 1900, 1090), fp((0, 0, 0), 70, blur=14)); rect(c, 1230, 800, 1850, 1062, '#6E4426', LW)
    for (dx0, dx1) in ((1262, 1520), (1560, 1818)):
        rect(c, dx0, 836, dx1, 930, '#7C4E2C', LW * .7); circ(c, (dx0 + dx1) / 2, 883, 9, '#D0A548', LW * .6)
        rect(c, dx0, 956, dx1, 1040, '#7C4E2C', LW * .7); circ(c, (dx0 + dx1) / 2, 998, 9, '#D0A548', LW * .6)
    rect(c, 1196, 770, 1884, 802, '#8E5C36', LW); c.drawRect(skia.Rect(1250, 773, 1830, 782), fp('#2F6B45'))
    banker_lamp(c, 1740, 770)
    if o.get('era', 'modern') == 'old': old_phone(c, 1320, 770)
    else: monitor(c, 1440, 770)
    for k in range(3): rect(c, 1260 + k * 5, 752 - k * 6, 1380 + k * 5, 764 - k * 6, '#F7F3E8', LW * .6)
    plant(c, 60, 1000, .9); rug(c, 560, 930, 1360, 1070)
    spill = skia.Path.Polygon([(190, 700), (760, 700), (1040, 1090), (330, 1090)], True)
    return dict(floor=1024, ambient=AMBIENT[time],
                lights=[('pool', 1740, 720, 600, .95), ('pool', 1000, 560, 430, .92), ('oval', 1000, 1000, 380, 110, .7), ('path', win, .82, 10), ('path', spill, .36, 34)],
                bulbs=[(1740, 690, 430, '#FFD98A', 70), (1740, 664, 120, '#FFF3C8', 150)], spots=[(520, 1024), (1000, 1024), (1300, 1024)])


def set_home(c, o):
    time = o.get('time', 'night'); wall, stripe = WALLS.get(o.get('wall', 'plum'), WALLS['plum'])
    c.drawRect(skia.Rect(-900, -600, W + 900, 840), fp(wall))
    for i in range(-14, 48):
        for j in range(-6, 14): c.drawCircle(i * 70 + (j % 2) * 35, j * 70, 7, fp(stripe))
    c.drawRect(skia.Rect(-900, 760, W + 900, 840), fp(shade(wall, .7))); line(c, -900, 760, W + 900, 760, LW)
    c.drawRect(skia.Rect(-900, 840, W + 900, H + 600), fp('#8A5A36'))
    for i in range(-10, 40): c.drawLine(i * 120, 840, i * 120 - 260, H + 300, ink(3, '#764C2C'))
    line(c, -900, 840, W + 900, 840, LW)
    win = window(c, 1180, 130, 1700, 600, time, frame='#E8E0D0', seed=o.get('seed', 8), curtains='#3F7A8C')
    # bookshelf
    rect(c, 120, 200, 520, 820, '#6A4428', LW)
    r = random.Random(3)
    for k in range(4):
        y = 230 + k * 150; rect(c, 140, y + 128, 500, y + 142, '#5A3824', LW * .6); x = 152
        while x < 480:
            w = r.uniform(22, 40); h = r.uniform(80, 120); rect(c, x, y + 128 - h, x + w, y + 128, r.choice(['#C8242C', '#2F6B9A', '#D0A548', '#3E9A56', '#E8E0D0', '#7A4A8A']), LW * .5); x += w + 4
    # sofa
    c.drawOval(skia.Rect(620, 1020, 1300, 1080), fp((0, 0, 0), 70, blur=14))
    rect(c, 640, 760, 1280, 900, '#C2563A', LW, r=30); rect(c, 610, 840, 700, 1040, '#C2563A', LW, r=26); rect(c, 1220, 840, 1310, 1040, '#C2563A', LW, r=26)
    rect(c, 690, 880, 1230, 1000, '#D8694A', LW, r=20); line(c, 960, 885, 960, 995, LW * .7)
    # floor lamp
    line(c, 1500, 1040, 1500, 640, 14, INK); line(c, 1500, 1040, 1500, 640, 7, '#D0A548'); oval(c, 1440, 1030, 1560, 1052, '#2B2D3C', LW * .7)
    poly(c, [(1430, 640), (1570, 640), (1540, 540), (1460, 540)], '#FFF0C8', LW)
    if o.get('jr'): jr_framed(c, 900, 330, 190)
    plant(c, 1800, 1010, 1.0); rug(c, 520, 980, 1420, 1120, '#3F6E8C')
    return dict(floor=1030, ambient=AMBIENT[time],
                lights=[('pool', 1500, 640, 640, .95), ('pool', 960, 640, 520, .8), ('path', win, .8, 10), ('oval', 960, 1030, 520, 120, .6)],
                bulbs=[(1500, 600, 360, '#FFD98A', 80)], spots=[(800, 1030), (1120, 1030), (1450, 1030)])


def set_street(c, o):
    time = o.get('time', 'night'); sky(c, time, 760)
    if time == 'night': stars(c); moon(c, 1500, 150, 36); cloud(c, 700, 220, 1.0)
    elif time == 'day': sun(c, 1560, 160); cloud(c, 500, 210, 1.2, '#FFFFFF', 235); cloud(c, 1200, 300, .9, '#FFFFFF', 220)
    else: cloud(c, 700, 260, 1.1, '#E58A7A')
    blur_begin(c, 2.0); far_city(c, 660, time, 8); c.restore()
    for (x, w, h, sd) in ((-90, 300, 500, 21), (210, 240, 410, 22), (1660, 250, 400, 24), (1900, 260, 470, 25)):
        block(c, x, w, h, 760, sd, time, lit=.34)
    shop = o.get('shop', 'CAFE'); awn = o.get('awning', '#C8242C')
    rect(c, 1090, 470, 1660, 760, '#4A3550' if time != 'day' else '#B9876A', LW)
    rect(c, 1140, 560, 1380, 720, '#F6DE96' if time != 'day' else '#BFE3F2', LW); line(c, 1260, 560, 1260, 720, LW * .7)
    rect(c, 1440, 540, 1580, 760, '#6A4428', LW); circ(c, 1558, 660, 7, '#D0A548', LW * .5)
    aw = poly(c, [(1070, 470), (1680, 470), (1710, 540), (1040, 540)], awn, LW)
    c.save(); c.clipPath(aw, doAntiAlias=True)
    for i in range(0, 14, 2): c.drawPath(skia.Path.Polygon([(1070 + i * 46, 470), (1116 + i * 46, 470), (1092 + i * 48, 540), (1044 + i * 48, 540)], True), fp('#F4EFE2'))
    c.restore(); c.drawPath(aw, ink(LW)); label(c, shop, 1375, 452, fit_size(shop, 60, 520), '#F6DE96', align='center', stroke=8, skew=-0.1)
    pav, road = ('#444B70', '#30365A') if time != 'day' else ('#B8B2A8', '#8C8A90')
    c.drawRect(skia.Rect(-900, 760, W + 900, 840), fp(pav)); line(c, -900, 760, W + 900, 760, LW); line(c, -900, 840, W + 900, 840, LW)
    c.drawRect(skia.Rect(-900, 840, W + 900, H + 600), fp(road)); r = random.Random(4)
    for row in range(7):
        yy = 856 + row * 36 + row * row * 1.5; wd = 84 + row * 8
        for kx in range(-6, 32):
            xx = kx * (wd + 10) + (row % 2) * wd / 2 - 100
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(xx, yy, xx + wd, yy + 24 + row * 2), 10, 10), fp(shade(road, 1.12) if r.random() < .7 else shade(road, 1.25)))
    if o.get('jr'): jr_mark(c, 330, 600, 170, dark=time == 'day')
    street_lamp(c, 560, 842, 330); cone = cone_path(560, 300, 80, 760, 780, lean=110)
    return dict(floor=1000, ambient=dict(night='#5A69B6', dusk=AMBIENT['dusk'], day=AMBIENT['day'])[time],
                lights=[('path', cone, .92, 24), ('oval', 690, 1000, 520, 120, .85), ('pool', 1260, 640, 380, .9), ('pool', 960, 560, 420, .5)],
                bulbs=[(560, 290, 130, '#FFF0B4', 170), (1260, 640, 360, '#FFD98A', 44)], cone=cone, spots=[(400, 1000), (860, 1000), (1300, 1000)])


def set_skyline(c, o):
    time = o.get('time', 'night'); sky(c, time, 900)
    if time == 'night': stars(c); moon(c, 1570, 190)
    elif time == 'day': sun(c, 1560, 180, 70)
    for (x, y, s_) in ((380, 250, 1.5), (1250, 360, 1.1), (1760, 470, .9)):
        cloud(c, x, y, s_, dict(night='#2C3B80', dusk='#E58A7A', day='#FFFFFF')[time], 230)
    blur_begin(c, 2.2); far_city(c, 800, time, o.get('seed', 3)); c.restore()
    for (x, w, h, sd) in ((-60, 250, 300, 1), (190, 210, 380, 2), (400, 250, 250, 3), (650, 170, 460, 9), (840, 230, 560, 6), (1090, 190, 420, 7),
                          (1330, 190, 260, 8), (1500, 240, 330, 4), (1740, 230, 400, 5)):
        block(c, x, w, h, 866, sd, time)
    water = dict(night=('#16215A', '#0A1034'), dusk=('#6A4A7A', '#3A2A55'), day=('#7FB8DA', '#4F8FB8'))[time]
    c.drawRect(skia.Rect(-900, 866, W + 900, H + 500), sp(linear(0, 866, 0, 1080, [hx(water[0]), hx(water[1])]))); c.drawLine(-900, 866, W + 900, 866, ink(LW))
    for i in range(30):
        yy = 884 + i * 7.5 + (i % 3) * 2; xx = (i * 211) % (W + 500) - 250
        c.drawLine(xx, yy, xx + 50 + (i % 4) * 26, yy, ink(3.5, '#F2D88C' if time != 'day' else '#FFFFFF', 120 - i * 2))
    return dict(floor=1000, ambient=AMBIENT[time] if time != 'night' else '#6A78C0',
                lights=[('pool', 960, 600, 900, .55)], bulbs=[], spots=[(960, 1000)])


def set_board(c, o):
    time = o.get('time', 'day'); wall, stripe = WALLS.get(o.get('wall', 'cream'), WALLS['cream'])
    c.drawRect(skia.Rect(-900, -600, W + 900, 900), fp(wall))
    for i in range(-14, 48): c.drawLine(i * 62, -600, i * 62, 900, ink(8, stripe))
    c.drawRect(skia.Rect(-900, 900, W + 900, H + 600), fp('#7A5236')); line(c, -900, 900, W + 900, 900, LW)
    kind = o.get('board', 'chalk'); bc = '#2F5A46' if kind == 'chalk' else '#F8F8F2'
    rect(c, 240, 110, 1680, 800, '#8E5C36', LW, r=8); rect(c, 270, 140, 1650, 770, bc, LW * .7)
    if kind == 'chalk':
        r = random.Random(2)
        for _ in range(40): c.drawCircle(r.uniform(290, 1630), r.uniform(160, 750), r.uniform(20, 70), fp('#FFFFFF', 6))
    rect(c, 300, 800, 1620, 824, '#A87A50', LW * .7)
    return dict(floor=1060, ambient=AMBIENT[time], lights=[('pool', 960, 460, 1100, .9)], bulbs=[], board=(270, 140, 1650, 770),
                chalk=(kind == 'chalk'), spots=[(160, 1060), (1780, 1060)])


def set_table(c, o):
    paper = o.get('paper', '#F6EED4'); felt = o.get('felt', '#2F6B45')
    c.drawRect(skia.Rect(-900, -700, W + 900, H + 700), sp(radial(960, 520, 1300, [hx(paper), hx(shade(paper, .94)), hx(shade(paper, .84))], [0, .6, 1])))
    for (sx, sy, r, a) in SPECK: c.drawCircle(sx, sy, r, fp('#9A8F6E', a))
    for (ya, yb) in ((-700, 64), (1016, H + 700)): c.drawRect(skia.Rect(-900, ya, W + 900, yb), fp(felt))
    for yy in (64, 1016): line(c, -900, yy, W + 900, yy, LW)
    return dict(floor=None, ambient=None, lights=[], bulbs=[])


def set_void(c, o):
    v = o.get('color', '#F3E6C8'); c.drawRect(skia.Rect(-900, -700, W + 900, H + 700), sp(radial(960, 520, 1400, [hx(shade(v, 1.08)), hx(v), hx(shade(v, .8))], [0, .55, 1])))
    for (sx, sy, r, a) in SPECK[::2]: c.drawCircle(sx, sy, r, fp(shade(v, .7), a * .6))
    if o.get('floor', True):
        c.drawRect(skia.Rect(-900, 1010, W + 900, H + 700), fp(shade(v, .82))); line(c, -900, 1010, W + 900, 1010, LW)
    return dict(floor=1010, ambient=None, lights=[], bulbs=[], spots=[(560, 1010), (960, 1010), (1360, 1010)])


def set_black(c, o):
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp(o.get('color', '#000000'))); return dict(floor=None, ambient=None, lights=[], bulbs=[])


def set_map(c, o):
    c.drawRect(skia.Rect(-900, -700, W + 900, H + 700), fp('#0E1840'))
    for i in range(-8, 30): c.drawLine(i * 120, -700, i * 120, H + 700, ink(2, '#1A2658')); c.drawLine(-900, i * 120, W + 900, i * 120, ink(2, '#1A2658'))
    r = random.Random(o.get('seed', 1))

    def blob(cx, cy, rx, ry, n=14, jag=.22):
        p = skia.Path(); pts = []
        for i in range(n):
            a = i * 2 * math.pi / n; k = 1 + r.uniform(-jag, jag); pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
        p.moveTo((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]; p.quadTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        p.close(); return p
    for (cx, cy, rx, ry) in ((380, 640, 620, 520), (1560, 560, 560, 480), (1000, 120, 300, 140)):
        land = blob(cx, cy, rx, ry); c.drawPath(land, fp('#2A3A80')); c.drawPath(land, ink(LW))
        c.save(); c.clipPath(land, doAntiAlias=True)
        for i in range(-6, 26): c.drawLine(i * 120, -700, i * 120, H + 700, ink(2, '#34468E'))
        c.restore()
    for _ in range(4):
        x, y = r.uniform(700, 1250), r.uniform(700, 1000); isl = blob(x, y, r.uniform(30, 70), r.uniform(20, 45), 8); shape(c, isl, '#2A3A80', LW * .7)
    for k in range(18):  # waves
        x, y = r.uniform(820, 1150), r.uniform(250, 1000); w = skia.Path(); w.moveTo(x, y); w.quadTo(x + 14, y - 10, x + 28, y); w.quadTo(x + 42, y + 10, x + 56, y); c.drawPath(w, ink(3, '#2C3C86'))
    return dict(floor=None, ambient=None, lights=[], bulbs=[])


def set_bridge(c, o):
    """Wooden footbridge over a river (night/dusk/day). Characters stand on the deck (floor 1000)."""
    time = o.get('time', 'night'); sky(c, time, 760)
    if time == 'night': stars(c); moon(c, 1560, 170, 54)
    elif time == 'day': sun(c, 1560, 170)
    far_city(c, 640, time, seed=o.get('seed', 5))
    water = {'night': '#13306A', 'dusk': '#4E4A86', 'day': '#4F9BD8'}[time]
    c.drawRect(skia.Rect(-900, 640, W + 900, H + 600), fp(water))
    for i in range(16): line(c, i * 150 - 100, 700 + (i % 4) * 60, i * 150 - 30, 700 + (i % 4) * 60, 4, shade(water, 1.35))
    poly(c, [(-900, 980), (W + 900, 980), (W + 900, 1050), (-900, 1050)], '#7A4A28')
    for i in range(-6, 30): line(c, i * 90, 980, i * 90 - 6, 1050, 3, '#4E2E18')
    for i in range(-4, 14): rect(c, i * 170 - 14, 1050, i * 170 + 14, H + 300, '#5A3A22', LW)
    line(c, -900, 800, W + 900, 800, LW * 2.2, '#5A3A22')
    for i in range(-4, 14): rect(c, i * 170 - 8, 800, i * 170 + 8, 980, '#6B4428', LW * .8)
    street_lamp(c, 1320, 980, 520); cone = cone_path(1320, 490, 70, 620, 500, lean=-40)
    return dict(floor=1000, ambient=AMBIENT[time],
                lights=[('path', cone, .9, 24), ('oval', 1300, 1000, 480, 110, .85), ('pool', 1560, 170, 260, .5), ('pool', 900, 600, 520, .45)],
                bulbs=[(1320, 470, 130, '#FFF0B4', 170), (1320, 520, 420, '#FFD98A', 44)], cone=cone, spots=[(560, 1000), (960, 1000), (1400, 1000)])



# ---------------------------------------------------------------- JR logo inside scene objects (anti-copy, v1.6): shot field "jr": true
_JR = {}
def _jr_img(dark):
    k = "jr_logo_dark.png" if dark else "jr_logo.png"
    if k not in _JR:
        import os as _os
        _JR[k] = skia.Image.open(_os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "assets", k))
    return _JR[k]


def jr_mark(c, x, y, w, dark=False, panel=False, rot=0.0):
    """Channel logo painted straight on a surface (no box by default). dark=True: ink-coloured logo for light surfaces."""
    im = _jr_img(dark); h = w * im.height() / im.width(); c.save(); c.translate(x, y); c.rotate(rot)
    if panel: rect(c, -w / 2 - 16, -h / 2 - 14, w / 2 + 16, h / 2 + 14, '#1C1B22', LW * .6, r=10)
    c.drawImageRect(im, skia.Rect(-w / 2, -h / 2, w / 2, h / 2), skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()


def jr_framed(c, cx, cy, w, mat='#F3EBD6'):
    """A landscape picture frame on the wall whose whole picture is the logo."""
    im = _jr_img(True); h = w * im.height() / im.width(); pad = 16
    rect(c, cx - w / 2 - pad - 16, cy - h / 2 - pad - 16, cx + w / 2 + pad + 16, cy + h / 2 + pad + 16, '#C39A45', LW)
    rect(c, cx - w / 2 - pad, cy - h / 2 - pad, cx + w / 2 + pad, cy + h / 2 + pad, mat, LW * .6)
    c.drawImageRect(im, skia.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), skia.SamplingOptions(skia.FilterMode.kLinear))


# ---------------------------------------------------------------- Bangladesh sets (v1.4): factory, shopfront, village, bank, busstand
def tree(c, x, y, s=1.0, leaf='#3E9A56', trunk='#6B4428'):
    rect(c, x - 14 * s, y - 150 * s, x + 14 * s, y, trunk, LW * .8)
    p = None
    for dx, dy, r in ((-60, -170, 70), (0, -230, 86), (62, -170, 70), (0, -150, 66)):
        q = skia.Path(); q.addCircle(x + dx * s, y + dy * s, r * s); p = q if p is None else skia.Op(p, q, skia.PathOp.kUnion_PathOp)
    shape(c, p, leaf, LW * .8)


def banana_tree(c, x, y, s=1.0, leaf='#4FA84A'):
    line(c, x, y, x + 6 * s, y - 230 * s, 34 * s, INK); line(c, x, y, x + 6 * s, y - 230 * s, 22 * s, '#8FA85A')
    for a_ in (-150, -110, -60, -20, 30):
        a = math.radians(a_); ex, ey = x + 6 * s + 170 * s * math.cos(a), y - 230 * s + 120 * s * math.sin(a) - 20 * s
        lf = skia.Path(); lf.moveTo(x + 6 * s, y - 230 * s); lf.quadTo((x + ex) / 2, ey - 70 * s, ex, ey); lf.quadTo((x + ex) / 2, ey + 10 * s, x + 6 * s, y - 230 * s); lf.close()
        shape(c, lf, leaf, LW * .7)


def ground(c, y0, col, line_col=None):
    c.drawRect(skia.Rect(-900, y0, W + 900, H + 600), fp(col)); line(c, -900, y0, W + 900, y0, LW)


def _sky_dressing(c, time, sunx=1560):
    if time == 'night': stars(c); moon(c, sunx, 150, 40)
    elif time == 'day': sun(c, sunx, 160); cloud(c, 420, 220, 1.1, '#FFFFFF', 235); cloud(c, 1150, 300, .8, '#FFFFFF', 220)
    else: cloud(c, 600, 250, 1.1, '#E58A7A'); cloud(c, 1300, 200, .8, '#E58A7A')


def set_factory(c, o):
    """Garment factory: long sawtooth-roof building, sign board, iron gate (sign text = o['shop'])."""
    time = o.get('time', 'day'); sky(c, time, 700); _sky_dressing(c, time, 1700)
    blur_begin(c, 2.0); far_city(c, 600, time, 11); c.restore()
    wall = dict(day='#E2D5BC', dusk='#9C8296', night='#3A4170')[time]; win = dict(day='#9FC6DE', dusk='#6E5A88', night='#F2D88C')[time]
    rect(c, 120, 330, 1500, 820, wall, LW)
    for i in range(7):   # sawtooth roof
        x0 = 120 + i * 197; poly(c, [(x0, 330), (x0 + 197, 330), (x0 + 197, 250)], shade(wall, .8), LW); rect(c, x0 + 150, 262, x0 + 190, 322, win, LW * .5)
    for j in range(3):
        for i in range(10):
            wx, wy = 170 + i * 132, 400 + j * 120; rect(c, wx, wy, wx + 86, wy + 70, win, LW * .6); line(c, wx + 43, wy, wx + 43, wy + 70, LW * .4)
            if time == 'night': c.drawRect(skia.Rect(wx - 10, wy - 10, wx + 96, wy + 80), fp('#FFD98A', 30, blur=8))
    rect(c, 1580, 190, 1650, 820, shade(wall, .75), LW); rect(c, 1570, 170, 1660, 200, shade(wall, .6), LW)  # chimney
    sign = o.get('shop', 'গার্মেন্টস কারখানা'); sw = min(760, text_w(sign, 64) + 120)
    rect(c, 810 - sw / 2, 150, 810 + sw / 2, 236, '#2F5A8A', LW, r=10); label(c, sign, 810, 214, fit_size(sign, 64, sw - 60), CREAM, align='center', skew=0)
    line(c, 810 - sw / 3, 236, 810 - sw / 3, 330, LW * 1.2); line(c, 810 + sw / 3, 236, 810 + sw / 3, 330, LW * 1.2)
    # boundary wall + gate
    rect(c, -900, 700, W + 900, 840, dict(day='#C9B79A', dusk='#7E6680', night='#2C3360')[time], LW)
    rect(c, 1060, 600, 1120, 840, '#8A7A6A', LW); rect(c, 1540, 600, 1600, 840, '#8A7A6A', LW)
    for k in range(13): line(c, 1132 + k * 32, 640, 1132 + k * 32, 840, 9, '#2B2D3C')
    line(c, 1120, 650, 1540, 650, 12, '#2B2D3C'); line(c, 1120, 760, 1540, 760, 12, '#2B2D3C')
    ground(c, 840, dict(day='#A8A29A', dusk='#6A5E78', night='#30365A')[time])
    for k in range(-4, 24): c.drawRect(skia.Rect(k * 140, 950, k * 140 + 70, 962), fp('#F2EEE8', 120))
    if o.get('jr'): jr_mark(c, 230, 772, 190, dark=time == 'day')
    street_lamp(c, 380, 842, 380); cone = cone_path(380, 350, 80, 700, 680, lean=80)
    return dict(floor=1000, ambient=AMBIENT[time], lights=[('path', cone, .9, 24), ('oval', 460, 1000, 500, 120, .8), ('pool', 810, 500, 700, .6)],
                bulbs=[(380, 340, 130, '#FFF0B4', 170)], cone=cone, spots=[(560, 1000), (900, 1000), (1300, 1000)])


def set_shopfront(c, o):
    """Neighbourhood grocery (mudi dokan): open front, shelves of goods, hanging packets, counter (sign text = o['shop'])."""
    time = o.get('time', 'day'); sky(c, time, 300); _sky_dressing(c, time, 1750)
    wall = dict(day='#D9C29A', dusk='#8E7086', night='#3B3A66')[time]
    rect(c, -900, 120, W + 900, 840, wall, LW)
    sign = o.get('shop', 'মুদি দোকান'); rect(c, 300, 150, 1620, 270, '#C8242C', LW, r=8)
    label(c, sign, 960, 240, fit_size(sign, 84, 1100), '#FFF3C8', align='center', stroke=8, skew=-0.06)
    rect(c, 300, 290, 1620, 800, '#5A3A22', LW)  # shop opening
    inside = '#7A5232' if time != 'night' else '#6A4A30'; rect(c, 330, 310, 1590, 790, inside, LW * .6)
    r = random.Random(12); cols = ['#E8B04A', '#C8242C', '#2F8A5A', '#3B6EA8', '#F4EFE2', '#E07A3A', '#8A3B8A']
    for k in range(3):
        y = 430 + k * 125; rect(c, 340, y, 1580, y + 14, '#3E2616', LW * .5); x = 352
        while x < 1560:
            w = r.uniform(28, 60); h = r.uniform(50, 95); kind = r.random()
            if kind < .3: circ(c, x + w / 2, y - h / 2, min(w, h) / 2, r.choice(cols), LW * .45)
            else: rect(c, x, y - h, x + w, y, r.choice(cols), LW * .45, r=6)
            x += w + 6
    for k in range(16):  # hanging chips packets
        px = 360 + k * 78; line(c, px, 300, px, 330, 3, INK); rect(c, px - 24, 330, px + 24, 392, r.choice(cols), LW * .45, r=6)
    rect(c, 300, 700, 1620, 840, '#8E5C36', LW)  # counter
    for k in range(4): rect(c, 420 + k * 120, 610, 500 + k * 120, 700, '#CFE6F0', LW * .6, r=18); rect(c, 425 + k * 120, 640, 495 + k * 120, 700, r.choice(cols), 0, r=14)
    poster = o.get('poster')
    if poster:
        rect(c, 1240, 560, 1560, 690, '#FFF3C8', LW, r=8); label(c, poster, 1400, 645, fit_size(poster, 48, 280), '#C8242C', align='center', skew=0)
    ground(c, 840, dict(day='#B8B2A8', dusk='#6A5E78', night='#30365A')[time])
    for k in range(-4, 24): line(c, k * 160, 840, k * 160 - 220, H + 200, 3, shade(dict(day='#B8B2A8', dusk='#6A5E78', night='#30365A')[time], .85))
    if o.get('jr'): jr_mark(c, 1500, 212, 170)
    line(c, 960, 280, 960, 330, 4, INK); circ(c, 960, 344, 18, '#FFF0B4', LW * .6)
    return dict(floor=1000, ambient=dict(night='#5A69B6', dusk=AMBIENT['dusk'], day=AMBIENT['day'])[time],
                lights=[('pool', 960, 560, 760, .95), ('oval', 960, 1000, 700, 140, .7)], bulbs=[(960, 344, 420, '#FFD98A', 60)],
                spots=[(520, 1000), (960, 1000), (1400, 1000)])


def set_village(c, o):
    """Village yard: tin-roof house, banana + round trees, field and pond."""
    time = o.get('time', 'day'); sky(c, time, 720); _sky_dressing(c, time, 1600)
    far = dict(day='#6FAE5C', dusk='#6A6A7A', night='#1E3A3A')[time]
    p = skia.Path(); p.moveTo(-900, 640)
    for k in range(-6, 30): p.quadTo(k * 110 + 55, 560 + (k % 3) * 20, k * 110 + 110, 640)
    p.lineTo(W + 900, 700); p.lineTo(-900, 700); p.close(); c.drawPath(p, fp(far))
    ground(c, 690, dict(day='#9CC76A', dusk='#7A7A6A', night='#2A4A3A')[time])
    wallc = dict(day='#C9A27A', dusk='#8E6E72', night='#4A3E50')[time]; roof = dict(day='#8E9AA8', dusk='#6E6A86', night='#3A4060')[time]
    rect(c, 980, 520, 1620, 860, wallc, LW)
    for k in range(1, 12): line(c, 980 + k * 53, 520, 980 + k * 53, 860, 3, shade(wallc, .85))
    poly(c, [(920, 540), (1680, 540), (1560, 380), (1040, 380)], roof, LW)
    for k in range(1, 22): line(c, 940 + k * 34, 540, 1048 + k * 24, 382, 3, shade(roof, .8))
    rect(c, 1240, 640, 1360, 860, '#6B4428', LW); circ(c, 1340, 750, 6, '#D0A548', LW * .4)
    rect(c, 1060, 620, 1170, 720, '#2B2D3C' if time == 'night' else '#4A3A2A', LW); line(c, 1115, 620, 1115, 720, LW * .5)
    if time == 'night': c.drawRect(skia.Rect(1050, 610, 1180, 730), fp('#FFD98A', 60, blur=10)); rect(c, 1062, 622, 1168, 718, '#F2D88C', LW * .5)
    banana_tree(c, 820, 860, 1.0); tree(c, 260, 840, 1.25, dict(day='#3E9A56', dusk='#5A6A5A', night='#1E4A3A')[time]); tree(c, 1800, 820, 1.0, dict(day='#4FA84A', dusk='#5A6A5A', night='#1E4A3A')[time])
    if o.get('jr'): jr_mark(c, 1490, 600, 150, dark=time != 'night')
    pond = dict(day='#5FA8D8', dusk='#6A5A8A', night='#1A2C5A')[time]; oval(c, -200, 900, 420, 1010, pond, LW)
    ground(c, 860, dict(day='#C9A46A', dusk='#8A7468', night='#3A3448')[time])
    return dict(floor=1000, ambient=AMBIENT[time], lights=[('pool', 1115, 670, 420, .9), ('oval', 960, 1000, 600, 140, .5), ('pool', 1600, 150, 300, .4)],
                bulbs=[(1115, 670, 260, '#FFD98A', 50)], spots=[(560, 1000), (900, 1000), (1400, 1000)])


def set_bank(c, o):
    """Bank hall: teller counter with glass windows, ceiling lights, tiled floor (sign text = o['shop'])."""
    time = o.get('time', 'day'); wall = '#DCE6EC' if time != 'night' else '#5A6A8A'
    c.drawRect(skia.Rect(-900, -600, W + 900, 860), fp(wall))
    for i in range(-14, 48): c.drawLine(i * 90, -600, i * 90, 860, ink(4, shade(wall, .95)))
    sign = o.get('shop', 'ব্যাংক'); rect(c, 560, 90, 1360, 190, '#1F4E79', LW, r=10); label(c, sign, 960, 168, fit_size(sign, 70, 700), '#FFFFFF', align='center', skew=0)
    rect(c, 140, 300, 1780, 640, '#F7F3E8', LW)
    for k in range(4):
        x0 = 190 + k * 400; rect(c, x0, 330, x0 + 330, 620, '#BFE3F2', LW * .7)
        c.drawLine(x0 + 40, 340, x0 + 120, 610, ink(10, '#FFFFFF', 90)); label(c, ["ক্যাশ", "জমা", "উত্তোলন", "তথ্য"][k], x0 + 165, 400, 40, '#1F4E79', align='center', skew=0)
    rect(c, 100, 640, 1820, 860, '#8E5C36', LW); rect(c, 80, 620, 1840, 660, '#A87A50', LW)
    if o.get('jr'): jr_framed(c, 300, 200, 200)
    wall_clock(c, 1660, 200, 54)
    for k in range(5): circ(c, 260 + k * 350, 30, 30, '#FFF6D0', LW * .6)
    ground(c, 860, '#E8DFCF' if time != 'night' else '#4A4E6A')
    for i in range(-8, 30): c.drawLine(i * 160, 860, i * 160 - 260, H + 300, ink(3, '#CFC4B0'))
    for j in range(1, 6): c.drawLine(-900, 860 + j * j * 9, W + 900, 860 + j * j * 9, ink(3, '#CFC4B0'))
    return dict(floor=1020, ambient=AMBIENT[time], lights=[('pool', 960, 400, 1000, .95)], bulbs=[], spots=[(520, 1020), (960, 1020), (1400, 1020)])


def set_busstand(c, o):
    """Bus stand: parked bus on the left, ticket counter booth on the right (sign text = o['shop'])."""
    time = o.get('time', 'dusk'); sky(c, time, 760); _sky_dressing(c, time, 1500)
    blur_begin(c, 2.0); far_city(c, 660, time, 6); c.restore()
    ground(c, 760, dict(day='#B8B2A8', dusk='#5E5470', night='#30365A')[time])
    bc = o.get('bus', '#C8242C'); rect(c, -260, 420, 900, 860, bc, LW, r=40); rect(c, -260, 720, 900, 760, '#F4EFE2', LW * .6)
    for k in range(6): rect(c, -200 + k * 175, 470, -60 + k * 175, 600, '#BFE3F2' if time == 'day' else '#F2D88C', LW * .6, r=10)
    rect(c, 760, 470, 870, 760, '#2B2D3C', LW * .7, r=8)
    if o.get('jr'): jr_mark(c, 330, 665, 230)
    for wx in (40, 640): circ(c, wx, 870, 70, '#2B2D3C', LW); circ(c, wx, 870, 28, '#8A8A92', LW * .6)
    rect(c, 1180, 420, 1760, 840, '#2F6B4E', LW); rect(c, 1240, 520, 1700, 700, '#F6DE96' if time != 'day' else '#CFE6F0', LW * .7)
    sign = o.get('shop', 'বাস কাউন্টার'); rect(c, 1160, 340, 1780, 430, '#F4EFE2', LW, r=8); label(c, sign, 1470, 408, fit_size(sign, 60, 560), '#2F6B4E', align='center', skew=0)
    rect(c, 1160, 700, 1780, 740, '#8E5C36', LW)
    ground(c, 900, dict(day='#8C8A90', dusk='#4A4460', night='#262A48')[time])
    return dict(floor=1000, ambient=AMBIENT[time], lights=[('pool', 1470, 610, 520, .95), ('oval', 1300, 1000, 600, 130, .7), ('pool', 300, 540, 500, .6)],
                bulbs=[(1470, 610, 360, '#FFD98A', 50)], spots=[(560, 1000), (960, 1000), (1400, 1000)])


def _leafy(c, x, y, s, leaf, dry=False):
    """One crop plant (tobacco/maize-like broad leaves); dry=True droops and browns it."""
    col = '#B89A5A' if dry else leaf
    for a_ in ((-150, -30), (-30, -150)) if not dry else ((-170, -10), (-10, -170)):
        for k, h in enumerate((70, 110)):
            ang = math.radians(a_[k % 2]); ex, ey = x + 70 * s * math.cos(ang), y - h * s + (40 * s if dry else 0) + 46 * s * math.sin(ang)
            lf = skia.Path(); lf.moveTo(x, y - h * s * .6); lf.quadTo((x + ex) / 2, ey - 26 * s, ex, ey); lf.quadTo((x + ex) / 2, ey + 16 * s, x, y - h * s * .6); lf.close()
            shape(c, lf, col, LW * .45)
    line(c, x, y, x, y - 120 * s * (.7 if dry else 1), 7 * s, INK); line(c, x, y, x, y - 120 * s * (.7 if dry else 1), 3.5 * s, shade(col, .8))


def set_farm(c, o):
    """Farmland: rolling hills, rows of broad-leaf crops, red barn + farmhouse, fence. o['dry']=True: withered, cracked field."""
    time = o.get('time', 'day'); dry = bool(o.get('dry')); sky(c, time, 640); _sky_dressing(c, time, 1650)
    hills = dict(day=('#8CBF63', '#76AD52'), dusk=('#7A7A6A', '#6A6A5E'), night=('#22403A', '#1C3632'))[time]
    if dry: hills = dict(day=('#C9B27A', '#B89E66'), dusk=('#8A7468', '#7A665C'), night=('#3A3448', '#30293E'))[time]
    for k, (base, amp, v) in enumerate(((560, 60, hills[0]), (620, 40, hills[1]))):
        p = skia.Path(); p.moveTo(-900, base)
        for i in range(-8, 32): p.quadTo(i * 120 + 60, base - amp * (1 + (i + k) % 3 * .4), i * 120 + 120, base)
        p.lineTo(W + 900, 900); p.lineTo(-900, 900); p.close(); c.drawPath(p, fp(v)); c.drawPath(p, ink(LW * .6))
    # barn + farmhouse on the hill
    barn = '#B23A2E' if time == 'day' else shade('#B23A2E', .6 if time == 'dusk' else .4)
    rect(c, 1240, 420, 1480, 640, barn, LW); poly(c, [(1220, 430), (1360, 320), (1500, 430)], shade(barn, .75), LW)
    rect(c, 1320, 520, 1400, 640, '#F4EFE2' if time != 'night' else '#6A6A80', LW * .7); line(c, 1320, 520, 1400, 640, LW * .5); line(c, 1400, 520, 1320, 640, LW * .5)
    rect(c, 1520, 500, 1700, 640, '#E8DCC0' if time != 'night' else '#4A4A66', LW); poly(c, [(1505, 505), (1610, 430), (1715, 505)], '#5A4A3A', LW)
    win = '#F2D88C' if time != 'day' else '#9FC6DE'; rect(c, 1560, 540, 1610, 590, win, LW * .5)
    if time != 'day': c.drawRect(skia.Rect(1550, 530, 1620, 600), fp('#FFD98A', 50, blur=8))
    tree(c, 300, 620, .9, dict(day='#3E9A56', dusk='#5A6A5A', night='#1E4A3A')[time] if not dry else '#8A7A4A')
    # field
    soil = dict(day='#9A6A42', dusk='#6A4E4A', night='#2E2838')[time]
    if dry: soil = dict(day='#C4A070', dusk='#8A6E5E', night='#3A3040')[time]
    c.drawRect(skia.Rect(-900, 660, W + 900, H + 600), fp(soil)); line(c, -900, 660, W + 900, 660, LW)
    leaf = dict(day='#4FA84A', dusk='#5E7A52', night='#24503E')[time]
    r = random.Random(21)
    for j, y in enumerate((700, 760, 830, 910, 1000, 1100)):
        s_ = .45 + j * .2; gap = 70 + j * 46
        c.drawLine(-900, y + 6, W + 900, y + 6, ink(4 + j, shade(soil, .8)))
        x = -60 + (j % 2) * gap / 2
        while x < W + 80:
            if dry and r.random() < .35: x += gap; continue
            _leafy(c, x, y, s_, leaf, dry); x += gap
    if dry:
        for k in range(14):
            x0 = r.uniform(0, W); y0 = r.uniform(700, 1060); cr = skia.Path(); cr.moveTo(x0, y0)
            for _ in range(4): x0 += r.uniform(-40, 40); y0 += r.uniform(6, 26); cr.lineTo(x0, y0)
            c.drawPath(cr, ink(3, shade(soil, .6)))
    # fence
    for k in range(9): rect(c, 40 + k * 120, 600, 54 + k * 120, 680, '#8A6A42', LW * .6)
    line(c, 30, 620, 1030, 620, 8, '#8A6A42'); line(c, 30, 650, 1030, 650, 8, '#8A6A42')
    if o.get('jr'): jr_mark(c, 1360, 380, 110)
    return dict(floor=1010, ambient=AMBIENT[time], lights=[('pool', 1580, 560, 300, .8), ('oval', 960, 1000, 800, 160, .6)],
                bulbs=[(1585, 565, 120, '#FFD98A', 60)] if time != 'day' else [], spots=[(560, 1010), (960, 1010), (1400, 1010)])


def _note(c, x, y, w, rot=0, v='#6FA36A', text=None):
    h = w * .48; c.save(); c.translate(x, y); c.rotate(rot)
    rect(c, -w / 2, -h / 2, w / 2, h / 2, v, LW * .6); rect(c, -w / 2 + w * .08, -h / 2 + h * .14, w / 2 - w * .08, h / 2 - h * .14, shade(v, 1.15), LW * .3)
    circ(c, 0, 0, h * .26, v, LW * .3)
    if text: label(c, text, 0, h * .12, fit_size(text, h * .36, w * .5), shade(v, .45), align='center', skew=0)
    c.restore()


def set_press(c, o):
    """Money printing hall: a big two-roller press spitting out sheets of notes, stacked bundles, hanging lamps (sign = o['shop'])."""
    time = o.get('time', 'night'); wall = dict(day='#5E6E68', dusk='#55506A', night='#2F3A4E')[time]
    c.drawRect(skia.Rect(-900, -600, W + 900, 860), fp(wall))
    for i in range(-10, 40): c.drawLine(i * 120, -600, i * 120, 860, ink(4, shade(wall, .9)))
    sign = o.get('shop', 'টাকার ছাপাখানা'); sw = min(900, text_w(sign, 66) + 120)
    rect(c, 960 - sw / 2, 70, 960 + sw / 2, 160, '#C8242C', LW, r=8); label(c, sign, 960, 140, fit_size(sign, 66, sw - 60), CREAM, align='center', skew=0)
    # press body
    rect(c, 520, 300, 1400, 820, '#3A4A5C', LW, r=24); rect(c, 560, 340, 1360, 470, '#4A5E74', LW * .7, r=14)
    for k in range(6): circ(c, 610 + k * 140, 405, 26, '#C9A04A', LW * .5)
    for cx_ in (760, 1160):
        circ(c, cx_, 600, 120, '#8A96A6', LW); circ(c, cx_, 600, 70, '#5E6A7A', LW * .7); circ(c, cx_, 600, 18, INK, 0)
        for a_ in range(0, 360, 60): a = math.radians(a_); line(c, cx_ + 22 * math.cos(a), 600 + 22 * math.sin(a), cx_ + 66 * math.cos(a), 600 + 66 * math.sin(a), 8, '#3E4A58')
    rect(c, 860, 520, 1060, 680, '#2A3440', LW * .7)
    # sheet coming out + output tray
    poly(c, [(1360, 640), (1720, 700), (1720, 760), (1360, 700)], '#DCE8D4', LW * .6)
    for k in range(4): _note(c, 1430 + k * 75, 690 + k * 11, 66, 9, text='$')
    rect(c, 1560, 760, 1860, 800, '#5A4A3A', LW * .7)
    # stacks of bundles on the left
    for k in range(4):
        for j in range(5 - k % 2):
            bx = 90 + k * 110; by = 800 - j * 38; rect(c, bx, by - 34, bx + 100, by, '#6FA36A', LW * .5); rect(c, bx + 40, by - 34, bx + 58, by, '#F4EFE2', LW * .3)
    for lx in (300, 1620): line(c, lx, -40, lx, 200, 4, INK); poly(c, [(lx - 40, 200), (lx + 40, 200), (lx + 20, 170), (lx - 20, 170)], "#2B2D3C", LW * .6)
    if o.get('jr'): jr_framed(c, 1640, 330, 170)
    ground(c, 840, dict(day='#6A6A6A', dusk='#4A4460', night='#262A40')[time])
    for i in range(-8, 30): c.drawLine(i * 160, 840, i * 160 - 260, H + 300, ink(3, '#3A3A4A'))
    return dict(floor=1010, ambient=dict(day='#C8CCD4', dusk=AMBIENT['dusk'], night='#4C5CA0')[time],
                lights=[('pool', 360, 260, 420, .9), ('pool', 960, 260, 520, 1.0), ('pool', 1560, 260, 420, .9), ('oval', 960, 1000, 900, 160, .6)],
                bulbs=[(360, 200, 140, '#FFE6A0', 120), (960, 200, 160, '#FFE6A0', 120), (1560, 200, 140, '#FFE6A0', 120)],
                spots=[(400, 1010), (960, 1010), (1500, 1010)])


def set_village_mango(c, o):
    """The village set with ripe mangoes hanging in the round trees (o['mangoes'] = how many, default 10)."""
    info = set_village(c, o); n = int(o.get('mangoes', 10)); r = random.Random(4)
    spots = [(260 + r.uniform(-120, 120), 840 - 1.25 * r.uniform(150, 280)) for _ in range(max(0, n - n // 3))] + \
            [(1800 + r.uniform(-80, 80), 820 - r.uniform(150, 280)) for _ in range(n // 3)]
    for (x, y) in spots:
        line(c, x, y - 34, x, y - 18, 4, INK); oval(c, x - 17, y - 22, x + 17, y + 22, '#F2B233', LW * .5); c.drawCircle(x - 6, y - 8, 5, fp('#FFE9A0'))
    return info


SETS = dict(bridge=set_bridge, office=set_office, home=set_home, street=set_street, skyline=set_skyline, board=set_board, table=set_table,
            void=set_void, black=set_black, map=set_map,
            factory=set_factory, shopfront=set_shopfront, village=set_village, bank=set_bank, busstand=set_busstand,
            farm=set_farm, press=set_press, mango=set_village_mango)


# ---------------------------------------------------------------- v1.13: date palm sap (khejur rosh) sets: palm, palmtop, hospital, pigfarm, kitchen
def _frond(c, x, y, ang, ln, s, leaf, lw):
    """One date palm frond: a curved rib with narrow leaflets on both sides."""
    a = math.radians(ang); ex, ey = x + ln * s * math.cos(a), y + ln * s * math.sin(a) + ln * s * .35
    mx, my = x + ln * s * .55 * math.cos(a), y + ln * s * .55 * math.sin(a) - 30 * s
    rib = skia.Path(); rib.moveTo(x, y); rib.quadTo(mx, my, ex, ey)
    meas = skia.PathMeasure(rib, False); L = meas.getLength(); n = max(9, int(ln * s / 26))
    for k in range(1, n + 1):
        pos, tan = meas.getPosTan(L * k / (n + 1)); px, py = pos.x(), pos.y(); tx, ty = tan.x(), tan.y()
        for sgn in (-1, 1):
            nx, ny = -ty * sgn, tx * sgn; l2 = ln * s * (.26 - .14 * k / n)
            fw = l2 * .16; lf = skia.Path(); lf.moveTo(px, py); lf.quadTo(px + nx * l2 * .5 + tx * fw, py + ny * l2 * .5 + ty * fw, px + nx * l2 + tx * l2 * .45, py + ny * l2 + ty * l2 * .45)
            lf.quadTo(px + nx * l2 * .5 - tx * fw * .2, py + ny * l2 * .5 - ty * fw * .2, px, py); lf.close(); shape(c, lf, leaf, max(2.2, lw * .32 * min(1, s * 1.6)))
    c.drawPath(rib, ink(lw * 1.1)); c.drawPath(rib, ink(lw * .45, shade(leaf, .7)))


def hanri(c, x, y, s=1.0, v='#B5652E', rope=True):
    """Clay sap pot (hanri) hanging with its mouth at x,y."""
    if rope: line(c, x - 30 * s, y + 4 * s, x - 10 * s, y - 40 * s, 4 * s, '#C9A46A'); line(c, x + 30 * s, y + 4 * s, x + 10 * s, y - 40 * s, 4 * s, '#C9A46A')
    oval(c, x - 58 * s, y + 6 * s, x + 58 * s, y + 116 * s, v, LW * .8 * max(s, .6))
    rect(c, x - 30 * s, y - 6 * s, x + 30 * s, y + 16 * s, shade(v, .85), LW * .6 * max(s, .6), r=6 * s)
    c.drawLine(x - 50 * s, y + 52 * s, x + 50 * s, y + 52 * s, ink(3 * s, shade(v, .7))); c.drawCircle(x - 26 * s, y + 40 * s, 10 * s, fp('#FFFFFF', 60))


def date_palm(c, x, base, h, s, time, pot=True, skirt=False, cut=True, seed=1):
    """A tall date palm (khejur gach): leaning trunk with leaf-base pattern, a crown of fronds, the V-cut, pipe and clay pot."""
    r = random.Random(seed); lean = r.uniform(-40, 40) * s; tx, ty = x + lean, base - h
    trunk = dict(day='#8A6A48', dusk='#6E5A5A', night='#3E3646')[time]
    leaf = dict(day='#4E9A48', dusk='#5E7A58', night='#23473C')[time]
    w0, w1 = 34 * s, 26 * s; p = skia.Path(); p.moveTo(x - w0, base); p.quadTo(x - w0 + lean * .3, base - h * .5, tx - w1, ty); p.lineTo(tx + w1, ty); p.quadTo(x + w0 + lean * .3, base - h * .5, x + w0, base); p.close()
    shape(c, p, trunk, LW * .9)
    c.save(); c.clipPath(p, doAntiAlias=True)
    for k in range(int(h / (26 * s))):
        yy = base - k * 26 * s; xx = x + lean * (k * 26 * s / h) ** 1.2
        c.drawLine(xx - 40 * s, yy, xx + 40 * s, yy - 18 * s, ink(3.5, shade(trunk, .75))); c.drawLine(xx - 40 * s, yy - 18 * s, xx + 40 * s, yy, ink(3.5, shade(trunk, .75)))
    c.restore()
    for ang in (-170, -150, -128, -105, -80, -55, -32, -12, 8, 150 + 30, 200 - 25):
        _frond(c, tx, ty, ang, r.uniform(170, 220), s, leaf, LW)
    for ang in (60, 100, 130):  # a few drooping old fronds
        _frond(c, tx, ty + 8 * s, ang - 90 + 90, r.uniform(120, 150), s * .9, shade(leaf, .75), LW)
    circ(c, tx, ty, 22 * s, shade(trunk, .9), LW * .7)
    if cut:
        cy = ty + 60 * s; oval(c, tx - 24 * s, cy - 26 * s, tx + 24 * s, cy + 26 * s, '#F2E2B8' if time != 'night' else '#B8A88A', LW * .6)
        line(c, tx, cy + 10 * s, tx + 30 * s, cy + 34 * s, 9 * s, INK); line(c, tx, cy + 10 * s, tx + 30 * s, cy + 34 * s, 5 * s, '#D8C27A')
        if pot: hanri(c, tx + 34 * s, cy + 44 * s, .55 * s, '#B5652E' if time != 'night' else '#7A4A32')
        if skirt:
            sk = '#C9A46A' if time != 'night' else '#8A7458'; rect(c, tx - 70 * s, cy - 44 * s, tx + 90 * s, cy + 120 * s, sk, LW * .8, r=10 * s)
            for k in range(1, 10): c.drawLine(tx - 70 * s + k * 16 * s, cy - 44 * s, tx - 70 * s + k * 16 * s, cy + 120 * s, ink(3, shade(sk, .75)))
            for yy in (cy, cy + 70 * s): c.drawLine(tx - 70 * s, yy, tx + 90 * s, yy, ink(4, shade(sk, .6)))
    return tx, ty


def _mist(c, y, a=70, v='#F4EFE2'):
    for k in range(6): c.drawOval(skia.Rect(-300 + k * 420, y - 40, 300 + k * 420, y + 40), fp(v, a, blur=26))


def set_palm(c, o):
    """Date palm grove at the village edge: palms with V-cuts and hanging clay pots, a hut, a straw stack, foreground grass.
    o['skirt']=True wraps each sap cut in a bamboo skirt; o['pots']=False hides the pots; dusk reads as a misty dawn."""
    time = o.get('time', 'dusk'); sky(c, time, 760); _sky_dressing(c, time, 1500)
    far = dict(day='#6FAE5C', dusk='#6E6A80', night='#1C3438')[time]
    p = skia.Path(); p.moveTo(-900, 650)
    for k in range(-6, 30): p.quadTo(k * 110 + 55, 590 + (k % 3) * 16, k * 110 + 110, 650)
    p.lineTo(W + 900, 720); p.lineTo(-900, 720); p.close(); c.drawPath(p, fp(far))
    if time == 'dusk': _mist(c, 640, 90)
    ground(c, 700, dict(day='#A9C56E', dusk='#8A8270', night='#2A4038')[time])
    # hut + straw stack in the middle distance
    wallc = dict(day='#C9A27A', dusk='#8E6E72', night='#4A3E50')[time]; roof = dict(day='#C9A04A', dusk='#9A7A5A', night='#4A4236')[time]
    rect(c, 820, 560, 1120, 720, wallc, LW * .8); poly(c, [(790, 575), (1150, 575), (1060, 470), (880, 470)], roof, LW * .8)
    for k in range(1, 10): line(c, 800 + k * 34, 575, 888 + k * 18, 472, 3, shade(roof, .8))
    rect(c, 940, 620, 1000, 720, '#5A3A22', LW * .6)
    if time != 'day': c.drawRect(skia.Rect(930, 610, 1010, 730), fp('#FFD98A', 50, blur=10)); rect(c, 944, 624, 996, 716, '#F2D88C', LW * .4)
    hay = dict(day='#E2C060', dusk='#A8906A', night='#5A5038')[time]; line(c, 1255, 470, 1255, 520, 8, '#6B4428')
    hp = skia.Path(); hp.moveTo(1170, 725); hp.quadTo(1175, 560, 1255, 505); hp.quadTo(1335, 560, 1340, 725); hp.close(); shape(c, hp, hay, LW * .7)
    for k in range(6): c.drawLine(1190 + k * 28, 720, 1220 + k * 14, 560, ink(3, shade(hay, .8)))
    for k in range(3): hanri(c, 860 + k * 56, 676, .42, '#B5652E' if time != 'night' else '#6A4030', rope=False)
    if o.get('jr'): jr_mark(c, 1030, 650, 70, dark=time != 'night')
    sk = bool(o.get('skirt')); pots = o.get('pots', True)
    for i, (x, h, s) in enumerate(((150, 560, 1.0), (470, 470, .85), (1480, 520, .95), (1790, 600, 1.05))):
        date_palm(c, x, 900 - (i % 2) * 30, h, s, time, pot=pots, skirt=sk, seed=i + 3)
    if time == 'dusk': _mist(c, 820, 60)
    ground(c, 880, dict(day='#8FB25A', dusk='#7A7468', night='#22362E')[time])
    road = dict(day='#C9A46A', dusk='#9A8274', night='#3A3640')[time]
    rp = skia.Path(); rp.moveTo(700, 880); rp.lineTo(1220, 880); rp.lineTo(1500, H + 10); rp.lineTo(420, H + 10); rp.close(); shape(c, rp, road, LW * .6)
    fc = dict(day='#B89A62', dusk='#8A7A66', night='#3E3A40')[time]
    for k in range(9): rect(c, 1560 + k * 44, 800, 1572 + k * 44, 900, fc, LW * .4)
    line(c, 1550, 830, 1940, 830, 7, fc); line(c, 1550, 865, 1940, 865, 7, fc)
    for k in range(7): rect(c, 0 + k * 44, 800, 12 + k * 44, 900, fc, LW * .4)
    line(c, -10, 830, 300, 830, 7, fc); line(c, -10, 865, 300, 865, 7, fc)
    banana_tree(c, 360, 900, .8, dict(day='#4FA84A', dusk='#5E7A52', night='#24503E')[time])
    r = random.Random(9); gc = dict(day='#5E9A3E', dusk='#5E6A52', night='#1E3A30')[time]
    for k in range(60):
        gx = r.uniform(-100, W + 100); gy = r.uniform(900, 1080)
        for d in (-12, 0, 12): c.drawLine(gx, gy, gx + d, gy - r.uniform(20, 38), ink(4, gc))
    return dict(floor=1000, ambient=AMBIENT[time], lights=[('pool', 970, 670, 380, .8), ('oval', 960, 1000, 700, 140, .55), ('pool', 1500, 150, 400, .35)],
                bulbs=[(970, 670, 200, '#FFD98A', 40)] if time != 'day' else [], spots=[(560, 1000), (960, 1000), (1400, 1000)])


def set_palmtop(c, o):
    """Close view of one date palm crown at night: big trunk, the scraped V-cut, bamboo pipe, clay pot catching drops.
    o['skirt']=True covers the cut with a bamboo skirt; o['bg_palms'] small palms in the back."""
    time = o.get('time', 'night'); sky(c, time, 1100); _sky_dressing(c, time, 1650)
    leaf = dict(day='#4E9A48', dusk='#5E7A58', night='#2A5444')[time]; trunk = dict(day='#8A6A48', dusk='#6E5A5A', night='#4A3E52')[time]
    blur_begin(c, 3.0)
    for i, x in enumerate((180, 1500, 1820)): date_palm(c, x, 1200, 560 - i * 40, .7, time, pot=True, skirt=bool(o.get('skirt')), seed=i + 11)
    c.restore()
    x0 = 780; p = skia.Path(); p.moveTo(x0 - 120, 1200); p.quadTo(x0 - 110, 700, x0 - 95, 250); p.lineTo(x0 + 95, 250); p.quadTo(x0 + 110, 700, x0 + 120, 1200); p.close()
    shape(c, p, trunk, LW * 1.2)
    c.save(); c.clipPath(p, doAntiAlias=True)
    for k in range(40):
        yy = 1220 - k * 48; c.drawLine(x0 - 140, yy, x0 + 140, yy - 52, ink(5, shade(trunk, .72))); c.drawLine(x0 - 140, yy - 52, x0 + 140, yy, ink(5, shade(trunk, .72)))
    c.restore()
    for ang, ln in ((-175, 520), (-150, 560), (-122, 520), (-95, 470), (-68, 520), (-40, 560), (-12, 540), (12, 480), (170, 440)):
        _frond(c, x0, 250, ang, ln, 1.0, leaf, LW * 1.2)
    circ(c, x0, 262, 44, shade(trunk, .9), LW * .8)
    oval(c, x0 - 80, 380, x0 + 80, 560, '#E8D6A8' if time != 'night' else '#C9B48E', LW)  # scraped cut
    for k in range(5): c.drawLine(x0 - 60 + k * 30, 400, x0 - 50 + k * 30, 540, ink(3, '#B89A6A'))
    line(c, x0, 520, x0 + 150, 610, 26, INK); line(c, x0, 520, x0 + 150, 610, 16, '#D8C27A')  # bamboo pipe
    for k in range(3): c.drawCircle(x0 + 160, 640 + k * 34, 9 - k * 2, fp('#F6EED6', 230))  # drops
    hanri(c, x0 + 170, 700, 1.5, '#B5652E' if time != 'night' else '#8A5236')
    if o.get('skirt'):
        sk = '#C9A46A' if time != 'night' else '#A08A68'; rect(c, x0 - 190, 330, x0 + 330, 900, sk, LW * 1.2, r=24)
        for k in range(1, 26): c.drawLine(x0 - 190 + k * 20, 330, x0 - 190 + k * 20, 900, ink(4, shade(sk, .75)))
        for yy in (450, 640, 820): c.drawLine(x0 - 190, yy, x0 + 330, yy, ink(7, shade(sk, .55)))
    return dict(floor=1060, ambient=AMBIENT[time], lights=[('pool', 1650, 150, 600, .7), ('pool', x0, 600, 700, .6)],
                bulbs=[], spots=[(1300, 1000)])


def set_hospital(c, o):
    """Hospital ward: pale wall, windows, three beds with blankets, IV stand, curtain rail, sign (o['shop'])."""
    time = o.get('time', 'day'); wall = dict(day='#D8E8DE', dusk='#9AA8A8', night='#4A5A6E')[time]
    c.drawRect(skia.Rect(-900, -600, W + 900, 860), fp(wall)); c.drawRect(skia.Rect(-900, 600, W + 900, 860), fp(shade(wall, .9))); line(c, -900, 600, W + 900, 600, LW * .6)
    for k, x in enumerate((140, 1460)):
        rect(c, x, 170, x + 320, 470, '#7A8A96', LW); city_view(c, x + 14, 184, x + 306, 456, time, seed=k + 4); line(c, x + 160, 170, x + 160, 470, LW * .7)
    sign = o.get('shop', 'হাসপাতাল'); rect(c, 700, 90, 1220, 190, '#FFFFFF', LW, r=10)
    rect(c, 730, 112, 790, 172, '#C8242C', 0); rect(c, 750, 112, 770, 172, '#FFFFFF', 0); rect(c, 730, 132, 790, 152, '#FFFFFF', 0)
    label(c, sign, 1000, 168, fit_size(sign, 64, 380), '#1F5E8A', align='center', skew=0)
    line(c, -100, 230, W + 100, 230, 6, '#8A96A6')
    for x0, x1 in ((40, 240), (1700, 1900)):
        p = skia.Path(); p.moveTo(x0, 232)
        for k in range(6): p.quadTo(x0 + k * 34 + 17, 560, x0 + k * 34 + 34, 232)
        rect(c, x0, 232, x1, 820, '#9CC7C2', LW * .6)
        for k in range(1, 6): c.drawLine(x0 + k * 34, 232, x0 + k * 34, 820, ink(3, '#7AA8A2'))
    for bx in (420, 1060):
        rect(c, bx, 640, bx + 440, 760, '#F4F4F0', LW); rect(c, bx + 10, 600, bx + 140, 650, '#FFFFFF', LW * .7, r=20)
        rect(c, bx + 150, 620, bx + 440, 700, '#7FA8D8', LW * .8, r=12); rect(c, bx - 16, 560, bx + 8, 860, '#A0A8B4', LW * .7)
        for lx in (bx + 20, bx + 420): rect(c, lx, 760, lx + 14, 860, '#A0A8B4', LW * .5)
    line(c, 940, 380, 940, 860, 8, '#8A96A6'); rect(c, 900, 380, 980, 480, '#E8F4FF', LW * .6, r=10); line(c, 940, 480, 1000, 640, 3, '#8A96A6')
    if o.get('jr'): jr_framed(c, 1290, 330, 150)
    wall_clock(c, 620, 330, 48)
    ground(c, 860, dict(day='#E2E6E0', dusk='#9A9EA0', night='#3E4660')[time])
    for i in range(-8, 30): c.drawLine(i * 160, 860, i * 160 - 260, H + 300, ink(3, shade(dict(day='#E2E6E0', dusk='#9A9EA0', night='#3E4660')[time], .88)))
    return dict(floor=1010, ambient=dict(day='#E8EEF0', dusk=AMBIENT['dusk'], night='#5A6AA8')[time],
                lights=[('pool', 960, 300, 900, .95), ('oval', 960, 1000, 800, 150, .6)], bulbs=[(960, 60, 260, '#F4FFF8', 70)] if time == 'night' else [],
                spots=[(420, 1010), (960, 1010), (1500, 1010)])


def pig(c, x, y, s=1.0, face=1):
    """A round cartoon pig standing with its feet at y."""
    pk = '#F2A6B4'
    for dx in (-50, -20, 26, 54): rect(c, x + dx * s, y - 40 * s, x + (dx + 16) * s, y, shade(pk, .85), LW * .5)
    oval(c, x - 80 * s, y - 120 * s, x + 80 * s, y - 30 * s, pk, LW * .7)
    hx_ = x + 78 * s * face; circ(c, hx_, y - 92 * s, 40 * s, pk, LW * .7)
    poly(c, [(hx_ - 24 * s, y - 124 * s), (hx_ - 8 * s, y - 150 * s), (hx_ + 2 * s, y - 120 * s)], shade(pk, .85), LW * .5)
    oval(c, hx_ + 18 * s * face - 16 * s, y - 92 * s, hx_ + 18 * s * face + 16 * s, y - 70 * s, shade(pk, .8), LW * .5)
    c.drawCircle(hx_ + 12 * s * face, y - 81 * s, 3.5 * s, fp(INK)); c.drawCircle(hx_ + 24 * s * face, y - 81 * s, 3.5 * s, fp(INK)); c.drawCircle(hx_ - 4 * s * face, y - 102 * s, 5 * s, fp(INK))
    t_ = skia.Path(); tx_ = x - 80 * s * face; t_.moveTo(tx_, y - 90 * s); t_.cubicTo(tx_ - 30 * s * face, y - 110 * s, tx_ - 10 * s * face, y - 130 * s, tx_ - 24 * s * face, y - 120 * s); c.drawPath(t_, ink(LW * .6))


def set_pigfarm(c, o):
    """Pig farm in the tropics (Malaysia 1998): open shed with tin roof, wooden pens full of pigs, palms behind (sign = o['shop'])."""
    time = o.get('time', 'day'); sky(c, time, 700); _sky_dressing(c, time, 1650)
    far = dict(day='#4E8A4A', dusk='#5E6A5A', night='#1E3A34')[time]
    for i, x in enumerate((-40, 260, 1640, 1900)): tree(c, x, 600, 1.1, far)
    banana_tree(c, 1500, 640, .9)
    ground(c, 600, dict(day='#B8A27A', dusk='#7A6A62', night='#33303E')[time])
    roof = dict(day='#9AA4B0', dusk='#6E6A86', night='#3A4060')[time]
    poly(c, [(100, 360), (1420, 360), (1340, 250), (180, 250)], roof, LW)
    for k in range(1, 30): line(c, 120 + k * 44, 360, 184 + k * 40, 252, 3, shade(roof, .8))
    for px in (150, 560, 960, 1360): rect(c, px, 360, px + 26, 760, '#6B5A48', LW * .7)
    c.drawRect(skia.Rect(176, 362, 1360, 600), fp(shade(dict(day='#8A7A62', dusk='#5A4E58', night='#262634')[time], 1.0)))
    r = random.Random(5)
    for k in range(9): pig(c, 230 + k * 128 + r.uniform(-20, 20), 640 + (k % 2) * 34, .62, 1 if k % 3 else -1)
    for k in range(18): rect(c, 120 + k * 76, 600, 136 + k * 76, 760, '#9A7A52', LW * .5)
    line(c, 110, 640, 1440, 640, 12, '#9A7A52'); line(c, 110, 710, 1440, 710, 12, '#9A7A52')
    sign = o.get('shop')
    if sign: rect(c, 1500, 380, 1860, 470, '#F4EFE2', LW, r=8); label(c, sign, 1680, 446, fit_size(sign, 56, 320), '#2F6B4E', align='center', skew=0); line(c, 1680, 470, 1680, 760, LW)
    ground(c, 840, dict(day='#A8946A', dusk='#6A5E5A', night='#2A2836')[time])
    poly(c, [(160, 880), (720, 880), (690, 960), (190, 960)], '#8A6A48', LW); rect(c, 180, 870, 700, 892, '#6B4428', LW * .5)   # feed trough
    for k in range(3): poly(c, [(860 + k * 90, 900), (930 + k * 90, 900), (920 + k * 90, 970), (870 + k * 90, 970)], ['#3B6EA8', '#C8242C', '#E8B04A'][k], LW * .6)
    for k in range(5): oval(c, 1500 + k * 60, 930 - (k % 2) * 30, 1560 + k * 60, 970 - (k % 2) * 30, '#C9A04A', LW * .4)  # sacks
    return dict(floor=1010, ambient=AMBIENT[time], lights=[('pool', 760, 480, 800, .8), ('oval', 960, 1000, 800, 150, .6)], bulbs=[],
                spots=[(560, 1010), (960, 1010), (1400, 1010)])


def set_kitchen(c, o):
    """Village kitchen yard: mud wall, clay stove (chula) with fire and a big pot of sap boiling, firewood, pots on a shelf."""
    time = o.get('time', 'day'); wall = dict(day='#C99A6A', dusk='#8E6E66', night='#4A3A4A')[time]
    c.drawRect(skia.Rect(-900, -600, W + 900, 880), fp(wall))
    r = random.Random(3)
    for k in range(40):
        x_, y_ = r.uniform(0, W), r.uniform(80, 820); c.drawLine(x_, y_, x_ + r.uniform(-40, 40), y_ + r.uniform(10, 40), ink(3, shade(wall, .85), 150))
    rect(c, 1080, 220, 1290, 840, '#6B4428', LW); rect(c, 1100, 240, 1270, 830, '#2B1E18' if time == 'night' else '#4A3424', LW * .5)
    for k in range(5): line(c, 360 + k * 40, 120, 360 + k * 40, 180, 3, INK); oval(c, 346 + k * 40, 176, 374 + k * 40, 236, '#C8242C', LW * .4)
    rect(c, 1380, 160, 1760, 440, '#6B4428', LW); rect(c, 1400, 180, 1740, 420, dict(day='#8FC4E8', dusk='#C88A7A', night='#1E2A5A')[time], LW * .6)
    line(c, 1570, 180, 1570, 420, LW * .6)
    rect(c, 140, 300, 700, 320, '#6B4428', LW * .7)
    for k, v in enumerate(('#B5652E', '#9A5A2A', '#C27A3A', '#8A4A22')): oval(c, 170 + k * 130, 210, 260 + k * 130, 300, v, LW * .6)
    for k in range(8): rect(c, 160, 760 - k * 22, 520, 780 - k * 22, '#8A6A42' if k % 2 else '#7A5A36', LW * .4, r=10)
    ground(c, 840, dict(day='#B89A72', dusk='#7A6662', night='#33303E')[time])
    # chula + pot
    oval(c, 760, 760, 1240, 900, '#A0603A', LW); rect(c, 790, 640, 1210, 840, '#B8724A', LW, r=30)
    oval(c, 900, 720, 1100, 830, '#2B1A14', LW * .6)
    for k, v in enumerate(('#F2B233', '#E8662A', '#FFE27A')):
        fl = skia.Path(); fx = 940 + k * 60; fl.moveTo(fx - 30, 820); fl.quadTo(fx - 10, 740 - k * 10, fx, 700 - k * 14); fl.quadTo(fx + 12, 760, fx + 30, 820); fl.close(); shape(c, fl, v, LW * .4)
    oval(c, 820, 540, 1180, 680, '#3A3A44', LW); oval(c, 850, 545, 1150, 600, '#F2D79A', LW * .6)
    oval(c, 1430, 700, 1590, 880, '#B5652E', LW); rect(c, 1478, 660, 1542, 712, '#9A5A2A', LW * .7, r=8)
    poly(c, [(1640, 880), (1660, 680), (1740, 660), (1820, 690), (1840, 880)], '#C9B48A', LW); c.drawLine(1660, 720, 1820, 720, ink(4, '#8A7A5A'))
    if o.get('jr'): jr_framed(c, 1570, 560, 140)
    return dict(floor=1010, ambient=AMBIENT[time], lights=[('pool', 1000, 700, 600, 1.0), ('pool', 1570, 300, 400, .6)],
                bulbs=[(1000, 760, 260, '#FFB060', 120)], spots=[(500, 1010), (1400, 1010), (1600, 1010)])


SETS.update(palm=set_palm, palmtop=set_palmtop, hospital=set_hospital, pigfarm=set_pigfarm, kitchen=set_kitchen)


# ================================================================ v1.16: Dhaka earthquake sets
# dhaka (packed street, wires, rickshaws; crack/damaged/flyover), lane (narrow alley; blocked, truck), rubble (collapsed building),
# plates (earth cross-section, subduction), platemap (three plates seen from above), soil (filled land; stage pond/built/liquefy),
# classroom, bedroom, stairs (stairwell + lift), field (open ground), flat (city kitchen with gas stove).
TIMECOL = lambda time, d, k, n: dict(day=d, dusk=k, night=n)[time]


def rickshaw(c, x, y, s=1.0, hood='#C8242C', face=1):
    """Cycle rickshaw side view, wheels on y, facing right (face=1) or left."""
    c.save(); c.translate(x, y); c.scale(s * face, s)
    for wx, r in ((-120, 62), (150, 46)):
        circ(c, wx, -r, r, '#2B2D3C', LW); circ(c, wx, -r, r - 12, '#8A8A92', LW * .4)
        for k in range(6): a = k * math.pi / 3; c.drawLine(wx, -r, wx + (r - 12) * math.cos(a), -r + (r - 12) * math.sin(a), ink(2.5, '#D8D8DE'))
    line(c, -120, -62, 150, -46, LW * 1.4, INK); line(c, -120, -62, 150, -46, LW * .6, '#3A6EA8')
    line(c, 150, -46, 120, -190, LW * 1.2, INK); line(c, 90, -190, 150, -190, LW * 1.2, INK)
    rect(c, 70, -150, 130, -132, '#2B2D3C', LW * .6, r=6)
    rect(c, -200, -170, -40, -96, '#2F8A5A', LW, r=10); rect(c, -190, -150, -50, -110, '#F2C14E', LW * .5, r=6)
    for k in range(3): c.drawCircle(-160 + k * 40, -130, 8, fp('#C8242C'))
    hp_ = skia.Path(); hp_.moveTo(-210, -170); hp_.cubicTo(-220, -330, -60, -330, -40, -170); hp_.close(); shape(c, hp_, hood, LW)
    for k in range(1, 4): c.drawArc(skia.Rect(-210 + k * 10, -320 + k * 22, -40 - k * 10, -20), 200, 140, False, ink(3, shade(hood, .7)))
    c.restore()


def wires(c, y0, y1, seed=3, n=7, x0=-200, x1=W + 200):
    r = random.Random(seed)
    for k in range(n):
        p = skia.Path(); a = r.uniform(y0, y1); b = r.uniform(y0, y1); p.moveTo(x0, a); p.quadTo((x0 + x1) / 2, max(a, b) + r.uniform(30, 90), x1, b)
        c.drawPath(p, ink(3.2 if k % 3 else 4.5, '#1A1820'))


def elec_pole(c, x, base, top):
    line(c, x, base, x, top, 20, INK); line(c, x, base, x, top, 11, '#8A8478'); line(c, x - 90, top + 40, x + 90, top + 40, 12, INK)
    rect(c, x + 14, top + 110, x + 86, top + 220, '#5A6070', LW * .7, r=8)
    for k in range(5): c.drawCircle(x - 80 + k * 40, top + 34, 6, fp('#D8D2C0'))


def bd_building(c, x, w, h, base, time, seed, body=None, sign=None, sign_col='#2F5A8A', crack=False, lean=0.0, lit=.45):
    """Dhaka residential/commercial block: stacked floors with balconies, grills, laundry, a shop sign at the ground floor."""
    r = random.Random(seed); floors = max(3, int(h // 110)); top = base - h
    pal_day = ['#E6D3B0', '#D9B99A', '#C9D3D8', '#E8C9A8', '#D8C7DA', '#CFE0C8']
    body = body or (pal_day[seed % 6] if time == 'day' else TIMECOL(time, '', '#8A7080', '#2E3866') if time != 'day' else '')
    c.save()
    if lean: c.translate(x + w / 2, base); c.rotate(lean); c.translate(-(x + w / 2), -base)
    rect(c, x, top, x + w, base, body, LW)
    rect(c, x - 10, top - 18, x + w + 10, top + 4, shade(body, .8), LW * .8)
    fh = (h - 90) / floors
    for j in range(floors):
        fy = top + 20 + j * fh
        if j < floors - 1 or True:
            cols = max(2, int(w // 110))
            for i in range(cols):
                wx = x + 18 + i * (w - 36) / cols; ww = (w - 36) / cols - 22; on = time != 'day' and r.random() < lit
                rect(c, wx, fy + 12, wx + ww, fy + fh - 30, '#F2D88C' if on else TIMECOL(time, '#7FA8C4', '#5A5078', '#1A2048'), LW * .5)
                for g in range(1, 4): c.drawLine(wx + g * ww / 4, fy + 12, wx + g * ww / 4, fy + fh - 30, ink(2.2, '#3A3A44'))
                if on: c.drawRect(skia.Rect(wx - 6, fy + 6, wx + ww + 6, fy + fh - 24), fp('#FFD98A', 30, blur=6))
        rect(c, x - 6, fy + fh - 30, x + w + 6, fy + fh - 18, shade(body, .78), LW * .5)
        if r.random() < .45:  # laundry on the balcony rail
            for k in range(r.randint(2, 4)):
                lx = x + 20 + r.uniform(0, w - 70); rect(c, lx, fy + fh - 60, lx + 30, fy + fh - 30, r.choice(['#C8242C', '#3B6EA8', '#F2C14E', '#2F8A5A', '#F4EFE2']), LW * .4)
    if sign:
        sw = min(w - 10, text_w(sign, 46) + 50); rect(c, x + w / 2 - sw / 2, base - 120, x + w / 2 + sw / 2, base - 60, sign_col, LW * .8, r=6)
        label(c, sign, x + w / 2, base - 74, fit_size(sign, 46, sw - 30), '#FFF6DC', align='center', skew=0)
        rect(c, x + 20, base - 56, x + w - 20, base, '#3A2A24' if time != 'day' else '#6A5040', LW * .6)
        if time != 'day': c.drawRect(skia.Rect(x + 24, base - 52, x + w - 24, base - 4), fp('#FFD98A', 120))
    if crack:
        p = skia.Path(); cx = x + w * r.uniform(.3, .7); p.moveTo(cx, top + 30)
        yy = top + 30
        while yy < base - 80: yy += r.uniform(40, 70); cx += r.uniform(-30, 30); p.lineTo(cx, yy)
        c.drawPath(p, ink(5, '#14121A'))
    c.restore()


def set_dhaka(c, o):
    """Packed Dhaka street: 4-9 storey blocks, shop signs, tangled wires, a pole, rickshaws. o: crack, damaged, flyover, rickshaws(n), signs."""
    time = o.get('time', 'day'); sky(c, time, 520); _sky_dressing(c, time, 1650)
    blur_begin(c, 2.0); far_city(c, 520, time, o.get('seed', 12)); c.restore()
    signs = o.get('signs', ['ফার্মেসি', 'চা স্টল', 'হোটেল', 'মুদি দোকান', 'টেইলার্স'])
    xs = [(-160, 330, 720), (180, 260, 560), (450, 300, 820), (760, 250, 620), (1020, 320, 760), (1350, 270, 540), (1620, 330, 700), (1950, 300, 600)]
    dmg = o.get('damaged')
    for k, (x, w, h) in enumerate(xs):
        lean = (-5.5 if k == 4 else 0) if dmg else 0
        bd_building(c, x, w, h, 840, time, k + o.get('seed', 12), sign=signs[k % len(signs)] if 0 < k < 7 else None,
                    sign_col=['#2F5A8A', '#C8242C', '#2F6B4E', '#8A3B8A', '#B5652E'][k % 5], crack=o.get('crack') or dmg, lean=lean)
    elec_pole(c, 640, 860, 250); elec_pole(c, 1500, 860, 270)
    wires(c, 260, 420, 5, 9)
    if o.get('flyover'):
        rect(c, -900, 300, W + 900, 380, '#B8B4AC', LW); rect(c, -900, 380, W + 900, 410, '#8E8A84', LW * .8)
        for px in (200, 960, 1720): rect(c, px - 50, 410, px + 50, 860, '#A8A49C', LW)
    road = TIMECOL(time, '#8C8A90', '#5A5068', '#2A2E4A'); pav = TIMECOL(time, '#B8B2A8', '#7A6A78', '#3E4466')
    c.drawRect(skia.Rect(-900, 840, W + 900, 900), fp(pav)); line(c, -900, 840, W + 900, 840, LW); ground(c, 900, road)
    for k in range(-4, 24): c.drawRect(skia.Rect(k * 160, 990, k * 160 + 80, 1000), fp('#F2EEE8', 110))
    if dmg:
        for (rx, ry, rw) in ((980, 900, 260), (1180, 930, 180), (760, 930, 140)):
            poly(c, [(rx, ry + 40), (rx + rw * .2, ry), (rx + rw * .6, ry + 10), (rx + rw, ry + 40)], '#9A928A', LW * .7)
        for k in range(10): c.drawLine(820 + k * 50, 860, 860 + k * 48, 820 - (k % 3) * 20, ink(4, '#6A5A50'))
    n = o.get('rickshaws', 2)
    for k in range(n): rickshaw(c, [380, 1300, 860][k % 3], 1000 + (k % 2) * 30, .9, ['#C8242C', '#2F6B9A', '#E8B04A'][k % 3], 1 if k % 2 == 0 else -1)
    if o.get('jr'): jr_mark(c, 1170, 640, 150, dark=time == 'day')
    return dict(floor=1010, ambient=dict(night='#5A69B6', dusk=AMBIENT['dusk'], day=AMBIENT['day'])[time],
                lights=[('pool', 960, 760, 900, .8), ('oval', 960, 1000, 800, 140, .6)], bulbs=[(640, 300, 120, '#FFF0B4', 60)] if time == 'night' else [],
                spots=[(560, 1010), (960, 1010), (1400, 1010)])


def set_lane(c, o):
    """Narrow lane between tall buildings, one-point perspective. o: blocked (leaning block + rubble), truck (fire truck stuck at the mouth)."""
    time = o.get('time', 'day'); vx, vy = 960, 470
    sky(c, time, 600); _sky_dressing(c, time, 1000)
    wallL = TIMECOL(time, '#D8C2A0', '#8E7080', '#343C6A'); wallR = TIMECOL(time, '#C7B49A', '#7E6478', '#2C3460')
    # far end: the main road and (option) a fire truck
    rect(c, 860, 300, 1060, 640, TIMECOL(time, '#CFE0EA', '#C88A7A', '#1E2A5A'), 0)
    if o.get('truck'):
        rect(c, 880, 540, 1050, 630, '#D8262C', LW * .6, r=8); rect(c, 900, 552, 950, 590, '#BFE3F2', LW * .4); rect(c, 960, 520, 1040, 540, '#C8C8CC', LW * .4)
        for wx in (910, 1020): circ(c, wx, 630, 14, '#2B2D3C', LW * .4)
        c.drawCircle(915, 532, 10, fp('#4FA8FF')); c.drawCircle(915, 532, 26, fp('#4FA8FF', 70)); c.drawCircle(1035, 512, 10, fp('#FF4040')); c.drawCircle(1035, 512, 26, fp('#FF4040', 70))
    floor = TIMECOL(time, '#9A948C', '#5E5470', '#262A46')
    poly(c, [(-500, H + 300), (W + 500, H + 300), (1060, 640), (860, 640)], floor, 0)
    for k in range(1, 9):  # paving lines
        yk = 640 + (H + 300 - 640) * (k / 9) ** 2; a = 860 - (860 + 300) * (k / 9) ** 2; b = 1060 + (W + 300 - 1060) * (k / 9) ** 2
        c.drawLine(a, yk, b, yk, ink(3, shade(floor, .85)))
    c.drawLine(960, 640, 960, H + 300, ink(5, shade(floor, .8)))
    for side, wall in ((-1, wallL), (1, wallR)):
        xn = 860 if side < 0 else 1060; xf = -500 if side < 0 else W + 500
        poly(c, [(xn, -200), (xn, 640), (xf, H + 300), (xf, -900)], wall, LW)
        ks = [1.15, 1.42, 1.78, 2.25, 2.9, 3.8, 5.0, 6.6]
        for i in range(len(ks) - 1):
            k0, k1 = ks[i], ks[i] + (ks[i + 1] - ks[i]) * .62
            xa, xb = vx + (xn - vx) * k0, vx + (xn - vx) * k1
            for j, yf in enumerate(range(-160, 520, 78)):
                win = TIMECOL(time, '#7FA8C4', '#5A5078', '#F2D88C' if (i + j) % 4 == 0 else '#1A2048')
                y0a, y1a = vy + (yf - vy) * k0, vy + (yf + 46 - vy) * k0; y0b, y1b = vy + (yf - vy) * k1, vy + (yf + 46 - vy) * k1
                poly(c, [(xa, y0a), (xb, y0b), (xb, y1b), (xa, y1a)], win, LW * .4)
                if j % 2 == 0: c.drawLine(xa, y1a + 6 * k0, xb, y1b + 6 * k1, ink(2 + k0, shade(wall, .7)))
            ya, yb = vy + (560 - vy) * k0, vy + (560 - vy) * k1; yc, yd = vy + (638 - vy) * k0, vy + (638 - vy) * k1
            poly(c, [(xa, ya), (xb, yb), (xb, yd), (xa, yc)], ['#7A7E88', '#8E5C36', '#5A6A7A'][i % 3], LW * .5)
    wires(c, -40, 260, 9, 10, 300, 1620)
    for k in range(4):  # signs sticking out
        sx = [700, 1220, 560, 1360][k]; sy = [330, 300, 200, 160][k]; t_ = ['দর্জি', 'ফার্মেসি', 'কোচিং', 'হোটেল'][k]
        rect(c, sx - 70, sy, sx + 70, sy + 56, ['#C8242C', '#2F6B4E', '#2F5A8A', '#B5652E'][k], LW * .6, r=6); label(c, t_, sx, sy + 42, fit_size(t_, 34, 120), '#FFF6DC', align='center', skew=0)
    if o.get('blocked'):
        c.save(); c.translate(600, 700); c.rotate(14); rect(c, -260, -900, 120, 200, shade(wallL, 1.05), LW)
        for j in range(8):
            for i in range(3): rect(c, -230 + i * 110, -860 + j * 120, -160 + i * 110, -790 + j * 120, TIMECOL(time, '#7FA8C4', '#5A5078', '#1A2048'), LW * .5)
        c.restore()
        for k in range(14):
            rx = 620 + (k * 97) % 700; ry = 760 + (k * 53) % 160; rw = 80 + (k * 31) % 120
            poly(c, [(rx, ry + 60), (rx + rw * .3, ry), (rx + rw * .8, ry + 14), (rx + rw, ry + 60)], ['#9A928A', '#B0A89C', '#86807A'][k % 3], LW * .6)
        for k in range(6): c.drawLine(700 + k * 90, 820, 680 + k * 95, 740, ink(4, '#5A4A40'))
    if o.get('jr'): jr_mark(c, 320, 520, 150, dark=time == 'day')
    return dict(floor=1020, ambient=dict(night='#5A69B6', dusk=AMBIENT['dusk'], day='#E6E2DA')[time],
                lights=[('pool', 960, 450, 520, .9), ('oval', 960, 1000, 600, 140, .6)], bulbs=[], spots=[(700, 1020), (960, 1020), (1220, 1020)])


def set_rubble(c, o):
    """A collapsed multi-storey building: pancaked slabs, broken columns, rebar, dust; standing neighbour; sign (o['shop'])."""
    time = o.get('time', 'day'); sky(c, time, 700); _sky_dressing(c, time, 1700)
    blur_begin(c, 2.0); far_city(c, 600, time, 21); c.restore()
    bd_building(c, 1380, 420, 640, 840, time, 4, crack=True)
    bd_building(c, -120, 300, 520, 840, time, 2)
    slab = TIMECOL(time, '#B8B0A4', '#8A7E88', '#4A4E6A'); dk = shade(slab, .78)
    for k in range(7):  # pancaked floors
        y = 820 - k * 62; x0 = 260 + k * 38 + (k % 2) * 30; x1 = 1360 - k * 52 - (k % 3) * 40; tilt = (k % 3 - 1) * 26
        poly(c, [(x0, y + tilt), (x1, y - tilt), (x1 + 10, y - tilt + 34), (x0 - 8, y + tilt + 34)], slab if k % 2 else dk, LW * .8)
    for (px, h_, a) in ((420, 200, -12), (760, 160, 8), (1120, 230, 18), (980, 120, -25)):
        c.save(); c.translate(px, 470); c.rotate(a); rect(c, -18, -h_, 18, 0, '#A8A096', LW * .7)
        for k in range(3): c.drawLine(-10 + k * 10, -h_, -14 + k * 12, -h_ - 50, ink(4, '#6A3A2A'))
        c.restore()
    sign = o.get('shop')
    if sign:
        c.save(); c.translate(700, 330); c.rotate(-11); rect(c, -230, -50, 230, 50, '#2F5A8A', LW, r=8); label(c, sign, 0, 22, fit_size(sign, 58, 400), CREAM, align='center', skew=0); c.restore()
    ground(c, 840, TIMECOL(time, '#A8A29A', '#6A5E78', '#30365A'))
    for k in range(18):
        rx = 160 + (k * 113) % 1500; ry = 860 + (k * 41) % 90; rw = 60 + (k * 37) % 120
        poly(c, [(rx, ry + 50), (rx + rw * .3, ry), (rx + rw * .7, ry + 12), (rx + rw, ry + 50)], [slab, dk, '#9A928A'][k % 3], LW * .5)
    for k in range(7):  # dust
        c.drawCircle(300 + k * 190, 500 + (k % 3) * 60, 140 + (k % 2) * 60, fp(TIMECOL(time, '#E8E0D0', '#C8A8A8', '#6A6A8A'), 60))
    if o.get('ambulance', True):
        rect(c, 1500, 860, 1860, 1000, '#F4F4F0', LW, r=14); rect(c, 1520, 880, 1600, 940, '#BFE3F2', LW * .5); rect(c, 1690, 900, 1740, 960, '#C8242C', 0); rect(c, 1700, 890, 1730, 970, '#C8242C', 0)
        for wx in (1560, 1800): circ(c, wx, 1000, 30, '#2B2D3C', LW * .7)
        c.drawCircle(1620, 850, 14, fp('#4FA8FF')); c.drawCircle(1620, 850, 40, fp('#4FA8FF', 60))
    return dict(floor=1010, ambient=AMBIENT[time], lights=[('pool', 800, 600, 900, .8)], bulbs=[(1620, 850, 160, '#4FA8FF', 60)] if time != 'day' else [],
                spots=[(500, 1010), (960, 1010), (1300, 1010)])


def set_plates(c, o):
    """Earth cross-section: Indian plate (left) slides under the Burma plate (right); a little city on top.
    o: locked (red hatched locked zone), spring (zigzag spring on the fault), arrows (default True), names (default True)."""
    c.drawRect(skia.Rect(-900, -700, W + 900, 300), sp(linear(0, -100, 0, 300, [hx('#5FB2EE'), hx('#CDEBFA')])))
    blur_begin(c, 1.2); c.save(); c.translate(0, 300); c.scale(1, .6); far_city(c, 0, 'day', 7); c.restore(); c.restore()
    for k, (x, w, h) in enumerate(((700, 60, 110), (770, 50, 160), (830, 70, 90), (910, 46, 140), (966, 60, 120), (1036, 40, 170))):
        rect(c, x, 300 - h, x + w, 300, ['#E6D3B0', '#C9D3D8', '#D9B99A'][k % 3], LW * .6)
        for j in range(int(h // 30)): c.drawLine(x + 10, 300 - h + 16 + j * 30, x + w - 10, 300 - h + 16 + j * 30, ink(3, '#7FA8C4'))
    c.drawRect(skia.Rect(-900, 300, W + 900, H + 700), fp('#E07A3A'))  # mantle
    for k in range(9): c.drawCircle(-100 + k * 260, 1000 + (k % 2) * 60, 120, fp('#F2A24A', 90))
    ind = skia.Path(); ind.moveTo(-900, 300); ind.lineTo(1080, 300); ind.cubicTo(1300, 330, 1600, 560, W + 900, 1100); ind.lineTo(W + 900, 1300); ind.cubicTo(1600, 800, 1300, 620, 1000, 600); ind.lineTo(-900, 600); ind.close()
    shape(c, ind, '#C98A5A', LW)
    bur = skia.Path(); bur.moveTo(1080, 300); bur.lineTo(W + 900, 300); bur.lineTo(W + 900, 1100); bur.cubicTo(1600, 560, 1300, 330, 1080, 300); bur.close(); shape(c, bur, '#8A6AA8', LW)
    for k in range(5): c.drawLine(-900, 360 + k * 50, 900, 360 + k * 50, ink(3, '#B07A4A', 160))
    for k in range(4): c.drawLine(1500, 360 + k * 70, W + 900, 360 + k * 70, ink(3, '#7A5A98', 160))
    c.drawRect(skia.Rect(-900, 292, W + 900, 306), fp('#6AA84A')); line(c, -900, 300, W + 900, 300, LW)
    if o.get('locked'):
        lk = skia.Path(); lk.moveTo(1080, 300); lk.cubicTo(1250, 320, 1420, 420, 1560, 560); lk.lineTo(1500, 600); lk.cubicTo(1360, 470, 1220, 370, 1040, 340); lk.close()
        c.drawPath(lk, fp('#FF2A2A', 120)); c.save(); c.clipPath(lk, doAntiAlias=True)
        for k in range(-20, 40): c.drawLine(900 + k * 24, 300, 1100 + k * 24, 700, ink(5, '#C8242C'))
        c.restore(); c.drawPath(lk, ink(LW * .8, '#C8242C'))
    if o.get('spring'):
        p = skia.Path(); x0, y0 = 1120, 330
        for k in range(14): p.lineTo(x0 + k * 30, y0 + k * 18 + (26 if k % 2 else -26)) if k else p.moveTo(x0, y0)
        c.drawPath(p, ink(12, INK)); c.drawPath(p, ink(6, '#F2C14E'))
    if o.get('arrows', True):
        for (ax, ay, dx, col) in ((300, 450, 220, '#FFF6DC'), (1750, 420, -160, '#FFF6DC')):
            line(c, ax, ay, ax + dx, ay, 22, INK); line(c, ax, ay, ax + dx, ay, 12, col)
            sg = 1 if dx > 0 else -1; poly(c, [(ax + dx, ay - 34), (ax + dx + 50 * sg, ay), (ax + dx, ay + 34)], col, LW * .8)
    if o.get('names', True):
        label(c, 'ভারতীয় প্লেট', 420, 560, 64, '#FFF6DC', align='center', stroke=8, skew=0)
        label(c, 'বার্মা প্লেট', 1640, 300 + 260, 60, '#FFF6DC', align='center', stroke=8, skew=0)
        label(c, 'ঢাকা', 880, 140, 54, '#FFF6DC', align='center', stroke=8, skew=0)
    return dict(floor=None, ambient=None, lights=[], bulbs=[])


def set_platemap(c, o):
    """Three plates seen from above, meeting near Bangladesh (stylised, not a real map). o: arrows."""
    c.drawRect(skia.Rect(-900, -700, W + 900, H + 700), fp('#0E1840'))
    eur = skia.Path(); eur.moveTo(-900, -700); eur.lineTo(W + 900, -700); eur.lineTo(W + 900, 260); eur.cubicTo(1500, 330, 1250, 360, 1080, 400); eur.cubicTo(800, 440, 400, 380, -900, 330); eur.close()
    shape(c, eur, '#3E7A6A', LW)
    bur = skia.Path(); bur.moveTo(1080, 400); bur.cubicTo(1250, 360, 1500, 330, W + 900, 260); bur.lineTo(W + 900, H + 700); bur.lineTo(1300, H + 700); bur.cubicTo(1260, 900, 1160, 640, 1080, 400); bur.close()
    shape(c, bur, '#7A5AA0', LW)
    ind = skia.Path(); ind.moveTo(-900, 330); ind.cubicTo(400, 380, 800, 440, 1080, 400); ind.cubicTo(1160, 640, 1260, 900, 1300, H + 700); ind.lineTo(-900, H + 700); ind.close()
    shape(c, ind, '#C98A5A', LW)
    for pth, col in ((eur, '#4E8A7A'), (bur, '#8A6AB0'), (ind, '#D99A6A')):
        c.save(); c.clipPath(pth, doAntiAlias=True)
        for i in range(-8, 30): c.drawLine(i * 120, -700, i * 120 - 300, H + 700, ink(3, col))
        c.restore()
    for (sx, sy, nm) in ((520, 700, 'ভারতীয় প্লেট'), (760, 150, 'ইউরেশীয় প্লেট'), (1560, 700, 'বার্মা প্লেট')):
        label(c, nm, sx, sy, 72, '#FFF6DC', align='center', stroke=9, skew=0)
    # Bangladesh marker near the junction
    c.drawCircle(1010, 470, 70, fp('#FFE27A', 60)); circ(c, 1010, 470, 22, '#C8242C', LW * .8)
    label(c, 'বাংলাদেশ', 1010, 590, 54, '#FFE27A', align='center', stroke=8, skew=0)
    if o.get('arrows', True):
        for (ax, ay, dx, dy) in ((560, 900, 170, -150), (1700, 900, -140, -40)):
            line(c, ax, ay, ax + dx, ay + dy, 22, INK); line(c, ax, ay, ax + dx, ay + dy, 12, '#FFF6DC')
            ang = math.atan2(dy, dx); tx, ty = ax + dx, ay + dy
            poly(c, [(tx + 44 * math.cos(ang), ty + 44 * math.sin(ang)), (tx + 30 * math.cos(ang + 2.1), ty + 30 * math.sin(ang + 2.1)), (tx + 30 * math.cos(ang - 2.1), ty + 30 * math.sin(ang - 2.1))], '#FFF6DC', LW * .8)
    return dict(floor=None, ambient=None, lights=[], bulbs=[])


def set_soil(c, o):
    """Ground cut open under a Dhaka building. stage: pond (a low pond being filled with sand), built (block on filled land), liquefy (block tilts and sinks)."""
    stage = o.get('stage', 'built'); time = o.get('time', 'day')
    sky(c, time, 520); _sky_dressing(c, time, 1700)
    blur_begin(c, 2.0); far_city(c, 520, time, 9); c.restore()
    c.drawRect(skia.Rect(-900, 520, W + 900, H + 700), fp('#8A6A4A'))  # firm clay
    for k in range(12): c.drawLine(-900, 900 + k * 30, W + 900, 900 + k * 30, ink(2, '#7A5A3A'))
    fill = skia.Path(); fill.moveTo(300, 520)
    if stage == 'liquefy':
        for k in range(14): fill.lineTo(300 + k * 100, 520 + 14 * math.sin(k * 1.3))
    fill.lineTo(1700, 520); fill.cubicTo(1650, 760, 1500, 880, 1000, 900); fill.cubicTo(500, 880, 350, 760, 300, 520); fill.close()
    if stage == 'pond':
        shape(c, fill, '#4F8FB8', LW); c.drawRect(skia.Rect(320, 520, 1680, 540), fp('#7FB8DA'))
        for k in range(8): c.drawLine(420 + k * 150, 600 + (k % 3) * 60, 480 + k * 150, 600 + (k % 3) * 60, ink(4, '#BFE3F2'))
        sand = skia.Path(); sand.moveTo(300, 520); sand.lineTo(820, 520); sand.cubicTo(760, 640, 560, 760, 420, 760); sand.close(); shape(c, sand, '#E8C878', LW * .7)
        rect(c, 120, 360, 420, 470, '#E8B04A', LW, r=10); poly(c, [(150, 360), (360, 360), (420, 280), (120, 300)], '#D89A2A', LW)
        for wx in (170, 370): circ(c, wx, 480, 36, '#2B2D3C', LW)
        c.drawPath(skia.Path.Polygon([(400, 360), (560, 520), (480, 520)], True), fp('#E8C878'))
    else:
        shape(c, fill, '#E8C878', LW)
        c.save(); c.clipPath(fill, doAntiAlias=True)
        r = random.Random(4)
        for k in range(500): c.drawCircle(r.uniform(300, 1700), r.uniform(520, 900), r.uniform(2, 5), fp('#B89A58', 200))
        if stage == 'liquefy':
            c.drawRect(skia.Rect(300, 700, 1700, 920), fp('#5FA8D8', 120))
            for k in range(26): circ(c, r.uniform(360, 1640), r.uniform(720, 880), r.uniform(8, 18), '#BFE3F2', LW * .3)
        c.restore()
        label(c, 'ভরাট করা বালু', 1000, 860, 52, '#5A4020', align='center', skew=0) if not o.get('quiet') else None
    if stage != 'pond':
        lean, sink = (7.5, 70) if stage == 'liquefy' else (0, 0)
        bd_building(c, 820, 360, 400, 520 + sink, time, 3, lean=lean)
        for (x, w, h, sd) in ((-160, 380, 420, 6), (1780, 300, 460, 8)): bd_building(c, x, w, h, 520, time, sd)
        if stage == 'liquefy':
            for k in range(8):
                dx = 800 + k * 50; p = skia.Path(); p.moveTo(dx, 520); p.lineTo(dx + 14, 560); p.lineTo(dx - 6, 600); c.drawPath(p, ink(5, '#3A2A1A'))
    ground_line = skia.Path(); ground_line.moveTo(-900, 520); ground_line.lineTo(W + 900, 520); c.drawPath(ground_line, ink(LW * .6))
    return dict(floor=None, ambient=None, lights=[], bulbs=[])


def set_classroom(c, o):
    """School classroom: chalkboard (o['board'] text), windows, rows of wooden desks seen from the side-front."""
    time = o.get('time', 'day'); wall = TIMECOL(time, '#E8E0C8', '#A89088', '#4A4E6A')
    c.drawRect(skia.Rect(-900, -600, W + 900, 840), fp(wall)); c.drawRect(skia.Rect(-900, 640, W + 900, 840), fp(shade(wall, .9)))
    rect(c, 520, 120, 1400, 520, '#7A5236', LW); rect(c, 545, 145, 1375, 495, '#2F5A46', LW * .6)
    bt = o.get('board')
    if bt: label(c, bt, 960, 350, fit_size(bt, 80, 760), '#F4F4F0', align='center', skew=0)
    for x in (100, 1560):
        rect(c, x, 160, x + 280, 500, '#7A8A96', LW); city_view(c, x + 14, 174, x + 266, 486, time, seed=x % 7); line(c, x + 140, 160, x + 140, 500, LW * .7)
    wall_clock(c, 1480, 110, 46)
    ground(c, 840, TIMECOL(time, '#C8A878', '#8A7468', '#3A3A50'))
    for i in range(-8, 30): c.drawLine(i * 160, 840, i * 160 - 260, H + 300, ink(3, '#A88A60'))
    if o.get('desks', True):
        for k, dx in enumerate((300, 960, 1620)):
            rect(c, dx - 200, 860, dx + 200, 890, '#A8743A', LW); rect(c, dx - 180, 890, dx - 160, 1010, '#7A5236', LW * .6); rect(c, dx + 160, 890, dx + 180, 1010, '#7A5236', LW * .6)
    return dict(floor=1010, ambient=AMBIENT[time], lights=[('pool', 960, 400, 1000, .95)], bulbs=[], spots=[(500, 1010), (960, 1010), (1400, 1010)])


def set_bedroom(c, o):
    """Bedroom: bed with pillow on the right, wardrobe (almirah), window, ceiling fan, wall shelf."""
    time = o.get('time', 'night'); wall = TIMECOL(time, '#DCE8E0', '#A89098', '#3E4870')
    c.drawRect(skia.Rect(-900, -600, W + 900, 840), fp(wall))
    for i in range(-14, 48): c.drawLine(i * 80, -600, i * 80, 840, ink(3, shade(wall, .95)))
    win = window(c, 620, 140, 1040, 520, time, frame='#E8E0D0', seed=11, curtains='#7A4A8A')
    rect(c, 80, 150, 430, 840, '#8A5A36', LW); line(c, 255, 160, 255, 830, LW * .7); circ(c, 235, 520, 8, '#D0A548', LW * .4); circ(c, 275, 520, 8, '#D0A548', LW * .4)
    rect(c, 1150, 200, 1450, 230, '#8A5A36', LW * .7)
    for k in range(5): rect(c, 1170 + k * 52, 120, 1205 + k * 52, 200, ['#C8242C', '#2F6B9A', '#D0A548', '#3E9A56', '#E8E0D0'][k], LW * .4)
    line(c, 1240, -100, 1240, 20, 8, INK); circ(c, 1240, 30, 22, '#D8D8D8', LW * .6)
    for a in (0, 120, 240): c.save(); c.translate(1240, 30); c.rotate(a + 15); rect(c, 0, -10, 150, 10, '#E8E8E8', LW * .5, r=8); c.restore()
    ground(c, 840, TIMECOL(time, '#B89A72', '#7A6662', '#3A3448'))
    rect(c, 1060, 640, 1860, 860, '#8A5A36', LW); rect(c, 1060, 560, 1100, 960, '#6A4428', LW); rect(c, 1820, 600, 1860, 960, '#6A4428', LW)
    rect(c, 1080, 620, 1840, 720, '#E8E0F0', LW * .8, r=16); rect(c, 1100, 590, 1300, 650, '#FFFFFF', LW * .7, r=24)
    rect(c, 1320, 620, 1840, 720, '#7AA8D8', LW * .7, r=16)
    if o.get('jr'): jr_framed(c, 1560, 330, 160)
    return dict(floor=1010, ambient=AMBIENT[time], lights=[('pool', 830, 330, 520, .9), ('oval', 1400, 700, 600, 200, .6), ('path', win, .8, 10)],
                bulbs=[], spots=[(560, 1010), (900, 1010), (1300, 1010)])


def set_stairs(c, o):
    """Apartment stairwell: lift doors with a sign on the left, a flight of stairs rising to the right."""
    time = o.get('time', 'day'); wall = TIMECOL(time, '#E2DCCC', '#A0909A', '#46506E')
    c.drawRect(skia.Rect(-900, -600, W + 900, H + 600), fp(wall))
    rect(c, 140, 260, 620, 860, '#9AA0AA', LW); rect(c, 170, 300, 590, 860, '#B8BEC8', LW * .6); line(c, 380, 300, 380, 860, LW * .8)
    rect(c, 250, 170, 510, 240, '#2F5A8A', LW, r=8); label(c, 'লিফট', 380, 225, 50, CREAM, align='center', skew=0)
    rect(c, 650, 520, 700, 600, '#D8D8DE', LW * .6, r=6); circ(c, 675, 545, 9, '#F2C14E', LW * .3); circ(c, 675, 578, 9, '#F2C14E', LW * .3)
    stair = '#B8AC98'; n = 9
    for k in range(n):
        x0 = 820 + k * 120; y0 = 1010 - k * 70
        rect(c, x0, y0 - 70, W + 900, y0, stair if k % 2 else shade(stair, .92), LW * .7)
    line(c, 820, 830, 1900, 200, 12, INK); line(c, 820, 830, 1900, 200, 6, '#8A5A36')
    for k in range(9): line(c, 840 + k * 120, 820 - k * 70, 840 + k * 120, 960 - k * 70, 6, INK)
    ground(c, 1010, TIMECOL(time, '#C8C0B0', '#8A7E80', '#3A3E58'))
    c.drawRect(skia.Rect(700, 40, 900, 140), fp('#3FAA5A')); label(c, 'সিঁড়ি', 800, 112, 52, '#FFFFFF', align='center', skew=0)
    return dict(floor=1010, ambient=AMBIENT[time], lights=[('pool', 960, 200, 900, .9)], bulbs=[(960, 60, 200, '#F4FFF8', 50)], spots=[(450, 1010), (760, 1010)])


def set_field(c, o):
    """Open ground (a city park / school field) far from buildings: grass, a few trees, the city far away."""
    time = o.get('time', 'day'); sky(c, time, 640); _sky_dressing(c, time, 1500)
    blur_begin(c, 2.0); far_city(c, 600, time, 15); c.restore()
    ground(c, 600, TIMECOL(time, '#8CC266', '#7A7A6A', '#2A4A3A'))
    for k in range(-4, 30): c.drawLine(k * 90, 640 + (k % 4) * 40, k * 90 + 20, 620 + (k % 4) * 40, ink(3, TIMECOL(time, '#6FA84A', '#5A6A5A', '#1E3A2E')))
    tree(c, 120, 700, 1.1, TIMECOL(time, '#3E9A56', '#5A6A5A', '#1E4A3A')); tree(c, 1820, 690, 1.0, TIMECOL(time, '#4FA84A', '#5A6A5A', '#1E4A3A'))
    for k in range(2): rect(c, 300 + k * 1260, 560, 320 + k * 1260, 700, '#E8E8E8', LW * .6)
    line(c, 300, 560, 1580, 560, 6, '#E8E8E8')
    c.drawOval(skia.Rect(600, 760, 1320, 900), ink(6, '#F4F4F0', 200))
    return dict(floor=1000, ambient=AMBIENT[time], lights=[('pool', 960, 500, 1100, .8)], bulbs=[], spots=[(560, 1000), (960, 1000), (1360, 1000)])


def set_flat(c, o):
    """City flat kitchen: tiled wall, counter with a two-burner gas stove (flame unless off), gas pipe, wall switchboard, shelf."""
    time = o.get('time', 'day'); wall = TIMECOL(time, '#E8E4D8', '#A8949A', '#46506E')
    c.drawRect(skia.Rect(-900, -600, W + 900, 840), fp(wall))
    for i in range(-14, 48):
        c.drawLine(i * 70, 300, i * 70, 700, ink(2.5, shade(wall, .9)))
    for j in range(7): c.drawLine(-900, 300 + j * 66, W + 900, 300 + j * 66, ink(2.5, shade(wall, .9)))
    rect(c, 1300, 120, 1700, 400, '#6B4428', LW); rect(c, 1320, 140, 1680, 380, TIMECOL(time, '#8FC4E8', '#C88A7A', '#1E2A5A'), LW * .6)
    rect(c, 200, 140, 700, 170, '#8A5A36', LW * .7)
    for k in range(6): rect(c, 220 + k * 76, 70, 270 + k * 76, 140, ['#E8B04A', '#C8242C', '#F4EFE2', '#3B6EA8', '#2F8A5A', '#B5652E'][k], LW * .4, r=8)
    rect(c, -900, 700, W + 900, 760, '#9A9AA4', LW); rect(c, -900, 760, W + 900, 1100, '#8A5A36', LW)
    for k in range(-4, 20): line(c, k * 260, 770, k * 260, 1090, LW * .6)
    rect(c, 620, 640, 1180, 710, '#2B2D3C', LW, r=10)
    on = not o.get('off')
    for bx in (760, 1040):
        oval(c, bx - 90, 620, bx + 90, 660, '#4A4A54', LW * .7)
        if on:
            for k in range(7):
                a = k * math.pi / 6; fl = skia.Path(); fx = bx + 70 * math.cos(a) * .8; fl.moveTo(fx - 12, 640); fl.quadTo(fx, 590, fx + 4, 570); fl.quadTo(fx + 10, 600, fx + 12, 640); fl.close(); shape(c, fl, '#4FA8FF', LW * .3)
    for k, kx in enumerate((700, 1100)): circ(c, kx, 680, 14, '#D8D8DE', LW * .5)
    line(c, 1180, 670, 1260, 670, 12, INK); line(c, 1180, 670, 1260, 670, 6, '#E8B04A'); line(c, 1260, 670, 1260, 200, 12, INK); line(c, 1260, 670, 1260, 200, 6, '#E8B04A')
    rect(c, 1230, 400, 1290, 440, '#C8242C', LW * .6, r=6)
    rect(c, 300, 420, 460, 560, '#F4F4F0', LW, r=10)
    for k in range(3): rect(c, 320 + k * 46, 450, 350 + k * 46, 500, '#D8D8DE', LW * .4, r=4)
    oval(c, 820, 560, 980, 640, '#8A8A92', LW * .7) if not on else None
    rect(c, 1500, 330, 1780, 1060, '#E8ECF0', LW, r=14); line(c, 1500, 620, 1780, 620, LW * .7); rect(c, 1520, 420, 1536, 560, '#9AA0AA', LW * .4); rect(c, 1520, 660, 1536, 800, '#9AA0AA', LW * .4)
    for k in range(-3, 6): circ(c, k * 260 + 130, 900, 9, '#D0A548', LW * .4)
    return dict(floor=1060, ambient=AMBIENT[time], lights=[('pool', 900, 500, 800, .95)], bulbs=[(900, 610, 220, '#7FC0FF', 70)] if on else [],
                spots=[(400, 1060), (1500, 1060)])


SETS.update(dhaka=set_dhaka, lane=set_lane, rubble=set_rubble, plates=set_plates, platemap=set_platemap, soil=set_soil,
            classroom=set_classroom, bedroom=set_bedroom, stairs=set_stairs, field=set_field, flat=set_flat)
