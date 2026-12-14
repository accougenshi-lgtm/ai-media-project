"""EP037: swap real NASA photos in for the placeholder paintings on 24 of 27 chapters (owner visual direction 12-08).
Same approach as EP031's nasa_visuals.py. The narration is reused as rendered: run build.py first, then this. Resumable.
Chapters 1, 2 and 12 keep their paintings (a fingernail's pace, the plates under the bed, a star too faint to photograph).
python episodes/ep037_drifting_bed_sleep/nasa_visuals.py [stills]   ("stills" = only write the pngs)"""
import sys, pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT / "pipeline"), str(HERE)]
import sleep_engine as se, short_v2
from fonts import ffpath
Image.MAX_IMAGE_PIXELS = None
G = "GSFC_20171208_Archive_"
# chapter index: (NASA id, "fit" on black | "cover" | "feather" (soft-edged fit), target height for fit, brightness)
SHOTS = {0: (G + "e001587", "fit", 1700, .85),      # Settling In: the Americas at night (Black Marble)
         3: ("iss068e004262", "cover", 0, .75),      # corals: reefs off a coast, from the ISS
         4: ("iss069e003192", "cover", 0, .75),      # sea floor in the sky: the Himalaya and Everest
         5: ("iss040e080833", "cover", 0, .7),       # letting the clock run: sunrise over Earth's limb
         6: ("jsc2012e065057", "cover", 0, .6),      # a new north star: ISS star-trail composite
         7: ("iss069e005526", "cover", 0, .6),       # rain on the Sahara (gain .6: brighter failed the sleep luminance check): the Richat Structure
         8: ("sts060-06-037", "cover", 0, .9),       # waterfall that walks: Buffalo, Toronto, Niagara at night
         9: (G + "e000909", "cover", 0, .7),         # ice comes back: Thurston Island, Antarctica (IceBridge)
         10: ("iss074e0521637", "cover", 0, .8),     # stars come loose: the Milky Way over the airglow, from the ISS
         11: ("iss072e421839", "cover", 0, .75),     # island comes up for air: Hawaii's Big Island
         13: ("iss072e421838", "cover", 0, .8),      # Africa opens: Lake Turkana in the East African Rift
         14: ("PIA02786", "feather", 1150, .8),      # two cities: San Andreas Fault, Carrizo Plain (SRTM + Landsat)
         15: ("as11-40-5878", "feather", 1250, .8),  # the footprints: Apollo 11 bootprint
         16: ("PIA10368", "fit", 950, .8),           # a ring for Mars: Phobos (HiRISE, colour)
         17: ("iss074e0425752", "cover", 0, .75),    # the sea that becomes a mountain: Strait of Gibraltar
         18: (G + "e002130", "fit", 1000, .8),       # Australia sails north: Blue Marble 2007 East
         19: ("PIA14934", "fit", 1000, .85),         # the rings go home: Saturn backlit by the Sun (Cassini)
         20: ("as17-152-23272", "cover", 0, .85),    # an extra hour: Earthrise over the Moon (Apollo 17)
         21: (G + "e002131", "fit", 1000, .8),       # the Atlantic changes its mind: Blue Marble 2007 West
         22: (G + "e000678", "fit", 1000, .85),      # all one land: DSCOVR EPIC full Earth
         23: ("PIA13932", "cover", 0, .7),           # once around the galaxy: Milky Way centre (Spitzer)
         24: ("iss039e009160", "cover", 0, .85),     # the way back: night Earth with the Moon on the limb
         25: ("iss072e147691", "cover", 0, .85),     # breathing with the land: aurora and airglow from the ISS
         26: (G + "e001593", "cover", 0, .8)}         # a quarter of a hair, again: city lights at night
WORK = ROOT / "output/ep037_drifting_bed_sleep"

def still(i):
    nid, mode, h, gain = SHOTS[i]; im = Image.open(short_v2.nasa(nid)).convert("RGB"); W, H = se.OW, se.OH
    k = max(W / im.width, H / im.height) if mode == "cover" else h / im.height
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    bg = Image.new("RGB", (W, H)); m = Image.new("L", im.size, 255)
    if mode == "feather":   # soft edges for rectangular frames on black
        m = Image.new("L", im.size); m.paste(255, (110, 110, im.width - 110, im.height - 110)); m = m.filter(ImageFilter.GaussianBlur(50))
    bg.paste(im, ((W - im.width) // 2, (H - im.height) // 2), m)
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
        print(f"DONE total {se.build(HERE / 'script.md', build.VISUALS, ROOT / 'output/ep037_drifting_bed_sleep.mp4')/60:.1f} min")
