"""Short animated demo (no voice): McDonald's opening, 7 shots, music + SFX. usage: render i n | join | mix"""
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mcd_frames import *   # kit + Bangla helpers + polaroid/IMG + characters

SH = [("street", 0.0, 7.0), ("burger", 7.0, 14.0), ("land", 14.0, 21.0), ("card", 21.0, 24.5),
      ("diner", 24.5, 32.0), ("office", 32.0, 40.0), ("tease", 40.0, 44.5)]
T = {n: (a, b) for n, a, b in SH}; END = SH[-1][2]


def slide(c, gt, t0, fx, fy, rot0, draw):
    k = back(K(gt, t0, .55), 1.3); c.save(); c.translate(lerp(fx, 0, k), lerp(fy, 0, k)); c.rotate(rot0 * (1 - k)); draw(); c.restore()


def s_street(c, t, gt):
    burger_shop(c, t)
    wk = K(gt, .1, 1.5); x = lerp(60, 780, ease_out(wk)); walking = wk < .97; ph = gt * 11
    c.drawOval(skia.Rect(x - 110, 978, x + 110, 1020), fp((0, 0, 0), 120, blur=8))
    shock = gt > 2.4
    draw_char3(c, x, 1000, 1.0, CUST, face=.72 if walking else .55, eyes='closed' if blink(gt, 2.6, .4) else ('wide' if shock else 'dot'),
               mouth='o' if shock else 'smile', brow=.8 if shock else .2,
               arms=('down', 'pocket') if walking else ('down', ('pocket', 'present', K(gt, 2.2, .3))),
               tilt=3 * math.sin(ph) if walking else 1.5 * math.sin(gt * 2.4), bob=7 * abs(math.sin(ph)) if walking else 2 + 2 * math.sin(gt * 2.4),
               squash=.05 * math.sin(K(gt, 1.6, .25) * math.pi), light=-1, rim='#FFE6B0', legs=walk_legs(ph) if walking else None)
    street_light(c, x)
    price_tag(c, 1245, 300, K(gt, 2.3, .3), "১৫ সেন্ট", sway=3 * math.sin(gt * 5) * (1 - K(gt, 2.3, 1.2)))
    bn_tag(c, "ক্যালিফোর্নিয়া · ১৯৪৮", K(gt, .5, 1.0))
    pop_label(c, gt, 4.2, [("দুনিয়ার সবচেয়ে বড়", 64, CREAM), ("বার্গার কোম্পানি", 96, LIME)], 1380, 860, rot=-3)


def s_burger(c, t, gt):
    g = gt - T["burger"][0]; table_bg(c)
    slide(c, g, .1, -1400, 120, -25, lambda: polaroid(c, "burger", 760, 470, 720, 480, -5))
    xu = K(g, 1.6, .7)
    if xu > 0:
        c.save(); c.translate(760, 470); c.rotate(-5)
        for i, (a, b) in enumerate((((-300, -200), (300, 200)), ((300, -200), (-300, 200)))):
            u = K(g, 1.6 + i * .35, .35)
            if u > 0: c.drawLine(a[0], a[1], lerp(a[0], b[0], u), lerp(a[1], b[1], u), ink(16, RED))
        c.restore()
    pop_label(c, g, 3.0, [("আসল সম্পদ", 76, CREAM), ("বার্গার না!", 130, LIME)], 1480, 330, rot=-5)


def s_land(c, t, gt):
    g = gt - T["land"][0]; table_bg(c)
    def dalil():
        c.save(); c.translate(1340, 600); c.rotate(5)
        c.drawRect(skia.Rect(-322, -258, 342, 282), fp((60, 40, 10), 70, blur=12)); rect(c, -330, -270, 330, 270, '#F3E9CC', LW)
        bn(c, "জমির দলিল", 0, -180, 62, INK)
        for i in range(6): c.drawLine(-270, -100 + i * 46, 270 - (i * 41) % 110, -100 + i * 46, ink(5, '#9A9AA8'))
        rect(c, -250, 150, -90, 230, '#E6DCC0', LW * .6); c.restore()
    slide(c, g, .1, 1300, -200, 20, dalil)
    slide(c, g, .6, -1400, 100, -20, lambda: polaroid(c, "sale", 640, 470, 640, 430, -6))
    bn_stamp(c, "জমি!", 1360, 860, (g - 2.6) / .9, rot=-12, size=120)
    pop_label(c, g, 4.0, [("আসল সম্পদ: জমি আর বাড়ি", 70, LIME)], 760, 960, rot=-2)


