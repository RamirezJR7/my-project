"""Animated JR cards for long 16:9 videos (user rule, 2026-12-04):
  subscribe_anim.mov  (4 s, alpha): pops in with a bounce, cursor clicks the red button -> "সাবস্ক্রাইবড", bell rings, slides out.
  follow_anim.mp4     (opaque 1920x1080, N s): question fades in, JR logo glitch-reveal, IDs pop in one by one,
                      follow button pops, cursor clicks it -> dark button "ফলো করা হয়েছে", then the logo keeps breathing with a glitch every 2 s.
  wm_intro.mov (2.8 s) / wm_ident.mov (2.6 s) (alpha, top-left 720x240): corner logo intro and TV-style ident (glitch slices, shine, handle bar).
Usage: python3 tools/jr_brand/anim_cards.py <out_dir> "<comment question>" [follow_seconds]
9:16 shorts (corner logo only): JR_WM_ONLY=1 JR_WM_W=108 JR_WM_TOP=80 python3 tools/jr_brand/anim_cards.py <out_dir>  (paste the 720x240 canvas at x 0, y 196)"""
import os, sys, math, subprocess, re
os.environ["RM_LANG"] = "bn"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "account-skills", "2d-animation"))
import skia
from engine.kit import label
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); SI = os.path.join(HERE, "icons")
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
QUESTION = sys.argv[2] if len(sys.argv) > 2 else "কমেন্টে লেখো, আর ফলো করে রাখো"
FOLLOW_S = float(sys.argv[3]) if len(sys.argv) > 3 else 7.0
YT = os.environ.get("JR_YT", "@JR7WhatIf"); FPS = 30; W, H = 1920, 1080
WM_ONLY = bool(os.environ.get("JR_WM_ONLY"))  # 9:16 shorts: only the corner-logo clips (JR_WM_W=108 = the short's still watermark width)
logo = skia.Image.open(os.path.join(HERE, "jr_logo.png"))
baloo = skia.Typeface.MakeFromFile(f"{REPO}/account-skills/2d-animation/fonts/BalooDa2-Variable.ttf")
def hexc(h, a=255): r, g, b = bytes.fromhex(h[1:]); return skia.Color(r, g, b, int(max(0, min(255, a))))
def paint(h, a=255, style=None, w=0):
    p = skia.Paint(AntiAlias=True, Color=hexc(h, a))
    if style == "stroke": p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
    return p
def K(t, t0, d): return min(max((t - t0) / d, 0.0), 1.0)
def ease(u): return 1 - (1 - u) ** 3
def back(u, k=1.7): u = min(max(u, 0), 1); return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2
def logo_draw(c, cx, cy, w, alpha=255, tint=None):
    h = w * logo.height() / logo.width(); p = skia.Paint(AntiAlias=True); p.setAlphaf(alpha / 255)
    if tint: p.setColorFilter(skia.ColorFilters.Blend(hexc(tint), skia.BlendMode.kSrcIn))
    c.drawImageRect(logo, skia.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), skia.SamplingOptions(skia.FilterMode.kLinear), p)
def svg_d(name): return re.search(r'd="([^"]+)"', open(f"{SI}/{name}.svg").read()).group(1)
_ICON = {}
def icon(c, name, x, y, s):
    key = (name, s)
    if key not in _ICON:
        head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{s}" height="{s}">'
        if name == "facebook": body = f'<circle cx="12" cy="12" r="11.6" fill="#FFFFFF"/><path fill="#0866FF" d="{svg_d("facebook")}"/>'
        elif name == "youtube": body = f'<rect x="4" y="6" width="16" height="12" fill="#FFFFFF"/><path fill="#FF0000" d="{svg_d("youtube")}"/>'
        else: body = ('<defs><linearGradient id="g" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FEDA75"/><stop offset=".3" stop-color="#FA7E1E"/>'
                      '<stop offset=".6" stop-color="#D62976"/><stop offset=".8" stop-color="#962FBF"/><stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs>'
                      f'<path fill="url(#g)" d="{svg_d("instagram")}"/>')
        tmp = OUT + "/_i.svg"; open(tmp, "w").write(head + body + "</svg>"); dom = skia.SVGDOM.MakeFromStream(skia.Stream.MakeFromFile(tmp)); dom.setContainerSize(skia.Size(s, s))
        su = skia.Surface(s, s); su.getCanvas().clear(skia.Color(0, 0, 0, 0)); dom.render(su.getCanvas()); _ICON[key] = su.makeImageSnapshot()
    c.drawImage(_ICON[key], x, y)
