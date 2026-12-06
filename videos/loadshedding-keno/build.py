#!/usr/bin/env python3
"""HyperFrames project for loadshedding-keno (16:9 long explainer, preset 2 · Rong, authored at 1920x1080).
Timing: lines.json (line start/end of the user's voice, align_user.py + check_lines.py). Word times inside a line
are spread by characters. Usage: python3 build.py <lines.json> <voice.wav>"""
import json, os, re, shutil, sys
from lib import *

BASE = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(BASE, "hf")
LJ, VOICE = sys.argv[1], sys.argv[2]
D = json.load(open(LJ)); TOTAL = round(D["total"], 3); LN = D["lines"]
SUB = [l.strip() for l in open(os.path.join(BASE, "subtitle_script.txt"), encoding="utf-8") if l.strip()]
assert len(SUB) == len(LN), (len(SUB), len(LN))


def norm(x): return re.sub(r"[^ঀ-৿0-9a-zA-Z০-৯]", "", x)


def words(i):
    """(word, start, end) for subtitle line i, spread by characters over the line's speech."""
    ws = SUB[i].split(); a, b = LN[i]["start"], LN[i]["end"]
    wt = [max(1, len(norm(w))) + (3 if re.search(r"[,।!?:]$", w) else 0) for w in ws]
    tot = sum(wt); out = []; t = a
    for w, x in zip(ws, wt):
        d = (b - a) * x / tot; out.append((w, round(t, 3), round(t + d, 3))); t += d
    return out


FONT = "".join(
    f"@font-face{{font-family:'Baloo Da 2';font-weight:{w};src:url('assets/fonts/baloo-da-2-{s}-{w}-normal.woff2') format('woff2');"
    + ("unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC" if s == "bengali" else "") + "}"
    for s in ("bengali", "latin") for w in (500, 700, 800))

CSS = f"""
#root{{position:absolute;inset:0;font-family:'Baloo Da 2',sans-serif;color:{INK};overflow:hidden}}
.wrap{{position:absolute;inset:0}}
.abs{{position:absolute}}
.t{{position:absolute;white-space:nowrap;line-height:1.15;font-weight:800;text-align:center;color:#fff}}
.ink{{color:{INK}}} .or{{color:{ORANGE}}} .y{{color:{YEL}}}
.card{{position:absolute;background:#fff;border-radius:36px;box-shadow:0 16px 0 {TEAL_DD}}}
.chip{{position:absolute;background:{INK};color:#fff;border-radius:40px;padding:8px 34px 2px;font-weight:800;white-space:nowrap}}
svg.full{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:visible}}
.dk{{background:{TEAL_DD}}}
"""

JS = r"""
function pop(tl,s,at){ tl.fromTo(s,{opacity:0,scale:0.3},{opacity:1,scale:1,duration:0.34,ease:'back.out(2.2)',transformOrigin:'50% 50%'},at); }
function focus(tl,s,at){ tl.fromTo(s,{opacity:0,filter:'blur(14px)',scale:1.15},{opacity:1,filter:'blur(0px)',scale:1,duration:0.32,ease:'power3.out'},at); }
function rise(tl,s,at){ tl.fromTo(s,{opacity:0,y:50},{opacity:1,y:0,duration:0.38,ease:'power3.out'},at); }
function fade(tl,s,at,d){ tl.fromTo(s,{opacity:0},{opacity:1,duration:d||0.3},at); }
function out(tl,s,at){ tl.to(s,{opacity:0,scale:0.9,duration:0.22,ease:'power2.in'},at); }
function grow(tl,s,at,d){ tl.fromTo(s,{scaleX:0},{scaleX:1,duration:d||0.8,ease:'power2.out',transformOrigin:'0% 50%'},at); }
function growY(tl,s,at,d){ tl.fromTo(s,{scaleY:0},{scaleY:1,duration:d||0.8,ease:'power2.out',transformOrigin:'50% 100%'},at); }
function count(tl,id,to,at,d,fmt){ const o={v:0}; tl.to(o,{v:to,duration:d||1,ease:'power1.out',onUpdate:()=>{const e=document.getElementById(id); if(e) e.textContent=fmt(Math.round(o.v));}},at); }
function bn(n){ return String(n).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[d]).replace(/\B(?=(\d{3})+(?!\d))/g,','); }
function bnc(n){ const s=String(n); let r=''; const l=s.length; for(let i=0;i<l;i++){ r+='০১২৩৪৫৬৭৮৯'[s[i]]; const k=l-1-i; if(k===3||(k>3&&(k-3)%2===0)) r+=','; } return r; }
function spin(tl,s,at,d,turns){ tl.fromTo(s,{rotation:0},{rotation:360*(turns||d*2),duration:d,ease:'none',svgOrigin:'0 0'},at); }
function blink(tl,s,at){ tl.to(s,{scaleY:0.1,duration:0.06,transformOrigin:'50% 50%'},at).to(s,{scaleY:1,duration:0.08},at+0.08); }
function shake(tl,s,at,n){ tl.to(s,{x:8,duration:0.05,yoyo:true,repeat:(n||6),ease:'none'},at); }
function sceneIn(tl,id){ tl.fromTo('#'+id+'-wrap',{opacity:0,scale:1.05,filter:'blur(10px)'},{opacity:1,scale:1,filter:'blur(0px)',duration:0.3,ease:'power3.out'},0); }
function sceneOut(tl,id,dur){ tl.to('#'+id+'-wrap',{opacity:0,scale:0.97,filter:'blur(8px)',duration:0.22,ease:'power2.in'},dur-0.24); }
"""

scenes = []
SFX = []


class Ctx:
    def __init__(self, sid, lines, start, end):
        self.sid, self.lines, self.s, self.e = sid, lines, start, end
        self.dur = round(end - start, 3)

    def t(self, li, k=0):
        """scene-relative start of word k of line li (k may be negative or a float fraction 0..1 if given as frac=)."""
        ws = words(li); k = max(-len(ws), min(k, len(ws) - 1))
        return round(ws[k][1] - self.s, 3)

    def f(self, li, frac):
        a, b = LN[li]["start"], LN[li]["end"]; return round(a + (b - a) * frac - self.s, 3)

    def end(self, li): return round(LN[li]["end"] - self.s, 3)

    def find(self, li, word):
        for k, (w, a, b) in enumerate(words(li)):
            if word in w: return round(a - self.s, 3)
        raise KeyError((li, word, SUB[li]))


PLAN = []
def S(lines, dark=False):
    def deco(fn): PLAN.append((lines, fn, dark)); return fn
    return deco


def text(id_, s, x, y, size, cls="", extra=""):
    return f'<div class="t {cls}" style="left:{x}px;top:{y}px;font-size:{size}px;transform:translate(-50%,-50%);{extra}"><div id="{id_}">{s}</div></div>'


def card(id_, x, y, w, h, inner="", extra=""):
    return f'<div id="{id_}" class="card" style="left:{x-w/2}px;top:{y-h/2}px;width:{w}px;height:{h}px;{extra}">{inner}</div>'


def chip(id_, s, x, y, size=48, bg=INK, col="#fff"):
    return f'<div class="t" style="left:{x}px;top:{y}px;transform:translate(-50%,-50%)"><div id="{id_}" class="chip" style="position:relative;font-size:{size}px;background:{bg};color:{col}">{s}</div></div>'


def svg(inner): return f'<svg class="full" viewBox="0 0 {W} {H}">{inner}</svg>'


def bars_svg(p, items, x0=560, y0=300, bw=900, bh=90, gap=60, maxv=30000):
    """horizontal bars: items = [(label, value, colour, valuetext)]"""
    out = ""
    for k, (lab, v, col, vt) in enumerate(items):
        y = y0 + k * (bh + gap); w = bw * v / maxv
        out += (f'<text x="{x0-30}" y="{y+bh*0.68}" font-size="52" font-weight="800" fill="#fff" text-anchor="end" font-family="Baloo Da 2">{lab}</text>'
                f'<rect x="{x0}" y="{y}" width="{bw}" height="{bh}" rx="20" fill="{TEAL_D}"/>'
                f'<rect id="{p}-b{k}" x="{x0}" y="{y}" width="{w}" height="{bh}" rx="20" fill="{col}" stroke="{INK}" stroke-width="5"/>'
                f'<text id="{p}-v{k}" x="{x0+w-24}" y="{y+bh*0.7}" font-size="54" font-weight="800" fill="{INK}" text-anchor="end" font-family="Baloo Da 2">{vt}</text>')
    return out


# ============================ scenes ============================
# --- P0: hook ---
@S([0], dark=True)
def _(c):
    p = c.sid
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" opacity=".7"/>' for x, y in [(300, 160), (520, 230), (1460, 180), (1650, 300), (1250, 120), (420, 420)])
    body = svg(f'''{stars}
<rect x="1180" y="180" width="360" height="300" rx="16" fill="#123F4F" stroke="{INK}" stroke-width="8"/>
<path d="M1360,180 L1360,480 M1180,330 L1540,330" stroke="{INK}" stroke-width="8"/>
{g(1450, 260, .7, moon())}
{g(960, 150, 1.6, fan(p))}
<path d="M420,812 L1500,812" stroke="#0A2E2B" stroke-width="14"/>
{g(960, 670, 1.0, sleeper(p+"-man"), p+"-mg")}
''')
    body += text(p + "-a", "গরমের রাত", 560, 300, 110)
    js = (f"spin(tl,'#{p}-rot',0,{c.dur},{c.dur*1.5});"
          f"focus(tl,'#{p}-a',0.1);"
          f"rise(tl,'#{p}-mg',0.2);"
          f"tl.to('#{p}-man-chest',{{y:-5,duration:0.9,yoyo:true,repeat:{int(c.dur)},ease:'sine.inOut'}},0.5);"
          f"tl.fromTo('#{p}-man-sw',{{opacity:0,y:-6}},{{opacity:1,y:4,duration:0.8}},{c.find(0,'ফ্যান')});"
          f"blink(tl,'#{p}-man-eyes',{c.find(0,'চোখে')});"
          f"tl.to('#{p}-man-eyes',{{scaleY:0.12,duration:0.5,transformOrigin:'50% 50%'}},{c.find(0,'আসছে')});")
    return body, js


@S([1], dark=True)
def _(c):
    p = c.sid
    body = svg(f'''{g(960, 150, 1.6, fan(p))}
<rect id="{p}-black" x="0" y="0" width="{W}" height="{H}" fill="#000" opacity="0"/>''')
    body += text(p + "-a", "খট!", 960, 520, 230, "y")
    body += text(p + "-b", "সব অন্ধকার!", 960, 720, 100)
    k = c.find(1, 'খট')
    js = (f"spin(tl,'#{p}-rot',0,{c.dur},2);"
          f"tl.set('#{p}-black',{{opacity:0.92}},{k});"
          f"pop(tl,'#{p}-a',{k});shake(tl,'#{p}-a',{k+0.3},5);"
          f"focus(tl,'#{p}-b',{c.find(1,'অন্ধকার')});")
    SFX.append(("click", c.s + k, 0.9))
    return body, js


