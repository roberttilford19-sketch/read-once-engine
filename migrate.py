"""One-off upgrade of an existing finder.db after the normalise()/dedupe_key() fixes.
Run once:  python migrate.py          (makes a backup copy first)
Steps: 1) back up, 2) recompute every dedupe_key, 3) put wrongly-flagged duplicates back to
'candidate' so read_once.py re-screens them, 4) rebuild the normalised text of indexed passages."""
import shutil, time
import common
from common import connect, dedupe_key, normalise

backup = f"{common.DB}.backup-{time.strftime('%Y%m%d-%H%M%S')}"
shutil.copy2(common.DB, backup)
print("backup written:", backup)

db = connect()

changed = 0
for ident, title, creator, key in db.execute("SELECT identifier, title, creator, dedupe_key FROM books").fetchall():
    new = dedupe_key(title, creator, ident)
    if new != key:
        db.execute("UPDATE books SET dedupe_key=? WHERE identifier=?", (new, ident)); changed += 1
print("dedupe keys updated:", changed)

n = db.execute("UPDATE books SET status='candidate' WHERE status='duplicate'").rowcount
print("duplicates returned to candidate for re-screening:", n)

fixed = 0
for rowid, text, norm in db.execute("SELECT rowid, text, norm FROM fts").fetchall():
    new = normalise(text)
    if new != norm:
        db.execute("UPDATE fts SET norm=? WHERE rowid=?", (new, rowid)); fixed += 1
print("passages re-normalised:", fixed)

db.commit()
print("done. Now run: python read_once.py   (it re-screens candidates; indexed books are untouched)")
