"""Self-made plates for EP026s (if light moved at walking speed). python episodes/plates/ep026s_plates.py"""
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parents[2] / "pipeline")); from fonts import font_path as _font
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path

W, H = 1188, 2112
OUT = Path(__file__).resolve().parents[2] / "assets/pd"
F = _font("DejaVuSans-Bold.ttf")
big, mid, sm = (ImageFont.truetype(F, s) for s in (72, 48, 36))
C = 1.4                      # the scenario's speed of light, m/s (typical walking speed)
AMBER, WHITE, DIM, BLUE = (255, 196, 80), (232, 236, 245), (150, 156, 175), (110, 170, 255)

def room():
    """dark room: back wall gradient, floor, soft ceiling light."""
    y = np.linspace(0, 1, H)[:, None]
    wall = np.stack([22 + 18 * y, 24 + 16 * y, 34 + 14 * y], -1) * np.ones((1, W, 1))
    im = Image.fromarray(wall.astype(np.uint8)); d = ImageDraw.Draw(im)
    d.rectangle([0, 1500, W, H], fill=(38, 34, 40)); d.line([0, 1500, W, 1500], fill=(70, 66, 80), width=4)
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([W/2 - 500, -300, W/2 + 500, 500], fill=70)
    im = Image.composite(Image.new("RGB", (W, H), (255, 230, 190)), im, glow.filter(ImageFilter.GaussianBlur(120)))
    return im

def person(d, x, foot, arm="down", col=(120, 190, 255), flip=False):
    """simple figure: head, body, legs, one arm that can wave."""
    s = -1 if flip else 1
    d.ellipse([x - 55, foot - 520, x + 55, foot - 410], fill=col)                      # head
    d.rounded_rectangle([x - 70, foot - 400, x + 70, foot - 170], 40, fill=col)       # body
    d.rounded_rectangle([x - 60, foot - 190, x - 12, foot], 20, fill=col)             # legs
    d.rounded_rectangle([x + 12, foot - 190, x + 60, foot], 20, fill=col)
    if arm == "up":
        d.line([x + s * 60, foot - 370, x + s * 150, foot - 560], fill=col, width=40)
        d.ellipse([x + s * 150 - 30, foot - 600, x + s * 150 + 30, foot - 540], fill=col)
    else:
        d.line([x + s * 70, foot - 370, x + s * 95, foot - 200], fill=col, width=40)

def glow_dot(im, x, y, r, col=AMBER):
    lay = Image.new("RGB", im.size, (0, 0, 0)); ImageDraw.Draw(lay).ellipse([x - r, y - r, x + r, y + r], fill=col)
    lay = lay.filter(ImageFilter.GaussianBlur(r * 0.8))
    a = np.clip(np.asarray(im, np.int16) + np.asarray(lay, np.int16), 0, 255).astype(np.uint8)
    out = Image.fromarray(a); ImageDraw.Draw(out).ellipse([x - r * .45, y - r * .45, x + r * .45, y + r * .45], fill=(255, 245, 210))
    return out

def dashed(d, x0, y0, x1, y1, col, w=6, dash=26):
    n = int(math.hypot(x1 - x0, y1 - y0) / dash)
    for k in range(0, n, 2):
        a, b = k / n, min((k + 1) / n, 1)
        d.line([x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b], fill=col, width=w)

# 1 wave across a room: the wave's light is still on its way
im = room(); d = ImageDraw.Draw(im)
person(d, 230, 1560, "up"); person(d, 960, 1560, "down", col=(255, 160, 130), flip=True)
dashed(d, 380, 1000, 830, 1000, AMBER)
im = glow_dot(im, 560, 1000, 46); d = ImageDraw.Draw(im)
d.text((560, 900), "light from the wave", font=sm, fill=AMBER, anchor="mb")
d.line([230, 1640, 960, 1640], fill=DIM, width=4); d.text((595, 1665), "7 m", font=mid, fill=WHITE, anchor="mt")
d.text((595, 1770), "7 m ÷ 1.4 m/s = 5 s", font=big, fill=WHITE, anchor="mt")
d.text((70, 2000), "illustration", font=sm, fill=DIM)
im.save(OUT / "ep026s_wave.png"); print("ep026s_wave.png")