@S([2], dark=True)
def _(c):
    p = c.sid
    body = svg(f'''<g transform="translate(960,650)"><rect x="-26" y="-60" width="52" height="150" rx="10" fill="#F4E3C9" stroke="{INK}" stroke-width="6"/>
<g id="{p}-fl" transform="translate(0,-90) scale(.45)">{flame(p+"-f")}</g><circle cx="0" cy="-80" r="160" fill="{YEL}" opacity=".12"/></g>''')
    body += f'<div class="t" style="left:960px;top:330px;transform:translate(-50%,-50%) rotate(-6deg)"><div id="{p}-st" style="font-size:150px;color:{ORANGE};border:12px solid {ORANGE};border-radius:24px;padding:10px 50px 0">আবার লোডশেডিং</div></div>'
    js = (f"tl.fromTo('#{p}-st',{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.25,ease:'power4.in'}},{c.find(2,'লোডশেডিং')-0.1});"
          f"tl.to('#{p}-fl',{{scaleX:.4,duration:0.25,yoyo:true,repeat:{int(c.dur*2)},ease:'sine.inOut'}},0);")
    SFX.append(("stamp", c.s + c.find(2, 'লোডশেডিং') + 0.12, 0.8))
    return body, js


@S([3, 4, 5, 6])
def _(c):
    p = c.sid
    body = chip(p + "-c", "মজার হিসাব", 960, 140, 64, ORANGE)
    body += svg(bars_svg(p, [("কেন্দ্র", 29000, YEL, "~২৯,০০০ মেগাওয়াট"), ("চাহিদা", 17500, WHITE, "১৭-১৮ হাজার")], x0=520, y0=330, bw=1000, bh=110, gap=110))
    body += chip(p + "-m", "কেন্দ্র বেশি, চাহিদা কম", 960, 760, 60, YEL, INK)
    js = (f"pop(tl,'#{p}-c',{c.t(3,1)});"
          f"grow(tl,'#{p}-b0',{c.find(4,'বিদ্যুৎকেন্দ্র')},1.2);fade(tl,'#{p}-v0',{c.find(4,'ঊনত্রিশ') if False else c.t(4,-2)});"
          f"grow(tl,'#{p}-b1',{c.find(5,'চাহিদা')},1.0);fade(tl,'#{p}-v1',{c.t(5,-2)});"
          f"pop(tl,'#{p}-m',{c.find(6,'বেশি')});")
    return body, js


@S([7], dark=True)
def _(c):
    p = c.sid
    body = svg(g(960, 420, 1.6, bulb(p, on=True), p + "-b"))
    body += text(p + "-a", "তাহলে কারেন্ট যায় কেন?", 960, 780, 100, "y")
    k = c.find(7, 'কারেন্ট')
    js = (f"pop(tl,'#{p}-b',0.05);focus(tl,'#{p}-a',{c.t(7,0)});"
          + "".join(f"tl.set('#{p}-glass',{{fill:'{GREY if i%2==0 else YEL}'}},{k+0.12*i});tl.set('#{p}-glow',{{opacity:{0 if i%2==0 else .35}}},{k+0.12*i});" for i in range(7))
          + f"tl.set('#{p}-glass',{{fill:'{GREY}'}},{k+0.9});tl.set('#{p}-glow',{{opacity:0}},{k+0.9});")
    return body, js


