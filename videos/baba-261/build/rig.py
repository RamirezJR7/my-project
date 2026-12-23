"""Stickman sports-drama rig (skia): faceless white-head stickmen, road bike, painterly backgrounds, bloom/grain/vignette.
Design space 1080x1920. Every limb is ONE outline stroke + ONE fill stroke (plain limbs, no joint marks)."""
import math, os, random
import numpy as np, skia

W, H, FPS = 1080, 1920, 30
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
INK = (20, 21, 28)
WHITE = (244, 244, 242)
FONT = '/usr/share/fonts/opentype/inter/'
CAP = skia.Typeface.MakeFromFile(FONT + 'Inter-Medium.otf')
BOLD = skia.Typeface.MakeFromFile(FONT + 'Inter-Bold.otf')


def C(v, a=255): return skia.Color(*[int(max(0, min(255, k))) for k in v[:3]], int(max(0, min(255, a))))
def mix(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))
def fill(v, a=255, blur=0, mode=None):
    p = skia.Paint(AntiAlias=True, Color=C(v, a))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if mode: p.setBlendMode(mode)
    return p
def stroke(v, w, a=255, blur=0, mode=None):
    p = fill(v, a, blur, mode); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); return p
def grad(p0, p1, cols, pos=None, mode=None):
    p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([p0, p1], cols, pos))
    if mode: p.setBlendMode(mode)
    return p
def glow(c, x, y, r, v, a, mode=skia.BlendMode.kScreen):
    p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [C(v, a), C(v, a * .35), C(v, 0)], [0, .35, 1]))
    p.setBlendMode(mode); c.drawCircle(x, y, r, p)
def pth(pts, close=False):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p
def smooth(pts, close=True):
    """Catmull-Rom path through pts."""
    n = len(pts); p = skia.Path(); p.moveTo(*pts[0]); g = lambda i: pts[i % n] if close else pts[max(0, min(n - 1, i))]
    for i in range(n if close else n - 1):
        a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2)
        p.cubicTo(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, d[0], d[1])
    if close: p.close()
    return p
def inked(c, path, col, o, a=255):
    c.drawPath(path, stroke(INK, o * 2)); c.drawPath(path, col if isinstance(col, skia.Paint) else fill(col, a))


def ik(a, b, l1, l2, bend):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1e-6; dd = min(d, (l1 + l2) * .999)
    ex, ey = a[0] + dx / d * dd, a[1] + dy / d * dd
    k = max(-1, min(1, (l1 * l1 + dd * dd - l2 * l2) / (2 * l1 * dd))); th = math.atan2(dy, dx) + bend * math.acos(k)
    return (a[0] + l1 * math.cos(th), a[1] + l1 * math.sin(th)), (ex, ey)


def limb_path(a, j, b, r):
    """a -> joint -> b with a softly rounded joint."""
    def toward(p, q, d):
        L = math.hypot(q[0] - p[0], q[1] - p[1]) or 1; d = min(d, L * .45); return (p[0] + (q[0] - p[0]) / L * d, p[1] + (q[1] - p[1]) / L * d)
    p = skia.Path(); s, e = toward(j, a, r), toward(j, b, r)
    p.moveTo(*a); p.lineTo(*s); p.quadTo(*j, *e); p.lineTo(*b); return p


def limb(c, a, j, b, w, o, col, cover=None, cover_to=0.0, foot=None):
    """One plain limb. cover = second colour (sleeve/shorts) from a, over fraction cover_to of the length."""
    p = limb_path(a, j, b, w * 1.6)
    if foot:
        c.drawPath(pth([b, foot[0]]), stroke(INK, w * 1.25 + 2 * o))
    c.drawPath(p, stroke(INK, w + 2 * o)); c.drawPath(p, stroke(col, w))
    if cover:
        m = skia.PathMeasure(p, False); seg = skia.Path(); m.getSegment(0, m.getLength() * cover_to, seg, True)
        c.drawPath(seg, stroke(INK, w * 1.5 + 2 * o)) if cover_to < .7 else None
        c.drawPath(seg, stroke(cover, w * (1.5 if cover_to < .7 else 1)))
    if foot: c.drawPath(pth([b, foot[0]]), stroke(foot[1], w * 1.25))


