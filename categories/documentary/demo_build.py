#!/usr/bin/env python3
"""Documentary evidence-board demo (16:9) -> HyperFrames project (OUT env or ./doc)."""
import os, math, json
OUT = os.environ.get("OUT", "doc")
W, H, DUR = 1920, 1080, 21.0
RED, CREAM, INK, TEAL = "#D0312D", "#EAE3D2", "#34261A", "#16282A"
SEPIA = "#E2D0AC"
BN = "০১২৩৪৫৬৭৮৯"

FONTS = """@font-face{font-family:'DocSerif';font-weight:700;src:url('assets/fonts/Caladea-Bold.ttf') format('truetype')}
@font-face{font-family:'DocMono';font-weight:700;src:url('assets/fonts/FreeMonoBold.ttf') format('truetype')}
@font-face{font-family:'BnSerif';font-weight:800;src:url('assets/fonts/noto-serif-bengali-bengali-800-normal.woff2') format('woff2')}"""


# ---------- precise geometry: card-local point -> world point (card rotated about its centre) ----------
def card_anchor(card, lx, ly):
    cx, cy, w, h, rot = card
    dx, dy = lx - w / 2, ly - h / 2
    a = math.radians(rot)
    return (round(cx + dx * math.cos(a) - dy * math.sin(a), 1), round(cy + dx * math.sin(a) + dy * math.cos(a), 1))


PHOTO = (900, 700, 760, 520, -4)
MAP = (2300, 800, 1300, 900, 2)
NOTES = (1200, 1720, 900, 560, 3)
COUNT = (2380, 1800, 780, 460, -3)

MAP_PTS = {"NEW YORK": (230, 560), "SOUTHAMPTON": (1150, 330), "CHERBOURG": (1165, 405), "QUEENSTOWN": (1035, 290), "SINK": (590, 440)}
pin_photo = card_anchor(PHOTO, 380, 18)
pin_map_sink = card_anchor(MAP, *MAP_PTS["SINK"])
pin_notes = card_anchor(NOTES, 450, 16)
pin_count = card_anchor(COUNT, 390, 16)
pin_map_top = card_anchor(MAP, 650, 16)


def card_div(cid, card, inner, bg, extra=""):
    cx, cy, w, h, rot = card
    return (f'<div class="cw" style="left:{cx - w / 2}px;top:{cy - h / 2}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<div id="{cid}" class="card" style="background:{bg};{extra}">{inner}</div></div>')


# ship silhouette (illustration), used on the photo card and in the vintage insert
def ship(fill, stroke):
    funnels = "".join(f'<path d="M{x} 120 L{x + 8} 60 L{x + 40} 60 L{x + 44} 120Z" fill="{fill}" stroke="{stroke}" stroke-width="4"/>' for x in (170, 245, 320, 395))
    return (f'<g>{funnels}<path d="M40 120 L560 120 L540 190 L80 190 Z" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'
            f'<rect x="110" y="104" width="380" height="18" fill="{fill}" stroke="{stroke}" stroke-width="4"/>'
            f'<line x1="60" y1="40" x2="60" y2="120" stroke="{stroke}" stroke-width="4"/><line x1="520" y1="40" x2="520" y2="120" stroke="{stroke}" stroke-width="4"/>'
            + "".join(f'<circle cx="{x}" cy="150" r="5" fill="{SEPIA}" opacity=".6"/>' for x in range(120, 520, 32)) + '</g>')