def comment_scene(c, li, q, opts):
    p = c.sid
    body = svg(g(480, 470, 1.15, person(p + "-pp", style="bun", hair="#3B2416", shirt="#8E5BD0", mood="o"), p + "-per"))
    body += card(p + "-bub", 1230, 360, 900, 230, f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:62px;font-weight:800;text-align:center;line-height:1.2;padding:0 40px">{q}</div>')
    body += f'<div id="{p}-tail" class="abs" style="left:800px;top:420px;width:0;height:0;border-top:40px solid transparent;border-bottom:40px solid transparent;border-right:90px solid #fff"></div>'
    for k, o in enumerate(opts):
        body += chip(f"{p}-o{k}", o, 1230 + (k - 1) * 290, 640, 58, ORANGE if k == 2 else INK)
    body += chip(p + "-cm", "কমেন্টে লেখো", 1230, 780, 54, YEL, INK)
    js = (f"rise(tl,'#{p}-per',0.05);pop(tl,'#{p}-bub',{c.t(li,0)+0.1});fade(tl,'#{p}-tail',{c.t(li,0)+0.2});"
          + "".join(f"pop(tl,'#{p}-o{k}',{c.f(li,0.45+0.12*k)});" for k in range(len(opts)))
          + f"pop(tl,'#{p}-cm',{c.find(li,'কমেন্টে')});blink(tl,'#{p}-pp-eyes',{c.f(li,0.5)});")
    return body, js


@S([8])
def _(c): return comment_scene(c, 8, "তোমার এলাকায় দিনে কতবার কারেন্ট যায়?", ["১ বার", "২-৩ বার", "৪+ বার"])


@S([9])
def _(c):
    p = c.sid
    fl = "".join(snow(p + "-sn", x, y, 1.1) for x, y in [(300, 200), (520, 380), (1450, 250), (1650, 470), (380, 640), (1560, 700), (760, 160), (1180, 140)])
    body = svg(fl + g(960, 420, 1.4, bulb(p, on=True), p + "-b"))
    body += text(p + "-a", "শীতে কম কেন?", 960, 720, 100)
    body += chip(p + "-e", "শেষে উত্তর", 960, 830, 52, ORANGE)
    js = (f"tl.fromTo('.{p}-sn',{{y:-120,opacity:0}},{{y:120,opacity:1,duration:{c.dur},stagger:0.15,ease:'none'}},0);"
          f"pop(tl,'#{p}-b',0.05);focus(tl,'#{p}-a',{c.find(9,'শীতে')});pop(tl,'#{p}-e',{c.find(9,'শেষে')});")
    return body, js


# --- P1: water-tank analogy (one evolving scene) ---
def tank_world(p, houses=4, level=1.0):
    hs = ""
    for k in range(houses):
        x = 1020 + k * 220
        hs += g(x, 640, .9, house(f"{p}-h{k}"), f"{p}-hg{k}")
        hs += g(x - 70, 540, .55, tap(f"{p}-t{k}"), f"{p}-tg{k}")
        hs += f'<path id="{p}-x{k}" d="M{x-110},500 l60,60 m0,-60 l-60,60" stroke="{RED}" stroke-width="14" stroke-linecap="round" opacity="0"/>'
    lvl_h = 230 * level
    return f'''
<rect x="300" y="180" width="300" height="260" rx="20" fill="#E9F3F2" stroke="{INK}" stroke-width="8"/>
<clipPath id="{p}-clip"><rect x="304" y="184" width="292" height="252" rx="16"/></clipPath>
<g clip-path="url(#{p}-clip)"><rect id="{p}-water" x="300" y="{436-lvl_h}" width="300" height="{lvl_h+10}" fill="{WATER}"/></g>
<text x="450" y="160" font-size="48" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">ট্যাংক</text>
<path d="M340,440 L340,600 M560,440 L560,600" stroke="{INK}" stroke-width="12"/>
<g id="{p}-pumpg">{g(260, 720, .8, f'<rect x="-80" y="-60" width="160" height="120" rx="16" fill="{ORANGE}" stroke="{INK}" stroke-width="7"/><circle id="{p}-imp" r="34" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M0,-30 L0,30 M-30,0 L30,0" stroke="{INK}" stroke-width="6"/>')}</g>
<path d="M300,700 L230,700 L230,330 L300,330" fill="none" stroke="{WATER_D}" stroke-width="16" stroke-linejoin="round"/>
<path id="{p}-pipe" d="M600,400 L760,400 L760,520 L1840,520" fill="none" stroke="{WATER_D}" stroke-width="18" stroke-linejoin="round"/>
{hs}'''


@S(list(range(10, 20)))
def _(c):
    p = c.sid
    body = svg(tank_world(p))
    labels = [("pump", "পাম্প = বিদ্যুৎকেন্দ্র", 260, 860, 13), ("pipe", "পাইপ = তার আর খুঁটি", 1240, 440, 14)]
    for k, (n, s, x, y, li) in enumerate(labels):
        body += chip(f"{p}-l{k}", s, x, y, 46, YEL, INK)
    icons = svg("".join(g(1020 + k * 220, 760, .45, ic, f"{p}-ic{k}") for k, ic in enumerate([fan(p + "x"), bulb(p + "y"), fridge(), ac(p + "z")])))
    body += icons
    body += f'<div id="{p}-sky" class="abs" style="inset:0;background:linear-gradient(180deg,rgba(255,120,60,.35),rgba(255,120,60,0) 60%);opacity:0"></div>'
    body += chip(p + "-ev", "সন্ধ্যা: সবাই একসাথে!", 1300, 110, 54, ORANGE)
    body += f'<div class="t" style="left:1300px;top:250px;transform:translate(-50%,-50%) rotate(-5deg)"><div id="{p}-st" style="font-size:100px;color:#fff;background:{RED};border-radius:24px;padding:6px 40px 0">লোডশেডিং</div></div>'
    js = f"rise(tl,'#{p}-water',0);"
    js += "".join(f"pop(tl,'#{p}-hg{k}',{c.f(11,0.3)+0.12*k});pop(tl,'#{p}-tg{k}',{c.f(11,0.4)+0.12*k});" for k in range(4))
    js += f"spin(tl,'#{p}-imp',{c.t(12,0)},{c.dur-c.t(12,0)},{(c.dur-c.t(12,0))*1.2});"
    js += f"tl.fromTo('#{p}-pipe',{{strokeDasharray:'40 30',strokeDashoffset:0}},{{strokeDashoffset:-700,duration:{c.dur-c.t(12,0)},ease:'none'}},{c.t(12,0)});"
    js += f"pop(tl,'#{p}-l0',{c.t(13,0)});pop(tl,'#{p}-l1',{c.t(14,0)});"
    js += "".join(f"pop(tl,'#{p}-ic{k}',{c.f(15,0.45+0.13*k)});" for k in range(4))
    ev = c.t(16, 0)
    js += f"tl.to('#{p}-sky',{{opacity:1,duration:0.6}},{ev});pop(tl,'#{p}-ev',{ev+0.1});"
    js += "".join(f"tl.to('#{p}-t{k}-flow',{{opacity:1,duration:0.2}},{c.f(16,0.5)+0.15*k});" for k in range(4))
    js += f"tl.to('#{p}-water',{{scaleY:0.25,transformOrigin:'50% 100%',duration:{max(1.0, c.end(17)-c.t(17,0))},ease:'power1.in'}},{c.t(17,0)});"
    js += f"tl.to('#{p}-t1-flow,#{p}-t3-flow',{{opacity:0,duration:0.2}},{c.f(18,0.55)});"
    js += f"tl.to('#{p}-x1,#{p}-x3',{{opacity:1,duration:0.2}},{c.f(18,0.55)});tl.to('#{p}-h1-win,#{p}-h3-win',{{fill:'#5D6E6B',duration:0.2}},{c.f(18,0.55)});"
    js += f"tl.fromTo('#{p}-st',{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:0.25,ease:'power4.in'}},{c.find(19,'লোডশেডিং')-0.1});"
    SFX.append(("stamp", c.s + c.find(19, 'লোডশেডিং') + 0.12, 0.7))
    return body, js


@S([20])
def _(c):
    p = c.sid
    body = card(p + "-c1", 620, 450, 640, 360, f'<div style="text-align:center;padding-top:60px"><div style="font-size:120px;font-weight:800;color:{ORANGE}">লোড</div><div style="font-size:72px;font-weight:800">= চাপ</div></div>')
    body += card(p + "-c2", 1300, 450, 640, 360, f'<div style="text-align:center;padding-top:60px"><div style="font-size:120px;font-weight:800;color:{ORANGE}">শেডিং</div><div style="font-size:72px;font-weight:800">= কমানো</div></div>')
    js = f"pop(tl,'#{p}-c1',{c.find(20,'লোড')});pop(tl,'#{p}-c2',{c.find(20,'শেডিং')});"
    return body, js


# --- P2: electricity cannot wait ---
@S([21, 22, 23])
def _(c):
    p = c.sid
    tank = f'<rect x="-120" y="-110" width="240" height="220" rx="18" fill="#E9F3F2" stroke="{INK}" stroke-width="8"/><rect x="-114" y="-20" width="228" height="124" fill="{WATER}"/>'
    bolt = f'<path d="M30,-120 L-50,20 L0,20 L-30,120 L60,-30 L10,-30 L50,-120 Z" fill="{YEL}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    body = chip(p + "-q", "বিদ্যুৎ = আরও জটিল", 960, 100, 60, ORANGE)
    body += svg(g(620, 480, 1.3, tank, p + "-tk") + g(1300, 480, 1.2, bolt, p + "-bo"))
    body += text(p + "-a", "জমানো যায় ✓".replace(" ✓", ""), 620, 740, 70) + text(p + "-b", "জমানো প্রায় যায় না", 1300, 740, 70, "y")
    body += svg(f'<path id="{p}-ok" d="M560,800 l40,40 l80,-80" fill="none" stroke="{GREEN}" stroke-width="18" stroke-linecap="round" opacity="0"/>'
                f'<path id="{p}-no" d="M1240,180 l120,120 m0,-120 l-120,120" stroke="{RED}" stroke-width="20" stroke-linecap="round" opacity="0"/>')
    js = (f"pop(tl,'#{p}-q',{c.t(21,0)});pop(tl,'#{p}-tk',{c.t(22,0)});fade(tl,'#{p}-a',{c.find(22,'জমিয়ে')});tl.to('#{p}-ok',{{opacity:1,duration:0.2}},{c.find(22,'যায়')});"
          f"pop(tl,'#{p}-bo',{c.find(23,'বিদ্যুৎ')});fade(tl,'#{p}-b',{c.find(23,'জমিয়ে')});tl.to('#{p}-no',{{opacity:1,duration:0.2}},{c.find(23,'প্রায়')});")
    return body, js


@S([24, 25])
def _(c):
    p = c.sid
    sw = f'<rect x="-70" y="-110" width="140" height="220" rx="20" fill="#F4F8F7" stroke="{INK}" stroke-width="7"/><g id="{p}-tog"><rect x="-34" y="-70" width="68" height="70" rx="12" fill="{ORANGE}" stroke="{INK}" stroke-width="6"/></g>'
    body = svg(g(420, 430, 1.2, sw, p + "-sw") +
               f'<path id="{p}-wire" d="M520,430 L1300,430" stroke="{YEL}" stroke-width="12" stroke-dasharray="30 20" opacity="0"/>' +
               g(1450, 430, 1.3, plant(p), p + "-pl"))
    body += text(p + "-a", "ঠিক সেই মুহূর্তে", 960, 250, 72, "y")
    bal = f'''<path d="M0,-10 L0,120 M-80,120 L80,120" stroke="{INK}" stroke-width="10"/><g id="{p}-beam"><path d="M-260,-10 L260,-10" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>
<path d="M-260,-10 L-310,80 L-210,80 Z M260,-10 L210,80 L310,80 Z" fill="#fff" stroke="{INK}" stroke-width="6"/></g>'''
    body += svg(g(960, 640, 1.0, bal, p + "-bal"))
    body += chip(p + "-u", "উৎপাদন", 700, 790, 50, YEL, INK) + chip(p + "-k", "খরচ", 1220, 790, 50, YEL, INK)
    sw_t = c.find(24, 'সুইচ')
    js = (f"pop(tl,'#{p}-sw',0.05);pop(tl,'#{p}-pl',0.2);tl.to('#{p}-tog',{{y:70,duration:0.12}},{sw_t+0.3});"
          f"tl.to('#{p}-wire',{{opacity:1,duration:0.1}},{sw_t+0.35});tl.fromTo('#{p}-wire',{{strokeDashoffset:0}},{{strokeDashoffset:-400,duration:3,ease:'none'}},{sw_t+0.35});"
          f"focus(tl,'#{p}-a',{c.find(24,'ঠিক')});"
          f"rise(tl,'#{p}-bal',{c.t(25,0)});tl.fromTo('#{p}-beam',{{rotation:-8}},{{rotation:0,duration:1.2,ease:'elastic.out(1,0.4)',svgOrigin:'0 -10'}},{c.find(25,'সমান')});"
          f"pop(tl,'#{p}-u',{c.find(25,'উৎপাদন')});pop(tl,'#{p}-k',{c.find(25,'খরচ')});")
    SFX.append(("click", c.s + sw_t + 0.3, 0.8))
    return body, js


@S([26])
def _(c):
    p = c.sid
    scr = "".join(f'<rect x="{x}" y="200" width="300" height="190" rx="14" fill="#0E3B37" stroke="{INK}" stroke-width="7"/>'
                  f'<path id="{p}-g{k}" d="M{x+20},330 l40,-30 l40,20 l40,-60 l40,30 l40,-40 l40,20" fill="none" stroke="{YEL}" stroke-width="7" stroke-linejoin="round"/>' for k, x in enumerate((500, 810, 1120)))
    desk = f'<rect x="420" y="560" width="1080" height="40" rx="10" fill="#8B6B4A" stroke="{INK}" stroke-width="6"/>'
    body = svg(scr + g(960, 500, .85, person(p + "-op", style="short", shirt=GREEN), p + "-per") + f'<rect x="420" y="630" width="1080" height="150" rx="14" fill="#8B6B4A" stroke="{INK}" stroke-width="6"/><rect x="420" y="630" width="1080" height="26" rx="10" fill="#A57D55" stroke="{INK}" stroke-width="6"/>')
    body += chip(p + "-a", "জাতীয় গ্রিড নিয়ন্ত্রণ কেন্দ্র", 960, 120, 58, ORANGE)
    js = (f"pop(tl,'#{p}-a',{c.find(26,'জাতীয়')});rise(tl,'#{p}-per',0.1);"
          + "".join(f"tl.fromTo('#{p}-g{k}',{{strokeDasharray:'400 400',strokeDashoffset:400}},{{strokeDashoffset:0,duration:1.2}},{0.2+0.3*k});" for k in range(3))
          + f"blink(tl,'#{p}-op-eyes',{c.f(26,0.6)});")
    return body, js


@S([27, 28, 29, 30])
def _(c):
    p = c.sid
    ticks = "".join(f'<path d="M0,-200 L0,-170" stroke="{INK}" stroke-width="6" transform="rotate({a})"/>' for a in range(-80, 81, 20))
    gauge = (f'<path d="M-200,0 A200,200 0 0 1 200,0" fill="#fff" stroke="{INK}" stroke-width="10"/>{ticks}'
             f'<path d="M-200,0 A200,200 0 0 1 -130,-152" fill="none" stroke="{RED}" stroke-width="22"/>'
             f'<g id="{p}-nd"><path d="M0,0 L0,-160" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round"/></g><circle r="18" fill="{INK}"/>'
             f'<text id="{p}-hz" x="0" y="80" font-size="80" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">৫০ হার্জ</text>')
    pulse = f'<path id="{p}-pl" d="M200,250 L520,250 L560,170 L600,330 L640,250 L760,250 L800,170 L840,330 L880,250 L1000,250" fill="none" stroke="{YEL}" stroke-width="10" stroke-linejoin="round"/>'
    plants = "".join(g(1260 + k * 200, 650, .6, plant(f"{p}-p{k}"), f"{p}-pg{k}") for k in range(3))
    body = svg(pulse + g(600, 680, 1.0, gauge, p + "-ga") + plants)
    body += chip(p + "-a", "ফ্রিকোয়েন্সি = গ্রিডের নাড়ি", 1300, 250, 54, ORANGE)
    t29 = c.t(29, 0); t30 = c.t(30, 0)
    js = (f"tl.fromTo('#{p}-pl',{{strokeDasharray:'1200 1200',strokeDashoffset:1200}},{{strokeDashoffset:0,duration:1.5}},{c.t(27,0)});"
          f"pop(tl,'#{p}-a',{c.find(27,'স্পন্দন')});rise(tl,'#{p}-ga',{c.t(28,0)});"
          + "".join(f"pop(tl,'#{p}-pg{k}',{c.t(28,0)+0.2+0.15*k});" for k in range(3))
          + f"tl.fromTo('#{p}-nd',{{rotation:0}},{{rotation:-55,duration:{max(1.5, t30-t29)},ease:'power1.in',svgOrigin:'0 0'}},{c.find(29,'নিচে')-0.4});"
          f"tl.to('#{p}-hz',{{fill:'{RED}',duration:0.3}},{c.find(29,'নামতে')});"
          + "".join(f"tl.to('#{p}-pg{k}',{{opacity:0.25,duration:0.15}},{c.find(30,'একটা')+0.45*k});" for k in range(3)))
    return body, js


@S([31], dark=True)
def _(c):
    p = c.sid
    bl = "".join(f'<rect class="{p}-bd" x="{x}" y="{780-h}" width="120" height="{h}" fill="#2C5A56" stroke="{INK}" stroke-width="5"/>'
                 + "".join(f'<rect class="{p}-w" x="{x+18+cx*48}" y="{780-h+30+ry*70}" width="30" height="36" fill="{YEL}"/>' for cx in range(2) for ry in range(int(h/70)-1))
                 for x, h in [(360, 360), (500, 480), (640, 300), (780, 560), (920, 420), (1060, 520), (1200, 340), (1340, 460), (1480, 380)])
    body = svg(bl + f'<rect x="300" y="780" width="1320" height="20" fill="{INK}"/>')
    body += text(p + "-a", "পুরো দেশ অন্ধকার?", 960, 170, 100, "y")
    js = f"focus(tl,'#{p}-a',{c.t(31,0)});tl.to('.{p}-w',{{fill:'#33403E',duration:0.1,stagger:{{each:0.04,from:'random'}}}},{c.find(31,'অন্ধকার')});"
    return body, js


@S([32, 33])
def _(c):
    p = c.sid
    body = svg(g(620, 540, 1.4, calendar("অক্টোবর ২০২২", "৪", "দুপুর"), p + "-cal") + g(1300, 450, 1.3, clock(p + "-ck", 2, 0), p + "-clk"))
    body += chip(p + "-a", "গ্রিড বিপর্যয়", 620, 110, 60, RED)
    body += chip(p + "-b", "~৭ ঘণ্টা কারেন্ট নেই", 1300, 760, 56, YEL, INK)
    js = (f"pop(tl,'#{p}-cal',{c.t(32,0)});pop(tl,'#{p}-a',{c.find(32,'বিপর্যয়')});pop(tl,'#{p}-clk',{c.t(33,0)});"
          f"tl.to('#{p}-ck-h',{{rotation:'+=210',duration:2,ease:'power1.inOut',svgOrigin:'0 0'}},{c.find(33,'সাত')});"
          f"tl.to('#{p}-ck-m',{{rotation:'+=2520',duration:2,ease:'power1.inOut',svgOrigin:'0 0'}},{c.find(33,'সাত')});"
          f"pop(tl,'#{p}-b',{c.find(33,'ঘণ্টা')});")
    return body, js


@S([34, 35])
def _(c):
    p = c.sid
    cells = ""
    for r in range(2):
        for k in range(3):
            x, y = 560 + k * 400, 380 + r * 290
            cells += f'<g id="{p}-a{r*3+k}"><rect x="{x-170}" y="{y-120}" width="340" height="240" rx="24" fill="#2C5A56" stroke="{INK}" stroke-width="6"/>{g(x, y+10, .8, house(f"{p}-h{r*3+k}"))}</g>'
    body = svg(cells)
    body += text(p + "-t", "পালা করে", 960, 110, 76, "y")
    t0 = c.t(34, 0); t35 = c.t(35, 0)
    js = "".join(f"pop(tl,'#{p}-a{k}',{t0+0.08*k});" for k in range(6))
    order = [0, 4, 2, 3, 1, 5]
    step = max(0.5, (c.dur - t35 - 0.3) / 6)
    for n, k in enumerate(order):
        at = round(t35 + n * step, 3)
        js += f"tl.to('#{p}-h{k}-win',{{fill:'#5D6E6B',duration:0.1}},{at});tl.to('#{p}-a{k} rect',{{fill:'#163B38',duration:0.1}},{at});"
        js += f"tl.to('#{p}-h{k}-win',{{fill:'{YEL}',duration:0.1}},{at+step});tl.to('#{p}-a{k} rect',{{fill:'#2C5A56',duration:0.1}},{at+step});"
    js += f"pop(tl,'#{p}-t',{c.find(35,'পালা')});"
    return body, js


# --- P3: fuel ---
@S([36, 37])
def _(c):
    p = c.sid
    body = svg(bars_svg(p, [("কেন্দ্র", 29000, YEL, "২৯,০০০"), ("দেওয়া যায় না", 17000, WHITE, "১৭,০০০ ?")], x0=640, y0=360, bw=960, bh=110, gap=110))
    body += text(p + "-q", "?", 1700, 230, 200, "y")
    js = (f"grow(tl,'#{p}-b0',{c.find(37,'কেন্দ্র')},0.8);fade(tl,'#{p}-v0',{c.find(37,'ঊনত্রিশ') if False else c.f(37,0.35)});"
          f"grow(tl,'#{p}-b1',{c.f(37,0.55)},0.8);fade(tl,'#{p}-v1',{c.f(37,0.7)});pop(tl,'#{p}-q',{c.t(36,0)});")
    return body, js


@S([38])
def _(c):
    p = c.sid
    body = svg(g(960, 400, 1.6, flame(p + "-fl"), p + "-f"))
    body += text(p + "-a", "জ্বালানি", 960, 730, 160, "y")
    js = (f"pop(tl,'#{p}-f',0.1);focus(tl,'#{p}-a',{c.find(38,'জ্বালানি')});"
          f"tl.to('#{p}-fl',{{scaleX:0.9,scaleY:1.06,duration:0.3,yoyo:true,repeat:{int(c.dur*3)},transformOrigin:'50% 100%'}},0);")
    return body, js


@S([39, 40])
def _(c):
    p = c.sid
    body = svg(g(760, 520, 1.6, stove(p, fire=True), p + "-st") + g(760, 470, 1.3, pot(), p + "-pot") + g(1400, 400, 1.2, plant(p + "-pl"), p + "-plg"))
    body += f'<div class="t" style="left:1080px;top:400px;transform:translate(-50%,-50%)"><div id="{p}-eq" style="font-size:120px;color:{YEL}">=</div></div>'
    body += chip(p + "-a", "গ্যাস নেই = রান্না নেই", 960, 820, 60, RED)
    gas = c.find(40, 'গ্যাস')
    js = (f"pop(tl,'#{p}-st',{c.t(39,0)});pop(tl,'#{p}-plg',{c.find(39,'বিদ্যুৎকেন্দ্র')});pop(tl,'#{p}-eq',{c.find(39,'চুলার')});"
          f"pop(tl,'#{p}-pot',{c.t(40,0)});tl.to('#{p}-fire',{{opacity:0,scaleY:0,transformOrigin:'50% 100%',duration:0.3}},{gas});"
          f"pop(tl,'#{p}-a',{c.find(40,'রান্না')});")
    return body, js


@S([41, 42, 43, 44])
def _(c):
    p = c.sid
    segs = [(43, ORANGE, "গ্যাস ৪৩%"), (27, "#5D6E6B", "কয়লা ২৭%"), (30, BLUE, "বাকি ৩০%")]
    x = 260; out = ""
    for k, (v, col, lab) in enumerate(segs):
        w = 1400 * v / 100
        out += (f'<rect id="{p}-s{k}" x="{x}" y="380" width="{w}" height="170" fill="{col}" stroke="{INK}" stroke-width="6"/>'
                f'<text id="{p}-l{k}" x="{x+w/2}" y="490" font-size="62" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">{lab}</text>')
        x += w
    body = svg(out)
    body += chip(p + "-a", "মোট ক্ষমতা (মে ২০২৬)", 960, 250, 56, INK)
    body += svg(g(560, 730, .55, flame(p + "-ff")) + g(960, 730, .55, drum()) + g(1260, 730, .5, solar()) + g(1560, 730, .5, pylon()))
    body += text(p + "-r", "তেল · সৌর · ভারত থেকে আমদানি", 1300, 860, 46)
    js = (f"pop(tl,'#{p}-a',{c.find(42,'মোট')});grow(tl,'#{p}-s0',{c.find(42,'তেতাল্লিশ') if False else c.f(42,0.55)},0.8);fade(tl,'#{p}-l0',{c.f(42,0.7)});"
          f"grow(tl,'#{p}-s1',{c.find(43,'কয়লা')},0.6);fade(tl,'#{p}-l1',{c.f(43,0.6)});grow(tl,'#{p}-s2',{c.t(44,0)},0.6);fade(tl,'#{p}-l2',{c.f(44,0.3)});"
          f"fade(tl,'#{p}-r',{c.f(44,0.4)});")
    return body, js


# --- P4: LNG ---
@S([45])
def _(c):
    p = c.sid
    HS = [420, 380, 330, 270, 210]
    bars = "".join(f'<rect id="{p}-b{k}" x="{560+k*170}" y="{760-h}" width="120" height="{h}" rx="10" fill="{ORANGE}" stroke="{INK}" stroke-width="5"/>' for k, h in enumerate(HS))
    body = svg(bars + f'<path id="{p}-ar" d="M560,260 L1380,620" stroke="{YEL}" stroke-width="16" stroke-linecap="round"/><path d="M1380,620 l-60,-6 m60,6 l-26,-54" stroke="{YEL}" stroke-width="16" stroke-linecap="round"/>' + g(380, 600, .9, rig(), p + "-rig"))
    body += chip(p + "-a", "দেশের গ্যাস কমছে", 960, 140, 60, ORANGE)
    body += text(p + "-n", "(ধারণা দেখানোর জন্য, আসল মাপে না)", 1000, 840, 34)
    js = (f"pop(tl,'#{p}-rig',0.05);pop(tl,'#{p}-a',{c.find(45,'কমছে')-0.3});"
          + "".join(f"tl.fromTo('#{p}-b{k}',{{attr:{{y:760,height:0}}}},{{attr:{{y:{760-h},height:{h}}},duration:0.5}},{0.2+0.15*k});" for k, h in enumerate(HS))
          + f"tl.fromTo('#{p}-ar',{{strokeDasharray:'900 900',strokeDashoffset:900}},{{strokeDashoffset:0,duration:0.8}},{c.find(45,'কমছে')});fade(tl,'#{p}-n',1.0);")
    return body, js


@S([46, 47])
def _(c):
    p = c.sid
    th = (f'<rect x="-30" y="-200" width="60" height="320" rx="30" fill="#fff" stroke="{INK}" stroke-width="7"/>'
          f'<rect id="{p}-tf" x="-14" y="-40" width="28" height="160" rx="14" fill="{BLUE}"/><circle cy="150" r="55" fill="{BLUE}" stroke="{INK}" stroke-width="7"/>')
    body = svg(waves(p + "-wv", 700) + g(760, 600, 1.4, ship(p), p + "-sh") + g(1560, 430, 1.0, th, p + "-th"))
    body += chip(p + "-a", "এলএনজি = তরল গ্যাস", 760, 160, 60, ORANGE)
    body += text(p + "-c", "মাইনাস ১৬২°C", 1560, 760, 64, "y")
    js = (f"tl.fromTo('#{p}-sh',{{x:-500}},{{x:0,duration:2.2,ease:'power2.out'}},0);tl.fromTo('#{p}-wv',{{x:0}},{{x:-120,duration:{c.dur},ease:'none'}},0);"
          f"pop(tl,'#{p}-a',{c.find(46,'এলএনজি')});rise(tl,'#{p}-th',{c.t(47,0)});"
          f"tl.fromTo('#{p}-tf',{{scaleY:1}},{{scaleY:0.15,transformOrigin:'50% 100%',duration:1.2}},{c.find(47,'ঠান্ডা')});pop(tl,'#{p}-c',{c.find(47,'মাইনাস')});")
    return body, js


def fsru(p):
    return (f'<path d="M-200,0 L200,0 L170,60 L-180,60 Z" fill="#5D6E6B" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<ellipse cx="{x}" cy="-30" rx="46" ry="34" fill="#F4F8F7" stroke="{INK}" stroke-width="5"/>' for x in (-120, -20, 80))
            + f'<rect x="140" y="-80" width="40" height="80" fill="#F4F8F7" stroke="{INK}" stroke-width="5"/>')