CAST = {
    'child':  dict(head=14.5, torso=(150, 172, 194), arm=WHITE, sleeve=((150, 172, 194), .42), leg=WHITE, shorts=((70, 78, 96), .45), shoe=(64, 58, 62), wide=1.0),
    'teen':   dict(head=11.5, torso=(238, 112, 34), arm=WHITE, sleeve=None, leg=WHITE, shorts=((26, 27, 33), .52), shoe=(232, 232, 232), speck=True, wide=1.0),
    'father': dict(head=10.5, torso=(118, 121, 127), arm=(118, 121, 127), sleeve=None, leg=(84, 87, 95), shorts=None, shoe=(44, 42, 46), cap=True, wide=.95, hand=True),
    'mother': dict(head=11.5, torso=(158, 118, 146), arm=WHITE, sleeve=((158, 118, 146), .5), leg=WHITE, shorts=None, shoe=(92, 70, 84), bun=True, dress=True, wide=.95),
    'rival':  dict(head=11.5, torso=(24, 146, 150), arm=WHITE, sleeve=((24, 146, 150), .45), leg=WHITE, shorts=((26, 27, 33), .52), shoe=(232, 232, 232), helmet=True, band=True, wide=1.0),
}
CAST['rival2'] = dict(CAST['rival'], torso=(112, 84, 150), sleeve=((112, 84, 150), .45)); CAST['rival3'] = dict(CAST['rival'], torso=(196, 170, 70), sleeve=((196, 170, 70), .45))
dark = lambda v, k=.80: tuple(x * k for x in v) if v else v


def head(c, ch, x, y, r, o, tilt=0, face=1):
    """Plain white head, NO face. tilt in degrees, + = looking down/forward."""
    s = CAST[ch]; c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(tilt)
    if s.get('bun'):
        inked(c, skia.Path().addCircle(-r * .78, -r * .82, r * .42), (226, 224, 224), o)
    p = skia.Path().addCircle(0, 0, r); c.drawPath(p, stroke(INK, o * 2))
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((r * .3, -r * .4), r * 1.75, [C((255, 255, 254)), C((240, 240, 240)), C((182, 186, 198))], [0, .5, 1])))
    if s.get('cap'):
        dome = skia.Path(); dome.moveTo(-r * 1.08, -r * .22); dome.cubicTo(-r * 1.25, -r * 1.15, -r * .3, -r * 1.42, r * .35, -r * 1.2)
        dome.cubicTo(r * .95, -r * 1.02, r * 1.22, -r * .66, r * 1.12, -r * .42); dome.cubicTo(r * .4, -r * .62, -r * .4, -r * .5, -r * 1.08, -r * .22); dome.close()
        inked(c, dome, grad((0, -r * 1.4), (0, -r * .3), [C((92, 95, 103)), C((56, 58, 66))]), o)
        brim = skia.Path(); brim.moveTo(r * .55, -r * .62); brim.cubicTo(r * 1.1, -r * .66, r * 1.55, -r * .5, r * 1.66, -r * .26); brim.cubicTo(r * 1.3, -r * .36, r * .9, -r * .42, r * .5, -r * .42); brim.close()
        inked(c, brim, (50, 52, 60), o * .85)
        c.drawPath(smooth([(-r * .7, -r * .62), (-r * .1, -r * .86), (r * .75, -r * .7)], False), stroke((40, 42, 48), o * .5, 170))
    if s.get('helmet'):
        h = skia.Path(); h.moveTo(-r * 1.28, -r * .02); h.cubicTo(-r * 1.35, -r * 1.05, -r * .4, -r * 1.45, r * .35, -r * 1.3)
        h.cubicTo(r * 1.0, -r * 1.15, r * 1.25, -r * .6, r * 1.14, -r * .34); h.cubicTo(r * .4, -r * .5, -r * .5, -r * .42, -r * 1.28, -r * .02); h.close()
        inked(c, h, grad((0, -r * 1.4), (0, 0), [C((52, 190, 190)), C((14, 112, 120))]), o)
        for a, b in (((-r * .95, -r * .55), (-r * .2, -r * 1.05)), ((-r * .45, -r * .55), (r * .35, -r * 1.0)), ((r * .15, -r * .58), (r * .8, -r * .85))):
            c.drawPath(pth([a, b]), stroke((8, 62, 70), r * .13))
    c.restore()


