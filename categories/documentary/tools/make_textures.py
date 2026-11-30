"""Procedural paper + board textures (no downloads). usage: python3 make_textures.py outdir"""
import sys, os, numpy as np
from PIL import Image, ImageFilter
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(7)


def fractal(h, w, octaves=6, base=4):
    acc = np.zeros((h, w)); amp = 1.0; tot = 0
    for o in range(octaves):
        s = base * 2 ** o
        small = rng.random((s, s))
        layer = np.array(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.0
        acc += layer * amp; tot += amp; amp *= 0.55
    return acc / tot


# paper: cream, cloudy tone, fibres, soft stains, darker edges
H = W = 1400
cloud = fractal(H, W)
fib = rng.normal(0, 1, (H, W))
fib = np.array(Image.fromarray(((fib - fib.min()) / (np.ptp(fib)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))) / 255.0
y, x = np.mgrid[0:H, 0:W]
edge = np.minimum(np.minimum(x, W - x), np.minimum(y, H - y)) / (W * 0.5)
edge = np.clip(edge * 3.2, 0, 1) ** 0.6
stains = np.zeros((H, W))
for _ in range(5):
    cx, cy, r = rng.integers(0, W), rng.integers(0, H), rng.integers(120, 380)
    d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r
    ring = np.exp(-((d - 1) ** 2) / 0.004) * 0.5 + np.clip(1 - d, 0, 1) * 0.25
    stains += ring * rng.uniform(0.3, 0.8)
base = np.array([234, 227, 210], float)
shade = (0.90 + 0.10 * cloud) * (0.86 + 0.14 * edge) - 0.05 * stains + (fib - 0.5) * 0.05
img = np.clip(base[None, None, :] * shade[..., None] - np.array([0, 4, 14])[None, None, :] * stains[..., None], 0, 255)
Image.fromarray(img.astype(np.uint8)).save(f"{out}/paper.jpg", quality=88)

# board: deep teal felt with soft light falloff
H2, W2 = 1300, 2000
c2 = fractal(H2, W2, 7, 6)
n2 = rng.normal(0, 1, (H2, W2)) * 0.035
yy, xx = np.mgrid[0:H2, 0:W2]
light = 1 - 0.55 * (((xx - W2 * 0.45) / W2) ** 2 + ((yy - H2 * 0.4) / H2) ** 2) ** 0.5 * 1.4
teal = np.array([22, 40, 42], float)
v = (0.78 + 0.32 * c2 + n2) * np.clip(light, 0.45, 1.15)
Image.fromarray(np.clip(teal[None, None, :] * v[..., None], 0, 255).astype(np.uint8)).save(f"{out}/board.jpg", quality=88)
print("ok")
