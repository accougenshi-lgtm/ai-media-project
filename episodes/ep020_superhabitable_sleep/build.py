"""EP020 (long-form, sleep): Planets Better Than Earth (superhabitable worlds). Run: python episodes/ep020_superhabitable_sleep/build.py
Chapters are rendered one at a time and cached (resumable after a container restart)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import sleep_engine
sleep_engine.PARA_PAUSE = 3.4
sleep_engine.VOICE = "dark_sleep"
# one painting per chapter (15 chapters)
VISUALS = ["deepfield", "earth_moon", "nebula", "sun", "galaxy", "horizon", "icegiant",
           "full", "deepfield", "nebula", "deepfield", "horizon", "earth_moon", "galaxy", "deepfield"]
if __name__ == "__main__":
    total = sleep_engine.build(HERE / "script.md", VISUALS, ROOT / "output/ep020_superhabitable_sleep.mp4")
    print(f"DONE total {total/60:.1f} min")
