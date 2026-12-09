"""Physically ray-traced black hole (Schwarzschild), CPU only, numpy + OpenCV. Built 2026-12-09 for EP033s.
Light paths only depend on one angle (alpha, between the pixel and the direction to the hole), so each frame integrates
~3000 null geodesics once (u'' = -u + 3u^2, u = M/r) and looks every pixel up in that table. Works inside the horizon too
(Gullstrand-Painleve "rain" frame = someone in free fall from rest far away).
  frame(cam) -> float32 BGR linear image.  cam: r, inc (deg above the disk), yaw/pitch/roll (deg, 0 = looking at the hole),
  fov (vertical deg), rain (True = free-falling observer, False = hovering), t (disk time), sky (sky gain), disk (disk gain)."""
import numpy as np, cv2, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / "output" / "blackhole_cache"
PI = np.pi; NA, DP, PMAX = 3000, 0.0125, 7.0; NP = int(PMAX / DP)

def _noise(h, w, seed, oct0=(4, 4), n=6, pers=.55):
    """Fractal noise that tiles horizontally."""
    rg = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1.
    for k in range(n):
        gh, gw = min(h, oct0[0] << k), min(w, oct0[1] << k)
        g = rg.random((gh, gw)).astype(np.float32); p = max(2, gw // 8); g = np.hstack([g[:, -p:], g, g[:, :p]])
        sc = w // gw; big = cv2.resize(g, ((gw + 2 * p) * sc, h), interpolation=cv2.INTER_CUBIC)
        out += amp * big[:, p * sc:p * sc + w]; amp *= pers
    return (out - out.min()) / (out.max() - out.min())

def textures():
    """Self-made sky (stars + faint galaxy band, sqrt-encoded uint8) and disk turbulence. Cached."""
    CACHE.mkdir(parents=True, exist_ok=True); sf, df = CACHE / "sky_v4.npy", CACHE / "disk_v2.npy"
    if not sf.exists():
        W, H = 8192, 4096; rg = np.random.default_rng(11); sky = np.zeros((H, W, 3), np.float32)
        lat = np.linspace(PI / 2, -PI / 2, H)[:, None].astype(np.float32); lon = np.linspace(0, 2 * PI, W, endpoint=False)[None].astype(np.float32)
        n1 = cv2.resize(_noise(1024, 2048, 1), (W, H)); n2 = cv2.resize(_noise(1024, 2048, 2, (8, 8)), (W, H))
        band = np.exp(-((lat - .25 * np.sin(lon) - .1 * (n1 - .5)) / .22) ** 2)
        ctr = lat - .25 * np.sin(lon); dl = np.minimum(lon, 2 * PI - lon); core = np.exp(-(dl / .55) ** 2 - (ctr / .24) ** 2)   # bright galactic core at lon 0
        n3 = cv2.resize(_noise(2048, 4096, 3, (32, 32), 6, .6), (W, H)); pole = np.clip(np.cos(lat) * 1.6 - .35, 0, 1)
        dust = np.clip((n1 - .42) * 3.2, 0, 1) * np.exp(-((ctr - .05 * (n2 - .5)) / .10) ** 2)
        glow = (band * np.clip(n2 - .15, 0, 1) ** 1.5 * .9 + core * (.2 + .8 * n2) * .5) * (.25 + 1.5 * np.clip(n3 - .2, 0, 1) ** 1.3) * (1 - .92 * dust) * .5 * pole
        for c, v in enumerate((.34, .30, .31)): sky[..., c] = v * glow + (.0, .008, .022)[c] * core * n3 * (1 - .9 * dust)
        sky += (np.array([.014, .008, .004], np.float32) * ((n1 * pole)[..., None] ** 2))
        N = 60000; z = rg.uniform(-1, 1, N); la = np.arcsin(z); lo = rg.uniform(0, 2 * PI, N)
        keep = rg.random(N) < .30 + .70 * np.exp(-((la - .25 * np.sin(lo)) / .3) ** 2); la, lo = la[keep], lo[keep]
        mag = np.minimum(.035 * rg.random(len(la)) ** -.85, 6); col = rg.uniform(0, 1, len(la))
        for a, b, m, q in zip(la, lo, mag, col):
            x, y = b / (2 * PI) * W, (PI / 2 - a) / PI * H; s = 1.0 + .25 * min(m, 4); sx = s / max(np.cos(a), .06)
            rx, ry = int(3 * sx) + 1, int(3 * s) + 1; xs = np.arange(int(x) - rx, int(x) + rx + 1); ys = np.arange(max(0, int(y) - ry), min(H, int(y) + ry + 1))
            g = np.exp(-((ys - y)[:, None] / s) ** 2 - ((xs - x) / sx) ** 2) * m
            sky[ys[:, None], (xs % W)[None]] += g[..., None] * np.array([1 - .45 * q, 1 - .25 * q, .72 + .28 * q], np.float32)
        np.save(sf, (np.sqrt(np.clip(sky / 4, 0, 1)) * 255).astype(np.uint8))
    if not df.exists():
        a = _noise(1024, 2048, 5, (24, 4), 6, .62); b = _noise(1024, 2048, 6, (64, 8), 5, .6); d = .6 * a + .4 * b
        d = np.clip((d - d.mean()) / d.std() * .25 + .5, 0, 1); np.save(df, d.astype(np.float32))
    return np.load(sf, mmap_mode="r"), np.load(df)

SKY = DISK = None
def _geodesics(r, rain, hover):
    al = np.linspace(0, PI, NA); sa = np.maximum(np.sin(al), 1e-3); ca = np.cos(al); u0 = 1 / r
    if rain: be = np.sqrt(2 / r); E = 1 - be * ca; v = u0 * (ca - be) / sa          # E = energy at infinity / energy seen
    else: f = np.sqrt(max(1 - 2 / r, 1e-4)); E = np.full(NA, f); v = u0 * ca * f / sa
    b = r * sa / np.where(np.abs(E) < 1e-4, 1e-4, E); u = np.full(NA, u0); cap = max(1.0, 2.5 * u0)
    T = np.empty((NP, NA), np.float32); esc = np.full(NA, np.nan); alive = np.ones(NA, bool); phi = 0.
    acc = lambda q: -q + 3 * q * q
    for k in range(NP):
        T[k] = u; h = DP
        k1u, k1v = v, acc(u); k2u, k2v = v + h / 2 * k1v, acc(u + h / 2 * k1u); k3u, k3v = v + h / 2 * k2v, acc(u + h / 2 * k2u); k4u, k4v = v + h * k3v, acc(u + h * k3u)
        nu = u + h / 6 * (k1u + 2 * k2u + 2 * k3u + k4u); nv = v + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        out = alive & (nu <= 0); esc[out] = phi + h * u[out] / np.maximum(u[out] - nu[out], 1e-9)
        dead = alive & ((nu <= 0) | (nu > cap)); alive &= ~dead
        u = np.where(alive, nu, np.where(dead, np.where(nu <= 0, -.01, cap), u)); v = np.where(alive, nv, 0.); phi += h
    esc[E <= 1e-4] = np.nan
    return T, esc, E, b

def _rot(yaw, pitch, roll):
    y, p, q = np.radians([yaw, pitch, roll]); c, s = np.cos, np.sin
    Y = np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]]); P = np.array([[1, 0, 0], [0, c(p), -s(p)], [0, s(p), c(p)]]); Q = np.array([[c(q), -s(q), 0], [s(q), c(q), 0], [0, 0, 1]])
    return Y @ P @ Q

