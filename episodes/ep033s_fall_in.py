"""EP033s showpiece Short: falling into a black hole, cut to CC0 music ("Evil Approach" by nene, OpenGameArt).
  python episodes/ep033s_fall_in.py stills | render | audio | final      (run vo step first: scratch vo lines live in output/ep033s/c*.wav)
All visuals: pipeline/blackhole.py (ray-traced, ours) + NASA photo S84-27017 (public domain)."""
import sys, pathlib, subprocess, numpy as np, cv2
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "pipeline"))
import blackhole as bh
from fonts import QSV, ffpath, FONT_DIR
W, H, FPS, DUR = 1080, 1920, 60, 22.7
WK = ROOT / "output" / "ep033s"; OUT = ROOT / "output" / "ep033s_fall_in.mp4"
SRC = ROOT / "assets" / "cache" / "s84-27017.jpg"
DROP, CUT = 14.0, 22.2
lerp = lambda a, b, u: a + (b - a) * u
def ss(t, a, b): u = np.clip((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def r_inside(t):   # true free fall from the horizon (r=2M) to r~0: r^1.5 falls linearly with your own clock
    u = np.clip((t - DROP) / (CUT - DROP), 0, 1); return 2 * max(1 - u, 2e-3) ** (2 / 3)
def clock(t):      # your own time left for M87* (6.5e9 Suns): 4/3 GM/c^3 = 42,688 s at the horizon, for a fall from far away
    return 42688 * max(0, 1 - (t - DROP) / (CUT - DROP))

def cam(t):
    sw = lambda f, a, p=0: a * np.sin(2 * np.pi * f * t + p)
    if t < 3.0:
        u = ss(t, -1.5, 3.4); return dict(r=lerp(46, 21, u), fov=64, inc=lerp(6, 13, u), roll=lerp(-36, -22, u), pitch=3 + sw(.2, .4), lon=lerp(0, .0, u), t=t * 9, sky=1.5), 1.0
    if t < 9.0:
        k = t >= 6.2; u = (t - 3) / 6
        return dict(r=26 - 1.5 * u, fov=(44 if k else 66) - 2 * u, inc=5 + 1.5 * u, roll=20 - 5 * u, pitch=2, yaw=sw(.13, .4), t=30 + t * 7, sky=1.4), .95
    if t < DROP:
        s = np.clip((t - 9) / (DROP - .12 - 9), 0, 1); r = (lerp(16 ** 1.5, 2.02 ** 1.5, s ** .85)) ** (2 / 3); q = s ** 4
        return dict(r=r, rain=True, wide=True, fov=lerp(88, 108, s ** 3), inc=10, roll=-18 + 30 * s + sw(9, .5 * q), yaw=sw(11, .6 * q), pitch=sw(13, .6 * q), t=90 + 60 * s ** 2, sky=1.2, gmax=1.45), lerp(.80, .36, ss(s, 0, .75))
    r = r_inside(t); tip = 90 * ss(t, 14.7, 17.0) - 8 * ss(t, 17.4, 21.8)
    ex = lerp(.5, 1.35, ss(t, 14.6, 16.4)) + .4 * ss(t, 20.3, 22.2) 
    return dict(r=r, rain=True, wide=True, fov=lerp(150, 118, ss(t, 14, 16.5)), inc=10, pitch=tip, roll=12 * (1 - ss(t, 14.3, 16.5)) + sw(.11, 3) - 7 * ss(t, 18, 22), yaw=8 * (t - DROP) / 8 + sw(.09, 2), t=150 + (t - DROP) * 5, sky=1.2 + 2.6 * ss(t, 15, 17), gmax=1.5, rout=22), ex

AST = None
def astronaut():
    """Cut the real MMU astronaut out of S84-27017: not black, not blue Earth, outline filled. Premultiplied BGRA float."""
    im = cv2.imread(str(SRC)); s = 1400 / im.shape[0]; im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); h, w = im.shape[:2]
    m = np.full((h, w), cv2.GC_BGD, np.uint8); f = im.astype(int); blue = f[..., 0] > f[..., 2] + 22
    x0, x1, y0, y1 = [int(v * 1400 / 1920) for v in (560, 1460, 95, 1115)]
    br = f.max(-1) > 34; m[y0:y1, x0:x1] = np.where(br[y0:y1, x0:x1] & ~blue[y0:y1, x0:x1], cv2.GC_PR_FGD, cv2.GC_PR_BGD)
    yl = int(1035 * 1400 / 1920); m[yl:, :][blue[yl:, :]] = cv2.GC_BGD; m[yl:, int(800 * 1400 / 1920):] = cv2.GC_BGD; m[yl:, :int(660 * 1400 / 1920)] = cv2.GC_BGD
    cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    b = ((m == 1) | (m == 3)).astype(np.uint8); b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea); a = np.zeros((h, w), np.uint8); cv2.drawContours(a, [c], -1, 255, -1); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 1.1).astype(np.float32) / 255
    x, y, ww, hh = cv2.boundingRect(c); p = 12; sl = np.s_[y - p:y + hh + p, x - p:x + ww + p]
    lin = (im.astype(np.float32) / 255) ** 2.0; return np.dstack([lin * a[..., None], a])[sl]