photo_inner = f'''<svg viewBox="0 0 760 520" width="760" height="520">
<defs><linearGradient id="ph-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9B48C"/><stop offset="1" stop-color="#A88F66"/></linearGradient></defs>
<rect x="30" y="30" width="700" height="420" fill="url(#ph-sky)"/>
<rect x="30" y="330" width="700" height="120" fill="#7E6748"/>
<g transform="translate(90,170)">{ship("#3B2C1E", "#2A1E14")}</g>
<path d="M30 360 Q120 350 210 362 T390 360 T570 362 T730 358" fill="none" stroke="#5E4A33" stroke-width="4"/>
<rect x="30" y="30" width="700" height="420" fill="none" stroke="#2A1E14" stroke-width="3"/>
<text x="380" y="492" text-anchor="middle" font-family="DocMono" font-weight="700" font-size="22" fill="#5A4A36" letter-spacing="3">ILLUSTRATION · NOT A PHOTOGRAPH</text>
</svg>'''

# schematic North Atlantic map
coast_na = "M0 0 L300 0 L320 120 L280 220 L300 330 L250 430 L270 520 L210 600 L190 720 L120 900 L0 900Z"
coast_uk = "M1060 180 L1110 150 L1160 190 L1150 260 L1190 300 L1170 345 L1100 350 L1120 300 L1080 250Z"
coast_ie = "M990 230 L1040 210 L1060 260 L1030 310 L985 290Z"
coast_fr = "M1130 400 L1210 380 L1300 420 L1300 700 L1200 650 L1160 520 L1100 470Z"
grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="900" stroke="#3E5C59" stroke-width="2"/>' for x in range(100, 1300, 150)) + \
       "".join(f'<line x1="0" y1="{y}" x2="1300" y2="{y}" stroke="#3E5C59" stroke-width="2"/>' for y in range(100, 900, 150))
pts = MAP_PTS
route_done = f'M{pts["SOUTHAMPTON"][0]} {pts["SOUTHAMPTON"][1]} L{pts["CHERBOURG"][0]} {pts["CHERBOURG"][1]} L{pts["QUEENSTOWN"][0]} {pts["QUEENSTOWN"][1]} Q800 360 {pts["SINK"][0]} {pts["SINK"][1]}'
route_plan = f'M{pts["SINK"][0]} {pts["SINK"][1]} Q400 470 {pts["NEW YORK"][0]} {pts["NEW YORK"][1]}'
labels = "".join(
    f'<g id="mp-{i}" opacity="0"><circle cx="{x}" cy="{y}" r="11" fill="{RED}" stroke="#111" stroke-width="3"/>'
    f'<text x="{x + (18 if name != "SOUTHAMPTON" else -18)}" y="{y - 16 if name != "SOUTHAMPTON" else y + 40}" text-anchor="{"start" if name != "SOUTHAMPTON" else "end"}" font-family="DocMono" font-weight="700" font-size="26" fill="{CREAM}">{name}</text></g>'
    for i, (name, (x, y)) in enumerate(pts.items()) if name != "SINK")
map_inner = f'''<svg viewBox="0 0 1300 900" width="1300" height="900">
<rect width="1300" height="900" fill="#20403E"/>{grid}
<path d="{coast_na}" fill="#4E6E62" stroke="#0F1E1D" stroke-width="4"/><path d="{coast_uk}" fill="#4E6E62" stroke="#0F1E1D" stroke-width="4"/>
<path d="{coast_ie}" fill="#4E6E62" stroke="#0F1E1D" stroke-width="4"/><path d="{coast_fr}" fill="#4E6E62" stroke="#0F1E1D" stroke-width="4"/>
<text x="650" y="760" text-anchor="middle" font-family="DocSerif" font-weight="700" font-size="54" fill="#6F918B" letter-spacing="10">NORTH ATLANTIC</text>
<path id="mp-plan" d="{route_plan}" fill="none" stroke="{CREAM}" stroke-opacity=".45" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round" opacity="0"/>
<path id="mp-route" d="{route_done}" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>
<g id="mp-sinkc" opacity="0"><path d="M{pts['SINK'][0] - 70} {pts['SINK'][1] + 4} C{pts['SINK'][0] - 72} {pts['SINK'][1] - 58}, {pts['SINK'][0] + 74} {pts['SINK'][1] - 54}, {pts['SINK'][0] + 70} {pts['SINK'][1] + 6} C{pts['SINK'][0] + 66} {pts['SINK'][1] + 58}, {pts['SINK'][0] - 64} {pts['SINK'][1] + 56}, {pts['SINK'][0] - 74} {pts['SINK'][1] - 6}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/></g>
<text x="24" y="880" font-family="DocMono" font-weight="700" font-size="22" fill="#8FB0AA">SCHEMATIC MAP · NOT TO SCALE</text>
{labels}
</svg>'''

