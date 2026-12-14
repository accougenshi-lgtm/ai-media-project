"""EP039s: music edit, sound design, captions, height gauge, final mux.  python episodes/ep039s_audio.py [capcheck]
Music: "Generic Trailer Music" by Emma_MA (CC0, OpenGameArt). SFX: "Breathing Tired" by Phani29 (CC0, OpenGameArt) + our own synthesis.
The gauge reads the camera's height above sea level from the video's own camera path (ep039s_cube_earth.state)."""
import sys, pathlib, subprocess, json, numpy as np, soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "pipeline"), str(ROOT / "episodes")]
from ep039s_cube_earth import WK, OUT, DUR, DROP, BEAT, CUTS, LT, state, ss
from ep039s_vo import LINES
from fonts import ffpath, FONT_DIR, QSV
import short_v2 as sv
SR = 48000; N = int(DUR * SR); T = np.arange(N) / SR; rng = np.random.default_rng(39)
WORDS = [[w for w in x["words"]] for x in json.load(open(WK / "words.json"))]

def lowpass(x, fc):
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR); g = 1 / (1 + (f / fc) ** 4); return np.fft.irfft(X * (g[:, None] if x.ndim > 1 else g), len(x), axis=0)
def band(x, a, b): return lowpass(x, b) - lowpass(x, a)
def fade(n, a, r): e = np.ones(n); a, r = max(1, int(a * SR)), max(1, int(r * SR)); e[:a] *= np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r); return e
def add(buf, x, at, g=1.0):
    s = max(0, int(at * SR)); x = x[:max(0, len(buf) - s)]; buf[s:s + len(x)] += x * g
nm = lambda x: x / (np.abs(x).max() + 1e-12)
st = lambda x, p=0.: np.stack([x * (1 - max(0, p)), x * (1 + min(0, p))], 1)
def load(src, name):
    w = WK / name
    if not w.exists(): sv.sh("ffmpeg", "-y", "-i", str(src), "-ar", str(SR), "-ac", "2", str(w))
    x, _ = sf.read(w, always_2d=True); return x
def boom(d=2.2, f0=70, f1=27): t = np.arange(int(d * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-t * 9); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.1) + lowpass(rng.normal(0, 1, len(t)), 180) * np.exp(-t * 9) * 2.0
def sweep(d, f0, f1, up=True):
    n = int(d * SR); out = np.zeros(n); w = rng.normal(0, 1, n + SR); k = 24; L = n // k * 2; hop = n // k
    for j in range(k):
        fc = f0 * (f1 / f0) ** (j / k); x = lowpass(w[j * hop:j * hop + L], fc) * np.hanning(L); e = min(n, j * hop + L); out[j * hop:e] += x[:e - j * hop]
    u = np.linspace(0, 1, n); return nm(out) * (u ** 2.2 if up else (1 - u) ** 1.6)
def step(kind):   # one footstep: sand = soft hiss, snow = crunch, rock = click
    n = int(.16 * SR); t = np.arange(n) / SR; w = rng.normal(0, 1, n)
    if kind == "sand": x = band(w, 400, 3500) * np.exp(-t * 35) * (1 + .5 * np.sin(t * 300)) + lowpass(w, 150) * np.exp(-t * 50) * 2
    elif kind == "snow": g = (rng.random(n) < .03) * rng.normal(0, 1, n); x = band(g * 6 + w * .3, 900, 6000) * np.exp(-t * 18) + lowpass(w, 160) * np.exp(-t * 40) * 1.5
    else: x = band(w, 1500, 7000) * np.exp(-t * 80) + lowpass(w, 200) * np.exp(-t * 45) * 1.5
    return nm(x)

M = np.zeros((N, 2)); X = np.zeros((N, 2))
# ---- music: the track's own hit at 82.13 s lands on DROP; its quiet bar before the hit sits under "the sky goes black"
HIT = 82.132; m = load(ROOT / "assets/cache/ep037/m_trailer.mp3", "m_trailer.wav"); off = HIT - DROP
a = m[int(off * SR):int(off * SR) + N].copy(); a[:len(a)] *= fade(len(a), .01, 1.2)[:, None]; M[:len(a)] += a
M *= np.interp(T, [0, 1.6, 3.3, 3.9, 11.5, CUTS[0][0] - .1, CUTS[0][0], 19.6, DROP - .2, DROP, 22.75, 27, 29.2, 29.25, 33.6, 34.0, DUR - .6, DUR],
               [.55, .62, .55, .34, .34, .40, .62, .86, .86, 1.15, .62, .58, .50, .55, .50, .8, .7, 0])[:, None]   # under the voice after the drop: keep >= 8 dB of room
