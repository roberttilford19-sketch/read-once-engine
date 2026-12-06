"""Checks finder.db after migrate.py + read_once.py. Run: python verify_migration.py"""
from common import connect, dedupe_key, normalise

db = connect()
bad = 0
def check(label, count, expect_zero=True):
    global bad
    ok = (count == 0) if expect_zero else True
    bad += 0 if ok else 1
    print(("PASS  " if ok else "FAIL  ") + f"{label}: {count}")

wrong_keys = sum(1 for i, t, c, k in db.execute("SELECT identifier,title,creator,dedupe_key FROM books") if k != dedupe_key(t, c, i))
check("books whose stored key differs from the corrected function", wrong_keys)

stale = sum(1 for r, t, n in db.execute("SELECT rowid,text,norm FROM fts") if n != normalise(t))
check("passages whose normalised text is stale", stale)

n_p = db.execute("SELECT COUNT(*) FROM passages").fetchone()[0]
n_f = db.execute("SELECT COUNT(*) FROM fts").fetchone()[0]
check("passages minus index rows (should match)", n_p - n_f)

check("orphan passages", db.execute("SELECT COUNT(*) FROM passages p LEFT JOIN books b USING(identifier) WHERE b.identifier IS NULL").fetchone()[0])
check("indexed books with no passages", db.execute("SELECT COUNT(*) FROM books b WHERE status='indexed' AND NOT EXISTS (SELECT 1 FROM passages p WHERE p.identifier=b.identifier)").fetchone()[0])
check("duplicate keys shared by cleared/indexed books", db.execute("SELECT COUNT(*) FROM (SELECT dedupe_key FROM books WHERE status IN ('cleared','indexed') GROUP BY dedupe_key HAVING COUNT(*)>1)").fetchone()[0])
print("INFO  still waiting for read_once.py (candidate):", db.execute("SELECT COUNT(*) FROM books WHERE status='candidate'").fetchone()[0])
print("INFO  duplicate:", db.execute("SELECT COUNT(*) FROM books WHERE status='duplicate'").fetchone()[0])
print("\nRESULT:", "all checks passed" if bad == 0 else f"{bad} check(s) FAILED")
