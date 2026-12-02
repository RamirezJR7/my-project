import os, sys
sys.path.insert(0, "/home/user/my-project/account-skills/2d-animation")
from engine import render as R, shots as SH
from PIL import Image
P, OUT, OV = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(OUT, exist_ok=True)
R.setup(P); tl = R._G["tl"]
wc = Image.open(f"{OV}/wm_center_v2.png"); ws = Image.open(f"{OV}/wm_small.png"); sub = Image.open(f"{OV}/subscribe_card.png")
def fade(im, a): im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a))); return im
wc7, ws55 = fade(wc, .07), fade(ws, .55)
for k, (i, q, card) in enumerate([(0, .75, 0), (2, .6, 0), (19, .9, 0), (22, .5, 0), (14, .5, 0), (45, .6, 1)]):
    shot = SH.build(tl.shots[i], tl, R._G["cast"], R._G["env"]); f = shot.f0 + int((shot.f1 - shot.f0 - 1) * q); fr = R.Frame()
    R.draw_frame(shot, fr, f, False, False); p = f"{OUT}/_raw.png"; fr.image().save(p, R.skia.kPNG)
    im = Image.open(p).convert("RGBA")
    im.alpha_composite(wc7, ((1920 - wc.width) // 2, (1080 - wc.height) // 2)); im.alpha_composite(ws55, (48, 40))
    if card: im.alpha_composite(sub, (1920 - sub.width - 40, 1080 - sub.height - 50))
    o = f"{OUT}/demo_{k + 1}.jpg"; im.convert("RGB").save(o, quality=90); print(o)
os.remove(f"{OUT}/_raw.png")
