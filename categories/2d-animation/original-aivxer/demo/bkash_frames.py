import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mcd_frames import *
LOGO = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(f"{HERE}/img/logo_jr_alpha.png"))
WORKER = dict(skin='#C98F62', skin_d='#AD764C', suit='#C8245C', suit_d='#9E1C49', shirt='#F4E3C8', tie='#F4E3C8', hair='slick', hair_col='#15131A', pants='#3B2A4A')
SHOPK = dict(skin='#B97E55', skin_d='#9C6640', suit='#2F6B45', suit_d='#245436', shirt='#F4EFE2', tie='#F4EFE2', hair='bald', hair_col='#2A2A30', moustache=True, pants='#3A3A44')
KAMAL = dict(LUSTIG); KAMAL.update(suit='#3B4660', tie='#C8245C', moustache=False)
IQBAL = dict(BUYER); IQBAL.update(suit='#4A4F5C', tie='#2F6B45')

def logo_at(c, cx, cy, w, alpha):
    h = w * LOGO.height() / LOGO.width(); p = skia.Paint(); p.setAlphaf(alpha)
    c.drawImageRect(LOGO, skia.Rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), skia.SamplingOptions(skia.FilterMode.kLinear), p)

def sign(c, txt, sub):
    rect(c, 1040, 360, 1680, 450, '#F4EFE2', LW); bn(c, txt, 1330, 425, 64, '#C8245C'); logo_at(c, 1620, 405, 90, .9)
    rect(c, 1060, 560, 1430, 730, '#F6DE96', LW); bn(c, sub, 1245, 660, 40, INK)

def b1(c, t):
    street_set(c, t); sign(c, "কারখানা গেট", "বেতনের দিন")
    x = 760; c.drawOval(skia.Rect(x - 110, 978, x + 110, 1020), fp((0, 0, 0), 120, blur=8))
    draw_char3(c, x, 1000, 1.0, WORKER, face=.5, eyes='dot', mouth='smile', arms=('down', 'present'), light=-1, rim='#FFE6B0')
    street_light(c, x)
    price_tag(c, 1000, 330, 1.0, "৫০০০ ৳", rot=-8, colr=INK)
    pop_label(c, 9, 0, [("মায়ের কাছে পাঠাতে হবে", 64, CREAM), ("কিন্তু ব্যাংক অ্যাকাউন্ট নেই!", 84, LIME)], 1300, 860, rot=-3)
    bn_tag(c, "ঢাকা · ২০১০", 1.0)

def b2(c, t):
    street_set(c, t); sign(c, "এজেন্ট", "ক্যাশ ইন · ক্যাশ আউট")
    for (x, spec, face, arms) in ((640, WORKER, .55, ('down', 'present')), (1245, SHOPK, -.5, ('present', 'down'))):
        c.drawOval(skia.Rect(x - 110, 978, x + 110, 1020), fp((0, 0, 0), 120, blur=8))
        draw_char3(c, x, 1000, 1.0, spec, face=face, eyes='dot', mouth='smile', arms=arms, light=-1, rim='#FFE6B0')
    street_light(c, 640)
    pop_label(c, 9, 0, [("মোড়ের দোকান", 70, CREAM), ("= ব্যাংকের শাখা!", 110, LIME)], 960, 240, rot=-3)

def b3(c, t):
    office_set(c, t)
    for (x, spec, face) in ((760, IQBAL, .45), (1080, KAMAL, -.4)):
        c.drawOval(skia.Rect(x - 105, 1000, x + 105, 1044), fp((0, 0, 0), 110, blur=8))
        draw_char3(c, x, 1024, 1.05, spec, face=face, eyes='half' if face > 0 else 'dot', mouth='smirk' if face > 0 else 'smile', arms=('pocket', 'gesture') if face > 0 else ('present', 'down'), light=1, rim='#FFE6B0')
    office_light(c)
    bn_lower_third(c, "কামাল ও ইকবাল কাদির", "Money in Motion · দুই ভাই", 1.0, 1180, 930)
    pop_label(c, 9, 0, [("ফোন দিয়ে টাকা?", 96, LIME)], 1500, 330, rot=-4)

if __name__ == "__main__":
    surf = skia.Surface(W, H)
    for i, (fn, z, foc, vig) in enumerate(((b1, 1.05, (960, 560), .62), (b2, 1.05, (960, 560), .62), (b3, 1.04, (960, 548), .66))):
        c = surf.getCanvas(); c.clear(C((0, 0, 0))); c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-foc[0], -foc[1]); fn(c, 2.0); c.restore()
        finish(surf); vignette(c, vig)
        logo_at(c, W / 2, H / 2, 560, .13)       # centre anti-copy watermark
        surf.makeImageSnapshot().save(f"{HERE}/shots/bkash_{i + 1}.png", skia.kPNG)
    print("ok")