def torso(c, ch, hip, sh, u, o, back=0.0):
    """Tapered shirt from shoulder to hip; back = how much the spine is rounded."""
    s = CAST[ch]; dx, dy = sh[0] - hip[0], sh[1] - hip[1]; L = math.hypot(dx, dy); tx, ty = dx / L, dy / L; nx, ny = -ty, tx  # n = right of the spine (front when facing right)
    P = lambda f, n: (hip[0] + dx * f + nx * n * u * s['wide'], hip[1] + dy * f + ny * n * u * s['wide'])
    b = back * 9
    if s.get('dress'):
        pts = [P(1.03, -3.5), P(1.05, 2.5), P(.8, 6.6), P(.3, 5.6), P(-.55, 10.5), P(-1.02, 13), P(-1.06, 0), P(-1.02, -12), P(-.5, -10), P(.3, -5.6), P(.78, -6.8)]
    else:
        pts = [P(1.03, -2.5), P(1.05, 2.0), P(.86, 6.0), P(.45, 5.4), P(.06, 5.0), P(-.06, 3.6), P(-.06, -3.8), P(.06, -5.1), P(.45, -5.5 - b), P(.86, -5.9 - b * .8)]
    p = smooth(pts); cc = s['torso']
    if not s.get('dress'):
        pv = skia.Path().addCircle(*P(.0, -.2), 4.5 * u); inked(c, pv, s['shorts'][0] if s['shorts'] else s['leg'], o)
    c.drawPath(p, stroke(INK, o * 2)); c.drawPath(p, grad(P(.5, -9), P(.5, 9), [C(dark(cc, .72)), C(cc), C(mix(cc, (255, 255, 255), .14))], [0, .55, 1]))
    c.save(); c.clipPath(p, doAntiAlias=True)
    if s.get('speck'):
        rnd = random.Random(26)
        for _ in range(46):
            q = P(rnd.uniform(-.05, 1.0), rnd.uniform(-9, 7)); c.drawCircle(*q, u * rnd.uniform(.28, .62), fill((255, 246, 232), 235))
    if s.get('band'):
        c.drawPath(pth([P(.78, -20), P(.78, 20), P(.42, 20), P(.42, -20)], True), fill((240, 243, 243)))
    if s.get('dress'):
        ap = smooth([P(.62, 1.0), P(.62, 6.2), P(.25, 7), P(-.35, 11), P(-.82, 13), P(-.86, 3), P(-.4, 1.5), P(.2, .4)])
        c.drawPath(ap, stroke(INK, o * 1.2)); c.drawPath(ap, fill((243, 241, 236))); c.drawPath(pth([P(.24, -8), P(.2, 8)]), stroke((228, 225, 218), u * 1.8))
    if ch == 'father':
        c.drawPath(pth([P(1, 3.2), P(-.05, 3.0)]), stroke((66, 68, 74), o * .55, 190)); c.drawPath(pth([P(.72, .2), P(.72, 2.4), P(.55, 2.4), P(.55, .2)], True), stroke((66, 68, 74), o * .5, 190))
    for f, n0, n1 in ((.30, -5, -1.5), (.16, -5, .5)):
        c.drawPath(smooth([P(f, n0), P(f - .04, (n0 + n1) / 2), P(f + .01, n1)], False), stroke(dark(cc, .55), o * .55, 150))
    c.restore()