def s_card(c, t, gt):
    g = gt - T["card"][0]; c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp((0, 0, 0)))
    words = "তাহলে বার্গার কেন বেচে?".split(); k = sum(1 for i in range(len(words)) if g >= .3 + i * .35)
    full = bn_w(" ".join(words), 150, "galada")
    if k: bn(c, " ".join(words[:k]), W / 2 - full / 2, H / 2 + 50, 150, '#FFFFFF', font="galada", align="left", skew=0)


def s_diner(c, t, gt):
    g = gt - T["diner"][0]; z = 1 + .06 * ease(K(g, 0, 7.5))
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2); img_cover(c, IMG["diner"], -40, -30, W + 40, H + 30); c.restore()
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp((8, 10, 24), 120))
    for i, (x, face) in enumerate(((640, .5), (1000, -.45))):
        u = K(g, .2 + i * .3, .35)
        if u <= 0: continue
        c.drawOval(skia.Rect(x - 110, 1030, x + 110, 1070), fp((0, 0, 0), 140 * u, blur=8))
        draw_char3(c, x, 1050 + 300 * (1 - back(u, 1.4)), 1.08, BRO, face=face, eyes='closed' if blink(g, 2.4, i) else 'dot', mouth='smile',
                   arms=(('down', 'hip', K(g, 1.2 + i * .2, .3)), 'down') if face > 0 else ('down', ('down', 'hip', K(g, 1.4, .3))),
                   bob=2 + 2 * math.sin(g * 2.6 + i), squash=.06 * math.sin(K(g, .55 + i * .3, .25) * math.pi), light=-1, rim='#FFE6B0')
    add_light(c, 820, 300, 700, '#FFD98A', 40)
    pop_label(c, g, 2.2, [("সবসময় ভিড়!", 110, LIME)], 1470, 250, rot=-4)
    bn_lower_third(c, "দুই ভাই", "দ্রুত রান্নাঘর · ১৯৪৮", g - 3.2, 1180, 930)
    f = skia.Font(KALAM, 24); c.drawString(CREDIT["diner"], 40, 60, f, fp('#FFFFFF', 170))


def s_office(c, t, gt):
    g = gt - T["office"][0]; office_set(c, t)
    rect(c, 1500, 170, 1660, 350, '#F7F3E8', LW); rect(c, 1500, 170, 1660, 220, '#C8242C', LW)
    bn(c, "এপ্রিল", 1580, 210, 34, CREAM); bn(c, "১৯৫৪", 1580, 306, 58, INK)
    for i in range(8):
        u = pop(K(g, 1.8 + i * .22, .25))
        if u <= 0: continue
        mx = 1270 + i * 64; c.save(); c.translate(mx, 770); c.scale(u, u)
        rect(c, -18, -70, 18, 0, '#B9BCC6', LW * .6, r=6); rect(c, -12, -120, 12, -70, '#D8DCE6', LW * .5, r=4); c.restore()
    wk = K(g, .1, 1.3); x = lerp(-150, 1005, ease_out(wk)); walking = wk < .97; ph = g * 11
    c.drawOval(skia.Rect(x - 105, 1000, x + 105, 1044), fp((0, 0, 0), 110, blur=8))
    draw_char3(c, x, 1024, 1.08, KROC, face=.7 if walking else .5, eyes='closed' if blink(g, 2.3, .3) else ('wide' if g > 3.8 else 'half'),
               mouth='open' if g > 3.8 else 'smirk', brow=.9 if g > 3.8 else .5,
               arms=('down', 'down') if walking else ('pocket', ('down', 'gesture', K(g, 1.6, .3))),
               tilt=3 * math.sin(ph) if walking else 1.2 * math.sin(g * 2.2), bob=7 * abs(math.sin(ph)) if walking else 3 + 3 * math.sin(g * 3.1),
               squash=.05 * math.sin(K(g, 1.4, .25) * math.pi), light=1, rim='#FFE6B0', legs=walk_legs(ph) if walking else None)
    office_light(c)
    bn_lower_third(c, "রে ক্রক", "মিল্কশেক মেশিনের সেলসম্যান · ১৯৫৪", g - 1.2, 120, 930)
    pop_label(c, g, 4.2, [("এক দোকান,", 70, CREAM), ("৮টা মেশিন!", 120, LIME)], 1560, 360, rot=-4)


