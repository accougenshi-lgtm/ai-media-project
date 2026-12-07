"""EP025 (long-form, sleep): The Far Side of the Moon. Run: python episodes/ep025_far_side_sleep/build.py
Chapters are rendered one at a time and cached (resumable after a container restart)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import sleep_engine
sleep_engine.PARA_PAUSE = 3.4
sleep_engine.VOICE = "dark_sleep"
# one painting per chapter (21 chapters)
VISUALS = ["gibbous", "blood", "full", "earth_moon", "crescent", "eclipse", "closeup", "earth_moon", "closeup",
           "gibbous", "horizon", "deepfield", "closeup", "crescent", "horizon", "closeup", "nebula",
           "deepfield", "galaxy", "earth_moon", "full"]
if __name__ == "__main__":
    total = sleep_engine.build(HERE / "script.md", VISUALS, ROOT / "output/ep025_far_side_sleep.mp4")
    print(f"DONE total {total/60:.1f} min")