def person(c, ch, x, y, h, hipo=(0, 0), lean=0, hands=((-3, 26), (5, 26)), feet=((-5, 0), (5, 0)), tilt=0, face=1, back=.15, hoff=(0, 0),
           elbow=(1, 1), knee=(-1, -1), hook=None, toes=(0, 0)):
    """Standing/kneeling figure. y = ground. hands: (far, near) relative to the shoulder; feet: (far, near) relative to x,ground; units = h/100."""
    s = CAST[ch]; u = h / 100; o = max(2.2, u * .78); kid = ch == 'child'; hipH, tl = (36, 24) if kid else (45, 27)
    aw, lw = (3.6, 4.0) if kid else (2.9, 3.3); al = 12.5 if kid else 14.5; ll = hipH * (.466 if kid else .474)
    c.save(); c.translate(x, y); c.scale(face * u, u); o /= u; uu = 1
    hip = (hipo[0], -hipH + hipo[1]); L = math.radians(lean); sh = (hip[0] + tl * math.sin(L), hip[1] - tl * math.cos(L))
    r = s['head']; hd = (sh[0] + (r * .72 + 1.2) * math.sin(L * 1.25) + hoff[0], sh[1] - (r * .92 + 1.2) * math.cos(L * 1.25) + hoff[1])
    def leg(i, f):
        a = (hip[0] + (-1.6 if i == 0 else 1.4), hip[1] + 1); ft = (feet[i][0], feet[i][1] - 2.6); k, e = ik(a, ft, ll, ll, knee[i]); ta = math.radians(toes[i])
        toe = (e[0] + 4.6 * math.cos(ta), e[1] + 1.2 + 4.6 * math.sin(ta)); sc = s['shorts']
        limb(c, a, k, e, lw, o, f(s['leg']), f(sc[0]) if sc else None, sc[1] if sc else 0, foot=(toe, f(s['shoe'])))
    def arm(i, f):
        a = (sh[0] + (-1.5 if i == 0 else .5), sh[1] + 3.2); t = (a[0] + hands[i][0], a[1] + hands[i][1]); j, e = ik(a, t, al, al, elbow[i]); sl = s['sleeve']
        limb(c, a, j, e, aw, o, f(s['arm']), f(sl[0]) if sl else None, sl[1] if sl else 0)
        if s.get('hand'): inked(c, skia.Path().addCircle(*e, aw * .72), f(WHITE), o)
        return e
    far = lambda v: dark(v, .74); near = lambda v: v
    arm(0, far); leg(0, far); leg(1, near); c.drawPath(pth([sh, (hd[0], hd[1])]), stroke(INK, 3 + 2 * o)); c.drawPath(pth([sh, hd]), stroke(WHITE, 3))
    torso(c, ch, hip, sh, uu, o, back); head(c, ch, hd[0], hd[1], r, o, tilt)
    if hook: hook(c, sh, hd)
    e = arm(1, near); c.restore()
    return (x + face * u * hd[0], y + u * hd[1], r * u), (x + face * u * e[0], y + u * e[1])


BIKES = {'son': ((146, 58, 40), (206, 112, 82)), 'rival': ((232, 236, 238), (255, 255, 255)), 'plain': ((146, 58, 40), (206, 112, 82))}


def wheel(c, x, y, R, rot, spin, o):
    c.drawCircle(x, y, R * .955, stroke(INK, R * .15)); c.drawCircle(x, y, R * .86, stroke((150, 156, 168), R * .045))
    n = 14; a = 70 if spin else 200
    if spin: c.drawCircle(x, y, R * .84, fill((190, 200, 220), 26))
    for g in range(3 if spin else 1):
        for i in range(n):
            t = rot + i * 2 * math.pi / n - g * .07; c.drawLine(x, y, x + R * .85 * math.cos(t), y + R * .85 * math.sin(t), stroke((186, 194, 208), R * .014, a / (g + 1)))
    c.drawCircle(x, y, R * .085, fill(INK)); c.drawCircle(x, y, R * .045, fill((170, 176, 186)))


