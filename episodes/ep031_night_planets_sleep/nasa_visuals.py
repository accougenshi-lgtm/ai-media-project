"""EP031: swap real NASA photos in for the procedural paintings on 21 of 28 chapters (owner visual direction 12-08).
The narration is reused as rendered: run build.py first, then this. Resumable.
python episodes/ep031_night_planets_sleep/nasa_visuals.py [stills]   ("stills" = only write the pngs)"""
import sys, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT / "pipeline"), str(HERE)]
import sleep_engine as se, short_v2
from fonts import ffpath
Image.MAX_IMAGE_PIXELS = None
# chapter index: (NASA id, "fit" on black | "cover", target height for fit, brightness)
SHOTS = {3: ("iss073e0982823", "cover", 0, .5), 4: ("as11-44-6667", "fit", 900, .75), 5: ("PIA16853", "fit", 1000, .8),
         6: ("iss074e0521637", "cover", 0, .8), 7: ("PIA23791", "fit", 900, .75), 8: ("PIA00104", "fit", 900, .7),
         9: ("PIA19400", "cover", 0, .75), 10: ("PIA10368", "fit", 880, .75), 11: ("PIA07997", "bottom", 0, .75),
         13: ("PIA21913", "cover", 0, .75), 14: ("PIA04866", "fit", 950, .8), 15: ("PIA00583", "fit", 880, .75),
         16: ("PIA19048", "fit", 1000, .8), 17: ("PIA17172", "fit", 820, 1.0), 18: ("PIA11688", "cover", 0, .85),
         19: ("PIA06236", "cover", 0, .85), 20: ("PIA18182", "fit", 1000, .7), 21: ("PIA00044", "feather", 1250, .7),
         22: ("PIA01492", "fit", 950, .85), 23: ("PIA00317", "fit", 950, .75), 24: ("PIA21590", "cover", 0, .9)}
WORK = ROOT / "output/ep031_night_planets_sleep"

def still(i):
    nid, mode, h, gain = SHOTS[i]; im = Image.open(short_v2.nasa(nid)).convert("RGB"); W, H = se.OW, se.OH
    if nid == "PIA23791": im = im.crop((0, 0, round(im.width * .48), im.height))   # left half = natural-colour version
    k = max(W / im.width, H / im.height) if mode in ("cover", "bottom") else h / im.height
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    bg = Image.new("RGB", (W, H)); y = H - im.height if mode == "bottom" else (H - im.height) // 2
    m = Image.new("L", im.size, 255)
    if mode == "feather":   # soft edges for square frames
        m = Image.new("L", im.size); m.paste(255, (110, 110, im.width - 110, im.height - 110)); m = m.filter(ImageFilter.GaussianBlur(50))
    bg.paste(im, ((W - im.width) // 2, y), m)
    bg.point(lambda v: int(v * gain)).save(WORK / f"nasa{i:02}.png")

def video(i, title):
    old, out = WORK / f"ch{i:02}.mp4", WORK / f"ch{i:02}.nasa.part.mp4"; keep = WORK / f"ch{i:02}.painting.mp4"
    if keep.exists(): return
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(old)], capture_output=True, text=True).stdout)
    safe = title.replace("'", "’"); dx = 1 if i % 2 == 0 else -1; CW, CH = se.CW, se.CH
    vf = (f"crop={CW}:{CH}:x='(iw-{CW})/2+{dx}*(iw-{CW})/2*(2*t/{dur:.2f}-1)':y='(ih-{CH})/2+40*sin(t/40)',"
          f"drawtext=fontfile={ffpath(se.SERIF)}:text='{safe}':fontsize=64:fontcolor=white@0.85:shadowcolor=black@0.6:shadowx=2:shadowy=2:"
          f"x=(w-text_w)/2:y=h*0.80:alpha='if(lt(t,1),0,if(lt(t,3),(t-1)/2,if(lt(t,9),1,if(lt(t,11),(11-t)/2,0))))',"
          f"fade=t=in:st=0:d=2,fade=t=out:st={dur-2:.2f}:d=2")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(se.FPS), "-i", str(WORK / f"nasa{i:02}.png"), "-i", str(old),
                    "-map", "0:v", "-map", "1:a", "-vf", vf, "-t", f"{dur:.3f}", *se.QSV, "-r", str(se.FPS), "-c:a", "copy", str(out)], check=True)
    old.rename(keep); out.rename(old); print("swapped", i, title, flush=True)

if __name__ == "__main__":
    import re
    titles = re.findall(r"^## (.+)$", (HERE / "script.md").read_text(encoding="utf-8"), re.M)
    for i in SHOTS: still(i)
    if sys.argv[1:] != ["stills"]:
        with ThreadPoolExecutor(3) as ex: list(ex.map(lambda i: video(i, titles[i]), SHOTS))
        import build
        print(f"DONE total {se.build(HERE / 'script.md', build.VISUALS, ROOT / 'output/ep031_night_planets_sleep.mp4')/60:.1f} min")
