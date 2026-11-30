"""Demo: aivxer 2D long-form style (skia) + Bangla text + Bangla narration.
Story: why a bottle of Coke stayed 5 cents for ~70 years (part 1, teaser).
usage: python3 demo.py stills t1,t2,...   |   python3 demo.py render <i> <n>   |   python3 demo.py join"""
import os, sys, json, math, random, subprocess
import numpy as np, skia
from skia import textlayout as tl
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from base import *          # aivxer kit: draw_char3, night, add_light, sleeve, stamp, sky, far_city ... (patched copy)
from lib import FONT_LABEL

FD = os.path.expanduser("~/vid/fonts/")
OUTD = os.path.join(HERE, "shots"); os.makedirs(OUTD, exist_ok=True)
L = json.load(open(os.path.join(HERE, "audio", "lines.json")))

# ------------------------------------------------------------ timeline (cue = shot start + .35, gap .26)
SEQ = [("street", ["n1"]), ("prices", ["n2", "n3"]), ("close", ["n4"]), ("card", ["n5"]),
       ("office", ["n6", "n7"]), ("table", ["n8", "n9"]), ("polaroid", ["n10"])]
CUE, SHOT = {}, {}
_t = 0.0
for name, keys in SEQ:
    s0 = _t; tt = s0 + (0.85 if name == "polaroid" else 0.35)
    for k in keys: CUE[k] = round(tt, 3); tt += L[k]["dur"] + 0.26
    end = tt + (1.0 if name == "card" else 1.9 if name == "polaroid" else 0.35)
    SHOT[name] = (round(s0, 3), round(end, 3)); _t = end
END = _t
FLASH = SHOT["polaroid"][0] + 0.3

# ------------------------------------------------------------ Bangla text (HarfBuzz shaping via skia textlayout)
PROV = tl.TypefaceFontProvider()
for nm, f in (("atma", "Atma-Bold.ttf"), ("galada", "Galada-Regular.ttf"), ("baloo", "BalooDa2[wght].ttf")):
    PROV.registerTypeface(skia.Typeface.MakeFromFile(FD + f), nm)
FCOL = tl.FontCollection(); FCOL.setDefaultFontManager(PROV); UNI = skia.Unicode.ICU_Make(); _PC = {}
BND = "০১২৩৪৫৬৭৮৯"
def bnum(n): return "".join(BND[int(ch)] if ch.isdigit() else ch for ch in str(n))


def para(text, size, color, font, stroke=0, stroke_col=INK):
    key = (text, size, str(color), font, stroke, str(stroke_col))
    if key in _PC: return _PC[key]
    ps = tl.ParagraphStyle(); ts = tl.TextStyle(); ts.setFontFamilies([font]); ts.setFontSize(size)
    p = skia.Paint(AntiAlias=True, Color=col(stroke_col if stroke else color))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeJoin(skia.Paint.kRound_Join)
    ts.setForegroundPaint(p); ps.setTextStyle(ts)
    b = tl.ParagraphBuilder.make(ps, FCOL, UNI); b.pushStyle(ts); b.addText(text); pr = b.Build(); pr.layout(5000)
    _PC[key] = pr; return pr


def bn(c, text, x, y, size, color, font="atma", align="center", stroke=0, stroke_col=INK, alpha=1.0, rot=0.0, skew=-0.08):
    if alpha <= 0.01: return 0
    fill = para(text, size, color, font); w = fill.LongestLine; base_ = fill.AlphabeticBaseline
    ox = -w / 2 if align == "center" else (-w if align == "right" else 0)
    c.save(); c.translate(x, y); c.rotate(rot); c.skew(skew, 0)
    if alpha < 1: c.saveLayerAlpha(None, int(255 * alpha))
    if stroke: para(text, size, color, font, stroke, stroke_col).paint(c, ox, -base_)
    fill.paint(c, ox, -base_)
    if alpha < 1: c.restore()
    c.restore(); return w


def bn_w(text, size, font="atma"): return para(text, size, "#FFFFFF", font).LongestLine


def pop_label(c, gt, t0, lines, x, y, rot=-4):
    """hand-lettered pop label: [(text, size, color), ...] stacked"""
    if gt < t0: return
    pu = pop(K(gt, t0, .3)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(pu, pu); yy = 0
    for i, (s, size, colr) in enumerate(lines):
        if i: yy += lines[i - 1][1] * .3 + size * .85
        bn(c, s, 0, yy, size, colr, stroke=max(10, size // 9))
    c.restore()


def bn_tag(c, s, u, x=70, y=H - 86):
    a = ease_out(u * 3)
    if a <= 0: return
    w = bn_w(s, 44); c.save(); c.translate(-50 * (1 - a), 0)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x, y - 56, x + w + 64, y + 18), 10, 10), fp((10, 12, 26), 205 * a))
    c.drawRect(skia.Rect(x, y - 56, x + 10, y + 18), fp(GOLD, 255 * a))
    bn(c, s, x + 34, y, 44, CREAM, align="left", alpha=a); c.restore()


