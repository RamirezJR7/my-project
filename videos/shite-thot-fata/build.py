#!/usr/bin/env python3
"""HyperFrames project for shite-thot-fata (9:16, preset 1 · Kagoj, authored at 1080x1920).
Timing: words.json (align.py: pause-based alignment of the Gemini voice, per paragraph)."""
import json, os, re, random
from itertools import groupby

BASE = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(BASE, "hf")
W, H = 1080, 1920
D = json.load(open(os.path.join(BASE, "words.json")))
TOTAL = round(D["total"], 3)
CREAM, INK, RED = "#FBF6EF", "#14121A", "#F00E14"
BLUE, ICE, WARM, OIL = "#3E8ED0", "#9FD3F5", "#F08A24", "#F2C14E"
SKIN_A, SKIN_B = "#E9B79A", "#C98466"

words = D["words"]
LW = {l: list(g) for l, g in groupby(words, key=lambda w: w["line"])}
LINES = D["lines"]
def T(line, i=0):
    """start time of word i of script line (1-based line)."""
    return LW[line - 1][i]["start"]
def LS(line): return LINES[line - 1]["start"]
def LE(line): return LINES[line - 1]["end"]

sub_lines = [l.strip() for l in open(os.path.join(BASE, "subtitle_script.txt"), encoding="utf-8") if l.strip()]
assert sum(len(l.split()) for l in sub_lines) == len(words)

FONT = "".join(
    f"@font-face{{font-family:'Baloo Da 2';font-weight:{w};src:url('assets/fonts/baloo-da-2-{s}-{w}-normal.woff2') format('woff2');"
    + ("unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC" if s == "bengali" else "") + "}"
    for s in ("bengali", "latin") for w in (500, 700, 800))

COMMON_CSS = f"""
#root{{position:absolute;inset:0;font-family:'Baloo Da 2',sans-serif;color:{INK};overflow:hidden}}
.wrap{{position:absolute;inset:0}}
.abs{{position:absolute}}
.t{{position:absolute;white-space:nowrap;line-height:1.1;font-weight:800;text-align:center}}
.r{{color:{RED}}}
.dark{{background:#000}}
.dark .t{{color:#fff}}
.dark .r{{color:{RED};text-shadow:0 0 28px rgba(240,14,20,.75),0 0 60px rgba(240,14,20,.45)}}
svg.full{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:visible}}
.ln{{fill:none;stroke:{INK};stroke-width:6;stroke-linecap:round;stroke-linejoin:round}}
.lr{{fill:none;stroke:{RED};stroke-width:9;stroke-linecap:round;stroke-linejoin:round}}
.steam{{fill:none;stroke:#C9C4BC;stroke-width:14;stroke-linecap:round;opacity:0}}
.ph{{position:absolute;filter:drop-shadow(0 18px 16px rgba(0,0,0,.22))}}
.card{{position:absolute;background:#fff;border-radius:34px;box-shadow:0 14px 0 rgba(20,18,26,.10),0 18px 40px rgba(20,18,26,.10)}}
"""

JS = r"""
function prep(sel){ document.querySelectorAll(sel).forEach(p=>{ const L=p.getTotalLength(); p.style.strokeDasharray=L+' '+L; p.style.strokeDashoffset=L; }); }
function draw(tl, sel, at, dur){ prep(sel); tl.to(sel,{strokeDashoffset:0,duration:dur||0.5,ease:'power2.inOut'},at); }
function pop(tl, sel, at){ tl.fromTo(sel,{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.32,ease:'back.out(2.2)'},at); }
function focus(tl, sel, at){ tl.fromTo(sel,{opacity:0,filter:'blur(14px)',scale:1.18},{opacity:1,filter:'blur(0px)',scale:1,duration:0.3,ease:'power3.out'},at); }
function rise(tl, sel, at){ tl.fromTo(sel,{opacity:0,y:40},{opacity:1,y:0,duration:0.35,ease:'power3.out'},at); }
function sceneIn(tl, id){ tl.fromTo('#'+id+'-wrap',{opacity:0,scale:1.06,filter:'blur(10px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:0.28,ease:'power3.out'},0); }
function sceneOut(tl, id, dur){ tl.to('#'+id+'-wrap',{opacity:0,scale:0.96,filter:'blur(8px)',duration:0.2,ease:'power2.in'},dur-0.22); }
function steam(tl, sel, at, dur){ document.querySelectorAll(sel).forEach((p,i)=>{ const st=at+i*0.35; let t=st; while(t<at+dur){ tl.fromTo(p,{opacity:0,y:0,scaleX:1},{opacity:0.85,y:-60,duration:0.6,ease:'sine.out'},t); tl.to(p,{opacity:0,y:-150,scaleX:1.4,duration:0.9,ease:'sine.in'},t+0.6); t+=1.5; } }); }
function stamp(tl, sel, at){ tl.fromTo(sel,{opacity:0,scale:2.2,rotation:-24},{opacity:1,scale:1,rotation:-8,duration:0.3,ease:'power4.in'},at); }
"""


def text(id_, s, x, y, size, cls="", weight=800, extra=""):
    return (f'<div class="t {cls}" style="left:{x}px;top:{y}px;font-size:{size}px;font-weight:{weight};'
            f'transform:translate(-50%,-50%);{extra}"><div id="{id_}">{s}</div></div>')


def photo(id_, name, cx, cy, w, extra=""):
    from PIL import Image
    iw, ih = Image.open(os.path.join(HF, "assets/img", f"{name}.png")).size
    h = w * ih / iw
    return f'<img id="{id_}" class="ph" src="assets/img/{name}.png" style="left:{cx - w/2:.0f}px;top:{cy - h/2:.0f}px;width:{w}px;height:{h:.0f}px;{extra}"/>'


def defs(p):
    return f'''<defs>
<linearGradient id="{p}-lip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9787C"/><stop offset="1" stop-color="#A9474F"/></linearGradient>
<linearGradient id="{p}-skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKIN_A}"/><stop offset="1" stop-color="{SKIN_B}"/></linearGradient>
<radialGradient id="{p}-face" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#E3AE88"/><stop offset="1" stop-color="#B9784F"/></radialGradient>
<linearGradient id="{p}-warm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE6CC" stop-opacity=".9"/><stop offset="1" stop-color="#FFC48A" stop-opacity=".9"/></linearGradient>
<linearGradient id="{p}-cold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EAF5FF" stop-opacity=".9"/><stop offset="1" stop-color="#BFE0F7" stop-opacity=".9"/></linearGradient>
<filter id="{p}-sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#000" flood-opacity=".22"/></filter>
</defs>'''


DROP = "M0,-24 C10,-9 17,2 17,10 A17,17 0 1 1 -17,10 C-17,2 -10,-9 0,-24 Z"
def drop(cls, x, y, s=1.0, color="#6FB7E8"):
    return (f'<g class="{cls}" transform="translate({x},{y}) scale({s})"><path d="{DROP}" fill="{color}" stroke="#2F6FA3" stroke-width="3"/>'
            f'<ellipse cx="-5" cy="6" rx="4" ry="7" fill="#fff" opacity=".6"/></g>')


