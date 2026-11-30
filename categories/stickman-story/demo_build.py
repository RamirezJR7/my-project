#!/usr/bin/env python3
"""Stickman story demo (9:16) -> HyperFrames project in scratchpad/demo."""
import os
OUT = os.environ.get("OUT", "demo")
W, H, DUR = 1080, 1920, 12.0
INK = "#15131c"

FONTS = """@font-face{font-family:'Baloo Da 2';font-weight:800;src:url('assets/fonts/baloo-da-2-bengali-800-normal.woff2') format('woff2');unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC}
@font-face{font-family:'Baloo Da 2';font-weight:800;src:url('assets/fonts/baloo-da-2-latin-800-normal.woff2') format('woff2')}"""

DEFS = f"""<defs>
<radialGradient id="P-skin" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#F2F2F2"/><stop offset="1" stop-color="#C9CCD3"/></radialGradient>
<linearGradient id="P-shirt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7DB8F2"/><stop offset="1" stop-color="#3F7FD0"/></linearGradient>
<linearGradient id="P-suit" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34407A"/><stop offset="1" stop-color="#1B2148"/></linearGradient>
<pattern id="P-brick" width="140" height="56" patternUnits="userSpaceOnUse"><rect width="140" height="56" fill="#8CC79A"/><path d="M0 0H140M0 28H140M0 56H140M35 0V28M105 0V28M70 28V56M0 28V56M140 28V56" stroke="#6FAE80" stroke-width="4"/></pattern>
<pattern id="P-brickL" width="120" height="56" patternUnits="userSpaceOnUse" patternTransform="skewY(42)"><rect width="120" height="56" fill="#77B488"/><path d="M0 0H120M0 28H120M30 0V28M90 0V28M60 28V56" stroke="#5E9A70" stroke-width="4"/></pattern>
<pattern id="P-tile" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="#2D4FD0"/><path d="M0 0H120M0 0V120" stroke="#2440B4" stroke-width="5"/></pattern>
<pattern id="P-ceil" width="160" height="90" patternUnits="userSpaceOnUse"><rect width="160" height="90" fill="#EEF1F7"/><path d="M0 0H160M0 0V90" stroke="#C9CFDC" stroke-width="4"/></pattern>
<pattern id="P-wood" width="90" height="400" patternUnits="userSpaceOnUse"><rect width="90" height="400" fill="#7A3E1E"/><path d="M0 0V400" stroke="#5A2A12" stroke-width="6"/><path d="M40 0 Q50 200 38 400" stroke="#8B4A25" stroke-width="3" fill="none"/></pattern>
<radialGradient id="P-vig" cx="50%" cy="45%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#06102e" stop-opacity=".55"/></radialGradient>
<radialGradient id="P-lamp" cx="50%" cy="20%" r="70%"><stop offset="0" stop-color="#FFE3A3" stop-opacity=".9"/><stop offset="1" stop-color="#FFE3A3" stop-opacity="0"/></radialGradient>
<radialGradient id="P-btn" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#FF8A80"/><stop offset=".6" stop-color="#E01818"/><stop offset="1" stop-color="#8E0606"/></radialGradient>
</defs>"""


