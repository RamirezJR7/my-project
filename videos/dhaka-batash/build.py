#!/usr/bin/env python3
"""HyperFrames project for dhaka-batash (9:16, preset 2 · Rong, authored at 1080x1920).
Timing: words.json (pause-based alignment of the user's voice, align.py).
Corner-logo intro/idents are overlaid at the end (finish.sh); the still watermark hides during them."""
import json, os, re, math
from itertools import groupby

BASE = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(BASE, "hf")
W, H = 1080, 1920
D = json.load(open(os.path.join(BASE, "words.json")))
TOTAL = round(D["total"], 3)
TEAL, CARD, INK, OR, YEL = "#0F8F86", "#FFFFFF", "#16302D", "#FF6A2B", "#FFD166"
DEEP, GREY, SKY = "#0B6F68", "#9AA7A6", "#BFE6E2"
BLUE, RED, SKIN = "#4AA3DF", "#E8453C", "#C98B62"

words = D["words"]
LW = {l: list(g) for l, g in groupby(words, key=lambda w: w["line"])}
def T(line, i=0): return LW[line - 1][i]["start"]
def B(line): return round(T(line, 0) - 0.15, 3)

sub_lines = [l.strip() for l in open(os.path.join(BASE, "subtitle_script.txt"), encoding="utf-8") if l.strip()]
assert sum(len(l.split()) for l in sub_lines) == len(words)

FONT = "".join(
    f"@font-face{{font-family:'Baloo Da 2';font-weight:{w};src:url('assets/fonts/baloo-da-2-{s}-{w}-normal.woff2') format('woff2');"
    + ("unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC" if s == "bengali" else "") + "}"
    for s in ("bengali", "latin") for w in (500, 700, 800))

COMMON_CSS = f"""
#root{{position:absolute;inset:0;font-family:'Baloo Da 2',sans-serif;color:#fff;overflow:hidden}}
.wrap{{position:absolute;inset:0}}
.abs{{position:absolute}}
.t{{position:absolute;white-space:nowrap;line-height:1.1;font-weight:800;text-align:center;color:#fff;text-shadow:0 6px 0 rgba(0,0,0,.18)}}
.o{{color:{OR}}}
.ink{{color:{INK};text-shadow:none}}
.pill{{background:{CARD};color:{INK};border-radius:999px;padding:8px 34px 2px;box-shadow:0 10px 0 rgba(0,0,0,.22);text-shadow:none}}
.pillo{{background:{OR};color:#fff;border-radius:999px;padding:8px 34px 2px;box-shadow:0 10px 0 rgba(0,0,0,.22);text-shadow:none}}
svg.full{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:visible}}
"""

JS = r"""
function pop(tl, sel, at){ tl.fromTo(sel,{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.32,ease:'back.out(2.2)'},at); }
function focus(tl, sel, at){ tl.fromTo(sel,{opacity:0,filter:'blur(14px)',scale:1.18},{opacity:1,filter:'blur(0px)',scale:1,duration:0.3,ease:'power3.out'},at); }
function rise(tl, sel, at){ tl.fromTo(sel,{opacity:0,y:50},{opacity:1,y:0,duration:0.36,ease:'back.out(1.6)'},at); }
function out(tl, sel, at){ tl.to(sel,{opacity:0,duration:0.2},at); }
function sceneIn(tl, id){ tl.fromTo('#'+id+'-wrap',{opacity:0,scale:1.06,filter:'blur(10px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:0.28,ease:'power3.out'},0); }
function sceneOut(tl, id, dur){ tl.to('#'+id+'-wrap',{opacity:0,scale:0.96,filter:'blur(8px)',duration:0.2,ease:'power2.in'},dur-0.22); }
function blink(tl, sel, at){ tl.to(sel,{scaleY:0.1,duration:0.06,transformOrigin:'50% 50%'},at).to(sel,{scaleY:1,duration:0.08},at+0.08); }
function drift(tl, sel, at, dur, dx, dy){ document.querySelectorAll(sel).forEach((p,i)=>{ const k=(i%5)-2, j=(i%3)-1; tl.fromTo(p,{x:0,y:0},{x:dx+k*14,y:dy+j*18,duration:dur,ease:'sine.inOut'},at); }); }
function puffs(tl, sel, at, dur){ document.querySelectorAll(sel).forEach((p,i)=>{ let t=at+i*0.4; while(t<at+dur){ tl.fromTo(p,{opacity:0,y:0,scale:0.5},{opacity:0.9,y:-90,scale:1,duration:0.7,ease:'sine.out'},t); tl.to(p,{opacity:0,y:-220,scale:1.6,duration:0.9,ease:'sine.in'},t+0.7); t+=1.6; } }); }
"""


def text(id_, s, x, y, size, cls="", weight=800, extra=""):
    return (f'<div class="t" style="left:{x}px;top:{y}px;font-size:{size}px;font-weight:{weight};'
            f'transform:translate(-50%,-50%);{extra}"><div id="{id_}" class="{cls}">{s}</div></div>')

def card(id_, x, y, w, h, inner="", r=36):
    return (f'<div id="{id_}" class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{CARD};'
            f'border-radius:{r}px;box-shadow:0 16px 0 rgba(0,0,0,.22)">{inner}</div>')

def badge(id_, n, x=540, y=400):
    return (f'<div class="abs" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%)"><div id="{id_}" style="width:150px;height:150px;border-radius:50%;'
            f'background:{OR};color:#fff;font-weight:800;font-size:110px;line-height:170px;text-align:center;box-shadow:0 12px 0 rgba(0,0,0,.22)">{n}</div></div>')

def defs(p):
    return f'''<defs>
<radialGradient id="{p}-skin" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#DDA47C"/><stop offset="1" stop-color="#A86B43"/></radialGradient>
<linearGradient id="{p}-shirt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B6FB6"/><stop offset="1" stop-color="#284F86"/></linearGradient>
<linearGradient id="{p}-haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9B4A8" stop-opacity=".15"/><stop offset=".5" stop-color="#A9A396" stop-opacity=".85"/><stop offset="1" stop-color="#8F8A80" stop-opacity=".95"/></linearGradient>
<linearGradient id="{p}-brick" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8643C"/><stop offset="1" stop-color="#93431F"/></linearGradient>
<radialGradient id="{p}-fire" cx=".5" cy=".8" r=".7"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#FF8A2B"/><stop offset="1" stop-color="#E8453C" stop-opacity="0"/></radialGradient>
<linearGradient id="{p}-metal" x1="0" x2="1"><stop offset="0" stop-color="#6E7B7A"/><stop offset=".5" stop-color="#B8C4C3"/><stop offset="1" stop-color="#5D6968"/></linearGradient>
<filter id="{p}-sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="12" stdDeviation="0" flood-color="#000" flood-opacity=".2"/></filter>
<filter id="{p}-blur"><feGaussianBlur stdDeviation="10"/></filter>
</defs>'''

