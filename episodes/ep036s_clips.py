"""EP036s Jupiter isn't round: real Hubble photo + our own spinning globe from Cassini's map.
python episodes/ep036s_clips.py [name...] -> output/ep036s/*.mp4"""
import sys, pathlib, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "pipeline"))
from fonts import QSV, font_path
from short_v2 import nasa
W, H, FPS = 1080, 1920, 30; OUT = ROOT / "output/ep036s"; OUT.mkdir(parents=True, exist_ok=True)
font = lambda n: ImageFont.truetype(font_path(), n)
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
AMBER = (245, 158, 11); WHITE = (235, 235, 235)
def write(name, dur, frame):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *QSV, str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)): p.stdin.write(np.asarray(frame(k / FPS)).clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0
def text(d, xy, t, size=32, col=(200, 200, 200), anchor="mm"): d.text(xy, t, font=font(size), fill=col, anchor=anchor, stroke_width=4, stroke_fill=(0, 0, 0))
rng = np.random.default_rng(36)
SKY = Image.new("RGB", (W, H), (2, 3, 8)); _d = ImageDraw.Draw(SKY)
for _ in range(420):
    b = int(rng.integers(40, 170)); _d.point((int(rng.integers(0, W)), int(rng.integers(0, H))), fill=(b, b, b))

# --- real Hubble photo (21 April 2014). Measured on the 1000 px original: lit disc x 68-950, y 78-922. The circle uses the
# VISIBLE width (882 px; a sliver of the left limb is in shadow), so the polar gap shown is a conservative one.
HUB = Image.open(nasa("GSFC_20171208_Archive_e001094")).convert("RGB")
SS = 2; K = 920 / 882; CX, CY = 540, 770          # photo px -> screen px
BIG = HUB.resize((int(1000 * K * SS),) * 2, Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 70, 2)).point(lambda v: min(255, int(v * 1.08)))
def hub_frame(sweep, crescent):
    """full-res (SS x) canvas: photo, amber circle drawn through `sweep` degrees, amber polar gaps at strength `crescent`"""
    im = SKY.resize((W * SS, H * SS)); ox, oy = (CX - 509 * K) * SS, (CY - 500 * K) * SS
    m = BIG.convert("L").point(lambda v: min(255, v * 12)); im.paste(BIG, (int(ox), int(oy)), m)
    R = 460 * SS; c = (CX * SS, CY * SS)
    if crescent > 0:
        rx, ry = R, 422 * K * SS; mk = Image.new("L", im.size); md = ImageDraw.Draw(mk)
        md.ellipse((c[0]-R, c[1]-R, c[0]+R, c[1]+R), fill=int(230 * crescent)); md.ellipse((c[0]-rx, c[1]-ry, c[0]+rx, c[1]+ry), fill=0)
        im.paste(Image.new("RGB", im.size, AMBER), (0, 0), mk)
    if sweep > 0: ImageDraw.Draw(im).arc((c[0]-R, c[1]-R, c[0]+R, c[1]+R), -90, -90 + sweep, fill=(255, 190, 60), width=6 * SS)
    return im
def view(im, cx, cy, z):   # crop of the SS canvas so that (cx, cy) sits at (540, 770) zoomed z
    w, h = W / z, H / z; x0, y0 = cx - 540 / z, cy - 770 / z
    return im.transform((W, H), Image.AFFINE, (w / W * SS, 0, x0 * SS, 0, h / H * SS, y0 * SS), Image.BICUBIC)
FULL0, FULL1 = hub_frame(360, 0), hub_frame(360, 1)
def credit(im): text(ImageDraw.Draw(im), (540, 1780), "real photo: NASA/ESA Hubble, 2014", 30); return im
def f_hook(t):
    base = hub_frame(0, 0) if t < .12 else hub_frame(360 * ease((t - .12) / .75), 0) if t < .9 else FULL0
    if t > .9: base = Image.blend(FULL0, FULL1, ease((t - .9) / .3))
    return credit(view(base, 540, 770, 1.0 + .035 * t))
