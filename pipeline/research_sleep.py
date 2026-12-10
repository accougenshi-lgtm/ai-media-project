"""Sleep long-form outliers (>=20 min) via yt-dlp, free. Raw rows -> research.db search_results (niche sleep_space).
  python pipeline/research_sleep.py    # prints views/subs for recent long videos. Search over-represents winners.
"""
import concurrent.futures as cf, datetime, pathlib, sqlite3, sys, urllib.parse
import yt_dlp
sys.stdout.reconfigure(encoding="utf-8")
DB = pathlib.Path(__file__).resolve().parent.parent / "research" / "research.db"
QUERIES = ["fall asleep to space", "sleep documentary universe", "sleep science documentary", "what happens if space sleep",
           "boring science for sleep", "geology history of earth for sleep", "ocean deep documentary for sleep",
           "black hole sleep documentary", "dinosaurs to fall asleep to", "quiet science sleep"]
FILTERS = {"week": "EgQIAxAB", "month": "EgQIBBAB"}

def main():
    now = datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"); c = sqlite3.connect(DB, timeout=60); seen = {}
    flat = {"quiet": True, "no_warnings": True, "ignoreerrors": True, "extract_flat": True, "playlistend": 30}
    jobs = [(q, f) for q in QUERIES for f in FILTERS]
    def go(j):
        with yt_dlp.YoutubeDL(flat) as y:
            d = y.extract_info("https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(j[0]) + "&sp=" + FILTERS[j[1]], download=False)
        return j, [e for e in (d or {}).get("entries", []) if e and e.get("id")]
    with cf.ThreadPoolExecutor(4) as ex:
        for (q, f), es in ex.map(go, jobs):
            for i, e in enumerate(es):
                c.execute("insert into search_results values (?,?,?,?,?,?,?,?,?,?,?)", (now, "sleep_space", q, f, i, e["id"], e.get("title"),
                          e.get("channel"), e.get("channel_id"), e.get("view_count"), e.get("duration")))
                if (e.get("duration") or 0) >= 1200: seen[e["id"]] = e
            c.commit(); print(q, f, len(es), flush=True)
    top = sorted(seen.values(), key=lambda e: -(e.get("view_count") or 0))[:70]
    def full(e):
        with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "ignoreerrors": True, "skip_download": True, "ignore_no_formats_error": True}) as y:
            return y.extract_info("https://www.youtube.com/watch?v=" + e["id"], download=False)
    with cf.ThreadPoolExecutor(4) as ex: ds = [d for d in ex.map(full, top) if d]
    rows = sorted(ds, key=lambda d: -(d.get("view_count") or 0) / max(d.get("channel_follower_count") or 1, 1))
    print("fetched", now)
    for d in rows:
        s = d.get("channel_follower_count") or 0
        print(f"{(d.get('view_count') or 0)/max(s,1):7.1f}x", d.get("view_count"), s, d.get("upload_date"), f"{(d.get('duration') or 0)/3600:.1f}h", d["id"], d.get("channel"), d["title"], sep=" | ")

if __name__ == "__main__":
    main()