def bike(c, x, y, R, kind='son', rot=0.0, crank=0.0, spin=False, part='all', plate=True):
    """Road bike, side view facing right; (x, y) = rear wheel contact point. part: far (far crank) / main."""
    base, hi = BIKES[kind]; o = max(2.0, R * .024); q = lambda a, b: (x + a * R, y + b * R)
    RA, FA, BB, SD, HL, HT = q(0, -1), q(2.91, -1), q(1.17, -.80), q(.60, -2.62), q(2.50, -2.02), q(2.38, -2.42)
    st = (BB[0] + (SD[0] - BB[0]) * .80, BB[1] + (SD[1] - BB[1]) * .80); sp = (BB[0] + (SD[0] - BB[0]) * .97, BB[1] + (SD[1] - BB[1]) * .97)
    def tube(a, b, w, v=base):
        c.drawPath(pth([a, b]), stroke(INK, w * R + 2 * o)); c.drawPath(pth([a, b]), stroke(v, w * R))
        n = (0, -w * R * .22); c.drawPath(pth([(a[0], a[1] + n[1]), (b[0], b[1] + n[1])]), stroke(hi, w * R * .22, 170))
    ped = lambda k: (BB[0] + .5 * R * math.cos(crank + k * math.pi), BB[1] + .5 * R * math.sin(crank + k * math.pi))
    def cr(k, v):
        p = ped(k); c.drawPath(pth([BB, p]), stroke(INK, .07 * R + 2 * o)); c.drawPath(pth([BB, p]), stroke(v, .07 * R)); c.drawPath(pth([(p[0] - .12 * R, p[1]), (p[0] + .13 * R, p[1])]), stroke(INK, .1 * R))
    if part in ('all', 'far'): cr(1, (108, 112, 122))
    if part == 'far': return dict(ped=(ped(1), ped(0)), hood=q(2.93, -2.62), saddle=SD, drop=q(2.9, -2.2))
    wheel(c, *RA, R, rot, spin, o); wheel(c, *FA, R, rot + .2, spin, o)
    tube(RA, BB, .055); tube(RA, st, .05); tube(st, sp, .06, (60, 62, 70)); tube(BB, st, .10); tube(BB, HL, .125); tube(st, HT, .095); tube(HT, HL, .13)
    fk = skia.Path(); fk.moveTo(*HL); fk.quadTo(*q(2.70, -1.5), *FA); c.drawPath(fk, stroke(INK, .075 * R + 2 * o)); c.drawPath(fk, stroke(base, .075 * R))
    c.drawPath(smooth([q(.26, -2.70), q(.48, -2.66), q(.80, -2.64), q(1.0, -2.60)], False), stroke(INK, .13 * R)); c.drawPath(smooth([q(.28, -2.735), q(.48, -2.70), q(.72, -2.675)], False), stroke((92, 74, 66), .045 * R))
    c.drawPath(pth([HT, q(2.33, -2.60), q(2.66, -2.68)]), stroke(INK, .10 * R))
    bar = skia.Path(); bar.moveTo(*q(2.62, -2.68)); bar.lineTo(*q(2.86, -2.68)); bar.cubicTo(*q(3.12, -2.68), *q(3.12, -2.24), *q(2.74, -2.20)); c.drawPath(bar, stroke(INK, .10 * R)); c.drawPath(bar, stroke((78, 82, 92), .04 * R))
    c.drawPath(smooth([q(2.90, -2.70), q(3.0, -2.86), q(3.03, -2.6), q(3.02, -2.38)], False), stroke(INK, .07 * R))
    c.drawPath(pth([RA, BB]), stroke((52, 54, 62), .16 * R)) if False else None
    c.drawLine(RA[0], RA[1] - .12 * R, BB[0], BB[1] - .21 * R, stroke((60, 62, 70), .028 * R)); c.drawLine(RA[0], RA[1] + .12 * R, BB[0], BB[1] + .21 * R, stroke((60, 62, 70), .028 * R))
    c.drawCircle(*BB, .215 * R, stroke(INK, .055 * R)); c.drawCircle(*BB, .215 * R, stroke((168, 174, 186), .02 * R)); c.drawCircle(*RA, .12 * R, stroke((120, 124, 134), .03 * R))
    cr(0, (196, 200, 210))
    if kind == 'son' and plate:
        c.save(); c.translate(*q(2.60, -2.20)); c.rotate(3); w, h = .70 * R, .43 * R; rr = skia.RRect.MakeRectXY(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), .05 * R, .05 * R)
        c.drawRRect(rr, stroke(INK, 2.4 * o)); c.drawRRect(rr, fill((248, 247, 242))); f = skia.Font(BOLD, .36 * R); tw = f.measureText('261'); c.drawString('261', -tw / 2, .13 * R, f, fill(INK)); c.restore()
    return dict(ped=(ped(1), ped(0)), hood=q(2.93, -2.62), saddle=SD, drop=q(2.9, -2.2))


