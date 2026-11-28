#!/usr/bin/env python3
"""Generate the HyperFrames project for cricket-ball-swing (9:16, 1080x1920 authoring)."""
import json, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(BASE, "hf")
W, H = 1080, 1920
TOTAL = 57.6
Y = "#FFE27A"   # chalk yellow accent
C = "#F1EFE6"   # chalk white
BLUE = "#9CD3F0"  # water

words = [w for w in json.load(open(os.path.join(BASE, "words.json")))["words"]
         if not w["text"].startswith("[")]
sub_lines = [l.strip() for l in open(os.path.join(BASE, "subtitle_script.txt"), encoding="utf-8") if l.strip()]
sub_words = [w for l in sub_lines for w in l.split()]
assert len(sub_words) == len(words), (len(sub_words), len(words))

FONT = """
@font-face{font-family:'Baloo Da 2';font-weight:500;src:url('assets/fonts/baloo-da-2-bengali-500-normal.woff2') format('woff2');unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+1CD0,U+1CD2,U+1CD5-1CD6,U+1CD8,U+1CE1,U+1CEA,U+1CED,U+1CF2,U+1CF5-1CF7,U+200C-200D,U+20B9,U+25CC,U+A8F1}
@font-face{font-family:'Baloo Da 2';font-weight:700;src:url('assets/fonts/baloo-da-2-bengali-700-normal.woff2') format('woff2');unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+1CD0,U+1CD2,U+1CD5-1CD6,U+1CD8,U+1CE1,U+1CEA,U+1CED,U+1CF2,U+1CF5-1CF7,U+200C-200D,U+20B9,U+25CC,U+A8F1}
@font-face{font-family:'Baloo Da 2';font-weight:800;src:url('assets/fonts/baloo-da-2-bengali-800-normal.woff2') format('woff2');unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+1CD0,U+1CD2,U+1CD5-1CD6,U+1CD8,U+1CE1,U+1CEA,U+1CED,U+1CF2,U+1CF5-1CF7,U+200C-200D,U+20B9,U+25CC,U+A8F1}
@font-face{font-family:'Baloo Da 2';font-weight:500;src:url('assets/fonts/baloo-da-2-latin-500-normal.woff2') format('woff2')}
@font-face{font-family:'Baloo Da 2';font-weight:700;src:url('assets/fonts/baloo-da-2-latin-700-normal.woff2') format('woff2')}
@font-face{font-family:'Baloo Da 2';font-weight:800;src:url('assets/fonts/baloo-da-2-latin-800-normal.woff2') format('woff2')}
"""

def chalk_filter(fid):
    return (f'<svg width="0" height="0" style="position:absolute"><defs><filter id="{fid}" x="-5%" y="-5%" width="110%" height="110%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="3.5"/></filter></defs></svg>')

COMMON_CSS = f"""
#root{{position:absolute;inset:0;font-family:'Baloo Da 2',sans-serif;color:{C};overflow:hidden}}
.wrap{{position:absolute;inset:0}}
.abs{{position:absolute}}
.t{{position:absolute;white-space:nowrap;line-height:1.15;font-weight:800;text-align:center}}
.y{{color:{Y}}}
svg.full{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:visible}}
.ch{{fill:none;stroke:{C};stroke-width:7;stroke-linecap:round;stroke-linejoin:round}}
.chy{{fill:none;stroke:{Y};stroke-width:9;stroke-linecap:round;stroke-linejoin:round}}
"""

# JS helpers available inside each scene (scoped per scene)
JS_HELPERS = r"""
const $ = (s) => document.querySelector(s);
function prep(sel){ document.querySelectorAll(sel).forEach(p=>{ const L=p.getTotalLength(); p.style.strokeDasharray=L+' '+L; p.style.strokeDashoffset=L; }); }
function draw(tl, sel, at, dur){ prep(sel); tl.to(sel,{strokeDashoffset:0,duration:dur||0.5,ease:'power2.inOut'},at); }
function pop(tl, sel, at, s){ tl.fromTo(sel,{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.32,ease:'back.out(2.2)'},at); }
function focus(tl, sel, at){ tl.fromTo(sel,{opacity:0,filter:'blur(14px)',scale:1.15},{opacity:1,filter:'blur(0px)',scale:1,duration:0.3,ease:'power3.out'},at); }
function sceneIn(tl, id){ tl.fromTo('#'+id+'-wrap',{opacity:0,scale:1.06,filter:'blur(10px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:0.28,ease:'power3.out'},0); }
function sceneOut(tl, id, dur){ tl.to('#'+id+'-wrap',{opacity:0,scale:0.96,filter:'blur(8px)',duration:0.2,ease:'power2.in'},dur-0.24); }
function blink(tl, sel, at){ tl.to(sel,{scaleY:0.1,duration:0.06,transformOrigin:'50% 50%'},at).to(sel,{scaleY:1,duration:0.08},at+0.08); }
"""


def text(id_, s, x, y, size, cls="", weight=800, extra=""):
    """Centered text at (x,y) (center point)."""
    return (f'<div class="t {cls}" style="left:{x}px;top:{y}px;font-size:{size}px;font-weight:{weight};'
            f'transform:translate(-50%,-50%);{extra}"><div id="{id_}">{s}</div></div>')


