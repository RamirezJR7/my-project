"""JR overlays for 9:16 shorts -> OUT/: follow_card.png (question; use | for a line break), wm_center.png, wm_small.png,
and OUT/layers/*.png (full-frame transparent layers for the animated end card: question, logo, id0-2, btn, btn_on, cursor; see animate_card()).
Usage: python3 tools/jr_brand/make_overlays_short.py <out_dir> "<line 1>|<line 2>" """

import os, sys, re
os.environ["RM_LANG"] = "bn"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "account-skills", "2d-animation"))
import skia
from engine import kit
from engine.kit import label, text_w
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SI = os.path.join(HERE, "icons")
QUESTION = sys.argv[2] if len(sys.argv) > 2 else "কমেন্টে লেখো, আর ফলো করে রাখো"
W, H = 1080, 1920
logo = skia.Image.open(os.path.join(HERE, "jr_logo.png"))  # JR logo with alpha (837x314)
baloo = skia.Typeface.MakeFromFile(f"{REPO}/account-skills/2d-animation/fonts/BalooDa2-Variable.ttf")
def P(col, a=255): p = skia.Paint(AntiAlias=True, Color=skia.Color(*col, a) if isinstance(col, tuple) else skia.Color4f.FromColor(skia.Color(*bytes.fromhex(col[1:])))); return p
def hexc(h, a=255): r, g, b = bytes.fromhex(h[1:]); return skia.Color(r, g, b, a)
def paint(h, a=255, style=None, w=0):
    p = skia.Paint(AntiAlias=True, Color=hexc(h, a))
    if style == "stroke": p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    return p
def svg_d(name): return re.search(r'd="([^"]+)"', open(f"{SI}/{name}.svg").read()).group(1)
def svg_render(c, svg, x, y, s):
    tmp = OUT + "/_i.svg"; open(tmp, "w").write(svg); dom = skia.SVGDOM.MakeFromStream(skia.Stream.MakeFromFile(tmp)); dom.setContainerSize(skia.Size(s, s))
    c.save(); c.translate(x, y); dom.render(c); c.restore()
def icon(c, name, x, y, s):
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{s}" height="{s}">'
    if name == "facebook":
        body = f'<circle cx="12" cy="12" r="11.6" fill="#FFFFFF"/><path fill="#0866FF" d="{svg_d("facebook")}"/>'
    elif name == "youtube":
        body = f'<rect x="4" y="6" width="16" height="12" fill="#FFFFFF"/><path fill="#FF0000" d="{svg_d("youtube")}"/>'
    else:
        body = ('<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FEDA75"/><stop offset=".3" stop-color="#FA7E1E"/>'
                '<stop offset=".6" stop-color="#D62976"/><stop offset=".8" stop-color="#962FBF"/><stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs>'
                f'<path fill="url(#g)" d="{svg_d("instagram")}"/>')
    svg_render(c, head + body + '</svg>', x, y, s)
def logo_draw(c, cx, cy, w, alpha=255):
    h = w * logo.height() / logo.width(); p = skia.Paint(AntiAlias=True); p.setAlphaf(alpha / 255)
    c.drawImageRect(logo, skia.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), skia.SamplingOptions(skia.FilterMode.kLinear), p)
def latin(c, s, x, y, size, col):
    f = skia.Font(baloo, size); f.setEmbolden(False); c.drawString(s, x, y, f, paint(col)); return f.measureText(s)
def lw(s, size): return skia.Font(baloo, size).measureText(s)


# ---------- 9:16 follow card (3D shorts): text inside the safe zone (top 14 %, bottom 30 % kept clear)
surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(0, 0, 0, 255))
for k, line in enumerate(QUESTION.split("|")): label(c, line.strip(), W / 2, 380 + k * 76, 58, "#E4E4E4", align="center", stroke=0, skew=0)
logo_draw(c, W / 2, 700, 660)
items = [("facebook", "Abdur Rahman"), ("instagram", "@ramirez.jr77"), ("youtube", os.environ.get("JR_YT", "@JR7WhatIf"))]
sz = 38; isz = 40
for k, (name, t) in enumerate(items):
    tw = isz + 14 + lw(t, sz); x = W / 2 - tw / 2; y = 950 + k * 66
    icon(c, name, x, y - isz + 8, isz); latin(c, t, x + isz + 14, y, sz, "#D6D6D6")