def lips(p, cx, cy, s=1.0, cracks=True):
    """Close-up lips, centre (cx,cy). Crack marks: class p-ck (opacity anim). Upper/lower groups p-up, p-lo."""
    ck = "".join(f'<path class="{p}-ck" d="M{x},{y} l{dx},{dy}" stroke="#F7E1DC" stroke-width="5" stroke-linecap="round"/>'
                 for x, y, dx, dy in [(-200, -38, 6, 26), (-120, -62, 4, 30), (-40, -48, 3, 24), (60, -52, -4, 28), (150, -50, -6, 26),
                                      (-170, 30, 5, 30), (-80, 42, 3, 34), (10, 46, 0, 34), (100, 42, -3, 32), (190, 28, -6, 28)]) if cracks else ""
    return f'''<g transform="translate({cx},{cy}) scale({s})"><g id="{p}" filter="url(#{p.split('-')[0]}-sh)">
  <path id="{p}-up" d="M-300,0 C-200,-40 -130,-112 -55,-84 C-25,-72 -12,-60 0,-70 C12,-60 25,-72 55,-84 C130,-112 200,-40 300,0 C150,14 -150,14 -300,0 Z" fill="url(#{p.split('-')[0]}-lip)" stroke="#6B2A30" stroke-width="6"/>
  <path id="{p}-lo" d="M-300,0 C-150,14 150,14 300,0 C230,118 -230,118 -300,0 Z" fill="url(#{p.split('-')[0]}-lip)" stroke="#6B2A30" stroke-width="6"/>
  <path d="M-290,2 C-150,16 150,16 290,2" stroke="#5A1F26" stroke-width="7" fill="none"/>
  <ellipse cx="-60" cy="52" rx="70" ry="14" fill="#fff" opacity=".22"/>
  {ck}
</g></g>'''


FOOT = ("M-330,70 C-350,20 -330,-30 -270,-44 C-180,-64 -60,-60 40,-70 C70,-150 80,-300 90,-420 L260,-420 "
        "C262,-300 270,-170 300,-90 C330,-40 350,20 320,62 C300,84 260,90 200,90 L-280,92 C-310,92 -326,84 -330,70 Z")
def foot(p, cx, cy, s=1.0):
    """Side view of a bare foot (toes left, heel right). Thick heel layer p-thick, cracks p-cr (draw)."""
    cr = "".join(f'<path class="{p}-cr lr" d="{d}" style="stroke:#B3261E;stroke-width:9"/>' for d in [
        "M330,10 l-34,12 l14,18 l-30,16", "M306,74 l-26,-20 l-10,16 l-26,-12", "M240,90 l-10,-28 l-20,8 l-10,-22", "M328,-40 l-30,10 l10,20"])
    toes = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#{p.split("-")[0]}-skin)" stroke="#8A4E33" stroke-width="5"/>'
                   for x, y, rx, ry in [(-318, 18, 34, 40), (-286, -26, 22, 20)])
    return f'''<g transform="translate({cx},{cy}) scale({s})"><g id="{p}" filter="url(#{p.split('-')[0]}-sh)">
  <path d="{FOOT}" fill="url(#{p.split('-')[0]}-skin)" stroke="#8A4E33" stroke-width="6" stroke-linejoin="round"/>
  {toes}
  <path id="{p}-thick" d="M180,90 C270,88 318,70 334,30 C342,0 330,-40 306,-80" fill="none" stroke="#E9D3A8" stroke-width="26" stroke-linecap="round" opacity="0"/>
  <path d="M120,-40 C160,-20 190,0 200,40" stroke="#B06C4C" stroke-width="5" fill="none" opacity=".5"/>
  {cr}
</g></g>'''


def hand(p, cx, cy, s=1.0):
    fingers = "".join(f'<rect x="{x}" y="{y}" width="46" height="{h}" rx="23" fill="url(#{p.split("-")[0]}-skin)" stroke="#8A4E33" stroke-width="5"/>'
                      for x, y, h in [(-100, -190, 170), (-48, -218, 196), (4, -206, 186), (56, -176, 156)])
    return f'''<g transform="translate({cx},{cy}) scale({s})"><g id="{p}">
  {fingers}
  <path d="M-110,-60 L104,-60 C110,40 90,120 0,130 C-90,128 -112,60 -110,-60 Z" fill="url(#{p.split('-')[0]}-skin)" stroke="#8A4E33" stroke-width="5"/>
  <path d="M-104,-20 C-150,-40 -184,-90 -170,-120 C-150,-140 -120,-100 -96,-70" fill="url(#{p.split('-')[0]}-skin)" stroke="#8A4E33" stroke-width="5"/>
  <path d="M-60,10 l20,8 M-10,40 l24,-6 M30,0 l18,14 M-40,70 l22,4 M40,60 l14,12" stroke="#F3E2D6" stroke-width="5" stroke-linecap="round"/>
</g></g>'''


def thermo(p, x, y, val, color, label, lab_id):
    top = y - 460
    h = 420 * val / 40
    ticks = "".join(f'<path d="M{x+34},{y-40-420*v/40} l{22 if v%10==0 else 12},0" stroke="{INK}" stroke-width="4"/>' +
                    (f'<text x="{x+64}" y="{y-40-420*v/40+12}" font-size="34" font-weight="700" fill="{INK}" font-family="Baloo Da 2">{v}°</text>' if v % 10 == 0 else "")
                    for v in range(0, 41, 5))
    return f'''<g id="{p}">
  <rect x="{x-30}" y="{top}" width="60" height="460" rx="30" fill="#fff" stroke="{INK}" stroke-width="6"/>
  <rect id="{p}-fill" x="{x-15}" y="{y-40-h}" width="30" height="{h+40}" rx="15" fill="{color}"/>
  <circle cx="{x}" cy="{y}" r="56" fill="{color}" stroke="{INK}" stroke-width="6"/>
  <circle cx="{x-16}" cy="{y-16}" r="14" fill="#fff" opacity=".5"/>
  {ticks}
  <text id="{lab_id}" x="{x}" y="{y+120}" font-size="54" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Baloo Da 2">{label}</text>
</g>'''


def xmark(id_, x, y, r=60):
    return (f'<g id="{id_}" transform="translate({x},{y})"><circle r="{r}" fill="{RED}"/>'
            f'<path d="M{-r*.4},{-r*.4} L{r*.4},{r*.4} M{r*.4},{-r*.4} L{-r*.4},{r*.4}" stroke="#fff" stroke-width="{r*.22}" stroke-linecap="round"/></g>')


