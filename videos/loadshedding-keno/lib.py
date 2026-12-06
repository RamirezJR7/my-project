"""Shared drawing helpers for loadshedding-keno (preset 2 · Rong, 1920x1080).
Flat icons are SVG <g> strings drawn in a 200x200 box centred on (0,0) (i.e. -100..100)."""
W, H = 1920, 1080
TEAL, TEAL_D, TEAL_DD = "#0F8F86", "#0B6B64", "#083F3B"
INK, ORANGE, YEL, WHITE = "#16302D", "#FF6A2B", "#FFD166", "#FFFFFF"
RED, BLUE, GREEN, GREY = "#E5484D", "#3E8ED0", "#3BB273", "#9FB3B0"
WATER, WATER_D = "#7CC6F2", "#3E8ED0"


def g(x, y, s, inner, id_=None, extra=""):
    i = f' id="{id_}"' if id_ else ""
    return f'<g transform="translate({x},{y}) scale({s})"><g{i} {extra}>{inner}</g></g>'


# ---------------- icons (box -100..100) ----------------
def fan(p):
    blades = "".join(f'<ellipse cx="0" cy="-48" rx="20" ry="46" fill="#E9F3F2" stroke="{INK}" stroke-width="5" transform="rotate({a})"/>' for a in (0, 120, 240))
    return (f'<rect x="-6" y="-100" width="12" height="40" fill="{INK}"/>'
            f'<g id="{p}-rot">{blades}<circle r="16" fill="{ORANGE}" stroke="{INK}" stroke-width="5"/></g>')


def bulb(p, on=True):
    c = YEL if on else "#B9C4C2"
    glow = f'<circle id="{p}-glow" cx="0" cy="-20" r="95" fill="{YEL}" opacity="{.35 if on else 0}"/>'
    return (glow + f'<path id="{p}-glass" d="M0,-90 C45,-90 70,-60 70,-25 C70,5 45,20 38,45 L-38,45 C-45,20 -70,5 -70,-25 C-70,-60 -45,-90 0,-90 Z" fill="{c}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-20,10 L0,-20 L20,10" fill="none" stroke="{INK}" stroke-width="5" opacity=".6"/>'
            f'<rect x="-36" y="45" width="72" height="20" rx="5" fill="{GREY}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-30" y="65" width="60" height="18" rx="5" fill="{GREY}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-16,90 L16,90" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')


def fridge():
    return (f'<rect x="-55" y="-95" width="110" height="190" rx="16" fill="#E9F3F2" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-55,-25 L55,-25" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="30" y="-75" width="8" height="35" rx="4" fill="{INK}"/><rect x="30" y="-5" width="8" height="45" rx="4" fill="{INK}"/>')


def ac(p=""):
    return (f'<rect x="-95" y="-40" width="190" height="80" rx="18" fill="#F4F8F7" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-75,18 L75,18" stroke="{INK}" stroke-width="5"/><circle cx="68" cy="-18" r="6" fill="{GREEN}"/>'
            + "".join(f'<path class="{p}-air" d="M{x},52 q10,18 0,36" fill="none" stroke="{WATER}" stroke-width="6" stroke-linecap="round"/>' for x in (-50, 0, 50)))


def plant(p, lit=True):
    """power station: building + 2 chimneys + bolt"""
    return (f'<rect x="-90" y="-10" width="180" height="100" rx="8" fill="#E9F3F2" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-70" y="-80" width="32" height="75" fill="#CFDCDA" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-20" y="-60" width="32" height="55" fill="#CFDCDA" stroke="{INK}" stroke-width="6"/>'
            f'<g id="{p}-smoke" opacity=".8"><circle cx="-54" cy="-98" r="14" fill="#DDE6E5"/><circle cx="-40" cy="-112" r="10" fill="#DDE6E5"/></g>'
            + "".join(f'<rect x="{x}" y="20" width="26" height="26" rx="4" fill="{YEL if lit else "#8FA19E"}" stroke="{INK}" stroke-width="4"/>' for x in (-70, -30, 10))
            + f'<path id="{p}-bolt" d="M58,-60 L36,-10 L56,-10 L42,40 L82,-22 L60,-22 L74,-60 Z" fill="{YEL if lit else GREY}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')


def pylon():
    return (f'<path d="M-50,95 L-12,-90 L12,-90 L50,95 M-38,40 L38,40 M-27,-10 L27,-10 M-38,40 L27,-10 M38,40 L-27,-10 M-60,-60 L60,-60 M-45,-75 L45,-75"'
            f' fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')


