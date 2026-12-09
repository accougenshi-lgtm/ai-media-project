"""EP032s animated shots built from real NASA media (credits in assets/pd/credits.json). python episodes/ep032s_clips.py → output/ep032s_clips/*.mp4"""
import sys, pathlib, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "pipeline"))
from fonts import QSV, font_path
W, H, FPS = 1080, 1920, 30; C = ROOT / "assets/cache"; OUT = ROOT / "output/ep032s_clips"; OUT.mkdir(parents=True, exist_ok=True)
font = lambda n: ImageFont.truetype(font_path(), n)
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
AMBER = (245, 158, 11)
def write(name, dur, frame):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *QSV, str(OUT / f"{name}.mp4")], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)): p.stdin.write(np.asarray(frame(k / FPS)).clip(0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0
def label(a, txt, xy, size=44, col=(255, 255, 255)):
    im = Image.fromarray(np.asarray(a).clip(0, 255).astype(np.uint8)); ImageDraw.Draw(im).text(xy, txt, font=font(size), fill=col, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0)); return im
m = Image.open(C / "GSFC_20171208_Archive_e001861.jpg").convert("RGB").crop((60, 60, 1860, 1860))   # full disk
MOON = np.asarray(m.resize((900, 900), Image.LANCZOS)).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# 1. real moonrise over New Orleans (NASA MAF), Moon enlarged 1x -> 2x and scene brightened
raw = C / "ep032s_maf.png"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "9", "-i", str(C / "MAF_20230801_SupermoonTL.mp4"), "-frames:v", "1", str(raw)], check=True)
src = np.asarray(Image.open(raw).convert("RGB")).astype(np.float32)
sky = src.copy(); Y, X = np.mgrid[0:1080, 0:1920]; r = np.hypot(X - 1023, Y - 550)
fill = np.median(src[300:700, 1200:1260], axis=(0, 1)); w = np.clip((215 - r) / 60, 0, 1)[..., None]
w[705:] = 0; sky = sky * (1 - w) + fill * w    # remove the original Moon + glow from the sky
land = src[705:].copy(); 
bgim = Image.fromarray(sky.astype(np.uint8)).crop((720, 0, 1327, 1080)).resize((W, H), Image.LANCZOS); BG = np.asarray(bgim).astype(np.float32)
CX, CY, R0 = 540, 830, 116
def f1(t):
    u = ease((t - 0.7) / 1.8); R = R0 * (1 + u); rr = np.hypot(xx - CX, yy - CY)
    glow = np.exp(-np.maximum(rr - R, 0) / (70 + 90 * u))[..., None] * np.array([150, 75, 25]) * (0.5 + 0.5 * u)
    a = BG * (1 + 1.6 * u) + glow
    d = int(round(R * 2)); disk = np.asarray(Image.fromarray(MOON.astype(np.uint8)).resize((d, d), Image.LANCZOS)).astype(np.float32) * np.array([1.35, 1.12, .72])
    x0, y0 = CX - d // 2, CY - d // 2; q = np.clip(R - np.hypot(xx[y0:y0+d, x0:x0+d] - CX, yy[y0:y0+d, x0:x0+d] - CY), 0, 1)[..., None]
    a[y0:y0+d, x0:x0+d] = a[y0:y0+d, x0:x0+d] * (1 - q) + disk * q
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im)
    if t > .6:
        for k in range(0, 360, 12): dr.arc((CX - R0, CY - R0, CX + R0, CY + R0), k, k + 6, fill=(255, 255, 255), width=4)
        dr.text((CX, CY + R0 - 34), "today", font=font(34), fill=(255, 255, 255), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    return im
# 2. Bay of Fundy high vs low tide (NASA/ASTER PIA01912)
P = Image.open(C / "PIA01912.jpg").convert("RGB")
def panel(y): 
    from PIL import ImageEnhance
    return ImageEnhance.Color(P.crop((560, y, 1180, y + 1100)).resize((W + 120, H + 214), Image.LANCZOS)).enhance(.8)
HI, LO = panel(0), panel(1114)
def f2(t):
    u = ease((t - .9) / .5); z = int(50 * min(t / 4, 1)); box = (z, z, W + 120 - z, H + 214 - z)
    a = np.asarray(HI.crop(box).resize((W, H), Image.BILINEAR)).astype(np.float32); b = np.asarray(LO.crop(box).resize((W, H), Image.BILINEAR)).astype(np.float32)
    return label(a * (1 - u) + b * u, "LOW TIDE" if u > .5 else "HIGH TIDE", (540, 440), 64, (255, 190, 60))
# 3. full Moon to full Moon in ~10 days, phases computed on the real Moon
gy, gx = np.mgrid[0:900, 0:900]; nx, ny = (gx - 450) / 450, (gy - 450) / 450; nz = np.sqrt(np.clip(1 - nx**2 - ny**2, 0, 1))
def f3(t):
    u = min(1, t / 2.2); th = 2 * np.pi * u   # 0 = full
    s = np.clip((-nx * np.sin(th) + nz * np.cos(th)) * 6 + .15, .03, 1); s = s[..., None] * (np.hypot(nx, ny) < 1)[..., None]
    a = np.zeros((H, W, 3), np.float32); a[500:1400, 90:990] = MOON * s * 1.1
    return label(label(a, f"DAY {round(9.9 * u)}", (540, 430), 96, (255, 190, 60)), "today it takes 29.5 days", (540, 1490), 40)
# 4. twice-as-wide Moon swallows the Sun (illustration)
SUN = 190
def f4(t):
    u = ease(t / 2.0); mx = 540 + (1 - u) * 720; my = 830 + (1 - u) * 160; rr = np.hypot(xx - 540, yy - 830); cov = np.clip(1 - abs(mx - 540) / 300, 0, 1)
    sky = np.array([70, 120, 190]) * (1 - cov) * .6 + np.array([8, 10, 22])
    a = np.ones((H, W, 3), np.float32) * sky + (np.exp(-np.maximum(rr - SUN, 0) / (60 + 170 * cov))[..., None] * np.array([255, 225, 170]) * (.55 + .1 * np.sin(6 * np.arctan2(yy - 830, xx - 540)))[..., None])
    s = np.clip(SUN - rr, 0, 1)[..., None]; a = a * (1 - s) + np.array([255, 244, 214]) * s
    q = np.clip(SUN * 2 - np.hypot(xx - mx, yy - my), 0, 1)[..., None]; a = a * (1 - q) + np.array([5, 5, 8]) * q
    return label(a, "illustration", (540, 1430), 32, (200, 200, 200))
write("moon", 8, f1); write("tide", 6, f2); write("phases", 6, f3); write("swallow", 6, f4)
# 5. real 2024 totality, edges feathered to black
ft = "clip(min(Y,1079-Y)/110,0,1)"
yv = f"geq=lum='16+(lum(X,Y)-16)*{ft}':cb='128+(cb(X,Y)-128)*{ft}':cr='128+(cr(X,Y)-128)*{ft}'"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "28.5", "-i", str(C / "TIMEWARP_ECLIPSE.mp4"), "-t", "8", "-vf", "fps=30,format=yuv444p," + yv + ",scale=1728:972,crop=1080:972,pad=1080:1920:0:344:black", *QSV, str(OUT / "totality.mp4")], check=True)
