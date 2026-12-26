"""Cast for "3 Men. 1 Pit. Who Gets Out?" (Talent, Motivation, Discipline). Uses the boxer() rig of then-the-bell-rang (faceless, straight spines, plain limbs).
python3 pitmen.py <sheet.png>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'then-the-bell-rang', 'build'))
from boxers import *

MEN = {
    'talent': dict(head=9.0, hip=46, tl=28, w=9.8, wa=6.2, aw=5.0, lw=5.2, al=14.4, ll=21.6, top=(226, 168, 46), shirt=True, shorts=(34, 38, 56), stripe=True, band=(236, 226, 200), boot=(230, 230, 234), glove=None, gs=0),
    'motiv': dict(head=10.4, hip=45, tl=27, w=6.8, wa=4.8, aw=3.7, lw=4.0, al=14.2, ll=21.4, top=(52, 120, 178), shorts=(32, 34, 44), band=(214, 48, 42), boot=(214, 60, 48), glove=None, gs=0),
    'disc': dict(head=11.0, hip=45, tl=27, w=5.4, wa=4.4, aw=3.1, lw=3.6, al=14.2, ll=21.4, top=(136, 140, 148), torn=True, shorts=(84, 70, 60), long=True, band=(58, 50, 46), boot=(62, 50, 44), glove=None, gs=0),
}
BOX.update(MEN)


def headband(c, hx, hy, r, tilt, face, t=0.0, v=(218, 44, 40)):
    """Red band round the head, two tails flying behind."""
    c.save(); c.translate(hx, hy); c.scale(face, 1); c.rotate(tilt); o = max(2.2, r * .07)
    for k, (dy, L) in enumerate(((.02, 1.05), (.22, .85))):
        w = .16 * math.sin(t * 9 + k); q = smooth([(-r * .9, -r * .34), (-r * 1.35, -r * (.42 - dy - w)), (-r * (1 + L), -r * (.30 - dy * 2 + w))], False); c.drawPath(q, stroke(INK, r * .20 + 2 * o)); c.drawPath(q, stroke(dark(v, .85), r * .20))
    c.save(); c.clipPath(skia.Path().addCircle(0, 0, r + o), doAntiAlias=True); b = skia.Path(); b.moveTo(-r * 1.2, -r * .52); b.quadTo(0, -r * .30, r * 1.2, -r * .60); b.lineTo(r * 1.2, -r * .26); b.quadTo(0, r * .04, -r * 1.2, -r * .20); b.close()
    c.drawPath(b, stroke(INK, 2 * o)); c.drawPath(b, grad((-r, 0), (r, 0), [C(dark(v, .6)), C(v), C(mix(v, (255, 255, 255), .2))], [0, .6, 1])); c.restore(); c.drawCircle(-r * .93, -r * .36, r * .13 + o, fill(INK)); c.drawCircle(-r * .93, -r * .36, r * .13, fill(v)); c.restore()


def stone(c, x, y, s, ang=0):
    """The hero's sharp stone."""
    c.save(); c.translate(x, y); c.rotate(ang); o = max(2, s * .09); p = pth([(-s * .75, -s * .35), (-s * .1, -s * .62), (s * .75, -s * .42), (s * 1.45, s * .05), (s * .55, s * .48), (-s * .5, s * .52)], True)
    c.drawPath(p, stroke(INK, 2 * o)); c.drawPath(p, grad((0, -s * .6), (0, s * .5), [C((206, 214, 226)), C((138, 146, 162)), C((84, 90, 106))], [0, .5, 1])); c.drawPath(pth([(-s * .1, -s * .62), (s * .2, -s * .05), (s * 1.45, s * .05)]), stroke((230, 236, 244), o * .8)); c.drawPath(pth([(s * .2, -s * .05), (-s * .5, s * .52)]), stroke((84, 90, 106), o * .7)); c.restore()


def mud(c, x, y, h, n=9, seed=4, hi=.46, wide=.035):
    r = random.Random(seed)
    for _ in range(n): q = h * r.uniform(.006, .017); c.drawOval(skia.Rect.MakeXYWH(x + h * r.uniform(-wide, wide), y - h * r.uniform(.24, hi), q * 2.4, q * 1.7), fill((74, 56, 42), 225))


def man(c, ch, x, y, h, t=0.0, tool=True, ang=20, **k):
    """One of the three; adds the headband or the stone. Returns (head), near fist, far fist."""
    if ch == 'talent' and 'hook' not in k:
        def num(cc, sh, hd): f = skia.Font(BOLD, 12); m = ((sh[0]) * .5, sh[1] + 16); cc.save(); cc.translate(*m); cc.scale(k.get('face', 1), 1); cc.drawString('1', -f.measureText('1') / 2, 4, f, fill((60, 40, 20), 235)); cc.restore()
        k['hook'] = num
    hd, near, far = boxer(c, ch, x, y, h, **k); f = k.get('face', 1)
    if ch == 'motiv': headband(c, *hd, k.get('tilt', 0), f, t)
    if ch == 'disc' and tool: c.save(); c.translate(*near); c.scale(f, 1); stone(c, h * .016, 0, h * .052, ang); c.restore(); c.drawCircle(near[0], near[1], h * .0155, fill(WHITE))
    return hd, near, far


