"""EP031 thumbnail (1280x720): real NASA Mercury, Jupiter, Uranus, each with the length of its night."""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline")); from fonts import font_path; import short_v2
F = font_path("DejaVuSans-Bold.ttf"); im = Image.new("RGB", (1280, 720), (2, 3, 8)); d = ImageDraw.Draw(im)
def globe(nid, cx, cy, h):
    g = Image.open(short_v2.nasa(nid)).convert("RGB"); g = g.crop(g.point(lambda v: 255 * (v > 14)).getbbox()); g = g.resize((round(g.width * h / g.height), h), Image.LANCZOS)
    m = g.convert("L").point(lambda v: min(255, v * 12)); im.paste(g, (cx - g.width // 2, cy - h // 2), m)
globe("PIA16853", 215, 400, 330); globe("PIA02873", 640, 400, 370); globe("PIA18182", 1065, 400, 350)
def mid(cx, y, t, size, fill):
    f = ImageFont.truetype(F, size); d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=fill, stroke_width=5, stroke_fill=(0, 0, 0))
mid(640, 35, "HOW LONG IS THE NIGHT?", 84, (255, 205, 90))
for cx, t in ((215, "3 MONTHS"), (640, "5 HOURS"), (1065, "42 YEARS")): mid(cx, 605, t, 62, (235, 240, 250))
f = ImageFont.truetype(F, 26); d.text((1065 - d.textlength("at its poles", font=f) / 2, 678), "at its poles", font=f, fill=(170, 180, 200))
im.save(ROOT / "output/ep031_thumb.jpg", quality=92)