def bn_lower_third(c, name, sub, u, x, y):
    if u <= 0: return
    a = back(min(u * 2.6, 1), 1.4); w = max(bn_w(name, 72), bn_w(sub, 40), 380)
    c.save(); c.translate(x, y); c.scale(a, a)
    rect(c, 0, -80, w + 84, 80, (12, 14, 28), LW * .8); c.drawRect(skia.Rect(3, -77, 19, 77), fp(GOLD))
    bn(c, name, 44, 8, 72, CREAM, align="left"); bn(c, sub, 46, 60, 40, GOLD, align="left"); c.restore()


def bn_stamp(c, txt, x, y, u, rot=-10, size=110, v=RED):
    if u <= 0: return
    sc = 2.6 - 1.6 * ease_out(min(u * 5, 1)); a = min(u * 8, 1); w = bn_w(txt, size)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    for inset, wd in ((0, 12), (16, 5)):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(-w / 2 - 44 + inset, -size * .95 + inset, w / 2 + 44 - inset, size * .45 - inset), 16, 16), ink(wd, v, 255 * a))
    bn(c, txt, 0, 0, size, v, alpha=a, skew=0); c.restore()


# ------------------------------------------------------------ props
def bottle(c, x, y, s=1.0, rot=0.0):
    """generic 1890s-style cola bottle (no brand marks); x,y = bottom centre; height ~312*s"""
    prof = [(38, 0), (44, -14), (45, -70), (36, -108), (43, -150), (42, -190), (26, -222), (15, -252), (15, -292), (18, -298)]
    p = skia.Path(); p.moveTo(-prof[0][0], 0)
    for (hw, yy) in prof: p.lineTo(hw, yy)
    for (hw, yy) in reversed(prof): p.lineTo(-hw, yy)
    p.close()
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawOval(skia.Rect(-58, -10, 58, 12), fp((0, 0, 0), 90, blur=6))
    c.drawPath(p, fp('#4A1E10')); c.save(); c.clipPath(p, doAntiAlias=True)
    c.drawRect(skia.Rect(-60, -200, 60, 10), fp('#2E1006'))                       # dark cola inside
    c.drawRect(skia.Rect(-30, -296, -18, -10), fp('#E89A62', 90))                  # glass highlight
    c.drawRect(skia.Rect(16, -180, 22, -20), fp('#E89A62', 50))
    c.drawRect(skia.Rect(-60, -172, 60, -128), fp('#C8242C'))                      # paper label band
    c.restore(); c.drawPath(p, ink(LW))
    line(c, -44, -172, 44, -172, LW * .7); line(c, -44, -128, 44, -128, LW * .7)
    f = skia.Font(FONT_LABEL, 34); wt = f.measureText("COLA"); c.drawString("COLA", -wt / 2, -138, f, fp('#FFF6DC'))
    rect(c, -21, -312, 21, -296, '#B9BCC6', LW * .7, r=4)
    for k in range(-14, 16, 7): c.drawLine(k, -312, k, -296, ink(2, '#7E828C'))
    c.restore()


def price_tag(c, x, y, u, txt, rot=-9, size=84, colr=RED, sway=0.0, scale=1.0):
    if u <= 0: return
    pu = pop(u) * scale
    c.save(); c.translate(x, y); c.rotate(rot + sway); c.scale(pu, pu)
    w = max(bn_w(txt, size) + 90, 260)
    c.drawLine(-w / 2 - 20, -6, -w / 2 - 90, -60, ink(4, '#8A6A3A'))
    poly(c, [(-w / 2 - 20, -6), (-w / 2 + 30, -62), (w / 2, -62), (w / 2, 62), (-w / 2 + 30, 62)], '#EBCB8B', LW)
    circ(c, -w / 2 + 20, 0, 11, '#E9DFBF', LW * .6)
    bn(c, txt, 30, size * .33, size, colr, skew=-0.05); c.restore()


def arrow_up(c, x, y, h, u, v=RED):
    if u <= 0: return
    k = back(min(u, 1), 1.6); c.save(); c.translate(x, y); c.scale(1, k)
    poly(c, [(-18, 0), (18, 0), (18, -h + 50), (44, -h + 50), (0, -h), (-44, -h + 50), (-18, -h + 50)], v, LW * .8)
    c.restore()


# ------------------------------------------------------------ characters (original looks)
CUST = dict(skin='#D9A878', skin_d='#BD8B5E', suit='#5B3A6B', suit_d='#432A50', shirt='#F4EFE2', tie='#E0A93A', hair='slick', hair_col='#1C1B22')
CANDLER = dict(skin='#EBC79C', skin_d='#CFA677', suit='#2F3B30', suit_d='#222B23', shirt='#F4EFE2', tie='#7E1C24', hair='bald', hair_col='#B9B9C0', moustache=True, hanky='#F4EFE2')
LAW1 = dict(skin='#E6BE8E', skin_d='#C99F70', suit='#3B4660', suit_d='#2B3348', shirt='#F4EFE2', tie='#B8862E', bowtie=True, hair='slick', hair_col='#4A3020', glasses=True)
LAW2 = dict(skin='#D8B08A', skin_d='#BC9166', suit='#6B4A2E', suit_d='#52381F', shirt='#F4EFE2', tie='#2F6B4E', hair='bald', hair_col='#555560', hat_col='#2E2E38')