def f_pole(t):
    u = ease(t / 1.1); p = .72 + .28 * np.cos(t * 7); im = view(Image.blend(FULL0, FULL1, p), 540, 770 + (322 - 770) * u, 1.07 + 2.0 * u)
    if t > .9:
        g = ease((t - .9) / .3); d = ImageDraw.Draw(im); y = 560 - 30 * g; d.line((540, y - 90, 540, y + 80), fill=WHITE, width=9); d.polygon([(512, y + 76), (568, y + 76), (540, y + 122)], fill=WHITE)
        text(d, (540, y - 140), "the gap", 60, WHITE)
    return credit(im)

# --- our own globe: Cassini's cylindrical map on a true-shape (flattened) Jupiter
MAP = np.asarray(Image.open(nasa("PIA07782")).convert("RGB").resize((3600, 1800), Image.LANCZOS)).astype(np.float32) * np.array([1.06, 1.0, .9])
FL = 66854 / 71492
def globe(R, lon, squash=FL):
    n = 2 * R + 6; y, x = np.mgrid[0:n, 0:n].astype(np.float32); x = (x - n / 2 + .5) / R; y = (y - n / 2 + .5) / (R * squash)
    r2 = x * x + y * y; z = np.sqrt(np.clip(1 - r2, 0, 1)); lat = np.arcsin(np.clip(y, -1, 1)); L = np.degrees(np.arctan2(x, z)) + lon
    u = (L % 360) * 10; v = np.clip((np.degrees(lat) + 90) * 10, 0, 1798.9); u0, v0 = u.astype(int), v.astype(int); fu, fv = (u - u0)[..., None], (v - v0)[..., None]
    g = lambda a, b: MAP[b, a % 3600]
    c = (g(u0, v0) * (1 - fu) + g(u0 + 1, v0) * fu) * (1 - fv) + (g(u0, v0 + 1) * (1 - fu) + g(u0 + 1, v0 + 1) * fu) * fv
    sh = np.clip(z * .93 - x * .25 + .12, 0, 1.15)[..., None] ** .75; a = np.clip((1 - np.sqrt(r2)) * R, 0, 1)
    return Image.fromarray((c * sh * 1.1).clip(0, 255).astype(np.uint8)), Image.fromarray((a * 255).astype(np.uint8))
def put(im, cx, cy, R, lon, sq=FL):
    g, m = globe(R, lon, sq); im.paste(g, (int(cx - g.width / 2), int(cy - g.height / 2)), m)
def f_spin(t):
    u = min(1, t / 3.0); im = SKY.copy(); put(im, 540, 830, 420, 250 - 360 * u); d = ImageDraw.Draw(im)
    mins = int(595.5 * u); text(d, (540, 365), f"{mins // 60} h {mins % 60:02d} min", 84, AMBER)
    # two day bars on the same scale: Jupiter 9.93 h, Earth 24 h
    for y, lab, hrs in ((1470, "Jupiter", 9.925), (1540, "Earth", 24)):
        text(d, (90, y), lab, 34, WHITE, "lm"); d.rounded_rectangle((260, y - 16, 260 + 640, y + 16), 16, fill=(38, 40, 48)) if lab == "Earth" else None
        el = 9.925 * u; f = min(1, el / 24); w = max(34, 640 * f); d.rounded_rectangle((260, y - 16, 260 + w, y + 16), 16, fill=AMBER if lab == "Jupiter" else (110, 160, 250))
        if lab == "Jupiter": d.rounded_rectangle((260, y - 16, 260 + 640 * 9.925 / 24, y + 16), 16, outline=(150, 110, 40), width=2)
    text(d, (540, 1780), "one full turn, sped up; cloud map: NASA Cassini", 30); return im