def latin(c, s, x, y, size, col, a=255):
    f = skia.Font(baloo, size); c.drawString(s, x, y, f, paint(col, a)); return f.measureText(s)
def lw(s, size): return skia.Font(baloo, size).measureText(s)
def cursor(c, px, py, sc=1.0):
    cu = skia.Path()
    for a, b in ((0, 0), (0, 52), (13, 40), (22, 60), (31, 56), (22, 37), (40, 37)): (cu.moveTo if (a, b) == (0, 0) else cu.lineTo)(px + a * sc, py + b * sc)
    cu.close(); c.drawPath(cu, paint("#FFFFFF")); c.drawPath(cu, paint("#000000", style="stroke", w=3))
def glitch_logo(c, cx, cy, w, amt, alpha=255):
    if amt > .01:
        logo_draw(c, cx - 18 * amt, cy, w, alpha * .8, "#FF2D55"); logo_draw(c, cx + 18 * amt, cy + 4 * amt, w, alpha * .8, "#22D3EE")
    logo_draw(c, cx, cy, w, alpha)
def encode(path, w, h, n, draw, alpha):
    args = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-"]
    args += (["-c:v", "qtrle"] if alpha else ["-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p"]) + [path]
    p = subprocess.Popen(args, stdin=subprocess.PIPE)
    for f in range(n):
        s = skia.Surface(w, h); c = s.getCanvas(); c.clear(skia.Color(0, 0, 0, 0 if alpha else 255)); draw(c, f / FPS)
        p.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).tobytes())
    p.stdin.close(); p.wait()

# ---------------- subscribe card (4 s, alpha). Canvas 760x220; pill at (20,30)-(708,164)
SW, SH = 760, 220
def sub_frame(c, t):
    tin = back(K(t, 0, .45)); tout = ease(K(t, 3.55, .45))
    if t < 0.0: return
    c.save(); c.translate(SW / 2, SH / 2 + 30 * (1 - min(1, tin)) + 0); s = .6 + .4 * tin; c.scale(s * (1 - .3 * tout), s * (1 - .3 * tout))
    c.translate(-SW / 2 + 600 * tout, -SH / 2); a = 255 * min(1, K(t, 0, .2)) * (1 - tout)
    x0, y0, x1, y1 = 20, 30, 708, 164
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 6, y0 + 10, x1 + 6, y1 + 6), 60, 60), paint("#000000", .27 * a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 60, 60), paint("#16161C", .92 * a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), 60, 60), paint("#FFFFFF", .16 * a, style="stroke", w=3))
    # avatar: spins in, glitch ring
    av = back(K(t, .2, .5)); cx, cy = x0 + 68, y0 + 67
    c.drawCircle(cx - 3, cy, 50 * av, paint("#FF2D55", a)); c.drawCircle(cx + 3, cy, 50 * av, paint("#22D3EE", a)); c.drawCircle(cx, cy, 48 * av, paint("#0B0B10", a))
    glitch_logo(c, cx, cy, 78 * av, max(0, 1 - K(t, .25, .5)), a)
    tx = K(t, .35, .35); icon(c, "youtube", int(x0 + 140 - 30 * (1 - ease(tx))), y0 + 28, 34)
    latin(c, YT, x0 + 184 - 30 * (1 - ease(tx)), y0 + 56, 32, "#FFFFFF", a * tx)
    label(c, "আরও গল্পের জন্য", x0 + 140, y0 + 106, 30, "#BDBDC6", stroke=0, skew=0, alpha=a / 255 * K(t, .5, .3))
    # button: pops, pulses until the click at 1.75 s, then turns grey "সাবস্ক্রাইবড"
    bp = back(K(t, .55, .4)); clicked = t >= 1.75; press = 1 - .12 * math.sin(math.pi * K(t, 1.7, .25))
    pulse = 1 + (.05 * math.sin((t - .95) * 9) if .95 < t < 1.7 else 0)
    bx0, by0, bx1, by1 = x0 + 450, y0 + 34, x0 + 668, y0 + 100; bcx, bcy = (bx0 + bx1) / 2, (by0 + by1) / 2
    c.save(); c.translate(bcx, bcy); k = bp * press * pulse; c.scale(k, k); c.translate(-bcx, -bcy)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(bx0, by0, bx1, by1), 33, 33), paint("#3A3A44" if clicked else "#FF0000", a))
    label(c, "সাবস্ক্রাইবড" if clicked else "সাবস্ক্রাইব", bcx + 12, by1 - 20, 30 if clicked else 34, "#E0E0E0" if clicked else "#FFFFFF", align="center", stroke=0, skew=0, alpha=a / 255)
    # bell: rings after the click
    ang = 22 * math.sin((t - 1.85) * 28) * (1 - K(t, 1.85, .8)) if t > 1.85 else 0
    c.save(); c.translate(bx0 + 34, by0 + 14); c.rotate(ang)
    bell = skia.Path(); bell.moveTo(-12, 32); bell.quadTo(-12, 2, 0, 0); bell.quadTo(12, 2, 12, 32); bell.close(); c.drawPath(bell, paint("#FFFFFF", a)); c.drawCircle(0, 36, 4, paint("#FFFFFF", a))
    c.restore(); c.restore()
    if clicked and t < 2.3:  # ripple
        r = 30 + 90 * K(t, 1.75, .5); c.drawCircle(bcx, bcy, r, paint("#FFFFFF", 160 * (1 - K(t, 1.75, .5)) * a / 255, style="stroke", w=4))
    # cursor glides in from the bottom right, clicks, leaves
    if .9 < t < 2.6:
        u = ease(K(t, .9, .75)); px = 760 + (bcx + 40 - 760) * u + 120 * ease(K(t, 2.1, .5)); py = 230 + (bcy - 4 - 230) * u + 80 * ease(K(t, 2.1, .5))
        cursor(c, px, py, .9 * (1 - .12 * math.sin(math.pi * K(t, 1.7, .25))))
    c.restore()
