"""EP037s: narration, music edit, sound design, captions, final mux.  python episodes/ep037s_audio.py [vo]
Music: "Opening Theme [Action/Suspense]" by IJustJordan (CC0). SFX: "Rain + Long Thunder", "Storm Arwen 2022" by Tsorthan Grove, "Breathing Tired" by Phani29 (all CC0, OpenGameArt) + our own synthesis."""
import sys, pathlib, subprocess, json, re, numpy as np, soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "pipeline"), str(ROOT / "episodes")]
from ep037s_into_jupiter import WK, OUT, DUR, DROP, STRIKES, HITS, QSV, ss
from fonts import ffpath, FONT_DIR
import short_v2 as sv
SR = 48000; N = int(DUR * SR); T = np.arange(N) / SR; rng = np.random.default_rng(3)
LINES = [(0.35, "Fall into Jupiter, in a suit that can't break."),
         (4.00, "The wind hits at three hundred miles an hour."),
         (7.00, "Then hail, as big as softballs."),
         (10.1, "Then, the last sunlight dies."),
         (13.0, "So you brace for the ground."),
         (16.95, "There is no ground."),
         (18.95, "The sky just gets thicker, and hotter,"),
         (21.55, "until it's an ocean of liquid metal."),
         (24.30, "And you're still falling.")]
def vo():
    from voice_fx import render
    meta = []
    for i, (t0, s) in enumerate(LINES):
        w, c = WK / f"b{i}.wav", WK / f"c{i}.wav"; render("dark", s, str(w), seed=i)
        sv.sh("ffmpeg", "-y", "-i", str(w), "-af", "silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,atempo=1.04,highpass=f=80,treble=g=2:f=8000", "-ar", str(SR), "-ac", "1", str(c))
        al, d = sv.align(c, [dict(text=s)]); meta.append([(a, float(b), float(e)) for a, b, e in al[0]["words"]]); print(i, round(d, 2), [x[0] for x in meta[-1]])
    json.dump(meta, open(WK / "words.json", "w"))
if len(sys.argv) > 1 or not (WK / "words.json").exists(): vo()
WORDS = json.load(open(WK / "words.json"))

def lowpass(x, fc):   # FFT low-pass, gentle slope
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR); g = 1 / (1 + (f / fc) ** 4); return np.fft.irfft(X * (g[:, None] if x.ndim > 1 else g), len(x), axis=0)
def fade(n, a, r): e = np.ones(n); a, r = max(1, int(a * SR)), max(1, int(r * SR)); e[:a] *= np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r); return e
A_ = ROOT / "assets/cache/ep037"
def load(f, mono=False):
    w = WK / (f.rsplit(".", 1)[0] + ".wav")
    if not w.exists(): sv.sh("ffmpeg", "-y", "-i", str(A_ / f), "-ar", str(SR), "-ac", "2", str(w))
    x, _ = sf.read(w, always_2d=True); return x.mean(1) if mono else x
def add(buf, x, at, g=1.0):
    s = max(0, int(at * SR)); x = x[:max(0, len(buf) - s)]; buf[s:s + len(x)] += x * g
def band(x, a, b): return lowpass(x, b) - lowpass(x, a)
def rate(x, k): n = int(len(x) / k); i = np.linspace(0, len(x) - 1, n); return np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in range(2)], 1)
M = np.zeros((N, 2)); X = np.zeros((N, 2)); st = lambda x, p=0.: np.stack([x * (1 - max(0, p)), x * (1 + min(0, p))], 1)
HIT = 39.87
m = load("m_open.wav"); a = m[int((HIT - DROP) * SR):int(HIT * SR)].copy(); a *= fade(len(a), .02, .01)[:, None]; add(M, a, 0, 1.15)
b = m[int(HIT * SR):int((HIT + DUR - DROP) * SR)].copy(); b *= fade(len(b), .003, .12)[:, None]; add(M, b, DROP, .95)
def boom(d=2.2, f0=70, f1=27): t = np.arange(int(d * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-t * 9); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.1) + lowpass(rng.normal(0, 1, len(t)), 180) * np.exp(-t * 9) * 2.0
def noise_sweep(d, f0, f1, up=True):
    n = int(d * SR); out = np.zeros(n); w = rng.normal(0, 1, n + SR); k = 24; L = n // k * 2; hop = n // k
    for j in range(k):
        fc = f0 * (f1 / f0) ** (j / k); x = lowpass(w[j * hop:j * hop + L], fc) * np.hanning(L); e = min(n, j * hop + L); out[j * hop:e] += x[:e - j * hop]
    u = np.linspace(0, 1, n); return out / np.abs(out).max() * (u ** 2.2 if up else (1 - u) ** 1.6)
