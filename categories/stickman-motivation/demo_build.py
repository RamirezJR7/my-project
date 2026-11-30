#!/usr/bin/env python3
"""Demo 2: dark 2.5D stick-figure metaphor shorts (REF-02 style), white stickmen. -> scratchpad/demo2"""
import os, json, random, math
BASE = "."
OUT = os.path.join(BASE, "demo2")
W, H = 1080, 1920
INK, WHITE, RIM = "#111114", "#F2F2F2", "#9A9EA6"
AMBER, GOLD, CYAN = "#FF9F1C", "#FFD166", "#38BDF8"
BN = "০১২৩৪৫৬৭৮৯"
bn = lambda n: "".join(BN[int(c)] for c in str(n))

FONTS = """@font-face{font-family:'Baloo Da 2';font-weight:800;src:url('assets/fonts/baloo-da-2-bengali-800-normal.woff2') format('woff2');unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC}
@font-face{font-family:'Baloo Da 2';font-weight:800;src:url('assets/fonts/baloo-da-2-latin-800-normal.woff2') format('woff2')}"""

CSS = f"""{FONTS}
#root{{position:absolute;inset:0;overflow:hidden;background:#0B0B0E;font-family:'Baloo Da 2',sans-serif}}
svg.full{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
.lb{{fill:none;stroke:{WHITE};stroke-linecap:round;stroke-linejoin:round}}
.lab{{font-family:'Baloo Da 2';font-weight:800;fill:#fff;letter-spacing:2px;text-anchor:middle;paint-order:stroke;stroke:#000;stroke-opacity:.55;stroke-width:10px}}
"""


def defs(c):
    return f"""<defs>
<filter id="{c}-ol" x="-30%" y="-30%" width="160%" height="160%">
 <feMorphology in="SourceAlpha" operator="dilate" radius="5" result="d"/>
 <feFlood flood-color="{INK}"/><feComposite in2="d" operator="in" result="o"/>
 <feOffset in="SourceAlpha" dx="-7" dy="-5" result="off"/>
 <feComposite in="SourceAlpha" in2="off" operator="out" result="rim0"/><feMorphology in="rim0" operator="erode" radius="2" result="rim"/>
 <feFlood flood-color="{RIM}" flood-opacity=".8"/><feComposite in2="rim" operator="in" result="rc"/>
 <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="rc"/></feMerge>
</filter>
<filter id="{c}-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="{c}-soft"><feGaussianBlur stdDeviation="30"/></filter>
<radialGradient id="{c}-vig" cx="50%" cy="48%" r="72%"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
<radialGradient id="{c}-sun" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{GOLD}" stop-opacity=".95"/><stop offset=".35" stop-color="{AMBER}" stop-opacity=".55"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
<linearGradient id="{c}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A0B10"/><stop offset=".7" stop-color="#1B1D24"/><stop offset="1" stop-color="#262932"/></linearGradient>
<linearGradient id="{c}-dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1B3D"/><stop offset=".55" stop-color="#B4562A"/><stop offset="1" stop-color="{GOLD}"/></linearGradient>
<linearGradient id="{c}-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B1D24"/><stop offset="1" stop-color="#0C0D11"/></linearGradient>
<linearGradient id="{c}-cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".55"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></linearGradient>
<linearGradient id="{c}-night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06213A"/><stop offset="1" stop-color="#0E4466"/></linearGradient>
</defs>"""


FAR = "#C9CCD3"
JOINTS = ["tor", "hd", "uaF", "faF", "uaN", "faN", "thF", "shF", "thN", "shN"]


def R(k):
    # joint rotation read from a CSS variable on the character root (inherited by every copy)
    return f'style="transform:rotate(calc(var(--{k}) * 1deg));transform-origin:0 0"'


def chain_leg(side, col, w, outline):
    st, ww = (INK, w + 12) if outline else (col, w)
    foot = f'<path d="M0 85 H24" fill="none" stroke="{st}" stroke-width="{ww - 4}" stroke-linecap="round"/>'
    ln = lambda L: f'<path d="M0 0 V{L}" fill="none" stroke="{st}" stroke-width="{ww}" stroke-linecap="round"/>'
    return (f'<g transform="translate(0,-170)"><g {R("th" + side)}>{ln(85)}<g transform="translate(0,85)">'
            f'<g {R("sh" + side)}>{ln(85)}{foot}</g></g></g></g>')