# 2 mirror lag: you have lowered your arm, the reflection still waves
im = room(); d = ImageDraw.Draw(im)
d.rounded_rectangle([700, 760, 1120, 1600], 18, fill=(60, 72, 92), outline=(200, 210, 230), width=10)
person(d, 330, 1560, "down")
mir = Image.new("RGB", (W, H), (0, 0, 0)); md = ImageDraw.Draw(mir); person(md, 910, 1560, "up", col=(90, 140, 200), flip=True)
mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).rounded_rectangle([712, 772, 1108, 1588], 14, fill=255)
mmask = Image.composite(mir.convert("L").point(lambda v: 255 if v else 0), Image.new("L", (W, H), 0), mask)
im = Image.composite(mir, im, mmask); d = ImageDraw.Draw(im)
dashed(d, 420, 1080, 690, 1080, AMBER); dashed(d, 690, 1140, 420, 1140, AMBER)
d.polygon([(690, 1080), (660, 1064), (660, 1096)], fill=AMBER); d.polygon([(420, 1140), (450, 1124), (450, 1156)], fill=AMBER)
d.text((330, 1680), "you, now", font=mid, fill=WHITE, anchor="mt")
d.text((910, 1680), "you, 1.4 s ago", font=mid, fill=(150, 195, 255), anchor="mt")
d.text((594, 560), "1 m there + 1 m back", font=big, fill=WHITE, anchor="mm")
d.text((594, 650), "2 m ÷ 1.4 m/s ≈ 1.4 s", font=mid, fill=AMBER, anchor="mm")
d.text((70, 2000), "illustration", font=sm, fill=DIM)
im.save(OUT / "ep026s_mirror.png"); print("ep026s_mirror.png")

# 3 the speed limit: energy to move a 70 kg person, real formula, with c = 1.4 m/s
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
m = 70.0
v = np.linspace(0, 1.395, 600)
ke_rel = (1 / np.sqrt(1 - (v / C) ** 2) - 1) * m * C ** 2       # relativistic kinetic energy, J
ke_new = 0.5 * m * v ** 2                                        # everyday (Newtonian) formula
plt.rcParams.update({"font.family": "DejaVu Sans", "font.weight": "bold"})
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=(.03, .035, .06))
ax = fig.add_axes([.17, .40, .76, .40], facecolor=(.03, .035, .06))
ax.plot(v, ke_new, color=(.45, .62, .9), lw=6, label="our world")
ax.plot(v, ke_rel, color=(1, .77, .31), lw=8, label="light at 1.4 m/s")
ax.axvline(C, color=(1, .4, .35), lw=5, ls="--")
ax.text(C + .03, 520, "speed\nlimit", color=(1, .5, .45), fontsize=30, ha="left", va="top")
ax.set_xlim(0, 1.6); ax.set_ylim(0, 800)
ax.set_xlabel("walking speed (m/s)", color="w", fontsize=30, labelpad=18)
ax.set_ylabel("energy needed (J), 70 kg person", color="w", fontsize=28, labelpad=18)
ax.tick_params(colors="w", labelsize=26, width=3, length=10)
for sp in ax.spines.values(): sp.set_color((.6, .62, .7)); sp.set_linewidth(3)
ax.legend(loc="upper left", fontsize=28, frameon=False, labelcolor="w")
fig.text(.5, .21, "E = (γ − 1) m c²,  γ = 1/√(1 − v²/c²)", color=(1, .77, .31), fontsize=32, ha="center")
fig.text(.06, .05, "self-made chart", color=(.6, .62, .7), fontsize=24)
fig.savefig(OUT / "ep026s_limit.png", facecolor=fig.get_facecolor()); plt.close(fig); print("ep026s_limit.png")

# 4 time dilation at a slow stroll (1.0 m/s): gamma = 1/sqrt(1-(1/1.4)^2) = 1.43 -> clocks at 70%
gam = 1 / math.sqrt(1 - (1.0 / C) ** 2)
im = Image.new("RGB", (W, H), (8, 10, 18)); d = ImageDraw.Draw(im)
def clock(cx, cy, r, secs, col, lab):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(24, 28, 40), outline=col, width=12)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        d.line([cx + (r - 40) * math.sin(a), cy - (r - 40) * math.cos(a), cx + (r - 14) * math.sin(a), cy - (r - 14) * math.cos(a)], fill=col, width=8)
    a = secs / 60 * 2 * math.pi
    d.line([cx, cy, cx + (r - 50) * math.sin(a), cy - (r - 50) * math.cos(a)], fill=col, width=14)
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=col)
    d.text((cx, cy + r + 40), lab, font=mid, fill=col, anchor="mt")
clock(W / 2, 640, 300, 10, WHITE, "friend standing still: 10 s")
clock(W / 2, 1400, 300, 10 / gam, AMBER, f"you strolling: {10 / gam:.0f} s")
d.text((W / 2, 1880), f"at 1.0 m/s, γ ≈ {gam:.2f}", font=big, fill=WHITE, anchor="mm")
d.text((70, 2000), "illustration", font=sm, fill=DIM)
im.save(OUT / "ep026s_clocks.png"); print("ep026s_clocks.png", round(gam, 3))
