"""EP037 (long-form, sleep): the drifting bed, 250 million years. Run: python episodes/ep037_drifting_bed_sleep/build.py
Chapters are rendered one at a time and cached (resumable after a restart).
Paintings are placeholders: swap in real NASA photos per chapter afterwards, as EP031's nasa_visuals.py does."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import sleep_engine
sleep_engine.PARA_PAUSE = 3.8
sleep_engine.VOICE = "dark_sleep"
# one painting per chapter (27 chapters)
VISUALS = ["horizon", "earth_moon", "earth_moon", "crescent", "horizon", "horizon", "deepfield", "horizon", "earth_moon",
           "earth_moon", "deepfield", "horizon", "deepfield", "earth_moon", "horizon", "closeup", "mars", "earth_moon",
           "earth_moon", "saturn", "gibbous", "earth_moon", "earth_moon", "galaxy", "crescent", "horizon", "deepfield"]
if __name__ == "__main__":
    total = sleep_engine.build(HERE / "script.md", VISUALS, ROOT / "output/ep037_drifting_bed_sleep.mp4")
    print(f"DONE total {total/60:.1f} min")
