#!/usr/bin/env python3
"""Animated Story style demo (categories/animated-story, aivxer 2D puppet kit, skia) — same bridge-guard story, 8 s, 16:9, silent.
usage: python3 aivxer_demo.py stills 1.0,4.0,...  |  python3 aivxer_demo.py render <outdir>"""
import os, sys, math
KIT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../categories/2d-animation/original-aivxer/demo"))
sys.path.insert(0, KIT)
from base import *  # noqa  (kit3: draw_char3, night, add_light, finish, vignette ... + sky, stars, moon, far_city)
import skia
# Bangla text helpers straight from the category demo (para/bn/pop_label/bn_tag/bn_stamp)
src = open(os.path.join(KIT, "demo.py"), encoding="utf-8").read()
_code = src.split("# ------------------------------------------------------------ Bangla text")[1].split("# ------------------------------------------------------------ props")[0]
_code = _code.split("\n", 1)[1]
g = dict(globals(), FD=os.path.expanduser("~/vid/fonts/"), tl=skia.textlayout); exec(_code, g)
bn, pop_label, bn_tag, bn_stamp, bnum = g["bn"], g["pop_label"], g["bn_tag"], g["bn_stamp"], g["bnum"]

DUR = 8.0
GUARD = dict(skin='#D9A878', skin_d='#BD8B5E', suit='#A3241C', suit_d='#7A1A14', shirt='#E8DCC0', tie='#E0A93A', hair='slick', hair_col='#2A1E18', pants='#4A3020')
SHOTS = [(0.0, 3.0), (3.0, 5.6), (5.6, 8.0)]


def helmet(c, x, y, s, tilt=0.0, lift=0.0):
    """Roman helmet on a draw_char3 head (feet x,y, scale s)."""
    c.save(); c.translate(x, y + (HEAD_CY - 34) * s - lift); c.rotate(tilt); c.scale(s, s)
    dome = skia.Path(); dome.moveTo(-112, 0); dome.cubicTo(-120, -150, 120, -150, 112, 0); dome.close()
    shape(c, dome, '#B8BCC6', LW); c.drawLine(-112, -8, 112, -8, ink(LW * .8))
    crest = skia.Path(); crest.moveTo(-70, -95); crest.cubicTo(-60, -190, 60, -190, 70, -95); crest.close()
    shape(c, crest, '#C8242C', LW)
    for k in range(-50, 60, 20): c.drawLine(k, -110, k * 1.1, -160, ink(3, '#7E1C24'))
    c.drawRect(skia.Rect(-60, -100, -30, -20), fp('#FFFFFF', 70))
    c.restore()


def spear(c, x, y, s):
    c.drawLine(x, y, x, y - 560 * s, ink(9 * s, '#5A3A22'))
    poly(c, [(x - 18 * s, y - 540 * s), (x, y - 610 * s), (x + 18 * s, y - 540 * s)], '#D9DDE6', LW)


def bridge_set(c, t):
    sky(c, '#0A1136', '#2A3A8E', 760); stars(c, t); moon(c, 1560, 170, 54)
    far_city(c, 640, seed=5)
    c.drawRect(skia.Rect(-400, 640, W + 400, H + 200), fp('#13306A'))                       # river
    for i in range(14):
        x = (i * 160 + t * 60) % (W + 300) - 150; y = 760 + (i % 4) * 70
        c.drawLine(x, y, x + 70, y, ink(4, '#3B66B8'))
    poly(c, [(-300, 880), (W + 300, 880), (W + 300, 960), (-300, 960)], '#7A4A28', LW)        # deck
    for i in range(-2, 26): c.drawLine(i * 90, 880, i * 90 - 6, 960, ink(3, '#4E2E18'))
    for i in range(-2, 14):
        rect(c, i * 170 - 14, 960, i * 170 + 14, 1180, '#5A3A22', LW)
    c.drawLine(-300, 700, W + 300, 700, ink(LW * 2.2, '#5A3A22'))
    for i in range(-2, 14): rect(c, i * 170 - 8, 700, i * 170 + 8, 880, '#6B4428', LW * .8)
    rect(c, 1260, 620, 1300, 880, '#2A2A30', LW)                                             # lamp post
    circ(c, 1280, 600, 26, '#FFE7A8', LW)


