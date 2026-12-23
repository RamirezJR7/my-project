"""JR brand + one-word subtitles + animated follow card, per frame, for 9:16 3D shorts.
usage (run in the 3D project dir): python3 brand_short.py <frames_in> <frames_out> <total_frames> <follow_card_start_s> [a b]
Needs (made by the tools in this folder):
  brand/wm_center.png, brand/wm_small.png, brand/layers/*  <- make_overlays_short.py brand "<question line 1>|<line 2>"
  brand/subs/subs.json + PNGs                              <- subtitles_short.py work/phrases.json script.txt subtitle_script.txt brand/subs
  brand/wmanim/wm_intro/*.png, wm_ident/*.png              <- JR_WM_ONLY=1 JR_WM_W=108 JR_WM_TOP=80 python3 anim_cards.py brand/wmanim, then
                                                              ffmpeg -i brand/wmanim/wm_intro.mov brand/wmanim/wm_intro/%03d.png (same for wm_ident)
Look (jr-motion section 0, user rules):
- centre JR logo (~12 % width, 7 %); corner JR watermark fixed top-left (x 48, y 276, 55 %) for the whole short.
- corner logo animates TV-style only 1-2 times in a 3D short (user 2026-12-05): intro after the hook (2.5 s; user
  2026-12-18 test, keeps the first seconds for the story; JR_WM_INTRO_AT to change); one more ident
  at the middle only when the short is 60 s or longer. Still in between; the place never changes.
- one word at a time (brand/subs/subs.json), strip at y=TOP (920..1340, above the bottom 30 %).
- follow card from <follow_card_start_s> to the end."""
import json, os, sys
from multiprocessing import Pool
from PIL import Image
FIN, FOUT, TOTAL, TFC = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
A, B = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, TOTAL - 1)
DUR = TOTAL / 30
os.makedirs(FOUT, exist_ok=True)
L = lambda p: Image.open(p).convert("RGBA")
def alpha(im, a):
    im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a))); return im
WC = alpha(L("brand/wm_center.png"), 0.07)
WS = alpha(L("brand/wm_small.png"), 0.55)
WMDIR = "brand/wmanim"; WM_Y = 196                       # 720x240 canvas (logo 80 px from its top, room for the ring); logo rests at (48, 276) like the still
INTRO_AT = float(os.environ.get("JR_WM_INTRO_AT", "2.5"))  # still watermark until then
WIN = [(INTRO_AT, "wm_intro")] + ([(round(DUR * 0.5, 2), "wm_ident")] if DUR >= 60 else [])
WIN = [(a, n, sorted(os.listdir(f"{WMDIR}/{n}"))) for a, n in WIN if os.path.isdir(f"{WMDIR}/{n}")]
SUB = json.load(open("brand/subs/subs.json")); TOP = SUB["top"]
LAY = {k: L(f"brand/layers/{k}.png") for k in ["question", "logo", "id0", "id1", "id2", "btn", "btn_on", "cursor"]}
clamp = lambda x: max(0.0, min(1.0, x))
def word_at(t):
    for ch in SUB["chunks"]:
        if ch["s"] - 0.03 <= t < ch["show_to"]: return ch["words"][0]["png"]
    return None
def corner(t):
    """Animated corner-logo frame (path) while an intro/ident runs, else None (the still watermark shows)."""
    for a, n, files in WIN:
        i = int(round((t - a) * 30))
        if 0 <= i < len(files): return f"{WMDIR}/{n}/{files[i]}"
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
        an = corner(t)
        if an: im.alpha_composite(L(an), (0, WM_Y))
        else: im.alpha_composite(WS, (48, 276))
        p = word_at(t)
        if p: im.alpha_composite(L(os.path.join("brand/subs", p)), (0, TOP))
    if t >= TFC: im = card(im, t)
    if os.path.exists(dst): os.remove(dst)   # never write through a hard link
    im.convert("RGB").save(dst, quality=95)
    return f
if __name__ == "__main__":
    print("corner logo animations:", [(a, n) for a, n, _ in WIN])
    fr = [f for f in range(A, B + 1) if os.path.exists(os.path.join(FIN, f"f{f:04d}.jpg"))]
    with Pool(int(os.environ.get("NP", "4"))) as pool:
        for i, _ in enumerate(pool.imap_unordered(one, fr, chunksize=8)):
            if i % 500 == 0: print(i, "/", len(fr), flush=True)
    print("brand ok", len(fr))