def house(p, lit=True, col="#F4E3C9"):
    return (f'<path d="M-85,-10 L0,-90 L85,-10 Z" fill="{ORANGE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-70" y="-14" width="140" height="104" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'<rect id="{p}-win" x="-50" y="8" width="46" height="40" rx="4" fill="{YEL if lit else "#5D6E6B"}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="16" y="22" width="36" height="68" rx="4" fill="#B5753F" stroke="{INK}" stroke-width="5"/>')


def tap(p):
    return (f'<rect x="-70" y="-20" width="80" height="26" rx="8" fill="#B9C4C2" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M10,-20 L40,-20 Q60,-20 60,0 L60,20 L36,20 L36,6 L10,6 Z" fill="#B9C4C2" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="-26" y="-44" width="14" height="26" fill="{INK}"/><rect x="-44" y="-50" width="50" height="12" rx="6" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
            f'<rect id="{p}-flow" x="40" y="22" width="16" height="70" rx="8" fill="{WATER}" opacity="0"/>')


def flame(p, s=1):
    return (f'<g id="{p}"><path d="M0,-90 C40,-40 60,-10 55,30 C50,70 20,90 0,90 C-20,90 -50,70 -55,30 C-60,-10 -30,-30 -20,-70 C-5,-40 5,-40 0,-90 Z" fill="{ORANGE}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M0,-10 C20,15 28,35 24,55 C20,75 8,82 0,82 C-8,82 -22,72 -24,55 C-26,35 -12,20 0,-10 Z" fill="{YEL}"/></g>')


def stove(p, fire=True):
    return (f'<rect x="-120" y="20" width="240" height="60" rx="12" fill="#5D6E6B" stroke="{INK}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="20" rx="80" ry="16" fill="#2E3A38" stroke="{INK}" stroke-width="5"/>'
            + (f'<g id="{p}-fire">' + "".join(f'<path d="M{x},16 q-10,-26 0,-46 q10,20 0,46" fill="{BLUE}" stroke="{WATER_D}" stroke-width="3"/>' for x in range(-60, 70, 20)) + '</g>' if fire else ""))


def pot():
    return (f'<path d="M-80,-60 L80,-60 L70,30 Q68,50 48,50 L-48,50 Q-68,50 -70,30 Z" fill="#9AA6A4" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-92" y="-72" width="184" height="18" rx="9" fill="#B9C4C2" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-100,-40 L-80,-40 M80,-40 L100,-40" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')


def ship(p):
    return (f'<path d="M-180,10 L180,10 L150,70 L-160,70 Z" fill="#2F5D8A" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-180" y="-4" width="360" height="16" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
            + "".join(f'<path d="M{x-40},5 A40,40 0 0 1 {x+40},5 Z" fill="#F4F8F7" stroke="{INK}" stroke-width="5"/>' for x in (-110, -20, 70))
            + f'<rect x="120" y="-60" width="50" height="60" fill="#F4F8F7" stroke="{INK}" stroke-width="5"/><rect x="130" y="-48" width="30" height="14" fill="{BLUE}"/>'
            f'<text x="-20" y="52" font-size="30" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">LNG</text>')


def waves(p, y=60, col=WATER_D):
    d = " ".join(f"q30,-22 60,0" for _ in range(16))
    return (f'<path id="{p}" d="M-480,{y} {d} {d}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round"/>')


def money(p, n=3):
    out = ""
    for i in range(n):
        out += (f'<g class="{p}-note" transform="translate(0,{-i*22})"><rect x="-110" y="-30" width="220" height="60" rx="8" fill="#9BD3A0" stroke="{INK}" stroke-width="5"/>'
                f'<circle cx="0" cy="0" r="18" fill="none" stroke="#3E7D47" stroke-width="5"/><text x="-80" y="12" font-size="34" font-weight="800" fill="#3E7D47" font-family="Baloo Da 2">৳</text></g>')
    return out


def drum():
    return (f'<rect x="-60" y="-85" width="120" height="170" rx="14" fill="#3B5F8F" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-60,-30 L60,-30 M-60,30 L60,30" stroke="{INK}" stroke-width="6"/><ellipse cx="0" cy="-85" rx="60" ry="12" fill="#5378A8" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-15,-5 C-15,-20 0,-35 0,-35 C0,-35 15,-20 15,-5 C15,5 8,12 0,12 C-8,12 -15,5 -15,-5 Z" fill="{YEL}"/>')


def bus(p):
    return (f'<rect x="-150" y="-70" width="300" height="130" rx="22" fill="{RED}" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="-50" width="50" height="44" rx="6" fill="#DCEFF7" stroke="{INK}" stroke-width="4"/>' for x in (-125, -65, -5, 55))
            + f'<rect x="110" y="-50" width="26" height="80" rx="4" fill="#DCEFF7" stroke="{INK}" stroke-width="4"/>'
            + "".join(f'<circle cx="{x}" cy="62" r="26" fill="#2E3A38" stroke="{INK}" stroke-width="5"/><circle cx="{x}" cy="62" r="9" fill="{GREY}"/>' for x in (-90, 90)))


