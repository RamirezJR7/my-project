"""Boxing cast for "They Laughed at Him. Then the Bell Rang." Uses the baba-261 rig (faceless stickmen, plain limbs).
python3 boxers.py <sheet.png>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'baba-261', 'build'))
from rig import *

SKIN = WHITE
# units: h/100. w = shoulder half width, wa = waist half width, al/ll = arm and leg bone length, aw/lw = arm and leg thickness
BOX = {
    'hero':  dict(head=11.0, hip=45, tl=27, w=5.2, wa=4.2, aw=3.0, lw=3.5, al=14.2, ll=21.4, top=(128, 132, 140), torn=True, shorts=(58, 62, 74), band=(92, 96, 110), boot=(70, 58, 52), glove=(186, 40, 36), gs=6.2, tape=True),
    'hero2': dict(head=10.6, hip=45, tl=27, w=8.6, wa=5.2, aw=4.8, lw=4.7, al=14.2, ll=21.4, top=(128, 132, 140), torn=True, shorts=(58, 62, 74), band=(92, 96, 110), boot=(70, 58, 52), glove=(186, 40, 36), gs=6.2, tape=True),
    'champ': dict(head=8.6, hip=45, tl=29, w=11.6, wa=7.0, aw=6.0, lw=6.4, al=14.6, ll=21.6, top=None, muscle=True, shorts=(222, 164, 44), band=(28, 26, 30), stripe=True, boot=(30, 30, 36), glove=(52, 54, 68), gs=6.8),
}
_c = [((92, 70, 96), (52, 50, 66)), ((58, 92, 112), (44, 46, 60)), ((120, 84, 58), (48, 44, 52)), ((78, 104, 78), (50, 52, 62)), ((112, 58, 62), (46, 46, 58)), ((96, 98, 122), (40, 42, 54))]
for _i, (_t, _l) in enumerate(_c): BOX[f'fan{_i}'] = dict(head=11.5, hip=45, tl=27, w=5.8, wa=4.8, aw=3.1, lw=3.5, al=14.2, ll=21.4, top=_t, shirt=True, shorts=_l, long=True, band=_l, boot=(40, 36, 40), glove=None, gs=0)


def glove(c, s, j, e, o, f, wrap=False):
    a = math.degrees(math.atan2(e[1] - j[1], e[0] - j[0])); g = s['gs']; v = f(s['glove']); c.save(); c.translate(*e); c.rotate(a)
    if wrap:   # bare fist in white hand wraps
        inked(c, skia.Path().addCircle(1.2, 0, s['aw'] * .92), f((232, 226, 214)), o)
        for k in (-7.5, -5, -2.5): c.drawLine(k, -s['aw'] * .5, k + 1, s['aw'] * .5, stroke(f((150, 140, 128)), .7))
        for k in (.6, 2.4): c.drawCircle(k, -.4, .8, fill((176, 44, 40), 210))
        c.restore(); return
    cuff = skia.RRect.MakeRectXY(skia.Rect(-g * 1.05, -g * .60, g * .1, g * .60), g * .2, g * .2); c.drawRRect(cuff, stroke(INK, 2 * o)); c.drawRRect(cuff, fill(f(mix(s['glove'], (255, 255, 255), .16) if not s.get('tape') else (214, 204, 186))))
    if s.get('tape'): [c.drawLine(k * g, -g * .55, k * g + .5, g * .55, stroke(f((150, 138, 120)), .55)) for k in (-.8, -.5, -.2)]
    p = smooth([(-g * .15, -g * .62), (g * .45, -g * .92), (g * 1.25, -g * .72), (g * 1.58, 0), (g * 1.25, g * .72), (g * .4, g * .80), (-g * .15, g * .60)])
    c.drawPath(p, stroke(INK, 2 * o)); c.drawPath(p, grad((0, -g), (0, g), [C(mix(v, (255, 255, 255), .34)), C(v), C(dark(v, .62))], [0, .45, 1]))
    c.drawPath(smooth([(g * .1, -g * .1), (g * .55, -g * .52), (g * .98, -g * .3)], False), stroke(INK, g * .42 + 1.2 * o)); c.drawPath(smooth([(g * .1, -g * .1), (g * .55, -g * .52), (g * .98, -g * .3)], False), stroke(mix(v, (255, 255, 255), .12), g * .42))
    if s.get('tape'): c.drawPath(pth([(g * .72, g * .1), (g * 1.12, g * .5)]), stroke(f((206, 196, 178)), g * .22)); c.drawPath(pth([(g * .72, g * .5), (g * 1.12, g * .1)]), stroke(f((206, 196, 178)), g * .22))
    c.restore()


def boxer(c, ch, x, y, h, hipo=(0, 0), lean=0, hands=((8, 8), (13, 6)), feet=((-9, 0), (8, 0)), tilt=0, face=1, hoff=(0, 0), elbow=(-1, -1), knee=(-1, -1), toes=(0, 0), wrap=False, hood=False, phone=False, hook=None):
    """hands (far, near) relative to the shoulders, feet (far, near) relative to x and the ground; spine always straight. Returns (head x, y, r), (near fist x, y), (far fist)."""
    s = BOX[ch]; u = h / 100; o = max(2.2, u * .78) / u; c.save(); c.translate(x, y); c.scale(face * u, u)
    hip = (hipo[0], -s['hip'] + hipo[1]); L = math.radians(lean); sh = (hip[0] + s['tl'] * math.sin(L), hip[1] - s['tl'] * math.cos(L)); ax = (math.sin(L), -math.cos(L)); nx = (-ax[1], ax[0])   # nx = front side
    P = lambda f, n: (hip[0] + ax[0] * s['tl'] * f + nx[0] * n, hip[1] + ax[1] * s['tl'] * f + nx[1] * n); w, wa = s['w'], s['wa']; r = s['head']
    hd = (sh[0] + (r * .80 + 1.4) * math.sin(L * 1.15) + hoff[0], sh[1] - (r * .92 + 1.4) * math.cos(L * 1.15) + hoff[1]); far = lambda v: dark(v, .72); near = lambda v: v
    def sub(p, a, b): m = skia.PathMeasure(p, False); q = skia.Path(); m.getSegment(m.getLength() * a, m.getLength() * b, q, True); return q
    def leg(i, f):
        a = (hip[0] + (-1 if i == 0 else 1) * wa * .42, hip[1] + .5); k, e = ik(a, (feet[i][0], feet[i][1] - 2.7), s['ll'], s['ll'], knee[i]); ta = math.radians(toes[i]); toe = (e[0] + 5 * math.cos(ta), e[1] + 1.1 + 5 * math.sin(ta)); p = limb_path(a, k, e, s['lw'] * 1.6); W_ = s['lw']
        ft = pth([e, toe]); c.drawPath(ft, stroke(INK, min(W_ * 1.05 + 1.2, 5.6) + 2 * o)); c.drawPath(p, stroke(INK, W_ + 2 * o)); c.drawPath(p, stroke(f(SKIN), W_))
        if s.get('long'): c.drawPath(p, stroke(f(s['shorts']), W_ * 1.12))
        else:
            b = sub(p, .70, 1); c.drawPath(b, stroke(INK, W_ * 1.16 + 2 * o)); c.drawPath(b, stroke(f(s['boot']), W_ * 1.16)); [c.drawPath(sub(p, q, q + .012), stroke(f((226, 222, 214)), W_ * .5)) for q in (.77, .83, .89)]
            bw = W_ * 1.75 + 1.4
            for z, ww in ((sub(p, 0, .44), bw),): zz = stroke(INK, ww + 2 * o); zz.setStrokeCap(skia.Paint.kButt_Cap); c.drawPath(z, zz)
            for z, ww in ((sub(p, 0, .44), bw),): zz = stroke(f(s['shorts']), ww); zz.setStrokeCap(skia.Paint.kButt_Cap); c.drawPath(z, zz)
            c.drawPath(sub(p, 0, .05), stroke(f(s['shorts']), bw * .9))
            ln = sub(p, .428, .44); zz = stroke(INK, bw + 2 * o); zz.setStrokeCap(skia.Paint.kButt_Cap); c.drawPath(ln, zz)
            if s.get('stripe'): z = sub(p, .04, .42); c.drawPath(z, stroke(f(s['band']), 1.7))
        c.drawPath(ft, stroke(f(s['boot']), min(W_ * 1.05 + 1.2, 5.6)))
    out = []
    def arm(i, f):
        a = (sh[0] + nx[0] * w * (.62 if i == 0 else -.38), sh[1] + nx[1] * w * (.62 if i == 0 else -.38) + 3.4); a = (a[0], a[1] + (.8 if s.get('muscle') else 0)); j, e = ik(a, (a[0] + hands[i][0], a[1] + hands[i][1]), s['al'], s['al'], elbow[i]); p = limb_path(a, j, e, s['aw'] * 1.5); W_ = s['aw']
        up = pth([a, (a[0] + (j[0] - a[0]) * .55, a[1] + (j[1] - a[1]) * .55)]) if W_ > 4.5 and not hood else None   # upper arm of the strong ones is a little thicker
        c.drawPath(p, stroke(INK, W_ + 2 * o)); up and c.drawPath(up, stroke(INK, W_ * 1.28 + 2 * o)); c.drawPath(p, stroke(f(SKIN), W_)); up and c.drawPath(up, stroke(f(SKIN), W_ * 1.28))
        if up and s.get('muscle'): n = (-(j[1] - a[1]) / s['al'], (j[0] - a[0]) / s['al']); c.drawPath(smooth([(a[0] + (j[0] - a[0]) * k + n[0] * q * W_, a[1] + (j[1] - a[1]) * k + n[1] * q * W_) for k, q in ((.18, -.34), (.40, -.10), (.50, .30))], False), stroke(f((118, 122, 138)), 1.0, 170))
        if s.get('shirt') or hood: z = p if hood else sub(p, 0, .42); c.drawPath(z, stroke(INK, W_ * 1.3 + 2 * o)) ; c.drawPath(z, stroke(f(s['top'] if not hood else (70, 76, 92)), W_ * 1.3))
        if s['glove'] or wrap: glove(c, s, j, e, o, f, wrap)
        if phone and i == 1: rr = skia.RRect.MakeRectXY(skia.Rect(e[0] - 1.6, e[1] - 6.5, e[0] + 1.8, e[1] + 1), .8, .8); c.drawRRect(rr, stroke(INK, 2 * o)); c.drawRRect(rr, fill((196, 226, 255)))
        out.append(e)
    arm(0, far); leg(0, far); leg(1, near)
    nk = 3.0 if not s.get('muscle') else 6.4; c.drawPath(pth([P(.96, 0), hd]), stroke(INK, nk + 2 * o)); c.drawPath(pth([P(.96, 0), hd]), stroke(mix(SKIN, (150, 155, 170), .25), nk))
    if s.get('muscle'):
        pts = [P(1.04, -2.6), P(1.04, 2.8), P(.96, w * .74), P(.80, w * .98), P(.56, w * .84), P(.26, wa * .98), P(-.02, wa), P(-.02, -wa), P(.26, -wa * .95), P(.56, -w * .84), P(.80, -w * .96), P(.96, -w * .72)]
    else: pts = [P(1.04, -2.4), P(1.04, 2.2), P(.90, w), P(.55, (w + wa) / 2), P(.0, wa), P(-.04, 0), P(.0, -wa), P(.55, -(w + wa) / 2), P(.90, -w)]
    t = smooth(pts); v = s['top'] if not hood else (70, 76, 92); v = v or SKIN; c.drawPath(t, stroke(INK, 2 * o)); c.drawPath(t, grad(P(.5, -w * 1.1), P(.5, w * 1.1), [C(dark(v, .70)), C(v), C(mix(v, (255, 255, 255), .12))], [0, .5, 1]))
    c.save(); c.clipPath(t, doAntiAlias=True); ln = (118, 122, 138)
    if s.get('muscle') and not hood:
        for q in ([P(.90, .8), P(.66, 1.2), P(.60, w * .45), P(.70, w * .92)], [P(.90, .8), P(.66, .2), P(.60, -w * .36), P(.70, -w * .78)], [P(.60, 1.0), P(.30, 1.0), P(.06, .8)], [P(.44, -wa * .55), P(.42, 1), P(.44, wa * .62)], [P(.26, -wa * .55), P(.24, 1), P(.26, wa * .62)]): c.drawPath(smooth(q, False), stroke(ln, 1.0, 190))
    if s.get('torn') and not hood:
        c.drawPath(smooth([P(.98, -w * .1), P(.80, w * .2), P(.98, w * .62), P(1.2, w * .2)]), fill(SKIN)); c.drawPath(smooth([P(.98, -w * .1), P(.80, w * .2), P(.98, w * .62)], False), stroke(dark(v, .5), .8))
        for f0, n0, k in ((.42, w * .3, 1), (.22, -w * .45, .8)): q = pth([P(f0, n0 - 1.6 * k), P(f0 + .07 * k, n0), P(f0 + .01, n0 + 1.8 * k), P(f0 - .06 * k, n0 + .3)], True); c.drawPath(q, stroke(dark(v, .45), .9)); c.drawPath(q, fill(mix(SKIN, v, .15)))
        c.drawPath(smooth([P(.62, -w * .8), P(.52, -w * .2), P(.56, w * .1)], False), stroke(dark(v, .6), .7, 170))
    c.restore(); b0, b1 = P(-.02, -wa * 1.04), P(-.02, wa * 1.04)
    if not s.get('long'): c.drawPath(pth([b0, b1]), stroke(INK, 4.4 + 2 * o)); c.drawPath(pth([b0, b1]), stroke(s['band'], 4.4))
    if hook: hook(c, sh, hd)
    p = skia.Path().addCircle(*hd, r); c.drawPath(p, stroke(INK, 2 * o)); q = math.radians(tilt - 53); c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((hd[0] + r * .5 * math.cos(q), hd[1] + r * .5 * math.sin(q)), r * 1.75, [C((255, 255, 254)), C((240, 240, 240)), C((178, 182, 196))], [0, .5, 1])))
    if hood:
        c.save(); c.translate(*hd); c.rotate(tilt); g = skia.Path(); g.moveTo(r * .55, -r * 1.02); g.cubicTo(-r * .5, -r * 1.55, -r * 1.55, -r * .7, -r * 1.25, r * .5); g.cubicTo(-r * 1.1, r * 1.15, -r * .3, r * 1.25, r * .1, r * 1.1); g.cubicTo(-r * .45, r * .5, -r * .3, -r * .6, r * .55, -r * 1.02); g.close(); inked(c, g, (70, 76, 92), o); c.restore()
    arm(1, near); c.restore(); T = lambda q: (x + face * u * q[0], y + u * q[1]); return (*T(hd), r * u), T(out[1]), T(out[0])


GUARD = dict(hands=((14, -5), (12, -3)), elbow=(1, 1), feet=((-11, 0), (10, 0)), hipo=(0, 2.5), lean=6)
KNEEL = dict(hipo=(-12, 23.5), lean=26, hands=((6, 26), (12, 20)), elbow=(1, 1), feet=((-32, 0), (13, 0)), toes=(62, 0), tilt=20, hoff=(1.5, 1.5))
LAUGH = dict(hands=((7, 17), (9, 19)), elbow=(1, 1), lean=-13, tilt=-34, hoff=(-1.6, .6), feet=((-6, 0), (7, 0)))
BEND = dict(hands=((6, 20), (13, 23)), elbow=(1, 1), lean=30, tilt=10, hoff=(1, 1), hipo=(-4, 3), feet=((-7, 0), (6, 0)))   # holding the belly, head thrown back
POINT = dict(hands=((27, -3), (5, 20)), elbow=(1, 1), lean=-6, tilt=-14)


def sheet():
    s = surf(); c = s.getCanvas(); c.drawPaint(grad((0, 0), (0, H), [C((26, 24, 40)), C((74, 38, 44)), C((24, 20, 32))])); c.drawImage(painterly(s.makeImageSnapshot(), 2, jit=5), 0, 0); glow(c, 540, 420, 620, (255, 220, 170), 70); f = skia.Font(BOLD, 32); g = skia.Font(CAP, 23)
    def name(x, y, a, b): c.drawString(a, x - f.measureText(a) / 2, y, f, fill((255, 255, 255))); c.drawString(b, x - g.measureText(b) / 2, y + 34, g, fill((226, 204, 196)))
    def small(x, y, a): c.drawString(a, x - g.measureText(a) / 2, y, g, fill((226, 204, 196)))
    for y in (810, 1330, 1770): c.drawOval(skia.Rect(50, y - 14, 1030, y + 18), fill((8, 6, 14), 140, 14))
    f0 = skia.Font(BOLD, 40); c.drawString('THEN THE BELL RANG', 60, 92, f0, fill((255, 255, 255)))
    boxer(c, 'hero', 250, 810, 480, hands=((3, 25), (0, 26)), elbow=(1, 1), tilt=8, feet=((-5, 0), (6, 0))); boxer(c, 'champ', 730, 810, 670, face=-1, hands=((9, 23), (2, 25)), elbow=(-1, 1), lean=-3, tilt=6, feet=((-9, 0), (10, 0)))
    name(250, 866, 'HERO', 'torn grey vest, old taped gloves'); name(730, 866, 'CHAMPION', 'gold shorts, black gloves')
    boxer(c, 'hero', 170, 1330, 370, **KNEEL); boxer(c, 'hero2', 400, 1330, 350, wrap=True, **GUARD); boxer(c, 'hero2', 610, 1330, 350, hands=((12, -4), (28, -2)), elbow=(1, 1), lean=14, feet=((-15, 0), (11, 0)), hipo=(1, 3.5)); boxer(c, 'champ', 890, 1330, 390, face=-1, hands=((-9, 17), (22, 2)), elbow=(1, 1), lean=-7, tilt=-12, feet=((-8, 0), (9, 0)))
    for x, n in ((170, 'knocked down'), (395, 'after 1,000 days'), (640, 'the real game'), (890, 'one hand is enough')): small(x, 1384, n)
    boxer(c, 'fan0', 130, 1770, 320, **LAUGH); boxer(c, 'fan1', 330, 1770, 330, **POINT); boxer(c, 'fan2', 560, 1770, 315, face=-1, hands=((3, 24), (18, -8)), elbow=(1, 1), phone=True); boxer(c, 'fan4', 750, 1770, 325, face=-1, **BEND); boxer(c, 'hero2', 935, 1770, 330, hood=True, wrap=True, hands=((-10, 14), (12, 8)), elbow=(-1, -1), lean=12, feet=((-15, -9), (11, 0)), toes=(50, -10), tilt=6)
    small(435, 1826, 'crowd: laughing, pointing, filming'); small(925, 1826, '4:00 AM run'); return s.makeImageSnapshot()


if __name__ == '__main__': sheet().save(sys.argv[1], skia.kPNG)