def chain_arm(side, col, w, outline):
    st, ww = (INK, w + 12) if outline else (col, w)
    hand = f'<circle cx="0" cy="66" r="{21 if outline else 15}" fill="{st}"/>'
    ln = lambda L: f'<path d="M0 0 V{L}" fill="none" stroke="{st}" stroke-width="{ww}" stroke-linecap="round"/>'
    return (f'<g transform="translate(0,-170)"><g {R("tor")}><g transform="translate(0,-138)"><g {R("ua" + side)}>{ln(72)}'
            f'<g transform="translate(0,72)"><g {R("fa" + side)}>{ln(66)}{hand}</g></g></g></g></g></g>')


def chain_body(p, outline):
    st, add = (INK, 12) if outline else (WHITE, 0)
    eyes = "" if outline else (f'<ellipse id="{p}-e1" cx="14" cy="-84" rx="6" ry="10" fill="{INK}"/>'
                               f'<ellipse id="{p}-e2" cx="38" cy="-84" rx="6" ry="10" fill="{INK}"/>')
    return (f'<g transform="translate(0,-170)"><g {R("tor")}>'
            f'<path d="M0 0 V-150" fill="none" stroke="{st}" stroke-width="{46 + add}" stroke-linecap="round"/>'
            f'<g transform="translate(0,-158)"><g {R("hd")}>'
            f'<path d="M0 10 V-30" fill="none" stroke="{st}" stroke-width="{22 + add}" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-76" r="{58 + add / 2}" fill="{st}"/>{eyes}</g></g></g></g>')


def man(c, p):
    """White capsule stickman, faces right. Feet (0,0), hip (0,-170), height ~463.
    Each limb = outline copy then white copy of the SAME joint chain -> no seams at elbow/knee."""
    vars_ = ";".join(f"--{k}:0" for k in JOINTS)
    parts = [chain_leg("F", FAR, 30, True), chain_leg("F", FAR, 30, False),
             chain_arm("F", FAR, 26, True), chain_arm("F", FAR, 26, False),
             chain_body(p, True), chain_body(p, False),
             chain_leg("N", WHITE, 30, True), chain_leg("N", WHITE, 30, False),
             chain_arm("N", WHITE, 26, True), chain_arm("N", WHITE, 26, False)]
    return f'<g id="{p}" style="{vars_}" filter="url(#{c}-ol)">{"".join(parts)}</g>'


# ---- poses (facing right; + torso = lean forward, - limb = forward) ----
POSES = {
    "stand":  dict(tor=0, hd=0, uaF=10, faF=-6, uaN=-8, faN=-8, thF=4, shF=0, thN=-4, shN=0),
    "low":    dict(tor=42, hd=-12, uaF=-50, faF=-20, uaN=-62, faN=-18, thF=8, shF=28, thN=-26, shN=36),
    "high":   dict(tor=6, hd=-18, uaF=-140, faF=-20, uaN=-150, faN=-30, thF=6, shF=4, thN=-6, shN=4),
    "crouch": dict(tor=30, hd=-15, uaF=40, faF=-30, uaN=30, faN=-30, thF=-50, shF=70, thN=-60, shN=75),
    "jump":   dict(tor=10, hd=-10, uaF=-160, faF=-10, uaN=-170, faN=-10, thF=10, shF=20, thN=-40, shN=50),
    "victory": dict(tor=-8, hd=-18, uaF=118, faF=28, uaN=-120, faN=-28, thF=10, shF=0, thN=-10, shN=0),
    "kneel":  dict(tor=28, hd=32, uaF=-150, faF=-105, uaN=-140, faN=-115, thF=0, shF=90, thN=-6, shN=92),
    "sit":    dict(tor=18, hd=8, uaF=-55, faF=-55, uaN=-48, faN=-62, thF=-88, shF=88, thN=-92, shN=92),
    "write":  dict(tor=22, hd=14, uaF=-55, faF=-55, uaN=-40, faN=-75, thF=-88, shF=88, thN=-92, shN=92),
    "slump":  dict(tor=58, hd=35, uaF=-70, faF=-40, uaN=-75, faN=-35, thF=-88, shF=88, thN=-92, shN=92),
}

