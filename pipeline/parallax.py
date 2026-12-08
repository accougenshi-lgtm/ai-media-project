"""2.5D parallax shots: cut a still painting into depth layers, then move a virtual camera through them
with atmosphere (glow, haze, dust, grain, vignette). CPU only; owner direction 2026-12-08 (docs/QUALITY.md).

  python pipeline/parallax.py <spec.json> <out.mp4> [--size 1920x1080] [--dur 12] [--fps 30]
                              [--zoom 0.07] [--zoom0 0] [--dx -70] [--dy -18] [--ease smooth|linear]

Spec (JSON, coordinates in source-image pixels; layers are listed back to front):
{
  "source": "assets/cache/PIA13994.jpg",              # PD / self-made only; credit it in assets/pd/credits.json
  "layers": [{"name": "big", "depth": 1.0,             # depth 1 = foreground; background is "bg_depth"
              "mask": {"circle": [cx, cy, r]}          # or {"ellipse": [cx, cy, rx, ry, deg]}
             }],                                       #    {"polygon": [[x, y], ...]}  {"file": "mask.png"} (white = layer)
  "bg_depth": 0.12,
  "fill_texture": [x0, y0, x1, y1],                    # optional: region whose fine detail (stars) is tiled into the holes
  "focus": {"landscape": [x, y], "portrait": [x, y]},  # source point the frame centres on
  "camera": {"zoom": 0.07, "zoom0": 0, "dx": -70, "dy": -18, "ease": "smooth"},   # dx/dy = foreground px at the end
  "fx": {"glow": [{"at": [x, y], "r": 260, "color": [255, 170, 110], "amp": 0.10, "pulse": 0.04}],
         "haze": {"color": [255, 120, 70], "far": 0.16, "near": 0.07},
         "dust": 55, "grain": 5, "vignette": 0.55}
}
Layers are cut once and cached in output/parallax_cache/<spec name>/ (rebuilt when the spec or image changes).
"""
import argparse, hashlib, json, os, pathlib, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
from fonts import QSV

OVERSCAN = 1.12

# ---------------------------------------------------------------- layer cutting
def _mask(shape, m, H, W):
    out = np.zeros((H, W), np.uint8)
    if "circle" in m:
        cx, cy, r = m["circle"]; cv2.circle(out, (int(cx), int(cy)), int(r), 255, -1, cv2.LINE_AA)
    elif "ellipse" in m:
        cx, cy, rx, ry, deg = m["ellipse"]
        cv2.ellipse(out, (int(cx), int(cy)), (int(rx), int(ry)), deg, 0, 360, 255, -1, cv2.LINE_AA)
    elif "polygon" in m:
        cv2.fillPoly(out, [np.array(m["polygon"], np.int32)], 255, cv2.LINE_AA)
    elif "file" in m:
        f = cv2.imread(str(ROOT / m["file"]), cv2.IMREAD_GRAYSCALE)
        out = cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR)
    else:
        raise ValueError(f"unknown mask {m}")
    return cv2.GaussianBlur(out, (0, 0), m.get("feather", 1.0))