def man(pid, kind="worker"):
    """Stickman rig in local coords: feet at (0,0), head centre (0,-420)."""
    s = f'stroke="{INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'
    if kind == "worker":
        body_fill, hair = "url(#P-shirt)", f'<path d="M-97,-425 Q-98,-530 0,-528 Q98,-530 97,-438 Q70,-480 10,-478 Q-40,-484 -97,-425Z" fill="{INK}"/>'
        tie = '<rect x="-14" y="-300" width="28" height="40" rx="6" fill="#fff" stroke="#15131c" stroke-width="5"/>'
    else:
        body_fill = "url(#P-suit)"
        hair = (f'<path d="M-96,-400 Q-104,-470 -70,-492 L-60,-470 Q-80,-450 -82,-400Z" fill="#B9BCC6" {s}/>'
                f'<path d="M96,-400 Q104,-470 70,-492 L60,-470 Q80,-450 82,-400Z" fill="#B9BCC6" {s}/>'
                f'<path d="M-55,-500 Q0,-530 55,-500" fill="none" stroke="#B9BCC6" stroke-width="16" stroke-linecap="round"/>')
        tie = (f'<path d="M-8,-318 L8,-318 L14,-240 L0,-218 L-14,-240Z" fill="#E3262B" stroke="{INK}" stroke-width="5"/>'
               f'<path d="M-30,-322 L0,-290 L30,-322" fill="#fff" stroke="{INK}" stroke-width="5"/>')
    return f'''<g id="{pid}">
  <ellipse cx="0" cy="4" rx="80" ry="14" fill="#000" opacity=".22"/>
  <path id="{pid}-legL" d="M-24,-150 L-30,-8" fill="none" {s} stroke-width="11"/>
  <path id="{pid}-legR" d="M24,-150 L30,-8" fill="none" {s} stroke-width="11"/>
  <ellipse cx="-38" cy="-6" rx="24" ry="12" fill="#5A3A22" {s} stroke-width="6"/>
  <ellipse cx="38" cy="-6" rx="24" ry="12" fill="#5A3A22" {s} stroke-width="6"/>
  <path d="M-55,-325 Q-80,-318 -80,-250 L-76,-150 Q0,-134 76,-150 L80,-250 Q80,-318 55,-325Z" fill="{body_fill}" {s}/>
  <path d="M-40,-300 Q-50,-230 -44,-160" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="6"/>
  {tie}
  <g id="{pid}-armL"><path d="M-62,-305 Q-100,-250 -78,-195" fill="none" {s} stroke-width="11"/><circle cx="-78" cy="-192" r="14" fill="url(#P-skin)" {s} stroke-width="6"/></g>
  <g id="{pid}-armR"><path d="M62,-305 Q100,-250 78,-195" fill="none" {s} stroke-width="11"/><circle cx="78" cy="-192" r="14" fill="url(#P-skin)" {s} stroke-width="6"/></g>
  <g id="{pid}-head">
    <circle cx="0" cy="-420" r="98" fill="url(#P-skin)" {s}/>
    <path d="M-60,-470 Q-40,-500 -5,-505" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="9" stroke-linecap="round"/>
    {hair}
    <g id="{pid}-eyeL"><ellipse id="{pid}-ewL" cx="-36" cy="-422" rx="23" ry="27" fill="#fff" {s} stroke-width="6"/><circle id="{pid}-pL" cx="-34" cy="-420" r="10" fill="{INK}"/></g>
    <g id="{pid}-eyeR"><ellipse id="{pid}-ewR" cx="36" cy="-422" rx="23" ry="27" fill="#fff" {s} stroke-width="6"/><circle id="{pid}-pR" cx="38" cy="-420" r="10" fill="{INK}"/></g>
    <path id="{pid}-smile" d="M-30,-368 Q0,-346 30,-368" fill="none" {s} stroke-width="7"/>
    <g id="{pid}-grin" opacity="0"><rect x="-46" y="-385" width="92" height="44" rx="18" fill="#fff" {s} stroke-width="6"/><path d="M-46,-363 H46 M-23,-385 V-341 M0,-385 V-341 M23,-385 V-341" stroke="{INK}" stroke-width="5"/></g>
    <path id="{pid}-fear" opacity="0" d="M-34,-360 q8.5,-10 17,0 t17,0 t17,0 t17,0" fill="none" {s} stroke-width="6"/>
    <path id="{pid}-sweat" opacity="0" d="M92,-470 q14,26 0,36 q-14,-10 0,-36Z" fill="#9FD8FF" {s} stroke-width="4"/>
  </g>
</g>'''


def room(p):
    return f'''
<polygon points="0,0 1080,0 1080,380 260,380 0,150" fill="url(#P-ceil)" stroke="{INK}" stroke-width="6"/>
<rect x="260" y="380" width="820" height="770" fill="url(#P-brick)" stroke="{INK}" stroke-width="6"/>
<polygon points="0,150 260,380 260,1150 0,1420" fill="url(#P-brickL)" stroke="{INK}" stroke-width="6"/>
<polygon points="0,1420 260,1150 1080,1150 1080,1920 0,1920" fill="url(#P-tile)" stroke="{INK}" stroke-width="6"/>
<polygon points="0,150 260,380 260,1150 0,1420" fill="#0b1a3a" opacity=".18"/>
<!-- door -->
<rect x="330" y="640" width="200" height="510" fill="#DCE7F2" stroke="{INK}" stroke-width="7"/>
<rect x="346" y="656" width="168" height="494" fill="#173070"/>
<g id="{p}-doorwrap"><rect id="{p}-door" x="346" y="656" width="168" height="494" fill="#A9C6E8" stroke="{INK}" stroke-width="6"/>
<circle cx="495" cy="910" r="9" fill="#F2C94C" stroke="{INK}" stroke-width="4"/></g>
<!-- calendar -->
<g><rect x="620" y="600" width="90" height="104" rx="6" fill="#fff" stroke="{INK}" stroke-width="5"/><rect x="620" y="600" width="90" height="30" rx="6" fill="#E3262B" stroke="{INK}" stroke-width="5"/>
<text x="665" y="680" font-family="Baloo Da 2" font-weight="800" font-size="44" text-anchor="middle" fill="{INK}">7</text></g>
<!-- clock -->
<g><circle cx="880" cy="560" r="78" fill="#fff" stroke="#C62828" stroke-width="12"/>
{''.join(f'<line x1="880" y1="{560-62}" x2="880" y2="{560-52}" stroke="{INK}" stroke-width="5" transform="rotate({i*30} 880 560)"/>' for i in range(12))}
<line id="{p}-hh" x1="880" y1="560" x2="880" y2="520" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
<line id="{p}-mh" x1="880" y1="560" x2="880" y2="500" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
<circle cx="880" cy="560" r="7" fill="{INK}"/></g>
<!-- sun beam -->
<polygon id="{p}-beam" points="1080,380 1080,700 560,1150 820,1150" fill="#FFE066" opacity=".28"/>
'''