notes_inner = f'''<div class="paper">
<div class="nl h">CASE NOTES — RMS TITANIC</div>
<div class="nl">10 APR 1912 &nbsp;DEPARTS SOUTHAMPTON</div>
<div class="nl">14 APR 1912 &nbsp;<span class="mk" id="nt-a">11:40 PM<i id="nt-ul" class="ul"></i></span> HITS ICEBERG</div>
<div class="nl">15 APR 1912 &nbsp;<span class="mk" id="nt-b">2:20 AM<svg class="circ" viewBox="0 0 100 40" preserveAspectRatio="none"><path id="nt-circ" d="M56 3 C82 3, 98 12, 97 21 C96 34, 70 39, 48 38 C22 37, 3 30, 4 19 C5 8, 26 3, 62 5" fill="none" stroke="{RED}" stroke-width="3.2" stroke-linecap="round"/></svg></span> SINKS</div>
</div>'''

count_steps = 24
cnt_a = "".join(f'<span class="cn" id="ca{i}">{round(1178 * (1 - (1 - i / (count_steps - 1)) ** 3)):,}</span>' for i in range(count_steps))
cnt_b = "".join(f'<span class="cn" id="cb{i}">~{round(2224 * (1 - (1 - i / (count_steps - 1)) ** 3)):,}</span>' for i in range(count_steps))
count_inner = f'''<div class="cc"><div class="row"><div class="lbl">LIFEBOAT SEATS</div><div class="num"><span class="ph">1,178</span>{cnt_a}</div></div>
<div class="row"><div class="lbl">PEOPLE ON BOARD</div><div class="num"><span class="ph">~2,224</span>{cnt_b}</div></div>
<div id="stamp" class="stamp">NOT ENOUGH</div></div>'''

tag = lambda tid, x, y, text, rot=0: (f'<div class="tagw" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)"><div id="{tid}" class="tag">{text}</div></div>')

strings = [("s-ph-map", pin_photo, pin_map_sink), ("s-map-nt", pin_map_sink, pin_notes), ("s-nt-ct", pin_notes, pin_count)]
string_svg = "".join(f'<path id="{sid}" d="M{a[0]} {a[1]} Q{(a[0] + b[0]) / 2} {max(a[1], b[1]) + 60} {b[0]} {b[1]}" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>' for sid, a, b in strings)
pins = "".join(f'<circle id="pin{i}" cx="{p[0]}" cy="{p[1]}" r="13" fill="{RED}" stroke="#111" stroke-width="3"/>' for i, p in enumerate([pin_photo, pin_notes, pin_count, pin_map_top]))
ld_card = card_anchor(PHOTO, 700, 420)
leader = f'<path id="ld1" d="M1075 945 L{ld_card[0]} {ld_card[1]}" stroke="{RED}" stroke-width="4" fill="none"/>'

grain = '''<svg class="grain" viewBox="0 0 1920 1080" preserveAspectRatio="none"><filter id="gr"><feTurbulence id="grt" type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="1"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter><rect width="1920" height="1080" filter="url(#gr)"/></svg>'''