def speaking(key, gt):
    return CUE[key] <= gt < CUE[key] + L[key]["dur"]


# ------------------------------------------------------------ shot 1: the soda shop, 1886
def street_set(c, t):
    sky(c, '#0A1136', '#26358C', 760); stars(c, t); moon(c, 1560, 150, 36); cloud(c, 700 + t * 8, 220, 1.0)
    blur_begin(c, 2.0); far_city(c, 660, 8, '#1E2A68'); c.restore()
    for (x, w, h, sd) in ((-90, 300, 500, 21), (210, 240, 410, 22), (1760, 250, 400, 24), (1990, 260, 470, 25)):
        paris_block(c, x, w, h, 760, sd, lit=.34, body='#222E66', dim='#2C3A80')
    rect(c, 1010, 450, 1710, 760, '#5A2F2F', LW)
    rect(c, 1040, 360, 1680, 450, '#F4EFE2', LW)
    f = skia.Font(FONT_LABEL, 66); s = "SODA FOUNTAIN"; c.drawString(s, 1360 - f.measureText(s) / 2, 430, f, fp(RED))
    rect(c, 1060, 560, 1430, 730, '#F6DE96', LW); line(c, 1245, 560, 1245, 730, LW * .7)
    rect(c, 1480, 530, 1630, 760, '#6A4428', LW); circ(c, 1608, 650, 7, '#D0A548', LW * .5)
    aw = poly(c, [(1030, 450), (1690, 450), (1720, 520), (1000, 520)], '#2F6B45', LW)
    c.save(); c.clipPath(aw, doAntiAlias=True)
    for i in range(0, 16, 2): c.drawPath(skia.Path.Polygon([(1030 + i * 46, 450), (1076 + i * 46, 450), (1052 + i * 48, 520), (1004 + i * 48, 520)], True), fp('#F4EFE2'))
    c.restore(); c.drawPath(aw, ink(LW))
    bottle(c, 1150, 722, .5); bottle(c, 1340, 722, .5)          # bottles in the window
    c.drawRect(skia.Rect(-900, 760, W + 900, 840), fp('#444B70')); line(c, -900, 760, W + 900, 760, LW); line(c, -900, 840, W + 900, 840, LW)
    c.drawRect(skia.Rect(-900, 840, W + 900, H + 600), fp('#30365A'))
    r = random.Random(4)
    for row in range(7):
        yy = 856 + row * 36 + row * row * 1.5; wd = 84 + row * 8
        for kx in range(-4, 30):
            xx = kx * (wd + 10) + (row % 2) * wd / 2 - 100
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(xx, yy, xx + wd, yy + 24 + row * 2), 10, 10), fp('#3C4368' if r.random() < .7 else '#474F78'))
    street_lamp(c, 560, 842, 330)


def street_light(c, xc):
    cone = cone_path(560, 300, 80, 760, 780, lean=110)
    night(c, [('path', cone, .92, 24), ('oval', 690, 1000, 520, 120, .85), ('pool', 1245, 640, 420, .95),
              ('pool', 1360, 420, 380, .7), ('pool', xc, 600, 340, .5 + .42 * K(xc, 300, 400))], '#5A69B6')
    c.drawPath(cone, sp(linear(560, 300, 670, 1080, [hx('#FFE9A8', 64), hx('#FFE9A8', 12)]), blend=skia.BlendMode.kPlus, blur=20))
    add_light(c, 560, 290, 130, '#FFF0B4', 170); add_light(c, 1245, 640, 380, '#FFD98A', 50)


def shot_street(c, t, gt):
    s0 = SHOT["street"][0]; street_set(c, t)
    wk = K(gt, s0 + .1, 1.5); x = lerp(80, 800, ease_out(wk)); walking = wk < .97; ph = (gt - s0) * 11
    eyes = 'closed' if blink(gt, 2.6, .4) else ('wide' if gt > CUE["n1"] + 3.2 else 'dot')
    c.drawOval(skia.Rect(x - 110, 978, x + 110, 1020), fp((0, 0, 0), 120, blur=8))
    sq = 0.05 * math.sin(K(gt, s0 + 1.6, .25) * math.pi)
    draw_char3(c, x, 1000, 1.0, CUST, face=0.72 if walking else 0.55, eyes=eyes,
               mouth='o' if gt > CUE["n1"] + 3.3 else 'smile', brow=.8 if gt > CUE["n1"] + 3.3 else .2,
               arms=('down', 'pocket') if walking else ('down', ('pocket', 'present', K(gt, CUE["n1"] + 3.0, .3))),
               tilt=(3 * math.sin(ph) if walking else 1.5 * math.sin(gt * 2.4)), bob=(7 * abs(math.sin(ph)) if walking else 2 + 2 * math.sin(gt * 2.4)),
               squash=sq, light=-1, rim='#FFE6B0', legs=walk_legs(ph) if walking else None)
    street_light(c, x)
    tp = CUE["n1"] + 3.15
    price_tag(c, 1245, 300, K(gt, tp, .3), "৫ সেন্ট", sway=3 * math.sin(gt * 5) * (1 - K(gt, tp, 1.2)))
    bn_tag(c, "আমেরিকা · ১৮৮৬", K(gt, s0 + .5, 1.0))


