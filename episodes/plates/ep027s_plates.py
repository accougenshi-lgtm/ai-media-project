"""Self-made plates + cleaned NASA crops for EP027s (fall through the Earth). python episodes/plates/ep027s_plates.py"""
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parents[2] / "pipeline")); from fonts import font_path as _font
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
W, H = 1188, 2112
OUT = ROOT / "assets/pd"
F = _font("DejaVuSans-Bold.ttf")
big, mid, sm = (ImageFont.truetype(F, s) for s in (72, 48, 36))
AMBER, WHITE, DIM, BLUE, RED = (255, 196, 80), (232, 236, 245), (150, 156, 175), (110, 170, 255), (255, 110, 80)
# PREM radii (Dziewonski & Anderson 1981), km
R_E, R_CMB, R_ICB = 6371.0, 3480.0, 1221.5

def space():
    rng = np.random.default_rng(27)
    a = np.zeros((H, W, 3), np.uint8) + np.array([8, 10, 20], np.uint8)
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for _ in range(260):
        x, y, b = rng.integers(0, W), rng.integers(0, H), int(rng.integers(90, 220))
        d.point((x, y), fill=(b, b, b + 20 if b < 236 else 255))
    return im

def section(im, cx, cy, r):
    """Earth cut in half: crust/mantle, outer core, inner core, at true PREM proportions."""
    d = ImageDraw.Draw(im)
    for rad, col in ((R_E, (170, 92, 52)), (R_E - 35, (196, 110, 50)), (R_CMB, (238, 150, 40)), (R_ICB, (255, 226, 140))):
        k = r * rad / R_E; d.ellipse([cx - k, cy - k, cx + k, cy + k], fill=col)
    glow = Image.new("L", im.size, 0); k = r * R_CMB / R_E
    ImageDraw.Draw(glow).ellipse([cx - k, cy - k, cx + k, cy + k], fill=90)
    im = Image.composite(Image.new("RGB", im.size, (255, 235, 180)), im, glow.filter(ImageFilter.GaussianBlur(60)))
    return im

def label(d, xy, text, font=sm, col=WHITE, anchor="la"):
    d.text(xy, text, font=font, fill=col, anchor=anchor, stroke_width=3 if sum(col) > 300 else 0, stroke_fill=(0, 0, 0))

# 1 Kola: the deepest hole is a scratch
im = space(); cx, cy, r = W // 2, 1060, 470
im = section(im, cx, cy, r); d = ImageDraw.Draw(im)
kola = 12.262
d.line([cx, cy - r - 4, cx, cy - r + max(3, r * kola / R_E)], fill=RED, width=10)   # true scale: ~1 px
d.ellipse([cx - 26, cy - r - 30, cx + 26, cy - r + 22], outline=RED, width=6)
label(d, (cx, cy - r - 60), "Kola Superdeep Borehole: 12.262 km", sm, RED, "mb")
label(d, (cx, cy + r + 50), "to the centre: 6,371 km", mid, WHITE, "mt")
label(d, (cx, cy + r + 130), "12.262 ÷ 6,371 = 0.19%", big, AMBER, "mt")
label(d, (70, 2000), "self-made, to scale (PREM)", sm, DIM)
im.save(OUT / "ep027s_kola.png"); print("ep027s_kola.png")

