"""Self-made plates for EP028s (Earth spinning backwards). python episodes/plates/ep028s_plates.py"""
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
AMBER, WHITE, DIM, BLUE, RED, GREEN = (255, 196, 80), (232, 236, 245), (150, 156, 175), (110, 170, 255), (255, 110, 80), (120, 220, 130)

def space(seed=28):
    rng = np.random.default_rng(seed)
    a = np.zeros((H, W, 3), np.uint8) + np.array([8, 10, 20], np.uint8)
    im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for _ in range(260):
        x, y, b = rng.integers(0, W), rng.integers(0, H), int(rng.integers(90, 220))
        d.point((x, y), fill=(b, b, b + 20 if b < 236 else 255))
    return im

def label(d, xy, text, font=sm, col=WHITE, anchor="la"):
    d.text(xy, text, font=font, fill=col, anchor=anchor, stroke_width=3 if sum(col) > 300 else 0, stroke_fill=(0, 0, 0))

def arrow_arc(d, cx, cy, r, a0, a1, col, width=12):
    """Arc from angle a0 to a1 (degrees, PIL convention: 0 = +x, clockwise) with a head at a1."""
    d.arc([cx - r, cy - r, cx + r, cy + r], min(a0, a1), max(a0, a1), fill=col, width=width)
    t = math.radians(a1); s = 1 if a1 > a0 else -1
    tip = (cx + r * math.cos(t), cy + r * math.sin(t))
    tang = (-math.sin(t) * s, math.cos(t) * s); nrm = (math.cos(t), math.sin(t))
    p1 = (tip[0] - 40 * tang[0] + 22 * nrm[0], tip[1] - 40 * tang[1] + 22 * nrm[1])
    p2 = (tip[0] - 40 * tang[0] - 22 * nrm[0], tip[1] - 40 * tang[1] - 22 * nrm[1])
    d.polygon([tip, p1, p2], fill=col)

def globe(im, cx, cy, r):
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(40, 90, 170))
    glow = Image.new("L", im.size, 0); ImageDraw.Draw(glow).ellipse([cx - r - 20, cy - r - 20, cx + r + 20, cy + r + 20], fill=70)
    im = Image.composite(Image.new("RGB", im.size, (120, 170, 255)), im, glow.filter(ImageFilter.GaussianBlur(30)))
    d = ImageDraw.Draw(im); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(40, 90, 170))
    for k in (-0.6, -0.3, 0, 0.3, 0.6):   # meridians as ellipses: reads as a sphere
        w = abs(k) * r; d.ellipse([cx - w, cy - r, cx + w, cy + r], outline=(90, 140, 210), width=3)
    d.line([cx - r, cy, cx + r, cy], fill=(90, 140, 210), width=3)
    return im

# 1 day length: sunrise in the west, 23 h 52 min
im = space(); cx, cy, r = W // 2, 760, 300
im = globe(im, cx, cy, r); d = ImageDraw.Draw(im)
arrow_arc(d, cx, cy, r + 60, 30, 150, RED)       # north up: near side now moves east -> west (right to left)
label(d, (cx, cy - r - 80), "spin reversed: east to west", mid, RED, "mb")
label(d, (cx - r - 40, cy - 40), "W", big, AMBER, "mm"); label(d, (cx + r + 40, cy - 40), "E", big, DIM, "mm")
label(d, (cx - r - 40, cy + 20), "sunrise", sm, AMBER, "mt")
label(d, (cx, 1590), "one spin: 23 h 56 min 4 s", mid, WHITE, "mt")
label(d, (cx, 1665), "+ orbit now adds a sunrise", sm, DIM, "mt")
label(d, (cx, 1740), "solar day: 23 h 52 min 9 s", big, AMBER, "mt")
label(d, (cx, 1850), "(today: 24 h 0 min)", sm, DIM, "mt")
label(d, (70, 2000), "self-made · 1/(1/T_sid + 1/T_year)", sm, DIM)
im.save(OUT / "ep028s_day.png"); print("ep028s_day.png")

# 2 sunrises per year: 365 -> 367
im = space(29); d = ImageDraw.Draw(im)
label(d, (W // 2, 330), "spins per orbit: 366.26", mid, WHITE, "mt")
rows = (("Today", "366.26 − 1", 365.26, BLUE), ("Backwards", "366.26 + 1", 367.26, AMBER))
for i, (name, op, n, col) in enumerate(rows):
    y = 640 + i * 360; w = 960 * (n - 360) / 8.5
    label(d, (114, y - 20), f"{name}:  {op}", sm, WHITE, "lb")
    d.rounded_rectangle([114, y, 114 + w, y + 140], 36, fill=col)
    label(d, (114 + w - 30, y + 70), f"{n:.2f}", big, (20, 15, 5), "rm")
label(d, (W // 2, 1640), "+2 sunrises a year", big, AMBER, "mt")
label(d, (W // 2, 1750), "bars start at 360", sm, DIM, "mt")
label(d, (70, 2000), "self-made chart · sunrises per year", sm, DIM)
im.save(OUT / "ep028s_year.png"); print("ep028s_year.png")

# 3 desert area: 42 -> 31 million km2 (Mikolajewicz et al. 2018 / MPI-M)
im = space(30); d = ImageDraw.Draw(im)
rows = (("Today's Earth (model)", 42, (215, 170, 100)), ("Spinning backwards", 31, GREEN))
for i, (name, n, col) in enumerate(rows):
    y = 620 + i * 380; w = 980 * n / 45
    label(d, (104, y - 20), name, sm, WHITE, "lb")
    d.rounded_rectangle([104, y, 104 + w, y + 150], 36, fill=col)
    label(d, (104 + w - 30, y + 75), f"{n}", big, (20, 15, 5), "rm")
label(d, (W // 2, 330), "desert area, million km²", mid, WHITE, "mt")
label(d, (W // 2, 1640), "−26% desert", big, AMBER, "mt")
label(d, (W // 2, 1750), "but the deserts move to the Americas", sm, DIM, "mt")
label(d, (70, 2000), "self-made · Mikolajewicz et al., ESD 2018", sm, DIM)
im.save(OUT / "ep028s_desert.png"); print("ep028s_desert.png")

# 4 Apollo 17 AS17-148-22718 (NASA, PD): crop to the lit limb so the vertical frame isn't half black space
src = ROOT / "assets/cache/as17-148-22718.jpg"
Image.open(src).convert("RGB").crop((380, 640, 1100, 1920)).save(OUT / "ep028s_arabia.jpg", quality=95); print("ep028s_arabia.jpg")