# ------------------------------------------------------------ shot 2: prices on the table
def table_bg(c):
    c.drawRect(skia.Rect(-900, -700, W + 900, H + 700), sp(radial(960, 520, 1300, [hx('#F6EED4'), hx('#E6DBB8'), hx('#CDBF98')], [0, .6, 1])))
    for (sx, sy, r, a) in SPECK: c.drawCircle(sx, sy, r, fp('#9A8F6E', a))
    for (ya, yb) in ((-700, 64), (1016, H + 700)): c.drawRect(skia.Rect(-900, ya, W + 900, yb), fp('#2F6B45'))
    for yy in (64, 1016): line(c, -900, yy, W + 900, yy, LW)
    for yy in (78, 1002): line(c, -900, yy, W + 900, yy, 3, INK, 120)


def shot_prices(c, t, gt):
    s0 = SHOT["prices"][0]; table_bg(c)
    k = back(K(gt, s0 + .05, .5), 1.3); bx = lerp(-400, 960, k)
    c.save(); c.translate(bx, 760); c.rotate(-90); bottle(c, 0, 150, 1.05); c.restore()     # bottle lying on the table
    hk = k - 0.06 * ease(K(gt, s0 + .6, .5)); sleeve(c, lerp(-400, 960, hk) - 760, 790, lerp(-400, 960, hk) - 300, 760, 150, '#5B3A6B', skin='#D9A878')
    price_tag(c, 1120, 620, K(gt, s0 + .45, .3), "৫¢", rot=-6, size=96)
    # year counter (n2)
    n2 = CUE["n2"]; yr = int(round(lerp(1886, 1959, ease(K(gt, n2 + .2, L["n2"]["dur"] + .8)))))
    if gt > n2:
        pu = pop(K(gt, n2, .3)); c.save(); c.translate(960, 250); c.rotate(-3); c.scale(pu, pu)
        bn(c, bnum(yr), 0, 0, 170, LIME, stroke=18); bn(c, "সাল", 0, 80, 64, CREAM, stroke=11); c.restore()
    # wars + rising prices (n3)
    n3 = CUE["n3"]
    bn_stamp(c, "যুদ্ধ ১৯১৪", 360, 230, (gt - (n3 + .2)) / .9, rot=-12, size=70)
    bn_stamp(c, "যুদ্ধ ১৯৩৯", 1560, 230, (gt - (n3 + .75)) / .9, rot=9, size=70)
    gu = ease(K(gt, n3 + 1.8, 1.8))
    price_tag(c, 360, 640, K(gt, n3 + 1.4, .3), "রুটি", rot=-8, size=74, colr=INK, scale=1 + .25 * gu)
    price_tag(c, 1560, 820, K(gt, n3 + 1.75, .3), "ভাড়া", rot=7, size=74, colr=INK, scale=1 + .25 * gu)
    arrow_up(c, 520, 560, 190 + 80 * gu, K(gt, n3 + 1.9, .35)); arrow_up(c, 1740, 740, 190 + 80 * gu, K(gt, n3 + 2.2, .35))
    if gt > n3 + 2.6:
        pop_label(c, gt, n3 + 2.6, [("দাম বাড়ল কয়েক গুণ", 76, CREAM)], 960, 930, rot=-3)


# ------------------------------------------------------------ shot 3: close-up, 1959 still 5 cents
def shot_close(c, t, gt):
    s0 = SHOT["close"][0]; n4 = CUE["n4"]
    blur_begin(c, 13); c.save(); c.translate(-900, -360); c.scale(1.6, 1.6); street_set(c, t); c.restore(); c.restore()
    night(c, [('pool', 960, 520, 900, .55), ('pool', 1500, 420, 600, .5)], '#5A69B6')
    shock = gt > n4 + 2.2
    eyes = 'closed' if blink(gt, 2.3, .9) and not shock else ('wide' if shock else 'dot')
    sq = 0.06 * math.sin(K(gt, s0, .26) * math.pi) + 0.06 * math.sin(K(gt, n4 + 2.2, .26) * math.pi)
    draw_char3(c, 820, 1390, 2.15, CUST, face=0.62, eyes=eyes, mouth='open' if shock else ('mid' if speaking("n4", gt) and int(gt * 8) % 2 else 'smile'),
               brow=1.0 if shock else .3, brow_tilt=-.5 if shock else 0, arms=('down', 'hold'),
               tilt=(2 * math.sin(gt * 11) if shock else 1.5 * math.sin(gt * 2)), bob=2 + 2 * math.sin(gt * 2.4), squash=sq,
               sweat=(gt - (n4 + 2.2)) * 1.1 if shock else -1, light=1, rim='#FFE6B0', pupil=.6)
    bottle(c, 820 + 44 * 2.15, 1390 - 150 * 2.15, 1.05, rot=6)
    hx0, hy0 = 820 + 44 * 2.15, 1390 - 214 * 2.15          # hand grips the bottle
    circ(c, hx0, hy0, 38, CUST['skin'], LW)
    for k_ in (-14, 0, 14): c.drawLine(hx0 - 30, hy0 + k_, hx0 - 6, hy0 + k_ + 2, ink(LW * .8))
    add_light(c, 1500, 380, 700, '#FFD98A', 36)
    pop_label(c, gt, n4 + 1.6, [("১৯৫৯ সালেও", 74, CREAM), ("৫ সেন্ট!", 150, LIME)], 1430, 260, rot=-5)