nm = lambda x: x / np.abs(x).max()
M *= np.interp(T, [0, 9.4, 10.2, 12.4, 13, 14.6, 15.4, DROP - .12, DROP], [.95, .9, .6, .5, .30, .42, .75, .8, 1.35])[:, None]
# wind: real storm recording + our own roar, following the fall; muffled "inside the helmet" in the dark
w = load("s_arwen.flac"); w = w[int(20 * SR):int(20 * SR) + N]; w = w / np.abs(w).max(); r_ = np.stack([band(rng.normal(0, 1, N), 120, 900) for _ in "ab"], 1); r_ /= np.abs(r_).max()
wn = np.interp(T, [0, 1.2, 2.9, 3.6, 4.2, 6.8, 9.6, 10.2, 12.3, 12.6, 15.4, 15.46, 15.58, 16.5, 20.5, 21.6, 24, 26.2, 26.4], [.35, .5, 1.2, 1.4, .95, .8, .6, .4, .22, .12, .2, 0, 1.3, .85, .7, .45, .6, 1.2, 0]); g_ = 1 + .35 * np.sin(T * 2.1) + .2 * np.sin(T * 5.3 + 1)
W_ = (w * .8 + r_ * .55) * (wn * g_)[:, None]; dk = ((T > 9.9) & (T < DROP - .1)).astype(float); dk = np.convolve(dk, np.ones(9600) / 9600, "same")[:, None]; W_ = W_ * (1 - dk) + lowpass(W_, 420) * 1.6 * dk; hot = (T > 20.8).astype(float)[:, None]; W_ = W_ * (1 - hot) + lowpass(W_, 700) * 1.4 * hot; X += W_ * .30
# thunder on every strike, crack + real roll, scaled by distance
th = load("s_thunder.ogg"); th = th[int(21.0 * SR):int(27.5 * SR)]; th = th / np.abs(th).max()
for k, (t0, dy, dist, dh, g, sd_, dr) in enumerate(STRIKES):
    big = t0 == DROP; x = rate(th, [1.0, .86, 1.15, .93][k % 4] if not big else .8); x = x[:int((6 if big else 2.6) * SR)].copy(); x *= fade(len(x), .004, 1.4)[:, None]; p_ = np.clip(dy / 90, -.6, .6); x[:, 0] *= 1 - max(0, p_); x[:, 1] *= 1 + min(0, p_)
    add(X, x, t0 + (0 if big else (dist - 14) * .006), (.75 if big else .20 + .20 * min(g, 2)))
    if dr: n_ = int(.16 * SR); ck = rng.normal(0, 1, (n_, 2)) * (np.exp(-np.arange(n_) / SR * 42))[:, None]; add(X, ck - lowpass(ck, 1200), t0, .10 + .10 * min(g, 2))
# first-person sounds: suit breathing, heartbeat, hail on the visor
br = load("s_breath.wav"); br = band(br, 250, 4200); br = br / np.abs(br).max(); print("breath clip", len(br) / SR)
for t0, g in [(0.0, .22), (6.2, .2), (9.7, .42), (11.4, .5), (12.6, .8), (13.6, .95), (14.5, 1.0), (19.4, .25), (23.9, .4)]:
    x = br[:int(1.6 * SR)].copy() if t0 < 12 or t0 > DROP else rate(br, 1.18)[:int(.98 * SR)].copy(); x *= fade(len(x), .05, .15)[:, None]; 
    if t0 + len(x) / SR > DROP - .12 and t0 < DROP: x = x[:int((DROP - .12 - t0) * SR)] * fade(int((DROP - .12 - t0) * SR), .05, .03)[:, None]
    add(X, x, t0, g * .42)
t_, gap = 12.75, .78
while t_ < DROP - .3:
    hb = nm(boom(.32, 78, 44)) * fade(int(.32 * SR), .004, .2); add(X, st(hb), t_, .50 * (.6 + .4 * (t_ - 12.7) / 2.8)); add(X, st(hb), t_ + .16, .28); t_ += gap; gap = max(.36, gap * .86)