def shot_bridge(c, t):
    bridge_set(c, t)
    bob = math.sin(t * 3.2) * 4
    spear(c, 1010, 900, 1.0)
    draw_char3(c, 900, 900, 1.0, GUARD, face=0.35, eyes='closed' if blink(t, 2.3, .3) else 'dot', mouth='flat', brow=.25,
               arms=('down', 'hold'), bob=bob, light=1)
    helmet(c, 900, 900 - bob, 1.0)
    night(c, [('pool', 1280, 640, 520, .95), ('oval', 1000, 900, 460, 110, .85), ('pool', 1560, 170, 260, .6)], '#4A5A9A')
    add_light(c, 1280, 600, 200, '#FFF0B4', 170); add_light(c, 1280, 640, 480, '#FFD98A', 50)
    yr = max(1, min(30, int(round(1 + 29 * min(1, max(0, (t - .5) / 1.9))))))
    pop_label(c, t, .35, [("টানা", 64, CREAM), (f"{bnum(yr)} বছর!", 120, LIME)], 520, 330, rot=-5)
    bn_tag(c, "নদীর সেতু · পাহারা", K(t, .2, 1))


def shot_close(c, t):
    sky(c, '#141B4A', '#3A4AA0', 1080)
    c.drawRect(skia.Rect(-400, 900, W + 400, H + 400), fp('#7A4A28'))
    lift = ease_out(K(t, 3.3, .5)) * 150
    shock = t > 4.05
    draw_char3(c, 760, 1500, 2.2, GUARD, face=-.25, eyes='wide' if shock else ('closed' if blink(t, 2.2, .1) else 'dot'),
               mouth='open' if shock else 'flat', brow=-.3 if shock else .2, sweat=K(t, 4.1, .8) if shock else -1, arms=('hat', 'down'), light=1,
               squash=.05 * math.sin(min(1, K(t, 4.05, .3)) * math.pi))
    helmet(c, 760, 1500, 2.2, tilt=-ease_out(K(t, 3.3, .5)) * 0.4, lift=lift)
    night(c, [('pool', 900, 420, 900, .7), ('pool', 1500, 420, 600, .5)], '#5A69B6')
    add_light(c, 1500, 380, 700, '#FFD98A', 36)
    if t > 3.75:  # the carved message, hand-lettered pop
        pop_label(c, t, 3.75, [("হেলমেটের ভেতরে লেখা:", 60, CREAM), ("সেতুটা নিরাপদ না!", 104, LIME)], 1420, 380, rot=-4)
    bn_stamp(c, "সতর্ক", 1450, 820, K(t, 4.6, .6), rot=-10, size=96)


def shot_under(c, t):
    c.drawRect(skia.Rect(-400, -400, W + 400, H + 400), fp('#1E2238'))
    c.drawRect(skia.Rect(-400, 860, W + 400, H + 400), fp('#13306A'))
    rect(c, -300, 40, W + 300, 150, '#7A4A28', LW)
    snap = ease_out(K(t, 6.6, .6))
    for i, x in enumerate((360, 760, 1160, 1560)):
        c.save()
        if i == 2: c.rotate(snap * 12, x, 1000)
        rect(c, x - 52, 150, x + 52, 1000, '#6B4428', LW)
        for k in range(5):
            r = (math.sin(i * 7.1 + k * 2.3) + 1) / 2
            oval(c, x - 34 + r * 30, 230 + k * 150, x + 4 + r * 40, 262 + k * 150, '#3E5B22', LW * .7)
        c.restore()
    if t > 6.0:  # crack draws on the third pile
        cr = skia.Path(); cr.moveTo(1150, 480); pts = [(1180, 520), (1146, 556), (1184, 600), (1150, 640)]
        n = int(len(pts) * min(1, K(t, 6.0, .5))) or 1
        for p in pts[:n]: cr.lineTo(*p)
        c.drawPath(cr, ink(10, GOLD))
    night(c, [('pool', 960, 140, 700, .8), ('oval', 960, 560, 700, 260, .6)], '#3C4A8A')
    add_light(c, 960, 100, 500, '#FFD98A', 40)
    pop_label(c, t, 5.8, [("নিচে কাঠের খুঁটি", 62, CREAM), ("পচে যাচ্ছিল!", 104, LIME)], 520, 330, rot=-5)


FLASH = 7.15
_FROZEN = {}