# ------------------------------------------------------------ shot 4: black card
def shot_card(c, t, gt):
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp((0, 0, 0)))
    words = "কিন্তু কেন?".split(); t0 = CUE["n5"]; d = max(L["n5"]["dur"] - .1, .3)
    tot = sum(len(w) + 1 for w in words); acc = 0; k = 0
    for w in words:
        if gt >= t0 + d * acc / tot - .04: k += 1
        acc += len(w) + 1
    full = bn_w(" ".join(words), 170, "galada")
    if k: bn(c, " ".join(words[:k]), W / 2 - full / 2, H / 2 + 60, 170, '#FFFFFF', font="galada", align="left", skew=0)


# ------------------------------------------------------------ shot 5: the office, 1899
def office_set(c, t):
    c.drawRect(skia.Rect(-900, -600, W + 900, 820), fp('#2F5449'))
    for i in range(-14, 48): c.drawLine(i * 62, -600, i * 62, 650, ink(10, '#2A4C42'))
    c.drawRect(skia.Rect(-900, 650, W + 900, 820), fp('#4E3020'))
    for i in range(-5, 16): rect(c, i * 190 + 24, 676, i * 190 + 170, 796, '#462A1B', LW * .6)
    line(c, -900, 650, W + 900, 650, LW)
    c.drawRect(skia.Rect(-900, 820, W + 900, H + 600), fp('#6A4429'))
    for i in range(1, 9): c.drawLine(-900, 820 + i * i * 6.5, W + 900, 820 + i * i * 6.5, ink(3, '#553520'))
    line(c, -900, 820, W + 900, 820, LW)
    x0, y0, x1, y1 = 150, 96, 800, 640
    c.save(); c.clipRect(skia.Rect(x0, y0, x1, y1))
    sky(c, '#0B1238', '#2A3A96', 640); stars(c, t); moon(c, 650, 180, 30); cloud(c, 380 + t * 5, 250, .6)
    blur_begin(c, 1.6); c.save(); c.translate(140, 250); c.scale(.5, .5); far_city(c, 800, 5); c.restore()
    for (bx, bw, bh, sd) in ((150, 150, 150, 11), (320, 130, 210, 12), (500, 160, 260, 13), (680, 140, 180, 14)): paris_block(c, bx, bw, bh, 640, sd, lw=LW * .7)
    c.restore()
    for k in (0, 1):
        px = 250 + k * 150
        c.drawPath(skia.Path.Polygon([(px, y0), (px + 60 - k * 30, y0), (px - 190 + 60 - k * 30, y1), (px - 190, y1)], True), fp('#FFFFFF', 15))
    c.restore()
    for (a, b, cc, d) in ((x0 - 22, y0 - 22, x1 + 22, y0), (x0 - 22, y1, x1 + 22, y1 + 22), (x0 - 22, y0, x0, y1), (x1, y0, x1 + 22, y1)):
        rect(c, a, b, cc, d, '#3B2416', LW * .8)
    line(c, (x0 + x1) / 2, y0, (x0 + x1) / 2, y1, 14, INK); line(c, (x0 + x1) / 2, y0, (x0 + x1) / 2, y1, 7, '#3B2416')
    line(c, x0, 300, x1, 300, 14, INK); line(c, x0, 300, x1, 300, 7, '#3B2416')
    rect(c, x0 - 44, y1 + 22, x1 + 44, y1 + 48, '#5A3824', LW * .8)
    line(c, 40, 60, 930, 60, 12, INK); line(c, 40, 60, 930, 60, 6, '#C9A04A')
    for (cx0, cx1) in ((54, 136), (822, 912)):
        poly(c, [(cx0, 60), (cx1, 60), (cx1 + 8, 700), (cx0 - 10, 700)], '#93222B', LW)
        for k in (1, 2, 3): c.drawLine(cx0 + k * (cx1 - cx0) / 4, 66, cx0 - 6 + k * (cx1 - cx0 + 14) / 4, 694, ink(4, '#6E151D'))
    # framed bottle poster, clock, calendar 1899
    rect(c, 990, 170, 1170, 420, '#C39A45', LW); rect(c, 1008, 188, 1152, 402, '#F2E6C8', LW * .6); bottle(c, 1080, 390, .62)
    circ(c, 1330, 250, 62, '#F4EFE2', LW); line(c, 1330, 250, 1330, 208, LW * .8); line(c, 1330, 250, 1358, 262, LW * .8); c.drawCircle(1330, 250, 5, fp(INK))
    rect(c, 1500, 170, 1660, 350, '#F7F3E8', LW); rect(c, 1500, 170, 1660, 220, '#C8242C', LW)
    bn(c, "মার্চ", 1580, 210, 36, CREAM); bn(c, "১৮৯৯", 1580, 306, 58, INK)
    c.drawOval(skia.Rect(1160, 1030, 1900, 1090), fp((0, 0, 0), 70, blur=14))
    rect(c, 1230, 800, 1850, 1062, '#6E4426', LW)
    for (dx0, dx1) in ((1262, 1520), (1560, 1818)):
        rect(c, dx0, 836, dx1, 930, '#7C4E2C', LW * .7); circ(c, (dx0 + dx1) / 2, 883, 9, '#D0A548', LW * .6)
        rect(c, dx0, 956, dx1, 1040, '#7C4E2C', LW * .7); circ(c, (dx0 + dx1) / 2, 998, 9, '#D0A548', LW * .6)
    rect(c, 1196, 770, 1884, 802, '#8E5C36', LW); c.drawRect(skia.Rect(1250, 773, 1830, 782), fp('#2F6B45'))
    banker_lamp(c, 1690, 770, t); candlestick_phone(c, 1320, 770)
    for k in range(3): rect(c, 1420 + k * 5, 752 - k * 6, 1560 + k * 5, 764 - k * 6, '#F7F3E8', LW * .6)
    bottle(c, 1610, 770, .42)
    oval(c, 560, 930, 1360, 1070, '#7E2A30', LW * .8); c.drawOval(skia.Rect(600, 944, 1320, 1056), ink(6, '#C39A45'))