def cut_layers(spec, spec_path):
    """Write RGBA layer PNGs + clean background plate; cached by spec+image hash."""
    src = ROOT / spec["source"]
    h = hashlib.sha1(json.dumps({k: spec.get(k) for k in ("source", "layers", "fill_texture")}, sort_keys=True).encode()
                     + str(src.stat().st_mtime_ns).encode()).hexdigest()[:12]
    cache = ROOT / "output" / "parallax_cache" / pathlib.Path(spec_path).stem
    if (cache / f"{h}.ok").exists():
        return cache
    cache.mkdir(parents=True, exist_ok=True)
    for old in cache.glob("*"): old.unlink()
    im = cv2.imread(str(src)); H, W = im.shape[:2]
    hole = np.zeros((H, W), np.uint8)
    meta = []
    for L in spec["layers"]:
        a = _mask(im.shape, L["mask"], H, W)
        ys, xs = np.nonzero(a > 2)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        cv2.imwrite(str(cache / f"{L['name']}.png"), np.dstack([im, a])[y0:y1, x0:x1])
        meta.append(dict(name=L["name"], x=int(x0), y=int(y0), depth=L["depth"]))
        hole = np.maximum(hole, cv2.dilate((a > 8).astype(np.uint8) * 255, np.ones((13, 13), np.uint8)))
    # clean plate: inpaint the smooth tones at 1/4 res, then tile real fine detail back in
    q = 4
    small = cv2.medianBlur(cv2.resize(im, (W // q, H // q), interpolation=cv2.INTER_AREA), 5)
    hs = cv2.resize(hole, (W // q, H // q), interpolation=cv2.INTER_NEAREST)
    fill = cv2.resize(cv2.GaussianBlur(cv2.inpaint(small, hs, 9, cv2.INPAINT_TELEA), (0, 0), 6), (W, H),
                      interpolation=cv2.INTER_CUBIC)
    if spec.get("fill_texture"):
        x0, y0, x1, y1 = spec["fill_texture"]
        glow = cv2.resize(cv2.GaussianBlur(small, (0, 0), 3), (W, H), interpolation=cv2.INTER_CUBIC)
        resid = cv2.subtract(im, glow)[y0:y1, x0:x1]
        ph, pw = resid.shape[:2]
        tiled = np.roll(np.tile(resid, (H // ph + 1, W // pw + 1, 1))[:H, :W], (137, 291), axis=(0, 1))
        fill = cv2.add(fill, tiled)
    m = cv2.GaussianBlur(hole, (0, 0), 3).astype(np.float32)[..., None] / 255
    cv2.imwrite(str(cache / "bg.png"), (im * (1 - m) + fill * m).astype(np.uint8))
    (cache / "layers.json").write_text(json.dumps(meta), encoding="utf-8")
    (cache / f"{h}.ok").write_text("")
    return cache

# ---------------------------------------------------------------- per-worker renderer
class Shot:
    def __init__(self, spec, cache, W, H, fps, dur, cam, seed=7):
        self.W, self.H, self.fps, self.N = W, H, fps, max(2, int(round(dur * fps)))
        self.cam = cam; fx = spec.get("fx", {}); self.fx = fx
        bg = cv2.imread(str(cache / "bg.png"))
        sh, sw = bg.shape[:2]
        self.base = max(W / sw, H / sh) * OVERSCAN
        foc = spec.get("focus", {}).get("portrait" if H > W else "landscape", [sw / 2, sh / 2])
        self.F = np.array(foc, np.float32)
        self.layers = [(bg, 0, 0, spec.get("bg_depth", 0.12), None)]
        for L in json.loads((cache / "layers.json").read_text(encoding="utf-8")):
            rgba = cv2.imread(str(cache / f"{L['name']}.png"), cv2.IMREAD_UNCHANGED)
            self.layers.append((rgba[..., :3], L["x"], L["y"], L["depth"], rgba[..., 3]))
        rng = np.random.default_rng(seed)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        v = fx.get("vignette", 0.55)
        self.vign = (1 - v * np.clip(((xx - W/2) / (W * .62)) ** 2 + ((yy - H/2) / (H * .70)) ** 2, 0, 1) ** 1.4)[..., None]
        g = fx.get("grain", 5)
        self.grain = [rng.normal(0, g, (H, W, 1)).astype(np.float32) for _ in range(10)] if g else None
        hz = fx.get("haze")
        if hz:
            self.hcol = np.array(hz["color"][::-1], np.float32)        # BGR
            self.haze = self._noise(W + 800, H, ((8, 1), (16, .5), (32, .25)), 3) ** 2.2
            self.haze2 = self._noise(W + 800, H, ((5, 1), (11, .6)), 9) ** 1.6
        self.glows = []
        for gl in fx.get("glow", []):
            R = int(gl.get("r", 260) * 2.7 * self.base)
            k = np.mgrid[-R:R, -R:R].astype(np.float32)
            spr = np.exp(-(k[0] ** 2 + k[1] ** 2) / (gl.get("r", 260) * self.base) ** 2)[..., None]
            self.glows.append((gl, R, spr * np.array(gl.get("color", [255, 170, 110])[::-1], np.float32)))
        self.motes = []
        scale = (W * H) / (1920 * 1080)
        for _ in range(int(fx.get("dust", 55) * scale)):
            near = rng.random() < 0.25
            rad = rng.uniform(6, 16) if near else rng.uniform(1.2, 3.5)
            s = int(rad * 2 + rad * 6 + 4) | 1
            spr = np.zeros((s, s), np.float32); cv2.circle(spr, (s // 2, s // 2), int(round(rad)), 1.0, -1, cv2.LINE_AA)
            spr = cv2.GaussianBlur(spr, (0, 0), rad * (0.9 if near else 0.4))[..., None] * np.array([0.7, 0.85, 1.0], np.float32)
            self.motes.append(dict(spr=spr, x=rng.uniform(-100, W + 100), y=rng.uniform(0, H),
                                   vx=rng.uniform(4, 14), vy=rng.uniform(-10, -2),
                                   depth=rng.uniform(1.6, 2.6) if near else rng.uniform(1.1, 1.5),
                                   a=rng.uniform(.06, .16) if near else rng.uniform(.25, .6),
                                   ph=rng.uniform(0, 6.28), sp=rng.uniform(.4, 1.2)))

    @staticmethod
    def _noise(w, h, octaves, seed):
        r = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32)
        for cells, amp in octaves:
            n = r.random((max(2, cells * h // w + 2), cells + 2)).astype(np.float32)
            acc += amp * cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)
        acc -= acc.min(); return (acc / acc.max())[..., None]

    def _slice(self, f, off):
        off %= f.shape[1]; W = self.W
        return f[:, off:off + W] if off + W <= f.shape[1] else np.concatenate([f[:, off:], f[:, :off + W - f.shape[1]]], 1)

    def camera(self, i):
        t = i / (self.N - 1)
        e = t * t * (3 - 2 * t) if self.cam.get("ease", "smooth") == "smooth" else t
        z0, z1 = self.cam.get("zoom0", 0.0), self.cam.get("zoom", 0.07)
        return z0 + (z1 - z0) * e, self.cam.get("dx", -70) * e, self.cam.get("dy", -18) * e

    def to_screen(self, p, depth, zr, dx, dy):
        z = self.base * (1 + zr * depth)
        return z * (p[0] - self.F[0]) + self.W / 2 + dx * depth, z * (p[1] - self.F[1]) + self.H / 2 + dy * depth, z

    def frame(self, i):
        W, H = self.W, self.H; sec = i / self.fps
        zr, dx, dy = self.camera(i)
        out = None
        for k, (rgb, lx, ly, depth, alpha) in enumerate(self.layers):
            X, Y, z = self.to_screen((lx, ly), depth, zr, dx, dy)
            if alpha is None:                                   # background fills the frame
                M = np.float32([[z, 0, X], [0, z, Y]])
                out = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
                self._after_bg(out, sec, zr, dx, dy, depth)
                continue
            h, w = alpha.shape
            bx0, by0 = max(int(X) - 2, 0), max(int(Y) - 2, 0)
            bx1, by1 = min(int(X + w * z) + 3, W), min(int(Y + h * z) + 3, H)
            if bx0 >= bx1 or by0 >= by1: continue
            M = np.float32([[z, 0, X - bx0], [0, z, Y - by0]])
            size = (bx1 - bx0, by1 - by0)
            c = cv2.warpAffine(rgb, M, size, flags=cv2.INTER_CUBIC).astype(np.float32)
            a = cv2.warpAffine(alpha, M, size, flags=cv2.INTER_LINEAR).astype(np.float32)[..., None] / 255
            roi = out[by0:by1, bx0:bx1]; roi += (c - roi) * a
        if self.fx.get("haze"):
            off = int(400 + sec * 35 - dx * 1.3)
            h = self._slice(self.haze2, off) * self.fx["haze"].get("near", 0.07)
            out += (self.hcol * 0.7 - out) * h
        for m in self.motes:
            x = (m["x"] + m["vx"] * sec + dx * m["depth"]) % (W + 200) - 100
            y = (m["y"] + m["vy"] * sec + dy * m["depth"]) % H
            s = m["spr"]; sh, sw = s.shape[:2]; x0, y0 = int(x - sw / 2), int(y - sh / 2)
            xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + sw, W), min(y0 + sh, H)
            if xa >= xb or ya >= yb: continue
            al = m["a"] * (0.6 + 0.4 * np.sin(sec * m["sp"] + m["ph"])) * 255
            out[ya:yb, xa:xb] += s[ya - y0:yb - y0, xa - x0:xb - x0] * al
        out *= self.vign
        if self.grain: out += self.grain[i % len(self.grain)]
        return np.clip(out, 0, 255).astype(np.uint8)

    def _after_bg(self, out, sec, zr, dx, dy, depth):
        W, H = self.W, self.H
        for gl, R, spr in self.glows:
            sx, sy, _ = self.to_screen(gl["at"], depth, zr, dx, dy)
            pulse = gl.get("amp", 0.10) + gl.get("pulse", 0.04) * np.sin(sec * 1.3) + 0.015 * np.sin(sec * 4.7)
            gx, gy = int(sx) - R, int(sy) - R
            xa, ya, xb, yb = max(gx, 0), max(gy, 0), min(gx + 2 * R, W), min(gy + 2 * R, H)
            if xa < xb and ya < yb:
                out[ya:yb, xa:xb] += spr[ya - gy:yb - gy, xa - gx:xb - gx] * pulse
        if self.fx.get("haze"):
            off = int(400 - sec * 22 - dx * 0.25)
            h = self._slice(self.haze, off) * self.fx["haze"].get("far", 0.16)
            out += (self.hcol - out) * h

def _chunk(args):
    spec, cache, W, H, fps, dur, cam, a, b, path = args
    cv2.setNumThreads(1)
    s = Shot(spec, cache, W, H, fps, dur, cam)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                          "-r", str(fps), "-i", "-", *QSV, "-r", str(fps), str(path)], stdin=subprocess.PIPE)
    for i in range(a, b):
        p.stdin.write(s.frame(i).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError(f"ffmpeg failed on chunk {path}")
    return path

def render(spec_path, out, size=(1920, 1080), dur=12.0, fps=30, camera=None, workers=None):
    spec_path = pathlib.Path(spec_path)
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    cache = cut_layers(spec, spec_path)
    cam = {**spec.get("camera", {}), **(camera or {})}
    W, H = size; N = max(2, int(round(dur * fps)))
    workers = workers or max(1, min((os.cpu_count() or 4) // 2, N // 45))
    out = pathlib.Path(out); out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".parts"); tmp.mkdir(exist_ok=True)
    edges = np.linspace(0, N, workers + 1).astype(int)
    jobs = [(spec, cache, W, H, fps, dur, cam, int(edges[k]), int(edges[k + 1]), tmp / f"c{k:02}.mp4")
            for k in range(workers) if edges[k + 1] > edges[k]]
    if len(jobs) == 1:
        parts = [_chunk(jobs[0])]
    else:
        with ProcessPoolExecutor(len(jobs)) as ex: parts = list(ex.map(_chunk, jobs))
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in parts), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", "-movflags", "+faststart", str(out)], check=True)
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir()
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--size", default="1920x1080"); ap.add_argument("--dur", type=float, default=12.0)
    ap.add_argument("--fps", type=int, default=30); ap.add_argument("--workers", type=int)
    for k in ("zoom", "zoom0", "dx", "dy"): ap.add_argument(f"--{k}", type=float)
    ap.add_argument("--ease", choices=["smooth", "linear"])
    a = ap.parse_args()
    cam = {k: getattr(a, k) for k in ("zoom", "zoom0", "dx", "dy", "ease") if getattr(a, k) is not None}
    W, H = map(int, a.size.lower().split("x"))
    print(render(a.spec, a.out, (W, H), a.dur, a.fps, cam, a.workers))
