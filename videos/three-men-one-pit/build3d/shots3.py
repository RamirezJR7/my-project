"""Shots of "3 Men. 1 Pit." in 3D.  python shots3.py <out dir> render <shot,shot..> [threads]  |  still <shot:t> ...
Every shot is one still plate (no actors) plus, per frame, only the part of the picture where something moves; film3.py lays them together."""
import sys, os, json, math, time
import pit3 as B
from pit3 import *
FPS = 30; rad = math.radians
def fl(x, y): return np.array([x, y, float(floor_z(x, y))])
def K(t, a, d): return min(1, max(0, (t - a) / d))
def ez(k): return k * k * (3 - 2 * k)
def add(p, **k): return dict(p, **{n: np.asarray(p[n], float) + np.asarray(v, float) for n, v in k.items()})
def breathe(p, t, a=1.0, ph=0.0): s = math.sin(t * 2.1 + ph); return add(p, lean=-.9 * a * s, nod=.8 * a * s, hip=(0, .004 * math.sin(t * .9 + ph) * a, 0), side=.8 * a * math.sin(t * .8 + ph))
def laugh(p, t, a=1.0, ph=0.0):
    e = .65 + .35 * math.sin(t * 2.3 + ph); s = abs(math.sin(t * 15.5 + ph)) * e; w = math.sin(t * 4.1 + ph); return add(p, lean=a * (4.5 * s + 2.5 * w), nod=a * (-5 * s + 3 * w), hip=(0, 0, -.007 * a * s), turn=3 * a * w, hands=((.006 * s, 0, .010 * s), (.004 * s, 0, .012 * s)))
STAND = P(); AKI = P(hands=((.045, .105, -.215), (.045, .105, -.215)), elb=((-.9, 1.2, .1), (-.9, 1.2, .1)), curl=(.9, .9), feet=((0, .075, 0), (0, .075, 0)), lean=-3, wrist=(-1, 0, 0)); HYPE = P(hands=((.12, .06, .10), (.12, .06, .10)), elb=((-.2, 1, -1), (-.2, 1, -1)), curl=(1, 1), lean=-4, nod=-8, feet=((.02, .07, 0), (-.02, .07, 0)))
POINT = P(lean=-4, nod=-6, hands=((.10, -.02, -.15), (.29, .05, -.03)), elb=((-.6, 1, -.4), (-.2, .4, -1)), curl=(.7, .35), feet=((.03, .07, 0), (-.03, .07, 0))); KNEES = P(hip=(-.085, 0, .455), lean=46, nod=-14, hands=((.03, -.03, -.245), (.03, -.03, -.245)), elb=((-.6, 1, 0), (-.6, 1, 0)), curl=(.5, .5), feet=((.02, .075, 0), (-.01, .075, 0)))
LIE = P(hip=(0, 0, .072), pitch=-90, lean=0, nod=6, hands=((-.02, .16, -.24), (.02, .20, -.12)), elb=((-.3, 1, .4), (-.3, 1, .3)), feet=((-.03, .07, -.435), (.05, .09, -.33)), curl=(.4, .35), out=(25, 20)); SIT = P(hip=(0, 0, .085), lean=6, nod=-26, hands=((.20, -.02, -.10), (.19, -.02, -.11)), elb=((-.2, 1, -.6), (-.2, 1, -.6)), feet=((.33, .06, 0), (.38, .07, 0)), curl=(.6, .6)); SAD = dict(SIT, lean=24, nod=26, hands=((.16, -.05, -.17), (.16, -.05, -.18)), curl=(.35, .35))
KN = P(hip=(-.02, 0, .285), lean=12, nod=14, feet=((.17, .06, 0), (-.27, .05, 0)), toe=(0, 62), kn=((1, .2, .3), (1, .1, -.8)))
def cut(up, dn, t, hits, slow=.20):
    """Working rhythm: slow lift, fast blow, short recoil; the pose reaches dn exactly on each hit."""
    nx = next((h for h in hits if h > t + 1e-6), None); pv = next((h for h in reversed(hits) if h <= t + 1e-6), None); rec = mixp(dn, up, .16)
    if pv is not None and t - pv < .07: return mixp(dn, rec, EASE['out']((t - pv) / .07))
    if nx is None: return mixp(rec, up, .8 * ez(K(t, pv + .07, .40))) if pv is not None else dict(up)
    st = pv + .07 if pv is not None else nx - .6; a = nx - .10
    if t >= a: return mixp(up, dn, EASE['hit']((t - a) / .10))
    return mixp(rec if pv is not None else up, up, ez(K(t, st, a - .03 - st)))
C0 = P(hip=(.055, 0, .515), lean=14, twist=-26, nod=14, hands=((.13, .02, -.08), (-.03, .09, .19)), elb=((-.3, 1, -.8), (-.7, 1, .1)), feet=((.173, .05, .173), (-.01, .05, 0)), toe=(0, 8), curl=(.35, 1)); C1 = P(hip=(.085, 0, .468), lean=42, twist=16, nod=-6, hands=((.17, .03, -.17), (.17, -.04, -.215)), elb=((-.3, 1, -.8), (-.6, 1, .2)), feet=((.173, .05, .173), (-.01, .05, 0)), toe=(0, 16), curl=(.35, 1))
G0 = dict(KN, lean=8, twist=-24, hands=((.14, .0, -.16), (-.02, .09, .19)), elb=((-.4, 1, -.4), (-.7, 1, .1)), curl=(.5, 1)); G1 = dict(KN, hip=(.0, 0, .262), lean=36, nod=4, twist=16, hands=((.14, .02, -.15), (.18, -.04, -.19)), elb=((-.4, 1, -.4), (-.6, 1, .2)), curl=(.5, 1))
def ledgeman(k): p, y = on_step(k); return dict(root=p, yaw=y)
def outdir(k): a = ang(k); return np.array([-math.cos(a), -math.sin(a), 0])
def edge(k): a = ang(k - .30); r = step_c(k) - .24; return np.array([r * math.cos(a), r * math.sin(a), RISE * k - .05])
def climbcam(k, dist=4.6, dz=.4, tz=.6, side=.0, lens=30, foc=True, f=3.2, tk=.8):
    """Camera across the shaft from ledge k."""
    a = ang(k + tk); t = np.array([(step_c(k) - .3) * math.cos(a), (step_c(k) - .3) * math.sin(a), RISE * k + tz]); b = a + math.pi + side; d = np.array([math.cos(b), math.sin(b), 0]); r = dist - 2.8; c = d * r; c[2] = RISE * k + dz; look(c, t, lens, np.linalg.norm(c - t) if foc else None, f); return c, t
