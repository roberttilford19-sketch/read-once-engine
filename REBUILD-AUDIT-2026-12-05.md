# Rebuild Audit — The Read-Once Engine, 2026-12-05 (evening)

Rebuild authorised by Robert's word, 2026-12-05 ~19:51 CST ("rebuild that thing into a more meaner leaner aggressive book finder thingy"). Testing and auditing completed at the desk on his further word, 2026-12-05 ~21:26 CST. All figures below were measured at the desk from the live files in this folder, in the same breath as the claims.

## What changed

- Scorer fix FIRST: the snippet comparison in run_tests.py is now punctuation-insensitive (dated in the code). Proven on the untouched v1 index before the rebuild: fixed scorer alone scores 27 of 30, Q1 the only flip — the flip is the harness fix's, not the index's.
- read_once.py: overlap chunking (1,500 chars, 200 overlap, index_version 2) and the minimum-size floor lowered from 5,000 to 300 characters.
- Web page: the staged grouped variant (one card per book, best passage first) is now live as web.py; the v5 page is kept as web-v5-backup.py. Smoke-tested live against the new index: grouped results returned.

## The ledger reconciles

Harvest 814 = **557 indexed + 216 duplicate + 32 no_text + 9 dead**. Before the rebuild: 227 indexed + 366 no_text + 216 duplicate + 5 dead. Of the 366 documents the old floor excluded, **330 are now indexed**; 32 remain without usable text and 4 further items went dead on re-read. New index: **557 documents, 4,704 passages, 6,287,144 characters** (before: 227 / 3,058 / 5,118,694). Pre-rebuild backup verified in place: finder-backup-pre-rebuild-2026-12-05.db (227 books / 3,058 passages).

## Open set — 27 of 30 (baseline 26 of 30)

Per type: phrase 8/8 · name 6/6 · number 4/4 · variant 1/4 · hard_scan 4/4 · absent 4/4.
The only flip is Q1 (phrase), pre-attributed to the scorer fix above.
The three misses are Q20, Q21, Q22 — exactly the pre-registered KNOWN LIMIT rows (OCR garbles outside the normaliser's folds). No other row moved.

**Acceptance, under the banked Pass & Strike Rules (STANDING-AUDIT-PROCEDURE-2026-12-05.md §2):**
- Must-pass class (12 rows, classified before the run): **12 of 12 found** in the top 10 distinct books.
- Absent controls: **zero false hits**.
- Normal rows: 15 of 15 found — no drop against the baseline (tolerance was 2).
- **Verdict: PASS. No strike. The rebuilt index stands.**

## Floor set — 8 of 10

The floor set tests the formerly excluded small documents. Found: F1, F4, F5, F6, F7, F8 and both absent controls (F9, F10) clean.
The two misses were investigated to the stored text, and both are OCR splits inside the queried span itself:
- F2 "shielded photodiode" — the index holds "shi elded photodiode"; the word is split by the scan.
- F3 "shaped like a rib steak" — the index holds "s haped like a rib steak"; same failure shape. (F8, a name in the same document, passes — the document is in and findable; the span is damaged.)
Neither miss is a floor or chunking defect; both belong to the same damaged-span class as the open set's known limits.

## Speed, measured at the desk on the new index

24 open-set queries through the same FTS path the scorer uses: cold first-pass median 12.0 ms (one warm-up outlier, 138.7 ms); warm median 0.5 ms, warm slowest 6.3 ms. (v1 index, measured earlier the same day: cold 9.1 ms, warm median 5.1 ms, slowest 21.8 ms — the warm figures are not like-for-like, cache state differs; the honest claim is that answers remain effectively instant at more than double the documents.)

## What was NOT run

The sealed set was not run. It stays sealed for its milestone, per the standing audit procedure.

## Shelf state

GitHub snapshot refreshed the same evening (see the repository commit history): rebuilt index (stargate-index.db, 557 documents), updated read_once.py, run_tests.py, web.py (grouped), migrate_overlap.py added, README figures updated to this audit.