def face(prefix, cx, cy, r):
    """Chalk cartoon head with eyes (eyes blink via #prefix-eyes)."""
    return f'''
  <circle cx="{cx}" cy="{cy}" r="{r}" class="ch" fill="#1F3B2F"/>
  <g id="{prefix}-eyes">
    <ellipse cx="{cx-r*0.35}" cy="{cy-r*0.1}" rx="{r*0.18}" ry="{r*0.24}" fill="{C}"/>
    <ellipse cx="{cx+r*0.35}" cy="{cy-r*0.1}" rx="{r*0.18}" ry="{r*0.24}" fill="{C}"/>
    <circle cx="{cx-r*0.3}" cy="{cy-r*0.06}" r="{r*0.09}" fill="#14241D"/>
    <circle cx="{cx+r*0.4}" cy="{cy-r*0.06}" r="{r*0.09}" fill="#14241D"/>
  </g>
  <path d="M{cx-r*0.3},{cy+r*0.38} Q{cx},{cy+r*0.62} {cx+r*0.3},{cy+r*0.38}" class="ch" style="stroke-width:5"/>'''


scenes = []  # (id, start, dur, body, css, js)

def scene(id_, start, end, body, css, js):
    scenes.append((id_, start, round(end - start, 3), body, css, js))

L = lambda t, s: round(t - s, 3)

# ---------------- S1 hook 0 -> 5.96 ----------------
s = 0.0
body = f'''
{chalk_filter("s1-chalk")}
{text("s1-title1", "বল বাঁক নেয়", 540, 360, 104)}
{text("s1-title2", "কেন?", 540, 500, 180, "y")}
<svg class="full" id="s1-svg"><g filter="url(#s1-chalk)">
  <g id="s1-pitch">
    <path d="M360,1050 L460,420 L620,420 L720,1050 Z" class="ch" style="stroke-width:5;opacity:.55"/>
    <path d="M520,420 L520,360 M540,420 L540,358 M560,420 L560,360 M512,360 L568,360" class="ch" style="stroke-width:6"/>
    <path d="M440,560 L640,560" class="ch" style="stroke-width:4;opacity:.45"/>
    <path id="s1-straight" d="M540,980 L540,420" class="ch" style="stroke-width:5;stroke-dasharray:4 22;opacity:.0"/>
    <path id="s1-curve" d="M540,980 C540,760 545,640 560,580 C580,500 610,460 640,430" class="chy"/>
  </g>
  <g id="s1-bowler">
    {face("s1b", 330, 860, 46)}
    <path d="M330,906 L330,1010 M330,1010 L300,1060 M330,1010 L362,1060 M330,940 L290,985" class="ch"/>
    <path id="s1-arm" d="M330,940 L390,900" class="ch"/>
  </g>
</g>
<circle id="s1-ball" cx="0" cy="0" r="17" fill="#E9483F" stroke="{C}" stroke-width="4"/>
</svg>
{text("s1-bank", "বাঁক!", 790, 560, 170, "y")}
{text("s1-jadu", "জাদু?", 540, 560, 150)}
{text("s1-or", "নাকি", 540, 700, 64, "", 700, "opacity:.8")}
{text("s1-bigg", "বিজ্ঞান?", 540, 850, 150, "y")}
'''
js = f'''
draw(tl,'#s1-curve',{L(1.24,s)},{L(3.55,s)-L(1.24,s)});
tl.to('#s1-title1,#s1-title2',{{opacity:0,y:-40,duration:0.3,ease:'power2.in'}},1.0);
tl.fromTo('#s1-pitch',{{opacity:0.35}},{{opacity:1,duration:0.4}},0.9);
tl.fromTo('#s1-straight',{{opacity:0}},{{opacity:0.5,duration:0.3}},0.7);
tl.fromTo('#s1-arm',{{rotation:60,svgOrigin:'330 940'}},{{rotation:-120,svgOrigin:'330 940',duration:0.35,ease:'power3.out'}},{L(1.0,s)});
tl.set('#s1-ball',{{attr:{{cx:540,cy:980}},opacity:0}},0);
tl.set('#s1-ball',{{opacity:1}},{L(1.24,s)});
tl.to('#s1-ball',{{attr:{{cy:640}},duration:1.36,ease:'none'}},{L(1.24,s)});
tl.to('#s1-ball',{{attr:{{cx:560,cy:580}},duration:0.35,ease:'none'}},{L(2.6,s)});
tl.to('#s1-ball',{{attr:{{cx:640,cy:430}},duration:0.6,ease:'power1.out'}},{L(2.95,s)});
blink(tl,'#s1b-eyes',0.5); blink(tl,'#s1b-eyes',2.4);
tl.fromTo('#s1-bank',{{opacity:0,scale:0.2,rotation:-20}},{{opacity:1,scale:1,rotation:-8,duration:0.35,ease:'back.out(2.5)'}},{L(3.52,s)});
tl.to('#s1-bank',{{opacity:0,duration:0.2}},{L(4.3,s)});
tl.to('#s1-svg',{{opacity:0.22,duration:0.3}},{L(4.3,s)});
focus(tl,'#s1-jadu',{L(4.4,s)}); pop(tl,'#s1-or',{L(4.88,s)}); focus(tl,'#s1-bigg',{L(5.16,s)});
'''
css = ""
scene("s1", 0.0, 5.96, body, css, js)