def runp(ph, amp=.23, lift=.17):
    f = lambda q: (amp * math.cos(q) + .02, .045, max(0, math.sin(q)) ** .8 * lift) ; toe = lambda q: 55 * max(0, math.sin(q)) if math.cos(q) < .3 else -14 * max(0, math.cos(q)); s = math.sin(ph); a = math.cos(ph)
    return P(hip=(0, 0, .475 + .018 * math.cos(2 * ph)), lean=16, nod=-10, twist=12 * a, hands=((.10 - .17 * a, .02, -.09 - .06 * a), (.10 + .17 * a, .02, -.09 + .06 * a)), elb=((-1, .35, -.3), (-1, .35, -.3)), curl=(.95, .95), feet=(f(ph), f(ph + math.pi)), toe=(toe(ph), toe(ph + math.pi)))
def day(e=1.0, floor=True):
    world((.42, .58, .85), 1.35 * e); 
    if floor: area((-1.6, -2.1, 3.6), (0, 1, .8), 42 * e, 2, (.72, .83, 1)); area((1.9, -1.6, 2.2), (.4, .4, 1), 20 * e, 1, (1, .82, .62))
def pitfloor(top=9, clear=((0, .6, 1.7),), n=240, wet=0.0, dens=62): start(wet); shaft(-.25, top, dens, rad(-25), rad(205)); shaft(-.25, top, 24, rad(205), rad(335)); ground(); rubble(n, clear=clear)
def tint(c0, e, k0, ke, at, warm=None):
    """Mood for a climbing shot: sky colour, key light from across and above, optional warm sun."""
    world(c0, e); a = ang(at); z = RISE * at; area((-1.7 * math.cos(a - .5), -1.7 * math.sin(a - .5), z + 2.6), (2.6 * math.cos(a), 2.6 * math.sin(a), z + .6), ke, 1.4, k0); area((-1.0 * math.cos(a + 1.1), -1.0 * math.sin(a + 1.1), z + .2), (2.6 * math.cos(a), 2.6 * math.sin(a), z + .7), ke * .22, 1.2, (.75, .85, 1))
    if warm: d = np.array([math.cos(a) * .30 + math.sin(a) * .18, math.sin(a) * .30 - math.cos(a) * .18, -1]); sun(d, warm, (1, .84, .62))
def wallpart(k, below, above, dens=70, span=62): a = math.degrees(ang(k)); z0, z1 = max(-.25, RISE * k - below), RISE * k + above; shaft(z0, z1, dens, rad(a - span), rad(a + span)); shaft(z0, z1, 14, rad(a + span), rad(a + 360 - span))
S = {}
def shot(name, t0, t1, every=1, crop=None, full=False, expo=.4):
    def deco(f): S[name] = dict(f=f, t0=t0, t1=t1, every=every, crop=crop, full=full, expo=expo); return f
    return deco
def crew(): return Man('talent'), Man('motiv'), Man('disc')
RZ = 11.5   # height of the pit in the two shots that show all of it
@shot('s01', 0, 3, full=True)
def s01():
    start(); shaft(-.25, RZ, 46); ground(); rubble(200, clear=((0, .3, 1.5),)); rimland(70000, hills=False, RIM=RZ); world((.5, .62, .85), 1.7); sun((-.05, .10, -1), 8); area((0, -1.5, 5), (0, .3, 0), 160, 2, (.85, .9, 1)); a, b, c = crew()
    def act(t):
        k = K(t, .25, 2.6); k = k * k * (3 - 2 * k); z = RZ + 6.2 - (RZ + 1.4) * k; look((.25 - .1 * k, -.6 - 2.0 * k + .9 * k * k, z), (0, .62 * k, 0 + .9 * k), 25 + 1 * k, None, roll=rad(14 * (1 - k)))
        up = dict(nod=-46); j = abs(math.sin(t * 6.3)); a.pose(dict(breathe(AKI, t), root=fl(-.85, .30), yaw=rad(-70), nod=-40)); b.pose(dict(HYPE, root=fl(.02, .55) + (0, 0, .13 * j), yaw=rad(-90), nod=-36, hands=((.05, .05, .24), (.05, .05, .24))), t); c.pose(dict(breathe(STAND, t), root=fl(.85, .25), yaw=rad(-112), nod=-44)); return a.pts + b.pts + c.pts
    return act
@shot('s02', 3, 5.5)
def s02():
    pitfloor(); day(); sun((-.045, .11, -1), 8.5); a, b, c = crew(); look((.05, -2.55, 1.05), (.03, .8, 1.40), 22.5, 3.1, 4)
    def act(t):
        ph = t * 7.4; j = max(0, math.sin(ph)); d = max(0, -math.sin(ph)); lag = joints(dict(HYPE, root=fl(.02, .75) + (0, 0, .16 * max(0, math.sin(ph - .7)) * 1.5), yaw=rad(-90)), b.h)
        a.pose(dict(breathe(AKI, t), root=fl(-.92, .55), yaw=rad(-78), turn=10 * math.sin(t * 1.1))); b.pose(dict(HYPE, hip=(0, 0, .50 - .045 * d), root=fl(.02, .75) + (0, 0, .16 * j), yaw=rad(-90), toe=(38 * min(1, j * 3), 38 * min(1, j * 3)), hands=((.10, .06, .10 + .06 * j), (.10, .06, .10 + .06 * j))), t, lag); c.pose(dict(breathe(STAND, t), root=fl(.90, .55), yaw=rad(-100), nod=-14 - 12 * ez(K(t, .9, .8)))); S['s02']['tags'] = [m.J['head'].tolist() for m in (a, b, c)]; return a.pts + b.pts + c.pts
    return act
