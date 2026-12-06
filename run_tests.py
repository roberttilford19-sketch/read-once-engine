"""Scores testset.csv against finder.db.  Run: python run_tests.py [testset.csv]
CSV columns: id,type,query,expected_identifier,expected_snippet,page_note
Passes if the expected item is among the first 10 DISTINCT items returned (several passages from one
book count as one result); if expected_snippet is filled in, the matching passage must contain it.
Blank identifier = 'absent' control: passes only if nothing is returned.
Carried home from Perplexity, 2026-12-05; graded and smoke-tested at the desk before seating."""
import csv, sys, re, unicodedata
from collections import defaultdict
from common import connect, normalise

def _bare(s):
    """2026-12-05 (rebuild night, desk): punctuation-insensitive form for the snippet
    comparison. The baseline's Q1 miss was a harness artefact: the document prints a
    curly quote inside the phrase, normalise() keeps it, and the literal substring
    test failed a phrase retrieval had already found. Strip punctuation characters
    (Unicode category P, which includes curly quotes) from BOTH sides and re-collapse
    whitespace before comparing. The baseline stands as scored under the old test."""
    s = "".join(ch for ch in s if not unicodedata.category(ch).startswith("P"))
    return re.sub(r"\s+", " ", s).strip()

TOP = 10
DEPTH = 200
path = sys.argv[1] if len(sys.argv) > 1 else "testset.csv"
db = connect()
rows = [r for r in csv.DictReader(open(path, newline="", encoding="utf-8")) if (r.get("query") or "").strip()]
out, stats = [], defaultdict(lambda: [0, 0])

for r in rows:
    qn = normalise(r["query"]).replace('"', " ").strip()
    exp = (r.get("expected_identifier") or "").strip()
    snip = _bare(normalise(r.get("expected_snippet") or ""))
    note = ""
    try:
        hits = db.execute(
            "SELECT p.identifier, fts.norm FROM fts JOIN passages p ON p.id = fts.rowid "
            "WHERE fts MATCH ? ORDER BY bm25(fts) LIMIT ?", (f'norm : "{qn}"', DEPTH)).fetchall()
    except Exception as e:
        hits, note = [], f"search error: {e}"
    items, rank = [], 0
    for ident, norm in hits:
        if ident not in items:
            items.append(ident)
        if not rank and exp and ident == exp and (not snip or snip in _bare(norm)):
            rank = items.index(ident) + 1
    ok = (0 < rank <= TOP) if exp else (len(hits) == 0 and not note)
    stats[r["type"]][0] += ok
    stats[r["type"]][1] += 1
    out.append({**r, "found": "yes" if ok else "NO", "rank": rank or "", "n_results": len(hits), "note": note})

with open("results.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)

tot_ok = sum(v[0] for v in stats.values()); tot = sum(v[1] for v in stats.values())
for t, (ok, n) in sorted(stats.items()):
    print(f"{t:<14} {ok}/{n}")
print(f"{'TOTAL':<14} {tot_ok}/{tot}")
print("misses:", [r["id"] for r in out if r["found"] == "NO"])
