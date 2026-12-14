"""EP039s showpiece Short: Earth is a cube and you walk inland from the beach until you are in space.
  python episodes/ep039s_cube_earth.py stills [t...] | render [a b]
Physics: pipeline/cube_earth.py (exact gravity of a uniform cube, same mass and volume as Earth). Visuals: pipeline/cube_scene.py
(our own GPU renderer). The last shot crossfades to a real NASA photo of Earth (DSCOVR/EPIC, public domain)."""
import sys, pathlib, subprocess, numpy as np, cv2
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "pipeline"))
from fonts import QSV
from cube_scene import CubeScene, frame_basis, A, SC
W, H, FPS = 1080, 1920, 60; RW, RH = 540, 960
WK = ROOT / "output" / "ep039s"; OUT = ROOT / "output" / "ep039s_cube_earth.mp4"
# narration starts (s) and lengths from output/ep039s/words.json
LT = [0.35, 3.75, 7.95, 11.95, 14.30, 18.75, 22.80, 26.00, 29.30]
DROP, DUR = 22.45, 35.2
SHORE = 1282.03                                   # camera x on the beach (waterline at 1,282.0 km)
SUN = np.array([-.35, .55, .45]); SUN /= np.linalg.norm(SUN)
CC = np.array([0., -A, 0.])
nrm = lambda v: np.asarray(v, float) / np.linalg.norm(v)
lerp = lambda a, b, u: a + (b - a) * u
def ss(t, a, b): u = np.clip((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def s5(t, a, b): u = np.clip((t - a) / (b - a), 0, 1); return u * u * u * (u * (u * 6 - 15) + 10)
def wob(t, f, p=0.): return np.sin(t * f * 6.283 + p) * .6 + np.sin(t * f * 2.37 * 6.283 + p * 1.7 + 1) * .3 + np.sin(t * f * 5.1 * 6.283 + p * .6 + 2) * .12
def Gd(d): return .13267 * d + 5.338e-5 * d * d   # exact height above sea level (km) at d km inland, fit to cube_earth.py
def look(cam, f, up):
    f = nrm(f); R = nrm(np.cross(up, f)); return np.stack([R, np.cross(f, R), f])
def up_at(cam): return nrm(np.asarray(cam) - np.array([0, -SC, 0]))

# orbit: where the dive starts and the pull-up ends
DIR0 = nrm([.55, .62, .56])
def orbit_cam(t):
    a = np.radians(-4 * t); c, s = np.cos(a), np.sin(a); d = np.array([DIR0[0] * c - DIR0[2] * s, DIR0[1], DIR0[0] * s + DIR0[2] * c]); return CC + d * lerp(30500, 29000, ss(t, 0, 1.8))
BEACH = np.array([SHORE, .0017, 0.])
O1 = orbit_cam(1.75); HD = O1 - BEACH; YAW_DIVE = np.degrees(np.arctan2(-HD[2], -HD[0])) % 360
# hyperlapse cuts inland: (start time, km inland, yaw, pitch)
BEAT = .5925                                     # music grid, anchored on the hit at DROP
CUTS = [(DROP - k * BEAT, d, yaw, pitch) for k, d, yaw, pitch in [(14, 8, 6, -2), (13, 18, -14, 0), (12, 30, 12, 1), (11, 43, -6, 2), (10, 55, 16, 3), (9, 65, 2, 4),
        (6, 120, -10, 6), (5, 200, 14, 9), (4, 280, -4, 14), (3, 360, 8, 22)]]
WATER = 1281.98                                   # waterline, km from the face centre
def cut_at(t):
    k = max(i for i, c in enumerate(CUTS) if c[0] <= t); return k, CUTS[k]

def state(t):
    P = dict(time=t, tanf=.75, sunD=SUN, sunC=(1.6, 1.5, 1.4), haze=1., starsI=1., wave=1., morph=0., ball=(0, 0, 0, 0), ballRot=0.)
    X = dict(exp=1.0, blur=0, gauge=None, gA=0., photo=0., flash=0.)
    if t < 1.75:                                                   # the cube from space
        cam = orbit_cam(t); P.update(cam=cam, view=look(cam, CC - cam, [0, 1, 0]), tanf=.5, haze=0.)
    elif t < 3.35:                                                 # dive to the beach
        u = s5(t, 1.75, 3.35); s = 10 ** (-7.8 * u); cam = BEACH + (orbit_cam(t) - BEACH) * s
        tgt = np.array([SHORE - .05, 0, 0]); fd = nrm(tgt - cam); fb = frame_basis(cam, YAW_DIVE, -4)[2]; w = ss(np.log10(s), -4.2, -7.6)
        up = nrm(lerp(np.array([0, 1., 0]), up_at(cam), ss(np.log10(s), -1.5, -4)))
        P.update(cam=cam, view=look(cam, lerp(fd, fb, w), up), tanf=lerp(.5, .75, ss(np.log10(s), -2, -6)), haze=ss(np.log10(s), -.6, -2.2)); X["blur"] = 1
    else:
        cam = BEACH.copy(); bob = 0.
        if t < 7.85:                                               # on the beach: the sea, then along the shore
            yaw = YAW_DIVE + 8 * ss(t, 3.35, 3.8) + (262 - YAW_DIVE - 8) * s5(t, 4.6, 7.4); pitch = -4 + 2 * ss(t, 3.35, 4.2)
            cam[0] += .0004 * ss(t, 3.35, 7.8)
        elif t < 11.9:                                             # whip inland, walk: flat ground that looks like a hill
            yaw = 262 + 98 * s5(t, 7.85, 8.3) + 4 * ss(t, 8.3, 11.9); pitch = lerp(-2, -1, ss(t, 8.3, 11))
            walk = max(0, t - 8.2) * .0014; cam[0] += .0004 + walk; bob = .00004 * abs(np.sin((t - 8.2) * 5.7)) * ss(t, 8.2, 8.6)
            X["blur"] = 1 if 7.8 < t < 8.4 else 0
        elif t < CUTS[0][0]:                                       # the ball rolls back toward the sea
            walk = 3.7 * .0014; cam[0] += .0004 + walk; tb = t - 11.55
            dx = (2.0 * tb + .4 * tb * tb) * .001; bx = cam[0] + .005 - dx; bz = .0011; br = .00033   # rolling ball: a = 0.8 m/s^2 down the slope
            P.update(ball=(bx - cam[0], br - cam[1], bz - cam[2], br), ballRot=float(dx / br))
            ang = np.degrees(np.arctan2(bz, bx - cam[0])); yaw = lerp(4, min(ang, 160), ss(t, 11.9, 12.6))
            pitch = lerp(-1, -9, ss(t, 12.2, 13.9))
        elif t < DROP:                                             # hyperlapse cuts inland
            k, (t0, d, yaw, pitch) = cut_at(t); cam[0] = SHORE + d + (t - t0) * .004; yaw += 3 * (t - t0); pitch += 1.2 * (t - t0)
            if k == len(CUTS) - 1: pitch += 30 * ss(t, DROP - 2 * BEAT, DROP - .1)
            dp = CUTS[k - 1][1] if k else 0; X["gauge"] = Gd(lerp(dp, d, ss(t, t0, t0 + .32)))
        elif t < 25.85:                                            # 606 km inland: 100 km up. look back at the air over the sea
            cam[0] = SHORE + 606 + (t - DROP) * .003; yaw = 180 + 6 * (t - DROP); pitch = -7 + .8 * (t - DROP); X["gauge"] = Gd(606)
        elif t < 27.3:                                             # turn inland: the edge is 3,000 km away
            cam[0] = SHORE + 606.01; yaw = 200 + 160 * s5(t, 25.85, 26.3); pitch = lerp(-5, -3, ss(t, 26.3, 27.3)); X["gauge"] = Gd(606); X["blur"] = 1 if t < 26.35 else 0
        if t < 27.3:
            if X["gauge"] is None: X["gauge"] = Gd(cam[0] - WATER)
            cam[1] += bob; P.update(cam=cam, view=frame_basis(cam, yaw, pitch))
        else:                                                      # pull up to orbit, then the cube slumps into a ball
            c0 = BEACH.copy(); c0[0] = SHORE + 606.01; f0 = frame_basis(c0, 0, -3)[2]
            if t < 29.25:   # hard cut to orbit at 29.25
                u = s5(t, 27.3, 30.3); s = 10 ** (-7.6 * (1 - u)); o = orbit_cam(t - 27.3 + 1.75); cam = c0 + (o - c0) * s
                E = np.array([A, 0., 0.]); T = lerp(E, CC, ss(np.log10(s), -1.6, -.2)); fd = nrm(T - cam); w = ss(np.log10(s), -6.8, -5.2)   # look at the edge ahead, then at the whole cube
                up = nrm(lerp(up_at(c0), np.array([0, 1., 0]), ss(np.log10(s), -4, -1.5)))
                P.update(cam=cam, view=look(cam, lerp(f0, fd, w), up), tanf=lerp(.75, .5, ss(np.log10(s), -6, -2)), haze=1 - ss(np.log10(s), -2.2, -.6)); X["blur"] = 1
                X["gauge"] = Gd(606) if t < 27.9 else None; X["gA"] = 1 - ss(t, 27.3, 27.9)
            else:
                cam = orbit_cam(t - 27.3 + 1.75); P.update(cam=cam, view=look(cam, CC - cam, [0, 1, 0]), tanf=.5, haze=0., morph=float(s5(t, 31.3, 33.4)))
                X["photo"] = ss(t, 33.2, 34.0)
    if X["gauge"] is not None and X["gA"] == 0: X["gA"] = ss(t, 3.4, 3.9)
    if DROP <= t < DROP + .35: X["flash"] = 1 - ss(t, DROP, DROP + .35)
    return P, X

def aces(x): return np.clip(x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14), 0, 1)
SCN = None; PH = None
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); U, VV = (xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)
NOI = np.random.default_rng(9).normal(0, 1, (H // 2, W // 2)).astype(np.float32)
def photo(t):
    """real DSCOVR/EPIC Earth, scaled to the slumped cube's size on screen"""
    global PH
    if PH is None:
        im = cv2.imread(str(ROOT / "assets/cache/GSFC_20171208_Archive_e000678.jpg")).astype(np.float32) / 255; m = im.max(-1) > .08; ys, xs = np.nonzero(m)
        r = (xs.max() - xs.min() + ys.max() - ys.min()) / 4; cx, cy = (xs.max() + xs.min()) / 2, (ys.max() + ys.min()) / 2; PH = (im, r, cx, cy)
    im, r, cx, cy = PH; D = np.linalg.norm(orbit_cam(t - 27.3 + 1.75) - CC); want = (H / 2) * np.tan(np.arcsin(6371 / D)) / .5 * 1.05 * (1 + .03 * ss(t, 33.2, DUR))
    k = want / r; M = np.float32([[k, 0, W / 2 - k * cx], [0, k, H / 2 - k * cy]]); return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC)

def frame(i):
    global SCN
    if SCN is None: SCN = CubeScene(RW, RH)
    t = i / FPS
    if DROP - .12 <= t < DROP or t >= DUR - .02: return np.zeros((H, W, 3), np.uint8)
    P, X = state(t); x = SCN.render(P)
    if X["blur"]:   # second shutter sample on fast moves
        P2, _ = state(t + .5 / FPS); x = (x + SCN.render(P2)) / 2
    x = cv2.resize(np.maximum(x, 0), (W, H), interpolation=cv2.INTER_CUBIC); x = np.maximum(x, 0)
    s = cv2.resize(x, (W // 8, H // 8), interpolation=cv2.INTER_AREA); hi = np.maximum(s - 1.0, 0); bl = cv2.GaussianBlur(hi, (0, 0), 3) * .5 + cv2.GaussianBlur(hi, (0, 0), 12) * .4; x = x + cv2.resize(bl, (W, H)) * .5
    y = aces(x * X["exp"]) ** (1 / 2.2)
    if X["photo"] > 0: y = y * (1 - X["photo"]) + photo(t)[..., ::-1] * X["photo"]
    sh = cv2.GaussianBlur(y, (0, 0), 1.2); y = np.clip(y + (y - sh) * .45, 0, 1)
    y = y * (1 - .20 * np.clip(U * U * .6 + VV * VV * .7, 0, 1.4))[..., None]
    g = np.roll(NOI, (i * 37 % 331, i * 91 % 277), (0, 1)); y = y + cv2.resize(g, (W, H))[..., None] * .010
    if X["flash"] > 0: y = y + X["flash"] * .6
    return (np.clip(y, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)

if __name__ == "__main__":
    WK.mkdir(parents=True, exist_ok=True); cmd = sys.argv[1]
    if cmd == "stills":
        ts = [float(v) for v in sys.argv[2:]] or [.5, 2.2, 2.7, 3.1, 3.6, 5.5, 7.6, 8.1, 10, 12.4, 13.4, 14.5, 15.1, 15.8, 16.4, 17.0, 17.8, 18.9, 19.6, 20.4, 21.3, 22.2, 22.6, 24.5, 26.6, 27.8, 28.5, 29.2, 30.8, 32.4, 33.6, 34.6]
        fs = []
        for v in ts:
            f = frame(int(round(v * FPS)))
            if len(ts) <= 3: cv2.imwrite(str(WK / f"s{v}.jpg"), f)
            f = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(f, f"{v:.2f}", (6, 20), 0, .55, (0, 255, 0), 2); fs.append(f)
        n = min(8, len(fs))
        while len(fs) % n: fs.append(fs[0] * 0)
        cv2.imwrite(str(WK / "stills.jpg"), np.vstack([np.hstack(fs[j:j + n]) for j in range(0, len(fs), n)]))
    if cmd == "render":   # resumable 60-frame chunks
        n = int(round(DUR * FPS)); ks = list(range((n + 59) // 60)); only = range(int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else None
        for k in ks:
            f = WK / f"v{k:02}.mp4"
            if (only is not None and k not in only) or (only is None and f.exists()): continue
            tmp = WK / f"tmp{k}.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *QSV, str(tmp)], stdin=subprocess.PIPE)
            for i in range(k * 60, min(n, k * 60 + 60)): p.stdin.write(frame(i).tobytes())
            p.stdin.close(); p.wait(); tmp.replace(f); print("chunk", k, "of", len(ks), flush=True)
        if all((WK / f"v{k:02}.mp4").exists() for k in ks):
            (WK / "v.txt").write_text("".join(f"file '{(WK / f'v{k:02}.mp4').as_posix()}'\n" for k in ks), encoding="utf-8"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(WK / "v.txt"), "-c", "copy", str(WK / "video.mp4")], check=True); print("video done")