def put(img, cx, cy, hpx, ang, tint, op=1.0, blur=0.):
    global AST
    if AST is None: AST = astronaut()
    sp = AST; k = hpx / sp.shape[0]
    while k < .5: sp = cv2.resize(sp, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); k *= 2
    M = cv2.getRotationMatrix2D((sp.shape[1] / 2, sp.shape[0] / 2), ang, k); M[:, 2] += (cx - sp.shape[1] / 2, cy - sp.shape[0] / 2)
    o = cv2.warpAffine(sp, M, (W, H), flags=cv2.INTER_LINEAR)
    if blur: o = cv2.GaussianBlur(o, (0, 0), blur)
    g = cv2.GaussianBlur(o[..., 3], (0, 0), max(2, hpx * .02)); rim = np.clip(o[..., 3] - np.roll(g, (int(hpx * .012), int(hpx * .012)), (0, 1)), 0, 1)   # warm rim on the disk side
    a = o[..., 3:] * op; return img * (1 - a) + (o[..., :3] * np.array(tint, np.float32) + rim[..., None] * np.array([.10, .42, 1.0], np.float32) * max(tint) * .9) * op

def frame(i):
    t = i / FPS
    if t >= CUT + .10 or DROP - .12 <= t < DROP: return np.zeros((H, W, 3), np.uint8)
    c, ex = cam(t); img = bh.frame(c, (W, H))
    if t < 3.0:    # you, falling away from the camera towards the hole
        u = ss(t, -1.2, 3.6); img = put(img, lerp(640, 560, u), lerp(1420, 1010, u), 760 * (1 - u) ** 1.3 + 90, 14 - 30 * u, (.30, .27, .27))
    elif t < 9.0:  # what friends see: slower, redder, dimmer, frozen at the edge
        u = 1 - np.exp(-(t - 3) * 1.5); rd = ss(t, 4.2, 6.2); dim = 1 - .80 * ss(t, 6.4, 8.8); tint = [lerp(.36, .015, rd) * dim, lerp(.33, .07, rd) * dim, lerp(.33, .9, rd) * dim]
        z = 1.55 if t >= 6.2 else 1.0; img = put(img, 540 + lerp(150, 12, u) * z, 960 + lerp(330, 34, u) * z, lerp(520, 150, u) * z, 18 - 46 * u, tint, op=.25 + .75 * dim)
    elif t > 15.6:  # inside: a tiny figure still falling towards the edge of everything
        u = np.clip((t - 15.6) / (CUT - 15.6), 0, 1); k = .55 * ss(t, 15.6, 16.4); img = put(img, lerp(330, 560, u), lerp(470, 1075, u ** 1.3), lerp(210, 26, u), 20 + 120 * u, (.30 * k, .24 * k, .22 * k), op=min(1, k * 2))
    x = bh.grade(img, seed=i, exposure=ex, bloom=.6 if t < 9 else .5)
    f = x.astype(np.float32)
    zb = max(ss(t, 12.2, 13.9) * .05 if t < DROP else 0, .12 * (1 - ss(t, DROP, DROP + .55)) if t >= DROP else 0)   # radial zoom blur: the dive and the crossing
    if zb > .004:
        acc = np.zeros_like(f)
        for k in range(10):
            z = 1 + zb * k / 9; acc += cv2.warpAffine(f, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]]), (W, H), borderMode=cv2.BORDER_REFLECT)
        f = acc / 10
    fl = (1 - ss(t, DROP, DROP + .45)) * .85 if DROP <= t < DROP + .5 else 0
    fl += .30 * max(0, 1 - abs(t - 6.2) / .12) if 6.2 <= t else 0
    if t > 21.75: fl += ss(t, 21.75, CUT) ** 2 * .9
    if t > CUT: fl *= 1 - (t - CUT) / .10; f *= 1 - (t - CUT) / .10
    if fl > 0: f = f * (1 + 1.1 * fl) + cv2.resize(cv2.GaussianBlur(cv2.resize(f, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 10), (W, H)) * .9 * fl
    return np.clip(f, 0, 255).astype(np.uint8)

def chunk(a):
    k, s, e = a; cv2.setNumThreads(1); p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *QSV, str(WK / f"v{k:02}.mp4")], stdin=subprocess.PIPE)
    for i in range(s, e): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); return k

if __name__ == "__main__":
    WK.mkdir(parents=True, exist_ok=True); cmd = sys.argv[1]
    if cmd == "stills":
        ts = [float(x) for x in sys.argv[2:]] or [0, 1.5, 2.9, 3.2, 5, 6.3, 8.6, 9.1, 11.5, 13, 13.8, 14.1, 14.6, 15.5, 16.8, 18.5, 19.8, 21, 21.7, 22.1]
        from concurrent.futures import ThreadPoolExecutor
        fs = [cv2.resize(frame(int(round(x * FPS))), (360, 640), interpolation=cv2.INTER_AREA) for x in ts]
        for f, x in zip(fs, ts): cv2.putText(f, f"{x:.1f}", (8, 24), 0, .7, (0, 255, 0), 2)
        while len(fs) % 5: fs.append(fs[0] * 0)
        cv2.imwrite(str(WK / "stills.jpg"), np.vstack([np.hstack(fs[j:j + 5]) for j in range(0, len(fs), 5)]))
    if cmd == "render":
        from concurrent.futures import ProcessPoolExecutor
        n = int(round(DUR * FPS)); step = 60; jobs = [(k, s, min(n, s + step)) for k, s in enumerate(range(0, n, step))]
        with ProcessPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 8) as ex:
            for k in ex.map(chunk, jobs): print("chunk", k, "of", len(jobs), flush=True)
        (WK / "v.txt").write_text("".join(f"file '{(WK / f'v{k:02}.mp4').as_posix()}'\n" for k, _, _ in jobs), encoding="utf-8")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(WK / "v.txt"), "-c", "copy", str(WK / "video.mp4")], check=True)