# ---------------- S2 two sides 5.96 -> 8.6 ----------------
s = 5.96
body = f'''
{chalk_filter("s2-chalk")}
<img id="s2-ball" class="abs" src="assets/img/ball.png" style="left:270px;top:430px;width:540px;height:558px"/>
<svg class="full"><g filter="url(#s2-chalk)">
  <path id="s2-a1" d="M170,560 Q200,420 330,520 M300,488 L332,522 L290,530" class="ch"/>
  <path id="s2-a2" d="M910,560 Q880,420 750,520 M780,488 L748,522 L790,530" class="ch"/>
</g></svg>
{text("s2-l1", "এক পাশ", 190, 470, 54, "", 700)}
{text("s2-l2", "অন্য পাশ", 850, 470, 54, "", 700)}
{text("s2-key", "দুই পাশে", 540, 1030, 120, "y")}
'''
js = f'''
tl.fromTo('#s2-ball',{{scale:0.3,rotation:-120,opacity:0}},{{scale:1,rotation:0,opacity:1,duration:0.5,ease:'back.out(1.6)'}},0.05);
tl.fromTo('#s2-ball',{{y:0}},{{y:-14,duration:1.2,ease:'sine.inOut',yoyo:true,repeat:1}},0.6);
draw(tl,'#s2-a1',{L(7.2,s)},0.35); draw(tl,'#s2-a2',{L(7.4,s)},0.35);
pop(tl,'#s2-l1',{L(7.3,s)}); pop(tl,'#s2-l2',{L(7.5,s)});
focus(tl,'#s2-key',{L(7.6,s)});
'''
scene("s2", s, 8.6, body, "", js)

# ---------------- S3 shiny / rough 8.6 -> 14.08 ----------------
s = 8.6
spark = lambda x, y, r, i: f'<path id="s3-sp{i}" class="s3-sp" d="M{x},{y-r} L{x+r*0.25},{y-r*0.25} L{x+r},{y} L{x+r*0.25},{y+r*0.25} L{x},{y+r} L{x-r*0.25},{y+r*0.25} L{x-r},{y} L{x-r*0.25},{y-r*0.25} Z" fill="{C}"/>'
body = f'''
{chalk_filter("s3-chalk")}
<img id="s3-ball" class="abs" src="assets/img/ball.png" style="left:290px;top:470px;width:500px;height:516px"/>
<svg class="full">
  {spark(400,600,34,1)}{spark(350,700,22,2)}{spark(445,820,26,3)}
  <g filter="url(#s3-chalk)">
    <g id="s3-rag"><rect x="250" y="620" width="190" height="120" rx="26" class="ch" fill="#2B4D3F"/>
      <path d="M275,650 L415,650 M275,680 L415,680 M275,710 L415,710" class="ch" style="stroke-width:4;opacity:.6"/></g>
    <path id="s3-scr" d="M650,600 l38,22 M680,660 l44,14 M640,720 l52,30 M700,780 l30,24 M655,840 l40,10 M710,700 l22,30" class="ch" style="stroke-width:5"/>
  </g>
</svg>
{text("s3-shine", "চকচকে", 260, 400, 110, "y")}
{text("s3-rough", "রুক্ষ", 800, 400, 120, "y")}
{text("s3-rub", "ঘষে ঘষে", 540, 1040, 64, "", 700)}
'''
js = f'''
tl.fromTo('#s3-ball',{{scale:0.85,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:'power3.out'}},0.05);
tl.set('.s3-sp',{{opacity:0,scale:0,transformOrigin:'50% 50%'}},0);
tl.fromTo('#s3-rag',{{opacity:0,x:-120}},{{opacity:1,x:0,duration:0.25}},{L(9.6,s)});
tl.to('#s3-rag',{{x:60,duration:0.17,yoyo:true,repeat:5,ease:'sine.inOut'}},{L(10.1,s)});
tl.to('#s3-rag',{{opacity:0,x:-160,duration:0.25}},{L(11.15,s)});
pop(tl,'#s3-rub',{L(10.1,s)}); tl.to('#s3-rub',{{opacity:0,duration:0.2}},{L(11.3,s)});
tl.to('.s3-sp',{{opacity:1,scale:1,duration:0.3,stagger:0.12,ease:'back.out(3)'}},{L(10.9,s)});
tl.to('.s3-sp',{{rotation:45,duration:1.4,ease:'sine.inOut'}},{L(11.3,s)});
focus(tl,'#s3-shine',{L(10.88,s)});
draw(tl,'#s3-scr',{L(12.6,s)},0.5);
focus(tl,'#s3-rough',{L(12.76,s)});
'''
scene("s3", s, 14.08, body, "", js)

# ---------------- S4 seam 14.08 -> 17.12 ----------------
s = 14.08
body = f'''
{chalk_filter("s4-chalk")}
<div id="s4-zoom" class="abs" style="left:0;top:0;width:{W}px;height:{H}px">
  <img id="s4-ball" class="abs" src="assets/img/ball.png" style="left:290px;top:430px;width:500px;height:516px"/>
</div>
<svg class="full"><g filter="url(#s4-chalk)">
  <path id="s4-line" d="M572,330 C600,500 600,860 572,1030" class="chy" style="stroke-width:11"/>
  <path id="s4-arr" d="M240,610 Q350,560 470,640 M432,606 L472,642 L424,658" class="ch"/>
</g></svg>
{text("s4-sel", "উঁচু সেলাই", 770, 370, 70, "", 700)}
{text("s4-key", "সিম", 220, 520, 190, "y")}
'''
js = f'''
tl.fromTo('#s4-ball',{{opacity:0,scale:0.9}},{{opacity:1,scale:1,duration:0.3}},0.03);
tl.fromTo('#s4-zoom',{{scale:1}},{{scale:1.55,transformOrigin:'572px 690px',duration:1.0,ease:'power2.inOut'}},{L(14.4,s)});
draw(tl,'#s4-line',{L(15.04,s)},0.6);
pop(tl,'#s4-sel',{L(15.04,s)});
focus(tl,'#s4-key',{L(16.24,s)});
draw(tl,'#s4-arr',{L(16.3,s)},0.3);
'''
scene("s4", s, 17.12, body, "", js)

