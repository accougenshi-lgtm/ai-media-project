"""EP035s Geminids shots: real NASA photos/radar + self-made rubble, meteors and a to-scale orbit.
python episodes/ep035s_clips.py [name...] -> output/ep035s/*.mp4"""
import sys, pathlib, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "pipeline"))
from fonts import QSV, font_path
from short_v2 import nasa
W, H, FPS = 1080, 1920, 30; OUT = ROOT / "output/ep035s"; OUT.mkdir(parents=True, exist_ok=True)
font = lambda n: ImageFont.truetype(font_path(), n)
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
AMBER = (245, 158, 11)
def write(name, dur, frame):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *QSV, str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)):
        a = np.asarray(frame(k / FPS)).clip(0, 255).astype(np.uint8); p.stdin.write(a.tobytes())
        if k == 40: Image.fromarray(a).save(OUT / f"{name}.jpg")
    p.stdin.close(); assert p.wait() == 0
def text(d, xy, t, size=32, col=(200, 200, 200)): d.text(xy, t, font=font(size), fill=col, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
def glow(base, lay, r=8, k=.9):
    return np.asarray(base).astype(np.float32) + np.asarray(lay).astype(np.float32) + k * np.asarray(lay.filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
def cam(im, t, dur, c0, c1):
    u = t / dur; cx, cy, h = [a + (b - a) * u for a, b in zip(c0, c1)]; w = h * W / H
    return im.transform((W, H), Image.AFFINE, (w / W, 0, cx - w / 2, 0, h / H, cy - h / 2), Image.BICUBIC)

# --- 1 rubble river: rocks pass the camera and fall toward Earth, flashing at its edge
EARTH = Image.open(ROOT / "output/ep035s/earth.png").convert("RGB")
rng = np.random.default_rng(35); N = 230
R_ang, R_rad, R_ph, R_sp, R_sz = rng.uniform(0, 2*np.pi, N), rng.uniform(.25, 1.5, N), rng.uniform(0, 1, N), rng.uniform(.45, .9, N), rng.uniform(.5, 1.6, N)
F_ang, F_rad = rng.uniform(0, 2*np.pi, 60), np.sqrt(rng.uniform(0, .85, 60))
STARS = [(int(rng.integers(0, W)), int(rng.integers(0, H)), int(rng.integers(50, 170))) for _ in range(350)]
def f_river(t):
    im = Image.new("RGB", (W, H), (2, 3, 8)); d = ImageDraw.Draw(im)
    for x, y, b in STARS: d.point((x, y), fill=(b, b, b))
    R = int(250 + 26 * t); cx, cy = 540, 800
    e = EARTH.resize((2*R, 2*R), Image.LANCZOS); m = Image.new("L", (2*R, 2*R)); ImageDraw.Draw(m).ellipse((3, 3, 2*R-3, 2*R-3), fill=255)
    im.paste(e, (cx - R, cy - R), m.filter(ImageFilter.GaussianBlur(2)))
    lay = Image.new("RGB", (W, H)); L = ImageDraw.Draw(lay)
    L.ellipse((cx-R-5, cy-R-5, cx+R+5, cy+R+5), outline=(40, 90, 170), width=8)
    for j in range(60):   # meteor flashes on the disc
        age = (t * 1.6 + j * .137) % 2.2
        if age > .35: continue
        x, y = cx + F_rad[j]*R*np.cos(F_ang[j]), cy + F_rad[j]*R*np.sin(F_ang[j]); g = 1 - age/.35; s = 60 * age
        L.line((x - s, y - s*.5, x, y), fill=(int(255*g), int(225*g), int(150*g)), width=4)
    a = glow(im, lay, 10); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for q in np.argsort(((R_ph + t * R_sp) % 1))[::-1]:   # far (f near 1) first
        f = (R_ph[q] + t * R_sp[q]) % 1; z = .12 + 2.4 * f
        k = 620 * R_rad[q] / z * (1 - .55 * f); x, y = cx + k * np.cos(R_ang[q]), cy + k * np.sin(R_ang[q]); s = 13 * R_sz[q] / z
        if f > .93 or not (-200 < x < W+200 and -200 < y < H+200): continue
        s = min(s, 85); r = np.random.default_rng(int(q)); th = np.linspace(0, 2*np.pi, 13)[:-1] + t * (R_sz[q] - .9); rr = s * r.uniform(.72, 1.15, 12); b = .45 + .55 * min(1, f * 3)
        d.polygon([(x + v*np.cos(h), y + v*np.sin(h)) for h, v in zip(th, rr)], fill=tuple(int(c*b) for c in (168, 146, 122)))
        d.polygon([(x + s*.2 + v*.7*np.cos(h), y + s*.2 + v*.7*np.sin(h)) for h, v in zip(th, rr)], fill=tuple(int(c*b) for c in (96, 82, 70)))
    text(d, (540, 1780), "illustration, rocks not to scale"); return im

# --- 2/6 real NASA night-sky photos with meteors from one radiant
def meteors(im, t, rad, seed, rate, ymax):
    lay = Image.new("RGB", (W, H)); d = ImageDraw.Draw(lay)
    for j in range(70):
        r = np.random.default_rng(seed * 100 + j); age = t - j / rate + .35
        if not 0 < age < .75: continue
        th = r.uniform(.15*np.pi, .85*np.pi) if r.random() < .7 else r.uniform(0, 2*np.pi); d0 = r.uniform(150, 420); ln = r.uniform(380, 760)
        hd = d0 + ln * ease(age / .45); tl = d0 + ln * ease((age - .18) / .5); g = 1 - max(0, age - .4) / .35
        for s in range(14):
            u0, u1 = tl + (hd - tl) * s / 14, tl + (hd - tl) * (s + 1) / 14; b = g * ((s + 1) / 14) ** 1.5
            p0, p1 = [(rad[0] + u*np.cos(th), rad[1] + u*np.sin(th)) for u in (u0, u1)]
            if p1[1] > ymax: break
            d.line((*p0, *p1), fill=(int(255*b), int(244*b), int(190*b)), width=2 + s // 3)
    return glow(im, lay, 9, 1.0)
P1, P2 = [Image.open(nasa(i)).convert("RGB") for i in ("NHQ202108110001", "NHQ202108100009")]
def f_shoot(t):
    a = meteors(cam(P1, t, 6, (620, 830, 1560), (700, 800, 1400)).point(lambda v: min(255, int(v*1.25))), t, (300, 150), 3, 7.0, 1250)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); text(ImageDraw.Draw(im), (540, 1780), "real NASA photo, extra meteors added"); return im
def f_look(t):
    a = meteors(cam(P2, t, 6, (1010, 740, 1300), (1060, 725, 1440)).point(lambda v: min(255, int(v*1.2))), t, (560, 260), 8, 8.0, 1380)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); text(ImageDraw.Draw(im), (540, 1780), "real NASA photo, extra meteors added"); return im

# --- 3 orbits to scale, seen from above the Sun's north pole. JPL Horizons elements for Phaethon (2026-12-09 solution)
def orbit(a, e, i, om, w, M):
    M = np.atleast_1d(M); E = M.copy()
    for _ in range(60): E = E - (E - e*np.sin(E) - M) / (1 - e*np.cos(E))
    xp, yp = a*(np.cos(E) - e), a*np.sqrt(1 - e*e)*np.sin(E); i, om, w = map(np.radians, (i, om, w))
    return np.stack([xp*(np.cos(w)*np.cos(om) - np.sin(w)*np.sin(om)*np.cos(i)) - yp*(np.sin(w)*np.cos(om) + np.cos(w)*np.sin(om)*np.cos(i)),
                     xp*(np.cos(w)*np.sin(om) + np.sin(w)*np.cos(om)*np.cos(i)) - yp*(np.sin(w)*np.sin(om) - np.cos(w)*np.cos(om)*np.cos(i))], -1)
PHA = (1.2714117, .8897622, 22.3132, 265.0940, 322.3067); MER = (.387098, .205630, 7.005, 48.331, 29.124); EAR = (1.0, .0167, 0, 0, 102.94)
ALL = np.linspace(0, 2*np.pi, 900)
def px(p, sc, c): return [(c[0] + x*sc, c[1] - y*sc) for x, y in p]
def f_orbit(t):
    im = Image.new("RGB", (W, H), (3, 4, 10)); d = ImageDraw.Draw(im)
    for x, y, b in STARS: d.point((x, y), fill=(b, b, b))
    path = orbit(*PHA, ALL); sc, c = 385, (540, 830)
    mid = (path.max(0) + path.min(0)) / 2; c = (540 - mid[0]*sc*.55, 830 + mid[1]*sc*.55)
    for el, col in ((EAR, (70, 120, 210)), (MER, (150, 150, 150))): d.line(px(orbit(*el, ALL), sc, c), fill=col, width=4)
    d.line(px(path, sc, c), fill=(150, 96, 20), width=4)
    lay = Image.new("RGB", (W, H)); L = ImageDraw.Draw(lay); L.ellipse((c[0]-17, c[1]-17, c[0]+17, c[1]+17), fill=(255, 210, 90))
    Ms = -.9 + t * .42; tail = orbit(*PHA, np.linspace(Ms - .35, Ms, 40)); q = px(tail, sc, c)
    for s in range(39): L.line((*q[s], *q[s+1]), fill=tuple(int(v*s/39) for v in AMBER), width=9)
    x, y = q[-1]; L.ellipse((x-13, y-13, x+13, y+13), fill=(255, 230, 190))
    a = glow(im, lay, 14, 1.0); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    ex = px(orbit(*EAR, np.radians([100])), sc, c)[0]
    text(d, (x, y - 48 if y > 300 else y + 48), "Phaethon", 36, AMBER); text(d, (c[0], c[1] + 385 + 40), "Earth's orbit", 34, (120, 165, 250)); text(d, (c[0] - 20, c[1] + 195), "Mercury's orbit", 30, (190, 190, 190))
    text(d, (540, 1500), "orbits to scale, seen from above", 34); return im

# --- 4 real Arecibo radar frames of Phaethon (Dec 2017), then rubble bursting off (illustration)
RAD = Image.open(nasa("PIA22185")).convert("L")
def cell(k):
    x, y = (k % 6) * 240, (k // 6) * 240; a = np.asarray(RAD.crop((x + 20, y + 30, x + 220, y + 225)).resize((1080, 1053), Image.BICUBIC)).astype(np.float32)
    g = np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(5))).astype(np.float32); return ((g - 62) * 1.75).clip(0, 255)