def rider(c, ch, x, y, R, t=0.0, cad=1.5, speed=9.0, lean=0.0, stand=0.0, spin=True, plate=True, arms=0.0):
    """Cyclist: legs by IK on the pedals, torso bobbing with the stroke. stand 0..1 = out of the saddle."""
    s = CAST[ch]; o = max(2.4, R * .035); crank = t * cad * 2 * math.pi; rot = t * speed; sw = math.sin(crank) * stand * 3.2
    c.save(); c.translate(x + 1.45 * R, y); c.rotate(lean + sw); c.translate(-x - 1.45 * R, -y)
    kind = 'rival' if ch.startswith('rival') else 'son'; B = bike(c, x, y, R, kind, rot, crank, spin, 'far')
    q = lambda a, b: (x + a * R, y + b * R); bob = .035 * math.sin(2 * crank)
    hip = q(.66 + .62 * stand, -2.92 - .28 * stand + bob * .6 + .05 * stand * math.sin(2 * crank)); sh = q(1.78 + .42 * stand, -3.92 - .10 * stand + bob); hr = .48 * R; hd = (sh[0] + .50 * R, sh[1] - .42 * R + bob * R * .3)
    aw, lw = .17 * R, .20 * R
    def leg(k, f):
        p = B['ped'][k]; an = .22 * math.sin(crank + (1 - k) * math.pi + .6); ank = (p[0] - .20 * R, p[1] - .24 * R - an * .25 * R); kn, e = ik((hip[0], hip[1] + .1 * R), ank, 1.27 * R, 1.24 * R, -1)
        limb(c, (hip[0], hip[1] + .1 * R), kn, e, lw, o, f(s['leg']), f(s['shorts'][0]), s['shorts'][1], foot=((p[0] + .16 * R, p[1] - .07 * R), f(s['shoe'])))
    def arm(f, d):
        a = (sh[0] - .02 * R + d, sh[1] + .16 * R); up = (sh[0] + (1.0 if d == 0 else -.75) * R, sh[1] - 1.35 * R); e = (B['hood'][0] + d + (up[0] - B['hood'][0]) * arms, B['hood'][1] - .05 * R + (up[1] - B['hood'][1]) * arms); j, e = ik(a, e, .98 * R, .94 * R, 1 if arms < .5 or d == 0 else -1); sl = s['sleeve']
        limb(c, a, j, e, aw, o, f(s['arm']), f(sl[0]) if sl else None, sl[1] if sl else 0)
    far = lambda v: dark(v, .70); arm(far, .07 * R); leg(0, far); bike(c, x, y, R, kind, rot, crank, spin, 'main', plate)
    c.drawPath(pth([sh, hd]), stroke(INK, .17 * R + 2 * o)); c.drawPath(pth([sh, hd]), stroke(WHITE, .17 * R))
    leg(1, lambda v: v); torso(c, ch, hip, sh, R * .055, o, .08); head(c, ch, *hd, hr, o, 14); arm(lambda v: v, 0); c.restore()
    return hd[0], hd[1], hr


# ------------------------------------------------------------------ surfaces, painterly, lighting, grade
def surf(w=W, h=H): return skia.Surface.MakeRasterN32Premul(w, h)
def arr(im): return im.toarray(colorType=skia.kRGBA_8888_ColorType)
def img(a): return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType, copy=True)


