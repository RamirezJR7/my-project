#!/usr/bin/env python3
"""Stickman Story style demo (categories/stickman-story): reuses the category's man() rig + DEFS,
outdoor bridge set in the same thick-ink, colourful 3D-angle look. Writes html/stickman.html."""
import os, re, math, json
SRC = os.path.join(os.path.dirname(__file__), "../../../categories/stickman-story/demo_build.py")
code = open(SRC, encoding="utf-8").read().split("# ---------- scene 1")[0]
ns = {}; exec(code, ns)
INK, DEFS, man = ns["INK"], ns["DEFS"], ns["man"]
OUT = os.path.join(os.path.dirname(__file__), "../html/stickman.html")

def helmet(pid):  # Roman helmet that replaces the worker's hair
    return (f'<g id="{pid}-helm"><path d="M-104,-428 Q-106,-540 0,-542 Q106,-540 104,-428 Z" fill="#C9CDD6" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-70,-540 Q0,-640 70,-540 Z" fill="#E3262B" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-104,-440 H104" stroke="#8E95A3" stroke-width="10"/></g>')

def soldier(pid):
    m = man(pid, "worker")
    m = re.sub(r'<path d="M-97,-425 Q-98,-530.*?Z" fill="#15131c"/>', helmet(pid), m, count=1, flags=re.S)
    m = m.replace('url(#P-shirt)', 'url(#armor)')
    spear = f'<g id="{pid}-spear"><path d="M95,-560 L95,0" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M95,-600 l-20,50 h40z" fill="#D9DDE6" stroke="{INK}" stroke-width="7"/></g>'
    return m.replace(f'<g id="{pid}-armR">', spear + f'<g id="{pid}-armR">', 1).replace('P-', '')

extra_defs = '''<linearGradient id="P-armor" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E35B4F"/><stop offset="1" stop-color="#A3241C"/></linearGradient>
<linearGradient id="P-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4FA3F7"/><stop offset="1" stop-color="#BFE3FF"/></linearGradient>
<linearGradient id="P-river" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3FA9E0"/><stop offset="1" stop-color="#1D5FB8"/></linearGradient>
<pattern id="P-plank" width="80" height="60" patternUnits="userSpaceOnUse"><rect width="80" height="60" fill="#B8733D"/><path d="M0 0V60" stroke="#7A3E1E" stroke-width="6"/></pattern>'''
defs = DEFS.replace("</defs>", extra_defs + "</defs>").replace("P-", "")

def beams():
    g = ""
    for i, x in enumerate([200, 540, 880]):
        g += f'<g id="beam{i}"><rect x="{x-70}" y="300" width="140" height="1400" fill="url(#wood)" stroke="{INK}" stroke-width="9"/>'
        for k in range(6):
            r = (math.sin(i * 9 + k * 3.3) + 1) / 2
            g += f'<ellipse cx="{x - 30 + r * 60}" cy="{420 + k * 210 + r * 40}" rx="{22 + r * 18}" ry="{14 + r * 8}" fill="#3E5B22" stroke="{INK}" stroke-width="5"/>'
        g += "</g>"
    return g

beat_a = f'''<g id="A">
<rect width="1080" height="1920" fill="url(#sky)"/>
<path d="M-50,900 Q260,700 560,880 T1130,820 V1920 H-50Z" fill="#7CCB6B" stroke="{INK}" stroke-width="7"/>
<polygon points="0,1260 1080,1180 1080,1920 0,1920" fill="url(#river)" stroke="{INK}" stroke-width="7"/>
<g id="waves">{''.join(f'<path d="M{80+i*190},{1420+(i%3)*120} q30,-18 60,0 t60,0" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".8"/>' for i in range(6))}</g>
<polygon points="-40,1180 1120,1080 1120,1250 -40,1380" fill="url(#plank)" stroke="{INK}" stroke-width="8"/>
<polygon points="-40,1380 1120,1250 1120,1290 -40,1430" fill="#7A3E1E" stroke="{INK}" stroke-width="7"/>
{''.join(f'<rect x="{60+i*200}" y="{1395-i*22}" width="44" height="420" fill="#8B4A25" stroke="{INK}" stroke-width="7"/>' for i in range(6))}
<path d="M-40,1060 L1120,960" stroke="#7A3E1E" stroke-width="22"/><path d="M-40,1060 L1120,960" stroke="{INK}" stroke-width="30" opacity=".0"/>
{''.join(f'<path d="M{i*200},{1240-i*18} V{1052-i*17.5}" stroke="#7A3E1E" stroke-width="16"/>' for i in range(7))}
<g id="cal" transform="translate(800 330)"><rect width="190" height="210" rx="12" fill="#fff" stroke="{INK}" stroke-width="7"/><rect width="190" height="56" rx="12" fill="#E3262B" stroke="{INK}" stroke-width="7"/>
<text x="95" y="42" text-anchor="middle" font-family="Baloo Da 2" font-weight="800" font-size="34" fill="#fff">বছর</text>
<text id="year" x="95" y="170" text-anchor="middle" font-family="Baloo Da 2" font-weight="800" font-size="104" fill="{INK}">১</text></g>
<g id="solA" transform="translate(470 1290)">{soldier("s")}</g>
</g>'''