# ---- the dive: rush of air, then the sea
add(X, st(sweep(1.4, 200, 6500)), 1.5, .45); add(X, st(sweep(.9, 5000, 300, False)), 2.9, .35)
wv = np.zeros(N); w = rng.normal(0, 1, N); surf = band(w, 250, 2600); swell = .55 + .45 * np.sin(2 * np.pi * T / 6.3 - 1.2) ** 3; crash = np.zeros(N)
for tc in np.arange(3.6, 14.5, 6.3): add(crash, band(rng.normal(0, 1, int(2.5 * SR)), 300, 5000) * np.exp(-np.arange(int(2.5 * SR)) / SR * 2.2) * fade(int(2.5 * SR), .25, .5), tc)
wv = nm(surf * swell + crash * 1.4) * np.interp(T, [2.6, 3.4, 7.9, 11.0, CUTS[0][0] - .05, CUTS[0][0]], [0, 1, 1, .7, .55, 0]); X += np.stack([wv * .9, wv * .75], 1) * .30
# ---- walking, the ball, the hyperlapse
for k in range(7): add(X, st(step("sand"), .1 * (-1) ** k), 8.2 + .551 * k + .02, .32)
roll = band(rng.normal(0, 1, N), 80, 700) * (.6 + .4 * np.sin(2 * np.pi * T * 3.1)); add(X, st(roll[:int(2.6 * SR)] * fade(int(2.6 * SR), .3, .5), .2), 11.55, .18)
kinds = ["sand", "sand", "rock", "snow", "snow", "snow", "rock", "rock", "rock", "rock"]
for (t0, d, yaw, pitch), kd in zip(CUTS, kinds):
    add(X, st(sweep(.28, 600, 6000)), t0 - .28, .22); add(X, st(step(kd)), t0 + .05, .34 if t0 < 19 else .20)
wind = band(rng.normal(0, 1, (N, 2)), 150, 1400); gust = .55 + .45 * np.sin(2 * np.pi * T * .33) * np.sin(2 * np.pi * T * .91 + 1)
X += wind * (gust * np.interp(T, [CUTS[0][0] - .05, CUTS[0][0], 17, 19, 20.6, 21.3], [0, .4, .55, .45, .15, 0]))[:, None] * .45
br = load(ROOT / "assets/cache/ep037/s_breath.wav", "s_breath.wav"); br = nm(band(br, 250, 4200))
for t0, g in [(16.9, .35), (18.3, .5), (19.5, .7), (20.6, .9)]:
    x = br[:int(1.25 * SR)].copy() * fade(int(1.25 * SR), .05, .2)[:, None]; add(X, x, t0, g * .42)
# ---- drop: silence of space
ris = sweep(2.0, 150, 7500); add(X, st(ris), DROP - .12 - 2.0, .30)
add(X, st(nm(boom(4.0, 95, 22))), DROP, 1.0); add(X, st(sweep(2.0, 7000, 110, False)), DROP, .32)
hum = lowpass(rng.normal(0, 1, N), 90); X += np.stack([hum, hum], 1) * (np.interp(T, [DROP, DROP + .5, 27.3, 27.8], [0, 1, 1, 0]) * .10)[:, None]
add(X, st(sweep(.45, 300, 6000)), 25.85 - .2, .3); add(X, st(sweep(.45, 6000, 300, False)), 26.1, .22)
add(X, st(sweep(1.95, 120, 6000)), 27.3, .30); add(X, st(nm(boom(2.5, 80, 26))), 29.25, .45)
t = np.arange(int(2.3 * SR)) / SR; grind = lowpass(rng.normal(0, 1, len(t)), 220) * (1 + .6 * np.sin(2 * np.pi * 7 * t)) + .5 * np.sign(np.sin(2 * np.pi * np.cumsum(55 - 25 * t / 2.3) / SR))
add(X, st(lowpass(nm(grind), 400) * fade(len(t), .4, .5)), 31.3, .22); add(X, st(nm(boom(2.0, 60, 24))), 33.2, .35)
t = np.arange(int(2.0 * SR)) / SR; sh = sum(np.sin(2 * np.pi * f * t) for f in (880, 1318.5, 1760, 2637)) * np.exp(-t * 1.3) * fade(len(t), .3, .3); add(X, st(nm(sh)), 33.2, .10)
X[int((DROP - .12) * SR):int(DROP * SR)] = 0; M[int((DROP - .12) * SR):int(DROP * SR)] = 0
# ---- voice, light reverb, ducking
V = np.zeros(N); loc = []
for i, t0 in enumerate(LT):
    x, _ = sf.read(WK / f"c{i}.wav"); x = x * .16 / np.sqrt((x ** 2).mean()); add(V, x, t0); loc.append(len(x) / SR)