@shot('s03', 5.5, 8.5)
def s03():
    pitfloor(10); day(); sun((-.045, .125, -1), 8.5); a, b = Man('talent'), Man('motiv'); look((.1, -2.62, .62), (.05, 1.0, 1.95), 21.5, 3.5, 5.6); up, land = .77, 2.0; x0 = fl(-.25, 1.0); CR = P(hip=(-.12, 0, .33), lean=48, nod=-34, hands=((-.20, .06, -.14), (-.20, .06, -.14)), elb=((-1, .6, .3), (-1, .6, .3)), feet=((0, .06, 0), (0, .06, 0)), toe=(12, 12), curl=(.8, .8)); UP = P(hip=(0, 0, .50), lean=-3, nod=-26, hands=((.09, .0, .29), (.10, .0, .285)), elb=((.2, 1, 0), (.2, 1, 0)), feet=((-.05, .05, .0), (.02, .05, .03)), toe=(55, 50), curl=(.1, .1)); TK = P(hip=(0, 0, .50), lean=-14, nod=-20, hands=((.10, .16, .20), (.05, .22, .12)), elb=((.2, 1, 0), (.2, 1, 0)), feet=((.10, .07, .13), (-.03, .07, .20)), toe=(30, 40), curl=(.1, .1))
    BK = P(hip=(0, 0, .30), lean=18, nod=22, hands=((.10, .20, .16), (.02, .24, .10)), elb=((0, 1, 0), (0, 1, 0)), feet=((.26, .08, .16), (.17, .10, .24)), curl=(.1, .1))
    def act(t):
        W0 = dict(AKI, yaw=0); p = keys([(0, W0), (.18, W0), (.60, CR), (.68, CR), (up, dict(UP, hands=((.10, .02, .1), (.10, .02, .1))), 'in'), (.98, UP, 'out'), (1.32, UP), (1.62, TK), (1.95, BK), (land, dict(LIE, pitch=0, hip=(0, 0, .30)), 'in')], t) if t < land else dict(LIE)
        k = t - up
        if t < up: z, pit = 0, 0
        elif t < land: k_ = k / (land - up); z = 4.9 * 1.23 ** 2 * k_ * (1 - k_) ; pit = -90 * ez(K(t, 1.30, land - 1.30)); hz = lerp3(.50, .072, ez(K(t, 1.45, .55))); p['hip'] = np.array([0, 0, hz]); p['pitch'] = pit
        else: u = t - land; q = math.exp(-u * 7); z = .10 * abs(math.sin(min(u / .22, 1) * math.pi)); p = add(p, hands=((0, 0, .10 * q * math.cos(u * 26)), (0, .02, .08 * q * math.cos(u * 26))), feet=((.16 * q * abs(math.cos(u * 13)), 0, 0), (.10 * q * abs(math.cos(u * 13)), 0, 0)), nod=-18 * q * math.cos(u * 22) - 8 * ez(K(u, .5, .4)))
        p.update(root=x0 + (0, 0, z), yaw=rad(-168)); a.pose(p); j = max(0, math.sin(t * 7)) if t < up + .3 else 0; h = keys([(0, HYPE), (1.9, HYPE), (2.12, dict(HYPE, hands=((.15, -.05, .10), (.15, -.05, .10)), lean=8, nod=4)), (2.6, dict(KNEES))], t); h = laugh(h, t, K(t, 2.4, .4)); b.pose(dict(h, root=fl(1.18, .95) + (0, 0, .10 * j), yaw=rad(-150), nod=(h['nod'] - 20 * math.sin(math.pi * K(t, up, 1.2)))), t); return a.pts + b.pts
    return act
def lerp3(a, b, k): return a + (b - a) * k
@shot('s04', 8.5, 11)
def s04():
    pitfloor(10, ((0, .6, 1.9), (1.4, 1.5, .8))); day(); sun((.07, .09, -1), 8.5); area((-.8, -1.2, 3), (1.8, 2, 1.6), 40, 1.2, (.9, .92, 1)); a, b = Man('talent'), Man('motiv'); look((-.35, -2.6, .95), (.42, 1.2, 1.45), 22, 4.2, 5.6); A_ = np.array([-1.9, .10]); an = rad(50); d = np.array([math.cos(an), math.sin(an)]); yaw = an; t1, t2, t3 = .95, 1.45, 2.05
    def pos(t):
        rw = float(wall_r(an, 1.0)); end = d * (rw - .62)
        if t < t1: q = A_ + (end - A_) * (t / t1); y = math.atan2(*(end - A_)[::-1]); return np.array([*q, float(floor_z(*q))]), y, dict(runp(t * 16.5 + 1.0))
        if t < t2:
            k = (t - t1) / (t2 - t1); e = min(1, k * 3.2); z = .12 + 1.62 * math.sin(k * math.pi / 2); rr = float(wall_r(an, z + .1)); p = runp(t * 19, .17, .10); p.update(pitch=-74 * ez(e), lean=10, nod=16); q = d * lerp3(rw - .62, rr - .50 * b.h - .02, ez(e)); return np.array([*q, z - .28 * b.h * ez(e)]), yaw, p
        if t < t3: k = (t - t2) / (t3 - t2); z = 1.74 * (1 - k * k); q = d * lerp3(rw - .50 * b.h, rw - 1.05, ez(k)); FA = P(hip=(0, 0, .50 - .40 * ez(k)), lean=10 + 14 * k, nod=-20, pitch=-74 * (1 - ez(min(1, k * 1.25))), hands=((.18, .06, .16 + .06 * math.sin(t * 24)), (.20, .06, .14 - .06 * math.sin(t * 24))), elb=((0, 1, -.4), (0, 1, -.4)), feet=((.10 + .20 * k, .08, .10 - .08 * k), (.16 + .20 * k, .09, .14 - .10 * k)), curl=(.1, .1)); return np.array([*q, max(0, z - .14 * (1 - k))]), yaw + (rad(-42) - yaw) * ez(k), FA
        u = t - t3; q = d * (rw - 1.05); s = math.exp(-u * 8); p = add(dict(SIT, hands=((-.13, .10, -.26), (-.13, .10, -.26)), elb=((-1, .6, 0), (-1, .6, 0)), lean=-10, nod=8), lean=26 * s * math.cos(u * 16), nod=26 * s, feet=((0, 0, .09 * s), (0, 0, .13 * s))); p = mixp(p, dict(p, nod=20, turn=0, lean=4), ez(K(u, .35, .4))); return fl(*q) + (0, 0, .05 * abs(math.sin(min(1, u / .16) * math.pi))), rad(-42), p
    def act(t): r_, y, p = pos(t); p.update(root=r_, yaw=y); q = pos(max(0, t - .07)); lg = joints(dict(q[2], root=q[0], yaw=q[1]), b.h); b.pose(p, t, lg); w = laugh(mixp(AKI, dict(KNEES, lean=30, hip=(-.05, 0, .475)), .8 * ez(K(t, 2.05, .3))), t, .25 + .9 * K(t, 1.9, .3)); a.pose(dict(w, root=fl(-.62, 1.45), yaw=rad(-10 + 16 * ez(K(t, .5, .6))))); return a.pts + b.pts
    return act
