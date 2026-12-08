"""Self-made plates for EP022s (Nibiru vs WISE). python3 episodes/plates/ep022s_plates.py"""
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parents[2] / "pipeline")); from fonts import font_path as _font
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
W, H = 1188, 2112
OUT = Path(__file__).resolve().parents[2] / "assets/pd"
F = _font("DejaVuSans-Bold.ttf")
g = np.random.default_rng(22)

# 1 infrared all-sky survey look: false-colour dust + point sources on an oval grid
yy, xx = np.mgrid[0:H, 0:W].astype(float)
def noise(seed, oct=6):
    r = np.random.default_rng(seed); acc = np.zeros((H, W)); amp = 1
    for o in range(oct):
        s = 2 ** (o + 2); z = r.standard_normal((s, s))
        acc += amp * np.asarray(Image.fromarray(((z - z.min()) / np.ptp(z) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), float) / 255; amp *= .55
    return acc
n = noise(5); band = np.exp(-((yy - H * .5 - 120 * np.sin(xx / 260)) / 230) ** 2)
dust = np.clip((n - 1.0) * 1.3 + band * 1.1, 0, None)
a = np.stack([dust * 210, dust * 90 + band * 40, dust * 40 + 25], -1) + [6, 6, 18]
for y, x, v in zip(g.integers(0, H, 2600), g.integers(0, W, 2600), g.power(5, 2600)):
    c = [255 * v, 230 * v, 255 * v * .9]; a[max(y - 1, 0):y + 2, max(x - 1, 0):x + 2] = np.maximum(a[max(y - 1, 0):y + 2, max(x - 1, 0):x + 2], c)
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
for k in range(1, 6): d.ellipse([W / 2 - k * 110, H / 2 - k * 200, W / 2 + k * 110, H / 2 + k * 200], outline=(90, 160, 255), width=2)
d.line([W / 2, 120, W / 2, H - 120], fill=(90, 160, 255), width=2); d.line([60, H / 2, W - 60, H / 2], fill=(90, 160, 255), width=2)
im.save(OUT / "ep022s_ir_sky.png"); print("ep022s_ir_sky.png")

# 2 log distance scale: Sun → Neptune 30 au → "due in 10 yr" ~100 au → WISE limits 10,000 / 26,000 au
im = Image.new("RGB", (W, H), (4, 5, 12)); d = ImageDraw.Draw(im)
for y, x in zip(g.integers(0, H, 900), g.integers(0, W, 900)): d.point((int(x), int(y)), fill=(150, 150, 170))
big, mid = ImageFont.truetype(F, 54), ImageFont.truetype(F, 40)
top, bot = 600, 1720; ly = lambda au: bot - (math.log10(au) / math.log10(30000)) * (bot - top)
x0 = 330; d.line([x0, top - 40, x0, bot + 40], fill=(160, 170, 200), width=6)
marks = [(1, "Earth  1 au", (120, 190, 255)), (30, "Neptune  30 au", (120, 190, 255)),
         (105, "doomsday planet\n10 yr away  ~100 au", (255, 120, 90)),
         (10000, "no Saturn  < 10,000 au", (255, 210, 110)), (26000, "no Jupiter  < 26,000 au", (255, 210, 110))]
for au, label, c in marks:
    y = ly(au); d.ellipse([x0 - 22, y - 22, x0 + 22, y + 22], fill=c); d.text((x0 + 60, y - 32), label, font=mid, fill=c)
d.rectangle([x0 - 60, ly(26000), x0 - 34, bot], fill=(255, 210, 110)); d.text((60, top - 200), "WISE checked", font=big, fill=(255, 210, 110))
d.text((60, top - 135), "(log scale)", font=mid, fill=(170, 175, 200))
d.ellipse([x0 - 46, bot + 40, x0 + 46, bot + 132], fill=(255, 230, 150)); d.text((x0 + 70, bot + 60), "Sun", font=mid, fill=(255, 230, 150))
im.save(OUT / "ep022s_scale.png"); print("ep022s_scale.png")
