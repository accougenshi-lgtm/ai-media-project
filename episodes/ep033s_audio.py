"""EP033s: narration placement, music edit, sound design, captions, final mux.  python episodes/ep033s_audio.py [vo]"""
import sys, pathlib, subprocess, json, re, numpy as np, soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / "pipeline"), str(ROOT / "episodes")]
from ep033s_fall_in import WK, OUT, DUR, DROP, CUT, clock, QSV, ffpath, FONT_DIR
import short_v2 as sv
SR = 48000; N = int(DUR * SR); T = np.arange(N) / SR; rng = np.random.default_rng(3)
LINES = [(0.10, "Fall into this black hole, and you won't feel a thing."),
         (3.15, "But your friends would see you slow down, turn red, and freeze."),
         (7.05, "They'd never see you go in."),
         (9.45, "But you kept falling."),
         (15.5, "And now, every way out leads deeper in."),
         (18.2, "Because in here, the center isn't a place."),
         (20.85, "It's your future.")]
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
# music edit: bars 8-14.5 s (brass hit, then hush) | 16 s.. (strings climb) with the orchestra's own drop (24.0 s) landing on DROP
m, _ = sf.read(ROOT / "assets/cache/evil-approach.wav", always_2d=True); M = np.zeros((N, 2)); sl = lambda a, b: m[int(a * SR):int(b * SR)].copy()
def add(buf, x, at, g=1.0):
    s = max(0, int(at * SR)); x = x[:max(0, len(buf) - s)]; buf[s:s + len(x)] += x * g
a = sl(8.0, 14.6); a *= fade(len(a), .01, .6)[:, None]; add(M, a, 0)
b = sl(16.0, 23.86); b *= fade(len(b), .6, .01)[:, None]; add(M, b, 6.0, 2.8)          # the hush is very quiet: lift it
c = sl(24.0, 24.0 + CUT - DROP); c *= fade(len(c), .004, .02)[:, None]; add(M, c, DROP)
tail = lowpass(sl(24 + CUT - DROP, 24 + DUR - DROP), 500); tail *= np.linspace(.5, 0, len(tail))[:, None]; add(M, tail, CUT)
# sound design
X = np.zeros((N, 2)); st = lambda x, p=0.: np.stack([x * (1 - max(0, p)), x * (1 + min(0, p))], 1)
def boom(d=2.2, f0=70, f1=27): t = np.arange(int(d * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-t * 9); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.1) + lowpass(rng.normal(0, 1, len(t)), 180) * np.exp(-t * 9) * 2.0
def noise_sweep(d, f0, f1, up=True):
    n = int(d * SR); out = np.zeros(n); w = rng.normal(0, 1, n + SR); k = 24; L = n // k * 2; hop = n // k
    for j in range(k):
        fc = f0 * (f1 / f0) ** (j / k); x = lowpass(w[j * hop:j * hop + L], fc) * np.hanning(L); e = min(n, j * hop + L); out[j * hop:e] += x[:e - j * hop]
    u = np.linspace(0, 1, n); return out / np.abs(out).max() * (u ** 2.2 if up else (1 - u) ** 1.6)
nm = lambda x: x / np.abs(x).max()
add(X, st(nm(boom())), 0.0, .42)
add(X, st(noise_sweep(1.0, 300, 3500), -.3), 2.05, .13); add(X, st(noise_sweep(.5, 4000, 300, False), .3), 3.0, .12)
add(X, st(nm(boom(2.6, 60, 25))), 6.2, .50)
t_, gap = 9.2, .95                                                                         # heartbeat that speeds up towards the edge
while t_ < 13.5:
    hb = nm(boom(.35, 75, 42)) * fade(int(.35 * SR), .004, .2); add(X, st(hb), t_, .34 * (.6 + .4 * (t_ - 9) / 5)); add(X, st(hb), t_ + .17, .2); t_ += gap; gap = max(.42, gap * .86)
ris = noise_sweep(4.3, 150, 7000); tt = np.arange(len(ris)) / SR; ton = np.sin(2 * np.pi * np.cumsum(55 * 2 ** (2 * (tt / 4.3) ** 2)) / SR) * (tt / 4.3) ** 2
add(X, st(ris) * .46 + st(lowpass(nm(ton), 900)) * .16, DROP - .12 - 4.3)
add(X, st(nm(boom(3.6, 95, 23))), DROP, .85); add(X, st(noise_sweep(1.8, 6000, 120, False)), DROP, .30)
add(X, st(nm(noise_sweep(1.35, 200, 6000))), CUT - 1.35, .26); add(X, st(nm(boom(.5, 60, 30)) * fade(int(.5 * SR), .003, .3)), CUT, .5)
X[int((DROP - .12) * SR):int(DROP * SR)] = 0; M[int((DROP - .12) * SR):int(DROP * SR)] = 0  # dead silence before the drop
# voice: short dark reverb, ducks the music
V = np.zeros(N); loc = []
for i, (t0, s) in enumerate(LINES):
    x, _ = sf.read(WK / f"c{i}.wav"); x = x * .16 / np.sqrt((x ** 2).mean()); add(V, x, t0); loc.append(len(x) / SR)
