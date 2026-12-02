"""Watch a video and write a study note: transcript, hook, pacing (scene cuts), loudness, contact sheet.
  python3 pipeline/study_video.py <file.mp4 | URL> <slug> ["what to look for"]
URL inputs are fetched with yt-dlp (works only for hosts the environment allows).
Output: research/studies/<slug>.md + research/studies/<slug>_sheet.jpg. The media itself is not committed."""
import sys, re, json, subprocess, pathlib, tempfile, datetime
import soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "research" / "studies"

def run(*a): return subprocess.run(a, capture_output=True, text=True)

def fetch(src, tmp):
    if re.match(r"https?://", src):
        r = run("yt-dlp", "-q", "-f", "mp4/best", "-o", str(tmp / "v.%(ext)s"), src)
        files = list(tmp.glob("v.*"))
        if not files: sys.exit(f"download failed: {r.stderr[-400:]}")
        return files[0]
    return pathlib.Path(src)

def study(src, slug, focus=""):
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    f = fetch(src, tmp)
    meta = json.loads(run("ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height", "-of", "json", str(f)).stdout)
    dur = float(meta["format"]["duration"]); st = [s for s in meta["streams"] if s.get("width")][0]
    cuts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", run("ffmpeg", "-i", str(f), "-vf", "select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-").stderr)]
    lufs = re.findall(r"I:\s+(-?[0-9.]+) LUFS", run("ffmpeg", "-i", str(f), "-af", "ebur128", "-f", "null", "-").stderr)
    n = 24; step = max(dur / n, 0.5)
    run("ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-vf", f"fps=1/{step:.2f},scale=256:-1,tile=6x4", "-frames:v", "1", "-q:v", "4", str(OUT / f"{slug}_sheet.jpg"))
    run("ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-ac", "1", "-ar", "16000", str(tmp / "a.wav"))
    from faster_whisper import WhisperModel
    a, _ = sf.read(tmp / "a.wav", dtype="float32")
    segs = list(WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(a, beam_size=5)[0])
    words = sum(len(s.text.split()) for s in segs); speech = sum(s.end - s.start for s in segs) or 1
    hook = " ".join(s.text.strip() for s in segs if s.start < 5)
    gaps = [b - a for a, b in zip([0] + cuts, cuts + [dur])]
    md = [f"# Study: {slug}", f"Source: {src if src.startswith('http') else 'owner-supplied file'} · studied {datetime.date.today()}",
          f"Focus: {focus}" if focus else "", "",
          "## Measurements (computed, not estimated)",
          f"- Duration {dur:.1f} s · {st['width']}x{st['height']} ({'vertical' if st['height'] > st['width'] else 'horizontal'})",
          f"- Scene cuts: {len(cuts)} → one every {dur / (len(cuts) + 1):.1f} s on average; longest unbroken shot {max(gaps):.1f} s",
          f"- First cut at {cuts[0]:.1f} s" if cuts else "- No hard cuts detected",
          f"- Speech: {words} words, {words / speech * 60:.0f} wpm while talking",
          f"- Integrated loudness: {lufs[-1] if lufs else '?'} LUFS",
          f"- Hook (first 5 s): \"{hook}\"", "",
          f"## Contact sheet\n![sheet]({slug}_sheet.jpg)", "",
          "## Transcript", *[f"- `{s.start:5.1f}` {s.text.strip()}" for s in segs], "",
          "## Takeaways (fill in after watching the sheet)", "- "]
    p = OUT / f"{slug}.md"; p.write_text("\n".join(l for l in md if l is not None) + "\n"); print(p)

if __name__ == "__main__":
    study(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