CELLS = [cell(k) for k in range(22)]
B_a, B_v, B_s = rng.uniform(0, 2*np.pi, 260), rng.uniform(60, 620, 260), rng.uniform(2, 11, 260)
fade = np.clip(np.minimum(np.arange(1053), 1052 - np.arange(1053)) / 140, 0, 1)[:, None] * np.clip(np.minimum(np.arange(1080), 1079 - np.arange(1080)) / 120, 0, 1)[None]
def radar(t):
    k = t * 9; i = int(k) % 21; g = (CELLS[i] * (1 - k % 1) + CELLS[i+1] * (k % 1)) * fade
    a = np.zeros((H, W, 3), np.float32); a[330:1383] = g[..., None] * np.array([1.0, .86, .68]); return a
def f_radar(t):
    im = Image.fromarray(radar(t).astype(np.uint8)); text(ImageDraw.Draw(im), (540, 1780), "real radar images, Arecibo/NASA/NSF, 2017"); return im
def f_burst(t):
    tb = 1.9; a = radar(t); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); lay = Image.new("RGB", (W, H)); L = ImageDraw.Draw(lay); u = t - tb
    if u > 0:
        if u < .5: r = 60 + 500*u; g = .55 * (1 - u/.5); L.ellipse((540-r, 800-r, 540+r, 800+r), fill=tuple(int(v*g) for v in (255, 190, 110)))
        for q in range(260):
            dist = 20 + B_v[q] * (u * 1.5) ** .75; x, y = 540 + dist*np.cos(B_a[q]), 800 + dist*np.sin(B_a[q]); s = B_s[q]; b = max(.25, 1 - u*.3)
            L.ellipse((x-s, y-s, x+s, y+s), fill=tuple(int(v*b) for v in (225, 180, 125)))
    a = glow(im, lay, 12, .7); im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); text(ImageDraw.Draw(im), (540, 1780), "illustration on real radar images"); return im
if __name__ == "__main__":
    for n, d, f in [("river", 6, f_river), ("shoot", 7, f_shoot), ("orbit", 6, f_orbit), ("radar", 4, f_radar), ("burst", 6, f_burst), ("look", 6, f_look)]:
        if len(sys.argv) < 2 or n in sys.argv[1:]: write(n, d, f); print(n, flush=True)
