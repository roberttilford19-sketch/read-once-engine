"""One-off schema upgrade for overlapping passages.  Run once: python migrate_overlap.py
1) backs up finder.db  2) adds books.index_version  3) adds a unique (identifier, seq) index
4) sends old-style indexed books back to 'cleared' so read_once.py re-indexes them with overlap."""
import sqlite3, time
import common
from common import connect

backup = f"{common.DB}.backup-{time.strftime('%Y%m%d-%H%M%S')}"
src = sqlite3.connect(common.DB); dst = sqlite3.connect(backup)
src.backup(dst); dst.close(); src.close()
print("backup written:", backup)

db = connect()
cols = [r[1] for r in db.execute("PRAGMA table_info(books)")]
if "index_version" not in cols:
    db.execute("ALTER TABLE books ADD COLUMN index_version INTEGER DEFAULT 1")
    print("added books.index_version")

dups = db.execute("SELECT COUNT(*) FROM (SELECT 1 FROM passages GROUP BY identifier, seq HAVING COUNT(*) > 1)").fetchone()[0]
if dups:
    print("NOT adding unique index: duplicate (identifier, seq) pairs exist:", dups)
else:
    db.execute("CREATE UNIQUE INDEX IF NOT EXISTS ux_passages_book_seq ON passages(identifier, seq)")
    print("unique index ready")

old = [r[0] for r in db.execute("SELECT identifier FROM books WHERE status='indexed' AND COALESCE(index_version,1) < 2")]
for ident in old:
    db.execute("DELETE FROM fts WHERE rowid IN (SELECT id FROM passages WHERE identifier=?)", (ident,))
    db.execute("DELETE FROM passages WHERE identifier=?", (ident,))
    db.execute("UPDATE books SET status='cleared' WHERE identifier=?", (ident,))
db.commit()
print("books queued for re-indexing:", len(old))
print("done. Make sure read_once.py sets index_version=2 (see note), then run it.")
