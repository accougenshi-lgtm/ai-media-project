"""Cross-platform font lookup + ffmpeg filter-path escaping (Linux container and Windows).
DejaVu is looked up in assets/fonts first (see pipeline/setup.ps1), then the usual system font folders."""
import os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT_DIR = ROOT / "assets" / "fonts"
_DIRS = [FONT_DIR, pathlib.Path("/usr/share/fonts/truetype/dejavu"),
         pathlib.Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts",
         pathlib.Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts"]

def font_path(name="DejaVuSans-Bold.ttf"):
    """Absolute path to a TTF by file name; raises with a fix hint if it is missing everywhere."""
    for d in _DIRS:
        p = d / name
        if p.is_file(): return str(p)
    raise FileNotFoundError(f"{name} not found in {[str(d) for d in _DIRS]}; run pipeline/setup.ps1 (Windows) or pipeline/setup.sh")

def ffpath(p):
    """Quote a file path for use inside an ffmpeg filter option (ass=, fontfile=, fontsdir=).
    Windows paths need forward slashes and an escaped drive colon: 'G\\:/dir with spaces/caps.ass'."""
    s = pathlib.Path(p).resolve().as_posix().replace("\\", "/").replace(":", "\\:")
    return f"'{s}'"