# ---------------- S5 tilted seam 17.12 -> 20.12 ----------------
s = 17.12
body = f'''
{chalk_filter("s5-chalk")}
<svg class="full"><g filter="url(#s5-chalk)">
  <path id="s5-ref" d="M540,360 L540,1030" class="ch" style="stroke-width:5;stroke-dasharray:6 20;opacity:.6"/>
  <path id="s5-arc" d="M540,420 A270,270 0 0 1 640,440" class="chy"/>
</g></svg>
<img id="s5-ball" class="abs" src="assets/img/ball.png" style="left:290px;top:440px;width:500px;height:516px"/>
{text("s5-key", "বাঁকা", 800, 380, 140, "y")}
{text("s5-l", "সিম", 300, 380, 80, "", 700)}
'''
js = f'''
tl.fromTo('#s5-ball',{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.3}},0.03);
pop(tl,'#s5-l',0.3);
tl.fromTo('#s5-ball',{{rotation:-2}},{{rotation:20,transformOrigin:'50% 50%',duration:0.5,ease:'back.out(1.8)'}},{L(18.6,s)});
draw(tl,'#s5-arc',{L(18.7,s)},0.35);
focus(tl,'#s5-key',{L(18.667,s)});
'''
scene("s5", s, 20.12, body, "", js)

# ---------------- S6-S9 airflow diagram 20.12 -> 36.507 ----------------
s = 20.12
cx, cy, r = 540, 660, 140
# seam tilted 20deg clockwise (top end leaning right) -> rough side is right
body = f'''
{chalk_filter("d-chalk")}
<svg class="full"><g filter="url(#d-chalk)">
  <defs><clipPath id="d-right"><rect x="{cx}" y="{cy-r-10}" width="{r+10}" height="{2*r+20}"/></clipPath></defs>
  <g id="d-ballg">
    <circle id="d-ball" cx="{cx}" cy="{cy}" r="{r}" fill="#7E1A1A" stroke="{C}" stroke-width="7"/>
    <path d="M{cx-95},{cy-70} A115,115 0 0 1 {cx-30},{cy-112}" stroke="#FFFFFF" stroke-width="12" fill="none" stroke-linecap="round" opacity=".85"/>
    <g clip-path="url(#d-right)" opacity=".7">
      <path d="M560,540 l30,26 M610,560 l34,22 M650,600 l26,30 M590,640 l40,20 M640,690 l30,26 M580,730 l36,18 M620,770 l26,22" stroke="{C}" stroke-width="5" stroke-linecap="round"/>
    </g>
    <path id="d-seam" d="M{cx+48},{cy-132} L{cx-48},{cy+132}" stroke="{C}" stroke-width="10" stroke-dasharray="6 9"/>
    <g id="d-force"><path d="M{cx},{cy} L{cx+250},{cy}" class="chy" style="stroke-width:16"/>
      <path d="M{cx+210},{cy-38} L{cx+256},{cy} L{cx+210},{cy+38}" class="chy" style="stroke-width:16"/></g>
  </g>
  <!-- symmetric flow -->
  <g id="d-symL">
    <path class="d-f d-fl" d="M440,300 C440,450 380,560 382,660 C384,760 430,860 440,1040"/>
    <path class="d-f d-fl" d="M330,300 C330,470 290,580 292,660 C294,760 320,880 330,1040"/>
  </g>
  <g id="d-symR">
    <path class="d-f d-fr" d="M640,300 C640,450 700,560 698,660 C696,760 650,860 640,1040"/>
    <path class="d-f d-fr" d="M750,300 C750,470 790,580 788,660 C786,760 760,880 750,1040"/>
  </g>
  <path class="d-f" id="d-mid" d="M540,300 L540,505"/>
  <!-- shiny side separates early -->
  <g id="d-earlyL">
    <path class="d-f2" d="M440,300 C440,450 380,560 382,655 C384,760 345,880 300,1040"/>
    <path class="d-f2" d="M330,300 C330,470 290,580 280,660 C270,780 240,900 210,1040"/>
    <circle cx="392" cy="650" r="14" fill="{Y}"/>
  </g>
  <!-- rough side: turbulent, hugs longer -->
  <g id="d-lateR">
    <path class="d-f2" d="M640,300 C640,450 700,560 696,640 C700,680 682,700 690,730 C680,760 660,770 650,790 C630,820 560,840 500,900 C450,950 420,990 400,1040"/>
    <path class="d-f2" d="M750,300 C750,470 800,590 790,670 C790,760 740,830 680,880 C620,930 560,980 520,1040"/>
    <path d="M700,600 q16,-12 20,8 q-4,18 -20,6 M708,690 q16,-10 18,10 q-6,16 -20,4 M686,760 q14,-12 20,6 q-4,16 -18,6" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>
    <circle cx="648" cy="770" r="14" fill="{Y}"/>
  </g>
  <!-- wake arrow towards shiny side -->
  <g id="d-wake"><path d="M520,830 C480,900 430,950 380,1000" class="ch" style="stroke-width:14"/>
    <path d="M372,945 L374,1008 L436,1000" class="ch" style="stroke-width:14"/></g>
</g></svg>
{text("d-air", "বাতাস", 540, 370, 120, "y")}
{text("d-shL", "চকচকে", 190, 580, 62, "", 700)}
{text("d-rgL", "রুক্ষ", 870, 580, 62, "", 700)}
{text("d-early", "তাড়াতাড়ি ছাড়ে", 250, 440, 60, "y")}
{text("d-late", "বেশিক্ষণ জড়িয়ে", 760, 440, 60, "y")}
{text("d-wakeT", "বাতাস এদিকে ঠেলা", 300, 1060, 58, "", 700)}
{text("d-opp", "উল্টো দিকে!", 540, 340, 130, "y")}
'''
css = f".d-f,.d-f2{{fill:none;stroke:{C};stroke-width:6;stroke-linecap:round;opacity:.9}} .d-f2{{stroke:{BLUE}}}"
js = f'''
tl.fromTo('#d-ballg',{{opacity:0,scale:0.6,transformOrigin:'{cx}px {cy}px'}},{{opacity:1,scale:1,duration:0.35,ease:'back.out(1.8)'}},0.02);
tl.set('#d-force',{{opacity:0}},0);
pop(tl,'#d-shL',0.3); pop(tl,'#d-rgL',0.4);
focus(tl,'#d-air',{L(20.44,s)});
draw(tl,'#d-mid',{L(20.5,s)},0.5);
draw(tl,'.d-fl',{L(20.6,s)},1.4); draw(tl,'.d-fr',{L(20.6,s)},1.4);
tl.to('#d-air',{{opacity:0,duration:0.25}},{L(22.9,s)});
// S7 shiny side leaves early
tl.to('#d-symL',{{opacity:0.15,duration:0.3}},{L(23.12,s)});
tl.to('#d-shL',{{color:'{Y}',scale:1.2,duration:0.25}},{L(23.12,s)});
tl.set('#d-earlyL circle',{{opacity:0}},0);
draw(tl,'#d-earlyL .d-f2',{L(24.3,s)},0.8);
tl.to('#d-earlyL circle',{{opacity:1,duration:0.2}},{L(24.9,s)});
focus(tl,'#d-early',{L(24.44,s)});
// S8 rough side hugs longer
tl.to('#d-shL',{{color:'{C}',scale:1,duration:0.25}},{L(26.04,s)});
tl.to('#d-early',{{opacity:0,duration:0.25}},{L(26.04,s)});
tl.to('#d-symR',{{opacity:0.15,duration:0.3}},{L(26.04,s)});
tl.to('#d-rgL',{{color:'{Y}',scale:1.2,duration:0.25}},{L(26.04,s)});
tl.set('#d-lateR circle, #d-lateR path:not(.d-f2)',{{opacity:0}},0);
draw(tl,'#d-lateR .d-f2',{L(27.3,s)},1.3);
tl.to('#d-lateR path:not(.d-f2)',{{opacity:1,duration:0.3}},{L(27.32,s)});
tl.to('#d-lateR circle',{{opacity:1,duration:0.2}},{L(28.8,s)});
focus(tl,'#d-late',{L(28.613,s)});
// S9 wake + force
tl.to('#d-late',{{opacity:0,duration:0.25}},{L(30.24,s)});
tl.to('#d-rgL',{{color:'{C}',scale:1,duration:0.25}},{L(30.24,s)});
draw(tl,'#d-wake path',{L(30.6,s)},0.8);
pop(tl,'#d-wakeT',{L(31.56,s)});
tl.to('#d-wake',{{x:-14,y:10,duration:0.2,yoyo:true,repeat:3}},{L(32.4,s)});
tl.to('#d-force',{{opacity:1,duration:0.2}},{L(33.3,s)});
tl.fromTo('#d-force',{{scaleX:0,transformOrigin:'{cx}px {cy}px'}},{{scaleX:1,duration:0.35,ease:'back.out(2)'}},{L(33.3,s)});
tl.to('#d-ballg',{{x:110,duration:1.0,ease:'power2.inOut'}},{L(33.44,s)});
tl.to('#d-symL,#d-symR,#d-mid,#d-earlyL,#d-lateR,#d-wake,#d-wakeT,#d-shL',{{opacity:0.15,duration:0.3}},{L(34.2,s)});
focus(tl,'#d-opp',{L(34.24,s)});
tl.to('#d-rgL',{{color:'{Y}',scale:1.3,duration:0.3,ease:'back.out(2)'}},{L(35.12,s)});
'''
scene("diag", s, 36.507, body, css, js)