@S([48, 49])
def _(c):
    p = c.sid
    body = svg(waves(p + "-wv", 700) + g(560, 620, 1.1, fsru(p + "a"), p + "-f1") + g(1000, 620, 1.1, fsru(p + "b"), p + "-f2")
               + f'<path id="{p}-pipe" d="M560,690 Q900,820 1500,760 L1700,760" fill="none" stroke="{ORANGE}" stroke-width="16"/>'
               + g(1700, 650, .8, plant(p + "-pl"), p + "-pl"))
    body += chip(p + "-a", "ভাসমান টার্মিনাল", 760, 170, 60, ORANGE)
    body += text(p + "-n", "মাত্র ২টা!", 1300, 350, 120, "y")
    js = (f"pop(tl,'#{p}-f1',{c.t(48,0)});pop(tl,'#{p}-a',{c.find(48,'ভাসমান')});"
          f"tl.fromTo('#{p}-pipe',{{strokeDasharray:'1400 1400',strokeDashoffset:1400}},{{strokeDashoffset:0,duration:1.2}},{c.find(48,'পাইপে')});pop(tl,'#{p}-pl',{c.find(48,'পাঠানো')});"
          f"pop(tl,'#{p}-f2',{c.find(49,'দুটো')-0.2});pop(tl,'#{p}-n',{c.find(49,'দুটো')});"
          f"tl.fromTo('#{p}-wv',{{x:0}},{{x:-120,duration:{c.dur},ease:'none'}},0);")
    return body, js


