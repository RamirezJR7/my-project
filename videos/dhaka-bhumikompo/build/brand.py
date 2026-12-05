"""JR brand + one-word subtitles + animated follow card, per frame (9:16 3D short).
usage: python3 brand.py <frames_in> <frames_out> [a b]
- centre JR logo (~12 % width, 7 %), corner JR watermark fixed top-left just under the 14 % line (55 %), whole video until the end card
- one word at a time (brand/subs/subs.json), strip at y=TOP (920..1340, above the bottom 30 %)
- follow card arrives during the last line (TFC) and holds to the end"""
import json, os, sys
from multiprocessing import Pool
from PIL import Image, ImageChops
FIN, FOUT = sys.argv[1], sys.argv[2]
A, B = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 3823)
TFC = 123.02 - 0.1                       # last line "কিন্তু ওই কয়েক সেকেন্ডে..." starts at 123.02 s
os.makedirs(FOUT, exist_ok=True)
L = lambda p: Image.open(p).convert("RGBA")
def alpha(im, a):
    im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a))); return im
WC = alpha(L("brand/wm_center.png"), 0.07)
WS = alpha(L("brand/wm_small.png"), 0.55)
SUB = json.load(open("brand/subs/subs.json")); TOP = SUB["top"]
STRIPS = {}
LAY = {k: L(f"brand/layers/{k}.png") for k in ["question", "logo", "id0", "id1", "id2", "btn", "btn_on", "cursor"]}
clamp = lambda x: max(0.0, min(1.0, x))
def word_at(t):
    for ch in SUB["chunks"]:
        if ch["s"] - 0.03 <= t < ch["show_to"]: return ch["words"][0]["png"]
    return None
def card(base, t):
    k = t - TFC; W, H = base.size
    bg = Image.new("RGBA", (W, H), (0, 0, 0, int(215 * clamp(k / 0.3)))); base.alpha_composite(bg)
    base.alpha_composite(alpha(LAY["question"], clamp((k - 0.15) / 0.3)))
    lk = clamp((k - 0.3) / 0.5)
    if lk > 0:
        lg = LAY["logo"]
        if lk < 1:  # glitch reveal: red/cyan offsets closing in
            off = int(26 * (1 - lk)); r = alpha(lg, 0.5 * lk); base.alpha_composite(r, (off, 0)); base.alpha_composite(r, (-off, 0))
        base.alpha_composite(alpha(lg, lk))
    for i in range(3): base.alpha_composite(alpha(LAY[f"id{i}"], clamp((k - 0.9 - 0.15 * i) / 0.3)))
    bk = clamp((k - 1.5) / 0.3)
    if bk > 0:
        clicked = k > 2.9
        base.alpha_composite(alpha(LAY["btn_on" if clicked else "btn"], bk))
        ck = clamp((k - 1.9) / 0.8); dx, dy = int(260 * (1 - ck)) + 70, int(420 * (1 - ck)) + 262   # cursor tip glides onto the button
        if k > 1.9: base.alpha_composite(LAY["cursor"], (dx, dy if not (2.85 < k < 3.0) else dy + 6))
    return base
def one(f):
    t = f / 30; dst = os.path.join(FOUT, f"f{f:04d}.jpg")
    im = Image.open(os.path.join(FIN, f"f{f:04d}.jpg")).convert("RGBA")
    if t < TFC + 0.3:
        W, H = im.size
        im.alpha_composite(WC, ((W - WC.width) // 2, (H - WC.height) // 2))
        im.alpha_composite(WS, (48, 276))
        p = word_at(t)
        if p: im.alpha_composite(L(os.path.join("brand/subs", p)), (0, TOP))
    if t >= TFC: im = card(im, t)
    if os.path.exists(dst): os.remove(dst)   # never write through a hard link
    im.convert("RGB").save(dst, quality=95)
    return f
if __name__ == "__main__":
    fr = [f for f in range(A, B + 1) if os.path.exists(os.path.join(FIN, f"f{f:04d}.jpg"))]
    with Pool(int(os.environ.get("NP", "4"))) as pool:
        for i, _ in enumerate(pool.imap_unordered(one, fr, chunksize=8)):
            if i % 500 == 0: print(i, "/", len(fr), flush=True)
    print("brand ok", len(fr))