def step(c, x, y, w, side=-1):
    """A ledge that sticks out of a side wall (x = wall face, w = how far); top edge catches light."""
    p = pth([(x, y), (x + side * w, y + 2), (x + side * w * .92, y + 20), (x, y + 42)], True); c.drawPath(p, stroke(INK, 7)); c.drawPath(p, grad((0, y), (0, y + 44), [C((150, 164, 190)), C((70, 78, 102))])); c.drawLine(x, y, x + side * w, y - 3, stroke((222, 232, 248), 4))


STAND = dict(hands=((3, 25), (0, 26)), elbow=(1, 1), feet=((-5, 0), (6, 0)))
CARVE = dict(hands=((14, 6), (24, -9)), elbow=(1, 1), lean=9, feet=((-9, 0), (9, 0)), hipo=(0, 1), tilt=-4)
CLIMB = dict(hands=((9, -24), (17, -10)), elbow=(1, 1), lean=7, feet=((-3, 0), (11, -17)), knee=(-1, -1), hipo=(0, 0), tilt=-16)


def sheet():
    s = surf(); c = s.getCanvas(); c.drawPaint(grad((0, 0), (0, H), [C((58, 70, 96)), C((40, 48, 72)), C((20, 22, 36))])); r = random.Random(5)
    for _ in range(60): x, y = r.uniform(-40, W), r.uniform(0, H); q = r.uniform(80, 220); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, q, q * .42), 24, 24), fill(r.choice([(84, 98, 128), (26, 30, 48), (66, 78, 106)]), 90, 9))
    c.drawImage(painterly(s.makeImageSnapshot(), 3, jit=6), 0, 0); glow(c, 540, 60, 760, (214, 232, 255), 110)
    f = skia.Font(BOLD, 32); g = skia.Font(CAP, 23)
    def name(x, y, a, b): c.drawString(a, x - f.measureText(a) / 2, y, f, fill((255, 255, 255))); [c.drawString(z, x - g.measureText(z) / 2, y + 34 + 28 * i, g, fill((208, 218, 238))) for i, z in enumerate(b.split('|'))]
    def small(x, y, a): c.drawString(a, x - g.measureText(a) / 2, y, g, fill((208, 218, 238)))
    for y in (800, 1290, 1770): c.drawOval(skia.Rect(40, y - 14, 1040, y + 18), fill((6, 8, 16), 150, 14))
    c.drawString('3 MEN. 1 PIT.', 60, 92, skia.Font(BOLD, 40), fill((255, 255, 255)))
    man(c, 'talent', 205, 800, 610, lean=-4, tilt=-10, hands=((-1, 23), (6, 22)), elbow=(-1, 1), feet=((-9, 0), (10, 0)))
    man(c, 'motiv', 560, 800, 530, t=.3, hands=((13, -21), (-13, -20)), elbow=(1, -1), feet=((-9, 0), (9, 0)), tilt=-10)
    man(c, 'disc', 880, 800, 460, tilt=7, **STAND)
    name(205, 858, 'TALENT', 'tall and strong,|gold number 1 shirt'); name(560, 858, 'MOTIVATION', 'red headband,|never stands still'); name(880, 858, 'DISCIPLINE', 'the hero: small, torn grey|shirt, one sharp stone')
    man(c, 'talent', 190, 1250, 270, hands=((9, -24), (15, -23)), elbow=(1, 1), feet=((-13, -8), (4, -2)), toes=(48, 40), lean=8, tilt=-22); small(190, 1344, '"EASY."')
    man(c, 'motiv', 530, 1290, 335, t=.9, hands=((14, 8), (-9, 15)), elbow=(-1, -1), lean=15, feet=((-17, -9), (12, -5)), toes=(48, -18), tilt=2); small(530, 1344, '"LET\'S GOOO!"')
    w = grad((930, 0), (1080, 0), [C((112, 126, 156)), C((52, 60, 84))]); wall = pth([(960, 960), (985, 1040), (958, 1130), (980, 1210), (962, 1300), (1080, 1300), (1080, 960)], True); c.drawPath(wall, stroke(INK, 7)); c.drawPath(wall, w); step(c, 966, 1215, 52)
    h, n, _ = man(c, 'disc', 862, 1290, 300, ang=8, **CARVE); small(860, 1344, 'one step a day'); [c.drawLine(n[0] + 26 - 12 * math.cos(a), n[1] - 6 - 12 * math.sin(a), n[0] + 26 - 34 * math.cos(a), n[1] - 6 - 34 * math.sin(a), stroke((255, 232, 170), 4)) for a in (.5, 1.3, 2.2)]
    man(c, 'talent', 160, 1770, 330, **LAUGH); man(c, 'motiv', 350, 1770, 300, t=.1, face=-1, **BEND); small(250, 1824, 'they laugh at one step')
    man(c, 'disc', 600, 1770, 300, **KNEEL); mud(c, 572, 1770, 300, 7, 4, .40, .03); small(600, 1824, 'day 47: he fell')
    wall = pth([(955, 1430), (978, 1520), (952, 1610), (974, 1700), (958, 1780), (1080, 1780), (1080, 1430)], True); c.drawPath(wall, stroke(INK, 7)); c.drawPath(wall, w); [step(c, 962, y, 56) for y in (1724, 1642, 1560, 1478)]
    man(c, 'disc', 868, 1770, 290, tool=False, **CLIMB); mud(c, 872, 1770, 290, 5, 8, .60, .02); small(880, 1824, 'day 100: climbing')
    return s.makeImageSnapshot()


if __name__ == '__main__': sheet().save(sys.argv[1], skia.kPNG)