def niche(k, h=1.62, gap=.07):
    """Moves the wall back beside the worker's head, as deep as his poses on step k need, so he never bends into the rock."""
    M.pop('niche', None); c = []; g = np.random.default_rng(1).normal(size=(500, 3)); g /= np.linalg.norm(g, axis=1)[:, None]
    for x in np.linspace(0, 1, 9): q = joints(dict(mixp(C0, C1, x), **ledgeman(k)), h)['head']; w = q + g * .105 * h; c.append((float((np.hypot(w[:, 0], w[:, 1]) - wall_r(np.arctan2(w[:, 1], w[:, 0]), w[:, 2])).max()), q))
    need = max(x[0] for x in c) + gap; q = np.mean([x[1] for x in c], 0)
    if need > gap + .04: M['niche'] = (math.atan2(q[1], q[0]), max(q[2], RISE * k + 1.30), need * 1.35)
def carving(k, hits, day_tool=2, mud=0.0, grow=False):
    m = Man('disc', tool=day_tool, mud=mud); bl = Block(k + 2); ch = Chips(40, k); o = outdir(k + 2); e = edge(k + 2)
    def act(t):
        n = sum(t >= h - 1e-6 for h in hits); last = hits[n - 1] if n else None; ex = bl.set(.30 + .70 * min(1, n / 1) if n else .30) if not grow else bl.set((.12, .45, .72, 1)[min(3, n)]); p = cut(C0, C1, t, hits); p.update(ledgeman(k)); q = cut(C0, C1, t - .06, hits); q.update(ledgeman(k)); m.pose(p, t, joints(q, m.h)); c = ch.at(t - last if last is not None else -1, e, o * .8 + np.array([0, 0, .2])); return m.pts + [ex] + ([c] if c is not None else [])
    return m, act
@shot('s05', 11, 13)
def s05():
    pitfloor(8, ((-1.2, 1.6, .9),), dens=80); day(.9); sun((-.10, .13, -1), 9); m = Man('disc', tool=2); bl = Block(1); ch = Chips(50, 3); hits = (.5, 1.0, 1.5); a0 = ang(-.35); r_ = 2.50; root = fl(r_ * math.cos(a0), r_ * math.sin(a0)); q = edge(1) + (0, 0, -.02); yaw = math.atan2(q[1] - root[1] - .10, q[0] - root[0]); look((.62, 1.05, .74), (-1.52, 1.98, .56), 27, 2.35, 3.2)
    def act(t):
        n = sum(t >= h - 1e-6 for h in hits); ex = bl.set((.10, .42, .72, 1)[n]); p = cut(G0, G1, t, hits); p = mixp(p, dict(KN, nod=22, lean=16, hands=((.13, 0, -.2), (.10, .05, -.22))), ez(K(t, 1.65, .3))); p.update(root=root, yaw=yaw); g = cut(G0, G1, t - .06, hits); g.update(root=root, yaw=yaw); m.pose(p, t, joints(g, m.h)); c = ch.at(t - hits[n - 1] if n else -1, q + (0, 0, .03), outdir(1) * .8); return m.pts + [ex] + ([c] if c is not None else [])
    return act
@shot('s06', 13, 15)
def s06():
    pitfloor(9, ((0, .8, 1.9),)); steps(1, 1); day(); sun((-.045, .125, -1), 8.5); look((.18, -2.45, 1.0), (.02, 1.2, 1.42), 24.5, 3.1, 5); a, b, c = crew(); c.tool = 2; a0 = ang(-.6)
    def act(t): a.pose(dict(laugh(POINT, t, 1.1), root=fl(.32, .55), yaw=rad(134))); lg = joints(dict(laugh(KNEES, t - .08, 1.1, 2), root=fl(1.02, .95), yaw=rad(158)), b.h); b.pose(dict(laugh(KNEES, t, 1.1, 2), root=fl(1.02, .95), yaw=rad(158)), t, lg); c.pose(dict(breathe(P(nod=20, curl=(.6, 1), hands=((.03, .03, -.29), (.05, .05, -.27))), t), root=fl(-.98, 1.45), yaw=rad(20), turn=-34 * ez(K(t, .7, .5)), nod=20 - 8 * ez(K(t, .7, .5)))); return a.pts + b.pts + c.pts
    return act
TOP, MID, LOW = (.354, .646), (.396, .604), (.19, .69)   # part of the picture used by each stripe
@shot('s07a', 15, 20.5, every=2, crop=TOP)
def s07a():
    pitfloor(5, ((0, .7, 1.3),)); world((.55, .38, .30), .8); area((-2, -1.5, 3), (0, .7, 0), 70, 1.4, (1, .66, .40)); area((2, -1, 1.4), (0, .7, .2), 10, 1, (.6, .7, 1)); look((.1, -2.0, .85), (.0, .8, .38), 27, 2.8, 4); a = Man('talent'); pz = dict(LIE, nod=26, hands=((-.035, .02, .15), (-.035, .02, .15)), elb=((-.1, 1, .5), (-.1, 1, .5)), feet=((-.03, .055, -.445), (.03, .0, -.435)))
    def act(t): s = math.sin(t * 2.6); a.pose(dict(add(pz, nod=2 * s, hip=(0, 0, .003 * s), feet=((0, 0, 0), (0, .02 * math.sin(t * 3.4), 0))), root=fl(.10, .75), yaw=rad(4))); return a.pts
    return act