def gauge_fuel(p):
    return (f'<path d="M-80,30 A80,80 0 0 1 80,30" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
            f'<text x="-92" y="70" font-size="38" font-weight="800" fill="{RED}" font-family="Baloo Da 2">E</text><text x="72" y="70" font-size="38" font-weight="800" fill="{INK}" font-family="Baloo Da 2">F</text>'
            f'<g id="{p}-needle"><path d="M0,30 L0,-50" stroke="{RED}" stroke-width="8" stroke-linecap="round"/></g><circle cx="0" cy="30" r="12" fill="{INK}"/>')


def transformer(p):
    return (f'<rect x="-8" y="-100" width="16" height="200" fill="#8B6B4A" stroke="{INK}" stroke-width="5"/>'
            f'<g id="{p}-box"><rect x="-70" y="-50" width="140" height="90" rx="10" fill="#9AA6A4" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<path d="M{x},-50 L{x},-75" stroke="{INK}" stroke-width="7"/><circle cx="{x}" cy="-80" r="8" fill="#F4F8F7" stroke="{INK}" stroke-width="4"/>' for x in (-40, 0, 40))
            + "".join(f'<path d="M{x},-35 L{x},25" stroke="#7E8A88" stroke-width="6"/>' for x in (-45, -25, -5, 15, 35, 55)) + '</g>'
            f'<path d="M-100,-80 L100,-80" stroke="{INK}" stroke-width="5"/>')


def substation():
    return (f'<rect x="-100" y="30" width="200" height="40" rx="6" fill="#CFDCDA" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="-50" width="36" height="80" rx="6" fill="#9AA6A4" stroke="{INK}" stroke-width="5"/><path d="M{x+18},-50 L{x+18},-80" stroke="{INK}" stroke-width="6"/>' for x in (-80, -18, 44))
            + f'<path d="M-62,-80 L62,-80" stroke="{INK}" stroke-width="5"/>')


def solar():
    cells = "".join(f'<rect x="{-90+c*45}" y="{-50+r*35}" width="42" height="32" fill="#2F5D8A" stroke="#BFD7EE" stroke-width="3"/>' for r in range(3) for c in range(4))
    return (f'<g transform="skewX(-12)">{cells}<rect x="-92" y="-52" width="184" height="109" fill="none" stroke="{INK}" stroke-width="6"/></g>'
            f'<path d="M0,57 L0,95 M-30,95 L30,95" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="70" cy="-80" r="24" fill="{YEL}" stroke="{INK}" stroke-width="5"/>')


def rig():
    return (f'<path d="M-50,95 L0,-90 L50,95 M-36,45 L36,45 M-23,0 L23,0 M-36,45 L23,0 M36,45 L-23,0" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="-80" y="90" width="160" height="14" rx="4" fill="#8B6B4A" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M0,-90 L0,-105" stroke="{RED}" stroke-width="8"/>')


def wrench():
    return (f'<path d="M-70,70 L20,-20" stroke="{GREY}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-70,70 L20,-20" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity=".0"/>'
            f'<path d="M5,-40 A45,45 0 1 1 40,0 L20,-20 Z" fill="{GREY}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')


def snow(p, x, y, s=1, col="#FFFFFF"):
    return (f'<g transform="translate({x},{y}) scale({s})"><g class="{p}">'
            f'<path d="M0,-30 L0,30 M-26,-15 L26,15 M-26,15 L26,-15" stroke="{col}" stroke-width="7" stroke-linecap="round"/></g></g>')


def moon():
    return f'<path d="M20,-70 A75,75 0 1 0 70,40 A60,60 0 1 1 20,-70 Z" fill="{YEL}" stroke="{INK}" stroke-width="5"/>'