beat_b = f'''<g id="B">
<rect width="1080" height="1920" fill="url(#sky)"/>
<path d="M-50,1300 Q300,1150 600,1290 T1130,1240 V1920 H-50Z" fill="#7CCB6B" stroke="{INK}" stroke-width="7"/>
<g id="solB" transform="translate(540 1900) scale(2.3)">{soldier("t")}</g>
<g id="liftedHelm"><g transform="scale(2.3)">{helmet("lh")}</g></g>
<g id="msg"><rect x="140" y="420" width="800" height="300" rx="40" fill="#fff" stroke="{INK}" stroke-width="10"/>
<text x="540" y="520" text-anchor="middle" font-family="Baloo Da 2" font-weight="800" font-size="58" fill="{INK}">হেলমেটের ভেতরে লেখা:</text>
<text x="540" y="640" text-anchor="middle" font-family="Baloo Da 2" font-weight="800" font-size="88" fill="#E3262B">সেতুটা নিরাপদ না!</text></g>
</g>'''

beat_c = f'''<g id="C"><rect width="1080" height="1920" fill="#3a2a5a"/>
<polygon points="0,1500 1080,1500 1080,1920 0,1920" fill="url(#river)" stroke="{INK}" stroke-width="7"/>
<rect x="-20" y="230" width="1120" height="110" fill="url(#plank)" stroke="{INK}" stroke-width="9"/>
<g id="beams">{beams()}</g>
<path id="crack" d="M520,900 l50,40 -44,34 52,44 -40,38 46,40" fill="none" stroke="#FFD84D" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<g id="peek" transform="translate(540 230) scale(1 -1)"><g transform="scale(.9)">{soldier("u")}</g></g>
<rect width="1080" height="1920" fill="url(#vig)"/></g>'''

words = [(0.2, 2.6, "একজন সৈনিক ৩০ বছর সেতু পাহারা দিল"), (2.9, 5.2, "হেলমেটের ভেতরে লেখা: সেতুটা নিরাপদ না"), (5.4, 8.0, "নিচে কাঠের খুঁটি পচে যাচ্ছিল")]