def skyline(p, y=1040, col="#0B4F4A", win="#FFD166", scale=1.0):
    """Dhaka-like skyline of plain blocks (no real landmarks). (x from 70 to 1010) base at y."""
    blds = [(70, 150, 260), (160, 110, 360), (280, 130, 300), (420, 90, 420), (520, 150, 330), (680, 120, 390), (810, 100, 280), (900, 110, 340)]
    out = []
    for i, (x, w, h) in enumerate(blds):
        h = h * scale
        out.append(f'<rect x="{x}" y="{y-h:.0f}" width="{w}" height="{h:.0f}" fill="{col}"/>')
        for r in range(int(h // 60) - 1):
            for c in range(int(w // 40)):
                if (i + r + c) % 3: out.append(f'<rect x="{x+14+c*40}" y="{y-h+24+r*60:.0f}" width="18" height="24" fill="{win}" opacity=".55"/>')
    out.append(f'<rect x="40" y="{y}" width="1000" height="16" rx="8" fill="{col}"/>')
    return f'<g id="{p}-city">{"".join(out)}</g>'

def dots(cls, n, x0, x1, y0, y1, seed=1, r=(5, 11), col="#5E5A54", op=.75):
    import random
    rnd = random.Random(seed)
    return "".join(f'<circle class="{cls}" cx="{rnd.uniform(x0,x1):.0f}" cy="{rnd.uniform(y0,y1):.0f}" r="{rnd.uniform(*r):.1f}" fill="{col}" opacity="{op}"/>' for _ in range(n))

def smoke(cls, x, y, s=1.0, col="#4A4744"):
    return (f'<g class="{cls}" transform="translate({x},{y}) scale({s})"><circle cx="0" cy="0" r="38" fill="{col}"/><circle cx="34" cy="-16" r="30" fill="{col}"/>'
            f'<circle cx="-30" cy="-12" r="26" fill="{col}"/><circle cx="8" cy="-36" r="28" fill="{col}"/></g>')

def man(p, cx, cy, s=1.0):
    """Rickshaw-puller (modern: blue shirt, red-white gamchha), short black hair, moustache. #p-mask hidden by default."""
    return f'''<g transform="translate({cx},{cy}) scale({s})"><g id="{p}">
  <g id="{p}-body">
    <path d="M-170,360 C-170,200 -120,130 0,122 C120,130 170,200 170,360 Z" fill="url(#{p.split('-')[0]}-shirt)"/>
    <path d="M-60,128 L0,210 L60,128" fill="none" stroke="#1F3F6E" stroke-width="8" stroke-linejoin="round"/>
    <path d="M-140,150 C-80,200 -40,240 -20,360 L30,360 C10,240 -40,180 -96,128 Z" fill="#D94A3F"/>
    <path d="M-120,170 L-60,320 M-96,150 L-36,330" stroke="#fff" stroke-width="7" opacity=".85"/>
  </g>
  <g id="{p}-head">
    <circle cx="0" cy="0" r="112" fill="url(#{p.split('-')[0]}-skin)" stroke="#6B3E22" stroke-width="5"/>
    <path d="M-110,-20 C-112,-100 -40,-130 10,-126 C70,-122 114,-86 110,-20 C96,-56 70,-70 40,-72 C10,-60 -40,-66 -70,-56 C-90,-48 -104,-36 -110,-20 Z" fill="#17110D"/>
    <circle cx="-112" cy="10" r="18" fill="#B87650" stroke="#6B3E22" stroke-width="4"/><circle cx="112" cy="10" r="18" fill="#B87650" stroke="#6B3E22" stroke-width="4"/>
    <g id="{p}-eyes">
      <ellipse cx="-38" cy="-6" rx="19" ry="23" fill="#fff"/><ellipse cx="38" cy="-6" rx="19" ry="23" fill="#fff"/>
      <circle cx="-34" cy="-2" r="10" fill="#20140C"/><circle cx="42" cy="-2" r="10" fill="#20140C"/>
      <circle cx="-30" cy="-6" r="3.5" fill="#fff"/><circle cx="46" cy="-6" r="3.5" fill="#fff"/>
    </g>
    <path d="M-58,-40 L-18,-36 M18,-36 L58,-40" stroke="#17110D" stroke-width="8" stroke-linecap="round"/>
    <path d="M-40,34 C-20,22 20,22 40,34 C24,40 -24,40 -40,34 Z" fill="#17110D"/>
    <ellipse id="{p}-mouth" cx="0" cy="56" rx="16" ry="10" fill="#5B2A1E"/>
    <g id="{p}-mask" opacity="0">
      <path d="M-86,10 C-60,0 60,0 86,10 L80,76 C50,104 -50,104 -80,76 Z" fill="#F2F4F5" stroke="#9FB0B5" stroke-width="5"/>
      <path d="M-70,36 L70,36 M-66,60 L66,60" stroke="#C9D3D6" stroke-width="4"/>
      <path d="M-86,14 L-112,0 M86,14 L112,0" stroke="#E6EAEB" stroke-width="6"/>
    </g>
  </g>
</g></g>'''

scenes = []
def scene(id_, start, end, body, js, css=""):
    scenes.append((id_, round(start, 3), round(end - start, 3), body, js, css))
R = lambda t, s: round(t - s, 3)

# ---------- s1 grey sky (L1) ----------
s, e = 0.0, B(2)
body = f'''
<svg class="full">{defs("s1")}
<g id="s1-sun"><circle cx="760" cy="560" r="90" fill="#FFE7A3"/><circle cx="760" cy="560" r="66" fill="#FFF3C8"/></g>
{skyline("s1")}
<rect id="s1-haze" x="0" y="300" width="1080" height="760" fill="url(#s1-haze)" opacity="0"/>
</svg>
{text("s1-a", "শীতের ঢাকা", 540, 390, 120)}
{text("s1-b", "ধূসর!", 540, 600, 170, "o")}
'''
js = f'''
focus(tl,'#s1-a',0.05);
tl.fromTo('#s1-city',{{y:80,opacity:0}},{{y:0,opacity:1,duration:0.5,ease:'power3.out'}},0.1);
tl.to('#s1-haze',{{opacity:1,duration:1.6,ease:'sine.inOut'}},{R(T(1,2),s)});
tl.to('#s1-sun',{{opacity:.25,scale:.85,transformOrigin:'760px 560px',duration:1.6}},{R(T(1,2),s)});
tl.set('#s1-b',{{opacity:0}},0);
tl.fromTo('#s1-b',{{opacity:0,scale:2.2,rotation:-10}},{{opacity:1,scale:1,rotation:-4,duration:0.28,ease:'power4.in'}},{R(T(1,4),s)});
'''
scene("s1", s, e, body, js)

# ---------- s2 not just fog (L2) ----------
s, e = e, B(3)
dust = "".join(f'<circle class="s2-d" cx="{x}" cy="{y}" r="{r}" fill="#A07850" opacity=".85"/>' for x, y, r in
               [(180, 820, 12), (260, 900, 8), (340, 760, 10), (220, 980, 9), (420, 940, 7), (300, 1010, 11), (150, 930, 7)])
smk = "".join(smoke("s2-s", x, y, s_) for x, y, s_ in [(760, 860, 1.0), (880, 960, .8), (680, 980, .7), (850, 770, .6)])
body = f'''
<svg class="full">{defs("s2")}{dust}{smk}</svg>
{card("s2-card", 150, 480, 500, 210, f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:104px;font-weight:800;color:{INK}">কুয়াশা?</div>')}
<div class="abs" style="left:790px;top:600px;transform:translate(-50%,-50%) rotate(-10deg)"><div id="s2-no" style="border:10px solid {OR};color:{OR};font-size:92px;font-weight:800;border-radius:20px;padding:6px 26px 0;background:rgba(255,255,255,.92)">শুধু না!</div></div>
{text("s2-a", "ধুলা", 280, 990, 92, "pill")}
{text("s2-b", "ধোঁয়া", 780, 990, 92, "pillo")}
'''
js = f'''
rise(tl,'#s2-card',0.05);
tl.set('#s2-no,#s2-a,#s2-b,.s2-d,.s2-s',{{opacity:0}},0);
tl.fromTo('#s2-no',{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.22,ease:'power4.in'}},{R(T(2,3),s)});
tl.to('#s2-card',{{x:-8,duration:0.05,yoyo:true,repeat:3}},{R(T(2,3)+0.22,s)});
tl.to('.s2-d',{{opacity:.85,duration:0.3,stagger:0.05}},{R(T(2,8)-0.2,s)});
drift(tl,'.s2-d',{R(T(2,8)-0.2,s)},3,40,-30);
pop(tl,'#s2-a',{R(T(2,8),s)});
tl.to('.s2-s',{{opacity:.9,duration:0.3,stagger:0.06}},{R(T(2,10)-0.2,s)});
drift(tl,'.s2-s',{R(T(2,10)-0.2,s)},2.5,-20,-50);
pop(tl,'#s2-b',{R(T(2,10),s)});
'''
scene("s2", s, e, body, js)

# ---------- s3 podium 3rd (L3) ----------
s, e = e, B(4)
def pin(id_, x, y, col, lab):
    return (f'<g id="{id_}" transform="translate({x},{y})"><path d="M0,0 C-50,-60 -56,-90 -56,-112 A56,56 0 1 1 56,-112 C56,-90 50,-60 0,0 Z" fill="{col}" stroke="#fff" stroke-width="6"/>'
            f'<text x="0" y="-92" font-size="56" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">{lab}</text></g>')
body = f'''
<svg class="full">{defs("s3")}
<g transform="translate(0,-130)"><g id="s3-pod" filter="url(#s3-sh)">
 <rect x="200" y="800" width="220" height="260" rx="14" fill="{CARD}"/><text x="310" y="980" font-size="120" font-weight="800" fill="{GREY}" text-anchor="middle" font-family="Baloo Da 2">২</text>
 <rect x="430" y="700" width="220" height="360" rx="14" fill="{CARD}"/><text x="540" y="900" font-size="130" font-weight="800" fill="{GREY}" text-anchor="middle" font-family="Baloo Da 2">১</text>
 <rect x="660" y="880" width="220" height="180" rx="14" fill="{OR}"/><text x="770" y="1010" font-size="120" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">৩</text>
</g>
{pin("s3-p1", 310, 780, GREY, "?")}{pin("s3-p2", 540, 680, GREY, "?")}{pin("s3-p3", 770, 860, OR, "")}</g>
</svg>
{text("s3-a", "বড় শহরগুলোর মধ্যে", 540, 380, 84)}
{text("s3-dh", "ঢাকা", 770, 590, 60, "pillo")}
{text("s3-b", "৩য় সবচেয়ে দূষিত", 540, 400, 96, "o")}
{text("s3-src", "২০২৫ · IQAir রিপোর্ট", 540, 975, 44, "", 700, "opacity:.85")}
'''
js = f'''
focus(tl,'#s3-a',{R(T(3,2),s)});
tl.fromTo('#s3-pod',{{y:300,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:'back.out(1.4)'}},0.1);
tl.set('#s3-p1,#s3-p2,#s3-p3,#s3-dh,#s3-b,#s3-src',{{opacity:0}},0);
tl.fromTo('#s3-p1,#s3-p2',{{opacity:0,y:-200}},{{opacity:1,y:0,duration:0.4,stagger:0.12,ease:'bounce.out'}},{R(T(3,3),s)});
tl.fromTo('#s3-p3',{{opacity:0,y:-300}},{{opacity:1,y:0,duration:0.5,ease:'bounce.out'}},{R(T(3,5),s)});
pop(tl,'#s3-dh',{R(T(3,5)+0.3,s)});
tl.to('#s3-a',{{opacity:0,duration:0.2}},{R(T(3,9)-0.2,s)});
focus(tl,'#s3-b',{R(T(3,9),s)});
tl.to('#s3-src',{{opacity:.85,duration:0.3}},{R(T(3,9),s)});
'''
scene("s3", s, e, body, js)

# ---------- s4 months chart (L4) ----------
s, e = e, B(5)
rel = [250, 215, 170, 130, 95, 70, 60, 60, 70, 110, 180, 230]   # shape only: winter highest, monsoon lowest (no numbers shown)
mon = ["জা", "ফে", "মা", "এ", "মে", "জু", "জু", "আ", "সে", "অ", "ন", "ডি"]
bx0, bw, gap, by = 120, 56, 14, 940
bars = "".join(f'<rect class="s4-bar{" s4-w" if i in (0,1,10,11) else ""}" x="{bx0+i*(bw+gap)}" y="{by-rel[i]*1.7:.0f}" width="{bw}" height="{rel[i]*1.7:.0f}" rx="10" fill="{CARD}"/>' for i in range(12))
labs = "".join(f'<text x="{bx0+i*(bw+gap)+bw/2:.0f}" y="{by+50}" font-size="34" font-weight="700" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">{m}</text>' for i, m in enumerate(mon))
body = f'''
<svg class="full">{bars}{labs}<path d="M100,{by} L{bx0+12*(bw+gap)},{by}" stroke="#fff" stroke-width="5"/></svg>
{text("s4-a", "বছরের সবচেয়ে খারাপ সময়?", 540, 380, 80)}
{text("s4-b", "শীত", 400, 400, 150, "o")}
{text("s4-c", "কেন?", 720, 400, 96, "pill")}
'''
js = f'''
focus(tl,'#s4-a',{R(T(4,1),s)});
tl.fromTo('.s4-bar',{{scaleY:0,transformOrigin:'50% 100%'}},{{scaleY:1,duration:0.5,stagger:0.05,ease:'back.out(1.4)'}},{R(T(4,1),s)});
tl.set('#s4-b,#s4-c',{{opacity:0}},0);
tl.to('#s4-a',{{opacity:0,duration:0.2}},{R(T(4,6)-0.2,s)});
tl.to('.s4-w',{{fill:'{OR}',duration:0.25,stagger:0.05}},{R(T(4,6),s)});
focus(tl,'#s4-b',{R(T(4,6),s)});
pop(tl,'#s4-c',{R(T(4,8),s)});
'''
scene("s4", s, e, body, js)

# ---------- s5 PM2.5 magnifier (L5) ----------
s, e = e, B(6)
body = f'''
<svg class="full">
<g id="s5-mag">
 <path d="M680,880 L830,1010" stroke="{INK}" stroke-width="56" stroke-linecap="round"/>
 <circle cx="540" cy="740" r="200" fill="#E9F7F5" stroke="{INK}" stroke-width="26"/>
 <clipPath id="s5-clip"><circle cx="540" cy="740" r="188"/></clipPath>
 <g clip-path="url(#s5-clip)">{dots("s5-dt", 70, 300, 780, 480, 960, 5, (4, 10), "#6B655D", .85)}</g>
 <path d="M430,620 C460,580 500,570 540,570" stroke="#fff" stroke-width="16" stroke-linecap="round" fill="none" opacity=".8"/>
</g>
</svg>
{text("s5-a", "চোখে দেখা যায় না", 540, 380, 90)}
{text("s5-b", "PM2.5", 540, 480, 110, "pillo")}
'''
js = f'''
focus(tl,'#s5-a',{R(T(5,2),s)});
tl.fromTo('#s5-mag',{{opacity:0,scale:0.6,transformOrigin:'540px 740px'}},{{opacity:1,scale:1,duration:0.45,ease:'back.out(1.6)'}},0.1);
tl.fromTo('.s5-dt',{{opacity:0,scale:0}},{{opacity:.85,scale:1,duration:0.2,stagger:0.015}},{R(T(5,3),s)});
drift(tl,'.s5-dt',{R(T(5,3),s)},3,20,-20);
tl.set('#s5-b',{{opacity:0}},0);
pop(tl,'#s5-b',{R(T(5,6),s)});
'''
scene("s5", s, e, body, js)

# ---------- s6 hair vs particle (L6) ----------
s, e = e, B(7)
body = f'''
<svg class="full">
<g id="s6-hair"><circle cx="400" cy="790" r="210" fill="#5A3A22"/><circle cx="400" cy="790" r="210" fill="none" stroke="#3A2414" stroke-width="10"/>
<path d="M290,680 C340,640 420,630 470,650" stroke="#8A6040" stroke-width="18" stroke-linecap="round" fill="none"/></g>
<g id="s6-pm"><circle cx="800" cy="740" r="9" fill="{OR}"/><circle cx="800" cy="740" r="30" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="8 8"/></g>
</svg>
{text("s6-l1", "চুল", 400, 790, 80, "")}
{text("s6-l2", "PM2.5", 800, 820, 52, "", 800)}
{text("s6-a", "এত ছোট!", 540, 380, 110)}
<div class="t o" style="left:540px;top:400px;transform:translate(-50%,-50%);font-size:110px" id="s6-cw"><span id="s6-n">০</span> গুণ সরু</div>
'''
js = f'''
focus(tl,'#s6-a',{R(T(6,1),s)});
tl.set('#s6-hair,#s6-l1,#s6-cw',{{opacity:0}},0);
tl.fromTo('#s6-pm',{{opacity:0,scale:0,transformOrigin:'800px 740px'}},{{opacity:1,scale:1,duration:0.3,ease:'back.out(3)'}},{R(T(6,2),s)});
pop(tl,'#s6-l2',{R(T(6,2),s)});
tl.fromTo('#s6-hair',{{opacity:0,scale:0.2,transformOrigin:'400px 790px'}},{{opacity:1,scale:1,duration:0.45,ease:'back.out(1.5)'}},{R(T(6,3),s)});
pop(tl,'#s6-l1',{R(T(6,3)+0.2,s)});
tl.to('#s6-a',{{opacity:0,duration:0.2}},{R(T(6,5)-0.25,s)});
tl.to('#s6-cw',{{opacity:1,duration:0.2}},{R(T(6,5),s)});
(function(){{ const o={{v:0}}; const bn='০১২৩৪৫৬৭৮৯'; tl.to(o,{{v:30,duration:0.7,ease:'power2.out',onUpdate:()=>{{ document.querySelector('#s6-n').textContent=String(Math.round(o.v)).split('').map(d=>bn[d]).join(''); }}}},{R(T(6,5),s)}); }})();
'''
scene("s6", s, e, body, js)

# ---------- s7 lungs (L7) ----------
s, e = e, B(8)
lp = [(540, 470), (540, 560), (540, 620), (470, 680), (610, 680), (420, 760), (660, 760), (390, 860), (690, 860), (440, 930), (640, 930)]
body = f'''
<svg class="full">
<g transform="translate(540,720) scale(.8) translate(-540,-740)"><g id="s7-lungs">
 <path d="M520,440 L520,640 L560,640 L560,440 Z" fill="#F2D7D2" stroke="{INK}" stroke-width="8"/>
 <path d="M500,660 C440,600 330,640 300,760 C270,880 300,1010 400,1020 C470,1026 500,980 505,900 Z" fill="#F4A6A0" stroke="{INK}" stroke-width="8"/>
 <path d="M580,660 C640,600 750,640 780,760 C810,880 780,1010 680,1020 C610,1026 580,980 575,900 Z" fill="#F4A6A0" stroke="{INK}" stroke-width="8"/>
 <path d="M520,640 C480,700 430,760 400,860 M560,640 C600,700 650,760 680,860 M455,740 L380,780 M625,740 L700,780" stroke="#C25B55" stroke-width="10" fill="none" stroke-linecap="round"/>
</g>
{"".join(f'<circle class="s7-p" cx="{x}" cy="{y}" r="10" fill="#4E4A45"/>' for x, y in lp)}</g>
</svg>
{text("s7-a", "নিঃশ্বাসের সাথে", 540, 395, 80)}
{text("s7-b", "ফুসফুসের গভীরে", 540, 1010, 90, "pillo")}
'''
js = f'''
focus(tl,'#s7-a',0.08);
tl.fromTo('#s7-lungs',{{opacity:0,scale:0.8,transformOrigin:'540px 740px'}},{{opacity:1,scale:1,duration:0.4,ease:'back.out(1.6)'}},0.1);
tl.to('#s7-lungs',{{scale:1.04,transformOrigin:'540px 740px',duration:0.9,yoyo:true,repeat:3,ease:'sine.inOut'}},0.6);
tl.fromTo('.s7-p',{{opacity:0,y:-160}},{{opacity:1,y:0,duration:0.6,stagger:0.12,ease:'power2.in'}},{R(T(7,2),s)});
tl.set('#s7-b',{{opacity:0}},0);
pop(tl,'#s7-b',{R(T(7,3),s)});
'''
scene("s7", s, e, body, js)

# ---------- s8 cause 1 brick kiln (L8-L9) ----------
s, e = e, B(10)
rain = "".join(f'<path class="s8-r" d="M{x},{y} l-14,40" stroke="#BFE6FF" stroke-width="7" stroke-linecap="round"/>' for x, y in
               [(200, 470), (320, 520), (440, 480), (560, 530), (680, 470), (800, 520), (260, 620), (380, 660), (620, 640), (740, 600), (500, 600)])
puf = "".join(smoke("s8-sm", 540 + dx, 440, sc, "#3F3C39") for dx, sc in [(0, 1.0), (30, .8), (-20, .9)])
body = f'''
<svg class="full">{defs("s8")}
<g id="s8-kiln" filter="url(#s8-sh)">
 <path d="M180,1040 L250,820 L830,820 L900,1040 Z" fill="url(#s8-brick)"/>
 {"".join(f'<path d="M{200+i*20},{1040-j*44} L{880-i*20},{1040-j*44}" stroke="#7A3416" stroke-width="4" opacity=".5"/>' for j in range(1,5) for i in [j])}
 <rect x="500" y="470" width="80" height="360" fill="url(#s8-brick)"/>
 <rect x="490" y="460" width="100" height="26" rx="6" fill="#7A3416"/>
 <g id="s8-fire" opacity="0">{"".join(f'<ellipse cx="{x}" cy="1010" rx="60" ry="50" fill="url(#s8-fire)"/>' for x in (330, 540, 750))}</g>
</g>
{rain}{puf}
</svg>
{badge("s8-n", "১", 235, 410)}
{text("s8-a", "ইটভাটা", 600, 380, 120)}
{text("s8-b", "বর্ষায় বন্ধ", 540, 940, 80, "pill")}
{text("s8-c", "শীতে আগুন", 540, 940, 86, "pillo")}
'''
js = f'''
pop(tl,'#s8-n',0.05);
focus(tl,'#s8-a',{R(T(8,2),s)});
tl.fromTo('#s8-kiln',{{y:200,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:'back.out(1.3)'}},{R(T(8,2),s)});
tl.set('.s8-r,#s8-b,#s8-c,.s8-sm',{{opacity:0}},0);
tl.to('.s8-r',{{opacity:1,duration:0.2}},{R(T(9,0),s)});
tl.fromTo('.s8-r',{{y:-40}},{{y:220,duration:0.6,repeat:4,ease:'none'}},{R(T(9,0),s)});
pop(tl,'#s8-b',{R(T(9,2),s)});
tl.to('.s8-r,#s8-b',{{opacity:0,duration:0.25}},{R(T(9,4)-0.1,s)});
tl.to('#s8-fire',{{opacity:1,duration:0.3}},{R(T(9,6),s)});
tl.to('#s8-fire',{{scaleY:1.15,transformOrigin:'50% 100%',duration:0.15,yoyo:true,repeat:14}},{R(T(9,6)+0.3,s)});
puffs(tl,'.s8-sm',{R(T(9,6),s)},{R(e,s)-T(9,6)+s});
pop(tl,'#s8-c',{R(T(9,7),s)});
'''
scene("s8", s, e, body, js)

# ---------- s9 more than half (L10) ----------
s, e = e, B(11)
frac = 0.58  # DoE/NILU estimate quoted as "more than half"; the % itself is not shown
C = 2 * math.pi * 170
body = f'''
<svg class="full">
<circle cx="540" cy="770" r="170" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="110"/>
<circle id="s9-arc" cx="540" cy="770" r="170" fill="none" stroke="{OR}" stroke-width="110" stroke-dasharray="{C*frac:.1f} {C:.1f}" transform="rotate(-90 540 770)"/>
<g transform="translate(540,770) scale(.36) translate(-540,-760)">
 <path d="M380,860 L410,760 L670,760 L700,860 Z" fill="#fff"/><rect x="520" y="600" width="40" height="170" fill="#fff"/></g>
</svg>
{text("s9-tag", "সরকারি গবেষণা", 540, 360, 64, "pill")}
{text("s9-a", "ঢাকার দূষণের", 540, 480, 80)}
{text("s9-b", "অর্ধেকের বেশি", 540, 480, 100, "o")}
'''
js = f'''
pop(tl,'#s9-tag',0.05);
focus(tl,'#s9-a',{R(T(10,3),s)});
tl.to('#s9-a',{{opacity:0,duration:0.2}},{R(T(10,5)-0.2,s)});
tl.fromTo('#s9-arc',{{strokeDasharray:'0 {C:.1f}'}},{{strokeDasharray:'{C*frac:.1f} {C:.1f}',duration:0.9,ease:'power2.out'}},{R(T(10,5),s)});
tl.set('#s9-b',{{opacity:0}},0);
focus(tl,'#s9-b',{R(T(10,5),s)});
'''
scene("s9", s, e, body, js)

# ---------- s10 cause 2: dust, construction, old vehicles (L11) ----------
s, e = e, B(12)
def row(id_, y, icon, lab):
    return (f'<div id="{id_}" class="abs" style="left:150px;top:{y}px;width:780px;height:150px;background:{CARD};border-radius:36px;box-shadow:0 14px 0 rgba(0,0,0,.22)">'
            f'<svg style="position:absolute;left:30px;top:8px;width:188px;height:134px" viewBox="0 0 220 160">{icon}</svg>'
            f'<div style="position:absolute;left:250px;top:0;height:150px;display:flex;align-items:center;font-size:70px;font-weight:800;color:{INK}">{lab}</div></div>')
ic_dust = ('<path d="M10,130 L210,130" stroke="#555" stroke-width="16"/><path d="M30,130 L60,130 M100,130 L130,130 M170,130 L200,130" stroke="#fff" stroke-width="5"/>'
           '<circle cx="70" cy="90" r="26" fill="#C9A47A"/><circle cx="110" cy="76" r="34" fill="#BC9468"/><circle cx="152" cy="94" r="24" fill="#C9A47A"/>')
ic_crane = ('<path d="M60,150 L60,20 L200,20" stroke="#F2A900" stroke-width="12" fill="none"/><path d="M60,20 L20,20" stroke="#F2A900" stroke-width="12"/>'
            '<path d="M170,20 L170,80" stroke="#333" stroke-width="4"/><rect x="152" y="80" width="36" height="26" fill="#C8643C"/><rect x="30" y="140" width="70" height="16" fill="#777"/>'
            '<circle cx="120" cy="130" r="20" fill="#C9A47A" opacity=".8"/>')
ic_bus = ('<rect x="40" y="40" width="160" height="80" rx="14" fill="#2E8B57"/><rect x="54" y="54" width="34" height="28" fill="#CFEFF7"/><rect x="98" y="54" width="34" height="28" fill="#CFEFF7"/>'
          '<rect x="142" y="54" width="34" height="28" fill="#CFEFF7"/><circle cx="80" cy="124" r="16" fill="#222"/><circle cx="168" cy="124" r="16" fill="#222"/>'
          '<circle cx="24" cy="110" r="16" fill="#2B2826"/><circle cx="10" cy="94" r="12" fill="#2B2826"/><circle cx="26" cy="84" r="9" fill="#2B2826"/>')
body = f'''
{badge("s10-n", "২", 235, 410)}
{text("s10-a", "আরও কারণ", 600, 380, 100)}
{row("s10-r1", 490, ic_dust, "রাস্তার ধুলা")}
{row("s10-r2", 670, ic_crane, "নির্মাণকাজ")}
{row("s10-r3", 850, ic_bus, "পুরোনো গাড়ি")}
'''
js = f'''
pop(tl,'#s10-n',0.05); focus(tl,'#s10-a',0.1);
tl.set('#s10-r1,#s10-r2,#s10-r3',{{opacity:0}},0);
rise(tl,'#s10-r1',{R(T(11,2),s)}); rise(tl,'#s10-r2',{R(T(11,4),s)}); rise(tl,'#s10-r3',{R(T(11,6),s)});
tl.to('#s10-r3',{{x:10,duration:0.06,yoyo:true,repeat:5}},{R(T(11,8),s)});
'''
scene("s10", s, e, body, js)

# ---------- s11 cause 3: no rain (L12-L13) ----------
s, e = e, B(14)
cloud = '<g transform="translate({x},{y}) scale({k})"><circle cx="0" cy="0" r="70" fill="#fff"/><circle cx="70" cy="10" r="56" fill="#fff"/><circle cx="-70" cy="14" r="52" fill="#fff"/><rect x="-120" y="10" width="240" height="56" rx="28" fill="#fff"/></g>'
lr = "".join(f'<path class="s11-r" d="M{x},{y} l-10,34" stroke="#BFE6FF" stroke-width="7" stroke-linecap="round"/>' for x, y in [(170, 640), (230, 700), (290, 650), (350, 710), (200, 780), (320, 800)])
ld = dots("s11-ld", 12, 140, 400, 640, 860, 3, (6, 10), "#5E5A54", .85)
rd = dots("s11-rd", 22, 680, 940, 600, 900, 4, (6, 10), "#5E5A54", .85)
body = f'''
<svg class="full">
<g id="s11-big">{cloud.format(x=540, y=680, k=1.6)}<path d="M420,860 L660,860" stroke="{OR}" stroke-width="0"/>
 <g id="s11-x"><path d="M440,800 L640,1000 M640,800 L440,1000" stroke="{OR}" stroke-width="26" stroke-linecap="round"/></g></g>
<g id="s11-split" opacity="0">
 <rect x="110" y="500" width="320" height="440" rx="36" fill="{DEEP}"/><rect x="650" y="500" width="320" height="440" rx="36" fill="#C9A47A" opacity=".55"/>
 {cloud.format(x=270, y=590, k=.75)}{lr}{ld}{rd}
 <path d="M460,780 L620,780" stroke="#fff" stroke-width="10" stroke-dasharray="18 14"/>
</g>
</svg>
{badge("s11-n", "৩", 235, 410)}
{text("s11-a", "বৃষ্টি নেই", 600, 380, 110)}
{text("s11-l1", "বর্ষা: ধুয়ে যায়", 270, 1000, 54, "pill")}
{text("s11-l2", "শীত: ভাসতে থাকে", 790, 1000, 54, "pillo")}
'''
js = f'''
pop(tl,'#s11-n',0.05);
focus(tl,'#s11-a',{R(T(12,2),s)});
tl.fromTo('#s11-big',{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.4,ease:'back.out(1.6)'}},0.1);
tl.set('#s11-x,#s11-l1,#s11-l2',{{opacity:0}},0);
pop(tl,'#s11-x',{R(T(12,3),s)});
tl.to('#s11-big',{{opacity:0,duration:0.25}},{R(T(13,0)-0.1,s)});
tl.to('#s11-split',{{opacity:1,duration:0.3}},{R(T(13,0),s)});
tl.fromTo('.s11-r',{{y:-30}},{{y:260,duration:0.7,repeat:3,ease:'none'}},{R(T(13,1),s)});
tl.to('.s11-ld',{{y:260,opacity:0,duration:1.4,stagger:0.05,ease:'power2.in'}},{R(T(13,3),s)});
pop(tl,'#s11-l1',{R(T(13,3),s)});
drift(tl,'.s11-rd',{R(T(13,6),s)},3,10,-24);
pop(tl,'#s11-l2',{R(T(13,10),s)});
'''
scene("s11", s, e, body, js)

# ---------- s12 comment question (L14) ----------
s, e = e, B(15)
body = f'''
{text("s12-a", "তোমার এলাকায় আজ সকালে?", 540, 380, 76)}
{card("s12-c", 130, 520, 820, 330, f"""<div style="position:absolute;left:40px;top:40px;width:96px;height:96px;border-radius:50%;background:{OR}"></div>
<div style="position:absolute;left:160px;top:44px;font-size:44px;font-weight:700;color:{GREY}">তোমার কমেন্ট</div>
<div style="position:absolute;left:160px;top:110px;width:600px;font-size:60px;font-weight:700;color:{INK};white-space:nowrap;overflow:hidden"><span id="s12-ty"></span><span id="s12-cur" style="color:{OR}">|</span></div>
<div style="position:absolute;right:40px;bottom:36px;padding:10px 40px 4px;border-radius:999px;background:{TEAL};color:#fff;font-size:48px;font-weight:800">পাঠাও</div>""")}
{text("s12-b", "কমেন্টে লেখো", 540, 1010, 100, "o")}
'''
TYPE = "আকাশ একদম ধূসর..."
js = f'''
focus(tl,'#s12-a',0.05);
rise(tl,'#s12-c',0.15);
tl.to('#s12-cur',{{opacity:0,duration:0.01,yoyo:true,repeat:{int((e-s)/0.4)},repeatDelay:0.4}},0.3);
(function(){{ const t="{TYPE}"; const o={{v:0}}; tl.to(o,{{v:t.length,duration:1.4,ease:'none',onUpdate:()=>{{ document.querySelector('#s12-ty').textContent=Array.from(t).slice(0,Math.round(o.v)).join(''); }}}},{R(T(14,4),s)}); }})();
tl.set('#s12-b',{{opacity:0}},0);
pop(tl,'#s12-b',{R(T(14,8),s)});
'''
scene("s12", s, e, body, js)

# ---------- s13 invisible lid (L15) ----------
s, e = e, B(16)
body = f'''
<svg class="full">{defs("s13")}
{skyline("s13", 1000, "#0B4F4A", YEL, .8)}
{dots("s13-d", 40, 100, 980, 640, 950, 8, (6, 10), "#5E5A54", .7)}
<g id="s13-lid"><path d="M60,620 L1020,620" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-dasharray="30 18"/>
 <rect x="60" y="560" width="960" height="60" rx="20" fill="#fff" opacity=".22"/>
 <path d="M500,560 C500,520 580,520 580,560" stroke="#fff" stroke-width="14" fill="none"/></g>
</svg>
{text("s13-a", "সবচেয়ে বড় রহস্য", 540, 380, 96)}
{text("s13-b", "অদৃশ্য ঢাকনা", 540, 500, 100, "o")}
'''
js = f'''
focus(tl,'#s13-a',{R(T(15,1),s)});
tl.fromTo('#s13-city',{{y:80,opacity:0}},{{y:0,opacity:1,duration:0.4}},0.1);
tl.fromTo('.s13-d',{{opacity:0}},{{opacity:.7,duration:0.4,stagger:0.02}},0.3);
drift(tl,'.s13-d',0.3,3.5,0,-30);
tl.set('#s13-b',{{opacity:0}},0);
tl.fromTo('#s13-lid',{{opacity:0,y:-300}},{{opacity:1,y:0,duration:0.5,ease:'bounce.out'}},{R(T(15,6),s)});
focus(tl,'#s13-b',{R(T(15,7),s)});
'''
scene("s13", s, e, body, js)

# ---------- s14 inversion layers (L16-L18) ----------
s, e = e, B(19)
ups = "".join(f'<path class="s14-up" d="M{x},990 L{x},560 M{x-26},600 L{x},560 L{x+26},600" stroke="{OR}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x in (250, 540, 830))
cold = "".join(f'<path class="s14-cd" d="M{x},990 L{x},830 M{x-24},866 L{x},830 L{x+24},866" stroke="{BLUE}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x in (250, 540, 830))
body = f'''
<svg class="full">{defs("s14")}
<g transform="translate(0,-70)"><rect id="s14-cold" x="60" y="770" width="960" height="270" rx="28" fill="{BLUE}" opacity="0"/>
<rect id="s14-warm" x="60" y="600" width="960" height="150" rx="28" fill="{OR}" opacity="0"/>
{skyline("s14", 1040, "#0B4F4A", YEL, .55)}
{ups}{cold}
{dots("s14-d", 26, 120, 960, 820, 1000, 11, (6, 10), "#3F3C39", .8)}</g>
</svg>
{text("s14-a", "সাধারণ দিনে: গরম বাতাস উপরে", 540, 380, 64)}
{text("s14-b", "শীতের রাতে", 540, 380, 100)}
{text("s14-w", "উপরে গরম স্তর", 540, 605, 66, "", 800)}
{text("s14-c", "নিচে ঠান্ডা", 820, 760, 60, "pill")}
{text("s14-h", "ঠান্ডা = ভারী", 540, 400, 100, "o")}
'''
js = f'''
focus(tl,'#s14-a',{R(T(16,0),s)});
tl.fromTo('#s14-city',{{opacity:0}},{{opacity:1,duration:0.3}},0.05);
tl.set('.s14-cd,#s14-b,#s14-w,#s14-c,#s14-h',{{opacity:0}},0);
tl.fromTo('.s14-up',{{opacity:0,y:120}},{{opacity:1,y:0,duration:0.6,stagger:0.12,ease:'power2.out'}},{R(T(16,3),s)});
tl.to('.s14-d',{{y:-560,opacity:0,duration:1.6,stagger:0.03,ease:'power1.in'}},{R(T(16,8),s)});
tl.to('.s14-up,#s14-a',{{opacity:0,duration:0.25}},{R(T(17,0)-0.1,s)});
tl.set('.s14-d',{{y:0}},{R(T(17,0)-0.1,s)});
tl.to('.s14-d',{{opacity:.8,duration:0.3}},{R(T(17,0),s)});
focus(tl,'#s14-b',{R(T(17,1),s)});
tl.to('#s14-cold',{{opacity:.45,duration:0.4}},{R(T(17,3),s)});
pop(tl,'#s14-c',{R(T(17,6),s)});
tl.to('#s14-warm',{{opacity:.9,duration:0.4}},{R(T(17,10),s)});
pop(tl,'#s14-w',{R(T(17,10),s)});
tl.to('#s14-b',{{opacity:0,duration:0.2}},{R(T(18,0)-0.2,s)});
focus(tl,'#s14-h',{R(T(18,2),s)});
tl.to('.s14-cd',{{opacity:1,duration:0.1}},{R(T(18,3),s)});
tl.fromTo('.s14-cd',{{y:60}},{{y:-30,duration:0.45,yoyo:true,repeat:3,ease:'power2.out'}},{R(T(18,3),s)});
tl.to('#s14-warm',{{y:-8,duration:0.12,yoyo:true,repeat:7}},{R(T(18,4),s)});
drift(tl,'.s14-d',{R(T(18,4),s)},2,0,-60);
'''
scene("s14", s, e, body, js)

# ---------- s15 pot and lid (L19) ----------
s, e = e, B(20)
stm = "".join(f'<path class="s15-st" d="M{x},640 c-20,-30 20,-60 0,-90" stroke="#E9EEEE" stroke-width="18" fill="none" stroke-linecap="round"/>' for x in (450, 540, 630))
body = f'''
<svg class="full">{defs("s15")}
<g id="s15-pot" filter="url(#s15-sh)">
 <path d="M300,660 L780,660 L760,960 C740,1010 340,1010 320,960 Z" fill="url(#s15-metal)"/>
 <rect x="280" y="640" width="520" height="40" rx="20" fill="#7E8B8A"/>
 <path d="M300,720 L250,720 M780,720 L830,720" stroke="#5D6968" stroke-width="22" stroke-linecap="round"/>
 <g transform="translate(0,0)">{"".join(f'<path d="M{x},1050 c-20,-30 20,-40 0,-70" stroke="{OR}" stroke-width="18" fill="none" stroke-linecap="round"/>' for x in (420, 540, 660))}</g>
</g>
{stm}
<g id="s15-lid"><path d="M270,640 C330,540 750,540 810,640 Z" fill="url(#s15-metal)" stroke="#4E5958" stroke-width="6"/><rect x="510" y="520" width="60" height="40" rx="14" fill="#4E5958"/></g>
</svg>
{text("s15-a", "হাঁড়ির ঢাকনার নিচে", 540, 380, 90)}
{text("s15-b", "ভাপ আটকে থাকে", 540, 830, 76, "pillo")}
'''
js = f'''
focus(tl,'#s15-a',{R(T(19,3),s)});
tl.fromTo('#s15-pot',{{opacity:0,y:80}},{{opacity:1,y:0,duration:0.4,ease:'back.out(1.6)'}},0.08);
tl.fromTo('#s15-lid',{{opacity:0,y:-200}},{{opacity:1,y:0,duration:0.4,ease:'bounce.out'}},0.3);
tl.fromTo('.s15-st',{{opacity:0,y:30}},{{opacity:.95,y:0,duration:0.5,stagger:0.12}},0.6);
tl.to('#s15-lid',{{y:-12,duration:0.1,yoyo:true,repeat:11}},{max(0.8,R(T(19,1),s))});
tl.set('#s15-b',{{opacity:0}},0);
pop(tl,'#s15-b',{R(T(19,7),s)});
'''
scene("s15", s, e, body, js)

# ---------- s16 name card (L20) ----------
s, e = e, B(21)
body = f'''
{text("s16-a", "বিজ্ঞানীরা নাম দিয়েছেন", 540, 380, 80)}
{card("s16-c", 120, 500, 840, 470, f"""<svg style="position:absolute;left:60px;top:40px;width:720px;height:150px" viewBox="0 0 720 150">
<rect x="0" y="0" width="720" height="60" rx="18" fill="{OR}"/><rect x="0" y="80" width="720" height="70" rx="18" fill="{BLUE}" opacity=".6"/>
<path d="M200,140 L200,96 M184,110 L200,96 L216,110 M520,140 L520,96 M504,110 L520,96 L536,110" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/></svg>
<div id="s16-t1" style="position:absolute;left:0;top:215px;width:840px;text-align:center;font-size:84px;font-weight:800;color:{INK}">টেম্পারেচার</div>
<div id="s16-t2" style="position:absolute;left:0;top:325px;width:840px;text-align:center;font-size:96px;font-weight:800;color:{OR}">ইনভারশন</div>""")}
'''
js = f'''
focus(tl,'#s16-a',0.05);
rise(tl,'#s16-c',0.15);
tl.set('#s16-t1,#s16-t2',{{opacity:0}},0);
focus(tl,'#s16-t1',{R(T(20,4),s)}); focus(tl,'#s16-t2',{R(T(20,5),s)});
tl.to('#s16-c',{{scale:1.04,duration:0.15,yoyo:true,repeat:1}},{R(T(20,5)+0.3,s)});
'''
scene("s16", s, e, body, js)

# ---------- s17 slow wind, night & dawn (L21) ----------
s, e = e, B(22)
moon = f'<g transform="translate(330,760)"><circle r="150" fill="{DEEP}"/><path d="M30,-80 A80,80 0 1 0 30,80 A60,60 0 1 1 30,-80 Z" fill="#FFF3C8"/></g>'
sunr = f'<g transform="translate(750,760)"><circle r="150" fill="{DEEP}"/><clipPath id="s17-cl"><rect x="-150" y="-150" width="300" height="170"/></clipPath><circle cy="20" r="70" fill="#FFB04A" clip-path="url(#s17-cl)"/><path d="M-120,20 L120,20" stroke="#fff" stroke-width="8"/></g>'
body = f'''
<svg class="full">
<path id="s17-wind" d="M140,520 C300,490 460,560 620,520 C720,495 760,460 720,440" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="22 20"/>
<g id="s17-m">{moon}</g><g id="s17-s">{sunr}</g>
{dots("s17-d", 30, 160, 920, 640, 900, 21, (6, 9), "#3F3C39", .75)}
</svg>
{text("s17-a", "বাতাস ধীর", 540, 380, 100)}
{text("s17-l1", "রাত", 330, 960, 70, "pill")}
{text("s17-l2", "ভোর", 750, 960, 70, "pill")}
{text("s17-b", "দূষণ সবচেয়ে বেশি", 540, 380, 96, "o")}
'''
js = f'''
focus(tl,'#s17-a',0.05);
tl.fromTo('#s17-wind',{{opacity:0,strokeDashoffset:0}},{{opacity:1,strokeDashoffset:-120,duration:3,ease:'none'}},0.1);
tl.set('#s17-m,#s17-s,#s17-l1,#s17-l2,#s17-b,.s17-d',{{opacity:0}},0);
pop(tl,'#s17-m',{R(T(21,3),s)}); pop(tl,'#s17-l1',{R(T(21,3),s)});
pop(tl,'#s17-s',{R(T(21,5),s)}); pop(tl,'#s17-l2',{R(T(21,5),s)});
tl.to('.s17-d',{{opacity:.75,duration:0.3,stagger:0.02}},{R(T(21,6),s)});
tl.to('#s17-a',{{opacity:0,duration:0.2}},{R(T(21,7)-0.2,s)});
focus(tl,'#s17-b',{R(T(21,7),s)});
'''
scene("s17", s, e, body, js)

# ---------- s18 north wind brings far smoke (L22) ----------
s, e = e, B(23)
farkiln = "".join(f'<g transform="translate({x},560) scale(.35)"><path d="M-160,120 L-120,0 L120,0 L160,120 Z" fill="#C8643C"/><rect x="-22" y="-200" width="44" height="210" fill="#C8643C"/></g>' for x in (200, 360))
fs = "".join(smoke("s18-sm", x, y, .6, "#3F3C39") for x, y in [(200, 480), (360, 480), (280, 470)])
body = f'''
<svg class="full">{defs("s18")}
<g id="s18-comp" transform="translate(880,420)"><circle r="56" fill="#fff"/><path d="M0,-40 L16,10 L0,0 L-16,10 Z" fill="{OR}"/><text y="36" font-size="30" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Baloo Da 2">উ</text></g>
{farkiln}{fs}
<path id="s18-wd" d="M220,620 C380,700 520,760 700,820" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="26 22"/>
<path id="s18-hd" d="M670,790 L720,826 L664,846" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(300,180) scale(.7)">{skyline("s18", 1220, "#0B4F4A", YEL, .9)}</g>
</svg>
{text("s18-a", "উত্তরের বাতাস", 460, 380, 96)}
{text("s18-b", "দূরের ধোঁয়া → ঢাকায়", 470, 490, 64, "pillo")}
'''
js = f'''
focus(tl,'#s18-a',{R(T(22,1),s)});
pop(tl,'#s18-comp',0.1);
tl.fromTo('#s18-city',{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.4}},0.1);
puffs(tl,'.s18-sm',0.3,{R(e,s)});
tl.fromTo('#s18-wd',{{opacity:0,strokeDashoffset:0}},{{opacity:1,strokeDashoffset:-192,duration:2.6,ease:'none'}},{R(T(22,1),s)});
tl.fromTo('#s18-hd',{{opacity:0}},{{opacity:1,duration:0.2}},{R(T(22,1),s)});
tl.set('#s18-b',{{opacity:0}},0);
pop(tl,'#s18-b',{R(T(22,4),s)});
'''
scene("s18", s, e, body, js)

# ---------- s19 what to do (L23) ----------
s, e = e, B(24)
body = f'''
{text("s19-a", "তাহলে", 540, 520, 110)}
{text("s19-b", "কী করবে?", 540, 700, 170, "o")}
'''
js = f'''
focus(tl,'#s19-a',0.02);
tl.set('#s19-b',{{opacity:0}},0);
tl.fromTo('#s19-b',{{opacity:0,scale:2,rotation:-6}},{{opacity:1,scale:1,rotation:0,duration:0.26,ease:'power4.in'}},{R(T(23,1),s)});
'''
scene("s19", s, e, body, js)

# ---------- s20 AQI on phone (L24) ----------
s, e = e, B(25)
segs = [("#3CB371", 0, 50), ("#F5D33B", 50, 100), ("#FF9A3C", 100, 150), ("#E8453C", 150, 200), ("#8E44AD", 200, 300)]
def arc(a0, a1, r=170, cx=0, cy=0):
    p0 = (cx + r * math.cos(math.radians(180 + a0)), cy + r * math.sin(math.radians(180 + a0)))
    p1 = (cx + r * math.cos(math.radians(180 + a1)), cy + r * math.sin(math.radians(180 + a1)))
    return f"M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}"
gauge = "".join(f'<path d="{arc(v0/300*180, v1/300*180)}" stroke="{c}" stroke-width="54" fill="none"/>' for c, v0, v1 in segs)
body = f'''
<div id="s20-ph" class="abs" style="left:310px;top:470px;width:460px;height:560px;border-radius:56px;background:#1B1F22;box-shadow:0 18px 0 rgba(0,0,0,.25)">
 <div class="abs" style="left:18px;top:18px;right:18px;bottom:18px;border-radius:42px;background:#F4F7F7;overflow:hidden">
  <div class="abs" style="left:0;right:0;top:26px;text-align:center;font-size:52px;font-weight:800;color:{INK}">AQI · ঢাকা</div>
  <svg class="abs" style="left:32px;top:120px;width:380px;height:240px" viewBox="-190 -200 380 240">{gauge}
   <g id="s20-needle"><path d="M0,0 L-150,0" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle r="20" fill="{INK}"/></g></svg>
  <div id="s20-val" class="abs" style="left:0;right:0;top:350px;text-align:center;font-size:120px;font-weight:800;color:#E8453C">১৫০+</div>
 </div>
</div>
{text("s20-a", "ফোনে AQI দেখো", 540, 380, 96)}
{text("s20-b", "সবার জন্য অস্বাস্থ্যকর", 540, 380, 72, "pillo")}
'''
js = f'''
focus(tl,'#s20-a',0.05);
rise(tl,'#s20-ph',0.12);
tl.set('#s20-needle',{{rotation:0,svgOrigin:'0 0'}},0);
tl.set('#s20-val,#s20-b',{{opacity:0}},0);
tl.to('#s20-needle',{{rotation:105,svgOrigin:'0 0',duration:1.0,ease:'power2.inOut'}},{R(T(24,3)-0.3,s)});
pop(tl,'#s20-val',{R(T(24,3),s)});
tl.to('#s20-needle',{{rotation:100,svgOrigin:'0 0',duration:0.2,yoyo:true,repeat:5}},{R(T(24,3)+0.8,s)});
tl.to('#s20-a',{{opacity:0,duration:0.2}},{R(T(24,8)-0.2,s)});
pop(tl,'#s20-b',{R(T(24,8),s)});
'''
scene("s20", s, e, body, js)

# ---------- s21 mask (L25) ----------
s, e = e, B(26)
body = f'''
<svg class="full">{defs("s21")}
{man("s21-m", 540, 700, 1.15)}
</svg>
{text("s21-a", "ভালো মাস্ক পরো", 540, 380, 96)}
{text("s21-b", "N95", 820, 620, 96, "pillo")}
'''
js = f'''
focus(tl,'#s21-a',{R(T(25,2),s)});
tl.fromTo('#s21-m',{{opacity:0,y:80}},{{opacity:1,y:0,duration:0.4,ease:'back.out(1.6)'}},0.05);
tl.to('#s21-m-head',{{y:6,duration:0.08,yoyo:true,repeat:7}},0.5);
blink(tl,'#s21-m-eyes',1.0); blink(tl,'#s21-m-eyes',{R(T(25,6),s)});
tl.fromTo('#s21-m-mask',{{opacity:0,y:120}},{{opacity:1,y:0,duration:0.4,ease:'back.out(1.6)'}},{R(T(25,3),s)});
tl.set('#s21-b',{{opacity:0}},0);
tl.fromTo('#s21-b',{{opacity:0,scale:0.3,rotation:-12}},{{opacity:1,scale:1,rotation:-6,duration:0.32,ease:'back.out(2.2)'}},{R(T(25,5),s)});
'''
scene("s21", s, e, body, js)

# ---------- s22 doctor (L26) ----------
s, e = e, B(27)
steth = (f'<svg style="position:absolute;left:250px;top:40px;width:300px;height:300px" viewBox="0 0 300 300">'
         f'<path d="M70,30 L70,120 C70,190 210,190 210,120 L210,30" stroke="{INK}" stroke-width="16" fill="none" stroke-linecap="round"/>'
         f'<path d="M140,176 L140,230 C140,270 230,270 230,220 L230,190" stroke="{INK}" stroke-width="16" fill="none" stroke-linecap="round"/>'
         f'<circle cx="230" cy="176" r="34" fill="{OR}" stroke="{INK}" stroke-width="10"/><circle cx="70" cy="30" r="14" fill="{INK}"/><circle cx="210" cy="30" r="14" fill="{INK}"/></svg>')
body = f'''
{text("s22-a", "কাশি বা শ্বাসকষ্ট না কমলে", 540, 380, 74)}
{card("s22-c", 240, 520, 600, 520, steth + f'<div id="s22-t" style="position:absolute;left:0;right:0;top:370px;text-align:center;font-size:104px;font-weight:800;color:{OR}">ডাক্তার</div>')}
'''
js = f'''
focus(tl,'#s22-a',0.05);
rise(tl,'#s22-c',0.15);
tl.set('#s22-t',{{opacity:0}},0);
pop(tl,'#s22-t',{R(T(26,5),s)});
'''
scene("s22", s, e, body, js)

# ---------- follow card (L27) ----------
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
share = ('<svg viewBox="0 0 24 24" style="width:60px;height:60px;vertical-align:-14px"><circle cx="18" cy="5" r="3" fill="#fff"/><circle cx="6" cy="12" r="3" fill="#fff"/><circle cx="18" cy="19" r="3" fill="#fff"/>'
         '<path d="M8.6,10.7 L15.4,6.3 M8.6,13.3 L15.4,17.7" stroke="#fff" stroke-width="2"/></svg>')
save = '<svg viewBox="0 0 24 24" style="width:56px;height:56px;vertical-align:-12px"><path d="M6,3 L18,3 L18,21 L12,16 L6,21 Z" fill="#fff"/></svg>'
body = f'''
<div class="abs" style="inset:0;background:#0A2E2B"></div>
<div id="f-q" class="t" style="left:540px;top:345px;transform:translate(-50%,-50%);font-size:48px;line-height:1.3;color:#E9E9E9">তোমার এলাকার আকাশ আজ কেমন?<br/><span class="o">কমেন্টে লেখো</span></div>
<div id="f-logo" class="abs" style="left:290px;top:490px;width:500px;height:188px"><img src="assets/img/jr_logo.png" style="width:100%;height:100%"/></div>
<div id="f-ids" class="abs" style="left:0;top:700px;width:{W}px;text-align:center;font-weight:500;font-size:36px;color:#D6D6D6;line-height:1.7">
  <span class="idi">{icon("facebook")} Abdur Rahman</span><span class="idi">{icon("instagram")} @ramirez.jr77</span><br/><span class="idi">{icon("youtube")} @AR_RAMIREZ7</span>
</div>
<div id="f-btn" class="abs" style="left:330px;top:870px;width:420px;height:104px">
  <div class="abs" style="inset:0;border-radius:60px;background:#FF2D55;transform:translate(-8px,0)"></div>
  <div class="abs" style="inset:0;border-radius:60px;background:#22D3EE;transform:translate(8px,0)"></div>
  <div id="f-btnin" class="abs" style="inset:0;border-radius:60px;background:#fff;color:#000;font-weight:800;font-size:58px;display:flex;align-items:center;justify-content:center">+ ফলো করো</div>
</div>
<div id="f-sh" class="t" style="left:340px;top:1060px;transform:translate(-50%,-50%);font-size:56px;font-weight:800;color:#fff">{share} পাঠাও</div>
<div id="f-sv" class="t" style="left:740px;top:1060px;transform:translate(-50%,-50%);font-size:56px;font-weight:800;color:#fff">{save} সেভ</div>
<svg id="f-cur" class="abs" viewBox="0 0 24 24" style="left:660px;top:920px;width:70px;height:70px"><path d="M3,2 L3,20 L8,15 L11.5,22 L14.5,20.5 L11,14 L18,14 Z" fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>
'''
css = ".ico{width:38px;height:38px;vertical-align:-8px;margin-right:8px}.idi{display:inline-block;margin:0 18px}"
CL = 2.9
js = f'''
tl.fromTo('#f-q',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3}},0.15);
tl.set('#f-logo',{{opacity:0}},0);
tl.set('#f-logo',{{opacity:1,x:-18,clipPath:'inset(0 0 60% 0)'}},0.5);
tl.set('#f-logo',{{x:14,clipPath:'inset(40% 0 0 0)'}},0.58);
tl.set('#f-logo',{{x:-8,clipPath:'inset(20% 0 30% 0)'}},0.66);
tl.set('#f-logo',{{x:6,clipPath:'inset(0 0 0 0)'}},0.74);
tl.set('#f-logo',{{x:0}},0.86);
tl.fromTo('#f-ids .idi',{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.3,stagger:0.15,ease:'back.out(2)'}},1.0);
tl.fromTo('#f-btn',{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.4,ease:'back.out(2)'}},1.6);
tl.fromTo('#f-cur',{{opacity:0,x:220,y:200}},{{opacity:1,x:0,y:0,duration:0.7,ease:'power2.out'}},2.0);
tl.to('#f-cur',{{scale:0.8,duration:0.08,yoyo:true,repeat:1}},{CL});
tl.to('#f-btn',{{scale:0.92,duration:0.08,yoyo:true,repeat:1}},{CL});
tl.to('#f-btnin',{{background:'#2A2A2A',color:'#fff',duration:0.15}},{CL+0.05});
tl.set('#f-btnin',{{textContent:'ফলো করা হয়েছে'}},{CL+0.1});
tl.set('#f-btnin',{{fontSize:'44px'}},{CL+0.1});
tl.to('#f-cur',{{opacity:0,duration:0.3}},{CL+0.6});
tl.to('#f-logo',{{scale:1.03,duration:1,yoyo:true,repeat:5,ease:'sine.inOut'}},1.2);
tl.set('#f-sh,#f-sv',{{opacity:0}},0);
pop(tl,'#f-sh',{R(T(27,8),s)});
pop(tl,'#f-sv',{R(T(27,10),s)});
'''
scene("follow", s, e, body, js, css)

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
FOLLOW_AT = scenes[-1][1]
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
        cap_js.append(f"tl.set('#cw{gi}_{wi}',{{color:'{YEL}'}},{w['start']});")
        nxt = g[wi + 1][1]["start"] if wi + 1 < len(g) else en - 0.01
        cap_js.append(f"tl.set('#cw{gi}_{wi}',{{color:'#FFFFFF'}},{round(nxt,3)});")

captions = f'''<template>
<style>{FONT}
#root{{position:absolute;inset:0;font-family:'Baloo Da 2',sans-serif}}
.cg{{position:absolute;left:0;width:{W}px;bottom:600px;display:flex;justify-content:center}}
.cgi{{max-width:880px;text-align:center;font-weight:700;font-size:104px;line-height:1.15;color:#fff;
  background:rgba(22,48,45,.92);border-radius:28px;padding:6px 34px 0;box-shadow:0 10px 0 rgba(0,0,0,.25)}}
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

for (id_, st, dur, body, js, css) in scenes:
    html = f'''<template>
<style>{FONT}{COMMON_CSS}{css}</style>
<div id="root" data-composition-id="{id_}" data-width="{W}" data-height="{H}">
<div id="{id_}-wrap" class="wrap"><div id="{id_}-drift" class="wrap">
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

# corner-logo animation windows (overlaid by finish.sh); the still watermark hides during them
WM_WIN = [(0.0, 2.8)] + [(round(TOTAL * f, 2), 2.6) for f in (0.25, 0.5, 0.75)]
json.dump(WM_WIN, open(os.path.join(BASE, "wm_windows.json"), "w"))
wm_js = "\n".join(f"tl.set('#wm',{{opacity:0}},{a}); tl.set('#wm',{{opacity:.55}},{round(a+d,3)});" for a, d in WM_WIN)

# SFX list (mix.py)
sfx = [("whoosh", round(st - 0.12, 2), 0.45) for (id_, st, *_) in scenes[1:]]
for t in [T(1, 4), T(2, 3), T(2, 8), T(2, 10), T(3, 5), T(3, 9), T(4, 6), T(4, 8), T(5, 6), T(6, 2), T(6, 5), T(7, 3), T(8, 2), T(9, 2), T(9, 7),
          T(10, 5), T(11, 2), T(11, 4), T(11, 6), T(12, 3), T(13, 3), T(13, 10), T(14, 8), T(15, 7), T(17, 6), T(17, 10), T(18, 2), T(19, 7),
          T(20, 5), T(21, 3), T(21, 5), T(22, 4), T(23, 1), T(24, 3), T(24, 8), T(25, 3), T(25, 5), T(26, 5), T(27, 8), T(27, 10)]:
    sfx.append(("pop", round(t, 3), 0.5))
sfx += [("tick", round(FOLLOW_AT + CL, 3), 0.8), ("splash", round(T(9, 0), 3), 0.3), ("splash", round(T(13, 1), 3), 0.3)]
json.dump(sorted(sfx, key=lambda x: x[1]), open(os.path.join(BASE, "sfx.json"), "w"))

PILL = round(B(14) + 0.3, 2)  # ~51 %, in the comment-card scene (free band y 880-930)
WMH = round(108 * 314 / 837, 1)
import random
_r = random.Random(5)
SPECKS = "".join(f'<circle class="spk" cx="{_r.uniform(40,1040):.0f}" cy="{_r.uniform(200,1700):.0f}" r="{_r.uniform(4,9):.1f}" fill="#E8F4F2" opacity="{_r.uniform(.12,.25):.2f}"/>' for _ in range(28))
SPECK_JS = "document.querySelectorAll('.spk').forEach((p,i)=>{ const d=5+(i%7); tl.fromTo(p,{x:0,y:0},{x:(i%2?1:-1)*(30+i%5*12),y:-(40+i%4*15),duration:d,ease:'sine.inOut',yoyo:true,repeat:Math.ceil(TOTAL_S/d)},0); });".replace('TOTAL_S', str(TOTAL))
index = f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<script src="assets/lib/gsap.min.js"></script>
<style>{FONT}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:{TEAL}; }}
#root {{ width:100%; height:100%; position:relative; font-family:'Baloo Da 2',sans-serif; }}
#bg {{ position:absolute; inset:0; background:radial-gradient(ellipse at 50% 35%, #14A196 0%, {TEAL} 55%, #0C7C74 100%); z-index:0; }}
#wm {{ position:absolute; left:48px; top:276px; width:108px; height:{WMH}px; z-index:20; opacity:.55; mix-blend-mode:difference;
  background:url('assets/img/jr_logo.png') center/contain no-repeat; }}
#wmc {{ position:absolute; left:{(W-130)//2}px; top:{(H-49)//2}px; width:130px; height:49px; z-index:20; opacity:.07;
  background:url('assets/img/jr_logo.png') center/contain no-repeat; }}