def calendar(top, big, small=""):
    return (f'<rect x="-120" y="-120" width="240" height="250" rx="22" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            f'<path d="M-120,-60 L120,-60 L120,-98 Q120,-120 98,-120 L-98,-120 Q-120,-120 -120,-98 Z" fill="{ORANGE}" stroke="{INK}" stroke-width="7"/>'
            f'<text x="0" y="-74" font-size="40" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">{top}</text>'
            f'<text x="0" y="45" font-size="120" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Baloo Da 2">{big}</text>'
            f'<text x="0" y="105" font-size="38" font-weight="700" fill="{INK}" text-anchor="middle" font-family="Baloo Da 2">{small}</text>')


def clock(p, h=7, m=0):
    ticks = "".join(f'<path d="M0,-84 L0,{-72 if k % 3 else -64}" stroke="{INK}" stroke-width="{7 if k % 3 == 0 else 4}" transform="rotate({k*30})"/>' for k in range(12))
    return (f'<circle r="100" fill="#fff" stroke="{INK}" stroke-width="8"/>{ticks}'
            f'<g id="{p}-h" transform="rotate({h*30+m*0.5})"><path d="M0,8 L0,-48" stroke="{INK}" stroke-width="10" stroke-linecap="round"/></g>'
            f'<g id="{p}-m" transform="rotate({m*6})"><path d="M0,10 L0,-72" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/></g><circle r="9" fill="{INK}"/>')


def bubble(text, w=760, h=170):
    return (f'<path d="M{-w/2+30},{-h/2} L{w/2-30},{-h/2} Q{w/2},{-h/2} {w/2},{-h/2+30} L{w/2},{h/2-30} Q{w/2},{h/2} {w/2-30},{h/2} L{-w/2+150},{h/2} L{-w/2+90},{h/2+60} L{-w/2+100},{h/2} L{-w/2+30},{h/2} Q{-w/2},{h/2} {-w/2},{h/2-30} L{-w/2},{-h/2+30} Q{-w/2},{-h/2} {-w/2+30},{-h/2} Z"'
            f' fill="#fff" stroke="{INK}" stroke-width="7"/>'
            f'<text x="0" y="18" font-size="56" font-weight="800" fill="{INK}" text-anchor="middle" font-family="Baloo Da 2">{text}</text>')


def lock(p, label):
    return (f'<g id="{p}"><path id="{p}-sh" d="M-45,-20 L-45,-60 A45,45 0 0 1 45,-60 L45,-20" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>'
            f'<rect x="-75" y="-25" width="150" height="120" rx="20" fill="{ORANGE}" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="0" cy="25" r="14" fill="{INK}"/><rect x="-6" y="28" width="12" height="34" rx="6" fill="{INK}"/>'
            f'<text x="0" y="150" font-size="52" font-weight="800" fill="#fff" text-anchor="middle" font-family="Baloo Da 2">{label}</text></g>')


def person(p, skin="#C98B62", hair="#2A1D16", shirt=BLUE, style="short", mood="ok"):
    """round-head cartoon (bust), centre at head; eyes blink via #{p}-eyes"""
    hairs = {
        "short": f'<path d="M-82,-20 C-80,-90 -20,-104 18,-98 C66,-92 88,-56 84,-18 C64,-46 30,-58 -8,-56 C-44,-54 -66,-40 -82,-20 Z" fill="{hair}"/>',
        "spiky": f'<path d="M-84,-18 L-74,-80 L-46,-62 L-30,-104 L-4,-70 L20,-106 L36,-66 L66,-90 L70,-50 L86,-20 C60,-46 -50,-50 -84,-18 Z" fill="{hair}"/>',
        "bun": f'<circle cx="0" cy="-104" r="30" fill="{hair}"/><path d="M-86,10 C-90,-80 -30,-100 0,-98 C40,-98 90,-80 86,10 C80,-40 40,-60 0,-60 C-40,-60 -80,-40 -86,10 Z" fill="{hair}"/>',
    }
    mouths = {"ok": '<path d="M-22,40 Q0,56 22,40" fill="none" stroke="#5B2A1E" stroke-width="7" stroke-linecap="round"/>',
              "o": '<ellipse cx="0" cy="44" rx="13" ry="15" fill="#5B2A1E"/>',
              "sad": '<path d="M-22,50 Q0,36 22,50" fill="none" stroke="#5B2A1E" stroke-width="7" stroke-linecap="round"/>'}
    return (f'<g id="{p}"><path d="M-120,250 C-120,150 -80,100 0,96 C80,100 120,150 120,250 Z" fill="{shirt}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-30,100 L0,140 L30,100" fill="none" stroke="{INK}" stroke-width="5" opacity=".5"/>'
            f'<circle r="88" fill="{skin}" stroke="#6B3E22" stroke-width="5"/>{hairs[style]}'
            f'<circle cx="-88" cy="8" r="14" fill="{skin}" stroke="#6B3E22" stroke-width="4"/><circle cx="88" cy="8" r="14" fill="{skin}" stroke="#6B3E22" stroke-width="4"/>'
            f'<g id="{p}-eyes"><ellipse cx="-30" cy="2" rx="15" ry="19" fill="#fff"/><ellipse cx="30" cy="2" rx="15" ry="19" fill="#fff"/>'
            f'<circle cx="-27" cy="5" r="8" fill="#20140C"/><circle cx="33" cy="5" r="8" fill="#20140C"/><circle cx="-24" cy="1" r="3" fill="#fff"/><circle cx="36" cy="1" r="3" fill="#fff"/></g>'
            f'<ellipse cx="-50" cy="30" rx="13" ry="7" fill="#E07A6A" opacity=".35"/><ellipse cx="50" cy="30" rx="13" ry="7" fill="#E07A6A" opacity=".35"/>'
            f'{mouths[mood]}</g>')