def frame(surf, t):
    c = surf.getCanvas(); c.clear(C((0, 0, 0)))
    idx = 0 if t < 3.0 else (1 if t < 5.6 else 2)
    s0, s1 = SHOTS[idx]; u = (t - s0) / (s1 - s0); e = ease(u)
    z = lerp(1.0, 1.08, e); wx = sig = 0
    left = s1 - t
    if idx < 2 and left < 5 / 30: k = 6 - left * 30; wx = -(k ** 2) * 34; sig = k * 16
    if idx > 0 and t - s0 < 4 / 30: k = 4 - (t - s0) * 30; wx = k ** 2 * 52; sig = k * 18
    shx = 16 * (1 - K(t, 4.05, .35)) * math.sin(t * 90) if 4.05 <= t < 4.4 else 0
    shx += 18 * (1 - K(t, 6.6, .35)) * math.sin(t * 90) if 6.6 <= t < 6.95 else 0
    if idx == 2 and t >= FLASH:  # camera flash → polaroid freeze (tilt), red marker ring, hand-lettered payoff
        if "img" not in _FROZEN:
            s = skia.Surface(W, H); frame_raw(s, FLASH - .01); _FROZEN["img"] = s.makeImageSnapshot()
        uu = ease_out(K(t, FLASH, .45))
        c.drawRect(skia.Rect(0, 0, W, H), fp('#121522'))
        sc = lerp(1.0, .62, uu); rot = lerp(0, -4, uu)
        c.save(); c.translate(W / 2, lerp(H / 2, H / 2 - 70, uu)); c.rotate(rot); c.scale(sc, sc)
        c.drawRect(skia.Rect(-W / 2 - 60, -H / 2 - 60, W / 2 + 60, H / 2 + 230), fp((0, 0, 0), 150 * uu, blur=30))
        rect(c, -W / 2 - 50 * uu, -H / 2 - 50 * uu, W / 2 + 50 * uu, H / 2 + 210 * uu, '#F4EFE2', LW * uu)
        c.drawImage(_FROZEN["img"], -W / 2, -H / 2)
        ru = K(t, FLASH + .3, .4)
        if ru > 0:
            ring = skia.Path(); ring.addArc(skia.Rect(60, -420, 420, -20), 210, 360 * ease(ru)); c.drawPath(ring, ink(14, RED))
        if t > FLASH + .45: bn(c, "পাগল না — সে-ই ঠিক ছিল", 0, H / 2 + 150, 84, INK, font="atma", alpha=K(t, FLASH + .45, .3), skew=-.1)
        c.restore()
        fl = 1 - K(t, FLASH, .22)
        if fl > 0: c.drawRect(skia.Rect(0, 0, W, H), fp('#FFFFFF', 255 * fl))
    else:
        c.save(); c.translate(W / 2 + wx + shx, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        (shot_bridge, shot_close, shot_under)[idx](c, t); c.restore()
        finish(surf); vignette(c, .6)
        if sig:
            img = surf.makeImageSnapshot(); c.clear(C((0, 0, 0)))
            bp = skia.Paint(); bp.setImageFilter(skia.ImageFilters.Blur(sig, 0.01, skia.TileMode.kClamp)); c.drawImage(img, 0, 0, skia.SamplingOptions(), bp)
    badge(c)


def frame_raw(surf, t):
    c = surf.getCanvas(); c.clear(C((0, 0, 0))); c.save(); c.translate(W / 2, H / 2); c.scale(1.08, 1.08); c.translate(-W / 2, -H / 2)
    shot_under(c, t); c.restore(); finish(surf); vignette(c, .6)


def badge(c):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(24, 24, 640, 120), 14, 14), fp((0, 0, 0), 185))
    bn(c, "Style: Animated Story (aivxer)", 44, 74, 40, "#FFFFFF", font="baloo", align="left", skew=0)
    bn(c, "categories/animated-story · 16:9", 46, 108, 26, "#CFCFCF", font="baloo", align="left", skew=0)


if __name__ == "__main__":
    cmd = sys.argv[1]; surf = skia.Surface(W, H)
    if cmd == "stills":
        out = sys.argv[3] if len(sys.argv) > 3 else "."
        os.makedirs(out, exist_ok=True)
        for x in sys.argv[2].split(","):
            frame(surf, float(x)); surf.makeImageSnapshot().save(f"{out}/s_{float(x):05.2f}.jpg", skia.kJPEG)
    elif cmd == "render":
        out = sys.argv[2]; os.makedirs(out, exist_ok=True)
        for f in range(int(DUR * 30)):
            frame(surf, f / 30); surf.makeImageSnapshot().save(f"{out}/f{f:04d}.jpg", skia.kJPEG)
        print("done")
