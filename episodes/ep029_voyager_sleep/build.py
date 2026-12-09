"""EP029 (long-form, sleep): Voyager's journey. Run: python episodes/ep029_voyager_sleep/build.py
Chapters are rendered one at a time and cached (resumable after a restart)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import sleep_engine
sleep_engine.PARA_PAUSE = 3.8
sleep_engine.VOICE = "dark_sleep"
# one painting per chapter (25 chapters); seeds differ per chapter so repeats vary
VISUALS = ["earth_moon", "deepfield", "earth_moon", "nebula", "deepfield", "jupiter", "jupiter", "saturn",
           "saturn", "deepfield", "icegiant", "icegiant", "crescent", "earth_moon", "deepfield", "sun",
           "nebula", "galaxy", "deepfield", "earth_moon", "nebula", "sun", "galaxy", "deepfield", "galaxy"]
if __name__ == "__main__":
    total = sleep_engine.build(HERE / "script.md", VISUALS, ROOT / "output/ep029_voyager_sleep.mp4")
    print(f"DONE total {total/60:.1f} min")
