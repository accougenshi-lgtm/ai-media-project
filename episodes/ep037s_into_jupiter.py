"""EP037s showpiece Short: first-person fall into Jupiter, cut to CC0 music ("Opening Theme [Action/Suspense]" by IJustJordan, OpenGameArt).
  python episodes/ep037s_into_jupiter.py stills [t...] | render [a b]
All visuals are ours: pipeline/storm.py (GPU volumetric clouds, liquid-metal ocean, space-suit gloves)."""
import sys, pathlib, subprocess, numpy as np, cv2
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "pipeline"))
from fonts import QSV
W, H, FPS = 1080, 1920, 60
BEAT = .6230; DROP, DUR = 15.58, 26.4
WK = ROOT / "output" / "ep037s"; OUT = ROOT / "output" / "ep037s_into_jupiter.mp4"
lerp = lambda a, b, u: a + (b - a) * u
mix3 = lambda a, b, u: np.array(a, float) * (1 - u) + np.array(b, float) * u
def ss(t, a, b): u = np.clip((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def key(t, ks):   # smooth keyframes [(t, v), ...]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t < b: return np.array(x, float) + (np.array(y, float) - np.array(x, float)) * ss(t, a, b)
    return np.array(ks[-1][1], float)
def wob(t, f, p=0.): return np.sin(t * f * 6.283 + p) * .6 + np.sin(t * f * 2.37 * 6.283 + p * 1.7 + 1) * .3 + np.sin(t * f * 5.1 * 6.283 + p * .6 + 2) * .12
def whip(t, a, b, x, y): u = np.clip((t - a) / (b - a), 0, 1); return x + (y - x) * (1 - (1 - u) ** 3 * (1 + 0 * u)) if t >= a else x

# lightning: (time, yaw deg relative to camera, distance, height offset, strength, seed, draw the bolt?)
STRIKES = [(3.25, 40, 13, -6, .5, 21, 0), (3.74, 28, 26, -10, 1.1, 1, 1), (4.98, -28, 24, -12, .9, 22, 1), (6.2, 60, 24, -10, .5, 23, 0), (7.48, 24, 15, -2, 1.5, 2, 1), (8.10, -70, 24, -8, .6, 3, 0), (8.72, 4, 19, -5, 1.5, 4, 1), (12.95, 20, 30, -30, .8, 5, 0), (13.70, -24, 30, -26, .9, 6, 1), (14.32, 50, 26, -30, .6, 15, 0), (14.95, -8, 24, -34, .8, 7, 1),
           (DROP, 5, 24, -22, 2.4, 8, 1), (16.83, -75, 22, -30, 1.4, 9, 1), (17.45, 110, 34, -60, 1.0, 10, 0), (17.45, 60, 30, -50, 1.3, 24, 1), (18.07, 20, 30, -36, 2.0, 11, 1), (18.70, -130, 30, -70, 1.0, 12, 0), (19.32, 170, 24, -40, 1.8, 13, 1), (20.0, -20, 30, -55, 1.1, 14, 1)]
def flick(d, k=5.0): return 0 if d < 0 or d > 1.6 else np.exp(-d * k) * (1 if d < .05 else (.35 if d < .09 else (.95 if d < .15 else (.55 if d < .20 else .8)))) + .10 * np.exp(-d * 3)

def fall(t):  # camera height: integral of the fall speed
    ks = [(0, 22), (1.6, 14), (2.9, 4), (3.0, -10), (3.72, -32), (4.9, -62), (6.85, -112), (9.6, -175), (12.4, -235), (15.5, -330), (15.58, -400), (20.5, -640), (24, -860), (26.6, -1060)]
    return float(np.interp(t, [a for a, _ in ks], [b for _, b in ks]))

def state(t):
    y = fall(t); P = dict(time=t * 1.0, seed=(t * 61.7) % 17, cam=(wob(t, .11) * .6, y, wob(t, .09, 2) * .6), tanf=1.0, yS=.45, eyeR=9., wallW=3., swirl=1.2, spin=.6, wob=2., scale=14., topY=0., topS=9., dens=1.15, haze=.006, boltD=26., maxD=150., metal=0., deck=[(1e4, 1, 0, 0)] * 3,
        alb=(.96, .86, .70), albD=(.62, .33, .16), glow=0., glowC=(1.6, .42, .10)); X = dict(exp=1.0, shake=.3, zoom=0., hands=1., frost=0., fog=.3, streak=None, warm=0.)
    day = dict(sunD=np.array([.45, .34, .82]), sunC=(4.6, 2.9, 1.45), ambT=(.055, .085, .14), ambB=(.04, .02, .012), skyT=(.006, .018, .05), skyB=(.34, .17, .075), hazeC=(.17, .095, .05))
    night = dict(sunD=np.array([.1, .95, .2]), sunC=(0, 0, 0), ambT=(.006, .009, .018), ambB=(.002, .002, .003), skyT=(.001, .001, .002), skyB=(.002, .002, .004), hazeC=(.006, .008, .016))
    def lit(u, b=None):
        for k in day: P[k] = mix3(day[k], (b or night)[k], u)
    lit(0)
    if t < 2.95:                                             # above the clouds, diving head first
        yaw, pitch, roll = 18 + 10 * ss(t, 0, 3), float(key(t, [(0, -20), (.9, -26), (2.9, -70)])), float(key(t, [(0, 16), (1.5, -8), (2.9, -22)])); P.update(eyeR=10, wallW=7, topS=8, tanf=lerp(.95, 1.15, ss(t, 1, 3)), spin=.3, maxD=240); X.update(exp=.95, shake=.25 + .7 * ss(t, 1.2, 2.9), zoom=.03 * ss(t, 1.6, 2.9), streak=("wind", .5 * ss(t, 1., 2.6)), fog=.22)
        P["haze"] = .004 + .5 * ss(t, 2.62, 2.95) ** 2; P["hazeC"] = mix3(P["hazeC"], (.50, .36, .23), ss(t, 2.5, 2.95))
    elif t < 6.85:                                           # inside the ammonia cloud, then out into the storm's eye
        b = t >= 3.72; yaw = float(key(t, [(2.95, 30), (3.7, 50), (6.85, 120)])); pitch = float(key(t, [(2.95, -50), (3.72, -58), (5.0, -38), (6.85, -44)])); roll = float(key(t, [(2.95, 24), (3.72, -18), (4.9, 14), (6.85, -20)]))
        P.update(eyeR=6.5 if not b else 10, spin=2.6, swirl=1.5, tanf=1.12, scale=11 if not b else 15, dens=1.8 if not b else 2.0, haze=(.009 + .5 * (1 - ss(t, 2.95, 3.2)) + .25 * ss(t, 3.6, 3.72)) if not b else .006 + .12 * (1 - ss(t, 3.72, 4.15)))
        lit(0 if not b else .30); P["hazeC"] = mix3((.50, .36, .23), (.10, .058, .034), ss(t, 3.72, 4.15) if b else ss(t, 2.95, 3.3) * (1 - ss(t, 3.55, 3.72))); X.update(exp=1.25 if not b else 1.2, shake=2.2 - .9 * ss(t, 3.72, 6.8), zoom=.010 if not b else .05 * (1 - ss(t, 3.72, 4.3)), streak=("wind", 1.0 if not b else .55), fog=.4)
    elif t < 9.62:                                           # brown storm canyon: hail and lightning
        yaw = 120 + whip(t, 7.35, 7.75, 0, 70) + 14 * ss(t, 7.8, 9.6); pitch = float(key(t, [(6.85, -44), (7.5, -20), (9.6, -14)])); roll = float(key(t, [(6.85, -20), (7.6, 12), (9.6, -10)]))
        P.update(eyeR=8.5, spin=1.6, swirl=1.6, scale=13, wallW=2, dens=2.2, tanf=1.08, haze=.005); lit(.62); P["hazeC"] = np.array([.05, .028, .016]); X.update(exp=1.25, shake=1.0, streak=("hail", ss(t, 6.8, 7.2)), frost=.5 * ss(t, 7, 9.4), fog=.45, zoom=.04 * max(0, 1 - abs(t - 7.5) / .2))
    elif t < 12.46:                                          # on your back, watching the daylight close
        u = ss(t, 10.1, 12.3); yaw = 204 + 25 * ss(t, 9.6, 12.4); pitch = whip(t, 9.62, 10.15, -14, 74) + 4 * ss(t, 10.2, 12); roll = float(key(t, [(9.62, -10), (10.1, 14), (12.4, -16)]))
        P.update(eyeR=lerp(6.5, 2.1, u), wallW=2.2, spin=1.4, swirl=1.5, tanf=lerp(1.0, .85, u), topY=y + lerp(60, 85, u), topS=8, haze=.008, dens=1.5); lit(.45 + .50 * u ** 1.2); P.update(sunD=np.array([.18, .93, .30]), skyT=mix3((.75, .52, .30), (.06, .07, .09), u), skyB=mix3((.4, .22, .12), (.01, .01, .015), u)); P["hazeC"] = mix3((.05, .03, .019), (.003, .004, .007), u)
        P["sunC"] = mix3((4.2, 2.7, 1.4), (.22, .22, .25), u); P["albD"] = mix3(P["albD"], (.32, .30, .34), u); X.update(exp=1.35, shake=.8, zoom=.05 * max(0, 1 - abs(t - 9.85) / .25), streak=("wind", .35 * (1 - u)), frost=.5 * (1 - u), fog=.5)
    elif t < DROP:                                           # dark: only distant lightning, brace
        yaw = 229 + whip(t, 12.46, 12.95, 0, 40) + 10 * ss(t, 13, 15.4); pitch = whip(t, 12.46, 13.0, 78, -66); roll = float(key(t, [(12.46, -16), (13.1, 12), (15.4, -4)])); P.update(eyeR=13, wallW=3.5, spin=.9, swirl=1.3, scale=17, dens=1.3, haze=.006, tanf=lerp(1.0, .86, ss(t, 13, 15.4))); lit(1); P["alb"] = (.80, .84, .95); P["albD"] = (.45, .48, .62); X.update(exp=1.4, shake=.5 + 1.2 * ss(t, 13.5, 15.4), fog=.6, streak=("wind", .12), brace=ss(t, 13.1, 15.2))
    elif t < 20.55:                                          # THE DROP: no ground
        yaw = -20 + 26 * (t - DROP); pitch = float(key(t, [(DROP, -62), (16.6, -74), (20.5, -80)])); roll = float(key(t, [(DROP, -24), (17, 10), (20.5, 46)])); P.update(eyeR=lerp(15, 11, ss(t, 16, 20)), wallW=4, spin=1.6, swirl=1.5, scale=18, dens=1.3, haze=.0045, tanf=lerp(1.35, 1.05, ss(t, DROP, DROP + 1.1)), maxD=230); lit(1)
        P["alb"] = (.80, .84, .95); P["albD"] = (.46, .46, .62); h = ss(t, 17.6, 20.5); P["glow"] = .02 + .5 * h; P["ambB"] = mix3((.004, .003, .004), (.03, .006, .002), h); P["skyB"] = mix3((.004, .004, .008), (.30, .07, .015), h); P["hazeC"] = mix3((.004, .004, .009), (.085, .017, .004), h); P["haze"] = .0045 + .010 * h
        X.update(exp=1.35 - .55 * ss(t, 18.6, 20.2), shake=2.6 * np.exp(-(t - DROP) * 2) + .9, zoom=.10 * np.exp(-(t - DROP) * 5) + .008, streak=("wind", .5), fog=.3, warm=h)
    else:                                                    # thicker, hotter, liquid metal
        yaw = 109 + 30 * (t - 20.55); pitch = float(key(t, [(20.55, -80), (23, -56), (24.9, -70), (26.4, -84)])); roll = 46 + 24 * (t - 20.55); m = ss(t, 20.6, 21.3); P.update(eyeR=lerp(8, 4.6, ss(t, 20.6, 22.5)), wallW=4, spin=1.0, swirl=1.5, scale=16, dens=1.1, haze=lerp(.02, .012, m) + .10 * np.exp(-((t - 20.75) / .22) ** 2), tanf=lerp(1.05, 1.25, ss(t, 22, 26)), metal=float(m)); lit(1)
        P.update(glow=.5, ambB=(.06, .014, .004), ambT=(.012, .004, .003), skyB=(.35, .08, .018), skyT=(.03, .006, .003), hazeC=mix3((.13, .028, .007), (.06, .013, .004), m)); X.update(exp=1.1 + .5 * ss(t, 24.6, 26), shake=1.0, streak=("ember", .9), fog=.15, warm=1, zoom=.02 + .10 * ss(t, 24.4, 26.1))
    k = X["shake"]; yaw += wob(t, .9, 1) * .9 * k; pitch += wob(t, 1.1, 2) * .9 * k; roll += wob(t, .7, 3) * 1.5 * k
    if k > .9: yaw += wob(t, 5.5) * .35 * k; pitch += wob(t, 6.7, 1) * .35 * k
    from storm import basis
    P["sunD"] = P["sunD"] / np.linalg.norm(P["sunD"]); B = basis(yaw, pitch, roll); P["view"] = B; X.update(yaw=yaw, B=B)
    lp, lc = [], []; X["bolts"] = []
    for (t0, dy, dist, dh, g, sd, draw) in STRIKES:
        f = flick(t - t0, 3.3 if t0 >= DROP else (3.4 if t0 > 12.4 else 5.0))
        if f > .02:
            y0 = yaw0(t0); a = np.radians(y0 + dy); pos = np.array([np.sin(a) * dist * .8, fall(t0 + .1) + dh, np.cos(a) * dist * .8]); col = np.array([.62, .68, 1.0]) * g * f
            lp.append((*pos, .012 if t0 < DROP else .005)); lc.append(col * (1.25 if t0 < DROP else 1.25))
            X["bolts"].append((pos, g * f, sd, draw))
    if t >= DROP - 3.1:   # a storm far below you (dark fall), then a raging electric core under the drop that turns to fire
        v = t - DROP; h = ss(t, 18.6, 20.6); pul = .55 + .30 * abs(wob(t, 1.7)) + .25 * abs(wob(t, 4.3, 2)); hb = np.exp(-((v % BEAT) / BEAT) * 2.2)
        a = (.05 + .05 * max(0, wob(t, .8)), (.30, .42, 1.0)) if v < 0 else ((.55 + .75 * hb) * pul * (1 - ss(t, 20.6, 21.4)), mix3((.42, .55, 1.25), (1.3, .34, .07), h)); pos = (6 * np.sin(t * .9), y - (30 if v < 0 else 34), 6 * np.cos(t * .8))
        lp.insert(0, (*pos, .006 if v < 0 else .009)); lc.insert(0, np.array(a[1]) * a[0] * (2.0 if v < 0 else .75))
        if v >= 0: lp.insert(1, (-14, y - 8, 10, .010)); lc.insert(1, mix3((.10, .13, .30), (.22, .06, .02), h) * pul * .35)
    while len(lp) < 4: lp.append((0, 1e4, 0, 1)); lc.append((0, 0, 0))
    P["lp"], P["lc"] = lp[:4], lc[:4]; return P, X
def yaw0(t0):  # heading at strike time, without recursion
    for a, b, f in [(0, 2.95, 25), (2.95, 6.85, 50 + 70 * ss(t0, 3.7, 6.85)), (6.85, 9.62, 120 + 70 * (t0 >= 7.4) + 14 * ss(t0, 7.8, 9.6)), (9.62, 12.46, 220), (12.46, DROP, 269 + 10 * ss(t0, 13, 15.4))]:
        if a <= t0 < b: return f
    return -20 + 26 * (t0 - DROP)

def bolt(pos, seed):  # fractal polylines around a world position: main channel + branches
    r = np.random.default_rng(seed); out = []
    def chan(a, b, rough, lvl, th):
        pts = [a, b]
        for _ in range(7):
            q = [pts[0]]
            for p0, p1 in zip(pts, pts[1:]): L = np.linalg.norm(p1 - p0); q += [(p0 + p1) / 2 + r.normal(0, 1, 3) * L * rough, p1]
            pts = q
        out.append((np.array(pts), th))
        if lvl:
            for _ in range(5 if lvl == 2 else 2): i = r.integers(8, len(pts) - 12); d = pts[i + 5] - pts[i]; d = d / (np.linalg.norm(d) + 1e-6); chan(pts[i], pts[i] + (d + r.normal(0, .55, 3)) * np.linalg.norm(b - a) * r.uniform(.15, .38), rough, lvl - 1, th * .5)
    top = pos + np.array([r.uniform(-6, 6), 22, r.uniform(-6, 6)]); bot = pos + np.array([r.uniform(-8, 8), -30, r.uniform(-8, 8)]); chan(top, bot, .16, 2, 1.0); return out
BC = {}
def draw_bolts(X, P, T):
    L = np.zeros((H, W), np.float32); B, cam, f = X["B"], np.array(P["cam"]), (H / 2) / P["tanf"]
    for pos, g, sd, dr in X["bolts"]:
        if not dr: continue
        if sd not in BC: BC[sd] = bolt(pos, sd)
        for pts, th in BC[sd]:
            q = (pts - cam) @ B.T
            for a, b in zip(q, q[1:]):
                if a[2] < .5 or b[2] < .5: continue
                pa, pb = [(int(np.clip(W / 2 + f * v[0] / v[2], -4000, 4000) * 8), int(np.clip(H / 2 - f * v[1] / v[2], -4000, 4000) * 8)) for v in (a, b)]
                cv2.line(L, pa, pb, float(min(3, g) * (.5 + .5 * th)), max(1, int(round(th * 85 / a[2]))), cv2.LINE_AA, 3)
    if L.max() <= 0: return None
    s = cv2.resize(L, (W // 4, H // 4), interpolation=cv2.INTER_AREA); gl = cv2.GaussianBlur(s, (0, 0), 3) * 1.0 + cv2.GaussianBlur(s, (0, 0), 12) * 1.6 + cv2.GaussianBlur(s, (0, 0), 45) * 2.2
    v = .30 + .70 * cv2.resize(T, (W, H)); return (cv2.GaussianBlur(L, (0, 0), 1.0)[..., None] * np.array([7, 7.5, 9.]) + cv2.resize(gl, (W, H))[..., None] * np.array([.5, .65, 1.6])) * v[..., None]

RG = np.random.default_rng(5); PT = {"wind": RG.random((420, 4)), "hail": RG.random((340, 4)), "ember": RG.random((260, 4))}
def streaks(X, P, t, hand_a):
    kind, amt = X["streak"]
    if amt < .02: return None
    p = PT[kind]; n = int(len(p) * min(1, amt)); p = p[:n]; B = X["B"]; spd = dict(wind=34, hail=20, ember=15)[kind]; box = np.array([7., 12., 7.]); vel = np.array([spd * .25 * np.sin(t * .8), spd, spd * .25 * np.cos(t * .7)]); c = np.array([1.0 * t, -0 * t, .6 * t]); f = (H / 2) / P["tanf"]
    def proj(tt): w = np.mod(p[:, :3] * box + np.array([vel[0], vel[1], vel[2]]) * 0 + c * 0 + np.array([spd * .18, spd, spd * .12]) * t, box) - box / 2 + np.array([spd * .18, spd, spd * .12]) * (tt - t); return w @ B.T
    a, b = proj(t), proj(t - (1 / 60) * dict(wind=.8, hail=.55, ember=.5)[kind]); L = np.zeros((H // 2, W // 2), np.float32)
    for u, v, s in zip(a, b, p[:, 3]):
        if u[2] < .35 or v[2] < .35: continue
        k = [(int((W / 2 + f * z[0] / z[2]) * 4), int((H / 2 - f * z[1] / z[2]) * 4)) for z in (u, v)]
        if max(abs(x) for q in k for x in q) > 30000: continue
        th = dict(wind=.006, hail=.008 + .024 * s ** 4, ember=.010)[kind]; cv2.line(L, k[0], k[1], float(dict(wind=.48, hail=.38, ember=1.4)[kind] * (.4 + s) * min(1, u[2] / 1.2)), max(1, int(th * f / u[2] / 2)), cv2.LINE_AA, 3)
    L = cv2.GaussianBlur(L, (0, 0), 1.9 if kind == 'hail' else 1.1); L = cv2.resize(L, (W, H)); amb = {"wind": np.array(P["hazeC"]) * 1.6 + .02, "hail": np.array([.55, .56, .58]) + sum((np.array(c) for c in P["lc"]), np.zeros(3)) * .5, "ember": np.array([2.2, .75, .2])}[kind]
    return L[..., None] * amb * (1 - .75 * hand_a[..., None])

def arms(X, P, t):
    """view->glove matrices: skydiver arms with buffeting"""
    k = .35 + .25 * X["shake"]; br = X.get("brace", 0); up = ss(t, 9.7, 10.4) * (1 - ss(t, 12.4, 12.8)); intro = ss(t, -.25, .7); ms = []
    for sd in (-1, 1):
        n = lambda f, p: wob(t, f, p + sd * 1.3)
        pos = np.array([sd * (.585 - .16 * br - .05 * up + .03 * n(.5, 1) * k), -.70 + .10 * br + .12 * up + .045 * n(.7, 2) * k - .5 * (1 - intro), 1.22 + .12 * br + .04 * n(.6, 4) * k])
        sh = ss(t, 6.95, 7.25) * (1 - ss(t, 9.0, 9.6)) * (1.0 if sd > 0 else .25); fl_ = np.exp(-max(0, t - DROP) * 1.6) * (t >= DROP); rc = ss(t, 24.2, 25.4)
        pos += np.array([-sd * .20 * sh + sd * .02 * fl_ - sd * .10 * rc, .36 * sh + .20 * fl_ * (.6 + .4 * wob(t, 2.2, sd * 2)) + .10 * rc, -.02 * sh + .22 * rc])
        z = np.array([-sd * (.12 + .30 * br) + .10 * n(.8, 5) * k, .80 - .10 * br + .12 * n(.9, 6) * k, .62 + .1 * br]); z[0] -= sd * .55 * sh; z /= np.linalg.norm(z)
        y = np.array([-sd * (.30 + .12 * n(.6, 7) * k), .75, -.85]); y -= z * (y @ z); y /= np.linalg.norm(y); x = np.cross(y, z) * -sd; x = x if x[0] * sd < 0 else -x
        s = .62; R = np.stack([x, y, z]) / s; M = np.eye(4); M[:3, :3] = R; M[:3, 3] = -R @ pos; ms.append(M)
    pose = [(.25 + .18 * wob(t, .8, sd) * k + .35 * br + .1 * up, .16 + .05 * wob(t, .6, sd), 0, 0) for sd in (-1, 1)]; return np.array([m.T for m in ms]), np.array(pose)

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); U, VV = (xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)
def helmet(X):
    ox, oy = .03 * np.sin(X["yaw"] * .05), .02; e = np.abs((U - ox) / 1.10) ** 3.2 + np.abs((VV - oy) / 1.06) ** 3.6; return e
NOI = np.random.default_rng(9).normal(0, 1, (H // 2, W // 2)).astype(np.float32); SM = cv2.GaussianBlur(NOI, (0, 0), 5); SM /= SM.std(); SM = cv2.resize(SM, (W, H)); FN = cv2.GaussianBlur(NOI, (0, 0), 1.2); FN /= FN.std(); FN = cv2.resize(FN, (W, H))
HITS = [(7.05, .3, -.35, .10), (7.30, -.55, .1, .07), (7.62, .62, -.6, .13), (7.95, -.2, -.55, .08), (8.2, -.7, -.4, .15), (8.45, .45, .15, .09), (8.8, .1, -.7, .11), (9.05, -.45, -.1, .08), (9.3, .72, -.2, .12)]
def aces(x): return np.clip(x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14), 0, 1)

STORM = None
def frame(i):
    global STORM
    from storm import Storm
    if STORM is None: STORM = Storm(720, 1280)
    t = i / FPS
    if DROP - .12 <= t < DROP or t >= 26.28: return np.zeros((H, W, 3), np.uint8)
    P, X = state(t); x, T = STORM.volume(P)
    if X["shake"] > .0:   # second shutter sample: motion blur and less noise
        P2, _ = state(t + .35 / FPS); x2, _ = STORM.volume(P2); x = (x + x2) / 2
    x = cv2.resize(cv2.GaussianBlur(x, (0, 0), .95), (W, H), interpolation=cv2.INTER_CUBIC); x = np.maximum(x, 0)
    z = X["zoom"]
    if z > .004:
        s = cv2.resize(x, (W // 2, H // 2), interpolation=cv2.INTER_AREA); acc = np.zeros_like(s)
        for k in range(10): q = 1 + z * k / 9; acc += cv2.warpAffine(s, np.float32([[q, 0, W / 4 * (1 - q)], [0, q, H / 4 * (1 - q)]]), (W // 2, H // 2), borderMode=cv2.BORDER_REFLECT)
        x = lerp(x, cv2.resize(acc / 10, (W, H)), .8)
    b = draw_bolts(X, P, T)
    if b is not None: x = x + b
    # gloves: lit by the scene (sample the sky for ambient)
    B = X["B"]; avg = x[::16, ::16].mean((0, 1)); top = x[:H // 3:16, ::16].mean((0, 1)); fl = sum((np.array(c) for c in P["lc"]), np.zeros(3)); flp = np.array(P["lp"][0][:3]) - np.array(P["cam"]); flp = flp / (np.linalg.norm(flp) + 1e-6); a, pose = arms(X, P, t)
    hb = STORM.hands(dict(tanf=1.0, arm=a, pose=pose, sunV=B @ P["sunD"], sunC=np.array(P["sunC"]) * .22, ambT=avg * .55 + top * .3 + .012 + .05 * ss(t, 12.2, 13) * (t < DROP), ambB=avg * .30 + .004, upV=B @ np.array([0, 1., 0]), flD=B @ flp, flC=fl * 1.1, glowV=B @ np.array([0, -1., 0]), glowC=np.array(P["glowC"]) * P["glow"] * .8, frost=X["frost"]))
    ha = hb[..., 3]; x = x * (1 - ha[..., None]) + hb[..., :3]
    st = streaks(X, P, t, ha)
    if st is not None: x = x + st
    # helmet glass: breath fog, hail splats, rim
    breath = X["fog"] * (.35 + .65 * max(0, np.sin(t * 2 * np.pi / (2.2 if t < 9.6 else 1.35)))) * np.exp(-((U / .75) ** 2 + ((VV - .98) / .30) ** 2)) * .22; x = x * (1 - breath[..., None] * .5) + (avg * .9 + .02) * breath[..., None]
    for t0, hx, hy, hr in HITS:
        d = t - t0
        if 0 <= d < .9:
            rr = np.hypot((U - hx) * W / H, VV - hy) / hr * (1 + .0 * d); m = np.clip(1.15 - rr + .22 * SM + .06 * FN, 0, 1) ** 1.5 * (rr < 2) * np.exp(-d * 3.2); m = np.clip(m, 0, .5)[..., None]; x = x * (1 - m * .75) + (np.array([.75, .80, .88]) * (.25 + avg.mean() * 1.4 + fl.mean() * .5)) * m
    e = helmet(X); rim = np.clip((e - .86) / .22, 0, 1); rim = rim * rim * (3 - 2 * rim); edge = np.exp(-((e - .90) / .035) ** 2); x = x * (1 - rim[..., None] * .97) + (avg * .20 + fl * .05)[None, None] * (edge * (.35 + .65 * np.clip(-VV + .3 * U, 0, 1)))[..., None] + .004 * rim[..., None]
    # grade
    x *= X["exp"]; s = cv2.resize(x, (W // 8, H // 8), interpolation=cv2.INTER_AREA); hi = np.maximum(s - .9, 0); hi = hi / (1 + hi * .12); bl = cv2.GaussianBlur(hi, (0, 0), 4) * .5 + cv2.GaussianBlur(hi, (0, 0), 14) * .35 + cv2.GaussianBlur(hi, (0, 0), 36) * .2; x = x + cv2.resize(bl, (W, H)) * .55
    y = aces(x * .78).astype(np.float32); lum = y.mean(-1, keepdims=True); y = np.clip(lum + (y - lum) * 1.14, 0, 1); y = np.where(y < .5, 2 * y * y, 1 - 2 * (1 - y) ** 2) * .30 + y * .70; w = X["warm"]; y = y + (1 - y) * (np.array([-.006, .004, .016]) * .35 * (1 - w) * (1 - lum) ** 2); y = np.clip(y, 0, 1) ** (1 / 2.2)
    y *= (1 - .22 * np.clip(U * U * .6 + VV * VV * .75, 0, 1.4))[..., None]
    ca = 2.2 + 6 * z * 10 * .3; R = cv2.warpAffine(y[..., 0], np.float32([[1 + ca / W, 0, -ca / 2], [0, 1 + ca / W, -ca / 2 * H / W]]), (W, H), borderMode=cv2.BORDER_REPLICATE); y = np.dstack([R, y[..., 1], y[..., 2]])
    g = np.roll(NOI, (i * 37 % 331, i * 91 % 277), (0, 1)); y = y + cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * .011
    if t < .25: y = y * (.55 + .45 * ss(t, 0, .25)) + (1 - ss(t, 0, .25)) * .35
    if DROP <= t < DROP + .3: y = y + (1 - ss(t, DROP, DROP + .3)) * .55
    if t > 25.7: u_ = ss(t, 25.75, 26.22) ** 2; y = np.clip(y, 0, 1) * (1 - u_) + u_ * np.array([1.0, .90, .74])
    return (np.clip(y, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)

if __name__ == "__main__":
    WK.mkdir(parents=True, exist_ok=True); cmd = sys.argv[1]
    if cmd == "stills":
        ts = [float(v) for v in sys.argv[2:]] or [.3, 1.6, 2.6, 3.5, 4.6, 5.2, 6.2, 7.52, 8.0, 8.76, 9.8, 10.6, 11.6, 12.3, 13.72, 14.7, 15.6, 16.0, 16.9, 18.1, 19.4, 20.4, 21.2, 22.2, 24, 25.4]; fs = []
        for v in ts:
            f = frame(int(round(v * FPS)));
            if len(ts) <= 3: cv2.imwrite(str(WK / f"s{v}.jpg"), f)
            f = cv2.resize(f, (300, 533), interpolation=cv2.INTER_AREA); cv2.putText(f, f"{v:.2f}", (8, 24), 0, .6, (0, 255, 0), 2); fs.append(f)
        while len(fs) % min(7, len(fs)): fs.append(fs[0] * 0)
        n = min(7, len(ts)); cv2.imwrite(str(WK / "stills.jpg"), np.vstack([np.hstack(fs[j:j + n]) for j in range(0, len(fs), n)]))
    if cmd == "render":   # resumable: 60-frame chunks, e.g. `render`, or `render 8 15` for chunks 8..14
        n = int(round(DUR * FPS)); ks = list(range((n + 59) // 60)); only = range(int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else None
        for k in ks:
            f = WK / f"v{k:02}.mp4"
            if (only is not None and k not in only) or (only is None and f.exists()): continue
            tmp = WK / "tmp.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *QSV, str(tmp)], stdin=subprocess.PIPE)
            for i in range(k * 60, min(n, k * 60 + 60)): p.stdin.write(frame(i).tobytes())
            p.stdin.close(); p.wait(); tmp.replace(f); print("chunk", k, "of", len(ks), flush=True)
        if all((WK / f"v{k:02}.mp4").exists() for k in ks):
            (WK / "v.txt").write_text("".join(f"file '{(WK / f'v{k:02}.mp4').as_posix()}'\n" for k in ks), encoding="utf-8"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(WK / "v.txt"), "-c", "copy", str(WK / "video.mp4")], check=True); print("video done")