board_css = f"""{FONTS}
#root{{position:absolute;inset:0;overflow:hidden;background:#0B1414}}
#cam{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
#world{{position:absolute;left:0;top:0;width:4000px;height:2600px;transform-origin:0 0;
 background:{TEAL};background-image:radial-gradient(circle at 50% 40%, #1E3634 0, {TEAL} 60%),repeating-linear-gradient(0deg, rgba(255,255,255,.025) 0 2px, transparent 2px 80px),repeating-linear-gradient(90deg, rgba(255,255,255,.025) 0 2px, transparent 2px 80px)}}
.cw{{position:absolute}}
.card{{position:absolute;inset:0;border-radius:4px;box-shadow:0 26px 50px rgba(0,0,0,.55),0 4px 10px rgba(0,0,0,.4)}}
.paper{{position:absolute;inset:0;padding:54px 60px;background:{CREAM};background-image:repeating-linear-gradient(0deg, rgba(60,40,20,.06) 0 1px, transparent 1px 34px)}}
.nl{{font-family:DocMono;font-weight:700;font-size:38px;color:{INK};line-height:1.9;white-space:nowrap}}
.nl.h{{font-size:34px;letter-spacing:3px;border-bottom:3px solid {INK};margin-bottom:14px}}
.mk{{position:relative;display:inline-block}}
.ul{{position:absolute;left:-4px;right:-4px;bottom:6px;height:7px;background:{RED};border-radius:4px;transform-origin:0 50%;display:block}}
.circ{{position:absolute;left:-22px;top:-10px;width:calc(100% + 44px);height:calc(100% + 20px);overflow:visible}}
.cc{{position:absolute;inset:0;padding:44px 54px;background:#141616;border:3px solid #2A2E2E}}
.row{{display:flex;justify-content:space-between;align-items:baseline;margin:10px 0 18px}}
.lbl{{font-family:DocMono;font-weight:700;font-size:30px;color:#B8C2BF;letter-spacing:2px}}
.num{{font-family:DocSerif;font-weight:700;font-size:96px;color:{CREAM};position:relative;min-width:260px;text-align:right}}
.cn{{position:absolute;right:0;bottom:0;opacity:0}}
.ph{{visibility:hidden}}
.stamp{{position:absolute;left:170px;top:300px;padding:8px 30px;border:8px solid {RED};color:{RED};font-family:DocMono;font-weight:700;font-size:64px;letter-spacing:6px;opacity:0;transform-origin:50% 50%}}
.tagw{{position:absolute}}
.tag{{background:#0E0E0E;color:#F1ECE0;font-family:DocMono;font-weight:700;font-size:34px;letter-spacing:4px;padding:10px 22px;box-shadow:0 8px 16px rgba(0,0,0,.5);white-space:nowrap}}
#wsvg{{position:absolute;left:0;top:0;width:4000px;height:2600px;overflow:visible;pointer-events:none}}
.grain{{position:absolute;inset:0;width:{W}px;height:{H}px;opacity:.10;mix-blend-mode:overlay;pointer-events:none}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at center, transparent 45%, rgba(0,0,0,.72) 100%);pointer-events:none}}
#dim{{position:absolute;inset:0;background:#000;opacity:0}}
#year{{position:absolute;left:0;right:0;top:330px;text-align:center;opacity:0}}
#year .rule{{width:520px;height:3px;background:{CREAM};margin:0 auto;opacity:.8}}
#year .y{{font-family:DocSerif;font-weight:700;font-size:230px;color:{CREAM};line-height:1.15;overflow:hidden;height:270px}}
#year .y span{{display:inline-block}}
#year .s{{font-family:DocMono;font-weight:700;font-size:34px;letter-spacing:10px;color:{RED};margin-top:14px}}
#thesis{{position:absolute;left:0;right:0;top:330px;text-align:center}}
#th1{{font-family:DocMono;font-weight:700;font-size:84px;color:{CREAM};letter-spacing:6px;position:relative;display:inline-block;opacity:0}}
#th1 i{{position:absolute;left:-12px;right:-12px;top:50%;height:10px;background:{RED};transform-origin:0 50%;display:block}}
#th2{{font-family:BnSerif;font-weight:800;font-size:92px;color:#F4EEDF;margin-top:40px;opacity:0}}
#th2 b{{color:{RED}}}
#wm{{position:absolute;left:52px;top:44px;width:96px;height:36px;background:url('assets/img/logo_jr_alpha.png') center/contain no-repeat;opacity:.55}}
"""

