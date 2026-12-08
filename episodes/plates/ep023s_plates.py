"""Self-made plates for EP023s (CERN black hole vs cosmic rays). python3 episodes/plates/ep023s_plates.py"""
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parents[2] / "pipeline")); from fonts import font_path as _font
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
W, H = 1188, 2112
OUT = Path(__file__).resolve().parents[2] / "assets/pd"
F = _font("DejaVuSans-Bold.ttf")
big, mid, sm = (ImageFont.truetype(F, s) for s in (60, 44, 34))
g = np.random.default_rng(23)

def stars(im, n=900, c=(150, 150, 175)):
    d = ImageDraw.Draw(im)
    for y, x in zip(g.integers(0, H, n), g.integers(0, W, n)): d.point((int(x), int(y)), fill=c)

def glow_line(base, pts, col, w, blur):
    lay = Image.new("RGB", (W, H)); ImageDraw.Draw(lay).line(pts, fill=col, width=w)
    return Image.fromarray(np.clip(np.asarray(base, int) + np.asarray(lay.filter(ImageFilter.GaussianBlur(blur)), int) * 2
                                   + np.asarray(lay, int), 0, 255).astype(np.uint8))

# 1 the ring: schematic 27 km tunnel seen from above, countryside patchwork, glowing beam (illustration)
im = Image.new("RGB", (W, H), (18, 24, 20)); d = ImageDraw.Draw(im)
for _ in range(260):
    x, y = g.integers(-100, W), g.integers(300, 1900); w, h = g.integers(60, 240, 2)
    t = g.integers(0, 3); c = [(34, 52, 30), (48, 60, 34), (40, 44, 30)][t]
    d.polygon([(x, y), (x + w, y + g.integers(-30, 30)), (x + w + g.integers(-30, 30), y + h), (x, y + h)], fill=c)
im = im.filter(ImageFilter.GaussianBlur(2)); d = ImageDraw.Draw(im)
d.line([(W * .62, 300), (W * .55, 1100), (W * .7, 1900)], fill=(150, 150, 120), width=4)  # schematic border line
cx, cy, R = W * .5, 1150, 420
pts = [(cx + R * math.cos(t), cy + R * .92 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 400)]
im = glow_line(im, pts, (60, 140, 255), 14, 18); d = ImageDraw.Draw(im)
d.text((70, 560), "27 km ring, ~100 m underground", font=mid, fill=(200, 225, 255))
d.text((70, 1720), "illustration · not to scale", font=sm, fill=(170, 180, 170))
im.save(OUT / "ep023s_ring.png"); print("ep023s_ring.png")

# 2 cosmic-ray air shower: one track from space branching into a cascade above a curved Earth
im = Image.new("RGB", (W, H), (3, 4, 12)); stars(im)
a = np.asarray(im, float); yy, xx = np.mgrid[0:H, 0:W]
r = np.hypot(xx - W / 2, yy - (H + 2600)); atm = np.clip(1 - (r - 2900) / 260, 0, 1) * (r > 2900)
a += atm[..., None] * [40, 90, 170]; a[r <= 2900] = [20, 40, 70]
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
lay = Image.new("RGB", (W, H)); d = ImageDraw.Draw(lay)
d.line([(W * .35, 0), (W * .5, 1050)], fill=(255, 240, 200), width=6)
def branch(x, y, ang, L, depth):
    if depth == 0: return
    for s in (-1, 1):
        a2 = ang + s * g.uniform(.08, .28); x2, y2 = x + L * math.sin(a2), y + L * math.cos(a2)
        d.line([(x, y), (x2, y2)], fill=(255, int(200 - 18 * (7 - depth)), int(140 - 15 * (7 - depth))), width=max(1, depth - 1))
        branch(x2, y2, a2, L * .78, depth - 1)
branch(W * .5, 1050, math.atan2(.15, 1), 150, 7)
im = Image.fromarray(np.clip(np.asarray(im, int) + np.asarray(lay.filter(ImageFilter.GaussianBlur(10)), int) * 2 + np.asarray(lay, int), 0, 255).astype(np.uint8))
ImageDraw.Draw(im).text((70, 560), "one particle → billions in the air", font=mid, fill=(255, 225, 180))
im.save(OUT / "ep023s_shower.png"); print("ep023s_shower.png")

# 3 collision-energy bars (linear): LHC record 13.6 TeV vs Oh-My-God particle hitting the air ≈ 775 TeV
im = Image.new("RGB", (W, H), (6, 6, 14)); stars(im, 500); d = ImageDraw.Draw(im)
top, bot = 640, 1700; s = (bot - top) / 775
for x, v, lab, c in [(240, 13.6, "LHC record\n13.6 TeV", (90, 170, 255)), (700, 775, "1991 cosmic ray\n≈ 775 TeV", (255, 170, 80))]:
    d.rectangle([x, bot - v * s, x + 250, bot], fill=c); d.multiline_text((x - 30, bot + 30), lab, font=mid, fill=c, spacing=10)
d.text((70, top - 130), "collision energy", font=big, fill=(235, 235, 245))
d.text((70, top - 60), "(same scale)", font=sm, fill=(170, 170, 190))
im.save(OUT / "ep023s_energy.png"); print("ep023s_energy.png")

# 4 tiny black hole evaporating: dark core with a thin hot ring and outward sparks (illustration)
im = Image.new("RGB", (W, H), (2, 2, 8)); stars(im, 700)
a = np.asarray(im, float); r = np.hypot(xx - W / 2, yy - H * .47)
ring = np.exp(-((r - 150) / 22) ** 2); halo = np.exp(-(r / 520) ** 2) * .35
a += ring[..., None] * [255, 200, 140] + halo[..., None] * [120, 80, 200]; a[r < 135] = 0
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); lay = Image.new("RGB", (W, H)); d = ImageDraw.Draw(lay)
for t in g.uniform(0, 2 * math.pi, 70):
    r0, r1 = 170, 170 + g.uniform(120, 520)
    d.line([(W / 2 + r0 * math.cos(t), H * .47 + r0 * math.sin(t)), (W / 2 + r1 * math.cos(t), H * .47 + r1 * math.sin(t))], fill=(255, 230, 190), width=3)
im = Image.fromarray(np.clip(np.asarray(im, int) + np.asarray(lay.filter(ImageFilter.GaussianBlur(6)), int) * 2 + np.asarray(lay, int) // 2, 0, 255).astype(np.uint8))
ImageDraw.Draw(im).text((70, 1720), "illustration", font=sm, fill=(170, 170, 190))
im.save(OUT / "ep023s_tinybh.png"); print("ep023s_tinybh.png")
