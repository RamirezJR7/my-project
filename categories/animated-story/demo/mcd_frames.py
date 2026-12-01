"""Demo frames: 'ম্যাকডোনাল্ডস আসলে বার্গার বেচে না?' — animated-story kit + Unsplash photos inside polaroids."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import skia
import kit3
kit3.THICK_LEGS = True
from demo import *   # bn, pop_label, bn_tag, bn_lower_third, bn_stamp, price_tag, table_bg, street_set, office_set, office_light ...

IMG = {k: skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(f"{HERE}/img/{k}.jpg")) for k in ("burger", "diner", "sale")}
CREDIT = {"burger": "Photo: Jonathan Borba / Unsplash", "diner": "Photo: Dayanara Peenee / Unsplash", "sale": "Photo: Richard Bell / Unsplash"}
KROC = dict(skin='#E6BE8E', skin_d='#C99F70', suit='#4A4F5C', suit_d='#363A45', shirt='#F4EFE2', tie='#2F6B4E', hair='slick', hair_col='#6A6A72', pants='#2E323C')
BRO = dict(skin='#EBC79C', skin_d='#CFA677', suit='#F4EFE2', suit_d='#D8D2C2', shirt='#F4EFE2', tie='#C8242C', bowtie=True, hair='slick', hair_col='#3A2A20', pants='#3B4660')


def img_cover(c, img, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0; s = max(w / img.width(), h / img.height())
    sw, sh = w / s, h / s; sx, sy = (img.width() - sw) / 2, (img.height() - sh) / 2
    c.drawImageRect(img, skia.Rect(sx, sy, sx + sw, sy + sh), skia.Rect(x0, y0, x1, y1), skia.SamplingOptions(skia.FilterMode.kLinear), None)


def polaroid(c, key, cx, cy, w, h, rot, tape=True):
    c.save(); c.translate(cx, cy); c.rotate(rot)
    c.drawRect(skia.Rect(-w / 2 - 22, -h / 2 - 8, w / 2 + 38, h / 2 + 130), fp((40, 25, 5), 90, blur=16))
    rect(c, -w / 2 - 28, -h / 2 - 28, w / 2 + 28, h / 2 + 110, '#F7F3E8', LW)
    img_cover(c, IMG[key], -w / 2, -h / 2, w / 2, h / 2); c.drawRect(skia.Rect(-w / 2, -h / 2, w / 2, h / 2), ink(LW * .6))
    if tape:
        c.save(); c.rotate(-4); c.drawRect(skia.Rect(-70, -h / 2 - 50, 70, -h / 2 - 6), fp('#E8DCA8', 210)); c.restore()
    f = skia.Font(KALAM, 22); c.drawString(CREDIT[key], -w / 2, h / 2 + 92, f, fp('#6A6252'))
    c.restore()


def burger_shop(c, t):
    street_set(c, t)
    rect(c, 1040, 360, 1680, 450, '#F4EFE2', LW)
    f = skia.Font(FONT_LABEL, 76); s = "BURGERS 15¢"; c.drawString(s, 1360 - f.measureText(s) / 2, 432, f, fp(RED))
    rect(c, 1060, 560, 1430, 730, '#F6DE96', LW); line(c, 1245, 560, 1245, 730, LW * .7)
    for bx in (1150, 1340):   # simple drawn burgers in the window
        oval(c, bx - 60, 640, bx + 60, 690, '#D9963E', LW * .7); rect(c, bx - 64, 676, bx + 64, 692, '#6B3A1E', LW * .6, r=6)
        rect(c, bx - 62, 670, bx + 62, 678, '#5FA33A', LW * .4, r=4); oval(c, bx - 60, 688, bx + 60, 714, '#D9963E', LW * .7)


def f1(c, t):   # hook: the 15-cent burger stand
    burger_shop(c, t)
    x = 780; c.drawOval(skia.Rect(x - 110, 978, x + 110, 1020), fp((0, 0, 0), 120, blur=8))
    draw_char3(c, x, 1000, 1.0, CUST, face=0.55, eyes='wide', mouth='o', brow=.8, arms=('down', 'present'), light=-1, rim='#FFE6B0')
    street_light(c, x)
    price_tag(c, 1245, 300, 1.0, "১৫ সেন্ট", sway=-3)
    bn_tag(c, "ক্যালিফোর্নিয়া · ১৯৪৮", 1.0)


def f2(c, t):   # the burger is not the real asset
    table_bg(c)
    polaroid(c, "burger", 760, 470, 720, 480, -5)
    c.save(); c.translate(760, 470); c.rotate(-5)
    for a, b in (((-300, -200), (300, 200)), ((300, -200), (-300, 200))): c.drawLine(*a, *b, ink(16, RED))
    c.restore()
    pop_label(c, 9, 0, [("আসল সম্পদ", 76, CREAM), ("বার্গার না!", 130, LIME)], 1480, 330, rot=-5)


def f3(c, t):   # the real asset: land
    table_bg(c)
    c.save(); c.translate(1340, 600); c.rotate(5)
    c.drawRect(skia.Rect(-322, -258, 342, 282), fp((60, 40, 10), 70, blur=12)); rect(c, -330, -270, 330, 270, '#F3E9CC', LW)
    bn(c, "জমির দলিল", 0, -180, 62, INK)
    for i in range(6): c.drawLine(-270, -100 + i * 46, 270 - (i * 41) % 110, -100 + i * 46, ink(5, '#9A9AA8'))
    rect(c, -250, 150, -90, 230, '#E6DCC0', LW * .6); c.drawLine(-240, 200, -100, 180, ink(3, '#6A6252'))
    c.restore()
    polaroid(c, "sale", 640, 470, 640, 430, -6)
    bn_stamp(c, "জমি!", 1360, 860, 1.0, rot=-12, size=120)


def f4(c, t):   # black card
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp((0, 0, 0)))
    bn(c, "তাহলে বার্গার কেন বেচে?", W / 2, H / 2 + 50, 150, '#FFFFFF', font="galada", skew=0)


def f5(c, t):   # real 1950s-style diner photo + two brothers in front
    img_cover(c, IMG["diner"], -40, -30, W + 40, H + 30)
    c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), fp((8, 10, 24), 120))
    for (x, face) in ((640, .5), (1000, -.45)):
        c.drawOval(skia.Rect(x - 110, 1030, x + 110, 1070), fp((0, 0, 0), 140, blur=8))
        draw_char3(c, x, 1050, 1.08, BRO, face=face, eyes='dot', mouth='smile', arms=('hip', 'down') if face > 0 else ('down', 'hip'), light=-1, rim='#FFE6B0')
    add_light(c, 820, 300, 700, '#FFD98A', 40)
    pop_label(c, 9, 0, [("সবসময় ভিড়!", 110, LIME)], 1470, 250, rot=-4)
    bn_lower_third(c, "দুই ভাই", "দ্রুত রান্নাঘর · ১৯৪৮", 1.0, 1180, 930)
    f = skia.Font(KALAM, 24); c.drawString(CREDIT["diner"], 40, 60, f, fp('#FFFFFF', 170))


def f6(c, t):   # the milkshake-machine salesman
    office_set(c, t)
    rect(c, 1500, 170, 1660, 350, '#F7F3E8', LW); rect(c, 1500, 170, 1660, 220, '#C8242C', LW)
    bn(c, "এপ্রিল", 1580, 210, 34, CREAM); bn(c, "১৯৫৪", 1580, 306, 58, INK)
    for i in range(8):     # eight milkshake mixers on the desk
        mx = 1270 + i * 64; rect(c, mx - 18, 700, mx + 18, 770, '#B9BCC6', LW * .6, r=6); rect(c, mx - 12, 650, mx + 12, 700, '#D8DCE6', LW * .5, r=4)
    c.drawOval(skia.Rect(900, 1000, 1110, 1044), fp((0, 0, 0), 110, blur=8))
    draw_char3(c, 1005, 1024, 1.08, KROC, face=0.6, eyes='half', mouth='smirk', brow=.6, arms=('pocket', 'gesture'), light=1, rim='#FFE6B0')
    office_light(c)
    bn_lower_third(c, "রে ক্রক", "মিল্কশেক মেশিনের সেলসম্যান · ১৯৫৪", 1.0, 120, 930)
    pop_label(c, 9, 0, [("এক দোকান,", 70, CREAM), ("৮টা মেশিন!", 120, LIME)], 1560, 360, rot=-4)


FR = [(f1, 1.05, (960, 560), .62, False), (f2, 1.04, (960, 540), .46, False), (f3, 1.04, (960, 540), .46, False),
      (f4, 1.0, (960, 540), 0, True), (f5, 1.03, (960, 540), .55, False), (f6, 1.04, (960, 548), .66, False)]

if __name__ == "__main__":
    surf = skia.Surface(W, H); outs = []
    for i, (fn, z, foc, vig, card) in enumerate(FR):
        c = surf.getCanvas(); c.clear(C((0, 0, 0))); c.save()
        c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-foc[0], -foc[1]); fn(c, 2.0); c.restore()
        if not card: finish(surf); vignette(c, vig)
        o = f"{HERE}/shots/mcd_{i + 1}.png"; surf.makeImageSnapshot().save(o, skia.kPNG); outs.append(o)
    print("\n".join(outs))
