"""Stage 5: query the index. Usage:
  python search.py "king's evil"            ranked passages with addresses
  python search.py --quote "cheat the King of his Gold"   exact-phrase verifier
"""
import sys
from common import connect, normalise

def search(db, query, n=10, exact=False):
    nq = normalise(query)
    words = [w for w in "".join(c if c.isalnum() or c == " " else " " for c in nq).split() if w]
    if not words: return []
    match = '"' + " ".join(words) + '"' if exact else " OR ".join(words)
    sql = """SELECT p.identifier, b.title, b.year, p.seq, p.char_offset, snippet(fts, 1, '[', ']', ' ... ', 24), bm25(fts)
             FROM fts JOIN passages p ON p.id = fts.rowid JOIN books b ON b.identifier = p.identifier
             WHERE fts MATCH ? ORDER BY bm25(fts) LIMIT ?"""
    return db.execute(sql, ("norm:" + match, n)).fetchall()

def show(rows):
    if not rows: print("No hits. (OCR errors can hide a word; absence is not proof.)"); return
    for ident, title, year, seq, off, snip, score in rows:
        print(f"\n{title} ({year})  https://archive.org/details/{ident}  passage {seq}, char {off}, score {score:.2f}")
        print("  " + snip.replace("\n", " "))

if __name__ == "__main__":
    args = sys.argv[1:]
    exact = args and args[0] == "--quote"
    q = " ".join(args[1:] if exact else args)
    show(search(connect(), q, exact=bool(exact)))
