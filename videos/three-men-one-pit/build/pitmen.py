"""Cast for "3 Men. 1 Pit. Who Gets Out?": TALENT, MOTIVATION, DISCIPLINE. Same family as the boxing cast (faceless, straight spines, plain limbs),
with rounder light on the limbs, real shoes, fists and clothes.   python3 pitmen.py <sheet.png>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'then-the-bell-rang', 'build'))
from boxers import *

SK = (246, 246, 244)
# units: h/100, as in boxers.py
MEN = {
    'talent': dict(head=9.0, hip=46, tl=28, w=10.4, wa=6.4, aw=5.2, lw=5.6, al=14.4, ll=21.6, top=(236, 172, 40), pants=(36, 42, 66), shoe=(238, 240, 244), sole=(236, 172, 40), sleeve=.44, trim=(255, 244, 214)),
    'motiv': dict(head=10.4, hip=45, tl=27, w=6.9, wa=4.9, aw=3.8, lw=4.2, al=14.2, ll=21.4, top=(44, 128, 196), pants=(30, 32, 44), shoe=(222, 58, 46), sole=(244, 244, 246), sleeve=0, trim=(255, 255, 255)),
    'disc': dict(head=11.2, hip=45, tl=27, w=5.8, wa=4.7, aw=3.4, lw=3.9, al=14.2, ll=21.4, top=(148, 152, 162), pants=(98, 78, 62), shoe=(74, 56, 46), sole=(44, 34, 30), sleeve=.36, trim=(112, 116, 126), long=True),
}
SCARF, BAND = (92, 176, 108), (226, 46, 40)


def sub(p, a, b): m = skia.PathMeasure(p, False); q = skia.Path(); m.getSegment(m.getLength() * a, m.getLength() * b, q, True); return q
def butt(p): p.setStrokeCap(skia.Paint.kButt_Cap); return p
def tube(c, p, w, v, o, cap=True):
    """Limb with outline, shade side and light side."""
    k = (lambda q: q) if cap else butt
    c.drawPath(p, k(stroke(INK, w + 2 * o))); c.drawPath(p, k(stroke(mix(v, (92, 98, 128), .26), w))); c.save(); c.translate(-w * .10, -w * .10); c.drawPath(p, k(stroke(v, w * .70))); c.restore()


def shoe(c, e, ang, s, o, f):
    c.save(); c.translate(*e); c.rotate(ang); g = s['lw'] / 4.2; c.scale(g, g); o = o / g
    up = smooth([(-2.5, -3.0), (-3.2, .2), (-2.6, 1.9), (6.6, 1.9), (7.4, .8), (6.0, -.7), (2.6, -1.9), (1.7, -3.3)]); so = skia.RRect.MakeRectXY(skia.Rect(-3.4, 1.0, 7.8, 2.9), .9, .9)
    c.drawPath(up, stroke(INK, 2 * o)); c.drawRRect(so, stroke(INK, 2 * o)); v = f(s['shoe']); c.drawPath(up, grad((0, -3), (0, 2), [C(mix(v, (255, 255, 255), .22)), C(v), C(dark(v, .72))], [0, .5, 1])); c.drawRRect(so, fill(f(s['sole'])))
    for k in (1.9, 3.1, 4.3): c.drawLine(k, -1.75 + (k - 1.9) * .42, k + .9, -.75 + (k - 1.9) * .34, stroke(f(mix(s['shoe'], (20, 22, 30) if sum(s['shoe']) > 500 else (255, 255, 255), .55)), .45))
    c.restore()


def fist(c, j, e, w, o, v):
    a = math.degrees(math.atan2(e[1] - j[1], e[0] - j[0])); r = w * .60 + .75; c.save(); c.translate(*e); c.rotate(a); p = skia.RRect.MakeRectXY(skia.Rect(-r * .9, -r, r * 1.15, r), r * .8, r * .8); c.drawRRect(p, stroke(INK, 2 * o)); c.drawRRect(p, fill(mix(v, (92, 98, 128), .20))); c.drawOval(skia.Rect(-r * .8, -r * .92, r * .75, r * .42), fill(v))
    c.drawLine(-r * .1, r * .30, r * .72, r * .16, stroke(INK, o * .75, 200)); c.restore()


def headband(c, hd, r, tilt, o, t):
    c.save(); c.translate(*hd); c.rotate(tilt); v = BAND
    for k, (dy, L) in enumerate(((.04, 1.15), (.26, .90))):
        w = .17 * math.sin(t * 9 + k); q = smooth([(-r * .9, -r * .34), (-r * 1.35, -r * (.44 - dy - w)), (-r * (1 + L), -r * (.30 - dy * 2 + w))], False); c.drawPath(q, stroke(INK, r * .21 + 2 * o)); c.drawPath(q, stroke(dark(v, .82), r * .21))
    b = skia.Path(); b.moveTo(-r * 1.2, -r * .56); b.quadTo(0, -r * .32, r * 1.2, -r * .64); b.lineTo(r * 1.2, -r * .28); b.quadTo(0, r * .04, -r * 1.2, -r * .20); b.close()
    c.save(); c.clipPath(skia.Path().addCircle(0, 0, r + o), doAntiAlias=True); c.drawPath(b, stroke(INK, 2 * o)); c.drawPath(b, grad((-r, 0), (r, 0), [C(dark(v, .6)), C(v), C(mix(v, (255, 255, 255), .25))], [0, .55, 1])); c.restore()
    c.drawCircle(-r * .93, -r * .37, r * .15 + o, fill(INK)); c.drawCircle(-r * .93, -r * .37, r * .15, fill(v)); c.restore()


def stone(c, x, y, s, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); o = max(.7, s * .09); p = pth([(-s * .75, -s * .38), (-s * .1, -s * .64), (s * .75, -s * .44), (s * 1.6, s * .05), (s * .55, s * .50), (-s * .5, s * .54)], True)
    c.drawPath(p, stroke(INK, 2 * o)); c.drawPath(p, grad((0, -s * .6), (0, s * .5), [C((222, 230, 242)), C((146, 156, 176)), C((82, 90, 112))], [0, .5, 1])); c.drawPath(pth([(-s * .1, -s * .62), (s * .2, -s * .05), (s * 1.6, s * .05)]), stroke((244, 248, 255), o * .8)); c.drawPath(pth([(s * .2, -s * .05), (-s * .5, s * .52)]), stroke((82, 90, 112), o * .7)); c.restore()


def man(c, ch, x, y, h, t=0.0, tool=True, ang=20, mud=0.0, rot=0.0, hipo=(0, 0), lean=0, hands=((-3, 26), (4, 26)), feet=((-5, 0), (5, 0)), tilt=0, face=1, hoff=(0, 0), elbow=(1, 1), knee=(-1, -1), toes=(0, 0), band=True):
    """hands (far, near) relative to the shoulder, feet (far, near) relative to x and the ground. The spine is always straight. Returns (head x, y, r), near fist, far fist in the caller's coordinates."""
    s = MEN[ch]; u = h / 100; o = max(2.0, u * .74) / u; m0 = c.getTotalMatrix(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(face * u, u); m1 = c.getTotalMatrix()
    hip = (hipo[0], -s['hip'] + hipo[1]); L = math.radians(lean); S_, C_ = math.sin(L), math.cos(L); sh = (hip[0] + s['tl'] * S_, hip[1] - s['tl'] * C_); w, wa, r = s['w'], s['wa'], s['head']
    Q = lambda f, n: (hip[0] + S_ * s['tl'] * f + C_ * n, hip[1] - C_ * s['tl'] * f + S_ * n); hd = (sh[0] + (r * .80 + 1.4) * math.sin(L * 1.15) + hoff[0], sh[1] - (r * .92 + 1.4) * math.cos(L * 1.15) + hoff[1]); far = lambda v: mix(dark(v, .70), (60, 66, 96), .12); near = lambda v: v
    big_ = ch == 'talent'; R = random.Random(5)
    def leg(i, f):
        a = (hip[0] + (-1 if i == 0 else 1) * wa * .42, hip[1] + .5); k, e = ik(a, (feet[i][0], feet[i][1] - 2.9 * s['lw'] / 4.2), s['ll'], s['ll'], knee[i]); p = limb_path(a, k, e, s['lw'] * 1.6); W_ = s['lw']; tube(c, p, W_, f(SK), o)
        if s.get('long'):
            tube(c, sub(p, 0, .86), W_ * 1.30, f(s['pants']), o, False); z = sub(p, .82, .90); c.drawPath(z, butt(stroke(INK, W_ * 1.55 + 2 * o))); c.drawPath(z, butt(stroke(f(mix(s['pants'], (255, 255, 255), .20)), W_ * 1.55)))
            if i == 1: q = sub(p, .40, .52); c.drawPath(q, butt(stroke(f((132, 104, 78)), W_ * .95))); c.drawPath(q, butt(stroke(INK, W_ * .95, 60)))   # knee patch
        else:
            z = sub(p, .74, .92); c.drawPath(z, butt(stroke(INK, W_ * 1.12 + 2 * o))); c.drawPath(z, butt(stroke(f((250, 250, 252)), W_ * 1.12))); c.drawPath(sub(p, .77, .795), butt(stroke(f(s['sole'] if big_ else s['shoe']), W_ * 1.12)))   # sock with a stripe
            bw = W_ * 1.62 + 1.4; tube(c, sub(p, 0, .43), bw, f(s['pants']), o, False); q = sub(p, .405, .43); c.drawPath(q, butt(stroke(f(s['trim']), bw))); c.drawPath(sub(p, .432, .444), butt(stroke(INK, bw + 2 * o)))
            c.drawPath(sub(p, .05, .40), stroke(f(s['trim']), .9, 215))
        if mud > 0:
            for _ in range(int(7 * mud)): q = sub(p, *(lambda z: (z, z + .02))(R.uniform(.35, .95))); c.drawPath(q, stroke((66, 48, 36), W_ * R.uniform(.35, .8), 220))
        shoe(c, e, toes[i], s, o, f)
    out = []
    def arm(i, f):
        n = w * (.60 if i == 0 else -.36); a = (sh[0] + C_ * n - S_ * 3.6, sh[1] + S_ * n + C_ * 3.6); j, e = ik(a, (a[0] + hands[i][0], a[1] + hands[i][1]), s['al'], s['al'], elbow[i]); p = limb_path(a, j, e, s['aw'] * 1.5); W_ = s['aw']
        tube(c, p, W_, f(SK), o)
        if big_: q = sub(p, .0, .46); tube(c, q, W_ * 1.24, f(SK), o)
        if s['sleeve']:
            q = sub(p, 0, s['sleeve']); tube(c, q, W_ * (1.62 if big_ else 1.75), f(s['top']), o); z = sub(p, s['sleeve'] - .035, s['sleeve'] + .012); c.drawPath(z, butt(stroke(f(s['trim']), W_ * (1.62 if big_ else 1.75)))); c.drawPath(sub(p, s['sleeve'] + .012, s['sleeve'] + .03), butt(stroke(INK, W_ * 1.62 + 2 * o)))
        if big_ or ch == 'motiv': z = sub(p, .80, .89); c.drawPath(z, butt(stroke(INK, W_ * 1.18 + 2 * o))); c.drawPath(z, butt(stroke(f(s['top'] if big_ else BAND), W_ * 1.18)))   # wristband
        else:
            z = sub(p, .74, .92); c.drawPath(z, butt(stroke(INK, W_ * 1.14 + 1.6 * o))); c.drawPath(z, butt(stroke(f((222, 214, 198)), W_ * 1.14))); [c.drawPath(sub(p, q, q + .010), butt(stroke(f((150, 138, 120)), W_ * 1.14))) for q in (.78, .83, .88)]   # cloth wrap
        if ch == 'disc' and tool and i == 1: stone(c, e[0] + 1.6, e[1], 5.4, ang)
        fist(c, j, e, W_, o, f(SK)); mud > .5 and [c.drawCircle(e[0] + R.uniform(-1.5, 1.5), e[1] + R.uniform(-1.5, 1.5), R.uniform(.4, .8), fill((66, 48, 36), 220)) for _ in range(4)]; out.append(e)
    if ch == 'disc':   # scarf tail behind
        for k, (dx, dy) in enumerate(((9.5, 3.5), (7.5, 8.0))): b = Q(1.0, -1.5); z = 1.6 * math.sin(t * 5 + k); q = smooth([b, (b[0] - dx * .5, b[1] + dy * .3 - z * .5), (b[0] - dx, b[1] + dy + z)], False); c.drawPath(q, stroke(INK, 3.0 + 2 * o)); c.drawPath(q, stroke(dark(SCARF, .74), 3.0))
    arm(0, far); leg(0, far); leg(1, near); nk = 3.4 if not big_ else 6.2; tube(c, pth([Q(.96, 0), hd]), nk, mix(SK, (150, 155, 170), .25), o)
    if big_: pts = [Q(1.05, -2.8), Q(1.05, 3.0), Q(.96, w * .76), Q(.80, w), Q(.55, w * .84), Q(.24, wa * 1.0), Q(-.05, wa * 1.04), Q(-.05, -wa * 1.04), Q(.24, -wa * .98), Q(.55, -w * .86), Q(.80, -w * .98), Q(.96, -w * .74)]
    else: pts = [Q(1.04, -2.6), Q(1.04, 2.4), Q(.92, w), Q(.55, (w + wa) / 2 + .1), Q(.02, wa * 1.06), Q(-.06, 0), Q(.02, -wa * 1.06), Q(.55, -(w + wa) / 2 - .1), Q(.92, -w)]
    b = smooth(pts); v = s['top']; c.drawPath(b, stroke(INK, 2 * o)); c.drawPath(b, grad(Q(.5, -w * 1.1), Q(.5, w * 1.1), [C(mix(v, (255, 255, 255), .22)), C(v), C(dark(v, .62))], [0, .45, 1])); c.save(); c.clipPath(b, doAntiAlias=True); ln = dark(v, .55)
    for q in ([Q(.80, w * .9), Q(.62, w * .35), Q(.56, w * .05)], [Q(.30, -wa), Q(.22, -wa * .2), Q(.26, wa * .3)], [Q(.12, wa), Q(.08, wa * .3), Q(.12, -.4)]): c.drawPath(smooth(q, False), stroke(ln, .75, 150))   # folds
    if big_:
        c.drawPath(pth([Q(.93, -w * 1.1), Q(.93, w * 1.1)]), stroke(s['trim'], .9, 0)); c.drawPath(smooth([Q(1.06, -3.4), Q(.90, .4), Q(1.06, 4.0)], False), stroke(s['trim'], 1.7)); f = skia.Font(BOLD, 13.5); q = Q(.50, .6); c.save(); c.translate(*q); c.rotate(lean); c.scale(face, 1); g = f.measureText('1'); c.drawString('1', -g / 2, 5, f, stroke(dark(v, .45), 1.6)); c.drawString('1', -g / 2, 5, f, fill((255, 250, 236))); c.restore()
    elif ch == 'motiv': c.drawPath(smooth([Q(1.08, -3.0), Q(.84, .3), Q(1.08, 3.4)]), fill(SK)); c.drawPath(smooth([Q(1.08, -3.2), Q(.84, .3), Q(1.08, 3.6)], False), stroke(s['trim'], 1.2)); q = [Q(.62, .8), Q(.42, -1.7), Q(.46, .5), Q(.24, -.6), Q(.52, 2.7), Q(.47, .7)]; c.drawPath(pth(q, True), stroke(dark(v, .5), 1.1)); c.drawPath(pth(q, True), fill((255, 214, 70)))   # lightning
    else:
        for f0, n0, k in ((.36, w * .35, 1), (.62, -w * .45, .8)): q = pth([Q(f0 - .06 * k, n0 - 1.9 * k), Q(f0 + .02, n0 - .6), Q(f0 + .07 * k, n0 + 1.4 * k), Q(f0 - .01, n0 + .7), Q(f0 - .07 * k, n0 + 1.1)], True); c.drawPath(q, stroke(dark(v, .45), .9)); c.drawPath(q, fill(mix(SK, v, .22)))
    for _ in range(int(9 * mud)): q = Q(R.uniform(0, .8), R.uniform(-wa, wa)); c.drawOval(skia.Rect.MakeXYWH(q[0], q[1], R.uniform(1, 3.4), R.uniform(.8, 2)), fill((66, 48, 36), 215))
    c.restore()
    if ch == 'disc':   # ragged hem, rope belt, scarf
        z = pth([Q(.03, -wa * 1.05), Q(.03, wa * 1.05)]); c.drawPath(z, stroke(INK, 1.7 + 2 * o)); c.drawPath(z, stroke((206, 178, 128), 1.7)); q = Q(.03, wa * .5); c.drawPath(pth([q, (q[0] + .8, q[1] + 4.2)]), stroke(INK, 1.1 + 1.6 * o)); c.drawPath(pth([q, (q[0] + .8, q[1] + 4.2)]), stroke((206, 178, 128), 1.1))
        z = smooth([Q(1.03, -4.4), Q(.93, 0), Q(1.03, 4.6)], False); c.drawPath(z, stroke(INK, 4.4 + 2 * o)); c.drawPath(z, stroke(dark(SCARF, .80), 4.4)); c.save(); c.translate(-.4, -.6); c.drawPath(z, stroke(SCARF, 2.6)); c.restore()
    else: z = pth([Q(-.02, -wa * 1.0), Q(-.02, wa * 1.0)]); c.drawPath(z, stroke(INK, 3.0 + 2 * o)); c.drawPath(z, stroke(s['trim'] if big_ else (44, 48, 64), 3.0))
    p = skia.Path().addCircle(*hd, r); c.drawPath(p, stroke(INK, 2 * o)); g = -53 + tilt * .4 if face > 0 else -127 - tilt * .4; q = math.radians(g - rot * face); c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((hd[0] + r * .5 * math.cos(q), hd[1] + r * .5 * math.sin(q)), r * 1.75, [C((255, 255, 254)), C((242, 242, 243)), C((168, 174, 194))], [0, .5, 1])))
    if ch == 'motiv' and band: headband(c, hd, r, tilt, o, t)
    if mud > .5: [c.drawOval(skia.Rect.MakeXYWH(hd[0] + r * a, hd[1] + r * b, r * k, r * k * .7), fill((66, 48, 36), 190)) for a, b, k in ((-.72, .30, .26), (-.42, .56, .16))]
    arm(1, near); c.restore(); inv = skia.Matrix(); m0.invert(inv); M_ = skia.Matrix.Concat(inv, m1); T = lambda q: (lambda z: (z.x(), z.y()))(M_.mapXY(*q)); return (*T(hd), r * u), T(out[1]), T(out[0])


