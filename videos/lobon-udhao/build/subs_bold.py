"""Bold (wght 760) redraw of brand/subs/*.png: skia's textlayout ignores the variable-font weight. Run after subtitles_short.py."""
import json
from PIL import Image, ImageDraw, ImageFont
FONT = "/home/user/my-project/account-skills/2d-animation/fonts/BalooDa2-Variable.ttf"
S = json.load(open("brand/subs/subs.json")); T = open("work/sub_words.txt").read().split()
for ch in S["chunks"]:
    w = ch["words"][0]; t = T[w["i"]]; size = 124
    while True:
        f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM); f.set_variation_by_axes([760])
        if f.getlength(t) <= 940 or size <= 70: break
        size -= 4
    im = Image.new("RGBA", (1080, 420), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((540, 338), t, font=f, fill="#FFFFFF", stroke_width=10, stroke_fill=(20, 16, 26), anchor="ms")
    im.save("brand/subs/" + w["png"])
print("bold subs", len(S["chunks"]))
