"""Shorts outliers in our niche, free via yt-dlp. Stores raw rows in research.db search_results (niche shorts_space).

  python pipeline/research_shorts.py     [max pages=110]; prints views / subs for Shorts uploaded in the last 60 days

Search results over-represent winners, so read this as "what can work", never as a hit rate.
Only videos of 3 min or less are kept; subs and upload date come from each video's own page.
"""
import datetime, json, pathlib, re, sqlite3, sys, time, urllib.parse, urllib.request
import yt_dlp
sys.stdout.reconfigure(encoding="utf-8")
DB = pathlib.Path(__file__).resolve().parent.parent / "research" / "research.db"
QUERIES = ["space shorts 2026", "space what if 2026", "space facts shorts", "what if earth shorts", "what if the moon", "black hole shorts", "planets shorts",
           "what if the sun", "universe scale shorts", "jupiter shorts", "saturn rings shorts", "mars shorts",
           "neutron star shorts", "how big is space", "speed of light shorts", "astronomy facts", "james webb shorts",
           "what would happen if you fell into"]
SHORTS_FILTER = "EgIQCQ%3D%3D"   # YouTube's "Type: Shorts"; its date filter is unreliable, so dates are checked per video
DAYS = 60

def views_of(text):
    m = re.match(r"([\d.,]+)\s*([KMB]?)", text or "")
    return int(float(m[1].replace(",", "")) * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m[2]]) if m else None   # None = could not read the count (never store it as 0)

def lockups(node):
    """yt-dlp skips Shorts cards in search results, so read them from the page's own JSON."""
    if isinstance(node, dict):
        if "shortsLockupViewModel" in node: yield node["shortsLockupViewModel"]
        else:
            for v in node.values(): yield from lockups(v)
    elif isinstance(node, list):
        for v in node: yield from lockups(v)

def search(q):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(q) + "&sp=" + SHORTS_FILTER
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US,en"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    out = []
    for k in lockups(json.loads(m[1])) if m else []:
        vid = json.dumps(k.get("onTap", {}))
        vid = re.search(r'"videoId": "([\w-]{11})"', vid)
        o = k.get("overlayMetadata", {})
        if vid: out.append({"id": vid[1], "title": o.get("primaryText", {}).get("content"),
                            "view_count": views_of(o.get("secondaryText", {}).get("content"))})
    return out

def main():
    now = datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds")
    c = sqlite3.connect(DB)
    seen = {}
    base = {"quiet": True, "no_warnings": True, "ignoreerrors": True}
    for q in QUERIES:
        es = search(q); time.sleep(1.5)
        for i, e in enumerate(es):
            c.execute("insert into search_results values (?,?,?,?,?,?,?,?,?,?,?)",
                      (now, "shorts_space", q, "shorts", i, e["id"], e["title"], None, None, e["view_count"], None))
            seen[e["id"]] = e
        c.commit(); print(f"{q}: {len(es)}", flush=True)
    cut = (datetime.date.today() - datetime.timedelta(days=DAYS)).strftime("%Y%m%d")
    top = sorted(seen.values(), key=lambda e: -(e.get("view_count") or 0))[:int(sys.argv[1]) if len(sys.argv) > 1 else 110]   # keep page loads low: 260 got this IP bot-checked on 2026-12-10
    rows = []
    with yt_dlp.YoutubeDL({**base, "skip_download": True, "ignore_no_formats_error": True}) as y:
        for e in top:
            d = y.extract_info(f"https://www.youtube.com/watch?v={e['id']}", download=False)
            if not d or (d.get("duration") or 999) > 180 or (d.get("upload_date") or "0") < cut: continue
            v, s = d.get("view_count") or 0, d.get("channel_follower_count") or 0
            rows.append((v / s if s else 0, v, s, d.get("upload_date"), d.get("duration"), e["id"], d.get("channel"), d["title"]))
    for r in sorted(rows, reverse=True):
        print(f"{r[0]:8.1f}x", *r[1:], sep=" | ")

if __name__ == "__main__":
    main()