def painterly(im, seed=1, wrap=False, passes=((1500, 120, 44, .40), (4200, 62, 20, .42), (5200, 30, 8, .40)), ang=0.0, jit=11, edge=26):
    """Re-paint an image with brush strokes sampled from its own colours."""
    a = arr(im); h, w = a.shape[:2]; s = surf(w, h); c = s.getCanvas(); c.drawImage(im, 0, 0); r = random.Random(seed)
    for n, L, wd, al in passes:
        for _ in range(int(n * w * h / (W * H))):
            x, y = r.uniform(0, w), r.uniform(0, h); v = a[int(y), int(x)][:3].astype(float); k = r.gauss(0, jit) ; v = [v[0] + k + r.gauss(0, 3), v[1] + k + r.gauss(0, 3), v[2] + k * .8 + r.gauss(0, 4)]
            t = ang + r.gauss(0, .5) + (.9 if r.random() < .22 else 0); l = L * r.uniform(.4, 1.1); bw = wd * r.uniform(.4, 1.1); v0 = a[int(y), int(x)][:3].astype(int)
            for _k in range(4):  # edge-aware: shorten/skip strokes that would cross an edge
                dx, dy = math.cos(t) * l / 2, math.sin(t) * l / 2; nx, ny = -math.sin(t) * bw / 2, math.cos(t) * bw / 2
                if all(abs(a[max(0, min(h - 1, int(y + e)))][int(x + d) % w if wrap else max(0, min(w - 1, int(x + d)))][:3].astype(int) - v0).max() < edge for d, e in ((dx, dy), (-dx, -dy), (nx, ny), (-nx, -ny))): break
                l *= .5; bw *= .6
            else: continue
            p = skia.Path(); p.moveTo(x - dx, y - dy); p.quadTo(x + r.uniform(-8, 8), y + r.uniform(-8, 8), x + dx, y + dy); pt = stroke(v, bw, 255 * al * r.uniform(.5, 1))
            c.drawPath(p, pt)
            if wrap:
                for ox in (-w, w): c.save(); c.translate(ox, 0); c.drawPath(p, pt); c.restore()
    return s.makeImageSnapshot()


def cast_layer(draw, tint, light=None, dim=.42):
    """Draw characters on their own layer, then light them: multiply tint + directional light. light=(x,y,radius,colour,alpha)."""
    s = surf(); c = s.getCanvas(); c.clear(0); out = draw(c); m = skia.BlendMode
    p = skia.Paint(Color=C(tint)); p.setBlendMode(m.kModulate); c.drawPaint(p)
    if light:
        x, y, r, v, a = light
        q = skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), r, [C((10, 12, 26), 0), C((10, 12, 26), 255 * dim * .3), C((10, 12, 26), 255 * dim)], [0, .5, 1])); q.setBlendMode(m.kSrcATop); c.drawPaint(q)
        q = skia.Paint(Shader=skia.GradientShader.MakeRadial((x, y), r * .8, [C(v, a), C(v, 0)])); q.setBlendMode(m.kSrcATop); c.drawPaint(q)
    return s.makeImageSnapshot(), out


def reflect(c, im, y, alpha=.3, blur=(3, 16)):
    c.save(); c.clipRect(skia.Rect(0, y, W, H)); c.translate(0, 2 * y); c.scale(1, -1); p = skia.Paint(Alphaf=alpha); p.setImageFilter(skia.ImageFilters.Blur(*blur)); c.drawImage(im, 0, 0, skia.SamplingOptions(), p); c.restore()


def rain(c, t, n=150, v=(190, 210, 240), a=95, seed=3, slant=-.16, wind=0):
    r = random.Random(seed)
    for _ in range(n):
        z = r.random(); L = 40 + 110 * z; sp = 1500 + 1500 * z; x0 = r.uniform(-300, W + 300); y = (r.uniform(0, H + 200) + sp * t) % (H + 300) - 150; sl = slant - wind; x = (x0 + sl * sp * t + 300) % (W + 600) - 300
        c.drawLine(x, y, x + sl * L, y + L, stroke(v, .8 + 2.0 * z, a * (.35 + .65 * z)))