bw, bh, by = 420, 104, 1220
for dx, col in ((-7, "#FF2D55"), (7, "#22D3EE")):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2 + dx, by - bh / 2, W / 2 + bw / 2 + dx, by + bh / 2), bh / 2, bh / 2), paint(col))
c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2, by - bh / 2, W / 2 + bw / 2, by + bh / 2), bh / 2, bh / 2), paint("#FFFFFF"))
label(c, "+ ফলো করো", W / 2, by + 22, 60, "#111111", align="center", stroke=0, skew=0)
cu = skia.Path(); px, py = W / 2 + bw / 2 - 44, by + 6
for a, b in ((0, 0), (0, 56), (14, 43), (24, 64), (33, 60), (24, 40), (43, 40)): (cu.moveTo if (a, b) == (0, 0) else cu.lineTo)(px + a, py + b)
cu.close(); c.drawPath(cu, paint("#FFFFFF")); c.drawPath(cu, paint("#000000", style="stroke", w=3))
surf.makeImageSnapshot().save(f"{OUT}/follow_card.png", skia.kPNG)
for name, w in (("wm_center.png", 130), ("wm_small.png", 108)):   # centre ~12 % width; corner ~10 %
    h = int(w * logo.height() / logo.width()); s2 = skia.Surface(w, h); c2 = s2.getCanvas(); c2.clear(skia.Color(0, 0, 0, 0))
    logo_draw(c2, w / 2, h / 2, w); s2.makeImageSnapshot().save(f"{OUT}/{name}", skia.kPNG)
# ---------- separate layers for the animated end card
os.makedirs(f"{OUT}/layers", exist_ok=True)
def layer(name, fn):
    sf = skia.Surface(W, H); cc = sf.getCanvas(); cc.clear(skia.Color(0, 0, 0, 0)); fn(cc); sf.makeImageSnapshot().save(f"{OUT}/layers/{name}.png", skia.kPNG)
layer("question", lambda cc: [label(cc, line.strip(), W / 2, 380 + k * 76, 58, "#E4E4E4", align="center", stroke=0, skew=0) for k, line in enumerate(QUESTION.split("|"))])
layer("logo", lambda cc: logo_draw(cc, W / 2, 700, 660))
for k, (name, t) in enumerate(items):
    def f(cc, name=name, t=t, k=k):
        tw = isz + 14 + lw(t, sz); x = W / 2 - tw / 2; y = 950 + k * 66; icon(cc, name, x, y - isz + 8, isz); latin(cc, t, x + isz + 14, y, sz, "#D6D6D6")
    layer(f"id{k}", f)
def btn(cc, on):
    for dx, col in ((-7, "#FF2D55"), (7, "#22D3EE")):
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2 + dx, by - bh / 2, W / 2 + bw / 2 + dx, by + bh / 2), bh / 2, bh / 2), paint(col))
    cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2, by - bh / 2, W / 2 + bw / 2, by + bh / 2), bh / 2, bh / 2), paint("#2A2A30" if on else "#FFFFFF"))
    label(cc, "✓ ফলো করা হলো" if on else "+ ফলো করো", W / 2, by + 20, 52 if on else 60, "#FFFFFF" if on else "#111111", align="center", stroke=0, skew=0)
layer("btn", lambda cc: btn(cc, False)); layer("btn_on", lambda cc: btn(cc, True))
def cur(cc):
    cu2 = skia.Path(); px2, py2 = 0, 0
    for a, b in ((0, 0), (0, 56), (14, 43), (24, 64), (33, 60), (24, 40), (43, 40)): (cu2.moveTo if (a, b) == (0, 0) else cu2.lineTo)(px2 + a + 540, py2 + b + 960)
    cu2.close(); cc.drawPath(cu2, paint("#FFFFFF")); cc.drawPath(cu2, paint("#000000", style="stroke", w=3))
layer("cursor", cur)   # tip at (540, 960); move it with an offset
print("ok 9:16 overlays + layers")