OFFICE_L = [('pool', 1690, 720, 600, .95), ('pool', 1000, 560, 430, .92), ('oval', 1000, 1000, 380, 110, .7)]


def office_light(c, extra=()):
    win = skia.Path(); win.addRect(skia.Rect(150, 96, 800, 640))
    spill = skia.Path.Polygon([(190, 700), (760, 700), (1040, 1090), (330, 1090)], True)
    night(c, OFFICE_L + [('path', win, .82, 10), ('path', spill, .36, 34)] + list(extra), '#4C5CA0')
    add_light(c, 1690, 690, 430, '#FFD98A', 70); add_light(c, 1690, 664, 120, '#FFF3C8', 150)


def shot_office(c, t, gt):
    s0 = SHOT["office"][0]; n6, n7 = CUE["n6"], CUE["n7"]
    office_set(c, t)
    turn = K(gt, n7 + .2, .25)
    c.drawOval(skia.Rect(980, 1000, 1190, 1044), fp((0, 0, 0), 110, blur=8))
    wave = K(gt, n6 + 3.0, .3) - K(gt, n6 + 4.4, .3)
    draw_char3(c, 1085, 1024, 1.08, CANDLER, face=lerp(0.3, -0.75, back(turn, 1.2)), eyes='closed' if blink(gt, 2.3, .2) else 'half',
               mouth='smirk', brow=.4 + .4 * turn, arms=(('pocket', 'gesture', max(wave, 0)) if wave > 0 else 'pocket', 'hip'),
               tilt=-3 * turn + 1.2 * math.sin(gt * 2.2), bob=3 + 3 * math.sin(gt * 3.1),
               squash=0.05 * math.sin(K(gt, s0, .28) * math.pi) + 0.05 * math.sin(turn * math.pi), light=1, rim='#FFE6B0')
    # two lawyers walk in (n7)
    for (spec, x1_, delay, hat) in ((LAW1, 640, 0.0, False), (LAW2, 380, 0.25, True)):
        wk = K(gt, n7 - .2 + delay, 1.4); x = lerp(-220, x1_, ease_out(wk)); walking = 0 < wk < .97; ph = (gt - n7) * 11 + delay * 4
        if wk <= 0: continue
        c.drawOval(skia.Rect(x - 100, 1000, x + 100, 1040), fp((0, 0, 0), 110, blur=8))
        draw_char3(c, x, 1024, 1.0, spec, face=0.7, eyes='closed' if blink(gt, 2.5, delay) else 'dot', mouth='smile',
                   arms=('down', 'down') if walking else ('down', ('down', 'present', K(gt, n7 + 1.8 + delay, .3))),
                   tilt=3 * math.sin(ph) if walking else 1.2 * math.sin(gt * 2.1 + delay), bob=7 * abs(math.sin(ph)) if walking else 2 + 2 * math.sin(gt * 2.6),
                   hat=hat, light=-1, rim='#FFE6B0', legs=walk_legs(ph) if walking else None)
    office_light(c, [('pool', 500, 620, 420, .55)])
    bn_lower_third(c, "আসা ক্যান্ডলার", "কোম্পানির মালিক · ১৮৯৯", gt - (n6 + 1.0), 1170, 930)
    pop_label(c, gt, n7 + 1.5, [("দুজন উকিল", 70, LIME)], 520, 360, rot=-4)