# --- P5: 2026 shock ---
@S([50, 51, 52])
def _(c):
    p = c.sid
    chart = (f'<path d="M0,0 L900,0 M0,0 L0,-360" stroke="#fff" stroke-width="6"/>'
             f'<path id="{p}-ln" d="M0,-80 L200,-90 L360,-85 L420,-300 L560,-330 L700,-260 L900,-280" fill="none" stroke="{ORANGE}" stroke-width="12" stroke-linejoin="round"/>'
             f'<text x="0" y="-380" font-size="44" font-weight="700" fill="#fff" font-family="Baloo Da 2">গ্যাসের দাম</text>')
    body = chip(p + "-y", "২০২৬", 960, 120, 72, ORANGE)
    body += text(p + "-jolt", "বড় ধাক্কা!", 960, 470, 170, "y")
    body += card(p + "-c1", 560, 440, 640, 300, f'<div style="text-align:center;padding-top:44px"><div style="font-size:60px;font-weight:800;color:{ORANGE}">মার্চ</div><div style="font-size:52px;font-weight:800;line-height:1.25">যুদ্ধের কারণে<br/>এলএনজি সরবরাহ বন্ধ</div></div>')
    body += svg(g(980, 760, .9, chart, p + "-ch"))
    body += svg(g(560, 790, .7, ship(p + "s"), p + "-sh") + f'<path id="{p}-x" d="M440,700 l240,180 m0,-180 l-240,180" stroke="{RED}" stroke-width="18" stroke-linecap="round" opacity="0"/>')
    js = (f"pop(tl,'#{p}-y',{c.t(50,0)});pop(tl,'#{p}-jolt',{c.find(50,'ধাক্কা')-0.1});shake(tl,'#{p}-jolt',{c.find(50,'ধাক্কা')+0.25},6);out(tl,'#{p}-jolt',{c.t(51,0)-0.25});pop(tl,'#{p}-c1',{c.t(51,0)});pop(tl,'#{p}-sh',{c.find(51,'এল-এন-জি') if False else c.f(51,0.55)});"
          f"tl.to('#{p}-x',{{opacity:1,duration:0.2}},{c.find(51,'বন্ধ')});"
          f"fade(tl,'#{p}-ch',{c.t(52,0)});tl.fromTo('#{p}-ln',{{strokeDasharray:'1200 1200',strokeDashoffset:1200}},{{strokeDashoffset:0,duration:1.3}},{c.t(52,0)});")
    return body, js


@S([53, 54])
def _(c):
    p = c.sid
    fires = "".join(g(x, 520, s, flame(f"{p}-fl{k}"), f"{p}-fg{k}") for k, (x, s) in enumerate([(700, .7), (800, .9), (900, .6)]))
    body = svg(waves(p + "-wv", 700) + g(800, 620, 1.3, fsru(p + "a"), p + "-f1") + fires)
    body += chip(p + "-d", "২১ জুলাই: আগুন", 800, 160, 62, RED)
    body += card(p + "-c", 1450, 420, 620, 340, f'<div style="text-align:center;padding-top:36px"><div style="font-size:52px;font-weight:800">প্রতিদিন হারাল</div><div style="font-size:86px;font-weight:800;color:{ORANGE}">~৪৫ কোটি</div><div style="font-size:48px;font-weight:700">ঘনফুট গ্যাস</div></div>')
    js = (f"pop(tl,'#{p}-f1',0.05);pop(tl,'#{p}-d',{c.find(53,'একুশে') if False else c.f(53,0.2)});"
          + "".join(f"pop(tl,'#{p}-fg{k}',{c.find(53,'আগুন')+0.1*k});tl.to('#{p}-fl{k}',{{scaleY:1.15,duration:0.25,yoyo:true,repeat:{int(c.dur*4)},transformOrigin:'50% 100%'}},{c.find(53,'আগুন')});" for k in range(3))
          + f"pop(tl,'#{p}-c',{c.t(54,0)});tl.fromTo('#{p}-wv',{{x:0}},{{x:-120,duration:{c.dur},ease:'none'}},0);")
    SFX.append(("boom", c.s + c.find(53, 'আগুন'), 0.5))
    return body, js


@S([55])
def _(c):
    p = c.sid
    rain = "".join(f'<path class="{p}-r" d="M{x},{y} l-20,50" stroke="#CFE8F5" stroke-width="5" stroke-linecap="round"/>' for x, y in [(x, (x * 37) % 300 + 100) for x in range(300, 1700, 70)])
    body = svg(f'<g id="{p}-cl"><ellipse cx="760" cy="200" rx="260" ry="90" fill="#5D6E6B"/><ellipse cx="1100" cy="180" rx="300" ry="100" fill="#4E5E5B"/></g>' + rain
               + f'<g id="{p}-w1">{waves(p + "-wa", 640, "#CFE8F5")}</g>' + g(1000, 600, 1.1, fsru(p + "b"), p + "-f"))
    body += chip(p + "-a", "আগস্ট: উত্তাল সাগর, আরেকটাও বন্ধ", 960, 860, 56, INK)
    js = (f"tl.fromTo('.{p}-r',{{y:-60}},{{y:220,duration:0.5,repeat:{int(c.dur*2)},ease:'none'}},0);"
          f"tl.to('#{p}-f',{{rotation:6,svgOrigin:'1000 600',duration:0.6,yoyo:true,repeat:{int(c.dur*1.6)},ease:'sine.inOut'}},0);"
          f"tl.fromTo('#{p}-w1',{{y:0}},{{y:-30,duration:0.5,yoyo:true,repeat:{int(c.dur*2)}}},0);pop(tl,'#{p}-a',{c.find(55,'উত্তাল')});")
    return body, js


@S([56, 57, 58])
def _(c):
    p = c.sid
    body = svg(bars_svg(p, [("ক্ষমতা", 29000, YEL, "~২৯,০০০"), ("উৎপাদন", 15400, ORANGE, "~১৫,৪০০")], x0=560, y0=300, bw=1000, bh=110, gap=100))
    body += chip(p + "-a", "আগস্টের এক দিন", 960, 150, 56, INK)
    body += text(p + "-h", "মাত্র অর্ধেকের একটু বেশি", 960, 690, 64, "y")
    body += svg(g(400, 815, .4, moon(), p + "-mn"))
    body += chip(p + "-n", "মাঝরাতে লোডশেডিং: ৩,০০০+ মেগাওয়াট", 1000, 815, 50, RED)
    js = (f"pop(tl,'#{p}-a',{c.find(56,'আগস্টের')});grow(tl,'#{p}-b0',{c.f(56,0.4)},0.6);fade(tl,'#{p}-v0',{c.f(56,0.5)});"
          f"grow(tl,'#{p}-b1',{c.f(56,0.6)},0.9);fade(tl,'#{p}-v1',{c.f(56,0.8)});focus(tl,'#{p}-h',{c.t(57,0)});"
          f"pop(tl,'#{p}-mn',{c.find(58,'মাঝরাতে')});pop(tl,'#{p}-n',{c.find(58,'লোডশেডিং')});")
    return body, js


@S([59])
def _(c):
    p = c.sid
    body = svg(g(960, 560, 1.8, stove(p, fire=False), p + "-st") + g(960, 500, 1.4, pot(), p + "-pot"))
    body += text(p + "-a", "চুলা আছে", 420, 170, 90) + text(p + "-b", "গ্যাস নেই", 1500, 170, 90, "y")
    js = f"pop(tl,'#{p}-st',0.05);pop(tl,'#{p}-pot',0.15);focus(tl,'#{p}-a',{c.t(59,0)});focus(tl,'#{p}-b',{c.find(59,'গ্যাস')});"
    return body, js


# --- P6: money ---
@S([60, 61, 62])
def _(c):
    p = c.sid
    body = svg(g(620, 470, 1.4, drum(), p + "-dr") + g(1300, 470, 1.0, f'<circle r="120" fill="{YEL}" stroke="{INK}" stroke-width="8"/><text x="0" y="50" font-size="160" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Baloo Da 2">$</text>', p + "-usd"))
    body += chip(p + "-a", "তেলের বিদ্যুৎ = অনেক দামি", 620, 760, 54, RED)
    body += chip(p + "-b", "কিনতে হয় ডলারে", 1300, 760, 54, YEL, INK)
    body += text(p + "-q", "তেল দিয়ে চালালে?", 960, 140, 72, "y")
    js = (f"focus(tl,'#{p}-q',{c.t(60,0)});pop(tl,'#{p}-dr',{c.find(60,'তেলের')});pop(tl,'#{p}-a',{c.find(61,'দামি')-0.2});"
          f"pop(tl,'#{p}-usd',{c.find(62,'ডলারে')-0.3});pop(tl,'#{p}-b',{c.find(62,'ডলারে')});")
    return body, js


