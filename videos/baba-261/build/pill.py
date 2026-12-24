"""Mid-video follow pill (JR logo + handle + follow) -> $BRAND/pill.png"""
import os, sys, skia
os.environ['RM_LANG'] = 'bn'; ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); sys.path.insert(0, ROOT + '/account-skills/2d-animation')
from engine.kit import label
w, h = 620, 92; s = skia.Surface(w, h); c = s.getCanvas(); c.clear(0); P = lambda v, a=255: skia.Paint(AntiAlias=True, Color=skia.Color(*v, a)); R = lambda x0, y0, x1, y1: skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), (y1 - y0) / 2, (y1 - y0) / 2)
c.drawRRect(R(4, 4, w - 4, h - 4), P((20, 18, 24), 225)); L = skia.Image.open(ROOT + '/tools/jr_brand/jr_logo.png'); c.drawImageRect(L, skia.Rect.MakeXYWH(34, 46 - 20, 40 * L.width() / L.height(), 40), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
YT = os.environ.get('JR_YT', '@AR_RAMIREZ7')   # stickman motivation goes to the old channel
f = skia.Font(skia.Typeface.MakeFromFile(ROOT + '/account-skills/2d-animation/fonts/BalooDa2-Variable.ttf'), 38 if len(YT) < 12 else 29); c.drawString(YT, 166, 59, f, P((240, 240, 240)))
c.drawRRect(R(w - 214, 14, w - 14, h - 14), P((255, 255, 255))); label(c, '+ ফলো', w - 114, 60, 40, '#111111', align='center', stroke=0, skew=0)
s.makeImageSnapshot().save(os.environ['BRAND'] + '/pill.png', skia.kPNG)