_logo = None
def logo():
    global _logo
    if _logo is None:
        a = np.array(skia.Image.open(ROOT + '/assets/brand/logo_jr.png').toarray(colorType=skia.kRGBA_8888_ColorType)); m = a[..., :3].max(2).astype(float); al = np.clip((m - 24) / 90, 0, 1)
        ys, xs = np.where(al > .3); a[..., 3] = (al * 255).astype(np.uint8); _logo = img(a[ys.min():ys.max(), xs.min():xs.max()])
    return _logo
def brand(c):
    L = logo(); so = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    for x, y, w, a in ((70, 282, 100, .58), (W / 2 - 65, H / 2 - 45, 130, .07)):
        p = skia.Paint(Alphaf=a); c.drawImageRect(L, skia.Rect.MakeXYWH(x, y, w, w * L.height() / L.width()), so, p)


def subtitle(c, s, x, y, a=1.0, size=40, track=2.2):
    """Small, thin, white ALL-CAPS near the speaker's head. No box."""
    f = skia.Font(CAP, size); f.setSubpixel(True)
    for i, ln in enumerate(s.upper().split('\n')):
        w = sum(f.measureText(ch) + track for ch in ln) - track; cx = max(64 + w / 2, min(W - 130 - w / 2, x)); xx = cx - w / 2; yy = y + i * 53
        tw = xx; [c.drawString(ch, tw + sum(f.measureText(q) + track for q in ln[:j]), yy + 2, f, stroke((12, 8, 10), 9, 150 * a, 7)) for j, ch in enumerate(ln)]
        for ch in ln:
            c.drawString(ch, xx, yy + 1.5, f, fill((0, 0, 0), 150 * a, 3)); c.drawString(ch, xx, yy, f, fill((255, 255, 255), 242 * a)); xx += f.measureText(ch) + track


def say(c, s, hd, dx=0, a=1.0):
    """Subtitle just above the speaker's head (hd = x, y, r)."""
    n = s.count('\n'); subtitle(c, s, hd[0] + dx, hd[1] - hd[2] * 1.75 - 16 - n * 53, a)


_vig = None
def grade(im, seed=0, bloom=.55, tint=(1, 1, 1), vig=.5, grain=3.6, thr=168):
    """Soft bloom, vignette, film grain."""
    global _vig
    a = arr(im)[..., :3].astype(np.float32); small = a[::4, ::4]; l = small.max(2, keepdims=True); b = small * np.clip((l - thr) / (255 - thr), 0, 1); s = surf(W // 4, H // 4); cc = s.getCanvas(); q = np.dstack([b, np.full(b.shape[:2], 255.)]).astype(np.uint8)
    for sg, k in ((5, .6), (20, .55)):
        p = skia.Paint(Alphaf=k); p.setImageFilter(skia.ImageFilters.Blur(sg, sg)); p.setBlendMode(skia.BlendMode.kPlus); cc.drawImage(img(q), 0, 0, skia.SamplingOptions(), p)
    big = surf(); big.getCanvas().drawImageRect(s.makeImageSnapshot(), skia.Rect(0, 0, W, H), skia.SamplingOptions(skia.FilterMode.kLinear)); bl = arr(big.makeImageSnapshot())[..., :3].astype(np.float32) * bloom
    a = 255 - (255 - a) * (255 - bl) / 255
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt(((xx - W / 2) / (W * .66)) ** 2 + ((yy - H * .48) / (H * .60)) ** 2); _vig = np.clip((d - .45) / .75, 0, 1)[..., None] ** 1.5
    a *= (1 - vig * _vig) * np.array(tint, np.float32); g = np.random.default_rng(seed).normal(0, grain, (H // 2, W // 2, 1)).astype(np.float32); a += np.repeat(np.repeat(g, 2, 0), 2, 1) * .7 + np.random.default_rng(seed + 9).normal(0, grain * .5, (H, W, 1))
    return np.clip(a, 0, 255).astype(np.uint8)