@S([63, 64, 65])
def _(c):
    p = c.sid
    body = chip(p + "-t", "টাকার হিসাব", 960, 130, 64, ORANGE)
    body += card(p + "-buy", 560, 430, 560, 330, f'<div style="text-align:center;padding-top:40px"><div style="font-size:60px;font-weight:800">কেনে</div><div style="font-size:120px;font-weight:800;color:{RED}">▲ বেশি</div></div>')
    body += card(p + "-sell", 1360, 430, 560, 330, f'<div style="text-align:center;padding-top:40px"><div style="font-size:60px;font-weight:800">বেচে</div><div style="font-size:120px;font-weight:800;color:{GREEN}">▼ কম</div></div>')
    body += svg(g(960, 760, .9, money(p, 5), p + "-mo"))
    body += chip(p + "-d", "বকেয়া জমে", 1350, 780, 56, RED)
    js = (f"pop(tl,'#{p}-t',{c.t(63,0)});pop(tl,'#{p}-buy',{c.find(64,'কেনে')});pop(tl,'#{p}-sell',{c.find(64,'বেচে')});"
          f"tl.fromTo('.{p}-note',{{opacity:0}},{{opacity:1,duration:0.2,stagger:0.18}},{c.t(65,0)});pop(tl,'#{p}-d',{c.find(65,'বকেয়া')});")
    return body, js


@S([66])
def _(c):
    p = c.sid
    body = chip(p + "-a", "ফেব্রুয়ারি ২০২৬: বিদ্যুৎকেন্দ্রের পাওনা", 960, 170, 56, INK)
    body += text(p + "-n", "০", 960, 440, 220, "y")
    body += text(p + "-u", "কোটি টাকা", 960, 640, 90)
    body += svg(g(400, 800, .7, money(p + "a", 4)) + g(1520, 800, .7, money(p + "b", 4)))
    k = c.find(66, 'ছেচল্লিশ') if False else c.f(66, 0.55)
    js = (f"pop(tl,'#{p}-a',0.05);count(tl,'{p}-n',46000,{k},1.6,n=>'~'+bnc(n));fade(tl,'#{p}-u',{k+0.8});")
    SFX.append(("tick", c.s + k, 0.5))
    return body, js


@S([67, 68])
def _(c):
    p = c.sid
    body = svg(g(560, 450, 1.4, plant(p + "-pl", lit=False), p + "-pg") + g(1320, 470, 1.3, bus(p), p + "-bus") + g(1320, 740, .8, gauge_fuel(p + "-fu"), p + "-fg"))
    body += chip(p + "-a", "পাওনা নেই → জ্বালানি নেই", 560, 760, 52, RED)
    body += text(p + "-b", "তেল ছাড়া বাস", 1320, 180, 80, "y")
    js = (f"pop(tl,'#{p}-pg',{c.t(67,0)});pop(tl,'#{p}-a',{c.find(67,'জ্বালানি')});tl.to('#{p}-pl-smoke',{{opacity:0,duration:0.5}},{c.find(67,'পারে')});"
          f"pop(tl,'#{p}-bus',{c.find(68,'বাসের')-0.6});pop(tl,'#{p}-fg',{c.find(68,'তেল')});focus(tl,'#{p}-b',{c.find(68,'তেল')});"
          f"tl.fromTo('#{p}-fu-needle',{{rotation:40}},{{rotation:-75,duration:1,svgOrigin:'0 30'}},{c.find(68,'তেল')});")
    return body, js


# --- P7: pipes / local faults ---
@S([69, 70, 71])
def _(c):
    p = c.sid
    body = svg(f'''<rect x="300" y="260" width="300" height="260" rx="20" fill="#E9F3F2" stroke="{INK}" stroke-width="8"/><rect x="304" y="330" width="292" height="186" fill="{WATER}"/>
<path id="{p}-big" d="M600,460 L1000,460" stroke="{WATER_D}" stroke-width="60"/>
<path id="{p}-thin" d="M1000,460 L1500,460" stroke="{WATER_D}" stroke-width="14"/>''' + g(1620, 460, .9, house(p + "-h")))
    body += chip(p + "-a", "এবার পাইপের কথা", 960, 140, 62, ORANGE)
    body += chip(p + "-b", "সরু পাইপ", 1250, 590, 54, YEL, INK)
    body += text(p + "-c", "বিদ্যুতেও তাই", 960, 800, 90, "y")
    js = (f"pop(tl,'#{p}-a',{c.t(69,0)});tl.fromTo('#{p}-big',{{strokeDasharray:'60 30',strokeDashoffset:0}},{{strokeDashoffset:-600,duration:{c.dur},ease:'none'}},0);"
          f"pop(tl,'#{p}-b',{c.find(70,'সরু')});tl.fromTo('#{p}-thin',{{scaleY:1}},{{scaleY:1.6,duration:0.2,yoyo:true,repeat:5,svgOrigin:'1250 460'}},{c.find(70,'সরু')});"
          f"focus(tl,'#{p}-c',{c.t(71,0)});")
    return body, js


@S([72, 73])
def _(c):
    p = c.sid
    chain = [(260, plant(p + "-pl"), .8, "কেন্দ্র"), (620, pylon(), .9, "বড় লাইন"), (980, substation(), .8, "সাবস্টেশন"), (1340, transformer(p + "-tr"), .9, "ট্রান্সফরমার"), (1680, house(p + "-h"), .8, "তোমার বাসা")]
    out = f'<path id="{p}-wire" d="M340,400 L1600,400" stroke="{YEL}" stroke-width="8" stroke-dasharray="30 20"/>'
    for k, (x, ic, s, lab) in enumerate(chain):
        out += g(x, 420, s, ic, f"{p}-n{k}") + f'<text id="{p}-t{k}" x="{x}" y="600" font-size="44" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">{lab}</text>'
    body = svg(out)
    ac_people = "".join(g(1100 + k * 230, 790, .5, ac(f"{p}-a{k}"), f"{p}-ac{k}") for k in range(3))
    body += svg(ac_people)
    body += chip(p + "-hot", "গরমে সবাই একসাথে", 560, 790, 52, ORANGE)
    t72 = c.t(72, 0); step = max(0.35, (c.end(72) - t72) / 6)
    js = "".join(f"pop(tl,'#{p}-n{k}',{t72+step*k});fade(tl,'#{p}-t{k}',{t72+step*k+0.1});" for k in range(5))
    js += f"tl.fromTo('#{p}-wire',{{strokeDashoffset:0}},{{strokeDashoffset:-600,duration:{c.dur},ease:'none'}},0);"
    js += f"pop(tl,'#{p}-hot',{c.t(73,0)});" + "".join(f"pop(tl,'#{p}-ac{k}',{c.find(73,'এসি')+0.15*k});" for k in range(3))
    js += f"tl.to('#{p}-tr-box rect',{{fill:'#E9925F',duration:0.8}},{c.find(73,'চাপ')});"
    return body, js


@S([74, 75, 76])
def _(c):
    p = c.sid
    sparks = "".join(f'<path class="{p}-sp" d="M0,0 l{dx},{dy}" stroke="{YEL}" stroke-width="7" stroke-linecap="round" transform="translate(560,330)"/>' for dx, dy in [(-60, -40), (50, -60), (70, 10), (-70, 20), (0, -80)])
    smoke = "".join(f'<circle class="{p}-sm" cx="{560+dx}" cy="250" r="{r}" fill="#9AA6A4" opacity="0"/>' for dx, r in [(-20, 30), (20, 40), (0, 26)])
    body = svg(g(560, 420, 1.6, transformer(p + "-tr"), p + "-tg") + sparks + smoke)
    city = "".join(f'<rect x="{1100+k*90}" y="{560-h}" width="80" height="{h}" fill="#2C5A56" stroke="{INK}" stroke-width="4"/>'
                   + "".join(f'<rect x="{1112+k*90+cx*30}" y="{560-h+20+ry*45}" width="20" height="24" fill="{YEL}"/>' for cx in range(2) for ry in range(int(h / 45) - 1))
                   for k, h in enumerate([220, 300, 180, 260, 200, 280]))
    body += svg(city + f'<rect x="1080" y="600" width="560" height="200" rx="20" fill="#0A2E2B" stroke="{INK}" stroke-width="5"/>'
                + "".join(g(1170 + k * 130, 710, .45, house(f"{p}-g{k}", lit=False)) for k in range(4)))
    body += chip(p + "-a", "শহরে আলো, তোমার গলি অন্ধকার", 1360, 160, 50, INK)
    body += chip(p + "-b", "লোডশেডিং না: স্থানীয় বিভ্রাট", 960, 860, 58, ORANGE)
    hot = c.find(74, 'গরম')
    js = (f"pop(tl,'#{p}-tg',0.05);tl.to('#{p}-tr-box rect',{{fill:'#E5484D',duration:0.6}},{hot});shake(tl,'#{p}-tg',{hot+0.3},8);"
          f"tl.fromTo('.{p}-sp',{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.15,stagger:0.05,yoyo:true,repeat:3}},{c.find(74,'বন্ধ')});"
          f"tl.to('.{p}-sm',{{opacity:.8,y:-80,duration:1.4,stagger:0.2}},{c.find(74,'পুড়েও')});"
          f"pop(tl,'#{p}-a',{c.t(75,0)});pop(tl,'#{p}-b',{c.find(76,'স্থানীয়')-0.3});")
    SFX.append(("zap", c.s + c.find(74, 'বন্ধ'), 0.5))
    return body, js


# --- P8: who gets cut ---
@S([77, 78])
def _(c):
    p = c.sid
    cups = "".join(g(560 + k * 280, 700, .8, f'<path d="M-90,-70 L90,-70 L70,90 L-70,90 Z" fill="#E9F3F2" stroke="{INK}" stroke-width="7"/><rect id="{p}-f{k}" x="-74" y="0" width="148" height="86" fill="{YEL}"/>', f"{p}-c{k}") for k in range(4))
    body = svg(g(960, 330, 1.0, f'<circle r="130" fill="{ORANGE}" stroke="{INK}" stroke-width="8"/><path d="M20,-80 L-40,10 L0,10 L-20,80 L50,-20 L10,-20 L40,-80 Z" fill="{YEL}" stroke="{INK}" stroke-width="6"/>', p + "-grid") + cups)
    body += chip(p + "-a", "জাতীয় গ্রিড", 960, 120, 56, INK)
    body += text(p + "-b", "বিতরণ কোম্পানি", 960, 860, 56)
    js = (f"pop(tl,'#{p}-grid',{c.t(77,0)});pop(tl,'#{p}-a',{c.find(78,'জাতীয়')});"
          + "".join(f"pop(tl,'#{p}-c{k}',{c.find(78,'বিতরণ')+0.15*k});tl.fromTo('#{p}-f{k}',{{attr:{{y:86,height:0}}}},{{attr:{{y:0,height:86}},duration:0.5}},{c.find(78,'ভাগ')+0.1*k});" for k in range(4))
          + f"fade(tl,'#{p}-b',{c.find(78,'বিতরণ')});")
    return body, js