if not WM_ONLY: encode(f"{OUT}/subscribe_anim.mov", SW, SH, 4 * FPS, sub_frame, True)

# ---------------- follow card (opaque, FOLLOW_S s)
items = [("facebook", "Abdur Rahman"), ("instagram", "@ramirez.jr77"), ("youtube", YT)]
sz, isz, gap = 30, 32, 56; tw = sum(isz + 12 + lw(t, sz) for _, t in items) + gap * 2
def fol_frame(c, t):
    c.clear(skia.Color(0, 0, 0, 255))
    qa = K(t, 0, .35); label(c, QUESTION, W / 2, 150 - 20 * (1 - ease(qa)), 54, "#E4E4E4", align="center", stroke=0, skew=0, alpha=qa)
    # logo: glitch reveal, then breathe with a short glitch every 2 s
    rv = K(t, .15, .55); br = 1 + .015 * math.sin(t * 2.4)
    g = (1 - rv) if t < .7 else (max(0, 1 - abs(((t - .7) % 2.0) - 1.0) / .08) * .6)
    if rv > 0: glitch_logo(c, W / 2, 430, 560 * (1.15 - .15 * ease(rv)) * br, g, 255 * min(1, rv * 2))
    x = W / 2 - tw / 2; y = 705
    for i, (name, txt) in enumerate(items):
        u = back(K(t, .8 + i * .15, .35)); a = 255 * K(t, .8 + i * .15, .15)
        c.save(); c.translate(x + isz / 2, y - 10); c.scale(u, u); c.translate(-(x + isz / 2), -(y - 10))
        icon(c, name, int(x), int(y - isz + 6), isz); latin(c, txt, x + isz + 12, y, sz, "#D6D6D6", a); c.restore()
        x += isz + 12 + lw(txt, sz) + gap
    bw, bh, by = 380, 96, 830; bu = back(K(t, 1.35, .45)); press = 1 - .1 * math.sin(math.pi * K(t, 2.35, .25))
    pulse = 1 + .05 * math.sin((t - 1.8) * 9) if 1.8 < t < 2.35 else 1
    if bu > 0:
        c.save(); c.translate(W / 2, by); k = bu * press * pulse; c.scale(k, k); c.translate(-W / 2, -by)
        done = t >= 2.45  # after the click: wider dark button, tick + "ফলো করা হয়েছে"
        if done: bw = 380 + 120 * ease(K(t, 2.45, .25))
        for dx, col in ((-7, "#FF2D55"), (7, "#22D3EE")):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2 + dx, by - bh / 2, W / 2 + bw / 2 + dx, by + bh / 2), bh / 2, bh / 2), paint(col))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(W / 2 - bw / 2, by - bh / 2, W / 2 + bw / 2, by + bh / 2), bh / 2, bh / 2), paint("#2A2A33" if done else "#FFFFFF"))
        if done:
            tk = skia.Path(); tx0 = W / 2 - bw / 2 + 66; tk.moveTo(tx0, by + 2); tk.lineTo(tx0 + 16, by + 18); tk.lineTo(tx0 + 44, by - 16)
            pt = paint("#5FCB72", style="stroke", w=9); pt.setStrokeCap(skia.Paint.kRound_Cap); pt.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(tk, pt)
            label(c, "ফলো করা হয়েছে", W / 2 + 32, by + 16, 44, "#FFFFFF", align="center", stroke=0, skew=0)
        else:
            label(c, "+ ফলো করো", W / 2, by + 20, 56, "#111111", align="center", stroke=0, skew=0)
        c.restore()
    if t > 2.4:
        r = 40 + 160 * K(t, 2.4, .6); c.drawCircle(W / 2 + bw / 2 - 40, by + 10, r, paint("#FFFFFF", 150 * (1 - K(t, 2.4, .6)), style="stroke", w=5))
    if t > 1.6:
        u = ease(K(t, 1.6, .7)); lv = ease(K(t, 2.7, .6)); bx_ = W / 2 + 380 / 2 - 40
        px = W + 40 + (bx_ - W - 40) * u + 420 * lv; py = H + 40 + (by + 5 - H - 40) * u + 300 * lv
        cursor(c, px, py, 1 - .12 * math.sin(math.pi * K(t, 2.35, .25)))
