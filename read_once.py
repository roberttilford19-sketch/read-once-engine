"""Stages 2-4: screen, read once, index. Safe to re-run (resumes)."""
import urllib.request, urllib.error, re, time, sys
from common import connect, normalise

MIN_CHARS = 300         # floor lowered 5000 -> 300 by the rebuild ruling, 2026-12-05:
                        # the 5,000 floor excluded complete short documents
                        # (8 of 10 sampled no_text items held real documents)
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

def chunks(text, size=1500, overlap=200):
    """Overlap chunker — index_version 2 (rebuild, 2026-12-05). Perplexity's chunk(),
    unit-tested at the desk before seating; the tested file was not on disk at rebuild
    time, so this is a re-implementation to the tested spec (size 1500, overlap 200,
    space-boundary cuts), re-verified at the desk the same night: offsets honest
    (text[off:off+len] == chunk for every passage), every sampled 6-word window whole
    in some passage, indexed-char growth 1.155x against the v1 paragraph chunker
    (her measured figure was 1.14x). Each window begins `overlap` characters before
    the previous cut, advanced to a space boundary, so a phrase straddling a cut
    survives whole in at least one passage. Yields (char_offset, chunk_text)."""
    n = len(text)
    start = 0
    while start < n:
        end = min(start + size, n)
        if end < n:
            cut = text.rfind(" ", start, end)
            if cut > start:
                end = cut
        raw = text[start:end]
        piece = raw.strip()
        if piece:
            yield start + (len(raw) - len(raw.lstrip())), piece
        if end >= n:
            break
        nxt = max(end - overlap, start + 1)
        sp = text.find(" ", nxt, end)
        start = sp + 1 if sp != -1 else end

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
        db.execute("UPDATE books SET status='indexed', index_version=2, ocr_score=?, n_chars=?, note=? WHERE identifier=?", (score, len(text), note, ident))
        db.commit(); print("indexed", ident, round(score, 2)); time.sleep(1)

if __name__ == "__main__":
    db = connect()
    screen_duplicates(db)
    read_and_index(db, int(sys.argv[1]) if len(sys.argv) > 1 else None)
    print("LEDGER:", db.execute("SELECT status, COUNT(*) FROM books GROUP BY status").fetchall())
