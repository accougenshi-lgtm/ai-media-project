"""EP034s shots: NASA images + self-made dust/oscilloscope/ruler animation. python episodes/ep034s_clips.py -> output/ep034s/*.mp4"""
import sys, pathlib, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "pipeline"))
from fonts import QSV, font_path
from short_v2 import nasa
W, H, FPS = 1080, 1920, 30; OUT = ROOT / "output/ep034s"; OUT.mkdir(parents=True, exist_ok=True)
font = lambda n: ImageFont.truetype(font_path(), n)
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
AMBER = (245, 158, 11)
def write(name, dur, frame):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *QSV, str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)):
        a = frame(k / FPS); p.stdin.write(np.asarray(a).clip(0, 255).astype(np.uint8).tobytes())
        if k == 20: Image.fromarray(np.asarray(a).clip(0, 255).astype(np.uint8)).save(OUT / f"{name}.jpg")
    p.stdin.close(); assert p.wait() == 0
def text(d, xy, t, size=32, col=(200, 200, 200)): d.text(xy, t, font=font(size), fill=col, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
def img(i): return Image.open(nasa(i)).convert("RGB")
def cam(im, t, dur, c0, c1):
    """animated crop: c = (centre x, centre y, crop height) in source pixels"""
    u = t / dur; cx, cy, h = [a + (b - a) * u for a, b in zip(c0, c1)]; w = h * W / H
    return im.transform((W, H), Image.AFFINE, (w / W, 0, cx - w / 2, 0, h / H, cy - h / 2), Image.BICUBIC)

# --- dust streaks rushing at the camera + flashes where they strike
rng = np.random.default_rng(34); N = 150
ang, rad, ph, sp = rng.uniform(0, 2 * np.pi, N), rng.uniform(.10, 1.0, N), rng.uniform(0, 1, N), rng.uniform(.9, 1.9, N)
def dust(im, t, vp=(540, 560), n=N):
    lay = Image.new("RGB", (W, H)); d = ImageDraw.Draw(lay)
    for a, r, p, s in zip(ang[:n], rad[:n], ph[:n], sp[:n]):
        f = (p + t * s) % 1; z0, z1 = 1.02 - f, 1.02 - min(1, f + .035); k0, k1 = .16 * r / (z0 + .02), .16 * r / (z1 + .02)
        q = [(vp[0] + np.cos(a) * 900 * k, vp[1] + np.sin(a) * 900 * k) for k in (k0, k1)]; b = int(60 + 195 * f)
        d.line(q, fill=(b, int(b * .9), int(b * .7)), width=1 + int(5 * f))
    return np.asarray(im).astype(np.float32) + np.asarray(lay).astype(np.float32) + .8 * np.asarray(lay.filter(ImageFilter.GaussianBlur(7))).astype(np.float32)
fy, fx = np.mgrid[0:H, 0:W].astype(np.float32)
def flash(a, t, pts, rate):
    """short white-hot flash every 1/rate s at a pseudo-random point of pts"""
    for j in range(3):
        k = int(t * rate) - j; age = t - k / rate
        if k < 0 or age > .30: continue
        x, y = pts[(k * 7) % len(pts)]; y0, y1, x0, x1 = max(0, y - 200), y + 200, max(0, x - 200), x + 200
        r = np.hypot(fx[y0:y1, x0:x1] - x, fy[y0:y1, x0:x1] - y); g = np.exp(-age / .09)
        a[y0:y1, x0:x1] += ((np.exp(-(r / 14) ** 2) * 300 + np.exp(-r / 45) * 110) * g)[..., None] * np.array([1, .88, .6])
    return a
NEP = img("PIA02210"); VOY = img("PIA14111"); ART = img("PIA26353"); RING = img("PIA01493"); _b = np.asarray(img("PIA19380")).astype(int)
BELT = Image.fromarray((255 - _b.max(2, keepdims=True) - _b.min(2, keepdims=True) + _b).clip(0, 255).astype(np.uint8))   # dark background, hues kept
def f_hail(t):
    z = 1 + .05 * t; base = np.asarray(cam(NEP, t, 6, (500, 640, 700), (500, 640, 560))).astype(np.float32) * .8
    v = VOY.resize((1400, 1050), Image.LANCZOS); va = np.asarray(v).astype(np.float32); sx, sy = int(8 * np.sin(t * 37)), int(8 * np.cos(t * 43))
    y0 = 660 + sy; x0 = 150 + sx; bl = base[y0:y0 + 1050, :]; vv = va[:, x0:x0 + W]
    m = np.clip(vv.max(axis=2, keepdims=True) / 45, 0, 1); ramp = np.clip(np.minimum(np.arange(1050), 1049 - np.arange(1050)) / 160, 0, 1)[:, None, None]
    base[y0:y0 + 1050, :] = bl * (1 - m * ramp) + vv * m * ramp
    a = dust(Image.fromarray(base.clip(0, 255).astype(np.uint8)), t, (540, 620))
    a = flash(a, t, [(430, 1010), (620, 960), (760, 1030), (520, 1060), (350, 980), (560, 1180), (680, 1090)], 11)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); text(ImageDraw.Draw(im), (540, 1780), "illustration"); return im