def tick(id_, x, y, r=60, color="#1E9E5A"):
    return (f'<g id="{id_}" transform="translate({x},{y})"><circle r="{r}" fill="{color}"/>'
            f'<path d="M{-r*.42},{0} L{-r*.1},{r*.32} L{r*.45},{-r*.35}" stroke="#fff" stroke-width="{r*.22}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


scenes = []
def scene(id_, start, end, body, js, css="", dark=False):
    scenes.append((id_, round(start, 3), round(end - start, 3), body, js, css, dark))
R = lambda t, s: round(t - s, 3)
def cut(line):  # scene boundary just before a line starts
    return round(LS(line) - 0.3, 3)

# ---------- s1 hook (L1): lips, heel, hand ----------
s, e = 0.0, cut(2)
body = f'''
<svg class="full">{defs("s1")}
<g id="s1-c1">{lips("s1-l", 540, 560, 0.85)}</g>
<g id="s1-c2">{foot("s1-f", 330, 940, 0.55)}</g>
<g id="s1-c3">{hand("s1-h", 820, 960, 0.85)}</g>
</svg>
{text("s1-a", "শীত এলেই", 540, 330, 110)}
{text("s1-t1", "ঠোঁট ফাটে", 830, 450, 70, "r", 800, "rotate:-6deg")}
{text("s1-t2", "গোড়ালি ফাটে", 330, 1130, 64, "r")}
{text("s1-t3", "হাত খসখসে", 820, 1130, 64, "r")}
'''
js = f'''
focus(tl,'#s1-a',0.05);
pop(tl,'#s1-c1',{R(T(1,2)-0.1,s)}); focus(tl,'#s1-t1',{R(T(1,3),s)});
tl.fromTo('.s1-l-ck',{{opacity:0}},{{opacity:1,duration:0.4,stagger:0.05}},{R(T(1,3),s)});
pop(tl,'#s1-c2',{R(T(1,4)-0.1,s)}); draw(tl,'.s1-f-cr',{R(T(1,5),s)},0.5); focus(tl,'#s1-t2',{R(T(1,5),s)});
pop(tl,'#s1-c3',{R(T(1,6)-0.1,s)}); focus(tl,'#s1-t3',{R(T(1,7),s)});
'''
scene("s1", s, e, body, js)

# ---------- s2 comment hook (L2) ----------
s, e = e, cut(3)
body = f'''
{text("s2-a", "আপনারও কি এমন হয়?", 540, 420, 92)}
<div id="s2-bub" class="card" style="left:190px;top:560px;width:700px;height:430px"></div>
<svg class="full"><path id="s2-tail" d="M300,985 L260,1060 L380,988 Z" fill="#fff"/></svg>
{text("s2-c", "কমেন্টে লিখুন", 540, 650, 70, "", 700)}
<div id="s2-yes" class="abs" style="left:250px;top:740px;width:260px;height:160px;border-radius:40px;background:{RED};color:#fff;font-weight:800;font-size:92px;display:flex;align-items:center;justify-content:center">হ্যাঁ</div>
<div id="s2-no" class="abs" style="left:570px;top:740px;width:260px;height:160px;border-radius:40px;background:{INK};color:#fff;font-weight:800;font-size:92px;display:flex;align-items:center;justify-content:center">না</div>
<svg id="s2-cur" class="abs" viewBox="0 0 24 24" style="left:430px;top:840px;width:90px;height:90px"><path d="M3,2 L3,20 L8,15 L11.5,22 L14.5,20.5 L11,14 L18,14 Z" fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>
'''
js = f'''
focus(tl,'#s2-a',0.05);
pop(tl,'#s2-bub,#s2-tail',{R(T(2,4)-0.15,s)});
rise(tl,'#s2-c',{R(T(2,4),s)});
pop(tl,'#s2-yes',{R(T(2,7),s)}); pop(tl,'#s2-no',{R(T(2,9),s)});
tl.fromTo('#s2-cur',{{opacity:0,x:260,y:260}},{{opacity:1,x:0,y:0,duration:0.5,ease:'power2.out'}},{R(T(2,7)+0.1,s)});
tl.to('#s2-cur',{{scale:0.8,duration:0.08,yoyo:true,repeat:1}},{R(T(2,7)+0.65,s)});
tl.to('#s2-yes',{{scale:0.9,duration:0.08,yoyo:true,repeat:1}},{R(T(2,7)+0.65,s)});
'''
scene("s2", s, e, body, js)

# ---------- s3 summer vs winter (L3) ----------
s, e = e, cut(4)
sun_rays = "".join(f'<path d="M0,-120 L0,-160" transform="rotate({a})" stroke="{WARM}" stroke-width="14" stroke-linecap="round"/>' for a in range(0, 360, 45))
flake = "".join(f'<path d="M0,0 L0,-120 M0,-70 l-28,-28 M0,-70 l28,-28" transform="rotate({a})" stroke="{BLUE}" stroke-width="14" stroke-linecap="round" fill="none"/>' for a in range(0, 360, 60))
body = f'''
<svg class="full">
<g transform="translate(300,650)"><g id="s3-sun"><circle r="95" fill="#FFC43D" stroke="{WARM}" stroke-width="10"/>{sun_rays}</g></g>
<g transform="translate(780,650)"><g id="s3-fl">{flake}<circle r="22" fill="{BLUE}"/></g></g>
<line x1="540" y1="470" x2="540" y2="860" stroke="{INK}" stroke-width="5" stroke-dasharray="14 16" opacity=".35"/>
{tick("s3-ok", 300, 870, 52)}
{xmark("s3-x", 780, 870, 52)}
</svg>
{text("s3-a", "গরমকালে", 320, 430, 78)}
{text("s3-b", "শীতে", 780, 430, 78)}
{text("s3-c", "শীতে কেন?", 540, 1080, 130, "r")}
'''
js = f'''
rise(tl,'#s3-sun',0.05); focus(tl,'#s3-a',{R(T(3,1),s)});
tl.to('#s3-sun',{{rotation:30,transformOrigin:'50% 50%',duration:3,ease:'none'}},0.2);
pop(tl,'#s3-ok',{R(T(3,4),s)});
rise(tl,'#s3-fl',{R(T(3,6)-0.2,s)}); focus(tl,'#s3-b',{R(T(3,6)-0.2,s)});
tl.to('#s3-fl',{{rotation:-40,transformOrigin:'50% 50%',duration:2,ease:'none'}},{R(T(3,6),s)});
pop(tl,'#s3-x',{R(T(3,7),s)});
stamp(tl,'#s3-c',{R(T(3,7),s)});
'''
scene("s3", s, e, body, js)

# ---------- s4 answer: the air (L4) dark ----------
s, e = e, cut(5)
wind = "".join(f'<path class="s4-w lr" d="M{x0},{y} C{x0+200},{y-60} {x0+380},{y+60} {x0+560},{y} c60,-20 80,-80 30,-90 c-40,-6 -60,30 -36,50" style="stroke:#fff;stroke-width:10;opacity:.85"/>'
               for x0, y in [(180, 760), (260, 880), (140, 1000)])
body = f'''
<svg class="full">{wind}</svg>
{text("s4-a", "উত্তর লুকিয়ে আছে", 540, 470, 88)}
{text("s4-b", "বাতাসে", 540, 620, 170, "r")}
'''
js = f'''
focus(tl,'#s4-a',0.05);
stamp(tl,'#s4-b',{R(T(4,3),s)});
draw(tl,'.s4-w',{R(T(4,3),s)},0.7);
tl.to('.s4-w',{{x:40,duration:1.2,ease:'sine.inOut',yoyo:true,repeat:1}},{R(T(4,3)+0.6,s)});
'''
scene("s4", s, e, body, js, dark=True)

# ---------- s5 air capacity boxes (L5-L7) ----------
s, e = e, cut(8)
random.seed(4)
def box_drops(cls, x0, y0, n):
    pts, out = [], ""
    while len(pts) < n:
        x, y = x0 + random.uniform(40, 300), y0 + random.uniform(60, 380)
        if all((x - a) ** 2 + (y - b) ** 2 > 44 ** 2 for a, b in pts): pts.append((x, y))
    for i, (x, y) in enumerate(pts): out += drop(f"{cls}", round(x), round(y), 0.9)
    return out
body = f'''
<svg class="full">{defs("s5")}
<rect id="s5-wb" x="120" y="470" width="350" height="460" rx="36" fill="url(#s5-warm)" stroke="{WARM}" stroke-width="8"/>
<rect id="s5-cb" x="610" y="470" width="350" height="460" rx="36" fill="url(#s5-cold)" stroke="{BLUE}" stroke-width="8"/>
{box_drops("s5-wd", 120, 470, 30)}
{box_drops("s5-cd", 610, 470, 9)}
</svg>
{text("s5-a", "গরম বাতাস", 295, 410, 66)}
{text("s5-b", "ঠান্ডা বাতাস", 785, 410, 66)}
{text("s5-t1", "৩০°", 295, 330, 80, "", 800, f"color:{WARM}")}
{text("s5-t2", "১০°", 785, 330, 80, "", 800, f"color:{BLUE}")}
{text("s5-g1", "<span id='s5-n1'>০</span> গ্রাম", 295, 1010, 84, "r")}
{text("s5-g2", "<span id='s5-n2'>০</span> গ্রাম", 785, 1010, 84, "r")}
{text("s5-m", "এক ঘনমিটার বাতাসে পানি", 540, 1110, 52, "", 700)}
<div id="s5-third" class="t" style="left:785px;top:700px;transform:translate(-50%,-50%);font-size:110px;color:#fff;background:{RED};border-radius:30px;padding:8px 30px 0">১/৩</div>
'''
bn = "০১২৩৪৫৬৭৮৯"
js = f'''
rise(tl,'#s5-wb',0.05); focus(tl,'#s5-a',{R(T(5,1),s)});
tl.fromTo('.s5-wd',{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.25,stagger:0.05,ease:'back.out(2)'}},{R(T(5,3),s)});
rise(tl,'#s5-cb',{R(T(5,8),s)}); focus(tl,'#s5-b',{R(T(5,8),s)});
tl.fromTo('.s5-cd',{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.25,stagger:0.08,ease:'back.out(2)'}},{R(T(5,10),s)});
pop(tl,'#s5-t1',{R(T(6,0),s)});
tl.to('#s5-wb',{{scale:1.04,transformOrigin:'50% 50%',duration:0.2,yoyo:true,repeat:1}},{R(T(6,0),s)});
rise(tl,'#s5-g1',{R(T(6,5),s)}); rise(tl,'#s5-m',{R(T(6,2),s)});
(function(){{ const o={{v:0}}; const bn='{bn}'; tl.to(o,{{v:30,duration:0.9,ease:'power2.out',onUpdate:()=>{{document.getElementById('s5-n1').textContent=String(Math.round(o.v)).split('').map(d=>bn[+d]).join('');}}}},{R(T(6,5),s)}); }})();
pop(tl,'#s5-t2',{R(T(7,0),s)});
tl.to('#s5-cb',{{scale:1.04,transformOrigin:'50% 50%',duration:0.2,yoyo:true,repeat:1}},{R(T(7,0),s)});
rise(tl,'#s5-g2',{R(T(7,3),s)});
(function(){{ const o={{v:0}}; const bn='{bn}'; tl.to(o,{{v:9,duration:0.6,ease:'power2.out',onUpdate:()=>{{document.getElementById('s5-n2').textContent=bn[Math.round(o.v)];}}}},{R(T(7,3),s)}); }})();
stamp(tl,'#s5-third',{R(T(7,7),s)});
'''
scene("s5", s, e, body, js)

# ---------- s6 dry air pulls water from skin (L8) ----------
s, e = e, cut(9)
sd = "".join(drop("s6-d", x, 905, 0.9) for x in (200, 340, 480, 620, 760, 900))
body = f'''
<svg class="full">{defs("s6")}
<rect x="60" y="880" width="960" height="70" rx="20" fill="#F1C7B0" stroke="#8A4E33" stroke-width="5"/>
<rect x="60" y="950" width="960" height="190" rx="20" fill="url(#s6-skin)" stroke="#8A4E33" stroke-width="5"/>
{sd}
<g id="s6-ar">{''.join(f'<path d="M{x},820 L{x},640 M{x-26},670 L{x},636 L{x+26},670" class="ln" style="stroke:{BLUE};stroke-width:8"/>' for x in (270, 540, 810))}</g>
</svg>
{text("s6-a", "শুকনো বাতাস", 540, 420, 100)}
{text("s6-b", "ত্বক", 150, 1045, 64, "", 800, "color:#fff")}
{text("s6-c", "পানি টেনে নেয়", 540, 560, 84, "r")}
'''
js = f'''
focus(tl,'#s6-a',0.1);
rise(tl,'#s6-b',{R(T(8,5),s)});
pop(tl,'.s6-d',{R(T(8,5),s)});
tl.fromTo('#s6-ar',{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.3}},{R(T(8,6),s)});
tl.to('.s6-d',{{y:-330,opacity:0,duration:1.4,stagger:0.12,ease:'power1.in'}},{R(T(8,7),s)});
focus(tl,'#s6-c',{R(T(8,7),s)});
'''
scene("s6", s, e, body, js)

# ---------- s7 brick wall (L9-L11) ----------
s, e = e, cut(12)
bricks, bx = "", []
for r in range(6):
    off = 0 if r % 2 == 0 else -90
    for c in range(6):
        x = 120 + off + c * 180; y = 480 + r * 78
        if x < 60 or x + 160 > 1020: continue
        bricks += f'<rect class="s7-b s7-r{r}" x="{x}" y="{y}" width="164" height="62" rx="10" fill="url(#s7-skin)" stroke="#8A4E33" stroke-width="4"/>'
crack = "M560,470 L520,540 L580,610 L510,690 L570,770 L520,850 L560,940"
body = f'''
<svg class="full">{defs("s7")}
<rect id="s7-mortar" x="70" y="466" width="940" height="484" rx="14" fill="{OIL}"/>
{bricks}
<path id="s7-ck" d="{crack}" class="lr" style="stroke-width:14"/>
<path id="s7-ck2" d="M300,480 L330,560 L280,630 L320,700" class="lr" style="stroke-width:10"/>
<path id="s7-ck3" d="M820,940 L790,860 L840,800 L800,730" class="lr" style="stroke-width:10"/>
</svg>
{text("s7-a", "ত্বক = ইটের দেয়াল", 540, 360, 90)}
<div id="s7-l1" class="t" style="left:300px;top:1030px;transform:translate(-50%,-50%);font-size:60px;background:{SKIN_B};color:#fff;border-radius:24px;padding:6px 24px 0">কোষ = ইট</div>
<div id="s7-l2" class="t" style="left:770px;top:1030px;transform:translate(-50%,-50%);font-size:60px;background:{OIL};color:{INK};border-radius:24px;padding:6px 24px 0">তেল = সিমেন্ট</div>
{text("s7-f", "ফাটল!", 540, 700, 170, "r", 800, "text-shadow:0 6px 0 #fff, 0 -6px 0 #fff, 6px 0 0 #fff, -6px 0 0 #fff")}
'''
js = f'''
focus(tl,'#s7-a',0.05);
tl.fromTo('.s7-b',{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.22,stagger:0.06,ease:'back.out(1.6)'}},{R(T(9,0)+0.2,s)});
tl.fromTo('#s7-mortar',{{opacity:0}},{{opacity:1,duration:0.3}},{R(T(9,0)+0.2,s)});
pop(tl,'#s7-l1',{R(T(10,0),s)});
tl.to('.s7-b',{{scale:1.04,transformOrigin:'50% 50%',duration:0.15,yoyo:true,repeat:1,stagger:0.01}},{R(T(10,2),s)});
pop(tl,'#s7-l2',{R(T(10,5),s)});
tl.to('#s7-mortar',{{fill:'#FFD978',duration:0.15,yoyo:true,repeat:3}},{R(T(10,8),s)});
tl.to('#s7-mortar',{{fill:'#C9B79A',duration:1.0}},{R(T(11,0),s)});
tl.to('.s7-b',{{fill:'#C9A48E',duration:1.0}},{R(T(11,4),s)});
tl.to('#s7-l1,#s7-l2',{{opacity:0,duration:0.3}},{R(T(11,0),s)});
draw(tl,'#s7-ck',{R(T(11,7),s)},0.45); draw(tl,'#s7-ck2',{R(T(11,7)+0.2,s)},0.35); draw(tl,'#s7-ck3',{R(T(11,7)+0.3,s)},0.35);
tl.to('#s7-wrap',{{x:8,duration:0.04,yoyo:true,repeat:7}},{R(T(11,7),s)});
stamp(tl,'#s7-f',{R(T(11,8),s)});
'''
scene("s7", s, e, body, js)

# ---------- s8 lips: no oil glands, thin skin (L12-L13) ----------
s, e = e, cut(14)
body = f'''
<svg class="full">{defs("s8")}
{lips("s8-l", 540, 620, 1.2)}
{xmark("s8-x", 860, 400, 62)}
<g id="s8-bars">
<rect x="170" y="910" width="330" height="90" rx="16" fill="url(#s8-skin)" stroke="#8A4E33" stroke-width="5"/>
<rect x="600" y="940" width="330" height="30" rx="10" fill="url(#s8-lip)" stroke="#6B2A30" stroke-width="5"/>
</g>
{''.join(drop("s8-d", x, 900, 0.8) for x in (680, 770, 860))}
</svg>
{text("s8-a", "তেলগ্রন্থি নেই", 470, 400, 96, "r")}
{text("s8-g", "গালের চামড়া", 335, 1060, 50, "", 700)}
{text("s8-h", "ঠোঁট: পাতলা", 765, 1060, 50, "r", 800)}
'''
js = f'''
rise(tl,'#s8-l',0.05);
focus(tl,'#s8-a',{R(T(12,6),s)}); pop(tl,'#s8-x',{R(T(12,7),s)});
tl.to('.s8-l-ck',{{opacity:1,duration:0.3}},0);
tl.fromTo('#s8-bars',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3}},{R(T(13,0),s)});
rise(tl,'#s8-g',{R(T(13,0),s)}); focus(tl,'#s8-h',{R(T(13,3),s)});
tl.fromTo('.s8-d',{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.2,stagger:0.08}},{R(T(13,6),s)});
tl.to('.s8-d',{{opacity:0,y:-260,duration:1.0,stagger:0.1,ease:'power1.in'}},{R(T(13,6)+0.3,s)});
'''
scene("s8", s, e, body, js)

# ---------- s9 licking = biggest mistake (L14) dark ----------
s, e = e, cut(15)
body = f'''
<svg class="full">{defs("s9")}
<g id="s9-lp">{lips("s9-l", 540, 560, 1.0)}</g>
<path id="s9-tg" d="M-90,0 C-90,90 90,90 90,0 Z" transform="translate(540,566)" fill="#E06A78" stroke="#8C2A3A" stroke-width="6"/>
{xmark("s9-x", 540, 830, 80)}
</svg>
{text("s9-a", "জিভ দিয়ে ভেজানো", 540, 330, 84)}
{text("s9-b", "সবচেয়ে বড় ভুল", 540, 1040, 110, "r")}
'''
js = f'''
focus(tl,'#s9-a',0.05); rise(tl,'#s9-lp',0.05);
tl.set('.s9-l-ck',{{opacity:1}},0);
tl.fromTo('#s9-tg',{{opacity:0,scaleY:0.2,transformOrigin:'50% 0%'}},{{opacity:1,scaleY:1,duration:0.3}},{R(T(14,2),s)});
tl.to('#s9-tg',{{x:-150,duration:0.35,yoyo:true,repeat:3,ease:'sine.inOut'}},{R(T(14,2)+0.3,s)});
tl.to('#s9-tg',{{opacity:0,scaleY:0.2,duration:0.2}},{R(T(14,5),s)});
pop(tl,'#s9-x',{R(T(14,6),s)});
stamp(tl,'#s9-b',{R(T(14,7),s)});
'''
scene("s9", s, e, body, js, dark=True)

# ---------- s10 saliva dries, enzyme (L15-L16) ----------
s, e = e, cut(17)
pacs = "".join(f'<g class="s10-pac" transform="translate({x},{y})"><path d="M0,0 L22,-12 A26,26 0 1 0 22,12 Z" fill="#7A4BC2"/><circle cx="-4" cy="-12" r="4" fill="#fff"/></g>'
               for x, y in [(260, 560), (400, 520), (560, 515), (700, 525), (830, 560), (330, 700), (520, 720), (740, 700)])
steams = "".join(f'<path class="steam s10-st" d="M{x},520 c-24,-40 24,-80 0,-120 c-24,-40 24,-80 0,-120"/>' for x in (380, 540, 700))
body = f'''
<svg class="full">{defs("s10")}
{lips("s10-l", 540, 620, 1.15)}
<path id="s10-wet" d="M-300,0 C-150,14 150,14 300,0 C230,118 -230,118 -300,0 Z" transform="translate(540,620) scale(1.15)" fill="#BFE6FF" opacity="0"/>
{steams}
{pacs}
</svg>
{text("s10-a", "লালা শুকায়", 540, 410, 96)}
{text("s10-b", "আরও শুকনো!", 540, 930, 100, "r")}
{text("s10-c", "এনজাইম", 540, 950, 96, "", 800, "color:#7A4BC2")}
'''
js = f'''
focus(tl,'#s10-a',0.05);
tl.set('.s10-l-ck',{{opacity:0.3}},0);
tl.to('#s10-wet',{{opacity:0.55,duration:0.25}},0.1);
tl.to('#s10-wet',{{opacity:0,duration:1.4}},{R(T(15,2),s)});
steam(tl,'.s10-st',{R(T(15,1),s)},1.6);
tl.to('.s10-l-ck',{{opacity:1,duration:0.6}},{R(T(15,5),s)});
focus(tl,'#s10-b',{R(T(15,7),s)});
tl.to('#s10-b',{{opacity:0,duration:0.25}},{R(LS(16)-0.1,s)});
focus(tl,'#s10-c',{R(T(16,1),s)});
tl.fromTo('.s10-pac',{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.25,stagger:0.07,ease:'back.out(2)'}},{R(T(16,1),s)});
tl.to('.s10-pac path',{{attr:{{d:'M0,0 L26,-2 A26,26 0 1 0 26,2 Z'}},duration:0.12,yoyo:true,repeat:11}},{R(T(16,2),s)});
tl.to('#s10-l',{{opacity:0.75,duration:1}},{R(T(16,5),s)});
'''
scene("s10", s, e, body, js)

# ---------- s11 heel (L17-L19) ----------
s, e = e, cut(20)
body = f'''
<svg class="full">{defs("s11")}
{foot("s11-f", 520, 900, 1.05)}
{xmark("s11-x", 870, 380, 56)}
<g id="s11-wt"><path d="M705,330 L705,560" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M655,520 L705,600 L755,520 Z" fill="{INK}"/></g>
</svg>
{text("s11-a", "পায়ের তালু", 420, 340, 84)}
{text("s11-b", "তেলগ্রন্থি নেই", 420, 450, 76, "r")}
{text("s11-c", "মোটা আর শক্ত", 300, 1130, 70, "", 800)}
{text("s11-d", "পুরো শরীরের ভার", 340, 430, 72, "r")}
{text("s11-e", "ফেটে যায়!", 780, 1130, 96, "r")}
'''
js = f'''
rise(tl,'#s11-f',0.05);
tl.to('#s11-f',{{y:-10,duration:1.2,yoyo:true,repeat:Math.floor({e-s}/1.2)-1,ease:'sine.inOut'}},0.5);
focus(tl,'#s11-a',{R(T(17,4),s)}); focus(tl,'#s11-b',{R(T(17,7),s)}); pop(tl,'#s11-x',{R(T(17,8),s)});
tl.to('#s11-a,#s11-b,#s11-x',{{opacity:0,duration:0.25}},{R(LS(18)-0.1,s)});
tl.to('#s11-f-thick',{{opacity:1,duration:0.4}},{R(T(18,2),s)});
focus(tl,'#s11-c',{R(T(18,2),s)});
tl.fromTo('#s11-wt',{{opacity:0,y:-120}},{{opacity:1,y:0,duration:0.35,ease:'power3.in'}},{R(T(18,6),s)});
focus(tl,'#s11-d',{R(T(18,7),s)});
tl.to('#s11-f',{{scaleY:0.96,transformOrigin:'50% 100%',duration:0.25,yoyo:true,repeat:5,ease:'sine.inOut'}},{R(T(18,7),s)});
tl.to('#s11-c',{{opacity:0,duration:0.2}},{R(LS(19),s)});
draw(tl,'.s11-f-cr',{R(T(19,7),s)},0.5);
tl.to('#s11-f',{{x:8,duration:0.04,yoyo:true,repeat:7}},{R(T(19,7),s)});
stamp(tl,'#s11-e',{R(T(19,8),s)});
'''
scene("s11", s, e, body, js)

# ---------- s12 hot bath washes oil (L20-L21) ----------
s, e = e, cut(22)
steams = "".join(f'<path class="steam s12-st" d="M{x},700 c-24,-40 24,-80 0,-120 c-24,-40 24,-80 0,-120"/>' for x in (420, 520, 620))
oils = "".join(f'<circle class="s12-o" cx="{x}" cy="{y}" r="18" fill="{OIL}" stroke="#B88A1C" stroke-width="3"/>' for x, y in [(220, 905), (330, 895), (450, 908), (570, 896), (690, 906), (810, 897), (900, 905)])
streaks = "".join(f'<path class="s12-w" d="M{x},560 L{x-24},880" stroke="#7FC3EE" stroke-width="10" stroke-linecap="round" opacity="0"/>' for x in range(200, 960, 90))
body = f'''
{photo("s12-bk", "bucket", 540, 830, 440)}
<svg class="full">{defs("s12")}{steams}
<g id="s12-sk" opacity="0"><rect x="120" y="920" width="840" height="110" rx="20" fill="url(#s12-skin)" stroke="#8A4E33" stroke-width="5"/>{oils}{streaks}</g>
</svg>
{text("s12-a", "গরম পানিতে", 540, 410, 96)}
{text("s12-b", "অনেকক্ষণ গোসল", 540, 515, 84, "r")}
{text("s12-c", "তেল ধুয়ে যায়", 540, 1110, 96, "r")}
{text("s12-h", "গরম পানি", 540, 420, 110)}
'''
js = f'''
rise(tl,'#s12-bk',0.05);
steam(tl,'.s12-st',0.3,4.5);
focus(tl,'#s12-a',{R(T(20,6),s)}); focus(tl,'#s12-b',{R(T(20,8),s)});
tl.to('#s12-bk,#s12-a,#s12-b,.s12-st',{{opacity:0,duration:0.3}},{R(LS(21)-0.2,s)});
focus(tl,'#s12-h',{R(LS(21),s)});
tl.to('#s12-sk',{{opacity:1,duration:0.3}},{R(LS(21),s)});
tl.fromTo('.s12-w',{{opacity:0,y:-80}},{{opacity:0.8,y:60,duration:0.6,stagger:0.05,repeat:2,ease:'none'}},{R(T(21,4),s)});
tl.to('.s12-o',{{y:240,opacity:0,duration:1.0,stagger:0.08,ease:'power2.in'}},{R(T(21,4)+0.2,s)});
focus(tl,'#s12-c',{R(T(21,4),s)});
'''
scene("s12", s, e, body, js)

# ---------- s13 so what to do (L22) dark ----------
s, e = e, cut(23)
body = f'''
{text("s13-a", "তাহলে", 540, 560, 100)}
{text("s13-b", "উপায় কী?", 540, 720, 170, "r")}
'''
js = f'''
focus(tl,'#s13-a',0.02); stamp(tl,'#s13-b',{R(T(22,1),s)});
'''
scene("s13", s, e, body, js, dark=True)

# ---------- s14..s18 tips (L23-L27) ----------
TIPS = [
    (23, "১", "কুসুম গরম পানি", "অল্প সময়ে", "bucket", 400),
    (24, "২", "গোসলের পরপরই", "তেল বা লোশন", None, 0),
    (25, "৩", "জিভ নয়", "পেট্রোলিয়াম জেলি / লিপ বাম", None, 0),
    (26, "৪", "রাতে ক্রিম", "তারপর মোজা", "socks", 430),
    (27, "৫", "রক্ত বা ঘা হলে", "ডাক্তার দেখান", None, 0),
]
for k, (ln, num, h1, h2, ph, pw) in enumerate(TIPS):
    sid = f"s{14+k}"
    s, e = e, (cut(ln + 1) if ln < 27 else cut(28))
    badge = f'<div id="{sid}-n" class="abs" style="left:80px;top:380px;width:110px;height:110px;border-radius:65px;background:{RED};color:#fff;font-weight:800;font-size:90px;display:flex;align-items:center;justify-content:center;padding-top:10px">{num}</div>'
    if ln == 23:
        art = photo(f"{sid}-p", "bucket", 400, 720, 400) + f'<svg class="full">{thermo(f"{sid}-th", 820, 985, 34, "#F6A04D", "", f"{sid}-tl")}</svg>'
        js_art = f"rise(tl,'#{sid}-p',0.05); rise(tl,'#{sid}-th',{R(T(ln,2),s)}); tl.fromTo('#{sid}-th-fill',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:0.6}},{R(T(ln,2),s)});"
    elif ln == 24:
        art = photo(f"{sid}-p", "lotion", 360, 720, 230) + photo(f"{sid}-q", "oil", 700, 740, 220) + \
              f'<svg class="full">{"".join(drop(f"{sid}-d", x, y, 1.0) for x, y in [(520, 520), (580, 600), (500, 660)])}</svg>'
        js_art = f"rise(tl,'#{sid}-p',0.15); rise(tl,'#{sid}-q',0.3); pop(tl,'.{sid}-d',{R(T(ln,3),s)});"
    elif ln == 25:
        art = photo(f"{sid}-p", "jelly", 340, 760, 400) + photo(f"{sid}-q", "balm", 780, 740, 260) + f'<svg class="full">{xmark(f"{sid}-x", 920, 440, 44)}</svg>'
        js_art = f"pop(tl,'#{sid}-x',{R(T(ln,1),s)}); rise(tl,'#{sid}-p',0.25); rise(tl,'#{sid}-q',0.45);"
    elif ln == 26:
        art = photo(f"{sid}-p", "socks", 540, 760, 430) + \
              f'<svg class="full"><g transform="translate(920,440)"><g id="{sid}-moon"><path d="M0,-60 A60,60 0 1 0 50,40 A48,48 0 1 1 0,-60 Z" fill="#FFD166" stroke="{INK}" stroke-width="5"/></g></g></svg>'
        js_art = f"pop(tl,'#{sid}-moon',0.1); rise(tl,'#{sid}-p',0.3);"
    else:
        art = (f'<svg class="full"><g id="{sid}-dr" transform="translate(540,760)"><circle r="200" fill="#fff" stroke="{INK}" stroke-width="8"/>'
               f'<path d="M-50,-140 h100 v90 h90 v100 h-90 v90 h-100 v-90 h-90 v-100 h90 Z" fill="{RED}"/></g></svg>')
        js_art = f"pop(tl,'#{sid}-dr',0.3); tl.to('#{sid}-dr',{{scale:1.06,duration:0.3,yoyo:true,repeat:3}},{R(T(ln,6),s)});"
    body = f'''
{badge}
{text(f"{sid}-a", h1, 620, 440, 84, "", 800)}
{text(f"{sid}-b", h2, 540, 1090, 80 if len(h2) < 16 else 62, "r")}
{art}
'''
    js = f'''
pop(tl,'#{sid}-n',0.05); focus(tl,'#{sid}-a',0.1);
{js_art}
focus(tl,'#{sid}-b',{R(T(ln, min(3, len(LW[ln-1])-1)),s)});
'''
    scene(sid, s, e, body, js)

# ---------- follow card (L28-L29) dark ----------
s, e = e, TOTAL
def icon(name):
    d = re.search(r'd="([^"]+)"', open(os.path.join(HF, "assets/img", f"{name}.svg")).read()).group(1)
    if name == "facebook":
        b = f'<circle cx="12" cy="12" r="11.6" fill="#fff"/><path fill="#0866FF" d="{d}"/>'
    elif name == "youtube":
        b = f'<rect x="4" y="6" width="16" height="12" fill="#fff"/><path fill="#FF0000" d="{d}"/>'
    else:
        b = ('<defs><linearGradient id="igg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FEDA75"/><stop offset=".3" stop-color="#FA7E1E"/>'
             '<stop offset=".6" stop-color="#D62976"/><stop offset=".8" stop-color="#962FBF"/><stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs>'
             f'<path fill="url(#igg)" d="{d}"/>')
    return f'<svg class="ico" viewBox="0 0 24 24">{b}</svg>'
body = f'''
<div id="f-q" class="t" style="left:540px;top:350px;transform:translate(-50%,-50%);font-size:54px;line-height:1.3;white-space:normal;width:800px;color:#E9E9E9">আপনারও কি শীতে ঠোঁট ফাটে?<br/><span class="r">কমেন্টে লিখুন: হ্যাঁ / না</span></div>
<div id="f-logo" class="abs" style="left:290px;top:470px;width:500px;height:188px"><img src="assets/img/jr_logo.png" style="width:100%;height:100%"/></div>
<div id="f-ids" class="abs" style="left:0;top:700px;width:{W}px;text-align:center;font-weight:500;font-size:36px;color:#D6D6D6;line-height:1.7">
  <span class="idi">{icon("facebook")} Abdur Rahman</span><span class="idi">{icon("instagram")} @ramirez.jr77</span><br/><span class="idi">{icon("youtube")} @AR_RAMIREZ7</span>
</div>
<div id="f-btn" class="abs" style="left:290px;top:870px;width:500px;height:104px">
  <div class="abs" style="inset:0;border-radius:60px;background:#FF2D55;transform:translate(-8px,0)"></div>
  <div class="abs" style="inset:0;border-radius:60px;background:#22D3EE;transform:translate(8px,0)"></div>
  <div id="f-btnin" class="abs" style="inset:0;border-radius:60px;background:#fff;color:#000;font-weight:800;font-size:56px;display:flex;align-items:center;justify-content:center">+ ফলো করুন</div>
</div>
<div id="f-save" class="t" style="left:540px;top:1040px;transform:translate(-50%,-50%);font-size:50px;font-weight:700;color:#E9E9E9">সেভ করে রাখুন</div>
<div id="f-share" class="t" style="left:540px;top:1120px;transform:translate(-50%,-50%);font-size:50px;font-weight:700;color:#E9E9E9">বন্ধুকে পাঠিয়ে দিন ➜</div>
<svg id="f-cur" class="abs" viewBox="0 0 24 24" style="left:720px;top:940px;width:70px;height:70px"><path d="M3,2 L3,20 L8,15 L11.5,22 L14.5,20.5 L11,14 L18,14 Z" fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>
'''
css = ".ico{width:38px;height:38px;vertical-align:-8px;margin-right:8px}.idi{display:inline-block;margin:0 18px}"
js = f'''
tl.fromTo('#f-q',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3}},0.05);
tl.set('#f-logo',{{opacity:0}},0);
tl.set('#f-logo',{{opacity:1,x:-18,clipPath:'inset(0 0 60% 0)'}},0.5);
tl.set('#f-logo',{{x:14,clipPath:'inset(40% 0 0 0)'}},0.58);
tl.set('#f-logo',{{x:-8,clipPath:'inset(20% 0 30% 0)'}},0.66);
tl.set('#f-logo',{{x:6,clipPath:'inset(0 0 0 0)'}},0.74);
tl.set('#f-logo',{{x:0}},0.86);
tl.fromTo('#f-ids',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.35}},1.0);
tl.fromTo('#f-btn',{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.4,ease:'back.out(2)'}},{R(T(28,4)-0.3,s)});
tl.fromTo('#f-cur',{{opacity:0,x:220,y:200}},{{opacity:1,x:0,y:0,duration:0.6,ease:'power2.out'}},{R(T(28,4)-0.2,s)});
tl.to('#f-cur',{{scale:0.8,duration:0.08,yoyo:true,repeat:1}},{R(T(28,5),s)});
tl.to('#f-btn',{{scale:0.92,duration:0.08,yoyo:true,repeat:1}},{R(T(28,5),s)});
tl.to('#f-btnin',{{background:'#FFD7D8',duration:0.15}},{R(T(28,5)+0.05,s)});
pop(tl,'#f-save',{R(T(28,8),s)});
pop(tl,'#f-share',{R(T(29,6),s)});
'''
scene("follow", s, e, body, js, css, dark=True)

# ---------- captions ----------
def caption_groups():
    groups = []
    for line in sub_lines:
        chunk = []
        for t in line.split():
            chunk.append(t)
            if len(chunk) >= 3 or len(" ".join(chunk)) >= 15 or re.search(r"[,!?।:]$", t):
                groups.append(chunk); chunk = []
        if chunk: groups.append(chunk)
    out, k = [], 0
    for g in groups:
        out.append(list(zip(g, words[k:k + len(g)]))); k += len(g)
    return out

cg = caption_groups()
cap_html, cap_js = [], []
for gi, g in enumerate(cg):
    st = g[0][1]["start"]
    en = cg[gi + 1][0][1]["start"] if gi + 1 < len(cg) else TOTAL
    if gi + 1 < len(cg) and en - g[-1][1]["end"] > 0.6:
        en = g[-1][1]["end"] + 0.45
    st = round(st, 3); en = round(min(en, TOTAL), 3)
    spans = " ".join(f'<span id="cw{gi}_{wi}" class="cw">{t}</span>' for wi, (t, _) in enumerate(g))
    cap_html.append(f'<div id="cg{gi}" class="clip cg" data-start="{st}" data-duration="{round(en-st,3)}" data-track-index="0"><div id="cgi{gi}" class="cgi">{spans}</div></div>')
    cap_js.append(f"tl.fromTo('#cgi{gi}',{{opacity:0,y:18,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.14,ease:'power2.out'}},{st});")
    for wi, (t, w) in enumerate(g):
        cap_js.append(f"tl.set('#cw{gi}_{wi}',{{color:'{RED}'}},{w['start']});")
        nxt = g[wi + 1][1]["start"] if wi + 1 < len(g) else en - 0.01
        cap_js.append(f"tl.set('#cw{gi}_{wi}',{{color:'{INK}'}},{round(nxt,3)});")

captions = f'''<template>
<style>{FONT}
#root{{position:absolute;inset:0;font-family:'Baloo Da 2',sans-serif}}
.cg{{position:absolute;left:0;width:{W}px;bottom:600px;display:flex;justify-content:center}}
.cgi{{max-width:880px;text-align:center;font-weight:700;font-size:100px;line-height:1.15;color:{INK};
  background:rgba(251,246,239,.94);border-radius:28px;padding:6px 34px 0;box-shadow:0 8px 0 rgba(20,18,26,.18)}}
.cw{{display:inline-block}}
</style>
<div id="root" data-composition-id="caps" data-width="{W}" data-height="{H}">
{chr(10).join(cap_html)}
</div>
<script>
const tl = gsap.timeline({{paused:true}});
{chr(10).join(cap_js)}
window.__timelines["caps"] = tl;
</script>
</template>'''

os.makedirs(os.path.join(HF, "compositions"), exist_ok=True)
for f in os.listdir(os.path.join(HF, "compositions")):
    os.remove(os.path.join(HF, "compositions", f))
open(os.path.join(HF, "compositions", "caps.html"), "w").write(captions)

for (id_, st, dur, body, js, css, dark) in scenes:
    html = f'''<template>
<style>{FONT}{COMMON_CSS}{css}</style>
<div id="root" data-composition-id="{id_}" data-width="{W}" data-height="{H}">
<div id="{id_}-wrap" class="wrap{' dark' if dark else ''}"><div id="{id_}-drift" class="wrap">
{body}
</div></div>
</div>
<script>
(function(){{
const tl = gsap.timeline({{paused:true}});
{JS}
{'' if id_=='s1' else f"sceneIn(tl,'{id_}');"}
{js}
tl.fromTo('#{id_}-drift',{{scale:1,y:0}},{{scale:1.05,y:-12,duration:{dur},ease:'none'}},0);
{'' if id_=='follow' else f"sceneOut(tl,'{id_}',{dur});"}
window.__timelines["{id_}"] = tl;
}})();
</script>
</template>'''
    open(os.path.join(HF, "compositions", f"{id_}.html"), "w").write(html)

hosts = "\n".join(
    f'<div id="{id_}" data-composition-id="{id_}" data-composition-src="compositions/{id_}.html" data-start="{st}" data-duration="{dur}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>'
    for (id_, st, dur, *_) in scenes)

# SFX list (used by mix.py)
sfx = [("whoosh", round(st - 0.12, 2), 0.45) for (id_, st, *_) in scenes[1:]]
for t in [T(1, 2), T(1, 4), T(1, 6), T(2, 7), T(2, 9), T(3, 4), T(3, 7), T(4, 3), T(6, 5), T(7, 3), T(7, 7), T(10, 0), T(10, 5),
          T(12, 7), T(14, 6), T(16, 1), T(17, 8), T(18, 6), T(22, 1), T(28, 8)]:
    sfx.append(("pop", round(t, 3), 0.5))
sfx += [("crack", round(T(11, 7), 3), 0.7), ("crack", round(T(19, 7), 3), 0.7), ("tick", round(T(2, 7) + 0.65, 3), 0.8), ("tick", round(T(28, 5), 3), 0.8)]
json.dump(sorted(sfx, key=lambda x: x[1]), open(os.path.join(BASE, "sfx.json"), "w"))

# corner-logo TV-style animation windows (overlaid at finish): intro at 0, idents at ~25/50/75 %
FOLLOW_ST = scenes[-1][1]
WM_WIN = [(0.0, 2.8)] + [(round(TOTAL * f, 2), 2.6) for f in (0.25, 0.5, 0.75)]
json.dump({"wm": WM_WIN, "follow": FOLLOW_ST, "total": TOTAL}, open(os.path.join(BASE, "brand_windows.json"), "w"))
PILL = round(LS(17) + 0.2, 2)   # follow pill near the middle, in a free lower area
wm_js = "\n".join(f"tl.set('#wm',{{opacity:0}},{a}); tl.set('#wm',{{opacity:.55}},{round(a+d,2)});" for a, d in WM_WIN)

index = f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<script src="assets/lib/gsap.min.js"></script>
<style>{FONT}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:{CREAM}; }}
#root {{ width:100%; height:100%; position:relative; font-family:'Baloo Da 2',sans-serif; }}
#bg {{ position:absolute; inset:0; background-color:{CREAM};
  background-image: linear-gradient(rgba(20,18,26,.045) 2px, transparent 2px), linear-gradient(90deg, rgba(20,18,26,.045) 2px, transparent 2px);
  background-size: 60px 60px; z-index:0; }}
