"""Self-made plates for EP021s (universe inside a black hole?). python3 episodes/plates/ep021s_plates.py"""
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parents[2] / "pipeline")); from fonts import font_path as _font
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
W, H = 1188, 2112
OUT = Path(__file__).resolve().parents[2] / "assets/pd"
r = np.random.default_rng(21)
FONT = _font("DejaVuSans-Bold.ttf")

def stars(seed, n=1600):
    g = np.random.default_rng(seed); a = np.zeros((H, W, 3)) + [3, 4, 10]
    for y, x, v in zip(g.integers(0, H, n), g.integers(0, W, n), g.power(4, n) * 255): a[y, x] = v
    return a

def save(a, name): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(OUT / name); print(name)

# 1 black hole with tilted accretion disk + lensed upper arc
a = stars(1); yy, xx = np.mgrid[0:H, 0:W].astype(float); cx, cy = W / 2, H * 0.46
dx, dy = xx - cx, (yy - cy)
rd = np.sqrt(dx ** 2 + (dy / 0.22) ** 2)            # flattened disk
disk = np.exp(-((rd - 360) / 130) ** 2) * (rd > 190)
glow = disk * (1 + 0.5 * np.sin(np.arctan2(dy / 0.22, dx) * 9 + rd / 25))
col = np.stack([255 * glow, 150 * glow ** 1.3, 60 * glow ** 2], -1)
rr = np.sqrt(dx ** 2 + dy ** 2)
arc = np.exp(-((rr - 230) / 28) ** 2) * (dy < 0)     # lensed far side of disk over the top
col += np.stack([230 * arc, 140 * arc, 60 * arc], -1)
a = a * (1 - np.clip(disk + arc, 0, 1)[..., None]) + col
shadow = rr < 170; a[shadow] = 0
front = (dy > 0) & (disk > 0.04)                     # near side of the disk passes in front of the shadow
a[front] = (a * 0 + col)[front] + stars(1)[front] * (1 - disk[front, None])
save(a, "ep021s_black_hole.png")

# 2 equation card over stars
im = Image.fromarray(np.clip(stars(2), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
big, mid = ImageFont.truetype(FONT, 92), ImageFont.truetype(FONT, 56)
lines = [("R  =  2GM / c²", big, (255, 220, 140)), ("M = (4/3)πR³ · 3H²/(8πG)", mid, (200, 220, 255)),
         ("→  R  =  R³H² / c²", big, (255, 220, 140)), ("→  R  =  c / H  ≈  14 billion ly", mid, (200, 220, 255))]
y = 380
for t, f, c in lines:
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=c); y += 200
im.save(OUT / "ep021s_equation.png"); print("ep021s_equation.png")

# 3 many small spiral galaxies, ~2/3 with clockwise arrows (gold), 1/3 counter (blue)
im = Image.fromarray(np.clip(stars(3, 900), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
pts = []
while len(pts) < 21:
    p = (r.uniform(120, W - 120), r.uniform(380, H - 300))
    if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 210 ** 2 for q in pts): pts.append(p)
for i, (x, y) in enumerate(pts):
    cw = i % 3 != 2; s = r.uniform(55, 80)
    for k in range(260):                               # two-arm spiral of dots
        t = k / 260 * 3 * math.pi; rad = s * t / (3 * math.pi)
        for arm in (0, math.pi):
            ang = (t + arm) * (1 if cw else -1)
            d.ellipse([x + rad * math.cos(ang) - 2, y + rad * math.sin(ang) * 0.7 - 2, x + rad * math.cos(ang) + 2, y + rad * math.sin(ang) * 0.7 + 2], fill=(220, 215, 235))
    d.ellipse([x - 9, y - 7, x + 9, y + 7], fill=(255, 245, 220))
    c = (255, 190, 70) if cw else (110, 170, 255); R = s + 22
    d.arc([x - R, y - R * 0.7, x + R, y + R * 0.7], 200, 320, fill=c, width=6)
    tip = math.radians(320 if cw else 200); tx, ty = x + R * math.cos(tip), y + R * 0.7 * math.sin(tip)
    d.ellipse([tx - 9, ty - 9, tx + 9, ty + 9], fill=c)
im = im.filter(ImageFilter.GaussianBlur(0.6)); im.save(OUT / "ep021s_spin.png"); print("ep021s_spin.png")