# ---------------- S10 boat 36.507 -> 41.11 ----------------
s = 36.507
body = f'''
{chalk_filter("s10-chalk")}
<svg class="full"><g filter="url(#s10-chalk)">
  <g id="s10-boat">
    <path d="M290,760 Q540,900 800,740 L760,780 Q540,880 330,790 Z" fill="#6B4A2E" stroke="{C}" stroke-width="7" stroke-linejoin="round"/>
    <path d="M310,770 Q540,850 780,755" class="ch" style="stroke-width:4;opacity:.6"/>
    {face("s10m", 520, 560, 44)}
    <path d="M520,604 L520,720 M520,720 L490,790 M520,720 L552,790" class="ch"/>
    <g id="s10-oar"><path d="M520,650 L340,880" stroke="#C99A62" stroke-width="12" stroke-linecap="round"/>
      <path d="M520,650 L450,640" class="ch"/><ellipse cx="335" cy="890" rx="16" ry="34" fill="#C99A62" transform="rotate(38 335 890)"/></g>
  </g>
  <g id="s10-water">
    <path d="M120,850 q40,-22 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" stroke="{BLUE}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M160,920 q40,-22 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" stroke="{BLUE}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>
    <path d="M200,990 q40,-22 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" stroke="{BLUE}" stroke-width="5" fill="none" stroke-linecap="round" opacity=".5"/>
  </g>
  <g id="s10-wa"><path d="M300,1010 L130,1010" stroke="{BLUE}" stroke-width="14" stroke-linecap="round"/>
    <path d="M175,972 L125,1010 L175,1048" stroke="{BLUE}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g id="s10-ba"><path d="M720,640 L900,640" class="chy" style="stroke-width:14"/>
    <path d="M856,602 L906,640 L856,678" class="chy" style="stroke-width:14"/></g>
</g></svg>
{text("s10-key", "নৌকা", 540, 370, 150, "y")}
{text("s10-wt", "পানি পেছনে", 260, 1070, 56, "", 700, f"color:{BLUE}")}
{text("s10-bt", "নৌকা সামনে", 780, 470, 58, "y", 700)}
'''
js = f'''
tl.fromTo('#s10-boat,#s10-water',{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.35,stagger:0.05}},0.02);
focus(tl,'#s10-key',{L(36.76,s)});
tl.to('#s10-water',{{x:-30,duration:4.4,ease:'none'}},0.1);
blink(tl,'#s10m-eyes',1.0); blink(tl,'#s10m-eyes',3.0);
tl.fromTo('#s10-oar',{{rotation:-12,svgOrigin:'520 650'}},{{rotation:18,svgOrigin:'520 650',duration:0.9,ease:'power2.inOut'}},{L(37.84,s)});
tl.to('#s10-oar',{{rotation:-12,svgOrigin:'520 650',duration:0.5}},{L(38.9,s)});
tl.to('#s10-oar',{{rotation:18,svgOrigin:'520 650',duration:0.6}},{L(39.5,s)});
tl.set('#s10-wa,#s10-ba',{{opacity:0}},0);
tl.fromTo('#s10-wa',{{opacity:0,x:80}},{{opacity:1,x:0,duration:0.35,ease:'power3.out'}},{L(38.853,s)});
pop(tl,'#s10-wt',{L(39.0,s)});
tl.to('#s10-boat',{{x:110,duration:1.1,ease:'power2.inOut'}},{L(39.7,s)});
tl.fromTo('#s10-ba',{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.3,ease:'power3.out'}},{L(40.2,s)});
pop(tl,'#s10-bt',{L(40.2,s)});
'''
scene("boat", s, 41.11, body, "", js)

