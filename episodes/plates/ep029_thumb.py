"""EP029 thumbnail (1280x720): self-made Voyager silhouette with its dish turned toward a tiny pale blue dot. Self-made."""
import sys, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline")); from fonts import font_path
W, H = 1280, 720; F = font_path("DejaVuSans-Bold.ttf"); g = np.random.default_rng(29)
im = Image.new("RGB", (W, H), (3, 4, 12)); d = ImageDraw.Draw(im)
for x, y, b in zip(g.integers(0, W, 700), g.integers(0, H, 700), g.integers(70, 200, 700)):
    d.point((int(x), int(y)), fill=(int(b), int(b), int(b) + 20))
# soft glow behind the spacecraft
glow = Image.new("RGB", (W, H)); ImageDraw.Draw(glow).ellipse([640, 120, 1180, 660], fill=(40, 55, 95))
im = Image.fromarray(np.clip(np.asarray(im, int) + np.asarray(glow.filter(ImageFilter.GaussianBlur(80)), int), 0, 255).astype("uint8"))
d = ImageDraw.Draw(im)
# spacecraft: dish (ellipse, facing left), bus, booms, RTG arm
cx, cy = 900, 390
d.line([(cx + 40, cy + 20), (cx + 330, cy - 150)], fill=(150, 150, 160), width=5)      # magnetometer boom
d.line([(cx + 30, cy + 60), (cx + 230, cy + 210)], fill=(170, 160, 150), width=10)      # RTG arm
for k in range(3): d.ellipse([cx + 150 + 30 * k, cy + 120 + 22 * k, cx + 190 + 30 * k, cy + 160 + 22 * k], fill=(120, 100, 85))
d.polygon([(cx - 10, cy - 20), (cx + 80, cy - 20), (cx + 95, cy + 70), (cx + 5, cy + 70)], fill=(185, 175, 150))   # bus
d.ellipse([cx - 120, cy - 190, cx + 10, cy + 190], fill=(225, 228, 235), outline=(150, 155, 170), width=4)        # dish
d.ellipse([cx - 95, cy - 150, cx - 15, cy + 150], fill=(200, 204, 214))
d.line([(cx - 55, cy), (cx - 160, cy)], fill=(200, 200, 210), width=4)                                          # feed
# gold record
d.ellipse([cx + 20, cy + 5, cx + 70, cy + 55], fill=(225, 180, 70))
# faint beam toward the pale blue dot
beam = Image.new("L", (W, H)); ImageDraw.Draw(beam).polygon([(cx - 160, cy - 30), (cx - 160, cy + 30), (150, 470), (150, 466)], fill=60)
im = Image.composite(Image.new("RGB", (W, H), (120, 160, 230)), im, beam.filter(ImageFilter.GaussianBlur(6)))
d = ImageDraw.Draw(im)
d.ellipse([140, 460, 156, 476], fill=(120, 170, 255))
f1, f2, f3 = ImageFont.truetype(F, 96), ImageFont.truetype(F, 44), ImageFont.truetype(F, 20)
def outlined(xy, t, f, fill):
    x, y = xy
    for dx in (-4, 0, 4):
        for dy in (-4, 0, 4): d.text((x + dx, y + dy), t, font=f, fill=(0, 0, 0))
    d.text(xy, t, font=f, fill=fill)
outlined((40, 50), "STILL", f1, (255, 205, 90)); outlined((40, 155), "CALLING", f1, (255, 205, 90)); outlined((40, 260), "HOME", f1, (255, 205, 90))
outlined((60, 600), "1 LIGHT-DAY AWAY", f2, (220, 228, 240))
outlined((172, 488), "us", ImageFont.truetype(F, 28), (160, 195, 255))
d.text((1100, 690), "illustration", font=f3, fill=(150, 150, 170))
im.save(ROOT / "output/ep029_thumb.jpg", quality=92); print("output/ep029_thumb.jpg")