JSLIB = """
const J=(p,k)=>'#'+p+'-'+k;
function vars(o){ const r={}; for(const k in o) r['--'+k]=o[k]; return r; }
function S(p,t,name,o){ tl.set('#'+p, vars(Object.assign({},POSES[name],o||{})), t); }
function P(p,t,d,name,e,o){ const ps=Object.assign({},POSES[name],o||{}); const v=vars(ps);
  tl.to('#'+p, Object.assign({duration:d,ease:e||'power2.inOut'}, v), t); }
function blink(p,t){ tl.to([J(p,'e1'),J(p,'e2')],{scaleY:0.12,transformOrigin:'50% 50%',duration:0.06},t).to([J(p,'e1'),J(p,'e2')],{scaleY:1,duration:0.09},t+0.08); }
"""


def scene(c, inner, js, extra_css=""):
    return f'''<template>
<style>{CSS}{extra_css}</style>
<div id="root" data-composition-id="{c}" data-width="{W}" data-height="{H}">
<svg class="full" viewBox="0 0 {W} {H}">{defs(c)}
<g id="{c}-cam">{inner}</g>
<rect width="{W}" height="{H}" fill="url(#{c}-vig)" pointer-events="none"/>
</svg>
</div>
<script>
(function(){{
const POSES={json.dumps(POSES)};
const tl = gsap.timeline({{paused:true}});
{JSLIB}
{js}
window.__timelines["{c}"] = tl;
}})();
</script>
</template>'''