# --- bulge: true numbers, then the difference with Mars inside it, all on one scale
MARS = Image.open(nasa("PIA00407")).convert("RGB"); _mm = Image.new("L", MARS.size); ImageDraw.Draw(_mm).ellipse((4, 4, MARS.width - 4, MARS.height - 4), fill=255)
KM = 900 / 142984; TALL = 133708 * KM
def f_bulge(t):
    im = SKY.copy(); d = ImageDraw.Draw(im); T1, T2 = 1.6, 2.5
    if t < T1:
        k = ease(t / .5); put(im, 540, 800, 440, 250 - 100 * t, 1 + (FL - 1) * k); d = ImageDraw.Draw(im)
        s = ease((t - .5) / .5); yh = 440 * FL * s
        d.line((540 - 440 * s, 800, 540 + 440 * s, 800), fill=AMBER, width=10); d.line((540, 800 - yh, 540, 800 + yh), fill=WHITE, width=10)
        if t > .8: text(d, (760, 745), "142,984 km", 44, AMBER); text(d, (540, 340), "133,708 km", 44, WHITE)
    else:
        z = 1 + 7.2 * ease((t - T2) / .8); fx = 990 - (990 - 780) * ease((t - T2) / .8)      # zoom on the right end of the bars
        X = lambda km: fx + (km * KM - 900) * z
        for y, km, col, lab in ((560, 142984, AMBER, "wide"), (1080, 133708, WHITE, "tall")):
            d.rectangle((X(0), y - 26, X(km), y + 26), fill=col); 
            text(d, (90, y - 66), f"{lab}: {km:,} km" if t < T2 + .25 else lab, 44, col, "lm")
        a, b = X(133708), X(142984)
        if t > T2 + .5:
            # re-centre the strip
            d.line((a, 600, a, 1160), fill=(120, 120, 120), width=4); d.line((b, 600, b, 1160), fill=(120, 120, 120), width=4)
            m = ease((t - T2 - .6) / .45)
            if m > 0:
                D = int(6792 * KM * z); y = int(-300 + (820 + 300) * m); M = MARS.resize((D, D), Image.LANCZOS); im.paste(M, (int((a + b) / 2 - D / 2), y - D // 2), _mm.resize((D, D), Image.LANCZOS)); d = ImageDraw.Draw(im)
                if m > .95: text(d, ((a + b) / 2, 820 + D / 2 + 34), "Mars", 46, WHITE)
            text(d, (580, 490), "9,276 km extra", 50, AMBER)
    text(d, (540, 1780), "true scale" if t >= T1 else "cloud map: NASA Cassini", 30); return im

# --- chalk sketch that draws a circle, then corrects itself
wob = np.cumsum(rng.normal(0, 1, 400)); wob = (wob - np.linspace(wob[0], wob[-1], 400)); wob = wob / np.abs(wob).max() * 7
GR = Image.fromarray((np.random.default_rng(1).normal(0, 5, (H, W, 1)) + np.array([22, 30, 28])).clip(0, 255).astype(np.uint8))
def f_draw(t):
    im = GR.copy(); d = ImageDraw.Draw(im); s = ease(t / .85); sq = 1 + (FL - 1) * ease((t - 1.0) / .4); th = -np.pi / 2 + 2 * np.pi * np.linspace(0, 1, 400)
    R = 400 + wob; pts = [(540 + r * np.cos(h), 800 + r * sq * np.sin(h)) for r, h in zip(R, th)][:max(2, int(400 * s))]
    for o in (0, 3): d.line([(x + o, y - o) for x, y in pts], fill=(225, 225, 215), width=8, joint="curve")
    if t > .5:
        q = ease((t - .5) / .4)
        for y0, col in ((-200, (214, 170, 120)), (-95, (235, 225, 205)), (70, (205, 140, 95)), (205, (214, 170, 120))):
            hw = np.sqrt(max(0, 392 ** 2 - y0 ** 2)); xs = np.linspace(-hw, -hw + 2 * hw * q, 40); d.line([(540 + x, 800 + sq * (y0 + 9 * np.sin(x / 60 + y0))) for x in xs], fill=col, width=20)
        if q > .9: d.ellipse((620, 800 + sq * 110, 760, 800 + sq * 180), outline=(220, 100, 70), width=14)
    px, py = pts[-1]
    if s < 1: d.line((px, py, px + 70, py - 120), fill=(240, 240, 235), width=26)
    if t > 1.0:
        g = ease((t - 1.0) / .4)
        for sg in (-1, 1):
            y = 800 + sg * (430 - 40 * g); d.line((540, y + sg * 95, 540, y + sg * 40), fill=AMBER, width=10); d.polygon([(508, y + sg * 46), (572, y + sg * 46), (540, y)], fill=AMBER)
    return im
if __name__ == "__main__":
    for n, dur, f in [("hook", 3, f_hook), ("pole", 4, f_pole), ("spin", 4.5, f_spin), ("bulge", 7, f_bulge), ("draw", 3, f_draw)]:
        if len(sys.argv) < 2 or n in sys.argv[1:]: write(n, dur, f); print(n, flush=True)