def desk():
    return f'''<g id="desk">
<polygon points="250,1270 870,1270 960,1350 160,1350" fill="#E9ECF2" stroke="{INK}" stroke-width="7"/>
<rect x="160" y="1350" width="800" height="40" fill="#C5CBD8" stroke="{INK}" stroke-width="7"/>
<rect x="190" y="1390" width="230" height="330" fill="#B3BACB" stroke="{INK}" stroke-width="7"/>
<rect x="210" y="1420" width="190" height="80" rx="6" fill="#C9CFDC" stroke="{INK}" stroke-width="5"/>
<rect x="210" y="1520" width="190" height="80" rx="6" fill="#C9CFDC" stroke="{INK}" stroke-width="5"/>
<rect x="900" y="1390" width="40" height="330" fill="#B3BACB" stroke="{INK}" stroke-width="7"/>
<polygon points="330,1300 510,1300 500,1180 340,1180" fill="#2B2F3A" stroke="{INK}" stroke-width="6"/>
<polygon points="348,1192 492,1192 500,1288 340,1288" fill="#6FD3FF" opacity=".55"/>
<rect x="300" y="1300" width="240" height="22" rx="6" fill="#9AA2B4" stroke="{INK}" stroke-width="6"/>
<g><rect x="820" y="1220" width="58" height="66" rx="8" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M878,1238 q26,4 0,30" fill="none" stroke="{INK}" stroke-width="6"/></g>
</g>'''


def scene(cid, inner, script, bg="#2D4FD0"):
    return f'''<template>
<style>{FONTS}
#root{{position:absolute;inset:0;overflow:hidden;background:{bg}}}
svg.full{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
</style>
<div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
<svg class="full" viewBox="0 0 {W} {H}">{DEFS.replace('P-', cid + '-')}
<g id="{cid}-cam">{inner.replace('P-', cid + '-')}</g>
<rect width="{W}" height="{H}" fill="url(#{cid}-vig)"/>
<rect id="{cid}-flash" width="{W}" height="{H}" fill="#fff" opacity="0"/>
</svg>
</div>
<script>
(function(){{
const tl = gsap.timeline({{paused:true}});
const q = (s)=>'#{cid}-'+s;
function blink(id, t){{ tl.to([q(id+'-eyeL'),q(id+'-eyeR')],{{scaleY:0.1,transformOrigin:'50% 50%',duration:0.06,ease:'power1.in'}},t).to([q(id+'-eyeL'),q(id+'-eyeR')],{{scaleY:1,duration:0.09,ease:'power1.out'}},t+0.07); }}
{script}
window.__timelines["{cid}"] = tl;
}})();
</script>
</template>'''