def sleeper(p, skin="#C98B62", hair="#2A1D16", blanket="#E07A2F"):
    """man lying in bed (side view of bed, face turned to camera). Bed centre (0,0), ~760 wide.
    ids: {p}-eyes (closing), {p}-sw (sweat drops), {p}-chest (breathing)"""
    return f'''
<rect x="-400" y="-170" width="40" height="290" rx="12" fill="#8B6B4A" stroke="{INK}" stroke-width="6"/>
<rect x="360" y="-60" width="40" height="180" rx="12" fill="#8B6B4A" stroke="{INK}" stroke-width="6"/>
<rect x="-380" y="20" width="760" height="70" rx="14" fill="#A57D55" stroke="{INK}" stroke-width="6"/>
<rect x="-370" y="-20" width="740" height="50" rx="20" fill="#F4F8F7" stroke="{INK}" stroke-width="5"/>
<path d="M-345,-30 C-345,-95 -200,-95 -200,-30 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>
<g id="{p}-head" transform="translate(-265,-82) rotate(-12)">
  <circle r="62" fill="{skin}" stroke="#6B3E22" stroke-width="5"/>
  <path d="M-60,-12 C-60,-62 -10,-76 20,-70 C50,-64 64,-40 62,-10 C48,-34 20,-42 -6,-40 C-32,-38 -48,-28 -60,-12 Z" fill="{hair}"/>
  <g id="{p}-eyes"><ellipse cx="-20" cy="4" rx="10" ry="13" fill="#fff"/><ellipse cx="22" cy="4" rx="10" ry="13" fill="#fff"/>
  <circle cx="-18" cy="7" r="6" fill="#20140C"/><circle cx="24" cy="7" r="6" fill="#20140C"/></g>
  <path d="M-12,34 Q4,44 18,34" fill="none" stroke="#5B2A1E" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="-36" cy="24" rx="9" ry="5" fill="#E07A6A" opacity=".4"/><ellipse cx="38" cy="24" rx="9" ry="5" fill="#E07A6A" opacity=".4"/>
  <g id="{p}-sw"><path d="M44,-40 c6,10 8,16 0,20 c-8,-4 -6,-10 0,-20 Z" fill="{WATER}" stroke="{INK}" stroke-width="2"/>
  <path d="M-48,-30 c5,8 7,13 0,17 c-7,-4 -5,-9 0,-17 Z" fill="{WATER}" stroke="{INK}" stroke-width="2"/></g>
</g>
<g id="{p}-chest"><path d="M-205,-20 C-205,-95 -120,-110 -40,-100 C80,-92 250,-90 330,-70 C356,-62 360,-40 352,-20 Z" fill="{blanket}" stroke="{INK}" stroke-width="6"/>
<path d="M-120,-96 C-80,-60 -40,-50 0,-48 M80,-90 C110,-60 150,-50 200,-48" fill="none" stroke="#B85C1E" stroke-width="5" opacity=".7"/>
<path d="M-200,-62 C-160,-80 -110,-82 -60,-70" fill="none" stroke="{skin}" stroke-width="22" stroke-linecap="round"/>
<path d="M-200,-62 C-160,-80 -110,-82 -60,-70" fill="none" stroke="#6B3E22" stroke-width="3" stroke-linecap="round" opacity=".5"/></g>
<rect x="-360" y="90" width="22" height="50" fill="#6E5236"/><rect x="338" y="90" width="22" height="50" fill="#6E5236"/>'''
