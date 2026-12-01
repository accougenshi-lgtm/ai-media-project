"""EP009 (long-form, sleep): Exoplanets. Run: python episodes/ep009_exoplanets_sleep/build.py
Chapters are rendered one at a time and cached (resumable after a container restart)."""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import sleep_engine
sleep_engine.PARA_PAUSE = 2.4
VISUALS = ["nebula", "deepfield", "jupiter", "sun", "saturn", "sun", "nebula",
           "mars", "deepfield", "icegiant", "galaxy", "nebula", "horizon"]
if __name__ == "__main__":
    total = sleep_engine.build(HERE / "script.md", VISUALS, ROOT / "output/ep009_exoplanets_sleep.mp4")
    print(f"DONE total {total/60:.1f} min")