def s_tease(c, t, gt):
    g = gt - T["tease"][0]; c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp((0, 0, 0)))
    bn(c, "পরের অংশে...", W / 2, H / 2 - 60, 90, GOLD, font="galada", skew=0, alpha=K(g, .2, .4))
    bn(c, "এক হিসাবরক্ষকের এক বুদ্ধি", W / 2, H / 2 + 90, 120, '#FFFFFF', font="galada", skew=0, alpha=K(g, 1.0, .5))


SHOTS2 = [("street", s_street, 1.0, 1.07, (960, 560), (990, 560), 0, True, .62, False),
          ("burger", s_burger, 1.02, 1.08, (960, 540), (930, 520), 1.5, False, .46, False),
          ("land", s_land, 1.02, 1.08, (960, 540), (1000, 560), -1.5, True, .46, False),
          ("card", s_card, 1.0, 1.03, (960, 540), (960, 540), 0, False, 0, True),
          ("diner", s_diner, 1.0, 1.0, (960, 540), (960, 540), 0, True, .55, False),
          ("office", s_office, 1.0, 1.06, (960, 548), (920, 548), 0, False, .66, False),
          ("tease", s_tease, 1.0, 1.02, (960, 540), (960, 540), 0, False, 0, True)]
STAMP_T = T["land"][0] + 2.6


def frame2(surf, idx, f):
    name, fn, z0, z1, f0, f1, rot, whip, vig, card = SHOTS2[idx]; s0, s1 = T[name]
    n0, n1 = int(round(s0 * FPS)), int(round(s1 * FPS)); gt = f / FPS; u = (f - n0) / max(n1 - n0 - 1, 1)
    c = surf.getCanvas(); c.clear(C((0, 0, 0))); c.save()
    e = ease(u); z = lerp(z0, z1, e); fx, fy = lerp(f0[0], f1[0], e), lerp(f0[1], f1[1], e)
    wx = sig = 0; wk = n1 - f; pw = idx > 0 and SHOTS2[idx - 1][7]
    if whip and wk <= 5: wx = -((6 - wk) ** 2) * 34; sig = (6 - wk) * 16
    if pw and f - n0 < 4: wx = (4 - (f - n0)) ** 2 * 52; sig = (4 - (f - n0)) * 18
    shx = shy = 0
    if STAMP_T <= gt < STAMP_T + .35: kk = 1 - (gt - STAMP_T) / .35; shx = 16 * kk * math.sin(gt * 90); shy = 12 * kk * math.cos(gt * 77)
    c.translate(W / 2 + wx + shx, H / 2 + shy); c.scale(z, z); c.rotate(rot * (e - .5)); c.translate(-fx, -fy)
    fn(c, gt, gt); c.restore()
    if not card: finish(surf); vignette(c, vig)
    if sig:
        img = surf.makeImageSnapshot(); c.clear(C((0, 0, 0))); bp = skia.Paint(); bp.setImageFilter(skia.ImageFilters.Blur(sig, 0.01, skia.TileMode.kClamp)); c.drawImage(img, 0, 0, skia.SamplingOptions(), bp)


def render2(idx):
    name = SHOTS2[idx][0]; s0, s1 = T[name]; n0, n1 = int(round(s0 * FPS)), int(round(s1 * FPS))
    out = f"{HERE}/shots/m{idx:02d}_{name}.mp4"; surf = skia.Surface(W, H)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(n0, n1): frame2(surf, idx, f); p.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    p.stdin.close(); p.wait(); print("done", out)


