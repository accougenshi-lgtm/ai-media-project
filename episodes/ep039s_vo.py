"""EP039s narration: render each line with the channel voice and word timings (faster-whisper).
python episodes/ep039s_vo.py   -> output/ep039s/c{i}.wav + words.json (used by ep039s_audio.py)"""
import sys, pathlib, json
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT / "pipeline"))
import short_v2 as sv
WK = ROOT / "output" / "ep039s"; SR = 48000
LINES = ["Earth is a cube now. You're on the beach.",
         "Each face holds its own round sea, eighty-five kilometres deep.",
         "The ground is perfectly flat. But it feels uphill.",
         "Gravity pulls you back toward the middle.",
         "Sixty-five kilometres in, the air is as thin as on top of Everest.",
         "Keep walking. The sky goes black.",
         "Six hundred kilometres in, you just walked into space.",
         "And the edge is still three thousand kilometres away.",
         "Real planets can't do this. That much rock crushes itself round."]
if __name__ == "__main__":
    from voice_fx import render
    WK.mkdir(parents=True, exist_ok=True); meta = []
    for i, s in enumerate(LINES):
        w, c = WK / f"b{i}.wav", WK / f"c{i}.wav"; render("dark", s, str(w), seed=i)
        sv.sh("ffmpeg", "-y", "-i", str(w), "-af", "silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse,atempo=1.04,highpass=f=80,treble=g=2:f=8000", "-ar", str(SR), "-ac", "1", str(c))
        al, d = sv.align(c, [dict(text=s)]); meta.append(dict(d=d, words=[(a, float(b), float(e)) for a, b, e in al[0]["words"]])); print(i, round(d, 2), [x[0] for x in meta[-1]["words"]], flush=True)
    json.dump(meta, open(WK / "words.json", "w"), indent=0)