@shot('s07b', 15.75, 20.5, every=2, crop=MID)
def s07b():
    pitfloor(6, ((.4, .8, 1.0),)); world((.30, .42, .75), .8); area((-1.6, -1.8, 3), (.4, .8, .4), 48, 1.4, (.75, .85, 1)); look((.0, -1.75, .75), (.15, .8, .74), 23, 2.6, 4); b = Man('motiv')
    def act(t): b.pose(dict(breathe(SAD, t, 1.6), root=fl(.72, .8), yaw=rad(-158), nod=26 + 5 * math.sin(t * 1.3), turn=9 * math.sin(t * .9)), t); return b.pts
    return act
def low(name, t0, t1, k, hits, sk, key, e, warm=None, side=0.0):
    @shot(name, t0, t1, crop=LOW)
    def f():
        start(); niche(k); wallpart(k, 2.6, 4.0); 
        if k < 9: ground(); 
        steps(max(1, k - 9), k + 1); tint(sk, .9, key, e, k, warm); climbcam(k, 4.5, .55, .62, side, 40); m, act = carving(k, [h - t0 for h in hits], mud=min(.5, k / 80)); return act
low('s07c', 16.5, 18.25, 1, (17.5, 18.0), (.42, .58, .85), (1, .9, .75), 70, 6); low('s07d', 18.25, 18.75, 12, (18.5,), (.6, .40, .32), (1, .62, .36), 80, None, .25); low('s07e', 18.75, 19.25, 21, (19.0,), (.16, .24, .5), (.5, .65, 1), 60, None, -.2); low('s07f', 19.25, 19.75, 30, (19.5,), (.42, .58, .85), (1, .9, .75), 70, 6, .2); low('s07g', 19.75, 20.5, 40, (20.0,), (.2, .28, .55), (.55, .68, 1), 62, None, -.15)
STO = (.16, .22, .42)
@shot('s08a', 20.5, 21.6, expo=1.0)
def s08a():
    k = 44; start(1); wallpart(k, 3.6, 5); steps(k - 11, k - 1); tint(STO, 1.0, (.55, .68, 1), 120, k); climbcam(k, 4.7, -.35, .55, .15, 30); m = Man('disc', tool=2, mud=.45); bl = [Block(j) for j in (k, k + 1, k + 2)]; ch = Chips(40, 9); br = 1.0; de = [Debris(k, 9, 2), Debris(k + 1, 9, 5)]
    def act(t):
        ex = [bl[0].set(1 if t < br else -20), bl[1].set(1 if t < br else -20), bl[2].set(.3 if t < .5 else 1)]; ex = ex[2:] ; d = [x.at(max(0, t - br) if t >= br else -50) for x in de]; p = cut(C0, C1, t, (.5,)); u = max(0, t - br); p.update(ledgeman(k)); p['root'] = p['root'] - np.array([0, 0, 4.9 * u * u]) - (0, 0, .03 * K(t, .85, .15)); p = add(p, hands=((0, .1 * K(t, br - .05, .15), .25 * K(t, br - .05, .15)), (0, 0, 0))); m.pose(p, t); c = ch.at(t - .5, edge(k + 2), outdir(k + 2) * .8); return m.pts + ex + (d if t >= br else []) + ([c] if c is not None else [])
    return act
FALL = lambda t: P(hip=(0, 0, .5), lean=-10 + 8 * math.sin(t * 9), nod=-16, hands=((.10 + .08 * math.sin(t * 17), .20, .14 + .10 * math.cos(t * 17)), (.08 + .08 * math.sin(t * 15 + 2), .20, .12 + .10 * math.cos(t * 15 + 2))), elb=((.1, 1, 0), (.1, 1, 0)), feet=((.12 + .10 * math.sin(t * 13), .08, .10), (.10 + .10 * math.sin(t * 13 + 2.6), .09, .14)), toe=(30, 25), curl=(.05, .05))
@shot('s08b', 21.6, 22.35, expo=.7)
def s08b():
    start(1); shaft(1.0, 15, 42); steps(4, 43); world((.17, .25, .50), .95); area((0, 0, 14.5), (0, 0, 0), 700, 3, (.6, .72, 1)); area((-1, -1.6, 2.2), (0, .8, 6), 200, 1, (.55, .68, 1)); look((-.35, -1.2, 1.7), (.12, .75, 6.2), 21, None); m = Man('disc', mud=.45); d = Debris(30, 10, 3)
    d.c = np.array([.35, .6, 8.6]) + np.random.default_rng(1).normal(size=(10, 3)) * (.5, .5, .6)
    def act(t): u = t + .35; z = 8.9 - 4.9 * u * u; p = FALL(t); p.update(root=(.10 + .05 * t, .75, z - .8), yaw=rad(-60 + 50 * t), pitch=-60 - 30 * t); m.pose(p, t); e = d.at(u); return m.pts + [e]
    return act
@shot('s08c', 22.35, 23.5, expo=1.0)
def s08c():
    pitfloor(8, ((.1, .75, 1.2),), wet=1); world(STO, 1.4); area((-1.5, -1.6, 4), (0, .8, 0), 110, 1.6, (.55, .68, 1)); area((1.8, .2, 1.2), (0, .8, .2), 26, .8, (.6, .72, 1)); look((.05, -2.1, .42), (.02, .8, .85), 24, 2.9, 4); m = Man('disc', mud=.7); land = .5
    def act(t):
        u = t - land
        if u < 0: p = FALL(t); p.update(root=(-.10, .75, max(0, -u * 11.5) + .02), pitch=-90, hip=(0, 0, .5 + (.072 - .5) * ez(K(t, .3, .2)))); p = mixp(p, dict(p, feet=((.22, .08, -.22), (.26, .1, -.12)), hands=((.12, .2, .12), (.12, .2, .1))), K(t, .35, .15))
        else: q = math.exp(-u * 8); p = add(dict(LIE, nod=2, turn=10 * ez(K(u, .3, .3))), hands=((.10 * q, 0, .06 * q * math.cos(u * 24)), (.12 * q, 0, .05 * q)), feet=((.24 * q * abs(math.cos(u * 12)), 0, 0), (.16 * q, 0, 0)), nod=24 * q * math.cos(u * 18)); p.update(root=fl(-.10, .75) + (0, 0, .06 * abs(math.sin(min(1, u / .20) * math.pi)) * (u < .2)))
        p['yaw'] = rad(8); m.pose(p, t); return m.pts
    return act