# ------------------------------------------------------------ shot 6: the one-dollar contract
def shot_table(c, t, gt):
    s0 = SHOT["table"][0]; n8, n9 = CUE["n8"], CUE["n9"]; table_bg(c)
    k = back(K(gt, s0 + .05, .5), 1.3); px = lerp(-560, 760, k)
    c.save(); c.translate(px, 560); c.rotate(-6)
    c.drawRect(skia.Rect(-342, -268, 362, 292), fp((60, 40, 10), 70, blur=12))
    rect(c, -350, -280, 350, 280, '#FBFAF2', LW)
    bn(c, "চুক্তি · ১৮৯৯", 0, -190, 64, INK)
    for i in range(6):
        yy = -120 + i * 44
        if i == 3: continue
        c.drawLine(-280, yy, 280 - (i * 37) % 120, yy, ink(5, '#9A9AA8'))
    # highlighted clause (n9)
    hu = ease(K(gt, n9 + 1.0, .5))
    if hu > 0: c.drawRect(skia.Rect(-290, -12, -290 + 580 * hu, 40), fp('#F7E35A', 170))
    bn(c, "সিরাপের দাম: বাঁধা", -280, 28, 50, INK, align="left")
    ru = K(gt, n9 + 1.6, .55)
    if ru > 0:
        ring = skia.Path(); ring.addArc(skia.Rect(-320, -52, 320, 76), 200, 360 * ease(ru)); c.drawPath(ring, ink(9, RED))
    sg = skia.Path(); sg.moveTo(80, 230)
    for i in range(7): sg.quadTo(110 + i * 28, 180 + (i % 2) * 70, 125 + i * 28, 225)
    c.save(); c.clipRect(skia.Rect(60, 150, 60 + 260 * ease(K(gt, n8 + .2, .7)), 260)); c.drawPath(sg, ink(5, '#23306E')); c.restore()
    c.restore()
    hk = k - 0.06 * ease(K(gt, s0 + .7, .5)); hx_ = lerp(-560, 760, hk) - 400
    sleeve(c, hx_ - 500, 660, hx_, 600, 170, '#2F3B30', skin='#EBC79C')
    # one dollar from the lawyers (n8)
    tb = n8 + .9
    if gt > tb - .1:
        kb = back(K(gt, tb, .42), 1.5); bx = lerp(2500, 1500, kb)
        c.save(); c.translate(bx - 40, 640); c.rotate(-8)
        rect(c, -170, -80, 170, 80, '#6FA36A', LW); rect(c, -146, -58, 146, 58, '#84B67E', LW * .5); circ(c, 0, 0, 40, '#6FA36A', LW * .5)
        f = skia.Font(MARKER, 70); c.drawString("$1", -f.measureText("$1") / 2, 24, f, fp('#23432A')); c.restore()
        sleeve(c, bx + 600, 760, bx + 120, 690, 170, '#3B4660')
    bn_stamp(c, "মাত্র ১ ডলার!", 1460, 330, (gt - (n8 + 1.5)) / .9, rot=-9, size=96)
    pop_label(c, gt, n9 + 2.1, [("দাম বাঁধা!", 110, LIME)], 1460, 900, rot=-4)


# ------------------------------------------------------------ shot 7: polaroid freeze
def counter_scene(c, t):
    c.drawRect(skia.Rect(-200, -200, W + 200, H + 200), fp('#2A1A16'))
    for i in range(-3, 40): c.drawLine(i * 60, -200, i * 60, 700, ink(8, '#24150F'))
    rect(c, -100, 700, W + 100, 760, '#8E5C36', LW); c.drawRect(skia.Rect(-100, 760, W + 100, H + 200), fp('#5A3622'))
    for i in range(1, 7): c.drawLine(-100, 760 + i * i * 9, W + 100, 760 + i * i * 9, ink(3, '#4A2C1C'))
    bottle(c, 960, 730, 1.55)
    night(c, [('pool', 960, 520, 620, .95), ('oval', 960, 740, 420, 90, .8)], '#4C5CA0')
    add_light(c, 960, 260, 520, '#FFD98A', 60)


_FROZEN = {}


def shot_polaroid(c, t, gt):
    if gt < FLASH:
        counter_scene(c, t); return
    if "img" not in _FROZEN:
        s = skia.Surface(W, H); counter_scene(s.getCanvas(), FLASH); _FROZEN["img"] = s.makeImageSnapshot()
    u = ease_out(K(gt, FLASH, .45))
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp('#121522'))
    sc = lerp(1.0, .62, u); rot = lerp(0, -4, u)
    c.save(); c.translate(W / 2, lerp(H / 2, H / 2 - 70, u)); c.rotate(rot); c.scale(sc, sc)
    if u > 0: c.drawRect(skia.Rect(-W / 2 - 60, -H / 2 - 60, W / 2 + 60, H / 2 + 230), fp((0, 0, 0), 150 * u, blur=30))
    rect(c, -W / 2 - 50 * u, -H / 2 - 50 * u, W / 2 + 50 * u, H / 2 + 210 * u, '#F4EFE2', LW * u)
    c.drawImage(_FROZEN["img"], -W / 2, -H / 2)
    ru = K(gt, FLASH + .55, .5)
    if ru > 0:
        ring = skia.Path(); ring.addArc(skia.Rect(-300, -380, 300, 300), 210, 360 * ease(ru)); c.drawPath(ring, ink(14, RED))
    if gt > FLASH + .9: bn(c, "কোলা · ৫¢", 0, H / 2 + 150, 92, INK, font="atma", alpha=K(gt, FLASH + .9, .3), skew=-.1)
    c.restore()
    fl = 1 - K(gt, FLASH, .22)
    if fl > 0: c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp('#FFFFFF', 255 * fl))
    n10 = CUE["n10"]
    words = "গল্প এখনো বাকি...".split(); d = L["n10"]["dur"]; k = sum(1 for i in range(len(words)) if gt >= n10 + d * i / len(words))
    if k: bn(c, " ".join(words[:k]), W - 70, H - 70, 88, LIME, stroke=12, align="right", rot=-3)


