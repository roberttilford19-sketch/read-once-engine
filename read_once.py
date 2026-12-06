"""Stages 2-4: screen, read once, index. Safe to re-run (resumes)."""
import urllib.request, urllib.error, re, time, sys
from common import connect, normalise

CHUNK = 1500            # target characters per passage
MIN_CHARS = 5000        # shorter than this = not a usable book
MIN_OCR = 0.60          # share of plausible words below which a scan is flagged

def get_text(ident):
    url = f"https://archive.org/download/{ident}/{ident}_djvu.txt"
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read().decode("utf-8", errors="replace")

def ocr_score(text):
    words = re.findall(r"[A-Za-z]+", text[:200000])
    if not words: return 0.0
    ok = sum(1 for w in words if len(w) > 1 and re.search(r"[aeiouy]", w.lower()) and not re.search(r"(.)\1\1", w))
    return ok / len(words)

def chunks(text):
    pos, buf, start = 0, [], 0
    for para in re.split(r"\n\s*\n", text):
        if not buf: start = text.find(para, pos)
        buf.append(para); pos = max(pos, start)
        if sum(map(len, buf)) >= CHUNK:
            yield start, "\n\n".join(buf).strip(); buf = []
    if buf: yield start, "\n\n".join(buf).strip()

def screen_duplicates(db):
    """Rule 1: a book is only read if it passed the Screen. Keep the first of each key."""
    seen = set(r[0] for r in db.execute("SELECT dedupe_key FROM books WHERE status IN ('cleared','indexed')"))
    for ident, key in db.execute("SELECT identifier, dedupe_key FROM books WHERE status='candidate' ORDER BY identifier").fetchall():
        if key in seen:
            db.execute("UPDATE books SET status='duplicate' WHERE identifier=?", (ident,))
        else:
            seen.add(key)
            db.execute("UPDATE books SET status='cleared' WHERE identifier=?", (ident,))
    db.commit()

def read_and_index(db, limit=None):
    todo = db.execute("SELECT identifier FROM books WHERE status='cleared'").fetchall()[:limit]
    for (ident,) in todo:
        try:
            text = get_text(ident)
        except urllib.error.HTTPError as e:
            status = "restricted" if e.code in (401, 403) else "no_text" if e.code == 404 else "dead"
            db.execute("UPDATE books SET status=?, note=? WHERE identifier=?", (status, str(e), ident)); db.commit(); continue
        except Exception as e:
            db.execute("UPDATE books SET status='dead', note=? WHERE identifier=?", (str(e), ident)); db.commit(); continue
        if len(text) < MIN_CHARS:
            db.execute("UPDATE books SET status='no_text', n_chars=? WHERE identifier=?", (len(text), ident)); db.commit(); continue
        score = ocr_score(text)
        for seq, (off, chunk) in enumerate(chunks(text)):
            cur = db.execute("INSERT INTO passages(identifier,seq,char_offset,text) VALUES(?,?,?,?)", (ident, seq, off, chunk))
            db.execute("INSERT INTO fts(rowid,text,norm) VALUES(?,?,?)", (cur.lastrowid, chunk, normalise(chunk)))
        note = "LOW OCR QUALITY" if score < MIN_OCR else None
        db.execute("UPDATE books SET status='indexed', ocr_score=?, n_chars=?, note=? WHERE identifier=?", (score, len(text), note, ident))
        db.commit(); print("indexed", ident, round(score, 2)); time.sleep(1)

if __name__ == "__main__":
    db = connect()
    screen_duplicates(db)
    read_and_index(db, int(sys.argv[1]) if len(sys.argv) > 1 else None)
    print("LEDGER:", db.execute("SELECT status, COUNT(*) FROM books GROUP BY status").fetchall())
