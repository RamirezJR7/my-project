#!/usr/bin/env python3
"""HyperFrames project for tubewell-pani (9:16, preset 1 · Kagoj, authored at 1080x1920).
Timing: words.json (pause-based alignment of the user's voice, align.py)."""
import json, os, re
from itertools import groupby

BASE = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(BASE, "hf")
W, H = 1080, 1920
D = json.load(open(os.path.join(BASE, "words.json")))
TOTAL = round(D["total"], 3)
CREAM, INK, RED = "#FBF6EF", "#14121A", "#F00E14"
BLUE, ICE, WARM = "#3E8ED0", "#9FD3F5", "#F08A24"

words = D["words"]
LW = {l: list(g) for l, g in groupby(words, key=lambda w: w["line"])}
def T(line, i=0):
    """start time of word i of script line (1-based line)."""
    return LW[line - 1][i]["start"]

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
.lr{{fill:none;stroke:{RED};stroke-width:8;stroke-linecap:round;stroke-linejoin:round}}
.steam{{fill:none;stroke:#C9C4BC;stroke-width:14;stroke-linecap:round;opacity:.0}}
"""

JS = r"""
function prep(sel){ document.querySelectorAll(sel).forEach(p=>{ const L=p.getTotalLength(); p.style.strokeDasharray=L+' '+L; p.style.strokeDashoffset=L; }); }
function draw(tl, sel, at, dur){ prep(sel); tl.to(sel,{strokeDashoffset:0,duration:dur||0.5,ease:'power2.inOut'},at); }
function pop(tl, sel, at){ tl.fromTo(sel,{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.32,ease:'back.out(2.2)'},at); }
function focus(tl, sel, at){ tl.fromTo(sel,{opacity:0,filter:'blur(14px)',scale:1.18},{opacity:1,filter:'blur(0px)',scale:1,duration:0.3,ease:'power3.out'},at); }
function rise(tl, sel, at){ tl.fromTo(sel,{opacity:0,y:40},{opacity:1,y:0,duration:0.35,ease:'power3.out'},at); }
function sceneIn(tl, id){ tl.fromTo('#'+id+'-wrap',{opacity:0,scale:1.06,filter:'blur(10px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:0.28,ease:'power3.out'},0); }
function sceneOut(tl, id, dur){ tl.to('#'+id+'-wrap',{opacity:0,scale:0.96,filter:'blur(8px)',duration:0.2,ease:'power2.in'},dur-0.22); }
function blink(tl, sel, at){ tl.to(sel,{scaleY:0.1,duration:0.06,transformOrigin:'50% 50%'},at).to(sel,{scaleY:1,duration:0.08},at+0.08); }
function steam(tl, sel, at, dur){ document.querySelectorAll(sel).forEach((p,i)=>{ const st=at+i*0.35; let t=st; while(t<at+dur){ tl.fromTo(p,{opacity:0,y:0,scaleX:1},{opacity:0.85,y:-60,duration:0.6,ease:'sine.out'},t); tl.to(p,{opacity:0,y:-150,scaleX:1.4,duration:0.9,ease:'sine.in'},t+0.6); t+=1.5; } }); }
function flow(tl, sel, at, dur){ tl.fromTo(sel,{opacity:0,scaleY:0,transformOrigin:'50% 0%'},{opacity:1,scaleY:1,duration:0.25,ease:'power2.out'},at); tl.fromTo(sel+' .drip',{y:0},{y:40,duration:0.25,ease:'none',repeat:Math.max(1,Math.floor(dur/0.25)-1)},at); }
"""


def text(id_, s, x, y, size, cls="", weight=800, extra=""):
    return (f'<div class="t {cls}" style="left:{x}px;top:{y}px;font-size:{size}px;font-weight:{weight};'
            f'transform:translate(-50%,-50%);{extra}"><div id="{id_}">{s}</div></div>')


def grad_defs(p):
    return f'''<defs>
<linearGradient id="{p}-metal" x1="0" x2="1"><stop offset="0" stop-color="#1F4A33"/><stop offset=".35" stop-color="#3F7D58"/><stop offset=".55" stop-color="#5E9C75"/><stop offset="1" stop-color="#17382A"/></linearGradient>
<linearGradient id="{p}-conc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D9D3C8"/><stop offset="1" stop-color="#A9A294"/></linearGradient>
<linearGradient id="{p}-water" x1="0" x2="1"><stop offset="0" stop-color="#7FC3EE" stop-opacity=".95"/><stop offset=".5" stop-color="#D8F0FF" stop-opacity=".95"/><stop offset="1" stop-color="#5BA8DD" stop-opacity=".95"/></linearGradient>
<radialGradient id="{p}-skin" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#D9A17A"/><stop offset="1" stop-color="#A9693F"/></radialGradient>
<linearGradient id="{p}-shawl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A7A45"/><stop offset="1" stop-color="#5E522B"/></linearGradient>
<filter id="{p}-sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#000" flood-opacity=".22"/></filter>
</defs>'''


def tubewell(p, x, y, s=1.0):
    """Hand pump; (x,y) = centre of the platform top. Handle pivots at #p-handle."""
    return f'''<g transform="translate({x},{y}) scale({s})"><g id="{p}-tw" filter="url(#{p}-sh)">
  <ellipse cx="0" cy="40" rx="250" ry="40" fill="#000" opacity=".12"/>
  <path d="M-230,0 L230,0 L250,40 L-250,40 Z" fill="url(#{p}-conc)"/>
  <rect x="-250" y="38" width="500" height="22" rx="6" fill="#968E80"/>
  <rect x="-30" y="-330" width="60" height="330" fill="url(#{p}-metal)"/>
  <rect x="-48" y="-40" width="96" height="40" rx="8" fill="url(#{p}-metal)"/>
  <rect x="-62" y="-560" width="124" height="240" rx="22" fill="url(#{p}-metal)"/>
  <rect x="-70" y="-330" width="140" height="22" rx="8" fill="#17382A"/>
  <rect x="-70" y="-575" width="140" height="26" rx="10" fill="#17382A"/>
  <path d="M-62,-430 L-190,-410 L-200,-382 L-178,-376 L-160,-398 L-62,-400 Z" fill="url(#{p}-metal)"/>
  <rect x="-210" y="-394" width="44" height="24" rx="6" fill="#17382A"/>
  <path d="M-40,-540 L-40,-350" stroke="#9CCBAA" stroke-width="8" stroke-linecap="round" opacity=".35"/>
  <g id="{p}-handle">
    <rect x="-6" y="-610" width="22" height="60" rx="6" fill="#17382A"/>
    <path d="M10,-600 L330,-700 L338,-680 L16,-580 Z" fill="url(#{p}-metal)"/>
    <rect x="300" y="-712" width="70" height="34" rx="16" fill="#17382A" transform="rotate(-17 335 -695)"/>
  </g>
  <circle cx="10" cy="-590" r="14" fill="#0E2219"/>
  <g id="{p}-stream" opacity="0">
    <path d="M-200,-372 C-206,-300 -200,-200 -196,-10 L-176,-10 C-180,-200 -180,-300 -178,-372 Z" fill="url(#{p}-water)"/>
    <g class="drip"><circle cx="-188" cy="-260" r="5" fill="#fff" opacity=".8"/><circle cx="-186" cy="-150" r="4" fill="#fff" opacity=".7"/><circle cx="-190" cy="-60" r="5" fill="#fff" opacity=".7"/></g>
    <ellipse cx="-186" cy="-4" rx="60" ry="12" fill="#9FD3F5" opacity=".8"/>
  </g>
</g></g>'''


def kid(p, cx, cy, s=1.0, mouth="o"):
    m = {"o": f'<ellipse id="{p}-mouth" cx="0" cy="44" rx="14" ry="12" fill="#5B2A1E"/>',
         "smile": f'<path id="{p}-mouth" d="M-30,36 Q0,66 30,36" fill="none" stroke="#5B2A1E" stroke-width="8" stroke-linecap="round"/>',
         "brr": f'<path id="{p}-mouth" d="M-28,44 L-14,36 L0,46 L14,36 L28,44" fill="none" stroke="#5B2A1E" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'}[mouth]
    return f'''<g transform="translate({cx},{cy}) scale({s})"><g id="{p}">
  <g id="{p}-body">
    <path d="M-150,330 C-150,190 -110,120 0,112 C110,120 150,190 150,330 Z" fill="url(#{p.split('-')[0]}-shawl)"/>
    <path d="M-120,300 C-80,220 -40,180 0,170 M120,300 C80,230 40,190 0,170" stroke="#4A401F" stroke-width="5" fill="none" opacity=".6"/>
    <path d="M-150,330 L150,330" stroke="#4A401F" stroke-width="4"/>
  </g>
  <g id="{p}-head">
    <circle cx="0" cy="0" r="112" fill="url(#{p.split('-')[0]}-skin)" stroke="#6B3E22" stroke-width="5"/>
    <path d="M-108,-26 C-104,-110 -30,-132 22,-124 C80,-118 112,-76 110,-26 C84,-60 40,-74 -10,-70 C-56,-68 -88,-52 -108,-26 Z" fill="#1E1510"/>
    <path d="M-40,-104 C-10,-114 30,-112 50,-100" stroke="#5A4535" stroke-width="5" fill="none" opacity=".6"/>
    <circle cx="-112" cy="10" r="18" fill="#B87650" stroke="#6B3E22" stroke-width="4"/>
    <circle cx="112" cy="10" r="18" fill="#B87650" stroke="#6B3E22" stroke-width="4"/>
    <g id="{p}-eyes">
      <ellipse cx="-38" cy="-4" rx="20" ry="25" fill="#fff"/><ellipse cx="38" cy="-4" rx="20" ry="25" fill="#fff"/>
      <circle cx="-34" cy="0" r="11" fill="#20140C"/><circle cx="42" cy="0" r="11" fill="#20140C"/>
      <circle cx="-30" cy="-5" r="4" fill="#fff"/><circle cx="46" cy="-5" r="4" fill="#fff"/>
    </g>
    <ellipse cx="-62" cy="30" rx="16" ry="9" fill="#E07A6A" opacity=".35"/><ellipse cx="62" cy="30" rx="16" ry="9" fill="#E07A6A" opacity=".35"/>
    {m}
  </g>
</g></g>'''


def thermo(p, x, y, val, color, label, lab_id):
    """Thermometer: bulb centre (x,y); 0..40 deg over 520 px. fill id p-fill (scaleY anim from 0)."""
    top = y - 560
    h = 520 * val / 40
    ticks = "".join(f'<path d="M{x+34},{y-40-520*v/40} l{22 if v%10==0 else 12},0" stroke="{INK}" stroke-width="4"/>' +
                    (f'<text x="{x+64}" y="{y-40-520*v/40+12}" font-size="34" font-weight="700" fill="{INK}" font-family="Baloo Da 2">{v}°</text>' if v % 10 == 0 else "")
                    for v in range(0, 41, 5))
    return f'''<g id="{p}">
  <rect x="{x-30}" y="{top}" width="60" height="560" rx="30" fill="#fff" stroke="{INK}" stroke-width="6"/>
  <rect id="{p}-fill" x="{x-15}" y="{y-40-h}" width="30" height="{h+40}" rx="15" fill="{color}"/>
  <circle cx="{x}" cy="{y}" r="56" fill="{color}" stroke="{INK}" stroke-width="6"/>
  <circle cx="{x-16}" cy="{y-16}" r="14" fill="#fff" opacity=".5"/>
  {ticks}
  <text id="{lab_id}" x="{x}" y="{y+125}" font-size="58" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Baloo Da 2">{label}</text>
</g>'''


scenes = []
def scene(id_, start, end, body, js, css="", dark=False):
    scenes.append((id_, round(start, 3), round(end - start, 3), body, js, css, dark))
R = lambda t, s: round(t - s, 3)

# ---------- s1 hook: winter morning (L1) ----------
s, e = 0.0, 3.2
snow = "".join(f'<g class="s1-sn" transform="translate({x},{y})"><path d="M0,-16 L0,16 M-14,-8 L14,8 M-14,8 L14,-8" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/></g>'
               for x, y in [(140, 320), (330, 260), (820, 300), (900, 520), (170, 640), (760, 700), (460, 330), (620, 250)])
body = f'''
<svg class="full">{grad_defs("s1")}
{snow}
{kid("s1-k", 540, 700, 1.1, "brr")}
<g id="s1-breath" opacity="0"><circle cx="540" cy="860" r="0" fill="#D9E9F3"/>
<path d="M610,760 c40,-20 80,0 100,-30 c20,-30 60,-30 80,-10" stroke="#C9DCEA" stroke-width="16" fill="none" stroke-linecap="round"/></g>
</svg>
{text("s1-a", "শীতের সকাল", 540, 360, 120)}
{text("s1-b", "ঠান্ডা!", 830, 560, 110, "r", 800, "rotate:-8deg")}
'''
js = f'''
focus(tl,'#s1-a',0.05);
tl.fromTo('#s1-k',{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:'power3.out'}},0.1);
tl.to('#s1-k-body,#s1-k-head',{{x:6,duration:0.05,yoyo:true,repeat:40,ease:'none'}},{R(1.87,s)});
tl.fromTo('.s1-sn',{{y:-60,opacity:0}},{{y:240,opacity:1,duration:2.8,stagger:0.12,ease:'none'}},0);
tl.fromTo('#s1-breath',{{opacity:0,y:20}},{{opacity:.8,y:-10,duration:0.6}},1.2);
tl.to('#s1-breath',{{opacity:0,duration:0.4}},2.0);
blink(tl,'#s1-k-eyes',0.9); blink(tl,'#s1-k-eyes',2.5);
focus(tl,'#s1-b',{R(0.72,s)});
tl.to('#s1-a',{{opacity:0,y:-30,duration:0.25}},2.75);
'''
scene("s1", s, e, body, js)

# ---------- s2 tubewell warm (L2) ----------
s, e = e, 6.4
steams = "".join(f'<path class="steam s2-st" d="M{x},540 c-24,-40 24,-80 0,-120 c-24,-40 24,-80 0,-120"/>' for x in (280, 330, 380))
body = f'''
<svg class="full">{grad_defs("s2")}
{tubewell("s2", 560, 1080, 0.8)}
<g transform="translate(140,500)">{steams}</g>
</svg>
{text("s2-a", "টিউবওয়েল", 540, 390, 100)}
{text("s2-b", "গরম!", 830, 880, 140, "r")}
'''
js = f'''
rise(tl,'#s2-tw',0.05);
focus(tl,'#s2-a',{R(T(2,1),s)});
tl.to('#s2-handle',{{rotation:18,svgOrigin:'10 -590',duration:0.22,yoyo:true,repeat:5,ease:'sine.inOut'}},{R(T(2,2),s)});
flow(tl,'#s2-stream',{R(T(2,3),s)},1.4);
steam(tl,'.s2-st',{R(T(2,4),s)},1.6);
tl.fromTo('#s2-b',{{opacity:0,scale:0.2,rotation:-18}},{{opacity:1,scale:1,rotation:-6,duration:0.35,ease:'back.out(2.5)'}},{R(T(2,5),s)});
'''
scene("s2", s, e, body, js)

# ---------- s3 summer cold (L3) ----------
s, e = e, 10.2
rays = "".join(f'<path d="M{850+100*__import__("math").cos(a/57.3):.0f},{330+100*__import__("math").sin(a/57.3):.0f} L{850+140*__import__("math").cos(a/57.3):.0f},{330+140*__import__("math").sin(a/57.3):.0f}" stroke="{WARM}" stroke-width="12" stroke-linecap="round"/>' for a in range(0, 360, 30))
drops = "".join(f'<path class="s3-dr" d="M{x},{y} c-14,22 -14,40 0,40 c14,0 14,-18 0,-40 Z" fill="{ICE}" stroke="{BLUE}" stroke-width="3"/>' for x, y in [(330, 820), (370, 900), (300, 960)])
body = f'''
<svg class="full">{grad_defs("s3")}
<g id="s3-sun"><circle cx="850" cy="330" r="76" fill="#FFC23A"/><circle cx="850" cy="330" r="54" fill="#FFD866"/>{rays}</g>
{tubewell("s3", 560, 1080, 0.8)}
{drops}
</svg>
{text("s3-a", "গরমকালে?", 400, 375, 110)}
{text("s3-b", "ঠান্ডা!", 830, 880, 124, "r")}
{text("s3-c", "সেই একই পানি", 830, 770, 52, "", 700, "opacity:.85")}
'''
js = f'''
tl.fromTo('#s3-sun',{{scale:0.4,opacity:0,transformOrigin:'850px 330px'}},{{scale:1,opacity:1,duration:0.45,ease:'back.out(1.8)'}},{R(T(3,1),s)});
tl.to('#s3-sun',{{rotation:30,svgOrigin:'850 330',duration:3,ease:'none'}},0.5);
focus(tl,'#s3-a',{R(T(3,1),s)});
tl.to('#s3-handle',{{rotation:18,svgOrigin:'10 -590',duration:0.22,yoyo:true,repeat:3,ease:'sine.inOut'}},{R(T(3,2)-0.3,s)});
flow(tl,'#s3-stream',{R(T(3,3),s)},1.6);
rise(tl,'#s3-c',{R(T(3,2),s)});
tl.fromTo('.s3-dr',{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.3,stagger:0.1,ease:'back.out(2)'}},{R(T(3,5),s)});
tl.fromTo('#s3-b',{{opacity:0,scale:0.2}},{{opacity:1,scale:1,duration:0.35,ease:'back.out(2.5)'}},{R(T(3,6),s)});
'''
scene("s3", s, e, body, js)

# ---------- s4 question (L4) dark ----------
s, e = e, 13.2
body = f'''
<svg class="full">
<g id="s4-th" transform="translate(0,40)">
<rect x="510" y="470" width="60" height="400" rx="30" fill="#111" stroke="#fff" stroke-width="6"/>
<rect id="s4-fill" x="525" y="640" width="30" height="230" rx="15" fill="{RED}"/>
<circle cx="540" cy="900" r="54" fill="{RED}" stroke="#fff" stroke-width="6"/></g>
</svg>
{text("s4-a", "পানি কি নিজে", 540, 375, 96)}
{text("s4-b", "তাপ বদলায়?", 540, 1070, 140, "r")}
{text("s4-q1", "?", 380, 620, 200, "r")}
{text("s4-q2", "?", 720, 560, 150, "r")}
'''
js = f'''
focus(tl,'#s4-a',0.1);
rise(tl,'#s4-th',0.2);
tl.to('#s4-fill',{{attr:{{y:540,height:330}},duration:0.4,yoyo:true,repeat:3,ease:'sine.inOut'}},0.6);
pop(tl,'#s4-q1',{R(T(4,4),s)}); pop(tl,'#s4-q2',{R(T(4,5),s)});
focus(tl,'#s4-b',{R(T(4,5),s)});
'''
scene("s4", s, e, body, js, dark=True)

# ---------- s5 no (L5) ----------
s, e = e, 16.4
body = f'''
<svg class="full">
<path id="s5-line" d="M150,880 C300,876 420,884 560,878 C700,872 820,884 930,880" class="lr"/>
<path id="s5-wave" d="M150,880 C250,700 350,1060 450,880 C550,700 650,1060 750,880 C820,760 880,900 930,880" class="ln" style="stroke-dasharray:14 18;opacity:.35"/>
</svg>
{text("s5-no", "না।", 540, 520, 300, "r")}
{text("s5-a", "প্রায় একই", 540, 1010, 110)}
'''
js = f'''
tl.fromTo('#s5-no',{{opacity:0,scale:2.4,rotation:-12}},{{opacity:1,scale:1,rotation:-4,duration:0.25,ease:'power4.in'}},{R(T(5,2),s)});
tl.to('#s5-no',{{scale:1.06,duration:0.1,yoyo:true,repeat:1}},{R(T(5,2)+0.25,s)});
tl.fromTo('#s5-wave',{{opacity:0,x:-60}},{{opacity:.5,x:0,duration:0.5}},0.05);
tl.fromTo('#s5-wave',{{strokeDashoffset:0}},{{strokeDashoffset:-320,duration:3.2,ease:'none'}},0);
tl.to('#s5-wave',{{x:40,duration:3,ease:'sine.inOut'}},0.55);
draw(tl,'#s5-line',{R(T(5,4),s)},0.8);
focus(tl,'#s5-a',{R(T(5,4),s)});
'''
scene("s5", s, e, body, js)

# ---------- s6 air + feeling (L6) ----------
s, e = e, 20.6
winds = "".join(f'<path class="s6-w" d="M{120},{y} C300,{y-40} 480,{y+40} 640,{y} C720,{y-20} 760,{y-80} 700,{y-90} C660,{y-96} 640,{y-60} 670,{y-46}" class="ln" fill="none" stroke="{BLUE}" stroke-width="10" stroke-linecap="round"/>' for y in (540, 620, 700))
body = f'''
<svg class="full">
{winds}
<g transform="translate(540,800)"><g id="s6-hand">
 <path d="M-120,120 L-120,-10 C-120,-40 -86,-44 -80,-14 L-80,-110 C-80,-142 -40,-142 -40,-110 L-40,-130 C-40,-162 0,-162 0,-130 L0,-118 C0,-150 40,-150 40,-118 L40,-80 C40,-110 80,-110 80,-80 L80,40 C80,100 40,120 0,120 Z" fill="#D9A17A" stroke="#6B3E22" stroke-width="6" stroke-linejoin="round"/>
 <path class="s6-sense" d="M-170,-60 q-26,30 0,60" class="ln" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>
 <path class="s6-sense" d="M130,-60 q26,30 0,60" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>
 <path class="s6-sense" d="M-200,-90 q-40,60 0,120" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round" opacity=".6"/>
 <path class="s6-sense" d="M160,-90 q40,60 0,120" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round" opacity=".6"/>
</g></g>
</svg>
{text("s6-a", "বাইরের বাতাস", 540, 375, 110, "r")}
{text("s6-b", "আমাদের অনুভূতি", 540, 990, 80, "", 700)}
'''
js = f'''
focus(tl,'#s6-a',{R(T(6,2),s)});
draw(tl,'.s6-w',{R(T(6,2),s)},0.7);
tl.to('.s6-w',{{x:40,duration:1.2,yoyo:true,repeat:1,ease:'sine.inOut'}},{R(T(6,3),s)});
tl.fromTo('#s6-hand',{{opacity:0,y:80}},{{opacity:1,y:0,duration:0.4,ease:'back.out(1.6)'}},{R(T(6,5),s)});
tl.fromTo('.s6-sense',{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.25,stagger:0.08}},{R(T(6,6),s)});
focus(tl,'#s6-b',{R(T(6,5),s)});
'''
scene("s6", s, e, body, js)

# ---------- s7 underground diagram (L7-L10) ----------
s, e = e, 35.6
GY = 680  # ground line
body = f'''
<svg class="full">{grad_defs("s7")}
<defs>
<linearGradient id="s7-soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B98A5B"/><stop offset=".45" stop-color="#8E6440"/><stop offset="1" stop-color="#5E4128"/></linearGradient>
<pattern id="s7-dots" width="38" height="38" patternUnits="userSpaceOnUse"><circle cx="8" cy="10" r="3" fill="#6B4A2E" opacity=".5"/><circle cx="26" cy="28" r="2" fill="#E2C79F" opacity=".5"/></pattern>
<linearGradient id="s7-aq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5BA8DD"/><stop offset="1" stop-color="#2F6FA8"/></linearGradient>
</defs>
<g id="s7-ground">
 <rect x="60" y="{GY}" width="900" height="460" rx="24" fill="url(#s7-soil)"/>
 <rect x="60" y="{GY}" width="900" height="460" rx="24" fill="url(#s7-dots)"/>
 <path d="M60,{GY} L960,{GY}" stroke="#4E8A3A" stroke-width="18"/>
 <path d="M100,{GY-4} l10,-24 l8,24 M180,{GY-4} l8,-20 l10,20 M700,{GY-4} l10,-26 l8,26 M860,{GY-4} l8,-20 l10,20" stroke="#4E8A3A" stroke-width="6" fill="none"/>
 <rect id="s7-aq" x="60" y="{GY+320}" width="900" height="140" fill="url(#s7-aq)" opacity=".9"/>
 <path d="M60,{GY+320} C200,{GY+310} 400,{GY+332} 560,{GY+320} C700,{GY+310} 860,{GY+330} 960,{GY+320}" stroke="#BFE3FA" stroke-width="6" fill="none"/>
</g>
<g transform="translate(200,{GY}) scale(.7)">
 <rect x="-12" y="-150" width="24" height="150" fill="url(#s7-metal)"/>
 <rect x="-34" y="-260" width="68" height="120" rx="14" fill="url(#s7-metal)"/>
 <path d="M-34,-210 L-100,-200 L-104,-186 L-34,-190 Z" fill="url(#s7-metal)"/>
 <path d="M6,-270 L170,-320 L174,-308 L12,-258 Z" fill="url(#s7-metal)"/>
</g>
<path id="s7-pipe" d="M200,{GY} L200,{GY+350}" stroke="#2D2A26" stroke-width="22" stroke-linecap="round" fill="none"/>
<path id="s7-up" d="M200,{GY+330} L200,{GY+40}" stroke="{ICE}" stroke-width="8" stroke-dasharray="16 22" fill="none"/>
<g id="s7-blanket" opacity="0">
 <path d="M60,{GY+20} C200,{GY+60} 330,{GY-10} 480,{GY+40} C640,{GY+90} 800,{GY+10} 960,{GY+50} L960,{GY+190} C800,{GY+150} 640,{GY+230} 480,{GY+180} C330,{GY+130} 200,{GY+200} 60,{GY+160} Z" fill="#B23A48" opacity=".82"/>
 <path d="M60,{GY+90} C220,{GY+130} 340,{GY+60} 480,{GY+110} C640,{GY+160} 800,{GY+80} 960,{GY+120}" stroke="#F4D35E" stroke-width="7" stroke-dasharray="20 16" fill="none"/>
</g>
<g id="s7-sun"><circle cx="860" cy="540" r="52" fill="#FFC23A"/>
 <path class="s7-ray" d="M830,590 L760,{GY+60}" class="lr" stroke="{WARM}" stroke-width="10" stroke-linecap="round" fill="none"/>
 <path class="s7-ray" d="M875,596 L870,{GY+60}" stroke="{WARM}" stroke-width="10" stroke-linecap="round" fill="none"/></g>
<g id="s7-snow">
 <path class="s7-cold" d="M540,560 L560,{GY+60}" stroke="{BLUE}" stroke-width="10" stroke-linecap="round" fill="none"/>
 <path class="s7-cold" d="M600,555 L630,{GY+60}" stroke="{BLUE}" stroke-width="10" stroke-linecap="round" fill="none"/>
 <g transform="translate(570,515)"><path d="M0,-30 L0,30 M-26,-15 L26,15 M-26,15 L26,-15" stroke="{BLUE}" stroke-width="8" stroke-linecap="round"/></g></g>
<g id="s7-stop"><path d="M680,{GY+120} l40,40 m0,-40 l-40,40" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>
<g id="s7-depth">
 <path d="M900,{GY+10} L900,{GY+310}" stroke="#fff" stroke-width="6"/>
 <path d="M880,{GY+10} L920,{GY+10} M880,{GY+310} L920,{GY+310}" stroke="#fff" stroke-width="6"/>
</g>
<g id="s7-flat">
 <rect x="380" y="{GY+190}" width="440" height="110" rx="20" fill="#FBF6EF" stroke="{INK}" stroke-width="5"/>
 <path id="s7-flatln" d="M410,{GY+265} L790,{GY+265}" stroke="{RED}" stroke-width="10" stroke-linecap="round" fill="none"/>
 <text x="410" y="{GY+232}" font-size="34" font-weight="700" fill="{INK}" font-family="Baloo Da 2">জানু</text>
 <text x="730" y="{GY+232}" font-size="34" font-weight="700" fill="{INK}" font-family="Baloo Da 2">ডিসে</text>
</g>
</svg>
{text("s7-a", "মাটির অনেক নিচ থেকে", 540, 375, 76)}
{text("s7-b", "মোটা কম্বল", 540, 375, 120, "r")}
{text("s7-c", "নিচে পৌঁছায় না", 540, 375, 100, "r")}
{text("s7-d", "কয়েক মিটার", 720, GY+120, 56, "", 800, "color:#fff")}
{text("s7-e", "সারা বছর প্রায় এক", 540, 375, 96, "r")}
'''
js = f'''
tl.fromTo('#s7-ground',{{opacity:0,y:80}},{{opacity:1,y:0,duration:0.45,ease:'power3.out'}},0.05);
focus(tl,'#s7-a',{R(T(7,3),s)});
draw(tl,'#s7-pipe',{R(T(7,3),s)},0.9);
tl.fromTo('#s7-aq',{{opacity:0}},{{opacity:.9,duration:0.4}},{R(T(7,5),s)});
tl.fromTo('#s7-up',{{opacity:0}},{{opacity:1,duration:0.2}},{R(T(7,6),s)});
tl.fromTo('#s7-up',{{strokeDashoffset:0}},{{strokeDashoffset:380,duration:2.5,ease:'none'}},{R(T(7,6),s)});
tl.to('#s7-up',{{opacity:0,duration:0.3}},{R(T(8,0)+0.4,s)});
tl.to('#s7-a',{{opacity:0,duration:0.2}},{R(T(8,0)-0.1,s)});
tl.fromTo('#s7-blanket',{{opacity:0,y:-200}},{{opacity:1,y:0,duration:0.55,ease:'bounce.out'}},{R(T(8,2),s)});
focus(tl,'#s7-b',{R(T(8,3),s)});
tl.to('#s7-b',{{opacity:0,duration:0.2}},{R(T(9,0)-0.1,s)});
tl.set('#s7-sun,#s7-snow,#s7-stop,#s7-depth,#s7-flat,#s7-c,#s7-d,#s7-e',{{opacity:0}},0);
tl.to('#s7-sun',{{opacity:1,duration:0.3}},{R(T(9,1),s)});
draw(tl,'.s7-ray',{R(T(9,1),s)},0.5);
tl.to('#s7-snow',{{opacity:1,duration:0.3}},{R(T(9,3),s)});
draw(tl,'.s7-cold',{R(T(9,3),s)},0.5);
pop(tl,'#s7-stop',{R(T(9,6),s)});
focus(tl,'#s7-c',{R(T(9,7),s)});
tl.to('#s7-sun,#s7-snow,#s7-stop,#s7-c',{{opacity:0,duration:0.3}},{R(T(10,0),s)});
tl.to('#s7-blanket',{{opacity:.35,duration:0.3}},{R(T(10,0),s)});
tl.to('#s7-depth',{{opacity:1,duration:0.3}},{R(T(10,1),s)});
pop(tl,'#s7-d',{R(T(10,2),s)});
tl.to('#s7-flat',{{opacity:1,duration:0.3}},{R(T(10,5),s)});
draw(tl,'#s7-flatln',{R(T(10,6),s)},0.8);
focus(tl,'#s7-e',{R(T(10,6),s)});
'''
scene("s7", s, e, body, js)

# ---------- s8 year graph + 25 (L11-L12) ----------
s, e = e, 42.0
# monthly mean air temp, Dhaka (approx., Wikipedia climate table rounded): Jan..Dec
air = [19, 22, 26, 29, 29, 29, 29, 29, 29, 27, 23, 20]
gx0, gx1, gy0 = 150, 860, 900
def gy(v): return gy0 - (v - 10) * 22
pts = " ".join(f"{gx0 + i*(gx1-gx0)/11:.0f},{gy(v):.0f}" for i, v in enumerate(air))
mon = ["জা", "ফে", "মা", "এ", "মে", "জু", "জু", "আ", "সে", "অ", "ন", "ডি"]
mlab = "".join(f'<text x="{gx0 + i*(gx1-gx0)/11:.0f}" y="{gy0+50}" font-size="32" font-weight="700" fill="{INK}" text-anchor="middle" font-family="Baloo Da 2">{m}</text>' for i, m in enumerate(mon))
body = f'''
<svg class="full">
<g id="s8-g"><path d="M{gx0-30},{gy0} L{gx1+30},{gy0} M{gx0-30},{gy0} L{gx0-30},{gy(36)}" stroke="{INK}" stroke-width="5"/>
{mlab}
<polyline id="s8-air" points="{pts}" fill="none" stroke="{BLUE}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
<path id="s8-avg" d="M{gx0},{gy(25.5)} L{gx1},{gy(25.5)}" stroke="{RED}" stroke-width="10" stroke-dasharray="26 16" stroke-linecap="round"/></g>
</svg>
{text("s8-la", "বাতাস", 230, gy(31), 50, "", 800, f"color:{BLUE}")}
{text("s8-lb", "গড়", 840, gy(25.5)-44, 56, "r")}
{text("s8-a", "বছরের গড় তাপমাত্রা", 540, 375, 86)}
<div class="t" style="left:540px;top:660px;transform:translate(-50%,-50%);font-size:230px" id="s8-numw"><span id="s8-num" class="r">০</span><span class="r">°</span></div>
{text("s8-c", "মোটামুটি", 540, 470, 64, "", 700)}
'''
js = f'''
focus(tl,'#s8-a',{R(T(11,1),s)});
draw(tl,'#s8-air',{R(T(11,1),s)},1.0);
pop(tl,'#s8-la',{R(T(11,2),s)});
draw(tl,'#s8-avg',{R(T(11,3),s)},0.6);
pop(tl,'#s8-lb',{R(T(11,3),s)});
tl.to('#s8-a,#s8-la,#s8-lb',{{opacity:0,duration:0.2}},{R(T(12,0)-0.1,s)});
tl.to('#s8-g',{{opacity:0.12,duration:0.3}},{R(T(12,0)-0.1,s)});
tl.set('#s8-numw,#s8-c',{{opacity:0}},0);
tl.to('#s8-c',{{opacity:1,duration:0.2}},{R(T(12,2),s)});
tl.to('#s8-numw',{{opacity:1,duration:0.2}},{R(T(12,3)-0.3,s)});
(function(){{ const o={{v:0}}; const bn='০১২৩৪৫৬৭৮৯'; tl.to(o,{{v:25,duration:0.6,ease:'power2.out',onUpdate:()=>{{ document.querySelector('#s8-num').textContent=String(Math.round(o.v)).split('').map(d=>bn[d]).join(''); }}}},{R(T(12,3)-0.3,s)}); }})();
'''
scene("s8", s, e, body, js)

# ---------- s9 winter compare (L13-L14) ----------
s, e = e, 49.2
body = f'''
<svg class="full">{grad_defs("s9")}
{thermo("s9-air", 260, 1000, 13, BLUE, "বাতাস", "s9-la")}
{thermo("s9-wat", 820, 1000, 25, WARM, "পানি", "s9-lw")}
{kid("s9-k", 540, 670, 0.8, "smile")}
<g id="s9-sn"><g transform="translate(110,375)"><path d="M0,-30 L0,30 M-26,-15 L26,15 M-26,15 L26,-15" stroke="{BLUE}" stroke-width="8" stroke-linecap="round"/></g></g>
</svg>
{text("s9-a", "১৫°-এর নিচে", 300, 375, 56, "", 800, f"color:{BLUE}")}
{text("s9-b", "২৫°", 820, 370, 84, "r")}
{text("s9-c", "হাতে লাগে গরম", 540, 515, 58, "r")}
'''
js = f'''
tl.set('#s9-k,#s9-sn',{{opacity:0}},0);
tl.to('#s9-sn',{{opacity:1,duration:0.3}},0.05);
tl.fromTo('#s9-sn',{{rotation:0,svgOrigin:'110 375'}},{{rotation:180,svgOrigin:'110 375',duration:7,ease:'none'}},0.05);
tl.to('#s9-air,#s9-la',{{opacity:1,duration:0.3}},{R(T(13,3),s)});
tl.fromTo('#s9-air-fill',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:0.8,ease:'power2.out'}},{R(T(13,3),s)});
focus(tl,'#s9-a',{R(T(13,6),s)});
tl.to('#s9-wat,#s9-lw',{{opacity:1,duration:0.3}},{R(T(14,1),s)});
tl.fromTo('#s9-wat-fill',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:0.8,ease:'power2.out'}},{R(T(14,2),s)});
pop(tl,'#s9-b',{R(T(14,2),s)});
tl.fromTo('#s9-k',{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.4,ease:'back.out(1.6)'}},{R(T(14,5),s)});
blink(tl,'#s9-k-eyes',{R(T(14,6),s)});
focus(tl,'#s9-c',{R(T(14,5),s)});
'''
scene("s9", s, e, body, js)

# ---------- s10 summer compare (L15-L16) ----------
s, e = e, 56.3
body = f'''
<svg class="full">{grad_defs("s10")}
{thermo("s10-air", 260, 1000, 36, RED, "বাতাস", "s10-la")}
{thermo("s10-wat", 820, 1000, 25, BLUE, "পানি", "s10-lw")}
{kid("s10-k", 540, 670, 0.8, "o")}
<g id="s10-sun"><circle cx="110" cy="375" r="46" fill="#FFC23A"/><circle cx="110" cy="375" r="32" fill="#FFD866"/></g>
</svg>
{text("s10-a", "৩৫°+", 270, 375, 70, "r")}
{text("s10-b", "২৫°", 820, 370, 84, "", 800, f"color:{BLUE}")}
{text("s10-c", "লাগে ঠান্ডা", 540, 515, 64, "r")}
'''
js = f'''
tl.set('#s10-k,#s10-sun',{{opacity:0}},0);
tl.fromTo('#s10-sun',{{opacity:0,scale:0.4,transformOrigin:'110px 375px'}},{{opacity:1,scale:1,duration:0.35,ease:'back.out(2)'}},0.05);
tl.to('#s10-air,#s10-la',{{opacity:1,duration:0.3}},{R(T(15,3),s)});
tl.fromTo('#s10-air-fill',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:0.9,ease:'power2.out'}},{R(T(15,3),s)});
focus(tl,'#s10-a',{R(T(15,4),s)});
tl.to('#s10-wat,#s10-lw',{{opacity:1,duration:0.3}},{R(T(16,1),s)});
tl.fromTo('#s10-wat-fill',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:0.8,ease:'power2.out'}},{R(T(16,2),s)});
pop(tl,'#s10-b',{R(T(16,2),s)});
tl.fromTo('#s10-k',{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.4,ease:'back.out(1.6)'}},{R(T(16,4),s)});
tl.to('#s10-k-body,#s10-k-head',{{x:5,duration:0.05,yoyo:true,repeat:12,ease:'none'}},{R(T(16,6),s)});
focus(tl,'#s10-c',{R(T(16,5),s)});
'''
scene("s10", s, e, body, js)

# ---------- s11 same water (L17) dark ----------
s, e = e, 59.4
body = f'''
{text("s11-a", "পানি একই", 540, 520, 150)}
{text("s11-eq", "২৫° = ২৫°", 540, 720, 90, "", 700, "opacity:.8")}
{text("s11-b", "তুলনাটা বদলেছে", 540, 960, 96, "r")}
'''
js = f'''
focus(tl,'#s11-a',{R(T(17,0),s)});
pop(tl,'#s11-eq',{R(T(17,1),s)});
focus(tl,'#s11-b',{R(T(17,3),s)});
'''
scene("s11", s, e, body, js, dark=True)

# ---------- s12 pond steam (L18-L19) ----------
s, e = e, 69.8
pst = "".join(f'<path class="steam s12-st" d="M{x},800 c-30,-50 30,-100 0,-150 c-30,-50 30,-100 0,-150" style="stroke:#BFB8AE;stroke-width:22"/>' for x in (240, 380, 520, 660, 800))
drops = "".join(f'<circle class="s12-dp" cx="{x}" cy="{y}" r="9" fill="{ICE}" stroke="{BLUE}" stroke-width="3"/>' for x, y in [(300, 520), (450, 480), (600, 510), (720, 470), (380, 430), (540, 420)])
body = f'''
<svg class="full">
<defs><linearGradient id="s12-pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FA8C9"/><stop offset="1" stop-color="#2E5E7E"/></linearGradient></defs>
<path d="M80,830 C200,780 880,780 1000,830 L1000,960 C880,1010 200,1010 80,960 Z" fill="#6B8F4E"/>
<ellipse cx="540" cy="880" rx="420" ry="80" fill="url(#s12-pw)"/>
<path d="M200,880 q40,-10 80,0 M480,900 q50,-12 100,0 M700,870 q40,-10 80,0" stroke="#BFE3FA" stroke-width="5" fill="none" opacity=".7"/>
{pst}
{drops}
</svg>
{text("s12-a", "পুকুরে ধোঁয়া?", 540, 375, 104)}
{text("s12-w", "পানি গরম", 300, 1010, 56, "", 800, f"color:{WARM}")}
{text("s12-c", "বাতাস ঠান্ডা", 750, 1010, 56, "", 800, f"color:{BLUE}")}
{text("s12-b", "বাষ্প জমে ধোঁয়া", 540, 375, 100, "r")}
'''
js = f'''
focus(tl,'#s12-a',{R(T(18,2),s)});
steam(tl,'.s12-st',0.1,{R(e,s)});
tl.set('#s12-w,#s12-c,#s12-b',{{opacity:0}},0);
pop(tl,'#s12-w',{R(T(19,0),s)});
pop(tl,'#s12-c',{R(T(19,2),s)});
tl.to('#s12-a',{{opacity:0,duration:0.2}},{R(T(19,5)-0.1,s)});
focus(tl,'#s12-b',{R(T(19,5),s)});
tl.fromTo('.s12-dp',{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.3,stagger:0.08,ease:'back.out(2)'}},{R(T(19,7),s)});
'''
scene("s12", s, e, body, js)

# ---------- s13 kolshi question (L20) ----------
s, e = e, 75.6
body = f'''
<svg class="full">
<defs><radialGradient id="s13-clay" cx=".38" cy=".35" r=".75"><stop offset="0" stop-color="#E08A52"/><stop offset=".6" stop-color="#B85C2B"/><stop offset="1" stop-color="#7A3714"/></radialGradient></defs>
<g transform="translate(540,820) scale(.85) translate(-540,-820)"><g id="s13-pot" filter="drop-shadow(0 18px 14px rgba(0,0,0,.25))">
 <ellipse cx="540" cy="1010" rx="170" ry="26" fill="#000" opacity=".12"/>
 <path d="M470,560 L610,560 L600,610 C760,650 800,800 740,900 C700,970 620,1000 540,1000 C460,1000 380,970 340,900 C280,800 320,650 480,610 Z" fill="url(#s13-clay)"/>
 <ellipse cx="540" cy="560" rx="80" ry="18" fill="#7A3714"/>
 <path d="M360,760 C440,790 640,790 720,760" stroke="#F2C9A0" stroke-width="6" fill="none" opacity=".7"/>
 <path d="M370,800 C450,830 630,830 710,800" stroke="#5E2A0E" stroke-width="5" fill="none" opacity=".5"/>
</g></g>
<g transform="translate(880,760)"><g id="s13-fr"><rect x="-60" y="-110" width="120" height="220" rx="14" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M-60,-30 L60,-30" stroke="{INK}" stroke-width="5"/><path d="M-80,-130 L80,130" stroke="{RED}" stroke-width="12" stroke-linecap="round"/></g></g>
</svg>
{text("s13-a", "কলসির পানি", 540, 375, 110)}
{text("s13-b", "ঠান্ডা কেন?", 540, 500, 110, "r")}
{text("s13-c", "কমেন্টে লেখো", 540, 1065, 80, "r")}
'''
js = f'''
tl.set('#s13-fr',{{opacity:0}},0);
pop(tl,'#s13-fr',0.08);
tl.fromTo('#s13-pot',{{opacity:0,y:80,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.45,ease:'back.out(1.6)'}},0.1);
tl.to('#s13-fr',{{rotation:6,duration:0.5,yoyo:true,repeat:5,ease:'sine.inOut'}},0.4);
tl.to('#s13-pot',{{scale:1.06,duration:0.25,yoyo:true,repeat:1,transformOrigin:'50% 100%'}},{R(T(20,5),s)});
focus(tl,'#s13-a',{R(T(20,6),s)});
focus(tl,'#s13-b',{R(T(20,8),s)});
tl.to('#s13-b',{{scale:1.08,duration:0.18,yoyo:true,repeat:1}},{R(T(20,10),s)});
pop(tl,'#s13-c',{R(T(20,11),s)});
'''
scene("s13", s, e, body, js)

# ---------- follow card (L21) dark ----------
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
<div id="f-q" class="t" style="left:540px;top:350px;transform:translate(-50%,-50%);font-size:54px;line-height:1.3;white-space:normal;width:760px;color:#E9E9E9">কলসির পানি ঠান্ডা থাকে কেন?<br/><span class="r">কমেন্টে লেখো</span></div>
<div id="f-logo" class="abs" style="left:290px;top:470px;width:500px;height:188px"><img src="assets/img/jr_logo.png" style="width:100%;height:100%"/></div>
<div id="f-ids" class="abs" style="left:0;top:700px;width:{W}px;text-align:center;font-weight:500;font-size:36px;color:#D6D6D6;line-height:1.7">
  <span class="idi">{icon("facebook")} Abdur Rahman</span><span class="idi">{icon("instagram")} @ramirez.jr77</span><br/><span class="idi">{icon("youtube")} @AR_RAMIREZ7</span>
</div>
<div id="f-btn" class="abs" style="left:330px;top:870px;width:420px;height:104px">
  <div class="abs" style="inset:0;border-radius:60px;background:#FF2D55;transform:translate(-8px,0)"></div>
  <div class="abs" style="inset:0;border-radius:60px;background:#22D3EE;transform:translate(8px,0)"></div>
  <div id="f-btnin" class="abs" style="inset:0;border-radius:60px;background:#fff;color:#000;font-weight:800;font-size:58px;display:flex;align-items:center;justify-content:center">+ ফলো করো</div>
</div>
<div id="f-save" class="t" style="left:540px;top:1040px;transform:translate(-50%,-50%);font-size:50px;font-weight:700;color:#E9E9E9">সেভ করে রাখো</div>
<svg id="f-cur" class="abs" viewBox="0 0 24 24" style="left:660px;top:920px;width:70px;height:70px"><path d="M3,2 L3,20 L8,15 L11.5,22 L14.5,20.5 L11,14 L18,14 Z" fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>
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
tl.fromTo('#f-btn',{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.4,ease:'back.out(2)'}},{R(T(21,4)-0.3,s)});
tl.fromTo('#f-cur',{{opacity:0,x:220,y:200}},{{opacity:1,x:0,y:0,duration:0.6,ease:'power2.out'}},{R(T(21,4)-0.2,s)});
tl.to('#f-cur',{{scale:0.8,duration:0.08,yoyo:true,repeat:1}},{R(T(21,5),s)});
tl.to('#f-btn',{{scale:0.92,duration:0.08,yoyo:true,repeat:1}},{R(T(21,5),s)});
tl.to('#f-btnin',{{background:'#FFD7D8',duration:0.15}},{R(T(21,5)+0.05,s)});
pop(tl,'#f-save',{R(T(21,6),s)});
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
.cgi{{max-width:860px;text-align:center;font-weight:700;font-size:100px;line-height:1.15;color:{INK};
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
tl.fromTo('#{id_}-drift',{{scale:1,y:0}},{{scale:1.06,y:-14,duration:{dur},ease:'none'}},0);
{'' if id_=='follow' else f"sceneOut(tl,'{id_}',{dur});"}
window.__timelines["{id_}"] = tl;
}})();
</script>
</template>'''
    open(os.path.join(HF, "compositions", f"{id_}.html"), "w").write(html)

hosts = "\n".join(
    f'<div id="{id_}" data-composition-id="{id_}" data-composition-src="compositions/{id_}.html" data-start="{st}" data-duration="{dur}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>'
    for (id_, st, dur, *_) in scenes)

# SFX list (used by mix.py, not by HyperFrames)
sfx = [("whoosh", round(st - 0.12, 2), 0.45) for (id_, st, *_ ) in scenes[1:]]
for t in [T(1, 2), T(2, 5), T(3, 6), T(4, 5), T(5, 2), T(8, 3), T(9, 6), T(10, 2), T(12, 3), T(13, 6), T(14, 2), T(14, 7), T(15, 4), T(16, 2), T(16, 6), T(17, 3), T(19, 5), T(20, 8), T(20, 11)]:
    sfx.append(("pop", round(t, 3), 0.5))
sfx += [("tick", round(T(21, 5), 3), 0.8), ("splash", round(T(2, 3), 3), 0.35), ("splash", round(T(3, 4), 3), 0.35)]
json.dump(sorted(sfx, key=lambda x: x[1]), open(os.path.join(BASE, "sfx.json"), "w"))

PILL = 38.9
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
#wm {{ position:absolute; left:50px; top:285px; width:100px; height:38px; z-index:20; opacity:.55; mix-blend-mode:difference;
  background:url('assets/img/jr_logo.png') center/contain no-repeat; }}
#wmc {{ position:absolute; left:{(W-130)//2}px; top:{(H-49)//2}px; width:130px; height:49px; z-index:20; opacity:.07;
  background:url('assets/img/jr_logo.png') center/contain no-repeat; }}
#pill {{ position:absolute; left:{W//2}px; top:330px; z-index:21; }}
#pilli {{ transform:translateX(-50%); display:flex; align-items:center; gap:14px; background:#000; color:#fff; border-radius:50px; padding:10px 26px 6px 18px; font-size:38px; font-weight:700; white-space:nowrap; box-shadow:0 8px 20px rgba(0,0,0,.25) }}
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
tl.to('#wm', {{ opacity:0, duration:0.2 }}, {scenes[-1][1]});
tl.fromTo('#bg', {{ backgroundPosition:'0px 0px' }}, {{ backgroundPosition:'0px 180px', duration:{TOTAL}, ease:'none' }}, 0);
tl.fromTo('#progbar', {{ scaleX:0, transformOrigin:'0% 50%' }}, {{ scaleX:1, duration:{TOTAL}, ease:'none' }}, 0);
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
open(os.path.join(HF, "index.html"), "w").write(index)
print("scenes", [(a, b, c) for a, b, c, *_ in scenes]); print("caption groups", len(cg)); print("sfx", len(sfx))
