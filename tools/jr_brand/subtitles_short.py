"""Word-synced Bangla subtitles (karaoke) for 9:16 shorts.
Usage: python3 tools/jr_brand/subtitles_short.py <phrases.json> <voice_script.txt> <subtitle_script.txt> <out_dir>
- phrases.json: from the 3D kit's timing.py (phrase start/end + speech segments).
- voice_script / subtitle_script: same number of words per line (numbers as words vs digits).
Chunks = whole sentences (phrases up to । ? !); a long sentence gets a smaller font to stay within 2 lines.
Word times = each phrase's speech time split by word length (pause-aware). Writes out_dir/subs.json and out_dir/sub_<chunk>_<word>.png
(transparent W x 420 strips, pasted at y=TOP). Style (jr-motion): Baloo Da 2, ~6 % frame height, max 2 lines, current word in yellow,
bottom edge above the 30 % bottom safe zone."""
import os, sys, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "account-skills", "2d-animation"))
os.environ.setdefault("RM_LANG", "bn")
import skia
from skia import textlayout as tl
from engine import kit
PH, VS, SS, OUT = sys.argv[1:5]; os.makedirs(OUT, exist_ok=True)
W, STRIP_H, TOP = 1080, 420, 920          # strip covers y 920..1340 (bottom safe line 1344 at 1920 high)
SIZE, MAXW, HI = 112, 940, "#FFD166"
d = json.load(open(PH)); segs = d["segments"]
vw = open(VS).read().split(); sw = open(SS).read().split(); assert len(vw) == len(sw), (len(vw), len(sw))
def weight(w): return max(1, len(re.sub(r"[্‌‍\-–,।!?.:;'\"]", "", w)))
words = []; k = 0
for ph in d["phrases"]:
    n = len(ph["text"].split()); ws = vw[k:k + n]; a, b = ph["s"], ph["e"]
    sp = [(max(a, s), min(b, e)) for s, e in segs if e > a and s < b] or [(a, b)]
    tot = sum(e - s for s, e in sp); wt = [weight(w) for w in ws]; W_ = sum(wt)
    def at(x):  # x in [0, tot] speech-time -> clock time
        for s, e in sp:
            if x <= e - s: return s + x
            x -= e - s
        return sp[-1][1]
    acc = 0
    for i, w in enumerate(ws):
        s0 = at(tot * acc / W_); acc += wt[i]; e0 = at(tot * acc / W_)
        words.append({"t": sw[k + i], "s": round(s0, 3), "e": round(e0, 3), "ph": len(words) and 0})
    for i in range(n): words[-n + i]["chunk_ph"] = d["phrases"].index(ph)
    k += n
# font: Baloo Da 2 (bold weight via variable axis when available)
tf = skia.Typeface.MakeFromFile(os.path.join(os.path.dirname(kit.__file__), "..", "fonts", "BalooDa2-Variable.ttf"))
try:
    tf = tf.makeClone(skia.FontArguments().setVariationDesignPosition(skia.FontArguments.VariationPosition([skia.FontArguments.VariationPosition.Coordinate(skia.FourByteTag.from_str("wght"), 760)])))
except Exception: pass
prov = tl.TypefaceFontProvider(); prov.registerTypeface(tf, "sub"); fc = tl.FontCollection(); fc.setDefaultFontManager(prov); uni = skia.Unicode.ICU_Make()
def para(s, paint, size=None):
    ps = tl.ParagraphStyle(); ts = tl.TextStyle(); ts.setFontFamilies(["sub"]); ts.setFontSize(size or SIZE); ts.setForegroundPaint(paint)
    ps.setTextStyle(ts); b = tl.ParagraphBuilder.make(ps, fc, uni); b.pushStyle(ts); b.addText(s); p = b.Build(); p.layout(10000); return p
fill = lambda h: skia.Paint(AntiAlias=True, Color=skia.Color(*bytes.fromhex(h[1:])))
def stroke(w):
    p = skia.Paint(AntiAlias=True, Color=skia.Color(20, 16, 26)); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); return p
SPACE_K = 1.7
def layout(ids, size):  # greedy wrap at this font size
    sp = para(" ", fill("#ffffff"), size).LongestLine * SPACE_K; lines, cur, cw = [], [], 0
    for i in ids:
        ww = para(words[i]["t"], fill("#ffffff"), size).LongestLine
        if cur and cw + sp + ww > MAXW: lines.append(cur); cur, cw = [], 0
        cur.append(i); cw += (sp if cw else 0) + ww
    lines.append(cur); return lines, sp
# sentences: phrases joined until the voice text ends with । ? !
sent, cur = [], []
for pi, ph in enumerate(d["phrases"]):
    cur.append(pi)
    if ph["text"].strip()[-1:] in "।?!": sent.append(cur); cur = []
if cur: sent.append(cur)
chunks = []
for group in sent:
    ids = [i for i, w in enumerate(words) if w["chunk_ph"] in group]; size = SIZE
    lines, sp = layout(ids, size)
    while len(lines) > 2 and size > 60: size -= 4; lines, sp = layout(ids, size)
    chunks.append((lines, size, sp))
out = []
for ci, (lines, size, sp) in enumerate(chunks):
    ids = [i for ln in lines for i in ln]
    for hi in ids:
        surf = skia.Surface(W, STRIP_H); c = surf.getCanvas(); c.clear(skia.Color(0, 0, 0, 0))
        base = STRIP_H - 40 - (len(lines) - 1) * size * 1.22
        for li, ln in enumerate(lines):
            ws = [para(words[i]["t"], fill("#ffffff"), size) for i in ln]; tw = sum(p.LongestLine for p in ws) + sp * (len(ws) - 1); x = (W - tw) / 2; y = base + li * size * 1.22
            for i, p in zip(ln, ws):
                on = i == hi; col = HI if on else "#FFFFFF"
                for paint in (stroke(16 * size / SIZE), fill(col)):
                    q = para(words[i]["t"], paint, size); q.paint(c, x, y - q.AlphabeticBaseline)
                x += p.LongestLine + sp
        name = f"sub_{ci:03d}_{hi:03d}.png"; surf.makeImageSnapshot().save(os.path.join(OUT, name), skia.kPNG)
    out.append({"words": [{"i": i, "s": words[i]["s"], "e": words[i]["e"], "png": f"sub_{ci:03d}_{i:03d}.png"} for i in ids], "s": words[ids[0]]["s"], "e": words[ids[-1]]["e"], "size": size})
for j, ch in enumerate(out):  # hold each sentence until the next one starts (short gaps) or 0.35 s after its last word
    nxt = out[j + 1]["s"] if j + 1 < len(out) else 1e9
    ch["show_to"] = nxt if nxt - ch["e"] < 0.7 else ch["e"] + 0.35
json.dump({"top": TOP, "chunks": out}, open(os.path.join(OUT, "subs.json"), "w"), ensure_ascii=False, indent=1)
print("subtitles:", len(out), "chunks,", len(words), "words")