# ---------------- S11 reverse swing 41.11 -> 47.829 ----------------
s = 41.11
body = f'''
{chalk_filter("s11-chalk")}
<svg class="full"><g filter="url(#s11-chalk)">
  <g id="s11-speed"><path d="M150,520 L330,520 M120,600 L300,600 M160,680 L320,680 M760,540 L930,540 M780,640 L940,640" class="ch" style="stroke-width:6;opacity:.75"/></g>
  <path id="s11-ghost" d="M540,1020 C540,800 545,690 560,620 C580,540 610,500 650,470" class="ch" style="stroke-width:5;stroke-dasharray:6 16;opacity:.45"/>
  <path id="s11-path" d="M540,1020 C540,800 535,690 520,620 C500,540 470,500 430,470" class="chy"/>
</g></svg>
<img id="s11-ball" class="abs" src="assets/img/ball_old.png" style="left:340px;top:420px;width:400px;height:413px"/>
{text("s11-old", "পুরনো বল", 540, 340, 110)}
{text("s11-fast", "খুব জোরে!", 540, 900, 80, "y")}
{text("s11-new", "নতুন বল", 760, 540, 46, "", 700, "opacity:.7")}
{text("s11-shine", "চকচকে দিকে", 300, 400, 72, "y")}
{text("s11-key", "রিভার্স সুইং", 540, 760, 150, "y")}
'''
js = f'''
focus(tl,'#s11-old',{L(41.32,s)});
tl.fromTo('#s11-ball',{{opacity:0,scale:0.5,rotation:-40}},{{opacity:1,scale:1,rotation:0,duration:0.4,ease:'back.out(1.6)'}},{L(41.32,s)});
draw(tl,'#s11-speed path',{L(42.3,s)},0.3);
tl.fromTo('#s11-ball',{{x:0}},{{x:12,duration:0.05,yoyo:true,repeat:7}},{L(42.4,s)});
pop(tl,'#s11-fast',{L(42.44,s)});
tl.to('#s11-old,#s11-fast,#s11-speed',{{opacity:0,duration:0.2}},{L(42.85,s)});
tl.to('#s11-ball',{{x:0,y:520,scale:0.3,rotation:180,duration:0.3,ease:'power2.in'}},{L(42.9,s)});
tl.set('#s11-ghost',{{opacity:0}},0);
tl.to('#s11-ghost',{{opacity:0.45,duration:0.3}},{L(43.1,s)});
pop(tl,'#s11-new',{L(43.2,s)});
draw(tl,'#s11-path',{L(43.2,s)},1.7);
tl.to('#s11-ball',{{y:300,duration:0.75,ease:'none'}},{L(43.2,s)});
tl.to('#s11-ball',{{x:-30,y:120,duration:0.4,ease:'none'}},{L(43.95,s)});
tl.to('#s11-ball',{{x:-110,y:-30,duration:0.55,ease:'power1.out'}},{L(44.35,s)});
focus(tl,'#s11-shine',{L(44.76,s)});
tl.to('#s11-path,#s11-ghost,#s11-new,#s11-ball',{{opacity:0.2,duration:0.3}},{L(46.4,s)});
tl.fromTo('#s11-key',{{opacity:0,scale:0.3,rotation:-6}},{{opacity:1,scale:1,rotation:-3,duration:0.4,ease:'back.out(2.4)'}},{L(46.72,s)});
'''
scene("rev", s, 47.829, body, "", js)