def brick(id_, x, y, w=64, h=32, rot=0, col="#8C4A32"):
    return (f'<g id="{id_}" transform="translate({x},{y}) rotate({rot})"><g id="{id_}-i">'
            f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="3" fill="{col}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="{-w/2+6}" y="{-h+5}" width="{w-12}" height="6" rx="3" fill="#B86A4A" opacity=".8"/></g></g>')


# ================= STORY 1: wall (12 s) =================
random.seed(7)
GROUND = 1520
sky = f'''<rect width="{W}" height="{H}" fill="url(#s1-sky)"/>
<rect id="s1-dawn" width="{W}" height="{H}" fill="url(#s1-dawn)" opacity="0"/>
<circle id="s1-sunc" cx="860" cy="1150" r="520" fill="url(#s1-sun)" opacity="0"/>'''
# skyline silhouettes with lit windows
bld = []
for i, (x, w, h) in enumerate([(0, 150, 520), (140, 120, 380), (250, 170, 610), (410, 110, 330), (510, 190, 560), (690, 130, 420), (810, 160, 680), (960, 140, 450)]):
    top = 1180 - h
    bld.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="#15161C" stroke="#0A0A0D" stroke-width="3"/>')
    for r in range(int(h / 46)):
        for col in range(int(w / 34)):
            if random.random() < 0.22:
                bld.append(f'<rect x="{x + 10 + col * 34}" y="{top + 16 + r * 46}" width="14" height="20" fill="{GOLD}" opacity="{0.35 + random.random() * 0.4:.2f}"/>')
city = f'<g id="s1-city" opacity=".9">{"".join(bld)}</g>'
ground = f'''<polygon points="0,1180 1080,1180 1080,1920 0,1920" fill="url(#s1-floor)"/>
{''.join(f'<line x1="{540 + (i - 6) * 40}" y1="1180" x2="{540 + (i - 6) * 260}" y2="1920" stroke="#2C2F3A" stroke-width="3"/>' for i in range(13))}
{''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#2C2F3A" stroke-width="3"/>' for y in [1215, 1268, 1345, 1460, 1630, 1880])}
<ellipse cx="190" cy="{GROUND + 6}" rx="110" ry="18" fill="#000" opacity=".45"/>
<ellipse cx="650" cy="{GROUND + 6}" rx="110" ry="18" fill="#000" opacity=".45"/>'''
# left crooked tower: 13 bricks
tower, tower_js = [], []
tx = 345
for i in range(13):
    x = tx + 0.55 * i * i
    y = GROUND - 32 * i
    rot = 0.7 * i
    tower.append(brick(f"s1-t{i}", round(x, 1), y, rot=round(rot, 1)))
t_times = [2.55 + 4.6 * (1 - (1 - k / 12) ** 1.6) for k in range(13)]
for i, t in enumerate(t_times):
    tower_js.append(f"tl.fromTo('#s1-t{i}-i',{{opacity:0,y:-60}},{{opacity:1,y:0,duration:0.12,ease:'power3.in'}},{t:.2f});")
# collapse at 7.35
for i in range(13):
    dx = random.uniform(-260, 40) - i * 6
    dy = (i * 32) + random.uniform(-6, 10)
    r = random.uniform(-200, 120)
    d = 0.55 + i * 0.03
    tower_js.append(f"tl.to('#s1-t{i}-i',{{x:{dx:.0f},y:{dy:.0f},rotation:{r:.0f},duration:{d:.2f},ease:'power2.in'}},{7.35 + (12 - i) * 0.015:.3f});")
# right wall 4x8
wall, wall_js = [], []
k = 0
for r in range(8):
    for cidx in range(4):
        off = 32 if r % 2 else 0
        x = 770 + cidx * 64 + off
        if x > 990:
            x -= 256
        wall.append(brick(f"s1-w{k}", x, GROUND - 32 * r))
        t = 2.6 + k * 0.165
        wall_js.append(f"tl.fromTo('#s1-w{k}-i',{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.1,ease:'power3.in'}},{t:.3f});")
        k += 1
# dust puffs
dust = "".join(f'<circle id="s1-d{i}" cx="{300 + i * 38 - 120}" cy="{GROUND - 10}" r="26" fill="#6B6F7A" opacity="0"/>' for i in range(7))
# counter: days 1..30 (one per wall-brick group)
cnt = []
for d in range(1, 31):
    cnt.append(f'<text id="s1-c{d}" x="800" y="700" class="lab" font-size="58" opacity="0">দিন {bn(d)}</text>')
labels = (f'<g id="s1-labs"><text id="s1-lL" x="265" y="880" class="lab" font-size="64">একদিনে সব</text>'
          f'<text id="s1-lR" x="735" y="880" class="lab" font-size="64">রোজ একটু</text></g>'
          f'<text id="s1-head" x="540" y="430" class="lab" font-size="96" fill="{GOLD}" opacity="0" style="fill:{GOLD}">ধীরে, কিন্তু রোজ।</text>')
s1_inner = (sky + city + ground + "".join(wall) + "".join(tower) + dust
            + f'<g transform="translate(190,{GROUND}) scale(1.25)"><g id="s1-Lr">{man("s1", "s1-L")}</g></g>'
            + f'<g transform="translate(650,{GROUND}) scale(1.25)"><g id="s1-Rr">{man("s1", "s1-R")}</g></g>'
            + "".join(cnt) + labels)

s1_js = ["S('s1-L',0,'stand'); S('s1-R',0,'stand');",
         "tl.fromTo('#s1-cam',{scale:1.08,svgOrigin:'540 1300'},{scale:1.0,svgOrigin:'540 1300',duration:2.4,ease:'power2.out'},0);",
         "blink('s1-L',0.7); blink('s1-R',1.1);",
         # beat1: both glance at each other then the rusher starts
         "P('s1-L',0.9,0.35,'stand',null,{hd:-10}); P('s1-R',1.3,0.35,'stand',null,{hd:-8});",
         "P('s1-L',1.9,0.3,'crouch'); P('s1-R',2.1,0.35,'low');",
         "tl.fromTo('#s1-labs',{opacity:0,y:20},{opacity:1,y:0,duration:0.4,ease:'back.out(2)'},0.3);",
         ]
# left: frantic alternating (fast-forward)
t = 2.45
alt = 0
while t < 7.2:
    s1_js.append(f"P('s1-L',{t:.2f},0.12,'{'high' if alt % 2 else 'low'}','power1.inOut');")
    alt += 1
    t += 0.19
# right: steady rhythm
t = 2.5
alt = 0
while t < 7.9:
    s1_js.append(f"P('s1-R',{t:.2f},0.16,'{'low' if alt % 2 == 0 else 'stand'}','sine.inOut',{{uaN:-70,faN:-30}});")
    alt += 1
    t += 0.33
# counter
for d in range(1, 31):
    ts = 2.55 + (d - 1) * 0.18
    s1_js.append(f"tl.set('#s1-c{d}',{{opacity:1}},{ts:.2f});" + (f"tl.set('#s1-c{d}',{{opacity:0}},{ts + 0.18:.2f});" if d < 30 else ""))
s1_js += tower_js + wall_js
s1_js += [
    # wobble then collapse
    "tl.to('#s1-cam',{scale:1.06,svgOrigin:'540 1300',duration:4.8,ease:'none'},2.5);",
    "tl.fromTo('#s1-cam',{x:-10},{x:10,duration:0.04,yoyo:true,repeat:11,ease:'none'},7.6);",
    "P('s1-L',7.25,0.15,'stand',null,{hd:-30,uaN:-30,uaF:-20});",
    "P('s1-L',7.9,0.4,'kneel','power2.in'); tl.to('#s1-Lr',{y:85,duration:0.4,ease:'power2.in'},7.9);",
    "tl.to('#s1-Lr',{x:-4,duration:0.08,yoyo:true,repeat:9},8.4);",
] + [f"tl.fromTo('#s1-d{i}',{{opacity:0.7,scale:0.4,svgOrigin:'{300 + i * 38 - 120} {GROUND - 10}'}},{{opacity:0,scale:2.4,y:-40,duration:0.9,ease:'power2.out'}},{7.75 + i * 0.03:.2f});" for i in range(7)] + [
    # right: hop onto the wall (anticipation -> arc -> land -> victory)
    "tl.to('#s1-labs',{opacity:0,duration:0.3},8.0); tl.to('#s1-c30',{opacity:0,duration:0.3},8.0);",
    "P('s1-R',8.1,0.25,'crouch','power2.out'); tl.to('#s1-Rr',{y:30,duration:0.25,ease:'power2.out'},8.1);",
    "P('s1-R',8.35,0.15,'jump','power2.out');",
    "tl.to('#s1-Rr',{x:166,duration:0.5,ease:'power1.inOut'},8.38);",
    "tl.to('#s1-Rr',{keyframes:[{y:-330,duration:0.27,ease:'power2.out'},{y:-205,duration:0.23,ease:'power2.in'}]},8.38);",
    "P('s1-R',8.88,0.14,'crouch','power2.out',{uaF:-30,uaN:-40});",
    "tl.fromTo('#s1-cam',{y:0},{y:8,duration:0.06,yoyo:true,repeat:3},8.88);",
    "P('s1-R',9.15,0.35,'stand','power2.out');",
    "P('s1-R',9.55,0.4,'victory','back.out(1.6)');",
    "tl.to('#s1-dawn',{opacity:1,duration:2.6,ease:'sine.inOut'},8.3); tl.to('#s1-sunc',{opacity:1,y:-120,duration:2.8,ease:'sine.out'},8.3);",
    "tl.to('#s1-city',{opacity:0.55,duration:2},8.3);",
    "tl.fromTo('#s1-head',{opacity:0,scale:0.7,svgOrigin:'540 410'},{opacity:1,scale:1,duration:0.45,ease:'back.out(2)'},9.75);",
    "tl.to('#s1-cam',{scale:0.94,svgOrigin:'540 1200',duration:3.0,ease:'power1.inOut'},8.6);",
    "blink('s1-R',10.5);",
]

# ================= STORY 2: desk, 100 days (12 s) =================
FL = 1600
room2 = f'''<rect width="{W}" height="{H}" fill="#0E0F13"/>
<polygon points="0,180 140,380 140,1300 0,1500" fill="#14151B"/>
<polygon points="1080,180 940,380 940,1300 1080,1500" fill="#14151B"/>
<rect x="140" y="380" width="800" height="920" fill="#1B1D24"/>
<polygon points="0,0 1080,0 1080,180 940,380 140,380 0,180" fill="#101116"/>
<polygon points="0,1500 140,1300 940,1300 1080,1500 1080,1920 0,1920" fill="#17181E"/>
{''.join(f'<line x1="{140 + i * 100}" y1="1300" x2="{-260 + i * 200}" y2="1920" stroke="#22242C" stroke-width="3"/>' for i in range(9))}
<!-- window -->
<rect x="190" y="470" width="250" height="330" fill="url(#s2-night)" stroke="#2C2F3A" stroke-width="10"/>
<rect id="s2-wdawn" x="190" y="470" width="250" height="330" fill="url(#s2-dawn)" opacity="0"/>
<circle id="s2-moon" cx="380" cy="540" r="28" fill="#DDEFFF" opacity=".9"/>
<line x1="315" y1="470" x2="315" y2="800" stroke="#2C2F3A" stroke-width="8"/><line x1="190" y1="635" x2="440" y2="635" stroke="#2C2F3A" stroke-width="8"/>
<polygon id="s2-wbeam" points="190,800 440,800 640,1300 160,1300" fill="{GOLD}" opacity="0"/>
<g id="s2-witems"><!-- clock -->
<circle cx="560" cy="520" r="62" fill="#E9E9EC" stroke="{INK}" stroke-width="8"/>
<line id="s2-mh" x1="560" y1="520" x2="560" y2="472" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
<line id="s2-hh" x1="560" y1="520" x2="560" y2="490" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>
<!-- progress line on wall -->
<path id="s2-line" d="M650 1180 L700 1120 L730 1150 L780 1020 L810 1060 L850 900 L880 940 L905 760 L930 600" fill="none" stroke="{AMBER}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" filter="url(#s2-glow)"/>
<circle id="s2-star" cx="930" cy="600" r="22" fill="{GOLD}" filter="url(#s2-glow)" opacity="0"/>
'''
cal = [1, 3, 7, 12, 20, 30, 42, 55, 68, 80, 91, 100]
cal_svg = f'<g id="s2-cal"><rect x="660" y="470" width="150" height="150" rx="10" fill="#E9E9EC" stroke="{INK}" stroke-width="7"/><rect x="660" y="470" width="150" height="40" rx="8" fill="#EF4444" stroke="{INK}" stroke-width="7"/>'
cal_svg += "".join(f'<text id="s2-k{i}" x="735" y="{588}" font-family="Baloo Da 2" font-weight="800" font-size="{60 if d < 100 else 52}" text-anchor="middle" fill="{INK}" opacity="0">{bn(d)}</text>' for i, d in enumerate(cal)) + '</g>'
desk2 = f'''<polygon id="s2-cone" points="770,1110 830,1110 1010,1420 560,1420" fill="url(#s2-cone)"/>
<rect x="470" y="1400" width="540" height="34" fill="#3A2A22" stroke="{INK}" stroke-width="7"/>
<rect x="495" y="1434" width="30" height="170" fill="#2A1E18" stroke="{INK}" stroke-width="6"/>
<rect x="955" y="1434" width="30" height="170" fill="#2A1E18" stroke="{INK}" stroke-width="6"/>
<path d="M880 1400 L850 1250 L780 1110" fill="none" stroke="#3B3E48" stroke-width="12" stroke-linecap="round"/>
<polygon points="745,1080 835,1080 860,1125 720,1125" fill="#3B3E48" stroke="{INK}" stroke-width="6"/>
<ellipse cx="790" cy="1126" rx="40" ry="8" fill="{GOLD}" filter="url(#s2-glow)"/>
<g id="s2-papers"><rect x="560" y="1384" width="150" height="16" fill="#E9E9EC" stroke="{INK}" stroke-width="5"/><rect x="580" y="1370" width="120" height="14" fill="#DADAE0" stroke="{INK}" stroke-width="5"/></g>
<rect x="250" y="1478" width="170" height="22" fill="#2B2D35" stroke="{INK}" stroke-width="6"/>
<rect x="262" y="1500" width="16" height="104" fill="#2B2D35" stroke="{INK}" stroke-width="5"/><rect x="392" y="1500" width="16" height="104" fill="#2B2D35" stroke="{INK}" stroke-width="5"/>
<rect x="250" y="1250" width="22" height="240" fill="#2B2D35" stroke="{INK}" stroke-width="6"/>'''
bubble = (f'<g id="s2-bub" opacity="0"><rect x="470" y="1010" width="250" height="88" rx="44" fill="#fff" stroke="{INK}" stroke-width="6"/>'
          f'<circle cx="470" cy="1110" r="10" fill="#fff" stroke="{INK}" stroke-width="5"/>'
          f'<text x="595" y="1070" font-family="Baloo Da 2" font-weight="800" font-size="50" text-anchor="middle" fill="{INK}">আর একটা</text></g>')
s2_inner = (room2 + cal_svg + desk2
            + f'<ellipse cx="380" cy="{FL + 4}" rx="140" ry="20" fill="#000" opacity=".5"/>'
            + f'<g transform="translate(360,{FL}) scale(1.35)"><g id="s2-Mr">{man("s2", "s2-M")}</g></g>'
            + bubble
            + f'<text id="s2-head" x="540" y="400" class="lab" font-size="88" opacity="0" style="fill:{GOLD}">প্রতিদিন একটু,</text>'
            + f'<text id="s2-head2" x="540" y="500" class="lab" font-size="88" opacity="0">অনেক দূর।</text>')

s2_js = ["S('s2-M',0,'write'); tl.set('#s2-Mr',{y:85},0);",
         "(function(){const p=document.querySelector('#s2-line');const L=p.getTotalLength();p.style.strokeDasharray=L+' '+L;p.style.strokeDashoffset=L;tl.set(p,{strokeDashoffset:L*0.97},0);tl.to(p,{strokeDashoffset:L*0.45,duration:5.4,ease:'none'},2.5);tl.to(p,{strokeDashoffset:0,duration:0.9,ease:'power2.inOut'},8.2);})();",
         "tl.fromTo('#s2-cam',{scale:1.18,svgOrigin:'450 1250'},{scale:1.08,svgOrigin:'450 1250',duration:2.5,ease:'power2.out'},0);",
         "tl.to('#s2-mh',{rotation:4320,svgOrigin:'560 520',duration:5.5,ease:'power1.inOut'},2.5); tl.to('#s2-hh',{rotation:360,svgOrigin:'560 520',duration:5.5,ease:'power1.inOut'},2.5);",
         "blink('s2-M',1.2);",
         ]
# writing scribble beat 1 (real time) and fast-forward
t = 0.2
while t < 2.4:
    s2_js.append(f"P('s2-M',{t:.2f},0.22,'write','sine.inOut',{{faN:{-75 if int(t * 10) % 2 else -62}}});")
    t += 0.3
t = 2.5
seq = []
while t < 7.9:
    if 3.9 <= t < 4.75 or 6.3 <= t < 6.85:
        t += 0.1
        continue
    seq.append(t)
    s2_js.append(f"P('s2-M',{t:.2f},0.07,'write','none',{{faN:{-80 if len(seq) % 2 else -58},hd:{18 if len(seq) % 3 else 10}}});")
    t += 0.1
s2_js += [
    "P('s2-M',3.9,0.3,'slump','power2.in');", "P('s2-M',4.45,0.25,'sit','back.out(2)',{hd:-6});",
    "tl.fromTo('#s2-bub',{opacity:0,scale:0.5,svgOrigin:'470 1100'},{opacity:1,scale:1,duration:0.25,ease:'back.out(2.5)'},4.5); tl.to('#s2-bub',{opacity:0,duration:0.2},5.6);",
    "P('s2-M',6.3,0.25,'slump','power2.in'); P('s2-M',6.6,0.2,'write','back.out(2)');",
    "tl.to('#s2-cam',{scale:1.12,svgOrigin:'450 1250',duration:5.5,ease:'none'},2.5);",
]
for i, d in enumerate(cal):
    ts = 0 if i == 0 else 2.5 + (i - 1) * (5.6 / (len(cal) - 1))
    s2_js.append(f"tl.set('#s2-k{i}',{{opacity:1}},{ts:.2f});" + (f"tl.set('#s2-k{i}',{{opacity:0}},{2.5 + i * (5.6 / (len(cal) - 1)):.2f});" if i < len(cal) - 1 else ""))
s2_js += [
    # payoff: dawn, stand up, victory
    "tl.to('#s2-wdawn',{opacity:1,duration:1.5,ease:'sine.inOut'},8.0); tl.to('#s2-moon',{opacity:0,duration:0.8},8.0); tl.to('#s2-wbeam',{opacity:0.22,duration:1.5},8.3);",
    "tl.fromTo('#s2-star',{opacity:0,scale:0.2,svgOrigin:'930 600'},{opacity:1,scale:1.4,duration:0.4,ease:'back.out(3)'},9.05).to('#s2-star',{scale:1,duration:0.3},9.45);",
    "P('s2-M',8.3,0.2,'sit',null,{hd:-25});",
    "P('s2-M',8.75,0.45,'stand','power2.inOut',{hd:-15}); tl.to('#s2-Mr',{y:0,x:-20,duration:0.45,ease:'power2.inOut'},8.75);",
    "P('s2-M',9.35,0.45,'victory','back.out(1.5)');",
    "tl.to('#s2-cam',{scale:0.96,svgOrigin:'540 1100',duration:2.4,ease:'power2.inOut'},8.9);",
    "tl.fromTo('#s2-head',{opacity:0,y:20},{opacity:1,y:0,duration:0.4,ease:'back.out(2)'},9.6);",
    "tl.fromTo('#s2-head2',{opacity:0,y:20},{opacity:1,y:0,duration:0.4,ease:'back.out(2)'},10.0);",
    "blink('s2-M',10.6);", "tl.to(['#s2-witems','#s2-cal'],{opacity:0,duration:0.35},9.2);",
]

os.makedirs(f"{OUT}/compositions", exist_ok=True)
open(f"{OUT}/compositions/s1.html", "w").write(scene("s1", s1_inner, "\n".join(s1_js)))
open(f"{OUT}/compositions/s2.html", "w").write(scene("s2", s2_inner, "\n".join(s2_js)))

DUR = 24.0
sfx = [("whoosh", 0.0, .5, .35)]
sfx += [("pop", round(t, 2), .18, .35) for t in t_times]
sfx += [("tick", round(2.6 + k * 0.165, 3), .05, .3) for k in range(0, 32, 2)]
sfx += [("thud", 7.6, 1.2, .9), ("whoosh", 8.35, .5, .5), ("thud", 8.9, 1.0, .5), ("chime", 9.75, 2.0, .45)]
sfx += [("whoosh", 11.9, .5, .45)] + [("tick", round(12 + t, 2), .05, .25) for t in [x * 0.35 + 2.5 for x in range(15)]]
sfx += [("thud", 15.9, 1.0, .35), ("pop", 16.5, .18, .55), ("thud", 18.3, 1.0, .3), ("chime", 21.0, 2.0, .45), ("whoosh", 20.75, .5, .4)]
audio = "\n".join(f'<audio id="fx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{d}" data-track-index="{11 + i % 3}" data-volume="{v}"></audio>' for i, (n, t, d, v) in enumerate(sfx))
index = f'''<!doctype html>
<html lang="bn"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="assets/lib/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}} #root{{width:100%;height:100%;position:relative}}
#wm{{position:absolute;left:46px;top:282px;width:100px;height:38px;z-index:20;background:url('assets/img/logo_jr_alpha.png') center/contain no-repeat;opacity:.55}}
#fade{{position:absolute;inset:0;background:#000;z-index:15}}</style>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<div id="s1" data-composition-id="s1" data-composition-src="compositions/s1.html" data-start="0" data-duration="12" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>
<div id="s2" data-composition-id="s2" data-composition-src="compositions/s2.html" data-start="12" data-duration="12" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>
<div id="fade" class="clip" data-start="0" data-duration="{DUR}" data-track-index="3"></div>
<div id="wm" class="clip" data-start="0" data-duration="{DUR}" data-track-index="4"></div>
<audio id="music" class="clip" src="assets/sfx/pad.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="0.55"></audio>
{audio}
</div>
<script>
const tl = gsap.timeline({{paused:true}});
tl.fromTo('#fade',{{opacity:1}},{{opacity:0,duration:0.4}},0);
tl.to('#fade',{{opacity:1,duration:0.5,ease:'power1.in'}},11.5).to('#fade',{{opacity:0,duration:0.45}},12.0);
tl.to('#fade',{{opacity:1,duration:0.5,ease:'power1.in'}},23.5);
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;
</script>
</body></html>'''
open(f"{OUT}/index.html", "w").write(index)
print("ok")
