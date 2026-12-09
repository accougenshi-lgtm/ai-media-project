"""Free per-video public counts for our channel via yt-dlp (no vidIQ credits).

  python pipeline/public_counts.py            # prints every public video, appends a snapshot to research/public_counts.csv
  python pipeline/public_counts.py --record   # also fills empty 24h/72h/7d checkpoints in research.db

--record only writes a checkpoint whose video is between 1.0x and 1.25x that age (24-30 h, 72-90 h, 168-210 h), so a
late number is never passed off as an early one. It never overwrites an existing (e.g. Studio) checkpoint.

Public views/likes only: no AVD, APV, subs or engaged views (those still need Studio).
likes/comments are blank when YouTube hides or omits them; blank is not zero.
Exact publish time comes from `timestamp`, so `age_h` is real, not the planner slot.
"""
import csv, datetime, pathlib, sqlite3, sys
import yt_dlp
sys.stdout.reconfigure(encoding="utf-8")
CH = "https://www.youtube.com/@ordersofsignificance"
OUT = pathlib.Path(__file__).resolve().parent.parent / "research" / "public_counts.csv"

def record(rows):
    c = sqlite3.connect(OUT.parent / "research.db")
    known = {r[0] for r in c.execute("select video_id from videos")}
    for at, _, vid, age, views, likes, comments, _, title in rows:
        if vid not in known: print("NOT IN videos TABLE:", vid, title); continue
        if age == "" or views is None: continue
        for cp, h in (("24h", 24), ("72h", 72), ("7d", 168)):
            if h <= age <= h * 1.25 and c.execute("insert or ignore into checks(video_id,checkpoint,fetched_at,views,likes,comments)"
                    " values (?,?,?,?,?,?)", (vid, cp, at, views, likes, comments)).rowcount:
                print(f"RECORDED {cp} {vid} views={views} at {age} h")
    c.commit()

def main():
    now = datetime.datetime.now(datetime.timezone.utc)
    rows = []
    with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "extract_flat": True}) as y:
        ids = [(k, e["id"]) for k in ("shorts", "videos")
               for e in y.extract_info(f"{CH}/{k}", download=False)["entries"]]
    with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True, "ignoreerrors": True,
                           "ignore_no_formats_error": True}) as y:
        for k, i in ids:
            d = y.extract_info(f"https://www.youtube.com/watch?v={i}", download=False)
            if not d:
                print("FAILED", i); continue
            ts = d.get("timestamp")
            age = round((now.timestamp() - ts) / 3600, 1) if ts else ""
            rows.append([now.isoformat(timespec="minutes"), k, i, age, d.get("view_count"), d.get("like_count"),
                         d.get("comment_count"), d.get("duration"), d["title"]])
    new = not OUT.exists()
    with OUT.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow("fetched_utc kind video_id age_h views likes comments length_s title".split())
        w.writerows(rows)
    for r in rows: print(*r[1:], sep=" | ")
    if "--record" in sys.argv: record(rows)

if __name__ == "__main__":
    main()