# ---------- scene 1: routine (0 - 4.1) ----------
s1_inner = room("s1") + f'<g transform="translate(700,1420)">{man("s1-w")}</g>' + desk()
s1_js = """
tl.fromTo(q('cam'),{scale:1.18,svgOrigin:'560 1200'},{scale:1.0,svgOrigin:'560 1200',duration:4.1,ease:'power2.out'},0);
tl.to(q('mh'),{rotation:720,svgOrigin:'880 560',duration:3.6,ease:'power1.inOut'},0.2);
tl.to(q('hh'),{rotation:60,svgOrigin:'880 560',duration:3.6,ease:'power1.inOut'},0.2);
// typing: arms tilt in turns (offset, not in unison)
tl.set(q('w-armL'),{rotation:-18,svgOrigin:'-62 -305'},0); tl.set(q('w-armR'),{rotation:18,svgOrigin:'62 -305'},0);
tl.to(q('w-armL'),{rotation:-8,duration:0.12,yoyo:true,repeat:27,ease:'sine.inOut'},0.1);
tl.to(q('w-armR'),{rotation:8,duration:0.14,yoyo:true,repeat:23,ease:'sine.inOut'},0.17);
tl.to(q('w-head'),{y:4,duration:0.5,yoyo:true,repeat:7,ease:'sine.inOut'},0);
tl.set([q('w-pL'),q('w-pR')],{x:-10,y:10},0);
blink('w',1.3); blink('w',3.3);
tl.to(q('beam'),{opacity:0.4,duration:2,yoyo:true,repeat:1,ease:'sine.inOut'},0);
"""

# ---------- scene 2: boss arrives (4.1 - 8.0) ----------
s2_inner = room("s2") + f'<g transform="translate(430,1150) scale(.62)"><g id="s2-bossg">{man("s2-b","boss")}</g></g>' \
    + f'<g transform="translate(700,1420)">{man("s2-w")}</g>' + desk() \
    + '<g id="s2-shock" opacity="0" stroke="#15131c" stroke-width="8" stroke-linecap="round"><line x1="570" y1="880" x2="540" y2="840"/><line x1="610" y1="860" x2="610" y2="815"/><line x1="650" y1="880" x2="680" y2="845"/></g>'
s2_js = """
tl.fromTo(q('cam'),{scale:1.0,svgOrigin:'560 950'},{scale:1.22,svgOrigin:'560 950',duration:3.9,ease:'power1.inOut'},0);
tl.set(q('bossg'),{opacity:0},0);
tl.fromTo(q('doorwrap'),{scaleX:1,svgOrigin:'346 900'},{scaleX:0.12,svgOrigin:'346 900',duration:0.45,ease:'back.out(1.6)'},0.25);
tl.to(q('bossg'),{opacity:1,duration:0.15},0.5);
tl.fromTo(q('bossg'),{x:0},{x:-30,duration:0.9,ease:'power2.out'},0.5);
tl.to(q('b-head'),{rotation:6,svgOrigin:'0 -330',duration:0.25,yoyo:true,repeat:3,ease:'sine.inOut'},0.5);
blink('b',1.2);
// boss grins: anticipation -> squash -> grin
tl.to(q('b-head'),{scaleY:0.92,svgOrigin:'0 -330',duration:0.12,ease:'power2.in'},1.75)
  .to(q('b-head'),{scaleY:1.04,duration:0.14,ease:'power2.out'},1.87)
  .to(q('b-head'),{scaleY:1,duration:0.2,ease:'sine.out'},2.01);
tl.set(q('b-smile'),{opacity:0},1.88); tl.set(q('b-grin'),{opacity:1},1.88);
tl.to([q('b-pL'),q('b-pR')],{x:14,y:8,duration:0.2},1.9);
// worker: head turns, then fear
tl.set([q('w-pL'),q('w-pR')],{y:10},0);
tl.to(q('w-pL'),{x:-12,y:-6,duration:0.18,ease:'power2.out'},0.75);
tl.to(q('w-pR'),{x:-12,y:-6,duration:0.18,ease:'power2.out'},0.8);
tl.to(q('w-head'),{rotation:-7,svgOrigin:'0 -330',duration:0.3,ease:'back.out(2)'},0.75);
tl.to([q('w-ewL'),q('w-ewR')],{scale:1.25,transformOrigin:'50% 50%',duration:0.15,ease:'back.out(3)'},2.2);
tl.to([q('w-pL'),q('w-pR')],{scale:0.55,transformOrigin:'50% 50%',duration:0.15},2.2);
tl.set(q('w-smile'),{opacity:0},2.2); tl.set(q('w-fear'),{opacity:1},2.2);
tl.to(q('shock'),{opacity:1,duration:0.08},2.2).fromTo(q('shock'),{scale:0.6,svgOrigin:'610 870'},{scale:1.1,duration:0.25,ease:'back.out(3)'},2.2).to(q('shock'),{opacity:0,duration:0.3},2.9);
tl.to(q('w-sweat'),{opacity:1,duration:0.1},2.45).fromTo(q('w-sweat'),{y:0},{y:60,duration:1.2,ease:'power1.in'},2.45);
tl.fromTo(q('w-head'),{x:-3},{x:3,duration:0.05,yoyo:true,repeat:13,ease:'none'},2.3);
"""