# ---------------- S12 summary 47.829 -> 50.88 ----------------
s = 47.829
body = f'''
{chalk_filter("s12-chalk")}
{text("s12-sw", "সুইং", 540, 400, 110)}
{text("s12-jadu", "জাদু", 540, 600, 170)}
<svg class="full"><g filter="url(#s12-chalk)">
  <path id="s12-strike" d="M370,620 L720,580" class="chy" style="stroke-width:16"/>
  <path id="s12-w1" d="M150,780 q60,-40 120,0 t120,0" class="ch" style="stroke-width:6;opacity:.8"/>
  <path id="s12-w2" d="M690,940 q60,-40 120,0 t120,0" class="ch" style="stroke-width:6;opacity:.8"/>
</g></svg>
{text("s12-na", "না!", 820, 520, 90, "y")}
{text("s12-key", "বাতাসের খেলা", 540, 850, 130, "y")}
'''
js = f'''
focus(tl,'#s12-sw',{L(48.08,s)});
focus(tl,'#s12-jadu',{L(48.64,s)});
draw(tl,'#s12-strike',{L(49.04,s)},0.3);
pop(tl,'#s12-na',{L(49.04,s)});
tl.to('#s12-jadu',{{opacity:0.4,duration:0.3}},{L(49.3,s)});
focus(tl,'#s12-key',{L(49.6,s)});
draw(tl,'#s12-w1',{L(49.7,s)},0.5); draw(tl,'#s12-w2',{L(49.9,s)},0.5);
'''
scene("sum", s, 50.88, body, "", js)

# ---------------- S13 follow card 50.88 -> 57.6 ----------------
s = 50.88
ic = json.load(open(os.path.join(BASE, "icons.json")))
fb = f'<svg viewBox="0 0 24 24" class="ico"><circle cx="12" cy="12" r="11.6" fill="#FFFFFF"/><path fill="#{ic["siFacebook"]["hex"]}" d="{ic["siFacebook"]["path"]}"/></svg>'
ig = (f'<svg viewBox="0 0 24 24" class="ico"><defs><radialGradient id="f-igg" cx="30%" cy="107%" r="150%">'
      f'<stop offset="0" stop-color="#fdf497"/><stop offset=".05" stop-color="#fdf497"/><stop offset=".45" stop-color="#fd5949"/>'
      f'<stop offset=".6" stop-color="#d6249f"/><stop offset=".9" stop-color="#285AEB"/></radialGradient></defs>'
      f'<path fill="url(#f-igg)" d="{ic["siInstagram"]["path"]}"/></svg>')
yt = f'<svg viewBox="0 0 24 24" class="ico"><rect x="5" y="6" width="14" height="12" fill="#FFFFFF"/><path fill="#{ic["siYoutube"]["hex"]}" d="{ic["siYoutube"]["path"]}"/></svg>'
body = f'''
<div class="abs" style="inset:0;background:#000"></div>
<div id="f-q" class="t" style="left:540px;top:330px;transform:translate(-50%,-50%);font-size:58px;line-height:1.25;white-space:normal;width:900px;color:#E9E9E9">তোমার প্রিয় সুইং বোলার কে?<br/><span class="y">কমেন্টে লেখো</span></div>
<div id="f-ph" class="abs" style="left:395px;top:420px;width:290px;height:290px">
  <div class="abs" style="inset:0;border-radius:50%;border:12px solid #FF2D55;transform:translate(-9px,0)"></div>
  <div class="abs" style="inset:0;border-radius:50%;border:12px solid #22D3EE;transform:translate(9px,0)"></div>
  <div class="abs" style="inset:0;border-radius:50%;border:10px solid #fff;overflow:hidden"><img src="assets/img/profile_photo.jpg" style="width:100%;height:100%;object-fit:cover"/></div>
</div>
<div id="f-logo" class="abs" style="left:385px;top:735px;width:310px;height:116px">
  <img src="assets/img/logo_jr_crop.png" style="width:100%;height:100%"/>
</div>
<div id="f-ids" class="abs" style="left:0;top:872px;width:{W}px;text-align:center;font-weight:500;font-size:36px;color:#D6D6D6;line-height:1.6">
  <span class="idi">{fb} Abdur Rahman</span><span class="idi">{ig} @ramirez.jr77</span><br/><span class="idi">{yt} @AR_RAMIREZ7</span>
</div>
<div id="f-btn" class="abs" style="left:330px;top:1000px;width:420px;height:104px">
  <div class="abs" style="inset:0;border-radius:60px;background:#FF2D55;transform:translate(-8px,0)"></div>
  <div class="abs" style="inset:0;border-radius:60px;background:#22D3EE;transform:translate(8px,0)"></div>
  <div id="f-btnin" class="abs" style="inset:0;border-radius:60px;background:#fff;color:#000;font-weight:800;font-size:58px;display:flex;align-items:center;justify-content:center">+ ফলো করো</div>
</div>
<svg id="f-cur" class="abs" viewBox="0 0 24 24" style="left:660px;top:1050px;width:70px;height:70px"><path d="M3,2 L3,20 L8,15 L11.5,22 L14.5,20.5 L11,14 L18,14 Z" fill="#fff" stroke="#000" stroke-width="1.5" stroke-linejoin="round"/></svg>
'''
css = """.ico{width:38px;height:38px;vertical-align:-8px;margin-right:8px}.idi{display:inline-block;margin:0 18px}"""
js = f'''
tl.fromTo('#f-q',{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3}},0.05);
tl.fromTo('#f-ph',{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.4,ease:'back.out(1.8)'}},0.6);
tl.set('#f-logo',{{opacity:0}},0);
tl.set('#f-logo',{{opacity:1,x:-18,clipPath:'inset(0 0 60% 0)'}},1.3);
tl.set('#f-logo',{{x:14,clipPath:'inset(40% 0 0 0)'}},1.38);
tl.set('#f-logo',{{x:-8,clipPath:'inset(20% 0 30% 0)'}},1.46);
tl.set('#f-logo',{{x:6,clipPath:'inset(0 0 0 0)'}},1.54);
tl.set('#f-logo',{{x:0}},1.66);
tl.fromTo('#f-ids',{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.35}},2.0);
tl.fromTo('#f-btn',{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.4,ease:'back.out(2)'}},3.3);
tl.fromTo('#f-cur',{{opacity:0,x:220,y:200}},{{opacity:1,x:0,y:0,duration:0.7,ease:'power2.out'}},{L(55.3,s)});
tl.to('#f-cur',{{scale:0.8,duration:0.08,yoyo:true,repeat:1}},{L(56.24,s)});
tl.to('#f-btn',{{scale:0.92,duration:0.08,yoyo:true,repeat:1}},{L(56.24,s)});
tl.to('#f-btnin',{{background:'#FFE27A',duration:0.15}},{L(56.3,s)});
'''
scene("follow", s, TOTAL, body, css, js)


