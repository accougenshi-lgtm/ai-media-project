"""Self-made plates for EP024s (the Moon's hidden face). python3 episodes/plates/ep024s_plates.py"""
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parents[2] / "pipeline")); from fonts import font_path as _font
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
W, H = 1188, 2112
OUT = Path(__file__).resolve().parents[2] / "assets/pd"
F = _font("DejaVuSans-Bold.ttf")
big, mid, sm = (ImageFont.truetype(F, s) for s in (60, 44, 34))
g = np.random.default_rng(24)

def noise(n, seed, oct=6):
    r = np.random.default_rng(seed); acc = np.zeros((n, n)); amp = 1
    for o in range(oct):
        s = 2 ** (o + 2); z = r.standard_normal((s, s))
        acc += amp * np.asarray(Image.fromarray(((z - z.min()) / np.ptp(z) * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC), float) / 255; amp *= .55
    return acc / acc.max()

def moon(n, seed, maria):
    """grey disc; 'maria' = fraction of dark lava seas (threshold on smooth noise); craters scattered."""
    yy, xx = np.mgrid[0:n, 0:n]; r = np.hypot(xx - n / 2, yy - n / 2) / (n / 2)
    base = .62 + .25 * noise(n, seed) ; sea = noise(n, seed + 7, 4)
    thr = np.quantile(sea[r < 1], 1 - maria) if maria > 0 else 9
    v = np.where(sea > thr, base * .45, base)
    rr = np.random.default_rng(seed)
    for _ in range(int(n / 3)):
        cx, cy, cr = rr.uniform(0, n), rr.uniform(0, n), rr.power(.25) * n * .05 + 3
        d = np.hypot(xx - cx, yy - cy) / cr
        v = v - .10 * np.exp(-((d - .9) / .18) ** 2) * (d < 1.3) + .07 * np.exp(-((d - 1.05) / .12) ** 2)
    shade = np.clip(np.sqrt(np.clip(1 - r ** 2, 0, 1)) * .8 + .25, 0, 1)
    rgb = np.clip(np.stack([v * 236, v * 232, v * 225], -1) * shade[..., None], 0, 255).astype(np.uint8)
    return Image.fromarray(rgb), Image.fromarray(((r < 1) * 255).astype(np.uint8))

def starfield(n=800):
    im = Image.new("RGB", (W, H), (3, 4, 10)); d = ImageDraw.Draw(im)
    for y, x in zip(g.integers(0, H, n), g.integers(0, W, n)): d.point((int(x), int(y)), fill=(150, 150, 175))
    return im

# 1 near side vs far side
im = starfield(); d = ImageDraw.Draw(im)
for (y, maria, lab, seed) in [(560, .31, "the side we see · ~31% lava seas", 3), (1180, .01, "the far side · ~1% lava seas", 11)]:
    m, a = moon(470, seed, maria); im.paste(m, (W // 2 - 235, y), a)
    d.text((W // 2, y + 500), lab, font=mid, fill=(225, 225, 235), anchor="mt")
d.text((70, 1750), "illustration", font=sm, fill=(160, 160, 180))
im.save(OUT / "ep024s_two_faces.png"); print("ep024s_two_faces.png")

# 2 tidal locking: Moon at 4 points of its orbit, the same marked face always toward Earth
im = starfield(); d = ImageDraw.Draw(im)
cx, cy, R = W / 2, 1120, 400
d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(90, 110, 160), width=3)
d.ellipse([cx - 95, cy - 95, cx + 95, cy + 95], fill=(40, 100, 200)); d.text((cx, cy), "Earth", font=mid, fill=(235, 240, 255), anchor="mm")
m, a = moon(150, 5, .25)
for t in np.linspace(0, 2 * math.pi, 4, endpoint=False) + .4:
    x, y = cx + R * math.cos(t), cy + R * math.sin(t); im.paste(m, (int(x - 75), int(y - 75)), a)
    fx, fy = x - 75 * math.cos(t), y - 75 * math.sin(t)   # face pointing at Earth
    d.ellipse([fx - 16, fy - 16, fx + 16, fy + 16], fill=(255, 190, 70))
d.text((70, 560), "orange dot = the face we see", font=mid, fill=(255, 200, 110))
d.text((70, 1640), "one spin per orbit (27.3 days)", font=mid, fill=(220, 225, 240))
im.save(OUT / "ep024s_locked.png"); print("ep024s_locked.png")

# 3 crust cross-section: thin near-side crust with lava breaking through; thick far-side crust
im = starfield(300); d = ImageDraw.Draw(im)
cx, cy, R = W / 2, 1150, 520
d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(150, 75, 35))                # mantle
d.ellipse([cx - 210, cy - 210, cx + 210, cy + 210], fill=(110, 60, 40))        # deep interior
crust = Image.new("L", (W, H), 0); cd = ImageDraw.Draw(crust)
cd.ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
cd.ellipse([cx - R + 28, cy - R + 28, cx + R - 28, cy + R - 28], fill=0)
mask_far = Image.new("L", (W, H), 0); ImageDraw.Draw(mask_far).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
ImageDraw.Draw(mask_far).ellipse([cx - R + 28, cy - R + 28, cx + R - 150, cy + R - 28], fill=0)   # thicker on the right
mask = mask_far   # one off-centre hole: crust thickens smoothly toward the far side
im.paste(Image.new("RGB", (W, H), (185, 180, 170)), (0, 0), mask); d = ImageDraw.Draw(im)
for ang in (-.5, 0, .45):  # lava breaking through the thin side (left)
    x0, y0 = cx - (R - 60) * math.cos(ang), cy + (R - 60) * math.sin(ang); x1, y1 = cx - (R + 6) * math.cos(ang), cy + (R + 6) * math.sin(ang)
    d.line([(x0, y0), (x1, y1)], fill=(255, 120, 30), width=14); d.ellipse([x1 - 16, y1 - 16, x1 + 16, y1 + 16], fill=(255, 150, 50))
d.text((70, 520), "near side", font=mid, fill=(255, 170, 90)); d.text((W - 70, 520), "far side", font=mid, fill=(220, 220, 230), anchor="ra")
d.text((70, 580), "thinner crust", font=sm, fill=(255, 170, 90)); d.text((W - 70, 580), "~30 km thicker", font=sm, fill=(220, 220, 230), anchor="ra")
d.text((70, 1750), "cross-section · illustration, not to scale", font=sm, fill=(160, 160, 180))
im.save(OUT / "ep024s_crust.png"); print("ep024s_crust.png")