def frame(cam, size=(1080, 1920)):
    global SKY, DISK
    if SKY is None: SKY, DISK = textures()
    W, H = size; g = dict(inc=9., yaw=0., pitch=0., roll=0., fov=60., rain=False, t=0., sky=1., disk=1., rin=6., rout=17., lon=0.); g.update(cam); r = float(g["r"])
    i, lo = np.radians(g["inc"]), np.radians(g["lon"]); o = np.array([np.cos(i) * np.cos(lo), np.cos(i) * np.sin(lo), np.sin(i)])   # observer direction; disk = z=0 plane
    fw = -o; rt = np.cross(fw, [0, 0, 1]); rt /= np.linalg.norm(rt); dn = np.cross(fw, rt); B = np.stack([rt, dn, fw], 1) @ _rot(g["yaw"], g["pitch"], g["roll"])
    f = H / 2 / np.tan(np.radians(g["fov"]) / 2); X, Y = np.meshgrid((np.arange(W) - W / 2 + .5) / f, (np.arange(H) - H / 2 + .5) / f)
    if g.get("wide") or g["fov"] > 100:   # stereographic for very wide views: no stretched corners
        R2 = np.hypot(X, Y); s = np.radians(g["fov"]) / 2; k = 2 * np.arctan(R2 * np.tan(s / 2) / np.tan(s)); d = np.stack([np.sin(k) * X / np.maximum(R2, 1e-6), np.sin(k) * Y / np.maximum(R2, 1e-6), np.cos(k)], -1)
    else: d = np.stack([X, Y, np.ones_like(X)], -1); d /= np.linalg.norm(d, axis=-1, keepdims=True)
    d = (d @ B.T).astype(np.float32); co = d @ o.astype(np.float32); tv = d - co[..., None] * o.astype(np.float32); tv /= np.maximum(np.linalg.norm(tv, axis=-1, keepdims=True), 1e-5)
    al = np.arccos(np.clip(-co, -1, 1)); T, esc, E, b = _geodesics(r, g["rain"], r); ai = (al / PI * (NA - 1)).astype(np.float32)
    lk = lambda a: cv2.remap(np.asarray(a, np.float32)[None], ai, np.zeros_like(ai), cv2.INTER_LINEAR)
    ok = lk(np.isfinite(esc).astype(np.float32)); near = np.nan_to_num(esc, nan=0.)   # extend escape angle one sample into the shadow so the edge interpolates cleanly
    idx = np.where(np.isfinite(esc))[0]
    if len(idx): near = np.interp(np.arange(NA), idx, esc[idx])
    pe = lk(near); Ep = lk(np.maximum(E, 1e-3)); gs = 1 / Ep                           # gs = blueshift of starlight
    sd = np.cos(pe)[..., None] * o.astype(np.float32) + np.sin(pe)[..., None] * tv
    sx = (np.arctan2(sd[..., 1], sd[..., 0]) / (2 * PI) % 1) * SKY.shape[1]; sy = (.5 - np.arcsin(np.clip(sd[..., 2], -1, 1)) / PI) * SKY.shape[0]
    sky = cv2.remap(SKY, sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32) / 255
    sky = sky * sky * 4 * (np.clip(ok * 2 - 1, 0, 1) * np.clip(gs, .12, 2.2) ** 2 * g["sky"])[..., None]
    sh = np.clip(gs, .3, 1.6)[..., None]; sky *= np.concatenate([sh ** 1.2, sh ** .4, sh ** -.4], -1)
    img = sky.astype(np.float32)
    if g["disk"] > 0:
        tz, oz = tv[..., 2], o[2]; p0 = np.arctan2(-oz, tz) % PI; layers = []
        nL = (o[0] * tv[..., 1] - o[1] * tv[..., 0])                                  # z-part of the orbit normal (o x t)
        Lz = -lk(b) * nL
        for k in range(3):
            p = (p0 + k * PI).astype(np.float32); u = cv2.remap(T, ai, (p / DP).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * (p < PMAX - .03)
            rr = np.where(u > 1e-3, 1 / np.maximum(u, 1e-3), 1e3); m = (rr > g["rin"]) & (rr < g["rout"]) & (Ep > 2e-2)
            if not m.any(): continue
            hx = np.cos(p) * o[0] + np.sin(p) * tv[..., 0]; hy = np.cos(p) * o[1] + np.sin(p) * tv[..., 1]; az = np.arctan2(hy, hx)
            rr = np.clip(rr, g["rin"], g["rout"]); om = rr ** -1.5; q = (np.log(rr / g["rin"]) / np.log(g["rout"] / g["rin"])); tex = 0
            for ph in (0., .5):                                                        # two cross-faded turbulence phases: shear never winds up
                c = (g["t"] / 90 + ph); cyc = c - np.floor(c); a = az - om * (cyc - .5) * 90 + np.floor(c) * 2.1 + ph * 5
                w = 1 - abs(2 * cyc - 1); tex = tex + w * cv2.remap(DISK, ((a / (2 * PI) % 1) * DISK.shape[1]).astype(np.float32), (q * (DISK.shape[0] - 1)).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
            gf = np.sqrt(np.maximum(1 - 3 / rr, .02)) / np.maximum(1 - om * Lz, .15) * gs; gf = np.clip(gf, .15, g.get("gmax", 2.2))
            edge = np.clip(q / .05, 0, 1) * np.clip((1 - q) / .45, 0, 1) ** 1.3; tex = np.clip(tex * 1.9 - .45, 0, 1.6)
            I = (g["rin"] / rr) ** 2.0 * edge * (.12 + tex ** 1.7) * gf ** 2.6 * 2.1
            Tt = np.clip((g["rin"] / rr) ** .65 * gf * 1.0, 0, 1.7)                    # colour temperature: ember → amber → pale gold
            col = np.stack([.02 + .34 * np.clip(Tt - .45, 0, 2) ** 1.6, .10 + .42 * Tt ** 1.25, np.clip(.75 + .25 * Tt, 0, 1.2)], -1)
            A = np.clip(edge * (.35 + .75 * tex), 0, .96) * m
            layers.append(((I * m)[..., None] * col, A[..., None]))
        for c, a in reversed(layers): img = img * (1 - a) + c.astype(np.float32) * g["disk"]
    return img.astype(np.float32)

def grade(img, seed=0, bloom=.55, grain=.012, vig=.45, exposure=1.0):
    """Linear HDR → display: multi-scale bloom, filmic curve, vignette, fine grain. Returns uint8 BGR."""
    H, W = img.shape[:2]; img = img * exposure; b = np.zeros_like(img); src = np.minimum(img, 6); s = cv2.resize(src, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    for k, w in enumerate((.30, .26, .22, .16)):
        s2 = cv2.GaussianBlur(s, (0, 0), 3.2); b += w * cv2.resize(s2, (W, H), interpolation=cv2.INTER_LINEAR); s = cv2.resize(s2, (s2.shape[1] // 2, s2.shape[0] // 2), interpolation=cv2.INTER_AREA)
    x = img + bloom * b; x = np.clip((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0, 1) ** (1 / 2.0)
    yy, xx = np.mgrid[-1:1:H * 1j, -1:1:W * 1j]; x *= (1 - vig * np.clip((xx ** 2 + yy ** 2) / 2, 0, 1) ** 1.2)[..., None].astype(np.float32)
    n = np.random.default_rng(seed).normal(0, grain, (H, W, 1)).astype(np.float32); return (np.clip(x + n * (.3 + x), 0, 1) * 255).astype(np.uint8)

if __name__ == "__main__":
    import time
    out = ROOT / "output" / "ep033s"; out.mkdir(parents=True, exist_ok=True); tiles = []
    for c in [dict(r=45, fov=62, inc=9, roll=-28), dict(r=26, fov=75, inc=12, roll=-28, t=40), dict(r=9, fov=95, rain=True, inc=10, roll=-20),
              dict(r=3, fov=110, rain=True, inc=10), dict(r=2, fov=130, rain=True, yaw=180, inc=10), dict(r=1.2, fov=130, rain=True, yaw=100, inc=10), dict(r=.4, fov=130, rain=True, yaw=95, inc=10), dict(r=.12, fov=130, rain=True, yaw=90, inc=10, roll=-25)]:
        a = time.time(); tiles.append(grade(frame(c, (540, 960)))); print(c, round(time.time() - a, 2), "s")
    cv2.imwrite(str(out / "proto.jpg"), np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:])]))