@shot('s09', 23.5, 25.5, expo=1.0)
def s09():
    pitfloor(8, ((0, .8, 1.9),), wet=1); steps(1, 7); world(STO, 1.5); area((-1.5, -1.8, 4), (0, .8, .6), 120, 1.6, (.58, .70, 1)); area((1.9, -.6, 1.6), (0, .8, .4), 28, 1, (.6, .72, 1)); look((.0, -2.45, .82), (.0, .9, 1.22), 24.5, 3.1, 5); a, b, c = crew(); c = Man('disc', mud=.8)
    def act(t): a.pose(dict(laugh(dict(POINT, nod=12, hands=((.10, -.02, -.15), (.25, .03, -.13))), t, 1.1), root=fl(-.98, 1.0), yaw=rad(-28))); lg = joints(dict(laugh(KNEES, t - .08, 1.2, 1), root=fl(-.32, 1.45), yaw=rad(-42)), b.h); b.pose(dict(laugh(KNEES, t, 1.2, 1), root=fl(-.32, 1.45), yaw=rad(-42)), t, lg); g = K(t, 1.3, .6); c.pose(dict(add(LIE, nod=2 + 1.5 * math.sin(t * 4) + 10 * ez(g), lean=1.5 * math.sin(t * 4)), root=fl(.38, .40), yaw=rad(12))); return a.pts + b.pts + c.pts
    return act
@shot('s10a', 25.5, 26.5)
def s10a():
    pitfloor(5, ((.0, .5, .9),), wet=.5, dens=80); world((.55, .50, .55), .8); area((-1.6, -.6, 2.4), (0, .5, .3), 46, .9, (1, .72, .46)); area((1.6, -1, 1.4), (0, .5, .3), 9, 1, (.6, .72, 1)); m = Man('disc', mud=.8, tool=2); s0 = fl(.30, .42) + (0, 0, .03); look((.42, -1.35, .42), (.08, .5, .60), 31, 1.85, 2.8)
    LO = dict(KN, hip=(-.02, 0, .27), lean=58, nod=8, twist=14, hands=((.10, .02, -.20), (.14, -.02, -.27)), elb=((-.5, 1, .2), (-.6, .8, .4)), curl=(.6, .15))
    def act(t):
        p = keys([(0, dict(LO, hands=((.10, .02, -.20), (.06, .05, -.16)))), (.42, LO), (.52, dict(LO, curl=(.6, 1))), (.98, dict(KN, lean=16, nod=-10, twist=-6, hands=((.12, 0, -.2), (.20, -.02, -.06)), elb=((-.5, 1, -.2), (-.3, .8, -.8)), curl=(.6, 1)))], t); p.update(root=fl(-.16, .52), yaw=rad(-14)); m.pose(p, t)
        if t < .48: v = m.o['tool'].data; q = np.zeros(len(v.vertices) * 3, np.float32); v.vertices.foreach_get('co', q); q = q.reshape(-1, 3); act.p = act.p if hasattr(act, 'p') else None; J = joints(dict(LO, root=fl(-.16, .52), yaw=rad(-14)), m.h); q = q - m.J['ha'][1] + J['ha'][1]; q[:, 2] += 0; v.vertices.foreach_set('co', q.ravel()); v.update(); m.pts.append(q[::500])
        return m.pts
    return act
def climb(name, t0, t1, k, hits, cam, li, wet=0.0, mud=.6, rim=False, part=(3.4, 4.6), below=12, expo=.4):
    @shot(name, t0, t1, expo=expo)
    def f():
        start(wet); niche(k)
        if rim: wallpart(k, part[0], RIM - RISE * k, 60); rimland(60000)
        else: wallpart(k, *part)
        steps(max(1, k - below), k + 1); name == 's11b' and static(np.array([(-4, -4, RISE * k - 9), (4, -4, RISE * k - 9), (4, 4, RISE * k - 9), (-4, 4, RISE * k - 9)]), np.array([(0, 1, 2, 3)]), M['rock'], np.tile((.03, .022, .018), (4, 1))); li(k); cam(k); m, act = carving(k, [h - t0 for h in hits], mud=mud); return act