@S([79, 80])
def _(c):
    p = c.sid
    body = svg(g(600, 520, 1.1, f'<path d="M-90,-70 L90,-70 L70,90 L-70,90 Z" fill="#E9F3F2" stroke="{INK}" stroke-width="7"/><rect id="{p}-cf" x="-74" y="-50" width="148" height="136" fill="{YEL}"/>', p + "-city")
               + g(1320, 520, 1.1, f'<path d="M-90,-70 L90,-70 L70,90 L-70,90 Z" fill="#E9F3F2" stroke="{INK}" stroke-width="7"/><rect id="{p}-vf" x="-74" y="-50" width="148" height="136" fill="{YEL}"/>', p + "-vil"))
    body += text(p + "-l1", "শহর", 600, 260, 80) + text(p + "-l2", "গ্রাম", 1320, 260, 80, "y")
    body += chip(p + "-a", "চাহিদার চেয়ে অনেক কম", 1320, 760, 52, RED)
    body += chip(p + "-b", "লোডশেডিং বেশি", 1320, 860, 52, ORANGE)
    body += text(p + "-src", "সূত্র: সংবাদ প্রতিবেদন", 960, 140, 36)
    js = (f"fade(tl,'#{p}-src',{c.t(79,0)});pop(tl,'#{p}-city',{c.t(79,0)});pop(tl,'#{p}-vil',{c.find(79,'গ্রামের')});fade(tl,'#{p}-l1',{c.t(79,0)});fade(tl,'#{p}-l2',{c.find(79,'গ্রামের')});"
          f"tl.to('#{p}-vf',{{attr:{{y:40,height:46}},duration:0.8}},{c.find(79,'কম')});pop(tl,'#{p}-a',{c.find(79,'কম')});"
          f"pop(tl,'#{p}-b',{c.find(80,'লোডশেডিং')});")
    return body, js


@S([81])
def _(c): return comment_scene(c, 81, "গ্রামের দর্শকরা, তোমাদের ওখানে কেমন?", ["কম", "মাঝারি", "অনেক"])


# --- P9: winter ---
@S([82, 83])
def _(c):
    p = c.sid
    fl = "".join(snow(p + "-sn", x, y, 1.0) for x, y in [(250, 180), (480, 330), (1480, 230), (1700, 420), (300, 600), (1620, 700), (900, 140)])
    body = svg(fl + g(700, 460, 1.4, ac(p + "a"), p + "-ac") + g(1220, 420, 1.3, fan(p + "f"), p + "-fn")
               + f'<path id="{p}-x1" d="M560,380 l280,160 m0,-160 l-280,160" stroke="{RED}" stroke-width="16" stroke-linecap="round" opacity="0"/>'
               + f'<path id="{p}-x2" d="M1100,300 l240,240 m0,-240 l-240,240" stroke="{RED}" stroke-width="16" stroke-linecap="round" opacity="0"/>')
    body += text(p + "-q", "শীতে কারেন্ট কম যায় কেন?", 960, 150, 80, "y")
    js = (f"tl.fromTo('.{p}-sn',{{y:-100,opacity:0}},{{y:140,opacity:1,duration:{c.dur},stagger:0.2,ease:'none'}},0);focus(tl,'#{p}-q',{c.t(82,0)});"
          f"pop(tl,'#{p}-ac',{c.find(83,'এসি')-0.2});tl.to('#{p}-x1',{{opacity:1,duration:0.2}},{c.find(83,'বন্ধ,')});"
          f"pop(tl,'#{p}-fn',{c.find(83,'ফ্যানও')-0.2});tl.to('#{p}-x2',{{opacity:1,duration:0.2}},{c.find(83,'প্রায়')});")
    return body, js


@S([84, 85])
def _(c):
    p = c.sid
    body = svg(g(520, 470, 1.4, calendar("ডিসেম্বর ২০২৫", "১৭"), p + "-cal"))
    body += text(p + "-n", "০", 1300, 400, 170, "y")
    body += text(p + "-u", "মেগাওয়াট উৎপাদন", 1300, 540, 60)
    body += chip(p + "-z", "লোডশেডিং: ০ ✓".replace(" ✓", ""), 1300, 720, 70, GREEN)
    k = c.f(84, 0.55)
    js = (f"pop(tl,'#{p}-cal',{c.t(84,0)});count(tl,'{p}-n',9800,{k},1.3,n=>'~'+bnc(n));fade(tl,'#{p}-u',{k+0.6});pop(tl,'#{p}-z',{c.find(85,'লোডশেডিং')});")
    return body, js


@S([86, 87])
def _(c):
    p = c.sid
    body = svg(tank_world(p, level=0.9))
    body += chip(p + "-a", "খোলা কল কম", 1300, 160, 58, YEL, INK)
    body += chip(p + "-b", "তবে গ্যাস কম হলে, শীতেও কোথাও কোথাও", 1180, 860, 48, RED)
    js = (f"rise(tl,'#{p}-water',0);" + "".join(f"pop(tl,'#{p}-hg{k}',{0.1+0.08*k});pop(tl,'#{p}-tg{k}',{0.2+0.08*k});" for k in range(4))
          + f"tl.to('#{p}-t0-flow',{{opacity:1,duration:0.2}},{c.find(86,'খোলা')});pop(tl,'#{p}-a',{c.find(86,'খোলা')});"
          f"spin(tl,'#{p}-imp',0,{c.dur},{c.dur*0.8});pop(tl,'#{p}-b',{c.t(87,0)});"
          f"tl.to('#{p}-x2',{{opacity:1,duration:0.2}},{c.find(87,'কারেন্ট')});tl.to('#{p}-h2-win',{{fill:'#5D6E6B',duration:0.2}},{c.find(87,'কারেন্ট')});")
    return body, js


# --- P10: solutions ---
@S([88, 89, 90, 91, 92])
def _(c):
    p = c.sid
    items = [(rig(), "দেশে নতুন গ্যাস খোঁজা", 90, "এক"), (solar(), "ছাদে-মাঠে সৌরবিদ্যুৎ", 91, "দুই"), (wrench(), "বকেয়া ঠিক, লাইন শক্ত", 92, "তিন")]
    body = text(p + "-q", "সমাধান কী?", 960, 140, 100, "y")
    body += text(p + "-e", "বিশেষজ্ঞদের কয়েকটা পথ", 960, 250, 54)
    js = f"focus(tl,'#{p}-q',{c.t(88,0)});fade(tl,'#{p}-e',{c.t(89,0)});"
    for k, (ic, lab, li, num) in enumerate(items):
        x = 420 + k * 540
        body += card(f"{p}-c{k}", x, 560, 470, 470, f'<div style="position:absolute;left:0;right:0;top:330px;text-align:center;font-size:44px;font-weight:800;line-height:1.2;padding:0 20px">{lab}</div>'
                     f'<div style="position:absolute;left:24px;top:18px;background:{ORANGE};color:#fff;border-radius:30px;padding:4px 24px 0;font-size:40px;font-weight:800">{num}</div>')
        body += svg(g(x, 540, 1.0, ic, f"{p}-i{k}"))
        js += f"pop(tl,'#{p}-c{k}',{c.t(li,0)});pop(tl,'#{p}-i{k}',{c.t(li,0)+0.15});"
    return body, js


@S([93, 94])
def _(c):
    p = c.sid
    xs = list(range(0, 25)); ys = [5, 4.5, 4.2, 4, 4, 4.3, 5, 6, 6.8, 7.2, 7.5, 7.8, 8, 8, 7.8, 7.8, 8.2, 9, 10, 10.2, 9.8, 9, 7.5, 6, 5]
    pts = " ".join(f"{200+x*50},{760-y*45}" for x, y in zip(xs, ys))
    chart = (f'<rect id="{p}-hl" x="{200+17*50}" y="250" width="{6*50}" height="510" fill="{ORANGE}" opacity="0"/>'
             f'<polyline id="{p}-ln" points="{pts}" fill="none" stroke="{YEL}" stroke-width="10" stroke-linejoin="round"/>'
             f'<path d="M200,760 L1450,760" stroke="#fff" stroke-width="6"/>'
             + "".join(f'<text x="{200+h*50}" y="810" font-size="36" font-weight="700" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">{lab}</text>' for h, lab in [(0, "রাত ১২"), (6, "সকাল ৬"), (12, "দুপুর ১২"), (18, "সন্ধ্যা ৬"), (24, "রাত ১২")]))
    body = svg(chart + g(1640, 400, .9, clock(p + "-ck", 7, 30), p + "-clk"))
    body += chip(p + "-a", "আমরা নিজেরাই পারি", 760, 140, 60, ORANGE)
    body += chip(p + "-b", "সবচেয়ে বেশি চাহিদা", 1150, 230, 48, YEL, INK)
    body += text(p + "-n", "(সাধারণ ধরন বোঝাতে আঁকা)", 820, 870, 34)
    js = (f"pop(tl,'#{p}-a',{c.t(93,0)});tl.fromTo('#{p}-ln',{{strokeDasharray:'2400 2400',strokeDashoffset:2400}},{{strokeDashoffset:0,duration:1.5}},{c.t(94,0)});"
          f"tl.fromTo('#{p}-hl',{{opacity:0}},{{opacity:.35,duration:0.4}},{c.find(94,'সময়টায়')});pop(tl,'#{p}-b',{c.find(94,'সবচেয়ে')});pop(tl,'#{p}-clk',{c.t(94,0)});fade(tl,'#{p}-n',{c.t(94,0)+1});")
    return body, js


@S([95])
def _(c):
    p = c.sid
    remote = (f'<rect x="-90" y="-180" width="180" height="360" rx="40" fill="#F4F8F7" stroke="{INK}" stroke-width="8"/>'
              f'<rect x="-60" y="-140" width="120" height="90" rx="12" fill="#0E3B37"/><text id="{p}-deg" x="0" y="-75" font-size="56" font-weight="800" fill="{YEL}" text-anchor="middle" font-family="Baloo Da 2">১৮°</text>'
              f'<circle cx="-35" cy="10" r="24" fill="{ORANGE}"/><circle cx="35" cy="10" r="24" fill="{BLUE}"/><circle cx="0" cy="90" r="30" fill="{RED}"/>')
    body = svg(g(620, 470, 1.3, remote, p + "-rm") + g(1300, 450, 1.3, bulb(p, on=True), p + "-bl"))
    body += chip(p + "-a", "এসি ২৫-২৬°", 620, 830, 60, ORANGE)
    body += chip(p + "-b", "অদরকারি বাতি বন্ধ", 1300, 830, 56, YEL, INK)
    k = c.find(95, 'এসি'); off = c.find(95, 'বাতি')
    js = (f"pop(tl,'#{p}-rm',0.05);pop(tl,'#{p}-bl',0.15);"
          + "".join(f"tl.set('#{p}-deg',{{textContent:'{d}°'}},{k+0.3+0.25*i});" for i, d in enumerate(["১৯", "২১", "২৩", "২৫", "২৬"]))
          + f"pop(tl,'#{p}-a',{k+0.4});tl.to('#{p}-glass',{{fill:'{GREY}',duration:0.15}},{off+0.4});tl.to('#{p}-glow',{{opacity:0,duration:0.15}},{off+0.4});pop(tl,'#{p}-b',{off});")
    SFX.append(("click", c.s + off + 0.4, 0.7))
    return body, js