board_html = f'''<div id="cam"><div id="world">
{card_div("c-photo", PHOTO, photo_inner, "#EFE6D2")}
{card_div("c-map", MAP, map_inner, "#20403E")}
{card_div("c-notes", NOTES, notes_inner, CREAM)}
{card_div("c-count", COUNT, count_inner, "#141616")}
<svg id="wsvg" viewBox="0 0 4000 2600">{leader}{string_svg}{pins}</svg>
{tag("tg1", 1060, 925, "RMS TITANIC", -2)}
{tag("tg2", MAP_PTS["SINK"][0] + 1650 - 150, 920, "14 APR 1912 · 11:40 PM", 1)}
</div></div>
{grain}
<div id="vig"></div><div id="dim"></div>
<div id="year"><div class="rule"></div><div class="y"><span id="yr">1912</span></div><div class="rule"></div><div class="s" id="ys">THE MAIDEN VOYAGE</div></div>
<div id="thesis"><div id="th1">“UNSINKABLE”<i id="th1s"></i></div><div id="th2">মাত্র ২ ঘণ্টা ৪০ মিনিটে ডুবে গেল<b>।</b></div></div>
<div id="wm"></div>'''

# camera keys: (t, dur, cx, cy, zoom, rot, ease)
CAM = [(0, 0, 900, 700, 1.45, -1.2, None), (0, 3.6, 905, 690, 1.62, -0.4, "sine.inOut"),
       (4.3, 0.9, 2250, 800, 1.08, 0.8, "power3.inOut"), (5.2, 2.8, 2215, 790, 1.22, 0.3, "sine.inOut"),
       (9.0, 1.6, 1210, 1720, 1.45, 0.6, "power2.inOut"), (11.6, 2.6, 1215, 1725, 1.58, 1.0, "sine.inOut"),
       (14.3, 0.8, 2380, 1800, 1.45, -0.6, "power3.inOut"), (15.1, 1.6, 2380, 1805, 1.55, -0.9, "sine.inOut"),
       (16.8, 1.3, 1750, 1290, 0.58, 0, "power2.inOut"), (18.1, 2.9, 1750, 1290, 0.52, 0, "none")]
js = ["const tl = gsap.timeline({paused:true});",
      "function cam(t,d,cx,cy,z,r,e){ const v={x:960-cx*z,y:540-cy*z,scale:z}; if(d===0){tl.set('#world',v,t);tl.set('#cam',{rotation:r,transformOrigin:'50% 50%'},t);} else {tl.to('#world',Object.assign({duration:d,ease:e},v),t);tl.to('#cam',{rotation:r,transformOrigin:'50% 50%',duration:d,ease:e},t);} }",
      "function draw(sel,t,d,e){ document.querySelectorAll(sel).forEach(p=>{const L=p.getTotalLength();p.style.strokeDasharray=L+' '+L;tl.fromTo(p,{strokeDashoffset:L},{strokeDashoffset:0,duration:d,ease:e||'power1.inOut'},t);}); }",
      "function typeOn(sel,t,n){ tl.fromTo(sel,{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:n/22,ease:'steps('+n+')'},t); }",
      "function pop(sel,t){ tl.fromTo(sel,{scale:0,opacity:0,transformOrigin:'50% 50%'},{scale:1,opacity:1,duration:0.25,ease:'back.out(3)'},t); }"]
for k in CAM:
    js.append(f"cam({k[0]},{k[1]},{k[2]},{k[3]},{k[4]},{k[5]},{json.dumps(k[6])});")
