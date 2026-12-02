"""Follow card (16:9, black) + watermark logos for the bKash video."""
import os, sys, re
os.environ["RM_LANG"] = "bn"
sys.path.insert(0, "/home/user/my-project/account-skills/2d-animation")
import skia
from engine import kit
from engine.kit import label, text_w
OUT = sys.argv[1]; REPO = "/home/user/my-project"; SI = "/tmp/claude-0/-home-user-my-project/2e2fead4-beb2-5ca1-8139-e9882861262a/scratchpad/si/package/icons"
W, H = 1920, 1080
logo = skia.Image.open(sys.argv[2])  # JR logo with alpha (837x314)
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

# ---------- follow card
surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(0, 0, 0, 255))
q = "তুমি প্রথম কবে মোবাইলে টাকা পাঠিয়েছিলে? কমেন্টে লেখো"
label(c, q, W / 2, 150, 54, "#E4E4E4", align="center", stroke=0, skew=0)
# profile photo
cx, cy, r = W / 2, 330, 120
c.drawCircle(cx - 7, cy, r + 10, paint("#FF2D55")); c.drawCircle(cx + 7, cy, r + 10, paint("#22D3EE")); c.drawCircle(cx, cy, r + 4, paint("#FFFFFF"))
ph = skia.Image.open(f"{REPO}/assets/brand/profile_photo.jpg")
c.save(); pth = skia.Path(); pth.addCircle(cx, cy, r); c.clipPath(pth, doAntiAlias=True)
c.drawImageRect(ph, skia.Rect(cx - r, cy - r, cx + r, cy + r), skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()
logo_draw(c, W / 2, 560, 330)
# IDs (small, light grey), one line
items = [("facebook", "Abdur Rahman"), ("instagram", "@ramirez.jr77"), ("youtube", "@AR_RAMIREZ7")]
sz = 30; isz = 32; gap = 56; tw = sum(isz + 12 + lw(t, sz) for _, t in items) + gap * 2; x = W / 2 - tw / 2; y = 705
for name, t in items:
    icon(c, name, x, y - isz + 6, isz); x += isz + 12; x += latin(c, t, x, y, sz, "#D6D6D6") + gap
# follow button
bw, bh, by = 380, 96, 830
for dx, col in ((-7, "#FF2D55"), (7, "#22D3EE")):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2 + dx, by - bh / 2, W / 2 + bw / 2 + dx, by + bh / 2), bh / 2, bh / 2), paint(col))
c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2, by - bh / 2, W / 2 + bw / 2, by + bh / 2), bh / 2, bh / 2), paint("#FFFFFF"))
label(c, "+ ফলো করো", W / 2, by + 20, 56, "#111111", align="center", stroke=0, skew=0)
# cursor
cu = skia.Path(); px, py = W / 2 + bw / 2 - 40, by + 5
for a, b in ((0, 0), (0, 52), (13, 40), (22, 60), (31, 56), (22, 37), (40, 37)): (cu.moveTo if (a, b) == (0, 0) else cu.lineTo)(px + a, py + b)
cu.close(); c.drawPath(cu, paint("#FFFFFF")); c.drawPath(cu, paint("#000000", style="stroke", w=3))
surf.makeImageSnapshot().save(f"{OUT}/follow_card.png", skia.kPNG)
# ---------- centre watermark (~30% width, alpha baked later by ffmpeg) and small watermark
for name, w in (("wm_center.png", 576), ("wm_small.png", 180)):
    h = int(w * logo.height() / logo.width()); s2 = skia.Surface(w, h); c2 = s2.getCanvas(); c2.clear(skia.Color(0, 0, 0, 0))
    logo_draw(c2, w / 2, h / 2, w); s2.makeImageSnapshot().save(f"{OUT}/{name}", skia.kPNG)
print("ok")
