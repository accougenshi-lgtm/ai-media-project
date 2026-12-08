"""Watch a video and write a study note: transcript, hook, pacing (scene cuts), loudness, contact sheet.
  python3 pipeline/study_video.py <file.mp4 | URL> <slug> ["what to look for"]
YouTube URLs are watched by Gemini (key injected by the environment's network proxy; free tier, public videos only).
Other URLs are fetched with yt-dlp (works only for hosts the environment allows).
Output: research/studies/<slug>.md + research/studies/<slug>_sheet.jpg. The media itself is not committed."""
import sys, re, json, subprocess, pathlib, tempfile, datetime
import soundfile as sf
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "research" / "studies"

GEMINI = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODELS = ["gemini-3.5-flash", "gemini-flash-latest", "gemini-3.8-flash"]   # first that answers wins (503 = busy)
ASK = ("Watch this whole video. Use markdown with these sections. 1) Hook: exactly what is shown and said in the first 3 seconds. "
       "2) Structure: timestamped beats. 3) Pacing: approximate number of visual cuts and the longest shot. "
       "4) Visual style and on-screen text. 5) Audio: voice style, music, sound effects. 6) Retention tricks (open loops, reveals, loops). "
       "7) The title/topic angle and why it likely works. Only describe what you actually see and hear; say 'unclear' rather than guess.")

def gemini_watch(url, focus=""):
    import urllib.request, urllib.error
    q = ASK + (f" Extra focus: {focus}" if focus else "")
    body = {"messages": [{"role": "user", "content": [{"type": "text", "text": q}, {"type": "image_url", "image_url": {"url": url}}]}]}
    for m in MODELS:
        req = urllib.request.Request(GEMINI, json.dumps({**body, "model": m}).encode(),
                                     {"Content-Type": "application/json", "Authorization": "Bearer proxy-injected"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r: return m, json.load(r)["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503, 404): continue
            raise
    sys.exit("all Gemini models busy or unavailable; try later")

def study_youtube(url, slug, focus=""):
    OUT.mkdir(parents=True, exist_ok=True)
    m, txt = gemini_watch(url, focus)
    p = OUT / f"{slug}.md"
    p.write_text(f"# Study: {slug}\nSource: {url} · watched by {m} (Gemini) on {datetime.date.today()}\n"
                 f"{'Focus: ' + focus if focus else ''}\n\n> Gemini's description is research input, not a source: verify anything before it goes in a script.\n\n"
                 f"{txt}\n\n## Takeaways for our channel\n- \n", encoding="utf-8")
    print(p)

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
    p = OUT / f"{slug}.md"; p.write_text("\n".join(l for l in md if l is not None) + "\n", encoding="utf-8"); print(p)

if __name__ == "__main__":
    a = sys.argv[1:]; focus = a[2] if len(a) > 2 else ""
    if re.match(r"https?://(www\.|m\.)?(youtube\.com|youtu\.be)/", a[0]): study_youtube(a[0], a[1], focus)
    else: study(a[0], a[1], focus)