def step(c, x, y, w=62, d=1, a=1.0):
    """One ledge of the stair, cut into the back wall: lit top, dark front. (x, y) = middle of the top edge."""
    c.drawOval(skia.Rect(x - w * .75, y + 8, x + w * .85, y + 84), fill((8, 10, 22), 120 * a, 12))
    top = pth([(x - w / 2 - 3, y), (x + w / 2 + 3, y), (x + w / 2 - 7, y - 15), (x - w / 2 + 7, y - 15)], True); fr = pth([(x - w / 2 - 3, y), (x + w / 2 + 3, y), (x + w / 2 - 1, y + 27), (x + w * .16, y + 33), (x - w * .20, y + 28), (x - w / 2 + 1, y + 31)], True)
    c.drawPath(fr, stroke(INK, 6, 235 * a)); c.drawPath(top, stroke(INK, 6, 235 * a)); c.drawPath(fr, grad((0, y), (0, y + 40), [C((132, 144, 172), 255 * a), C((54, 60, 86), 255 * a)])); c.drawPath(top, fill((214, 224, 240), 255 * a)); c.drawLine(x - w / 2 + 4, y + 1, x + w / 2 - 4, y + 1, stroke((246, 250, 255), 2.5, 255 * a))


STAND = dict(hands=((3, 25), (0, 26)), elbow=(1, 1), feet=((-5, 0), (6, 0)))
AKIMBO = dict(lean=-4, tilt=-10, hands=((-1, 23), (6, 22)), elbow=(-1, 1), feet=((-9, 0), (10, 0)))
HYPE = dict(hands=((14, -21), (-14, -20)), elbow=(1, -1), feet=((-9, 0), (9, 0)), tilt=-10)
CHOP0 = dict(lean=16, hipo=(-1, 7), hands=((15, 10), (-17, -12)), elbow=(1, -1), feet=((-9, 0), (9, 0)), tilt=14)
CHOP1 = dict(lean=37, hipo=(-3, 15), hands=((11, 18), (15, 21)), elbow=(1, 1), feet=((-9, 0), (9, 0)), tilt=22)
def runp(ph, amp=1.0, lean=16):
    f = lambda a: (16 * amp * math.cos(a), -max(0, math.sin(a)) * 13 * amp); g = lambda a: (14 * math.cos(a), 14 - 7 * abs(math.cos(a))); a, b = ph, ph + math.pi
    return dict(feet=(f(a), f(b)), hands=(g(b), g(a)), elbow=(1, 1), lean=lean, hipo=(0, 1.5 - 2.5 * abs(math.sin(ph))), toes=(26 * max(0, math.sin(a)), 26 * max(0, math.sin(b))), tilt=4)


