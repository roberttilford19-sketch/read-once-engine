"""Grading gate: draw a stratified sample per batch, record verdicts, strike on failure.
  python grade.py draw  <ground> [n_per_batch]
  python grade.py record <batch> <identifier> pass|fail [note]
  python grade.py close <batch>
"""
import sys, random, datetime, math
from common import connect

def wilson_low(p, n, z=1.96):
    if n == 0: return 0.0
    d = 1 + z*z/n
    return ((p + z*z/(2*n)) - z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))) / d

def draw(db, ground, n=30):
    ids = [r[0] for r in db.execute("SELECT identifier FROM books WHERE status='indexed' AND ground=?", (ground,))]
    batch = f"{ground}-{datetime.date.today()}"
    db.execute("INSERT OR REPLACE INTO batches(batch,ground,size,sampled,passed) VALUES(?,?,?,?,0)", (batch, ground, len(ids), min(n, len(ids))))
    for i in random.sample(ids, min(n, len(ids))):
        db.execute("INSERT INTO grades(batch,identifier,grade) VALUES(?,?,'pending')", (batch, i))
    db.commit(); print("batch", batch, "- review these at full standard:")
    for r in db.execute("SELECT g.identifier, b.title FROM grades g JOIN books b USING(identifier) WHERE batch=? AND grade='pending'", (batch,)): print(" ", *r)

def record(db, batch, ident, verdict, note=""):
    db.execute("UPDATE grades SET grade=?, reviewed_at=?, note=? WHERE batch=? AND identifier=?", (verdict, datetime.datetime.now().isoformat(), note, batch, ident)); db.commit()

def close(db, batch, required=0.9):
    n, passed = db.execute("SELECT COUNT(*), SUM(grade='pass') FROM grades WHERE batch=? AND grade IN ('pass','fail')", (batch,)).fetchone()
    passed = passed or 0; p = passed / n if n else 0
    low = wilson_low(p, n); ok = low >= required - 0.15 and p >= required
    print(f"{passed}/{n} passed ({p:.0%}); 95% lower bound {low:.0%}. Required pass rate {required:.0%}.")
    if not ok:
        db.execute("UPDATE batches SET struck=1, passed=? WHERE batch=?", (passed, batch)); print("BATCH STRUCK: do not vouch for these.")
    else:
        db.execute("UPDATE batches SET passed=? WHERE batch=?", (passed, batch)); print("Batch passes.")
    db.commit()

if __name__ == "__main__":
    db = connect(); c = sys.argv[1]
    if c == "draw": draw(db, sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 30)
    elif c == "record": record(db, *sys.argv[2:5], *(sys.argv[5:6]))
    elif c == "close": close(db, sys.argv[2])