def mix():
    import numpy as np, soundfile as sf, audiolib as A
    SR = A.SR; N = int(SR * (END + .5)); hz = A.hz; bpm = 100; beat = 60 / bpm; e8 = beat / 2; bar = 4 * beat
    music = np.zeros((N + SR * 2, 2)); prog = [(45, [57, 60, 64]), (41, [53, 57, 60]), (38, [50, 53, 57]), (40, [52, 56, 59])]
    walk = [[0, 3, 7, 3], [0, 4, 7, 4], [0, 3, 7, 10], [0, 4, 7, 11]]
    mot = [[76, None, 75, 76, None, 72, None, None], [None, 69, None, 72, 71, None, 69, None], [77, None, 76, 74, None, 72, None, 74], [None, 71, 72, None, 76, None, 80, None]]
    c0, c1 = T["card"]; t = 0.0; bi = 0
    while t < END:
        r, ch = prog[bi % 4]
        if not (t + bar * .5 > c0 and t < c1 - .1):
            A.place(music, A.accordion([hz(n) for n in ch], bar * .98, .05), t, 1.0, -.2)
            for i, o in enumerate(walk[bi % 4]): A.place(music, A.bass(hz(r + o), beat * .95, .5), t + i * beat)
            for i in (1, 3): A.place(music, A.pluck(hz(ch[0] + 12), .2, .16) + A.pluck(hz(ch[2] + 12), .2, .16), t + i * beat, 1.0, .25)
            for i, n in enumerate(mot[bi % 4]):
                if n: A.place(music, A.vibes(hz(n), .8, .13), t + i * e8, 1.0, -.3 + .08 * i)
            for i in range(8): A.place(music, A.brush(.05 if i % 2 == 0 else .03), t + i * e8, 1.0, .3)
        t += bar; bi += 1
    music = music[:N]; tt = np.arange(N) / SR; g = np.ones(N); g[(tt > c0 - .05) & (tt < c1)] = 0; g = A.lp(g, 10, 1)
    music *= (g * np.minimum(1, tt / .4) * np.clip((END + .3 - tt) / 1.2, 0, 1))[:, None]
    sfx = np.zeros((N, 2)); P = lambda x, t, gg=.6, pan=0.0: A.place(sfx, x, t, gg, pan)
    for n in ("burger", "land", "card", "office", "tease"): P(A.whoosh(.5), T[n][0] - .3, .45)
    for i in range(5): P(A.step(), .15 + i * .29, .5, -.5 + i * .15)
    P(A.popfx(), 2.3, .7, .3); P(A.popfx(300), 4.2, .6)
    b = T["burger"][0]; P(A.paper(), b + .1, .8, -.3); P(A.scribble(.35), b + 1.6, .7); P(A.scribble(.35), b + 1.95, .7); P(A.popfx(), b + 3.0, .7, .3)
    l = T["land"][0]; P(A.paper(), l + .1, .8, .4); P(A.paper(), l + .6, .8, -.4); P(A.thud(True), l + 2.6, 1.0); P(A.popfx(), l + 4.0, .6)
    P(A.boom(), c0, .8)
    d = T["diner"][0]; P(A.popfx(320), d + .2, .6, -.3); P(A.popfx(380), d + .5, .6, .3); P(A.popfx(), d + 2.2, .7); P(A.popfx(300), d + 3.2, .5)
    o = T["office"][0]
    for i in range(4): P(A.step(), o + .15 + i * .29, .45, -.6 + i * .15)
    for i in range(8): P(A.tick(), o + 1.8 + i * .22, .6, -.3 + i * .08)
    P(A.popfx(300), o + 1.2, .5); P(A.ding(), o + 3.8, .6); P(A.popfx(), o + 4.2, .7)
    P(A.boom(), T["tease"][0], .6)
    mix = music * .45 + sfx * .6; mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    sf.write(f"{HERE}/mcd_mix.wav", mix.astype(np.float32), SR); print("mix ok")


if __name__ == "__main__":
    if sys.argv[1] == "render":
        i, n = int(sys.argv[2]), int(sys.argv[3])
        for idx in range(len(SHOTS2)):
            if idx % n == i: render2(idx)
    elif sys.argv[1] == "join":
        lst = f"{HERE}/shots/mlist.txt"; open(lst, "w").write("".join(f"file '{HERE}/shots/m{i:02d}_{s[0]}.mp4'\n" for i, s in enumerate(SHOTS2)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{HERE}/mcd_video.mp4"], check=True); print("joined")
    elif sys.argv[1] == "mix": mix()
    elif sys.argv[1] == "stills":
        surf = skia.Surface(W, H)
        for t_ in [float(x) for x in sys.argv[2].split(",")]:
            idx = next(i for i, s in enumerate(SHOTS2) if T[s[0]][0] <= t_ < T[s[0]][1]); frame2(surf, idx, int(round(t_ * FPS)))
            surf.makeImageSnapshot().save(f"{HERE}/shots/ms_{t_:05.1f}.png", skia.kPNG)
        print("stills ok")