js += [
    # cold open
    "tl.fromTo('#c-photo',{opacity:0,y:-40},{opacity:1,y:0,duration:0.6,ease:'back.out(1.4)'},0.1);",
    "pop('#pin0',0.7); draw('#ld1',1.0,0.3); typeOn('#tg1',1.15,11);",
    # year card
    "tl.to('#dim',{opacity:0.72,duration:0.35},2.95); tl.to('#year',{opacity:1,duration:0.2},3.0);",
    "tl.fromTo('#yr',{yPercent:100},{yPercent:0,duration:0.5,ease:'power3.out'},3.05); typeOn('#ys',3.4,17);",
    "tl.to(['#year','#dim'],{opacity:0,duration:0.35},4.35); tl.to('#tg1',{opacity:0,duration:0.4},4.4);",
    # map: route + pins + sink circle + string from the photo
    "tl.fromTo('#c-map',{opacity:0,scale:0.96},{opacity:1,scale:1,duration:0.5,ease:'power2.out'},4.2);",
    "pop('#mp-1',5.15); pop('#mp-2',5.45); pop('#mp-3',5.75); pop('#mp-0',6.0);",
    "draw('#mp-route',5.2,1.9,'power1.inOut'); tl.to('#mp-plan',{opacity:1,duration:0.4},6.9);",
    "tl.set('#mp-sinkc',{opacity:1},7.15); draw('#mp-sinkc path',7.15,0.4,'power2.out');",
    "typeOn('#tg2',7.35,22); pop('#pin3',7.0);",
    "draw('#s-ph-map',6.3,0.9,'power2.inOut');",
    # notes (revealed under the insert, marked after it)
    "tl.fromTo('#c-notes',{opacity:0},{opacity:1,duration:0.3},9.0); pop('#pin1',11.7);",
    "draw('#s-map-nt',11.75,0.8,'power2.inOut');",
    "tl.fromTo('#nt-ul',{scaleX:0},{scaleX:1,duration:0.35,ease:'power2.out'},12.4);",
    "tl.fromTo('#nt-circ',{opacity:0},{opacity:1,duration:0.01},13.2); draw('#nt-circ',13.2,0.45,'power2.out');",
    # counter + stamp
    "tl.fromTo('#c-count',{opacity:0,y:30},{opacity:1,y:0,duration:0.4,ease:'power2.out'},14.3); pop('#pin2',14.7);",
    "draw('#s-nt-ct',14.4,0.7,'power2.inOut');",
]
for i in range(count_steps):
    t = 14.9 + i * 0.045
    js.append(f"tl.set('#ca{i}',{{opacity:1}},{t:.3f});" + (f"tl.set('#ca{i}',{{opacity:0}},{t + 0.045:.3f});" if i < count_steps - 1 else ""))
    t2 = 15.35 + i * 0.045
    js.append(f"tl.set('#cb{i}',{{opacity:1}},{t2:.3f});" + (f"tl.set('#cb{i}',{{opacity:0}},{t2 + 0.045:.3f});" if i < count_steps - 1 else ""))
js += [
    "tl.fromTo('#stamp',{opacity:0,scale:2.4,rotation:-14},{opacity:1,scale:1,rotation:-9,duration:0.16,ease:'power4.in'},16.2);",
    "tl.fromTo('#cam',{x:-9},{x:9,duration:0.035,yoyo:true,repeat:7,ease:'none'},16.36); tl.set('#cam',{x:0},16.65);",
    # network reveal: every tag back, then the thesis
    "tl.to(['#tg1','#tg2'],{opacity:1,duration:0.4},17.0);",
    "tl.to('#dim',{opacity:0.7,duration:0.5},17.7);",
    "tl.fromTo('#th1',{opacity:0,y:16},{opacity:1,y:0,duration:0.35,ease:'power2.out'},17.9);",
    "tl.fromTo('#th1s',{scaleX:0},{scaleX:1,duration:0.3,ease:'power2.in'},18.5);",
    "tl.fromTo('#th2',{opacity:0,y:20},{opacity:1,y:0,duration:0.45,ease:'power2.out'},18.75);",
]
# grain boil (12 steps/s) and slight flicker
for k in range(int(DUR * 12)):
    js.append(f"tl.set('#grt',{{attr:{{seed:{k % 9 + 1}}}}},{k / 12:.3f});")
