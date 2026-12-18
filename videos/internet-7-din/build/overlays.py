"""Screen-space overlays for internet-7-din (hook headline, 2024 sticker, day badges, source line).
Usage: python3 overlays.py <frames_in> <frames_out> [frame list a-b]
Frames without an overlay are hard-linked. Safe zone: nothing above y 280 or below y 1344 (1920 high)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
FONT = "/home/user/my-project/account-skills/2d-animation/fonts/BalooDa2-Variable.ttf"
W, H = 1080, 1920
def font(size, wght=800):
    f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
def text_layer(parts, size, stroke=12, pad=30):
    """parts: [(text, fill)], drawn on one line with a thick dark outline."""
    f = font(size); d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    widths = [d0.textlength(t, font=f, features=["-kern"]) if False else d0.textlength(t, font=f) for t, _ in parts]
    tw = int(sum(widths)) + 2 * pad; th = int(size * 1.6) + 2 * pad
    im = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = pad
    for (t, c), w in zip(parts, widths):
        d.text((x, pad), t, font=f, fill=c, stroke_width=stroke, stroke_fill="#141018"); x += w
    return im.crop(im.getbbox())
def pill(text, size, bg, fg, padx=34, pady=14, rot=0, border="#141018"):
    f = font(size); d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10))); bb = d0.textbbox((0, 0), text, font=f)
    w, h = bb[2] - bb[0] + 2 * padx, bb[3] - bb[1] + 2 * pady
    im = Image.new("RGBA", (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 8, w + 8, h + 8), radius=min(28, h // 2), fill=bg, outline=border, width=8)
    d.text((8 + padx - bb[0], 8 + pady - bb[1]), text, font=f, fill=fg)
    return im.rotate(rot, expand=True, resample=Image.BICUBIC) if rot else im
def fitw(im, maxw):
    if im.width <= maxw: return im
    k = maxw / im.width; return im.resize((maxw, int(im.height * k)), Image.LANCZOS)

L = {}
L["head"] = fitw(text_layer([("৭ দিন ", "#ff4a3d"), ("ইন্টারনেট নেই!", "#ffffff")], 150), 1000)
L["sticker"] = pill("২০২৪-এ সত্যিই হয়েছিল", 52, "#ffd23a", "#141018", rot=-3)
L["src_tower"] = pill("সূত্র: আল জাজিরা, ইন্টারনেট সোসাইটি", 30, (20, 16, 24, 200), "#ffffff", padx=22, pady=8, border=(20, 16, 24, 200))
for n in (1, 2, 3, 4, 5, 7): L[f"d{n}"] = pill(f"দিন {'০১২৩৪৫৬৭'[n]}", 78, "#ffffff", "#c0392b")
# (layer, x-center, y-top, f0, f1, pop-in frames, fade-out frames)
EV = [("head", 540, 350, 0, 80, 0, 6), ("sticker", 560, 570, 40, 99, 6, 4), ("src_tower", 540, 850, 104, 283, 6, 6)]
for n, a in [(1, 515), (2, 986), (3, 1330), (4, 1768), (5, 2042), (7, 2408)]: EV.append((f"d{n}", 540, 300, a, a + 80, 6, 8))
def alpha_at(f, f0, f1, pin, pout):
    if f < f0 or f > f1: return 0, 1
    a = 1.0; s = 1.0
    if pin and f - f0 < pin: t = (f - f0 + 1) / pin; a = t; s = 0.7 + 0.3 * t + 0.08 * (1 - abs(2 * t - 1))
    if pout and f1 - f < pout: a = min(a, (f1 - f) / pout)
    return a, s
def compose(f, base):
    out = None
    for key, cx, y, f0, f1, pin, pout in EV:
        a, s = alpha_at(f, f0, f1, pin, pout)
        if a <= 0: continue
        im = L[key]
        if s != 1: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
        if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        if out is None: out = base.convert("RGBA")
        out.alpha_composite(im, (int(cx - im.width / 2), int(y + (L[key].height - im.height) / 2)))
    return out
if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
    names = sorted(n for n in os.listdir(src) if n.endswith(".jpg"))
    if len(sys.argv) > 3: a, b = map(int, sys.argv[3].split("-")); names = [n for n in names if a <= int(n[1:5]) <= b]
    for n in names:
        f = int(n[1:5]); o = os.path.join(dst, n)
        if os.path.exists(o): os.remove(o)
        im = Image.open(os.path.join(src, n)); c = compose(f, im)
        if c is None: os.link(os.path.join(src, n), o)
        else: c.convert("RGB").save(o, quality=95)
    print("overlays", len(names))