def sheet():
    s = surf(); c = s.getCanvas(); c.drawPaint(grad((0, 0), (0, H), [C((74, 88, 118)), C((44, 52, 78)), C((20, 22, 36))])); r = random.Random(5)
    for _ in range(60): x, y = r.uniform(-40, W), r.uniform(0, H); q = r.uniform(80, 220); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, q, q * .42), 24, 24), fill(r.choice([(84, 98, 128), (26, 30, 48), (66, 78, 106)]), 90, 9))
    c.drawImage(painterly(s.makeImageSnapshot(), 3, jit=6), 0, 0); glow(c, 540, 60, 760, (214, 232, 255), 110); f = skia.Font(BOLD, 34)
    def name(x, y, a): c.drawString(a, x - f.measureText(a) / 2, y, f, fill((255, 255, 255)))
    for y in (1000, 1700): c.drawOval(skia.Rect(40, y - 14, 1040, y + 18), fill((6, 8, 16), 150, 14))
    man(c, 'talent', 200, 1000, 800, **AKIMBO); man(c, 'motiv', 560, 1000, 690, t=.3, **HYPE); man(c, 'disc', 890, 1000, 600, tilt=7, **STAND); [name(x, 1070, n) for x, n in ((200, 'TALENT'), (560, 'MOTIVATION'), (890, 'DISCIPLINE'))]
    man(c, 'talent', 150, 1660, 440, hands=((9, -24), (15, -23)), feet=((-13, -8), (4, -2)), toes=(48, 40), lean=8, tilt=-22); man(c, 'motiv', 400, 1700, 420, t=.9, **runp(.6)); step(c, 700, 1645, 80); man(c, 'disc', 610, 1700, 400, **CHOP1); man(c, 'disc', 900, 1700, 400, mud=1, **KNEEL)
    return s.makeImageSnapshot()


if __name__ == '__main__': sheet().save(sys.argv[1], skia.kPNG)