js.append("window.__timelines['board'] = tl;")

board = f'''<template>
<style>{board_css}</style>
<div id="root" data-composition-id="board" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{board_html}
</div>
<script>(function(){{
{chr(10).join(js)}
}})();</script>
</template>'''

# ---------------- vintage 2D insert (silent-film reconstruction) ----------------
VT = 3.6
waves = "".join(f'<path class="wv" d="M{-200 + i * 0} {700 + i * 46} ' + " ".join(f"q60 -18 120 0 t120 0" for _ in range(20)) + f'" fill="none" stroke="#34261A" stroke-width="{5 - i}" opacity="{0.9 - i * 0.15}"/>' for i in range(4))
vint_html = f'''<div id="vin">
<svg viewBox="0 0 1920 1080" width="1920" height="1080">
<defs><filter id="boil"><feTurbulence id="bt" type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="6"/></filter>
<filter id="vgr"><feTurbulence id="vgt" type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .2  0 0 0 0 .15  0 0 0 0 .1  0 0 0 .55 0"/></filter>
<radialGradient id="vv" cx="50%" cy="50%" r="70%"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1A1008" stop-opacity=".85"/></radialGradient></defs>
<rect width="1920" height="1080" fill="{SEPIA}"/>
<g filter="url(#boil)">
<circle cx="1500" cy="230" r="60" fill="none" stroke="#34261A" stroke-width="4" opacity=".5"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#34261A" opacity=".6"/>' for x, y in [(300, 160), (520, 260), (800, 140), (1100, 220), (1320, 120), (1720, 300), (640, 380)])}
<g id="v-berg"><path d="M1380 700 L1470 520 L1520 560 L1580 470 L1660 700 Z" fill="#F3E9D2" stroke="#34261A" stroke-width="6"/><path d="M1350 700 L1700 700 L1640 800 L1420 790 Z" fill="#C9B691" stroke="#34261A" stroke-width="4" opacity=".7"/></g>
<g id="v-ship"><g transform="translate(-40,520) scale(1.15)">{ship("#34261A", "#1E140C")}</g></g>
{waves}
</g>
<line id="v-scr1" x1="610" y1="0" x2="604" y2="1080" stroke="#34261A" stroke-width="2" opacity="0"/>
<line id="v-scr2" x1="1330" y1="0" x2="1336" y2="1080" stroke="#F8F0DC" stroke-width="2" opacity="0"/>
<rect width="1920" height="1080" filter="url(#vgr)" opacity=".5"/>
<rect width="1920" height="1080" fill="url(#vv)"/>
<text x="70" y="1020" font-family="DocMono" font-weight="700" font-size="30" fill="#34261A" letter-spacing="5">ILLUSTRATIVE RECONSTRUCTION</text>
<g id="v-red" opacity="0"><circle cx="1395" cy="680" r="110" fill="none" stroke="{RED}" stroke-width="8"/></g>
</svg>
<div id="v-flash"></div></div>'''
vjs = ["const tl = gsap.timeline({paused:true});",
       "tl.fromTo('#vin',{clipPath:'circle(0% at 50% 50%)'},{clipPath:'circle(75% at 50% 50%)',duration:0.45,ease:'power2.in'},0);",
       # ship moves on twos (12 fps steps) toward the iceberg
       "tl.fromTo('#v-ship',{x:0},{x:780,duration:2.0,ease:'steps(24)'},0.1);",
       "tl.fromTo('.wv',{x:0},{x:-240,duration:3.4,ease:'steps(40)'},0);",
       # impact: 30 fps moment, flash, frame jump, then the list
       "tl.set('#v-flash',{opacity:0.95},2.1); tl.to('#v-flash',{opacity:0,duration:0.25},2.14);",
       "tl.fromTo('#vin svg',{x:-14,y:6},{x:14,y:-6,duration:0.04,yoyo:true,repeat:5,ease:'none'},2.1); tl.set('#vin svg',{x:0,y:0},2.36);",
       "tl.to('#v-ship',{rotation:4,transformOrigin:'50% 100%',x:'+=30',duration:0.9,ease:'steps(10)'},2.2);",
       "tl.set('#v-red',{opacity:1},2.3);",
       "tl.to('#vin',{clipPath:'circle(0% at 50% 50%)',duration:0.45,ease:'power2.in'},3.12);"]