SHOTS = [  # name, fn, zoom0, zoom1, focus0, focus1, rot, whip_out, vignette, card
    ("street", shot_street, 1.00, 1.08, (960, 560), (990, 560), 0, True, .62, False),
    ("prices", shot_prices, 1.03, 1.10, (960, 540), (960, 530), 2.0, False, .46, False),
    ("close", shot_close, 1.00, 1.06, (960, 540), (980, 540), 0, False, .6, False),
    ("card", shot_card, 1.0, 1.03, (960, 540), (960, 540), 0, False, 0, True),
    ("office", shot_office, 1.00, 1.07, (960, 548), (900, 548), 0, True, .66, False),
    ("table", shot_table, 1.03, 1.09, (960, 540), (1000, 536), 1.5, True, .46, False),
    ("polaroid", shot_polaroid, 1.0, 1.04, (960, 540), (960, 540), 0, False, .6, False),
]
SHAKE = [(CUE["n8"] + 1.5, .35), (CUE["n3"] + .2, .25), (CUE["n3"] + .75, .25)]


def frame(surf, idx, f):
    name, fn, z0, z1, f0, f1, rot, whip, vig, card = SHOTS[idx]
    s0, s1 = SHOT[name]; n0, n1 = int(round(s0 * FPS)), int(round(s1 * FPS))
    gt = f / FPS; u = (f - n0) / max(n1 - n0 - 1, 1); c = surf.getCanvas()
    c.clear(C((0, 0, 0))); c.save()
    e = ease(u); z = z0 + (z1 - z0) * e; fx, fy = lerp(f0[0], f1[0], e), lerp(f0[1], f1[1], e)
    wx = sig = 0; wk = n1 - f; prev_whip = idx > 0 and SHOTS[idx - 1][7]
    if whip and wk <= 5: wx = -((6 - wk) ** 2) * 34; sig = (6 - wk) * 16
    if prev_whip and f - n0 < 4: wx = (4 - (f - n0)) ** 2 * 52; sig = (4 - (f - n0)) * 18
    shx = shy = 0
    for (ts, d) in SHAKE:
        if ts <= gt < ts + d and s0 <= ts < s1:
            k = 1 - (gt - ts) / d; shx = 16 * k * math.sin(gt * 90); shy = 12 * k * math.cos(gt * 77)
    c.translate(W / 2 + wx + shx, H / 2 + shy); c.scale(z, z); c.rotate(rot * (e - .5)); c.translate(-fx, -fy)
    fn(c, gt, gt); c.restore()
    if not card: finish(surf); vignette(c, vig)
    if sig:
        img = surf.makeImageSnapshot(); c.clear(C((0, 0, 0)))
        bp = skia.Paint(); bp.setImageFilter(skia.ImageFilters.Blur(sig, 0.01, skia.TileMode.kClamp)); c.drawImage(img, 0, 0, skia.SamplingOptions(), bp)


def render(idx):
    name = SHOTS[idx][0]; s0, s1 = SHOT[name]; n0, n1 = int(round(s0 * FPS)), int(round(s1 * FPS))
    out = f"{OUTD}/{idx:02d}_{name}.mp4"; surf = skia.Surface(W, H)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for f in range(n0, n1):
        frame(surf, idx, f); p.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(out + ".tmp.mp4", out)
    print("done", out)


def stills(ts):
    surf = skia.Surface(W, H); outs = []
    for t in ts:
        f = int(round(t * FPS))
        idx = next(i for i, s in enumerate(SHOTS) if SHOT[s[0]][0] <= t < SHOT[s[0]][1])
        frame(surf, idx, f); o = f"{OUTD}/still_{t:06.2f}.png"; surf.makeImageSnapshot().save(o, skia.kPNG); outs.append(o)
    return outs


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "info":
        print(json.dumps({"END": END, "SHOT": SHOT, "CUE": CUE, "FLASH": FLASH}, indent=1))
    elif cmd == "stills":
        print("\n".join(stills([float(x) for x in sys.argv[2].split(",")])))
    elif cmd == "render":
        i, n = int(sys.argv[2]), int(sys.argv[3])
        for idx in range(len(SHOTS)):
            if idx % n == i: render(idx)
    elif cmd == "join":
        lst = f"{OUTD}/list.txt"; open(lst, "w").write("".join(f"file '{OUTD}/{i:02d}_{s[0]}.mp4'\n" for i, s in enumerate(SHOTS)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{HERE}/video.mp4"], check=True)
        print("joined")