climb('s10b', 26.5, 28, 44, (27.0, 27.5), lambda k: climbcam(k, 4.2, .15, .72, .1, 40), lambda k: tint((.55, .52, .62), 1.0, (1, .74, .48), 105, k), .5, .8)
climb('s11a', 28, 29, 54, (28.5,), lambda k: climbcam(k, 4.6, -.5, .7, -.25, 34), lambda k: tint((.42, .58, .85), 1.1, (1, .9, .75), 85, k, 7))
climb('s11b', 29, 30, 62, (29.0, 29.5), lambda k: look((-.2 * math.cos(ang(k)), -.2 * math.sin(ang(k)), RISE * k + 5.6), (1.9 * math.cos(ang(k + 1)), 1.9 * math.sin(ang(k + 1)), RISE * k + .15), 25, None), lambda k: tint((.62, .42, .32), 1.0, (1, .60, .34), 130, k, 5), part=(9, 7.5), below=34)
climb('s11c', 30, 31, 73, (30.0, 30.5), lambda k: climbcam(k, 4.4, .5, .72, .3, 38), lambda k: tint(STO, 1.0, (.52, .66, 1), 115, k), 1)
climb('s11d', 31, 32, 85, (31.0, 31.5), lambda k: climbcam(k, 4.9, -.9, 1.15, -.1, 27), lambda k: (tint((.85, .62, .50), 1.0, (1, .76, .52), 70, k, 6), B.sky((.35, .50, .80), (1, .72, .45), 1.1)), rim=True, part=(4, 0))
climb('s11e', 32, 33, 96, (32.0, 32.5), lambda k: climbcam(k, 4.7, .5, .95, .12, 31), lambda k: (tint((.6, .7, .9), 1.0, (1, .86, .66), 50, k, 6), B.sky((.28, .48, .85), (1, .82, .60), 1.15)), rim=True, part=(3.6, 0), expo=.2)
def rimshot(): start(); k = 98; wallpart(k, 3.6, RIM - RISE * k, 60); rimland(80000); steps(k - 12, 100); B.sky((.20, .42, .86), (1, .70, .38), 1.2)
@shot('s12', 33, 35.5, expo=.15)
def s12():
    rimshot(); a = ang(100); o = np.array([math.cos(a), math.sin(a), 0]); sun(tuple(-o * .8 + np.array([o[1], -o[0], 0]) * .5 + np.array([0, 0, -.62])), 9, (1, .74, .44), 1.5); area(tuple(-o * 1.2 + np.array([0, 0, RIM + 2.6])), tuple(o * 3 + np.array([0, 0, RIM + .8])), 170, 2, (1, .86, .68)); t_ = np.array([o[1], -o[0], 0]); c = -o * 1.9 + t_ * -.5; c[2] = RIM + .35; g = o * 3.1; g[2] = RIM + .72; look(c, g, 29, 5.0, 4); m = Man('disc', mud=.6); st = lambda k: on_step(k)[0]; gz = lambda q: np.array([q[0], q[1], RIM + .0]); r1 = step_c(100); e1 = gz(o * (r1 + .28)); e2 = gz(o * (r1 + .42) + t_ * .10); L_ = o * .09; 
    plan = [(0, None), (.10, .50, 1, st(99) - L_ * 1.0), (.55, .95, 0, st(100) + L_), (1.0, 1.42, 1, e1 - t_ * .0 + t_ * .09), (1.45, 1.85, 0, e2 - t_ * .10 + o * .02)]; f0 = [st(98) + L_, st(97) - L_]
    def feet(t):
        f = [q.copy() for q in f0]; toe = [0, 0]
        for q in plan[1:]:
            a_, b_, i, to = q
            if t >= b_: f[i] = to.copy()
            elif t > a_: k = (t - a_) / (b_ - a_); s = ez(k); f[i] = f[i] + (to - f[i]) * s; f[i][2] += .13 * math.sin(math.pi * k); toe[i] = 40 * math.sin(math.pi * k) * (1 - k)
        return f, toe
    y0 = on_step(98)[1]; y1 = math.atan2(o[1], o[0]) + .55
    def pz(t):
        f, toe = feet(t); fs, _ = feet(max(0, t - .10)); c_ = (f[0] + f[1]) / 2 * .5 + (fs[0] + fs[1]) / 2 * .5; lo = min(f[0][2], f[1][2]); hi = max(f[0][2], f[1][2]); root = np.array([c_[0], c_[1], lo]); hz = .485 * m.h + min(.12, (hi - lo) * .45); k = ez(K(t, 1.75, .6)); q = mixp(P(lean=26, nod=2, hands=((.07, .04, -.24), (.09, .04, -.22)), curl=(.5, .7)), P(lean=-5, nod=-16, hands=((-.01, .06, -.29), (-.01, .06, -.29)), curl=(.25, .25)), k); s = math.sin(t * 7) * (1 - k); q = add(q, hands=((.07 * s, 0, 0), (-.07 * s, 0, 0))); q.update(root=root, hip=(0, 0, hz / m.h + .012 * k), yaw=y0 + (y1 - y0) * ez(K(t, .7, 1.0)), fw=f, toe=toe); return breathe(q, t, 1.2 * k)
    def act(t): m.pose(pz(t), t, joints(pz(max(0, t - .10)), m.h)); return m.pts
    return act
DUSK = (.60, .36, .26)
@shot('s13a', 35.5, 36.5)
def s13a():
    pitfloor(6, ((-.2, .7, 1.1),)); steps(1, 9); world(DUSK, .8); area((-1.8, -1.2, 3), (-.2, .7, .5), 62, 1.2, (1, .62, .36)); area((1.8, -.8, 1.4), (-.2, .7, .5), 9, 1, (.6, .7, 1)); look((.15, -1.75, .62), (-.1, .8, .92), 27, 2.55, 3.5); a = Man('talent')
    def act(t): a.pose(dict(breathe(SIT, t, 1.4), root=fl(-.32, .75), yaw=rad(-52), nod=-30 + 10 * ez(K(t, .3, .5)))); return a.pts
    return act
@shot('s13b', 36.5, 37.5)
def s13b():
    pitfloor(6, ((.1, .5, 1.2),)); world(DUSK, .7); area((-1.8, -1.2, 3), (.2, .7, .5), 56, 1.2, (1, .60, .34)); area((1.8, -.8, 1.4), (.2, .7, .5), 9, 1, (.6, .7, 1)); look((-.1, -1.70, .55), (.05, .8, .88), 27, 2.4, 2.8); b = Man('motiv', band=False); a = np.linspace(0, 1, 40); x = -.42 + .62 * a; y = -.12 + .07 * np.sin(a * 9) + .10 * a; p_ = np.stack([x, y, floor_z(x, y) + .012 + .012 * np.abs(np.sin(a * 14))], -1); mesh('lost', loft(p_, .020, .005, (0, 1, .25), 14), grid(14, 50, True), M['cloth'], np.tile((.60, .025, .025), (700, 1)))
    def act(t): b.pose(dict(breathe(SAD, t, 1.4), root=fl(.52, .82), yaw=rad(-140), nod=30 + 6 * ez(K(t, .2, .6))), t); return b.pts
    return act
@shot('s13c', 37.5, 38.5, expo=.15)
def s13c():
    rimshot(); a = ang(100); o = np.array([math.cos(a), math.sin(a), 0]); t_ = np.array([o[1], -o[0], 0]); sun(tuple(-o * .8 + t_ * .5 + np.array([0, 0, -.62])), 9.5, (1, .74, .44), 1.5); area(tuple(-o * 1.2 + np.array([0, 0, RIM + 2.6])), tuple(o * 3 + np.array([0, 0, RIM + .8])), 170, 2, (1, .86, .68)); p0 = o * (step_c(100) + .45); p0[2] = RIM; c = -o * .6 - t_ * .35; c[2] = RIM + .12; g = p0.copy(); g[2] = RIM + 1.28; look(c, g, 25, 4.2, 5.6); m = Man('disc', mud=.6); yaw = math.atan2(-o[1], -o[0]) + .30
    W1 = P(lean=-6, nod=-22, hands=((.05, .15, .245), (.05, .15, .245)), elb=((0, 1, 0), (0, 1, 0)), curl=(1, 1), feet=((.02, .10, 0), (-.02, .10, 0)))
    def pz(t): q = keys([(0, P(lean=10, nod=6, hip=(0, 0, .47), curl=(1, 1), feet=((.02, .10, 0), (-.02, .10, 0)))), (.10, P(lean=12, nod=8, hip=(0, 0, .465), curl=(1, 1), feet=((.02, .10, 0), (-.02, .10, 0)))), (.36, W1, 'out'), (.6, add(W1, hands=((0, 0, .02), (0, 0, .02))))], t); q.update(root=p0, yaw=yaw); return breathe(q, t * 1.5, 1.2)
    def act(t): m.pose(pz(t), t, joints(pz(max(0, t - .07)), m.h)); return m.pts
    return act
