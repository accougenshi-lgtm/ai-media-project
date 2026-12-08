"""EP025 thumbnail (1280x720): 2-label split, small near side vs large hidden far side. Self-made."""
import sys as _s, pathlib as _p; _s.path.insert(0, str(_p.Path(__file__).resolve().parents[2] / "pipeline")); from fonts import font_path as _font
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import importlib.util
spec = importlib.util.spec_from_file_location("p24", pathlib.Path(__file__).with_name("ep024s_plates.py"))
ROOT = pathlib.Path(__file__).resolve().parents[2]
src = open(spec.origin, encoding="utf-8").read().split("# 1 near side vs far side")[0]   # reuse moon() + helpers only
ns = {"__file__": spec.origin}; exec(src, ns)
W, H = 1280, 720; F = _font("DejaVuSans-Bold.ttf")
im = Image.new("RGB", (W, H), (3, 4, 10)); d = ImageDraw.Draw(im)
g = ns["g"]
for y, x in zip(g.integers(0, H, 500), g.integers(0, W, 500)): d.point((int(x), int(y)), fill=(150, 150, 175))
near, a1 = ns["moon"](250, 3, .31); far, a2 = ns["moon"](560, 11, .01)
glow = Image.new("RGB", (W, H)); ImageDraw.Draw(glow).ellipse([700, 60, 1300, 660], fill=(70, 70, 110))
im = Image.fromarray((__import__("numpy").clip(__import__("numpy").asarray(im, int) + __import__("numpy").asarray(glow.filter(ImageFilter.GaussianBlur(60)), int), 0, 255)).astype("uint8"))
im.paste(near, (110, 300), a1); im.paste(far, (720, 80), a2); d = ImageDraw.Draw(im)
f1, f2 = ImageFont.truetype(F, 44), ImageFont.truetype(F, 92)
def outlined(xy, t, f, fill):
    x, y = xy
    for dx in (-4, 0, 4):
        for dy in (-4, 0, 4): d.text((x + dx, y + dy), t, font=f, fill=(0, 0, 0))
    d.text(xy, t, font=f, fill=fill)
outlined((60, 590), "THE SIDE WE SEE", f1, (220, 225, 235))
outlined((40, 60), "THE SIDE", f2, (255, 205, 90)); outlined((40, 160), "IT HIDES", f2, (255, 205, 90))
d.text((1080, 690), "illustration", font=ImageFont.truetype(F, 20), fill=(150, 150, 170))
im.save(ROOT / "output/ep025_thumb.jpg", quality=92); print("output/ep025_thumb.jpg")