def tick(f, d, n): t = np.arange(int(d * SR)) / SR; return (np.sin(6.283 * f * t) + .6 * np.sin(6.283 * f * 2.63 * t) + n * rng.normal(0, 1, len(t))) * np.exp(-t * 5.5 / d)
t_ = 6.75
while t_ < 9.7:
    add(X, st(nm(tick(rng.uniform(1500, 4200), rng.uniform(.015, .05), 1.2)), rng.uniform(-.8, .8)), t_, rng.uniform(.03, .13) * ss(t_, 6.7, 7.3)); t_ += rng.exponential(.028)
for t0, hx, hy, hr in HITS: add(X, st(nm(tick(420, .12, .8)) * .6 + np.pad(nm(tick(2600, .05, .5)), (0, int(.12 * SR) - int(.05 * SR))) * .5, hx * .7), t0, .30 + hr); add(X, st(nm(boom(.25, 120, 60)) * fade(int(.25 * SR), .002, .15)), t0, .22)
# whooshes on camera moves, risers, drop
for t0, d, g, p_ in [(2.95, 1.0, .34, 0), (3.74, .5, .3, .3), (7.6, .4, .24, -.4), (9.95, .5, .26, .3), (12.75, .5, .26, -.3), (20.9, 1.0, .25, 0), (24.4, 1.0, .25, 0)]: add(X, st(noise_sweep(d, 250, 5500), p_), t0 - d, g); add(X, st(noise_sweep(.5, 4500, 250, False), -p_), t0, g * .7)
add(X, st(nm(boom())), 0.0, .5); add(X, st(nm(boom(2., 75, 28))), 3.74, .6); add(X, st(nm(boom(1.6, 65, 30))), 7.48, .4); add(X, st(nm(boom(3., 55, 24))), 12.46, .45)
ris = noise_sweep(3.2, 150, 7500); tt = np.arange(len(ris)) / SR; ton = np.sin(2 * np.pi * np.cumsum(50 * 2 ** (2.2 * (tt / 3.2) ** 2)) / SR) * (tt / 3.2) ** 2; add(X, st(ris) * .40 + st(lowpass(nm(ton), 900)) * .2, DROP - .12 - 3.2)
add(X, st(nm(boom(4.0, 100, 22))), DROP, 1.0); add(X, st(noise_sweep(2.0, 7000, 110, False)), DROP, .38)
add(X, st(nm(boom(3.0, 70, 26))), 20.56, .5)
t = np.arange(int(5.8 * SR)) / SR; drone = lowpass(np.sign(np.sin(2 * np.pi * 36.7 * t)) + np.sign(np.sin(2 * np.pi * 36.95 * t)), 160) * fade(len(t), 1.2, .4) * (1 + .4 * np.sin(2 * np.pi * .7 * t)); add(X, st(nm(drone)), 20.6, .26)
add(X, st(nm(noise_sweep(1.6, 150, 7500))), 26.22 - 1.6, .40)
X[int(26.28 * SR):] = 0; M[int(26.28 * SR):] = 0
X[int((DROP - .12) * SR):int(DROP * SR)] = 0; M[int((DROP - .12) * SR):int(DROP * SR)] = 0
# voice: short dark reverb, ducks the music
V = np.zeros(N); loc = []
for i, (t0, s) in enumerate(LINES):
    x, _ = sf.read(WK / f"c{i}.wav"); x = x * .16 / np.sqrt((x ** 2).mean()); add(V, x, t0); loc.append(len(x) / SR)
t = np.arange(int(1.6 * SR)) / SR; wet = np.zeros((N, 2))
for ch in range(2):
    ir = lowpass(np.random.default_rng(ch).normal(0, 1, len(t)), 3200) * np.exp(-t * 4.2); ir /= np.sqrt((ir ** 2).sum()); L = 1 << int(np.ceil(np.log2(N + len(ir)))); wet[:, ch] = np.fft.irfft(np.fft.rfft(V, L) * np.fft.rfft(ir, L), L)[:N]
