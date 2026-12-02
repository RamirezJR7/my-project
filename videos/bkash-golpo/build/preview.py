import os, sys, json
sys.path.insert(0, "/home/user/my-project/account-skills/2d-animation")
from engine import render as R, shots as SH
from PIL import Image
P = sys.argv[1]; OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True); OV = os.path.dirname(P) + "/ovl"
picks = [(0, .75), (2, .6), (19, .9), (22, .6), (39, .7), (45, .6), (62, .5)]
R.setup(P); tl = R._G["tl"]
POS = [(48, 40), (48, 470), (560, 34)]
def wm_pos(t): return POS[int(t // 10) % 3]
wc = Image.open(f"{OV}/wm_center.png"); ws = Image.open(f"{OV}/wm_small.png")
def fade(im, a): im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a))); return im
wc13, ws55 = fade(wc, .13), fade(ws, .55)
outs = []
for k, (i, q) in enumerate(picks):
    shot = SH.build(tl.shots[i], tl, R._G["cast"], R._G["env"]); f = shot.f0 + int((shot.f1 - shot.f0 - 1) * q); fr = R.Frame()
    if shot.pol and f / 30 >= shot.pol["t"]: R.draw_frame(shot, fr, int(shot.pol["t"] * 30 + 1), False, False)
    R.draw_frame(shot, fr, f, False, False); p = f"{OUT}/_raw.png"; fr.image().save(p, R.skia.kPNG)
    im = Image.open(p).convert("RGBA"); t = f / 30
    im.alpha_composite(wc13, ((1920 - wc.width) // 2, (1080 - wc.height) // 2)); im.alpha_composite(ws55, wm_pos(t))
    o = f"{OUT}/preview_{k + 1}.jpg"; im.convert("RGB").save(o, quality=90); outs.append(o); print(o, f"shot {i} t={t:.1f}s")
fc = Image.open(f"{OV}/follow_card.png").convert("RGBA"); o = f"{OUT}/preview_7_follow.jpg"; fc.convert("RGB").save(o, quality=90); print(o)
os.remove(f"{OUT}/_raw.png")
