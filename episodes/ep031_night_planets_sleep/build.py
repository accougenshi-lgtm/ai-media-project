"""EP031 (long-form, sleep): one night on every planet. Run: python episodes/ep031_night_planets_sleep/build.py
Chapters are rendered one at a time and cached (resumable after a restart)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import sleep_engine
sleep_engine.PARA_PAUSE = 3.8
sleep_engine.VOICE = "dark_sleep"
# one painting per chapter (28 chapters), chosen to match the chapter's world
VISUALS = ["nebula", "eclipse", "earth_moon", "earth_moon", "closeup", "sun", "deepfield", "venus", "venus",
           "mars", "mars", "mars", "nebula", "gibbous", "jupiter", "jupiter", "deepfield", "saturn", "crescent",
           "saturn", "icegiant", "icegiant", "icegiant", "icegiant", "crescent", "galaxy", "deepfield", "horizon"]
if __name__ == "__main__":
    total = sleep_engine.build(HERE / "script.md", VISUALS, ROOT / "output/ep031_night_planets_sleep.mp4")
    print(f"DONE total {total/60:.1f} min")