wet[int((DROP - .12) * SR):int(DROP * SR)] *= .3
env = np.convolve(np.abs(V), np.ones(4800) / 4800, "same"); gate = np.convolve((env > .02).astype(float), np.hanning(14400) / np.hanning(14400).sum(), "same"); duck = 10 ** (-8 * gate / 20)
mix = M * 1.0 * duck[:, None] + X * .55 * (10 ** (-6.5 * gate / 20))[:, None] + np.stack([V, V], 1) * 1.15 + wet * .13
mix = np.tanh(mix * 1.05); sf.write(WK / "premaster.wav", mix.astype(np.float32), SR)
r = subprocess.run(["ffmpeg", "-i", str(WK / "premaster.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; q = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
g = -14 - float(q["input_i"])
sv.sh("ffmpeg", "-y", "-i", str(WK / "premaster.wav"), "-af", f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=false,aresample={SR}", str(WK / "master.wav"))
r2 = lambda a, b, y: 20 * np.log10(np.sqrt((y[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9)
for i, ((t0, s), d) in enumerate(zip(LINES, loc)): print(f"line {i} {t0:.2f}-{t0 + d:.2f}  voice {r2(t0, t0 + d, V * 1.15):.1f} dB vs bed {r2(t0, t0 + d, (M * 1.0 * duck[:, None] + X * .55).mean(1)):.1f} dB")
# captions
BLU, RED, WHT, AMB = r"{\c&HFFE08A&}", r"{\c&H3A50FF&}", r"{\c&HF2F2F2&}", r"{\c&H3AB0FF&}"
HOT = {"jupiter": AMB, "wind": AMB, "hail": BLU, "softballs": BLU, "sunlight": AMB, "dies": RED, "ground": RED, "no": RED, "hotter": RED, "liquid": AMB, "metal": AMB, "falling": AMB}
CH = [[3, 3, 3], [3, 3, 2], [2, 4], [1, 2, 2], [3, 3], [2, 2], [3, 2, 2], [2, 3, 2], [2, 2]]
A = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "", "[V4+ Styles]", "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Alignment,MarginL,MarginR,MarginV,BorderStyle,Outline,Shadow,Spacing",
     "Style: Cap,DejaVu Sans,80,&H00F2F2F2,&H00000000,&H96000000,1,5,70,70,0,1,5,2,1", "Style: Head,DejaVu Sans,32,&H30E8E8E8,&H60000000,&H96000000,1,8,90,90,250,1,2,0,8", "Style: Clk,DejaVu Sans,60,&H10F2F2F2,&H40000000,&H96000000,1,8,90,90,296,1,3,0,3", "", "[Events]", "Format: Layer,Start,End,Style,Text"]
at = sv.ass_t
for (t0, s), ws, ch in zip(LINES, WORDS, CH):
    ws = [w for w in ws if w[0]]; j = 0; script = s.replace('three hundred', '300').split(); assert len(ws) == len(script) == sum(ch), (s, ws, ch)
    for n in ch:
        k = ws[j:j + n]; e = ws[j + n][1] if j + n < len(ws) else k[-1][2] + .40
        big = s.startswith("There is no"); tx = " ".join((HOT.get(w.lower().strip(".,'"), "") or WHT) + w.upper().rstrip(".,") for w in script[j:j + n])
        A.append(f"Dialogue: 1,{at(t0 + k[0][1])},{at(t0 + e)},Cap,{{\\pos(540,1010)\\fad(40,40)\\fscx88\\fscy88\\blur0.6\\t(0,110,\\fscx{125 if big else 100}\\fscy{125 if big else 100})}}{tx}"); j += n
def depth(t): return float(np.interp(t, [2.9, 6.9, 9.6, 12.4, DROP], [0, 25, 50, 95, 150])) if t < DROP else 10 ** float(np.interp(t, [DROP, 20.5, 22.2, 26.2], [np.log10(150), np.log10(6000), np.log10(20000), np.log10(35000)]))
A.append(f"Dialogue: 0,{at(3.0)},{at(26.2)},Head,{{\\fad(250,80)}}DEPTH BELOW THE CLOUD TOPS")
k = 3.0
while k < 26.2:
    d = depth(k); v = int(d) if d < 1000 else int(round(d, -1) if d < 10000 else round(d, -2)); A.append(f"Dialogue: 0,{at(k)},{at(min(k + .1, 26.2))},Clk,{v:,} km"); k = round(k + .1, 2)
(WK / "caps.ass").write_text("\n".join(A), encoding="utf-8")
(ROOT / "output" / "ep037s_script.txt").write_text(" ".join(s for _, s in LINES), encoding="utf-8")
if (WK / "video.mp4").exists():
    sv.sh("ffmpeg", "-y", "-i", str(WK / "video.mp4"), "-i", str(WK / "master.wav"), "-vf", f"ass={ffpath(WK / 'caps.ass')}:fontsdir={ffpath(FONT_DIR)}", *[("20" if x == "22" else x) for x in QSV], "-movflags", "+faststart", "-c:a", "aac", "-b:a", "256k", "-t", str(26.28), str(OUT)); print("wrote", OUT)