#wm {{ position:absolute; left:48px; top:276px; width:108px; height:41px; z-index:20; opacity:.55; mix-blend-mode:difference;
  background:url('assets/img/jr_logo.png') center/contain no-repeat; }}
#wmc {{ position:absolute; left:{(W-130)//2}px; top:{(H-49)//2}px; width:130px; height:49px; z-index:20; opacity:.07;
  background:url('assets/img/jr_logo.png') center/contain no-repeat; }}
#pill {{ position:absolute; left:290px; top:620px; z-index:21; }}
#pilli {{ transform:translateX(-50%) scale(.88); display:flex; align-items:center; gap:14px; background:#000; color:#fff; border-radius:50px; padding:10px 26px 6px 18px; font-size:38px; font-weight:700; white-space:nowrap; box-shadow:0 8px 20px rgba(0,0,0,.25) }}
#pilli img {{ width:84px; height:32px }}
#pilli b {{ background:{RED}; border-radius:30px; padding:2px 18px 0; font-weight:800 }}
#progbar {{ position:absolute; left:0; bottom:0; width:{W}px; height:12px; z-index:20; background:{RED}; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
<div id="bg" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0"></div>
{hosts}
<div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:10"></div>
<div id="wm" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="4"></div>
<div id="wmc" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="6"></div>
<div id="pill" class="clip" data-start="{PILL}" data-duration="3" data-track-index="7"><div id="pilli"><img src="assets/img/jr_logo.png"/>@AR_RAMIREZ7 <b>ফলো</b></div></div>
<div id="progbar" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="5"></div>
<audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-track-index="10" data-volume="1"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused:true }});
tl.fromTo('#pilli', {{ opacity:0, y:-20 }}, {{ opacity:1, y:0, duration:0.3, ease:'back.out(2)' }}, {PILL});
tl.to('#pilli', {{ opacity:0, duration:0.25 }}, {PILL + 2.7});
{wm_js}
tl.to('#wm', {{ opacity:0, duration:0.2 }}, {FOLLOW_ST});
tl.fromTo('#bg', {{ backgroundPosition:'0px 0px' }}, {{ backgroundPosition:'0px 180px', duration:{TOTAL}, ease:'none' }}, 0);
tl.fromTo('#progbar', {{ scaleX:0, transformOrigin:'0% 50%' }}, {{ scaleX:1, duration:{TOTAL}, ease:'none' }}, 0);
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
open(os.path.join(HF, "index.html"), "w").write(index)
print("scenes", [(a, b, c) for a, b, c, *_ in scenes]); print("caption groups", len(cg)); print("sfx", len(sfx))