@shot('s14', 38.5, 42.4, expo=.35)
def s14():
    n = 41; start(); shaft(-.25, RZ, 40); ground(); rubble(170, clear=((-.9, 1.4, 1.0), (.7, .6, .7))); steps(1, n); rimland(30000, hills=False, RIM=RZ); B.sky((.35, .55, .90), (.8, .85, .95), 1.7); sun((-.12, .17, -1), 7); area((0, -1.5, 3), (0, 1.2, .8), 60, 2, (.75, .85, 1)); area((0, 0, 7.5), (0, 0, 0), 120, 2.5, (.9, .92, 1)); a, b, c = crew(); b.band = False; look((.25, -2.25, .55), (-.05, .85, 3.55), 15.5, None); S['s14']['steps'] = [on_step(k)[0].tolist() for k in range(1, n + 1)]
    th = rad(74); hr = float(wall_r(th, RZ)) - .02; hp = np.array([hr * math.cos(th), hr * math.sin(th), RZ]); st = lambda k: on_step(k)[0]; A1 = fl(-1.35, .95); ya = math.atan2(*(st(1) - A1)[:2][::-1]); f0 = [A1 + (-.07, .07, 0), A1 + (.07, -.07, 0)]; plan = [(1.55, 1.95, 1, st(1) + (.05, -.05, 0)), (2.05, 2.5, 0, st(2) + (-.03, .06, 0)), (2.6, 3.05, 1, st(3) + (.03, -.06, 0)), (3.15, 3.6, 0, st(4) + (-.02, .06, 0))]
    def feet(t):
        f = [q.copy() for q in f0]; toe = [0, 0]
        for a_, b_, i, to in plan:
            if t >= b_: f[i] = to.copy()
            elif t > a_: k = (t - a_) / (b_ - a_); f[i] = f[i] + (to - f[i]) * ez(k); f[i][2] += .12 * math.sin(math.pi * k); toe[i] = 35 * math.sin(math.pi * k) * (1 - k)
        return f, toe
    def act(t):
        f, toe = feet(t); fs, _ = feet(max(0, t - .12)); c_ = (f[0] + f[1] + fs[0] + fs[1]) / 4; lo = min(f[0][2], f[1][2]); hi = max(f[0][2], f[1][2]); k = ez(K(t, 1.4, .3)); yw = ya + (on_step(3)[1] - ya) * ez(K(t, 1.7, 1.0)); s = math.sin(t * 6) * k; q = P(root=(c_[0], c_[1], lo), hip=(0, 0, .488 + min(.09, (hi - lo) * .3)), yaw=yw, lean=14 * k, nod=-34 + 24 * k, fw=f, toe=toe, hands=((.03 + .08 * s, .04, -.27), (.03 - .08 * s, .04, -.27))); a.pose(breathe(q, t)); b.pose(dict(breathe(SAD, t, 1.2), root=fl(.92, .75), yaw=rad(-150 ), nod=26 - 50 * ez(K(t, 2.3, .7))), t); c.pose(dict(breathe(P(nod=34, lean=10, hip=(-.02, 0, .495)), t), root=hp, yaw=th + math.pi)); return a.pts + b.pts + c.pts
    return act


def run(name, out, thr, only=None, spp=6, pc=100):
    s = S[name]; d = f'{out}/{name}'; os.makedirs(d, exist_ok=True); n0, n1 = round(s['t0'] * FPS), round(s['t1'] * FPS); todo = [n for n in range(n0, n1, s['every']) if not os.path.exists(f'{d}/{n:05d}.json')] if only is None else only
    if not todo: return
    M.pop('niche', None); act = s['f'](); setup(pc, spp, thr, s['expo']); cy = s['crop']; clip = lambda b: b if cy is None else (b[0], max(b[1], cy[0]), b[2], min(b[3], cy[1]))
    if not s['full'] and not os.path.exists(f'{d}/plate.png'):
        hide = []; act(0); B.sc.cycles.samples = 26 if pc > 50 else 5
        for o in list(B.sc.objects):
            if o.type == 'MESH' and (o.name.split('.')[0] in ('chips', 'blk', 'deb') or o.name.startswith(('talent', 'motiv', 'disc'))): o.hide_render = True; hide.append(o)
        shoot(f'{d}/plate_.png', None if cy is None else (0, cy[0], 1, cy[1])); os.rename(f'{d}/plate_.png', f'{d}/plate.png')
        for o in hide: o.hide_render = False
        B.sc.cycles.samples = spp
    for n in todo:
        t0 = time.time(); pts = act(n / FPS - s['t0']); b = None if s['full'] else [float(x) for x in clip(region(pts))]; shoot(f'{d}/{n:05d}.png', b); j = dict(box=b, crop=cy)
        if 'tags' in s: j['tags'] = project(s['tags']).tolist()
        if 'steps' in s: j['steps'] = project(s['steps']).tolist()
        json.dump(j, open(f'{d}/{n:05d}.json', 'w')); print(name, n, b and round((b[2] - b[0]) * (b[3] - b[1]), 2), round(time.time() - t0, 1), flush=True)
if __name__ == '__main__':
    out, mode, a = sys.argv[1:4]
    if mode == 'render': [run(x, out, int(sys.argv[4]) if len(sys.argv) > 4 else 0) for x in a.split(',')]
    else:
        for x in sys.argv[3:]:
            q = x.split(':'); run(q[0], out, 2, [round(float(t) * FPS) for t in q[1:]], 6, 40)
