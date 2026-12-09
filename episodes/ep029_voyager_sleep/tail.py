"""EP029: append a slow-fade ambient tail (no narration) so the sleep video runs past 60 min.
Run after build.py: python episodes/ep029_voyager_sleep/tail.py [seconds]  -> output/ep029_final.mp4"""
import sys, pathlib, subprocess
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import sleep_engine as se
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 200.0
work = ROOT / "output/ep029_voyager_sleep"; main = ROOT / "output/ep029_voyager_sleep.mp4"; out = ROOT / "output/ep029_final.mp4"
png = work / "tail.png"; se.paint("galaxy", seed=999).save(png)
pad = work / "tail_pad.wav"; se.ambient_pad(str(pad), DUR + 1)
tail = work / "tail.mp4"
vf = (f"crop={se.CW}:{se.CH}:x='(iw-{se.CW})/2*(1-t/{DUR:.1f})':y='(ih-{se.CH})/2+40*sin(t/40)',"
      f"fade=t=in:st=0:d=3,fade=t=out:st={DUR-60:.1f}:d=58")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(se.FPS), "-i", str(png), "-i", str(pad),
                "-vf", vf, "-af", f"volume=0.55,afade=t=out:st={DUR-90:.1f}:d=88,aresample=48000", "-t", f"{DUR:.1f}",
                *se.QSV, "-r", str(se.FPS), "-c:a", "aac", "-b:a", "160k", "-ar", "48000", str(tail)], check=True)
lst = work / "final_parts.txt"
lst.write_text(f"file '{main.as_posix()}'\nfile '{tail.as_posix()}'\n", encoding="utf-8")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)], check=True)
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out)],
                         capture_output=True, text=True).stdout)
print(f"{out} {d/60:.1f} min")