t = np.arange(int(1.6 * SR)) / SR; wet = np.zeros((N, 2))
for ch in range(2):
    ir = lowpass(np.random.default_rng(ch).normal(0, 1, len(t)), 3200) * np.exp(-t * 4.2); ir /= np.sqrt((ir ** 2).sum()); L = 1 << int(np.ceil(np.log2(N + len(ir)))); wet[:, ch] = np.fft.irfft(np.fft.rfft(V, L) * np.fft.rfft(ir, L), L)[:N]
wet[int((DROP - .12) * SR):int(DROP * SR)] *= .3
env = np.convolve(np.abs(V), np.ones(4800) / 4800, "same"); gate = np.convolve((env > .02).astype(float), np.hanning(14400) / np.hanning(14400).sum(), "same"); duck = 10 ** (-5.5 * gate / 20)
mix = M * 1.0 * duck[:, None] + X * .55 * (10 ** (-3.5 * gate / 20))[:, None] + np.stack([V, V], 1) * 1.15 + wet * .13
mix = np.tanh(mix * 1.05); sf.write(WK / "premaster.wav", mix.astype(np.float32), SR)
r = subprocess.run(["ffmpeg", "-i", str(WK / "premaster.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; q = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
g = -14 - float(q["input_i"])
sv.sh("ffmpeg", "-y", "-i", str(WK / "premaster.wav"), "-af", f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=false,aresample={SR}", str(WK / "master.wav"))
r2 = lambda a, b, y: 20 * np.log10(np.sqrt((y[int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9)
for i, ((t0, s), d) in enumerate(zip(LINES, loc)): print(f"line {i} {t0:.2f}-{t0 + d:.2f}  voice {r2(t0, t0 + d, V * 1.15):.1f} dB vs bed {r2(t0, t0 + d, (M * 1.0 * duck[:, None] + X * .55).mean(1)):.1f} dB")
# captions: short chunks, one accent word
AMB, RED, WHT = r"{\c&H3AB0FF&}", r"{\c&H3030FF&}", r"{\c&HF2F2F2&}"; ICE = r"{\c&HFFE08A&}"; HOT = {"black": AMB, "hole": AMB, "red": RED, "freeze": ICE, "falling": AMB, "deeper": AMB, "in": "", "future": AMB}
CH = [[3, 2, 3, 3], [3, 3, 2, 2, 2], [3, 3], [2, 2], [2, 3, 3], [3, 2, 3], [3]]
A = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "", "[V4+ Styles]", "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Alignment,MarginL,MarginR,MarginV,BorderStyle,Outline,Shadow,Spacing",
     "Style: Cap,DejaVu Sans,80,&H00F2F2F2,&H00000000,&H96000000,1,2,70,120,520,1,5,2,1", "Style: Head,DejaVu Sans,38,&H00E8E8E8,&H00000000,&H96000000,1,8,90,90,230,1,2,0,10", "Style: Clk,DejaVu Sans,84,&H003AB0FF,&H00000000,&H96000000,1,8,90,90,285,1,3,0,4", "", "[Events]", "Format: Layer,Start,End,Style,Text"]
at = sv.ass_t
for (t0, s), ws, ch in zip(LINES, WORDS, CH):
    ws = [w for w in ws if w[0]]; j = 0; script = s.split(); assert len(ws) == len(script) == sum(ch), (s, ws, ch)
    for n in ch:
        k = ws[j:j + n]; e = ws[j + n][1] if j + n < len(ws) else k[-1][2] + .35
        tx = " ".join((HOT.get(w.lower().strip(".,'"), "") or WHT) + w.upper().rstrip(".,") for w in script[j:j + n])
        A.append(f"Dialogue: 1,{at(t0 + k[0][1])},{at(t0 + e)},Cap,{{\\fad(50,40)\\fscx88\\fscy88\\blur0.6\\t(0,110,\\fscx100\\fscy100)}}{tx}"); j += n
for a_, b_, h in [(3.1, 8.95, "WHAT THEY SEE"), (9.1, 13.85, "WHAT YOU SEE"), (15.3, 22.15, "TIME YOU HAVE LEFT")]: A.append(f"Dialogue: 0,{at(a_)},{at(b_)},Head,{{\\fad(200,80)}}{h}")
k = 15.3
while k < 22.15:
    c_ = clock(k); A.append(f"Dialogue: 0,{at(k)},{at(min(k + .1, 22.15))},Clk,{int(c_ // 3600):02}:{int(c_ % 3600 // 60):02}:{int(c_ % 60):02}"); k = round(k + .1, 2)
(WK / "caps.ass").write_text("\n".join(A), encoding="utf-8")
(ROOT / "output" / "ep033s_script.txt").write_text(" ".join(s for _, s in LINES), encoding="utf-8")
if (WK / "video.mp4").exists():
    sv.sh("ffmpeg", "-y", "-i", str(WK / "video.mp4"), "-i", str(WK / "master.wav"), "-vf", f"ass={ffpath(WK / 'caps.ass')}:fontsdir={ffpath(FONT_DIR)}", *[("20" if x == "22" else x) for x in QSV], "-movflags", "+faststart", "-c:a", "aac", "-b:a", "256k", "-t", str(DUR), str(OUT)); print("wrote", OUT)
