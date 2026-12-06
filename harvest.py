"""Stage 1: propose candidates from the Internet Archive. Edit GROUNDS."""
import json, urllib.parse, urllib.request, time
from common import connect, dedupe_key

GROUNDS = {  # ground name -> Archive query fragment (edit freely)
    "stargate": "collection:stargatefiles",
}
BASE = "https://archive.org/advancedsearch.php"
ROWS = 200

def fetch(q, page):
    params = [("q", q), ("rows", ROWS), ("page", page), ("output", "json")]
    params += [("fl[]", f) for f in ("identifier", "title", "creator", "year", "language")]
    url = BASE + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)["response"]["docs"]

def main(max_pages=5):
    db = connect()
    for ground, frag in GROUNDS.items():
        q = f"mediatype:texts AND {frag}" if frag.startswith("collection:") else f"mediatype:texts AND language:(eng OR English) AND date:[0001-01-01 TO 1929-12-31] AND {frag}"
        for page in range(1, max_pages + 1):
            docs = fetch(q, page)
            if not docs:
                break
            for d in docs:
                creator = d.get("creator"); creator = creator[0] if isinstance(creator, list) else creator
                title = d.get("title"); title = title[0] if isinstance(title, list) else title
                try: year = int(str(d.get("year", ""))[:4])
                except ValueError: year = None
                db.execute("INSERT OR IGNORE INTO books(identifier,title,creator,year,language,ground,dedupe_key) VALUES(?,?,?,?,?,?,?)",
                           (d["identifier"], title, creator, year, "eng", ground, dedupe_key(title, creator, d["identifier"])))
            db.commit()
            time.sleep(1)
        print(ground, "done")
    print(db.execute("SELECT status, COUNT(*) FROM books GROUP BY status").fetchall())

if __name__ == "__main__":
    main()