if not WM_ONLY: encode(f"{OUT}/follow_anim.mp4", W, H, int(FOLLOW_S * FPS), fol_frame, False)
# ---------------- corner JR logo (user rule, 2026-12-04): TV-style intro + 3 short idents; still in between.
# Canvas = top-left 720x240 of the frame; the logo rests at the still watermark's spot (x 48, y 40, 180 px wide, 55 %).
# Look: logo builds from glitch slices, a light sweep (shine) runs across it, a thin red/cyan bar slides out with the
# channel handle and slides back; during the animation the logo is brighter, then it settles to the still opacity.
CW, CH = 720, 240; LWD = int(os.environ.get("JR_WM_W", "180")); LHT = LWD * logo.height() / logo.width(); RX, RY = 48 + LWD / 2, int(os.environ.get("JR_WM_TOP", "40")) + LHT / 2; WA = 140
def logo_layer(c, cx, cy, w, alpha, shine=None, slices=0.0, seed=0):
    """Logo with optional glitch slices (horizontal strips shifted) and a diagonal shine band (shine = 0..1 position)."""
    h = w * logo.height() / logo.width(); c.saveLayer(skia.Rect(cx - w, cy - h * 2, cx + w, cy + h * 2), None)
    if slices > .01:
        import random as _r; r = _r.Random(seed); n = 7
        for i in range(n):
            y0 = cy - h / 2 + i * h / n; dx = r.uniform(-1, 1) * 38 * slices
            c.save(); c.clipRect(skia.Rect(cx - w, y0, cx + w, y0 + h / n + 1))
            if i % 2: logo_draw(c, cx + dx - 6 * slices, cy, w, alpha * .7, "#FF2D55"); logo_draw(c, cx + dx + 6 * slices, cy, w, alpha * .7, "#22D3EE")
            logo_draw(c, cx + dx, cy, w, alpha); c.restore()
    else:
        logo_draw(c, cx, cy, w, alpha)
    if shine is not None and 0 < shine < 1:
        x = cx - w * .9 + w * 1.8 * shine; pt = skia.Paint(AntiAlias=True)
        pt.setShader(skia.GradientShader.MakeLinear([(x - 50, cy - h), (x + 50, cy + h)],
                     [hexc("#FFFFFF", 0), hexc("#FFFFFF", 235), hexc("#FFFFFF", 0)], [0, .5, 1]))
        pt.setBlendMode(skia.BlendMode.kSrcATop); c.drawRect(skia.Rect(cx - w, cy - h, cx + w, cy + h), pt)
    c.restore()