def f_scope(t):
    im = Image.new("RGB", (W, H), (4, 10, 9)); d = ImageDraw.Draw(im)
    for x in range(0, W, 108): d.line((x, 520, x, 1180), fill=(18, 44, 38))
    for y in range(520, 1181, 110): d.line((0, y, W, y), fill=(18, 44, 38))
    r = np.random.default_rng(5); sig = r.normal(0, 9, 9000); hits = np.sort(r.integers(0, 8900, 150))
    for h in hits: L = 34; sig[h:h + L] += r.uniform(90, 290) * r.choice([-1, 1]) * np.exp(-np.arange(L) / 8) * np.cos(np.arange(L) / 2.3)
    o = int(t * 900) % 7000; pts = [(i * 3, 850 - sig[o + i]) for i in range(361)]
    g = Image.new("RGB", (W, H)); ImageDraw.Draw(g).line(pts, fill=(90, 255, 190), width=9)
    a = np.asarray(im).astype(np.float32) + np.asarray(g.filter(ImageFilter.GaussianBlur(10))) * .9
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.line(pts, fill=(170, 255, 220), width=3)
    text(d, (540, 440), "each spike = one speck", 48, (170, 255, 220)); text(d, (540, 1500), "illustration of the antenna signal"); return im
def f_ring(t):
    a = dust(cam(RING, t, 5, (560, 560, 1080), (900, 620, 860)), t, (540, 900), 40); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    text(ImageDraw.Draw(im), (540, 1780), "real Voyager 2 photo (dust added)"); return im
def f_belt(t):
    return np.asarray(cam(BELT, t, 4, (750, 750, 2720), (560, 1000, 1050))).astype(np.float32) * [1.0, .9, .75]
ast = None
def rock(d, x, y, R, seed):
    r = np.random.default_rng(seed); th = np.linspace(0, 2 * np.pi, 16)[:-1]; rr = R * r.uniform(.75, 1.15, 15)
    d.polygon([(x + q * np.cos(h), y + q * np.sin(h)) for h, q in zip(th, rr)], fill=(150, 132, 112))
    d.polygon([(x + R * .22 + q * .72 * np.cos(h), y + R * .2 + q * .72 * np.sin(h)) for h, q in zip(th, rr)], fill=(98, 84, 70))
def f_gap(t):
    """to scale on distance: Earth-Moon 384,400 km = 354 px; asteroid gap 965,600 km = 889 px"""
    im = Image.new("RGB", (W, H), (5, 7, 14)); d = ImageDraw.Draw(im); r = np.random.default_rng(1)
    for x, y, b in zip(r.integers(0, W, 260), r.integers(0, H, 260), r.integers(40, 170, 260)): d.point((int(x), int(y)), fill=(int(b),) * 3)
    x0, px, u = 95, 889, ease(t / 1.0)
    rock(d, x0, 700, 34, 3); d.line((x0 + 45, 700, x0 + 45 + (px - 90) * u, 700), fill=AMBER, width=7)
    if u > .95: rock(d, x0 + px, 700, 30, 8)
    text(d, (540, 620), "asteroid to asteroid (average)", 42, (255, 255, 255)); text(d, (540, 770), "about 1,000,000 km", 52, AMBER)
    v = ease((t - .7) / .7)
    if v > 0:
        d.ellipse((x0 - 14, 986, x0 + 14, 1014), fill=(90, 150, 255)); d.line((x0 + 22, 1000, x0 + 22 + 332 * v, 1000), fill=(200, 220, 255), width=5)
        if v > .95: d.ellipse((x0 + 348, 994, x0 + 360, 1006), fill=(210, 210, 210))
        d.text((x0, 1034), "Earth to Moon: 384,400 km", font=font(38), fill=(200, 220, 255))
    return im
STAR = np.random.default_rng(7); sxy = STAR.uniform(-1, 1, (2600, 2)); sz = STAR.uniform(0, 1, 2600)
def f_stars(t):
    im = Image.new("RGB", (W, H), (3, 4, 10)); d = ImageDraw.Draw(im)
    for (x, y), z in zip(sxy, sz):
        q = (z - t * .13) % 1 + .04; X, Y = 540 + x * 430 / q, 900 + y * 700 / q; R = min(8, 1.5 / q ** .7); b = int(255 * min(1, 1.15 - q))
        d.ellipse((X - R, Y - R, X + R, Y + R), fill=(b, b, min(255, b + 25)))
    v = VOY.resize((900, 675), Image.LANCZOS); m = Image.eval(v.convert("L"), lambda p: min(255, p * 4)); edge = Image.new("L", v.size); ImageDraw.Draw(edge).rectangle((40, 40, 820, 635), fill=255); edge = edge.filter(ImageFilter.GaussianBlur(30))
    from PIL import ImageChops
    im.paste(v, (110, int(600 + 14 * np.sin(t * 1.3))), ImageChops.multiply(m, edge))
    text(ImageDraw.Draw(im), (540, 1780), "illustration"); return im
def f_twin(t):
    a = np.asarray(cam(ART, t, 6, (840, 560, 1060), (900, 500, 860))).astype(np.float32)
    return flash(a, t + .25, [(560, 860), (470, 780), (640, 960)], .7)
if __name__ == "__main__":
    for n, d, f in [("hail", 6, f_hail), ("scope", 7, f_scope), ("ring", 6, f_ring), ("belt", 5, f_belt), ("gap", 6, f_gap), ("stars", 8, f_stars), ("twin", 8, f_twin)]:
        if len(sys.argv) < 2 or n in sys.argv[1:]: write(n, d, f); print(n)