@S([96])
def _(c):
    p = c.sid
    body = svg(tank_world(p, level=0.8))
    body += chip(p + "-a", "সবাই একটু কম = কারো কল বন্ধ না", 1250, 160, 52, GREEN)
    js = (f"rise(tl,'#{p}-water',0);" + "".join(f"pop(tl,'#{p}-hg{k}',{0.1+0.08*k});pop(tl,'#{p}-tg{k}',{0.2+0.08*k});tl.to('#{p}-t{k}-flow',{{opacity:.6,scaleX:.5,duration:0.2}},{c.f(96,0.3)+0.1*k});" for k in range(4))
          + f"spin(tl,'#{p}-imp',0,{c.dur},{c.dur*1.2});pop(tl,'#{p}-a',{c.f(96,0.55)});")
    return body, js


# --- P11: wrap-up ---
@S([97, 98])
def _(c):
    p = c.sid
    labs = ["জ্বালানি", "টাকা", "লাইন"]
    body = text(p + "-q", "লোডশেডিং ≠ শুধু কেন্দ্র কম", 960, 150, 84, "y")
    body += svg("".join(g(560 + k * 400, 500, 1.2, lock(f"{p}-l{k}", labs[k]), f"{p}-lg{k}") for k in range(3)) + g(1700, 760, .7, bulb(p + "b", on=True), p + "-bb"))
    js = f"focus(tl,'#{p}-q',{c.t(97,0)});"
    for k, w in enumerate(["জ্বালানি,", "টাকা", "লাইন,"]):
        js += f"pop(tl,'#{p}-lg{k}',{c.find(98,w)});"
    lk = c.find(98, 'আটকালেই')
    js += f"tl.to('#{p}-l1-sh',{{y:30,duration:0.15}},{lk});shake(tl,'#{p}-lg1',{lk},4);tl.to('#{p}b-glass',{{fill:'{GREY}',duration:0.1}},{lk+0.3});tl.to('#{p}b-glow',{{opacity:0,duration:0.1}},{lk+0.3});"
    SFX.append(("click", c.s + lk, 0.7))
    return body, js


@S([99], dark=True)
def _(c):
    p = c.sid
    body = svg(g(960, 470, 1.4, person(p + "-pp", style="short", shirt=GREEN, mood="o"), p + "-per") + f'<g id="{p}-c" transform="translate(1380,640)"><rect x="-22" y="-40" width="44" height="130" rx="8" fill="#F4E3C9" stroke="{INK}" stroke-width="6"/><g transform="translate(0,-75) scale(.38)">{flame(p+"-fl")}</g><circle cx="0" cy="-70" r="150" fill="{YEL}" opacity=".12"/></g>')
    body += text(p + "-q", "আজ কোনটা আটকাল?", 960, 140, 100, "y")
    js = f"rise(tl,'#{p}-per',0.05);fade(tl,'#{p}-c',0.2);blink(tl,'#{p}-pp-eyes',{c.f(99,0.4)});focus(tl,'#{p}-q',{c.find(99,'কোনটা')});"
    return body, js


@S([100, 101])
def _(c):
    p = c.sid
    b, j = comment_scene(c, 100, "গত গরমে দিনে কতবার কারেন্ট গেছে?", ["১-২", "৩-৫", "৫+"])
    return b, j


# ============================ assemble ============================
starts = []
for k, (lines, fn, dark) in enumerate(PLAN):
    st = 0.0 if k == 0 else round(LN[lines[0]]["start"] - 0.25, 3)
    starts.append(st)
for k, (lines, fn, dark) in enumerate(PLAN):
    st = starts[k]; en = starts[k + 1] if k + 1 < len(PLAN) else TOTAL
    sid = f"s{k+1}"
    c = Ctx(sid, lines, st, en)
    body, js = fn(c)
    scenes.append((sid, st, c.dur, body, js, dark))
    if k: SFX.append(("whoosh", round(st - 0.1, 3), 0.35))

os.makedirs(os.path.join(HF, "compositions"), exist_ok=True)
for (sid, st, dur, body, js, dark) in scenes:
    html = f'''<template>
<style>{FONT}{CSS}</style>
<div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
<div id="{sid}-wrap" class="wrap{' dk' if dark else ''}"><div id="{sid}-drift" class="wrap">
{body}
</div></div>
</div>
<script>
(function(){{
const tl = gsap.timeline({{paused:true}});
{JS}
{'' if sid=='s1' else f"sceneIn(tl,'{sid}');"}
{js}
tl.fromTo('#{sid}-drift',{{scale:1,x:-10}},{{scale:1.08,x:10,duration:{dur},ease:'none'}},0);
sceneOut(tl,'{sid}',{dur});
window.__timelines["{sid}"] = tl;
}})();
</script>
</template>'''
    open(os.path.join(HF, "compositions", f"{sid}.html"), "w").write(html)

# ---------- captions: groups of <=4 words, current word yellow ----------
cap_html, cap_js = [], []
gi = 0
for li in range(len(SUB)):
    ws = words(li); chunk = []
    groups = []
    for w in ws:
        chunk.append(w)
        if len(chunk) >= 4 or len(" ".join(x[0] for x in chunk)) >= 24 or re.search(r"[,।!?:]$", w[0]):
            groups.append(chunk); chunk = []
    if chunk: groups.append(chunk)
    for k, gq in enumerate(groups):
        st = gq[0][1]; en = groups[k + 1][0][1] if k + 1 < len(groups) else min(LN[li]["end"] + 0.35, LN[li + 1]["start"] - 0.05 if li + 1 < len(LN) else TOTAL)
        spans = " ".join(f'<span id="cw{gi}_{wi}" class="cw">{w}</span>' for wi, (w, a, b) in enumerate(gq))
        cap_html.append(f'<div id="cg{gi}" class="clip cg" data-start="{st}" data-duration="{round(en-st,3)}" data-track-index="0"><div id="cgi{gi}" class="cgi">{spans}</div></div>')
        cap_js.append(f"tl.fromTo('#cgi{gi}',{{opacity:0,y:14,scale:0.96}},{{opacity:1,y:0,scale:1,duration:0.14,ease:'power2.out'}},{st});")
        for wi, (w, a, b) in enumerate(gq):
            cap_js.append(f"tl.set('#cw{gi}_{wi}',{{color:'{YEL}'}},{a});tl.set('#cw{gi}_{wi}',{{color:'#FFFFFF'}},{round(gq[wi+1][1] if wi+1<len(gq) else en-0.01,3)});")
        gi += 1

captions = f'''<template>
<style>{FONT}
#root{{position:absolute;inset:0;font-family:'Baloo Da 2',sans-serif}}
.cg{{position:absolute;left:0;width:{W}px;bottom:46px;display:flex;justify-content:center}}
.cgi{{max-width:1500px;text-align:center;font-weight:700;font-size:66px;line-height:1.2;color:#fff;background:rgba(8,63,59,.82);border-radius:24px;padding:6px 30px 0}}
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
open(os.path.join(HF, "compositions", "caps.html"), "w").write(captions)

hosts = "\n".join(
    f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st}" data-duration="{dur}" data-track-index="{2 + (i % 2)}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>'
    for i, (sid, st, dur, *_) in enumerate(scenes))

PILL = round(TOTAL * 0.45, 2)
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
#bg {{ position:absolute; inset:0; background-color:{TEAL};
  background-image: radial-gradient(rgba(255,255,255,.10) 5px, transparent 5.5px); background-size: 64px 64px; z-index:0; }}
#pill {{ position:absolute; left:{W-330}px; top:40px; z-index:21; }}
#pilli {{ transform:translateX(-50%); display:flex; align-items:center; gap:14px; background:#000; color:#fff; border-radius:50px; padding:8px 26px 4px 18px; font-size:34px; font-weight:700; white-space:nowrap }}
#pilli img {{ width:80px; height:30px }}
#pilli b {{ background:#F00E14; border-radius:30px; padding:2px 18px 0; font-weight:800 }}
#progbar {{ position:absolute; left:0; bottom:0; width:{W}px; height:8px; z-index:20; background:{ORANGE}; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
<div id="bg" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0"></div>
{hosts}
<div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:10"></div>
<div id="pill" class="clip" data-start="{PILL}" data-duration="3" data-track-index="7"><div id="pilli"><img src="assets/img/jr_logo.png"/>@AR_RAMIREZ7 <b>ফলো</b></div></div>
<div id="progbar" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="6"></div>
<audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-track-index="10" data-volume="1"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused:true }});
tl.fromTo('#pilli', {{ opacity:0, y:-20 }}, {{ opacity:1, y:0, duration:0.3, ease:'back.out(2)' }}, {PILL});
tl.to('#pilli', {{ opacity:0, duration:0.25 }}, {PILL + 2.7});
tl.fromTo('#bg', {{ backgroundPosition:'0px 0px' }}, {{ backgroundPosition:'{round(TOTAL*36)}px {round(TOTAL*48)}px', duration:{TOTAL}, ease:'none' }}, 0);
tl.fromTo('#progbar', {{ scaleX:0, transformOrigin:'0% 50%' }}, {{ scaleX:1, duration:{TOTAL}, ease:'none' }}, 0);
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
open(os.path.join(HF, "index.html"), "w").write(index)

# assets (fonts, gsap, logo) from the tubewell project; voice from the user
src = os.path.join(BASE, "..", "tubewell-pani", "hf")
for sub in ("assets/fonts", "assets/lib", "assets/img"):
    d = os.path.join(HF, sub)
    if not os.path.exists(d): shutil.copytree(os.path.join(src, sub), d)
for f in ("hyperframes.json", "package.json", "meta.json"):
    if not os.path.exists(os.path.join(HF, f)): shutil.copy(os.path.join(src, f), os.path.join(HF, f))
shutil.copy(VOICE, os.path.join(HF, "assets", "voice.wav"))
json.dump(sorted(SFX, key=lambda x: x[1]), open(os.path.join(HF, "..", "sfx.json"), "w"))
print("scenes", len(scenes), "captions", gi, "sfx", len(SFX), "total", TOTAL)