def handle_bar(c, t0, t, dur):
    """Thin red/cyan bar right of the logo; the handle slides out of it and back (open t0..t0+.35, close dur-.4..dur)."""
    op = ease(K(t, t0, .35)) * (1 - ease(K(t, dur - .45, .35)))
    if op <= 0: return
    x0 = RX + LWD / 2 + 10; full = lw(YT, 34) + 46; wdt = full * op; y = RY - 26
    c.drawRect(skia.Rect(x0, y, x0 + 5, y + 52), paint("#FF2D55", 220 * min(1, op * 3)))
    c.save(); c.clipRect(skia.Rect(x0 + 5, y - 4, x0 + 5 + wdt, y + 58))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(x0 + 5, y, x0 + 5 + full, y + 52), 8, 8), paint("#0B0B10", 225))
    c.drawRect(skia.Rect(x0 + 5, y + 48, x0 + 5 + full, y + 52), paint("#22D3EE", 230))
    icon(c, "youtube", int(x0 + 16 - (1 - op) * 30), int(y + 10), 30); latin(c, YT, x0 + 52 - (1 - op) * 30, y + 37, 30, "#FFFFFF", 255 * op)
    c.restore()
def wm_intro(c, t):  # 2.8 s
    u = K(t, 0, .9); e = ease(u)
    # streak: a light line sweeps in from the left and "drops" the logo
    if t < .55:
        sx = -200 + (RX + 40) * ease(K(t, 0, .5)); c.drawRect(skia.Rect(sx - 220, RY - 2, sx, RY + 2), paint("#FFFFFF", 200 * (1 - K(t, .35, .2))))
        c.drawRect(skia.Rect(sx - 120, RY - 7, sx, RY - 4), paint("#FF2D55", 160)); c.drawRect(skia.Rect(sx - 120, RY + 4, sx, RY + 7), paint("#22D3EE", 160))
    if t >= .3:
        k = K(t, .3, .55); sc = 1.5 - .5 * ease(k) + .06 * math.sin(math.pi * K(t, .85, .3)); a = 235 * min(1, k * 2.5)
        if t > 2.2: a = 235 + (WA - 235) * ease(K(t, 2.2, .6))
        sl = (1 - ease(k)) + max(0, 1 - abs(t - 1.95) / .07) * .7
        c.save(); c.translate(RX, RY); c.scale(sc, sc); c.translate(-RX, -RY)
        logo_layer(c, RX, RY, LWD, a, shine=K(t, 1.0, .55), slices=sl, seed=int(t * 30) % 5); c.restore()
    if .85 < t < 1.45:
        r1 = min(RX, RY) - 8; r0 = min(LWD * .5 + 6, r1 * .6)  # ring never leaves the frame/canvas (user 2026-12-05: it was cut at the edge)
        r = r0 + (r1 - r0) * ease(K(t, .85, .6)); c.drawCircle(RX, RY, r, paint("#FFFFFF", 110 * (1 - K(t, .85, .6)), style="stroke", w=3))
    handle_bar(c, 1.1, t, 2.8)
def wm_ident(c, t):  # 2.6 s: pop + glitch, shine, handle bar out and back, settle
    pop = math.sin(math.pi * K(t, 0, .5)) * .12; a = 235 * min(1, .6 + K(t, 0, .2)) if t < 2.0 else 235 + (WA - 235) * ease(K(t, 2.0, .55))
    sl = max(0, 1 - abs(t - .12) / .12) * .9 + max(0, 1 - abs(t - 1.7) / .06) * .6
    c.save(); c.translate(RX, RY); c.scale(1 + pop, 1 + pop); c.translate(-RX, -RY)
    logo_layer(c, RX, RY, LWD, a, shine=K(t, .3, .6), slices=sl, seed=int(t * 30) % 5); c.restore()
    handle_bar(c, .45, t, 2.6)
encode(f"{OUT}/wm_intro.mov", CW, CH, int(2.8 * FPS), wm_intro, True)
encode(f"{OUT}/wm_ident.mov", CW, CH, int(2.6 * FPS), wm_ident, True)
print("anim cards ok:", OUT)