# ---------- scene 3: red button (8.0 - 12.0) ----------
rays = ''.join(f'<line x1="540" y1="1500" x2="{540+520*__import__("math").cos(a*0.5236)}" y2="{1500+520*__import__("math").sin(a*0.5236)}" stroke="#FFD84D" stroke-width="18" stroke-linecap="round"/>' for a in range(12))
s3_inner = f'''<rect width="1080" height="1920" fill="url(#P-wood)"/>
<rect x="300" y="260" width="480" height="560" fill="#F3E7C8" stroke="{INK}" stroke-width="8"/>
<text x="540" y="620" font-family="Baloo Da 2" font-weight="800" font-size="300" text-anchor="middle" fill="{INK}">বস</text>
<rect width="1080" height="1920" fill="url(#P-lamp)"/>
<g transform="translate(540,1450) scale(1.9)">{man("s3-b","boss")}</g>
<polygon points="0,1380 1080,1380 1080,1920 0,1920" fill="#B5652E" stroke="{INK}" stroke-width="8"/>
<polygon points="0,1380 1080,1380 1080,1420 0,1420" fill="#D27A3C"/>
<g id="s3-rays" opacity="0">{rays}</g>
<ellipse cx="540" cy="1560" rx="190" ry="60" fill="#2B2F3A" stroke="{INK}" stroke-width="8"/>
<ellipse cx="540" cy="1545" rx="190" ry="60" fill="#3A3F4D" stroke="{INK}" stroke-width="8"/>
<g id="s3-btn"><ellipse cx="540" cy="1520" rx="120" ry="40" fill="#8E0606" stroke="{INK}" stroke-width="8"/>
<path d="M420,1520 V1480 A120,40 0 0 1 660,1480 V1520" fill="#C41212" stroke="{INK}" stroke-width="8"/>
<ellipse cx="540" cy="1480" rx="120" ry="40" fill="url(#P-btn)" stroke="{INK}" stroke-width="8"/></g>
<g id="s3-hand" opacity="0"><path d="M660,880 Q690,1200 590,1440" fill="none" stroke="#1B2148" stroke-width="70" stroke-linecap="round"/><circle cx="585" cy="1445" r="42" fill="url(#P-skin)" stroke="{INK}" stroke-width="8"/></g>'''
s3_js = """
tl.fromTo(q('cam'),{scale:1.25,svgOrigin:'540 900'},{scale:1.05,svgOrigin:'540 900',duration:1.2,ease:'power3.out'},0);
tl.set(q('b-smile'),{opacity:0},0); tl.set(q('b-grin'),{opacity:1},0);
tl.set([q('b-pL'),q('b-pR')],{y:14,x:4},0); tl.set(q('b-armR'),{opacity:0},0.9);
blink('b',0.6);
tl.to(q('hand'),{opacity:1,duration:0.1},0.9).fromTo(q('hand'),{y:-200,x:0},{y:0,x:0,duration:0.4,ease:'back.in(1.4)'},0.9);
tl.to(q('btn'),{y:26,duration:0.08,ease:'power2.in'},1.3);
tl.to(q('rays'),{opacity:1,duration:0.05},1.32).fromTo(q('rays'),{scale:0.4,svgOrigin:'540 1500'},{scale:1.25,rotation:15,duration:0.6,ease:'power3.out'},1.32).to(q('rays'),{opacity:0,duration:0.4},1.8);
tl.fromTo(q('cam'),{x:-14},{x:14,duration:0.04,yoyo:true,repeat:9,ease:'none'},1.32);
tl.to(q('flash'),{opacity:0.85,duration:0.05},1.32).to(q('flash'),{opacity:0,duration:0.35},1.4);
tl.to(q('cam'),{scale:1.55,svgOrigin:'540 1480',duration:1.7,ease:'power2.inOut'},2.2);
"""