html = f'''<!doctype html><meta charset="utf-8"><body></body>
<script type="module">
import {{ FONTS, badgeHTML, seg, smooth, easeOut, pop, shake, clamp, lerp, tf, op, attr, $ }} from './common.js';
const WORDS = {json.dumps(words, ensure_ascii=False)};
document.body.innerHTML = `<style>${{FONTS}}
.cap{{position:absolute;left:60px;right:60px;top:1150px;text-align:center;font:800 84px/1.15 'Baloo Da 2';color:#fff;-webkit-text-stroke:14px #15131c;paint-order:stroke fill}}
.cap span.on{{color:#FFD84D}}
</style><div id="stage"><svg width="1080" height="1920" style="position:absolute;inset:0">{defs}
<g id="cam">{beat_a}{beat_b}{beat_c}</g><rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/></svg>
<div class="cap" id="cap"></div><img id="wm" src="logo_jr.png">
${{badgeHTML('Style: Stickman Story', 'categories/stickman-story · 9:16')}}</div>`;
const capEl = $('cap');
const BN = '০১২৩৪৫৬৭৮৯';
const bn = (n) => String(n).split('').map((d) => BN[+d]).join('');
const blinkAt = (t, k) => ((t + k * .7) % 2.4) < .1;
function eyes(p, t, k) {{ const s = blinkAt(t, k) ? .1 : 1; ['eyeL', 'eyeR'].forEach((e) => {{ const x = e === 'eyeL' ? -36 : 36; attr(p + '-' + e, {{ transform: `translate(${{x}} -422) scale(1 ${{s}}) translate(${{-x}} 422)` }}); }}); }}
function face(p, f) {{ op(p + '-smile', f === 'smile'); op(p + '-grin', f === 'grin'); op(p + '-fear', f === 'fear'); op(p + '-sweat', f === 'fear'); }}
window.seek = (t) => {{
  const inA = 1 - seg(t, 2.7, 2.72), inB = seg(t, 2.7, 2.72) * (1 - seg(t, 5.3, 5.32)), inC = seg(t, 5.3, 5.32);
  op('A', inA); op('B', inB); op('C', inC);
  // A: slow pull-out, calendar years flip, soldier idles with spear
  const za = lerp(1.25, 1.0, easeOut(seg(t, 0, 2.6)));
  attr('cam', {{ transform: `translate(540 1250) scale(${{inA ? za : 1}}) translate(-540 -1250)` }});
  $('year').textContent = bn(Math.max(1, Math.min(30, Math.round(1 + 29 * smooth(seg(t, .5, 2.4))))));
  attr('cal', {{ transform: `translate(800 ${{330 + shake(t, 2.4, 8)}}) rotate(${{Math.sin(t * 9) * 2 * (1 - seg(t, 2.4, 2.6))}} 95 0)` }});
  attr('solA', {{ transform: `translate(470 ${{1290 + Math.sin(t * 3.2) * 4}}) scale(.62)` }}); eyes('s', t, 0); face('s', t > 1.6 ? 'grin' : 'smile');
  attr('waves', {{ transform: `translate(${{(t * 40) % 60}} 0)` }});
  // B: close-up, helmet lifts off (anticipation -> overshoot), message pops, face to fear, shake + flash
  const lift = easeOut(seg(t, 3.0, 3.6));
  op('t-helm', t < 3.0); attr('liftedHelm', {{ transform: `translate(${{540 + lift * 60}} ${{1900 - 0 - lift * 520}}) rotate(${{lift * 18}})` }});
  op('liftedHelm', t >= 3.0 ? 1 : 0);
  attr('solB', {{ transform: `translate(${{540 + shake(t, 4.0, 18)}} ${{1900 + (t > 2.9 && t < 3.0 ? 12 : 0)}}) scale(2.3)` }});
  eyes('t', t, 1); face('t', t > 4.0 ? 'fear' : 'smile');
  const m = pop(t, 3.7, .4); attr('msg', {{ transform: `translate(540 570) scale(${{m}}) translate(-540 -570)` }}); op('msg', m);
  attr('flash', {{ opacity: Math.max(0, .8 * (1 - seg(t, 4.0, 4.25))) * (t >= 4.0 ? 1 : 0) + Math.max(0, .9 * (1 - seg(t, 5.3, 5.5))) * (t >= 5.3 ? 1 : 0) }});
  // C: under the bridge, slow push, crack grows, beam tips, soldier peeks upside down in fear
  if (inC) attr('cam', {{ transform: `translate(540 900) scale(${{lerp(1, 1.08, seg(t, 5.3, 8))}}) translate(${{-540 + shake(t, 6.9, 16)}} -900)` }});
  const cr = $('crack'); if (!cr.__l) cr.__l = cr.getTotalLength(); cr.style.strokeDasharray = cr.__l; cr.style.strokeDashoffset = cr.__l * (1 - seg(t, 6.1, 6.9));
  attr('beam1', {{ transform: `rotate(${{10 * easeOut(seg(t, 6.9, 7.6))}} 540 1700)` }});
  const pk = easeOut(seg(t, 6.4, 6.9)); attr('peek', {{ transform: `translate(540 ${{40 + pk * 260}}) scale(.55 -.55)` }}); eyes('u', t, 2); face('u', 'fear');
  // word-by-word caption, active word yellow
  const g = WORDS.find(([a, b]) => t >= a && t < b) || null;
  if (!g) {{ capEl.innerHTML = ''; return; }}
  const ws = g[2].split(' '), k = Math.min(ws.length - 1, Math.floor(seg(t, g[0], g[1] - .3) * ws.length));
  capEl.style.top = inB ? '1180px' : (inC ? '1180px' : '160px'); if (inA) capEl.style.top = '620px';
  capEl.innerHTML = ws.map((w, i) => `<span class="${{i === k ? 'on' : ''}}" style="opacity:${{i <= k ? 1 : 0}}">${{w}}</span>`).join(' ');
}};
window.ready = true;
</script>'''
open(OUT, "w", encoding="utf-8").write(html)
print("wrote", OUT)
