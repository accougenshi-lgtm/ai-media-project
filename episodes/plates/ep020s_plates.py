"""Self-made procedural illustrations for EP020s (Hera/DART). Run: python3 episodes/plates/ep020s_plates.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path
W, H = 1188, 2112
OUT = Path(__file__).resolve().parents[2] / "assets/pd"
rng = np.random.default_rng(20)

def noise(h, w, octaves=6, seed=0):
    r = np.random.default_rng(seed); acc = np.zeros((h, w)); amp = 1.0
    for o in range(octaves):
        s = 2 ** (o + 2)
        g = r.standard_normal((s + 1, s + 1))
        img = Image.fromarray(((g - g.min()) / (np.ptp(g) + 1e-9) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        acc += amp * (np.asarray(img, float) / 255 - .5); amp *= .55
    return acc

def starfield(seed=1, n=1400):
    r = np.random.default_rng(seed)
    a = np.zeros((H, W, 3)); a[..., :] = [3, 4, 9]
    neb = noise(H, W, 5, seed + 9); a += np.clip(neb, 0, None)[..., None] * [10, 14, 30]
    ys, xs = r.integers(0, H, n), r.integers(0, W, n); b = r.power(4, n) * 255
    for y, x, v in zip(ys, xs, b): a[y, x] = np.maximum(a[y, x], v)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); return img

def rock(size, seed, elong=1.2, light=(-0.6, -0.5, 0.62), crater=None, color=(150, 138, 124)):
    """Lumpy rubble-pile body as RGBA. crater=(cx,cy,r) in unit coords → bowl spanning the face."""
    s = size; yy, xx = np.mgrid[-1:1:s * 1j, -1:1:s * 1j]
    th = np.arctan2(yy, xx)
    lump = 1 + .10 * np.sin(3 * th + seed) + .06 * np.sin(5 * th + 2 * seed) + .04 * noise(s, s, 4, seed)
    x = xx / (0.88 * lump); y = yy / (0.88 * lump / elong)
    rr = x * x + y * y; inside = rr < 1
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    hgt = noise(s, s, 7, seed + 3) * .9
    bould = noise(s, s, 3, seed + 7)
    gy, gx = np.gradient(hgt * 6)
    nx, ny, nz = x - gx * .5, y - gy * .5, z + .05
    if crater:
        cx, cy, cr = crater
        d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / cr
        bowl = d < 1
        nx = np.where(bowl, nx - (x - cx) / cr * 1.6, nx); ny = np.where(bowl, ny - (y - cy) / cr * 1.6, ny)
        rim = (d > .92) & (d < 1.12)
        nx = np.where(rim, nx + (x - cx) / cr * .9, nx); ny = np.where(rim, ny + (y - cy) / cr * .9, ny)
    n = np.sqrt(nx ** 2 + ny ** 2 + nz ** 2) + 1e-9
    L = np.array(light); L = L / np.linalg.norm(L)
    sh = np.clip((nx * L[0] + ny * L[1] + nz * L[2]) / n, 0, 1) ** 0.9
    alb = .75 + .35 * noise(s, s, 6, seed + 11) + .25 * (bould > .18)
    if crater: alb = np.where(bowl, alb * .82, alb)
    rgb = np.stack([sh * alb * c for c in color], -1) + 4
    # rubble: scatter shaded boulders and fine grit (Dimorphos is a rubble pile)
    r2 = np.random.default_rng(seed + 50)
    grit = r2.random((s, s)) * .35 + .8; rgb *= grit[..., None]
    for _ in range(int(s * 0.9)):
        bx, by = r2.integers(0, s, 2); br = max(2, int(r2.power(.25) * s * .018))
        if not inside[by, bx]: continue
        y0, y1, x0, x1 = max(by - br, 0), min(by + br, s), max(bx - br, 0), min(bx + br, s)
        oy, ox = np.mgrid[y0:y1, x0:x1]; dd = ((ox - bx) ** 2 + (oy - by) ** 2) / br ** 2; m = dd < 1
        lit = np.clip(1 - .9 * (((ox - bx) / br) * L[0] + ((oy - by) / br) * L[1]) * -1, .3, 1.6)
        base = rgb[by, bx]
        rgb[y0:y1, x0:x1][m] = (base[None, :] * (0.7 * lit[m])[:, None] + 6)
    a = (inside * 255).astype(np.uint8)
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA"); im.putalpha(Image.fromarray(a).filter(ImageFilter.GaussianBlur(1.2)))
    return im

def spacecraft(d, cx, cy, sc, panels=True, gold=True):
    b = int(26 * sc)
    d.rectangle([cx - b, cy - b, cx + b, cy + b], fill=(205, 170, 70) if gold else (190, 190, 200), outline=(255, 230, 150))
    if panels:
        L = int(150 * sc); t = int(20 * sc)
        for sgn in (-1, 1):
            x0 = cx + sgn * (b + 8); x1 = cx + sgn * (b + 8 + L)
            d.rectangle([min(x0, x1), cy - t, max(x0, x1), cy + t], fill=(30, 50, 110), outline=(120, 150, 220))
            for k in range(1, 6):
                xx = x0 + sgn * k * L // 6; d.line([xx, cy - t, xx, cy + t], fill=(80, 110, 180))
    d.ellipse([cx - b // 2, cy + b - 4, cx + b // 2, cy + b + b // 2], fill=(230, 230, 235))

def save(img, name):
    img.convert("RGB").save(OUT / name); print("wrote", name)

# 1 binary system: Didymos + Dimorphos
im = starfield(1); didy = rock(980, 4, elong=1.15, color=(140, 132, 120)); dimo = rock(300, 9, elong=1.4)
im.paste(didy, (W // 2 - 600, 1050), didy); im.paste(dimo, (W // 2 + 140, 430), dimo)
save(im, "ep020s_binary.png")
# 2 DART approaching Dimorphos
im = starfield(2); dimo = rock(760, 9, elong=1.4); im.paste(dimo, (W // 2 - 380, 1150), dimo)
d = ImageDraw.Draw(im); spacecraft(d, W // 2 - 60, 520, 1.25)
for k in range(40): d.line([W // 2 - 60, 450 - k * 6, W // 2 - 60, 448 - k * 6], fill=(255, 210, 120, 255 - k * 6))
save(im, "ep020s_dart_approach.png")
# 3 impact flash + ejecta
im = starfield(3); dimo = rock(760, 9, elong=1.4); im.paste(dimo, (W // 2 - 380, 1150), dimo)
gl = Image.new("L", (W, H)); g = ImageDraw.Draw(gl)
for r_ in range(420, 0, -6): g.ellipse([W // 2 - r_, 1330 - r_, W // 2 + r_, 1330 + r_], fill=int(255 * (1 - r_ / 420) ** 2))
ej = noise(H, W, 6, 33); yy, xx = np.mgrid[0:H, 0:W]
cone = np.exp(-((xx - W / 2 - (1330 - yy) * .25) / (40 + (1330 - yy).clip(0) * .45)) ** 2) * (yy < 1330) * np.exp(-(1330 - yy).clip(0) / 900)
plume = np.clip(cone * (0.6 + ej * 1.5), 0, 1)
arr = np.asarray(im, float); arr += plume[..., None] * [200, 180, 150]; arr += (np.asarray(gl, float) / 255)[..., None] * [255, 230, 190]
save(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)), "ep020s_impact.png")
# 4 Hera arriving, Dimorphos with crater below
im = starfield(4); dimo = rock(900, 9, elong=1.4, crater=(0.05, 0.05, 0.62)); im.paste(dimo, (W // 2 - 450, 1080), dimo)
d = ImageDraw.Draw(im); spacecraft(d, W // 2 + 120, 560, 1.0, gold=False)
save(im, "ep020s_hera_arrives.png")
# 5 crater close-up spanning the whole moonlet, with tumble arrows
im = starfield(5); dimo = rock(1120, 9, elong=1.4, crater=(0.0, 0.0, 0.78)); im.paste(dimo, (W // 2 - 560, H // 2 - 560), dimo)
d = ImageDraw.Draw(im)
for a0 in (200, 20): d.arc([60, H // 2 - 700, W - 60, H // 2 + 700], a0, a0 + 70, fill=(255, 200, 90), width=10)
save(im, "ep020s_crater_tumble.png")
# 6 Hera + two cubesats around the pair (weighing)
im = starfield(6); didy = rock(820, 4, elong=1.15, color=(140, 132, 120)); dimo = rock(260, 9, elong=1.4, crater=(0, 0, .7))
im.paste(didy, (W // 2 - 410, 1200), didy); im.paste(dimo, (W // 2 - 130, 640), dimo)
d = ImageDraw.Draw(im); d.ellipse([W // 2 - 380, 540, W // 2 + 380, 1020], outline=(110, 170, 255), width=4)
spacecraft(d, W // 2 + 330, 470, .8, gold=False); spacecraft(d, W // 2 - 360, 1000, .35, gold=False); spacecraft(d, W // 2 - 300, 400, .35, gold=False)
save(im, "ep020s_weigh.png")