# 2 heat: core vs Sun's surface
im = space(); im = section(im, W // 2, 640, 330); d = ImageDraw.Draw(im)
bars = (("Inner-core edge", 6230, (255, 170, 60)), ("Sun's surface", 5772, (255, 220, 120)))
for i, (name, k, col) in enumerate(bars):
    y = 1000 + i * 190; w = 900 * k / 6500
    d.rounded_rectangle([140, y, 140 + w, y + 110], 30, fill=col)
    label(d, (150, y - 12), name, sm, WHITE, "lb"); label(d, (160 + w - 30, y + 55), f"{k:,} K", mid, (30, 15, 0), "rm")
label(d, (W // 2, 1620), "about as hot", big, AMBER, "mt")
label(d, (70, 2000), "self-made chart · Anzellini 2013 · IAU 2015", sm, DIM)
im.save(OUT / "ep027s_heat.png"); print("ep027s_heat.png")

# 3 air: speed at the centre, vacuum vs air (km/h, linear)
im = space(); d = ImageDraw.Draw(im)
label(d, (W // 2, 420), "top speed of your fall", mid, WHITE, "mt")
vac, air = 28000, 200
for i, (name, v, col) in enumerate((("airless tunnel", vac, BLUE), ("tunnel full of air", air, RED))):
    y = 620 + i * 340; w = max(12, 960 * v / vac)
    d.rounded_rectangle([110, y, 110 + w, y + 160], 40, fill=col)
    label(d, (110, y - 20), name, mid, WHITE, "lb")
    label(d, (110 + w + 20 if w < 300 else 140, y + 80), (">" if v == vac else "~") + f"{v:,} km/h", big, WHITE, "lm")
label(d, (W // 2, 1620), "air caps you at skydiver speed", mid, AMBER, "mt")
label(d, (70, 2000), "self-made chart · vacuum: ≥7.9 km/s", sm, DIM)
im.save(OUT / "ep027s_air.png"); print("ep027s_air.png")

# 4 forever: there and back every 76 minutes
im = space(); cx, cy, r = W // 2, 800, 400
im = section(im, cx, cy, r); d = ImageDraw.Draw(im)
d.rectangle([cx - 14, cy - r - 10, cx + 14, cy + r + 10], fill=(10, 12, 22))
for t in np.linspace(0, 1, 9):
    y = cy - r * math.cos(math.pi * t); d.ellipse([cx - 16, y - 16, cx + 16, y + 16], fill=(120, 190, 255, 255) if t in (0, 1) else (80, 120, 200))
label(d, (cx + 60, cy - r), "0 min", mid, WHITE, "lm"); label(d, (cx + 60, cy + r), "38 min", mid, WHITE, "lm")
label(d, (cx - 60, cy - r), "76 min", mid, AMBER, "rm")
d.arc([cx - r - 120, cy - r, cx + r + 120, cy + r], 100, 260, fill=AMBER, width=8)
label(d, (W // 2, 1620), "and back. Forever.", big, AMBER, "mt")
label(d, (70, 2000), "illustration", sm, DIM)
im.save(OUT / "ep027s_forever.png"); print("ep027s_forever.png")

# 5 42 vs 38: uniform Earth vs real (PREM) Earth
im = space(); d = ImageDraw.Draw(im)
label(d, (W // 2, 420), "fall time, pole to pole", mid, WHITE, "mt")
for i, (name, mins, col) in enumerate((("same density all the way", 42 + 12 / 60, DIM), ("real Earth, iron core", 38 + 11 / 60, AMBER))):
    y = 620 + i * 340; w = 960 * mins / 44
    d.rounded_rectangle([110, y, 110 + w, y + 160], 40, fill=col)
    label(d, (110, y - 20), name, mid, WHITE, "lb")
    label(d, (140, y + 80), f"{int(mins)} min {round((mins % 1) * 60)} s", big, (20, 12, 0), "lm")
label(d, (W // 2, 1640), "centre: 13 g/cm³", big, WHITE, "mt")
label(d, (W // 2, 1740), "crust rock: ~3 g/cm³", mid, DIM, "mt")
label(d, (70, 2000), "self-made chart · Klotz, Am. J. Phys. 2015", sm, DIM)
im.save(OUT / "ep027s_42v38.png"); print("ep027s_42v38.png")

# NASA crops: remove burned-in captions
a = Image.open(ROOT / "assets/cache/GSFC_20171208_Archive_e000613.jpg").convert("RGB")
a.paste(a.crop((1500, 0, 1900, 110)), (110, 70)); a.save(OUT / "ep027s_arctic.png"); print("ep027s_arctic.png")
b = Image.open(ROOT / "assets/cache/s114e7235.jpg").convert("RGB")
b.crop((0, 0, b.width, 1250)).save(OUT / "ep027s_iss.png"); print("ep027s_iss.png")