# ---------- captions ----------
groups = [  # (start, end, [(word, t), ...])
    (0.25, 1.75, [("রোজ", 0.25), ("সকাল", 0.7), ("নয়টা,", 1.15)]),
    (1.75, 4.1, [("একই", 1.75), ("ডেস্ক,", 2.2), ("একই", 2.8), ("কাজ।", 3.2)]),
    (4.25, 5.6, [("হঠাৎ", 4.25), ("একদিন", 4.7)]),
    (5.6, 8.0, [("বস", 5.6), ("এসে", 5.95), ("হাসলেন...", 6.3)]),
    (8.2, 10.4, [("আর", 8.2), ("চাপলেন", 8.6), ("লাল", 9.2), ("বোতাম!", 9.5)]),
    (10.5, 12.0, [("তারপর?", 10.5)]),
]
cap_html, cap_js = [], []
for gi, (a, b, ws) in enumerate(groups):
    spans = "".join(f'<span id="c{gi}w{wi}" class="w">{w}</span> ' for wi, (w, t) in enumerate(ws))
    cap_html.append(f'<div id="cg{gi}" class="cg">{spans.strip()}</div>')
    cap_js.append(f"tl.set('#cg{gi}',{{opacity:1}},{a}); tl.set('#cg{gi}',{{opacity:0}},{b - 0.01});")
    for wi, (w, t) in enumerate(ws):
        cap_js.append(f"tl.fromTo('#c{gi}w{wi}',{{opacity:0,scale:0.6,y:20}},{{opacity:1,scale:1,y:0,duration:0.16,ease:'back.out(2.5)'}},{t});"
                      f"tl.set('#c{gi}w{wi}',{{color:'#FFD84D'}},{t});")
        nxt = ws[wi + 1][1] if wi + 1 < len(ws) else None
        if nxt:
            cap_js.append(f"tl.set('#c{gi}w{wi}',{{color:'#ffffff'}},{nxt});")
caps = f'''<template>
<style>{FONTS}
#root{{position:absolute;inset:0;pointer-events:none}}
.cg{{position:absolute;left:90px;right:90px;top:1150px;text-align:center;opacity:0;font-family:'Baloo Da 2',sans-serif;font-weight:800;font-size:104px;line-height:1.2;color:#fff;
 -webkit-text-stroke:14px #15131c;paint-order:stroke fill;text-shadow:0 8px 0 rgba(0,0,0,.35)}}
.w{{display:inline-block}}
</style>
<div id="root" data-composition-id="caps" data-width="{W}" data-height="{H}">
{''.join(cap_html)}
</div>
<script>
(function(){{
const tl = gsap.timeline({{paused:true}});
{chr(10).join(cap_js)}
window.__timelines["caps"] = tl;
}})();
</script>
</template>'''

scenes = [("s1", 0, 4.1, s1_inner, s1_js, "#2D4FD0"), ("s2", 4.1, 3.9, s2_inner, s2_js, "#2D4FD0"), ("s3", 8.0, 4.0, s3_inner, s3_js, "#7A3E1E")]
os.makedirs(f"{OUT}/compositions", exist_ok=True)
for cid, st, du, inner, js, bg in scenes:
    open(f"{OUT}/compositions/{cid}.html", "w").write(scene(cid, inner, js, bg))
open(f"{OUT}/compositions/caps.html", "w").write(caps)

sfx = [("whoosh", 0.0, .5, .45)] + [("tick", 0.4 + i * 0.45, .05, .35) for i in range(8)] + [
    ("whoosh", 4.05, .5, .55), ("pop", 4.35, .18, .5), ("pop", 5.98, .18, .7), ("pop", 6.3, .18, .5),
    ("whoosh", 7.95, .5, .6), ("whoosh", 8.9, .5, .4), ("splash", 9.32, .5, .55), ("pop", 9.33, .18, .8), ("whoosh", 10.2, .5, .6)]
audio = "\n".join(f'<audio id="sfx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{d}" data-track-index="{10 + i % 2}" data-volume="{v}"></audio>' for i, (n, t, d, v) in enumerate(sfx))
hosts = "\n".join(f'<div id="{c}" data-composition-id="{c}" data-composition-src="compositions/{c}.html" data-start="{st}" data-duration="{du}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>' for c, st, du, *_ in scenes)
index = f'''<!doctype html>
<html lang="bn"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="assets/lib/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}} #root{{width:100%;height:100%;position:relative}}
#wm{{position:absolute;left:46px;top:282px;width:100px;height:38px;z-index:20;background:url('assets/img/logo_jr_alpha.png') center/contain no-repeat;opacity:.6}}</style>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
{hosts}
<div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{DUR}" data-track-index="3" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:10"></div>
<div id="wm" class="clip" data-start="0" data-duration="{DUR}" data-track-index="4"></div>
{audio}
</div>
<script>window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = gsap.timeline({{paused:true}});</script>
</body></html>'''
open(f"{OUT}/index.html", "w").write(index)
print("ok")
