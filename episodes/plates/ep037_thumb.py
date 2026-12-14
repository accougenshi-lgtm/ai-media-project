"""EP037 thumbnail (1280x720): real NASA Blue Marble (Atlantic) tonight, with a small self-made glowing bed on it,
then an arrow to a darkened, unknown globe marked "?" at 250 million years. Stars, bed, arrow and text are self-made."""
import sys, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline")); from fonts import font_path; import short_v2
W, H = 1280, 720; F = font_path("DejaVuSans-Bold.ttf"); g = np.random.default_rng(37)
im = Image.new("RGB", (W, H), (3, 4, 12)); d = ImageDraw.Draw(im)
for x, y, b in zip(g.integers(0, W, 600), g.integers(0, H, 600), g.integers(60, 190, 600)):
    d.point((int(x), int(y)), fill=(int(b), int(b), int(b) + 20))

def disc(nid, h):
    s = Image.open(short_v2.nasa(nid)).convert("RGB"); s = s.crop(s.point(lambda v: 255 * (v > 14)).getbbox())
    s = s.resize((h, h), Image.LANCZOS); m = Image.new("L", (h * 4, h * 4)); ImageDraw.Draw(m).ellipse([6, 6, h * 4 - 6, h * 4 - 6], fill=255)
    return s, m.resize((h, h), Image.LANCZOS)

def glow(cx, cy, r, col, blur):
    gl = Image.new("RGB", (W, H)); ImageDraw.Draw(gl).ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    return Image.fromarray(np.clip(np.asarray(im, int) + np.asarray(gl.filter(ImageFilter.GaussianBlur(blur)), int), 0, 255).astype("uint8"))

R = 420; L = (300, 395); Rt = (965, 395)
im = glow(*L, R // 2 + 10, (25, 45, 90), 40); im = glow(*Rt, R // 2 + 10, (60, 45, 15), 40)
earth, mask = disc("GSFC_20171208_Archive_e002131", R)                      # NASA Blue Marble 2007 West (Atlantic)
im.paste(earth, (L[0] - R // 2, L[1] - R // 2), mask)
yy, xx = np.mgrid[0:R, 0:R] / R - .5; lit = np.clip(1 - np.hypot(xx + .18, yy + .18) * 1.25, 0, 1) ** 1.6   # self-made shaded sphere: no continents yet
unknown = Image.fromarray((np.stack([10 + 45 * lit, 14 + 60 * lit, 26 + 90 * lit], -1) + g.normal(0, 3, (R, R, 1))).clip(0, 255).astype("uint8"))
im.paste(unknown, (Rt[0] - R // 2, Rt[1] - R // 2), mask)
# the bed: a small glowing pictogram on eastern North America
bx, by = L[0] - 120, L[1] - 45; k = 1.5
im = glow(bx + 40, by + 12, 55, (150, 110, 35), 18); d = ImageDraw.Draw(im); c = (255, 230, 160)
for o, col in ((4, (20, 14, 4)), (0, c)):                        # dark outline, then the bed
    r = lambda x0, y0, x1, y1: [bx + x0 * k - o, by + y0 * k - o, bx + x1 * k + o, by + y1 * k + o]
    d.rectangle(r(0, -22, 7, 22), fill=col); d.rectangle(r(0, 4, 52, 14), fill=col)              # headboard, mattress
    d.rectangle(r(46, -6, 52, 22), fill=col); d.rounded_rectangle(r(10, -6, 24, 3), 3, fill=col)  # footboard, pillow
# arrow
d.line([(L[0] + R // 2 + 25, L[1]), (Rt[0] - R // 2 - 40, Rt[1])], fill=(255, 205, 90), width=10)
ax = Rt[0] - R // 2 - 20; d.polygon([(ax, Rt[1]), (ax - 34, Rt[1] - 24), (ax - 34, Rt[1] + 24)], fill=(255, 205, 90))
def mid(cx, y, t, size, fill, stroke=5):
    f = ImageFont.truetype(F, size); d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
mid(Rt[0], Rt[1] - 150, "?", 250, (255, 205, 90), 8)
mid(640, 22, "YOUR BED IS MOVING", 80, (255, 205, 90))
mid(L[0], 625, "TONIGHT", 56, (235, 240, 250)); mid(Rt[0], 628, "250 MILLION YEARS", 50, (235, 240, 250))
im.save(ROOT / "output/ep037_thumb.jpg", quality=92)