#pill {{ position:absolute; left:{W//2}px; top:878px; z-index:21; }}
#pilli {{ transform:translateX(-50%); display:flex; align-items:center; gap:14px; background:#000; color:#fff; border-radius:50px; padding:10px 26px 6px 18px; font-size:38px; font-weight:700; white-space:nowrap; box-shadow:0 8px 20px rgba(0,0,0,.25) }}
#pilli img {{ width:84px; height:32px }}
#pilli b {{ background:{OR}; border-radius:30px; padding:2px 18px 0; font-weight:800 }}
#progbar {{ position:absolute; left:0; bottom:0; width:{W}px; height:12px; z-index:20; background:{OR}; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
<div id="bg" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0"><svg width="{W}" height="{H}" style="position:absolute;inset:0">{SPECKS}</svg></div>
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
tl.to('#wm', {{ opacity:0, duration:0.2 }}, {FOLLOW_AT});
{SPECK_JS}
tl.fromTo('#progbar', {{ scaleX:0, transformOrigin:'0% 50%' }}, {{ scaleX:1, duration:{TOTAL}, ease:'none' }}, 0);
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
open(os.path.join(HF, "index.html"), "w").write(index)
print("scenes", [(a, b, c) for a, b, c, *_ in scenes]); print("caption groups", len(cg)); print("sfx", len(sfx)); print("wm", WM_WIN, "pill", PILL)