# ---------------- captions ----------------
def caption_groups():
    groups, i = [], 0
    for line in sub_lines:
        toks = line.split()
        chunk = []
        for t in toks:
            chunk.append(t)
            if len(chunk) >= 3 or re.search(r"[,!?।:]$", t):
                groups.append(chunk); chunk = []
        if chunk:
            groups.append(chunk)
    out, k = [], 0
    for g in groups:
        ws = words[k:k + len(g)]
        out.append(list(zip(g, ws)))
        k += len(g)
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
        cap_js.append(f"tl.set('#cw{gi}_{wi}',{{color:'{Y}'}},{w['start']});")
        nxt = g[wi + 1][1]["start"] if wi + 1 < len(g) else en - 0.01
        cap_js.append(f"tl.set('#cw{gi}_{wi}',{{color:'{C}'}},{round(nxt,3)});")

captions = f'''<template>
<style>{FONT}
#root{{position:absolute;inset:0;font-family:'Baloo Da 2',sans-serif}}
.cg{{position:absolute;left:0;width:{W}px;bottom:606px;display:flex;justify-content:center}}
.cgi{{max-width:820px;text-align:center;font-weight:700;font-size:100px;line-height:1.18;color:{C};
  text-shadow:0 5px 0 rgba(0,0,0,.45),0 0 24px rgba(0,0,0,.35)}}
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

for (id_, st, dur, body, css, js) in scenes:
    html = f'''<template>
<style>{FONT}{COMMON_CSS}{css}</style>
<div id="root" data-composition-id="{id_}" data-width="{W}" data-height="{H}">
<div id="{id_}-wrap" class="wrap">
{body}
</div>
</div>
<script>
(function(){{
const tl = gsap.timeline({{paused:true}});
{JS_HELPERS}
{'' if id_=='s1' else f"sceneIn(tl,'{id_}');"}
{js}
sceneOut(tl,'{id_}',{dur});
window.__timelines["{id_}"] = tl;
}})();
</script>
</template>'''
    open(os.path.join(HF, "compositions", f"{id_}.html"), "w").write(html)

# ---------------- sfx ----------------
sfx = []
for (id_, st, dur, *_ ) in scenes[1:]:
    sfx.append(("whoosh", round(st - 0.12, 2), 0.55))
pops = [3.52, 4.4, 5.16, 7.6, 10.88, 12.76, 16.24, 18.667, 24.44, 28.613, 34.24, 36.76, 42.44, 44.76, 46.72, 49.6, 51.48, 54.18]
for p in pops: sfx.append(("pop", p, 0.6))
for t in [1.24]: sfx.append(("whoosh", t, 0.5))
for t in [10.1, 10.44, 10.78]: sfx.append(("tick", t, 0.5))
sfx.append(("tick", 49.04, 0.8)); sfx.append(("tick", 57.12, 0.9))
sfx.append(("splash", 38.85, 0.6))
sfx.sort(key=lambda x: x[1])
DUR={'whoosh':0.5,'pop':0.18,'tick':0.05,'splash':0.5}
sfx_html = "\n".join(
    f'<audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{DUR[n]}" data-track-index="{11 + (i % 2)}" data-volume="{v}"></audio>'
    for i, (n, t, v) in enumerate(sfx))

hosts = "\n".join(
    f'<div id="{id_}" data-composition-id="{id_}" data-composition-src="compositions/{id_}.html" data-start="{st}" data-duration="{dur}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>'
    for (id_, st, dur, *_ ) in scenes)

noise = ("data:image/svg+xml;utf8," +
         "<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.75' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)' opacity='.35'/></svg>")

index = f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<script src="assets/lib/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#1F3B2F; }}
#root {{ width:100%; height:100%; position:relative; }}
#bg {{ position:absolute; inset:0; background-color:#1F3B2F;
  background-image: radial-gradient(ellipse at 30% 20%, rgba(255,255,255,.06), transparent 55%),
    radial-gradient(ellipse at 75% 80%, rgba(255,255,255,.05), transparent 50%), url("{noise}");
  background-size: cover, cover, 400px 400px; z-index:0; }}
#wm {{ position:absolute; left:46px; top:282px; width:100px; height:38px; z-index:20; }}
#wm {{ background:url('assets/img/logo_jr_alpha.png') center/contain no-repeat; opacity:.55; }}
#progbar {{ position:absolute; left:0; bottom:0; width:{W}px; height:12px; z-index:20; background:#FFE27A; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
<div id="bg" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0"></div>
{hosts}
<div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:10"></div>
<div id="wm" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="4"></div>
<div id="progbar" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="5"></div>
<audio id="voice" class="clip" src="assets/voice.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>
{sfx_html}
</div>
<script>
const tl = gsap.timeline({{ paused:true }});
tl.to('#wm', {{ opacity:0, duration:0.2 }}, 50.8);
tl.fromTo('#progbar', {{ scaleX:0, transformOrigin:'0% 50%' }}, {{ scaleX:1, duration:{TOTAL}, ease:'none' }}, 0);
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
open(os.path.join(HF, "index.html"), "w").write(index)
print("scenes", [(a, b, c) for a, b, c, *_ in scenes]); print("caption groups", len(cg)); print("sfx", len(sfx))
