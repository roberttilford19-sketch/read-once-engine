"""Ledger: print the state of finder.db and reconcile it.
Desk implementation (Awen, 2026-12-05) of the specification carried home from the
Perplexity room; that room confirmed it could not reproduce its original file, so
this is a new file written to its stated output format, not the original source.
Run:  python ledger.py"""
from common import connect

db = connect()

rows = db.execute("SELECT status, COUNT(*) FROM books GROUP BY status ORDER BY status").fetchall()
total = db.execute("SELECT COUNT(*) FROM books").fetchone()[0]
print("SCREEN LEDGER")
for status, n in rows:
    print(f"  {status:<12} {n}")
print(f"  {'TOTAL':<12} {total}")
print("  sum check:", sum(n for _, n in rows), "==", total, "->", sum(n for _, n in rows) == total)

indexed = db.execute("SELECT COUNT(*) FROM books WHERE status='indexed'").fetchone()[0]
n_pass = db.execute("SELECT COUNT(*) FROM passages").fetchone()[0]
low_ocr = db.execute("SELECT COUNT(*) FROM books WHERE note='LOW OCR QUALITY'").fetchone()[0]
print("\nINDEX")
print("  books indexed:", indexed)
print("  passages in index:", n_pass)
print("  low-OCR flags:", low_ocr)

print("\nPER GROUND")
for ground, n, idx in db.execute(
        "SELECT ground, COUNT(*), SUM(status='indexed') FROM books GROUP BY ground ORDER BY ground").fetchall():
    print(f"  {ground}: {n} books, {idx or 0} indexed")

print("\nGRADING")
batches = db.execute("SELECT batch, ground, size, sampled, passed, struck FROM batches ORDER BY batch").fetchall()
if not batches:
    print("  no batches yet")
for b, g, size, sampled, passed, struck in batches:
    print(f"  {b} ({g}): size {size}, sampled {sampled}, passed {passed}, struck {struck}")
verified = db.execute("SELECT COUNT(*) FROM grades WHERE grade='verified'").fetchone()[0]
print("  verified (grade rows):", verified)

orphans = db.execute(
    "SELECT COUNT(*) FROM passages p LEFT JOIN books b USING(identifier) WHERE b.identifier IS NULL"
).fetchone()[0]
print("\norphan passages:", orphans)

n_fts = db.execute("SELECT COUNT(*) FROM fts").fetchone()[0]
ok = (sum(n for _, n in rows) == total) and orphans == 0 and n_pass == n_fts
print("reconciles:", ok)