t = np.arange(int(1.2 * SR)) / SR; wet = np.zeros((N, 2))
for ch in range(2):
    ir = lowpass(np.random.default_rng(ch).normal(0, 1, len(t)), 3500) * np.exp(-t * 5.5); ir /= np.sqrt((ir ** 2).sum()); L = 1 << int(np.ceil(np.log2(N + len(ir)))); wet[:, ch] = np.fft.irfft(np.fft.rfft(V, L) * np.fft.rfft(ir, L), L)[:N]
env = np.convolve(np.abs(V), np.ones(4800) / 4800, "same"); gate = np.convolve((env > .02).astype(float), np.hanning(14400) / np.hanning(14400).sum(), "same")
mix = M * (10 ** (-8 * gate / 20))[:, None] + X * .6 * (10 ** (-5 * gate / 20))[:, None] + np.stack([V, V], 1) * 1.15 + wet * .10
mix[int((DUR - .02) * SR):] = 0; mix = np.tanh(mix * 1.05); sf.write(WK / "premaster.wav", mix.astype(np.float32), SR)
r = subprocess.run(["ffmpeg", "-i", str(WK / "premaster.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; q = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
sv.sh("ffmpeg", "-y", "-i", str(WK / "premaster.wav"), "-af", f"volume={-14 - float(q['input_i']):.2f}dB,aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=false,aresample={SR}", str(WK / "master.wav"))
r2 = lambda a, b, y: 20 * np.log10(np.sqrt((y[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9)
for i, (t0, d) in enumerate(zip(LT, loc)): print(f"line {i} {t0:.2f}-{t0 + d:.2f}  voice {r2(t0, t0 + d, V * 1.15):.1f} dB vs bed {r2(t0, t0 + d, (M * (10 ** (-8 * gate / 20))[:, None] + X * .6).mean(1)):.1f} dB")

# ---- captions (2-3 words) and the height gauge
at = sv.ass_t
A = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]", "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Alignment,MarginL,MarginR,MarginV,BorderStyle,Outline,Shadow,Spacing",
     "Style: Cap,DejaVu Sans,74,&H00F2F2F2,&H00000000,&H96000000,1,5,70,70,0,1,5,2,1", "Style: Lab,DejaVu Sans,34,&H00F2F2F2,&H50000000,&H96000000,1,4,0,0,0,1,2.5,0,1",
     "Style: Rd,DejaVu Sans,66,&H00FFFFFF,&H40000000,&H96000000,1,7,0,0,0,1,3,0,1", "Style: Hd,DejaVu Sans,30,&H20E8E8E8,&H50000000,&H96000000,1,7,0,0,0,1,2,0,2", "Style: Dr,DejaVu Sans,10,&H00FFFFFF,&H00000000,&H00000000,0,7,0,0,0,1,0,0,0", "", "[Events]", "Format: Layer,Start,End,Style,Text"]
AMB, BLU, RED, WHT = r"{\c&H3AB0FF&}", r"{\c&HFFE08A&}", r"{\c&H3A50FF&}", r"{\c&HF2F2F2&}"
HOT = {"cube": AMB, "beach": BLU, "sea": BLU, "flat": WHT, "uphill": RED, "gravity": AMB, "everest": BLU, "black": RED, "space": AMB, "edge": AMB, "round": AMB, "85": BLU, "65": BLU, "600": AMB, "3,000": AMB}
CH = [[2, 3, 2, 2], [3, 2, 2, 3], [3, 2, 3, 1], [3, 2, 2], [3, 3, 3, 2, 2], [2, 2, 2], [3, 3, 2], [3, 2, 3], [2, 3, 3, 2, 1]]
CX, CY = 640, 1010
def show(w): w = w.strip(".,").upper(); return {"KILOMETRES": "KM", "KILOMETERS": "KM", "YOU'RE": "YOU'RE"}.get(w, w)
chunks = []
for t0, ws, ch in zip(LT, WORDS, CH):
    assert len(ws) == sum(ch), (ws, ch); j = 0
    for n in ch:
        k = ws[j:j + n]; e = ws[j + n][1] if j + n < len(ws) else k[-1][2] + .35
        tx = " ".join((HOT.get(w[0].lower().strip(".,"), "") or WHT) + show(w[0]) for w in k); chunks.append((t0 + k[0][1], t0 + e, tx, " ".join(show(w[0]) for w in k))); j += n
for a0, a1, tx, plain in chunks:
    big = plain in ("CUBE NOW", "INTO SPACE", "ROUND")
    A.append(f"Dialogue: 2,{at(a0)},{at(a1)},Cap,{{\\pos({CX},{CY})\\fad(40,40)\\fscx88\\fscy88\\blur0.6\\t(0,110,\\fscx{118 if big else 100}\\fscy{118 if big else 100})}}{tx}")
GX, Y0, Y1 = 84, 1380, 440
def gy(G): return Y0 - (Y0 - Y1) * np.sqrt(max(G, 0) / 100)          # square-root scale: the first kilometres stay readable
def rect(x0, y0, x1, y1): return f"m {x0:.0f} {y0:.0f} l {x1:.0f} {y0:.0f} l {x1:.0f} {y1:.0f} l {x0:.0f} {y1:.0f}"
g0, g1 = 3.4, 27.9; fd = r"\fad(500,600)"
A.append(f"Dialogue: 0,{at(g0)},{at(g1)},Dr,{{\\an7\\pos(0,0){fd}\\c&HFFFFFF&\\1a&HB0&\\p1}}{rect(GX - 5, Y1, GX + 5, Y0)}")
A.append(f"Dialogue: 0,{at(g0)},{at(g1)},Hd,{{\\pos(50,240){fd}}}HEIGHT ABOVE SEA LEVEL")
samp = [(round(t, 4), state(t)[1]) for t in np.arange(g0, g1, 1 / 30)]
def first(cond): return next((t for t, x in samp if x["gauge"] is not None and cond(x["gauge"])), g1)
for G, lab in [(0, "SEA LEVEL"), (8.85, "EVEREST"), (100, "SPACE")]:
    y = gy(G); A.append(f"Dialogue: 0,{at(g0)},{at(g1)},Dr,{{\\an7\\pos(0,0){fd}\\c&HFFFFFF&\\1a&H40&\\p1}}{rect(GX - 17, y - 2.5, GX + 17, y + 2.5)}")
    hit = first(lambda g: g >= G - .05) if G else g1
    A.append(f"Dialogue: 0,{at(g0)},{at(hit)},Lab,{{\\pos({GX + 30},{y:.0f}){fd if hit >= g1 else chr(92) + 'fad(500,0)'}}}{lab if not G else '?'}")   # the next mark stays a '?' until you reach it (the tested variable)
    if hit < g1: A.append(f"Dialogue: 1,{at(hit)},{at(g1)},Lab,{{\\pos({GX + 30},{y:.0f})\\fad(0,600)\\c&H3AC8FF&\\t(0,150,\\fscx125\\fscy125)\\t(150,400,\\fscx100\\fscy100)}}{lab}")
def fmt(G): return f"{G * 1000:.0f} m" if G < 1 else (f"{G:.1f} km" if G < 9.95 else f"{G:.0f} km")
prev = None
for k, (t, x) in enumerate(samp):
    if x["gauge"] is None: continue
    G = x["gauge"]; tn = samp[k + 1][0] if k + 1 < len(samp) else g1; al = f"\\alpha&H{int((1 - min(1, x['gA'])) * 255):02X}&"
    y = gy(G); A.append(f"Dialogue: 1,{at(t)},{at(tn)},Dr,{{\\an7\\pos(0,0){al}\\c&H3AC8FF&\\p1}}{rect(GX - 5, y, GX + 5, Y0)}")
    A.append(f"Dialogue: 1,{at(t)},{at(tn)},Dr,{{\\an7\\pos(0,0){al}\\c&HFFFFFF&\\p1}}m {GX - 34} {y - 17:.0f} l {GX - 10} {y:.0f} l {GX - 34} {y + 17:.0f}")
    A.append(f"Dialogue: 1,{at(t)},{at(tn)},Rd,{{\\pos(50,280){al}}}{fmt(G)}")
(WK / "caps.ass").write_text("\n".join(A), encoding="utf-8")
(ROOT / "output" / "ep039s_script.txt").write_text(" ".join(LINES), encoding="utf-8")
if len(sys.argv) > 1 and sys.argv[1] == "capcheck":   # captions + gauge over a grey card at a few times, to check widths and collisions
    for tc in [1.0, 4.4, 6.2, 9.0, 12.4, 15.5, 16.9, 18.2, 23.3, 26.9, 30.0, 33.2]:
        sv.sh("ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=0x707070:s=1080x1920:d=36", "-vf", f"ass={ffpath(WK / 'caps.ass')}:fontsdir={ffpath(FONT_DIR)}", "-ss", str(tc), "-frames:v", "1", str(WK / f"cap_{tc}.png"))
elif (WK / "video.mp4").exists():
    sv.sh("ffmpeg", "-y", "-i", str(WK / "video.mp4"), "-i", str(WK / "master.wav"), "-vf", f"ass={ffpath(WK / 'caps.ass')}:fontsdir={ffpath(FONT_DIR)}", *[("20" if x == "22" else x) for x in QSV], "-movflags", "+faststart", "-c:a", "aac", "-b:a", "256k", "-t", str(DUR), str(OUT)); print("wrote", OUT)