for k in range(int(VT * 12)):
    vjs.append(f"tl.set('#bt',{{attr:{{seed:{k % 5 + 2}}}}},{k / 12:.3f}); tl.set('#vgt',{{attr:{{seed:{k % 7 + 3}}}}},{k / 12:.3f});")
    vjs.append(f"tl.set('#vin svg',{{opacity:{[1, .93, .97, .9, 1, .95][k % 6]}}},{k / 12:.3f});")
    if k % 9 in (2, 3):
        vjs.append(f"tl.set('#v-scr1',{{opacity:.5}},{k / 12:.3f}); tl.set('#v-scr1',{{opacity:0}},{(k + 1) / 12:.3f});")
    if k % 13 in (6,):
        vjs.append(f"tl.set('#v-scr2',{{opacity:.6}},{k / 12:.3f}); tl.set('#v-scr2',{{opacity:0}},{(k + 1) / 12:.3f});")
vjs.append("window.__timelines['vint'] = tl;")
vint = f'''<template>
<style>{FONTS}
#root{{position:absolute;inset:0;overflow:hidden}}
#vin{{position:absolute;inset:0;background:#000}}
#v-flash{{position:absolute;inset:0;background:#FFF8E6;opacity:0}}
</style>
<div id="root" data-composition-id="vint" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{vint_html}
</div>
<script>(function(){{
{chr(10).join(vjs)}
}})();</script>
</template>'''

os.makedirs(f"{OUT}/compositions", exist_ok=True)
open(f"{OUT}/compositions/board.html", "w").write(board)
open(f"{OUT}/compositions/vint.html", "w").write(vint)
index = f'''<!doctype html>
<html lang="bn"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="assets/lib/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}} #root{{width:100%;height:100%;position:relative}}
#fade{{position:absolute;inset:0;background:#000;z-index:30}}</style>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="{W}" data-height="{H}">
<div id="board" data-composition-id="board" data-composition-src="compositions/board.html" data-start="0" data-duration="{DUR}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>
<div id="vint" data-composition-id="vint" data-composition-src="compositions/vint.html" data-start="8.0" data-duration="{VT}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:5"></div>
<div id="fade" class="clip" data-start="0" data-duration="{DUR}" data-track-index="3"></div>
<audio id="bed" class="clip" src="assets/sfx/bed.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
</div>
<script>
const tl = gsap.timeline({{paused:true}});
tl.fromTo('#fade',{{opacity:1}},{{opacity:0,duration:0.6}},0);
tl.to('#fade',{{opacity:1,duration:0.5,ease:'power1.in'}},20.45);
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;
</script>
</body></html>'''
open(f"{OUT}/index.html", "w").write(index)
cues = {"duration": DUR, "whoosh": [4.3, 9.0, 14.3, 16.8], "type": [[1.15, 11], [3.4, 17], [7.35, 22]],
        "thud": [3.05, 7.15, 10.1, 16.2], "film": [[8.0, 11.6]], "engine": [[8.1, 10.1]], "tension": [10, 18]}
json.dump(cues, open(f"{OUT}/cues.json", "w"))
print("ok", pin_photo, pin_map_sink, pin_notes, pin_count)
