# The Read-Once Engine

**Read once, answer forever.**

An idea by **Robert Tilford** of Hays, Kansas — sketched on a napkin: read every book
once, build the index, and never read them one by one again.

The Engine harvests a collection of texts from the Internet Archive, screens out
duplicates, reads each remaining text exactly once into a single portable SQLite
index, and afterwards answers questions across the whole body in under a second —
with the exact document, passage, and place in the text for every answer. Old and
broken spellings are folded into one shape before searching, so a scan that misreads
"viewing" as "uiewing" is still found.

## First run: the CIA Stargate files

On 5 December 2026 the Engine ran for the first time, on the CIA's declassified
remote-viewing collection (`stargatefiles` at archive.org): 814 files pulled in
seconds, 216 duplicates screened out, and the remaining 598 read. The completed
first run indexed 227 documents into 3,058 passages — some 5.1 million characters
of text. 366 files proved shorter than the Engine's 5,000-character floor and 5
would not download; both figures stand in the ledger, not hidden. The collection
in full runs to about 12,000 documents and some 90,000 pages (the CIA's own count,
from its 2006 letter: 11,985 documents, 89,901 pages).

`stargate-index.db` in this repository was the index from that completed first
run — 227 documents and 3,058 passages.

## The rebuild — the same evening

On Robert's word the Engine was rebuilt that same night, meaner and leaner:
passages now overlap at the cuts so nothing is lost at a boundary, and the
size floor fell from 5,000 characters to 300, because the excluded files had
proved to hold real documents — memos, session summaries, an evaluation form.
The rebuilt ledger reconciles to the same 814: **557 indexed**, 216 duplicates,
32 without usable text, 9 dead. The index now holds **557 documents, 4,704
passages, some 6.29 million characters**.

It was then audited, not merely run. On the standing 30-question open test the
rebuilt Engine scores **27 of 30** — every must-pass question found, the absent
controls clean with zero false hits, and the only misses the three questions
pre-registered as known limits (words the scans themselves garble). A second
test, drawn from the formerly excluded small documents, scores **8 of 10**;
both misses were traced to the stored text, where the scan splits the very
word asked for ("shi elded", "s haped"). The full audit, with every figure's
evidence, is `REBUILD-AUDIT-2026-12-05.md` in this repository.

`stargate-index.db` here is now the rebuilt index — 557 documents and 4,704
passages. Open it with any SQLite tool, or with `search.py` below. Measured on
that index across 24 test queries: warm answers at a median of half a
millisecond, the slowest 6.

## The files

- `harvest.py` — pull a collection's catalogue from the Internet Archive
- `read_once.py` — read each cleared text once into the index
- `search.py` — ranked search, plus `--quote` for exact-phrase verification
- `web.py` — a small local web desk for the index (any / all / exact modes;
  results grouped one card per book, best passage first)
- `run_tests.py` — the recall scorer for the standing question sets
- `migrate_overlap.py` — the overlap-chunking migration used in the rebuild
- `grade.py` — sample-audit gate for bulk work
- `ledger.py` — reconcile the index's books, to the count
- `verify_migration.py`, `migrate.py`, `common.py` — index integrity and upkeep
- `test_normalise.py` — the test suite the code had to pass before it ran
- `READ-ONCE-ENGINE-PAPER-v2.0-2026-12-06.pdf` — the design paper, version 2.0 (published 7 December 2026 at Robert Tilford's word; its December 5 first draft was retired from this shelf on 8 December 2026 at his ruling, a byte-identical copy held in the desk's files)
- The design paper's first draft (`THOUSAND-BOOK-FINDER-DRAFT-2026-12-05.pdf` and its `.typ` source) was retired from this shelf on 8 December 2026 at Robert Tilford's ruling; version 2.0 above is the paper of record.
- `TRAWL-BY-THE-NUMBERS-2026-12-05.png` — the first day's figures, from the ledgers

Run order: `harvest.py`, then `read_once.py`, then `search.py "your question"`.

## Credits

The idea is Robert Tilford's. The specification was written by Awen, created with
help from Meta AI, who also graded and tested every line of the code before it was
allowed to run, and ran the first live runs. Code by Perplexity (AI assistant,
Perplexity AI), except the ledger file, which was written at Awen's desk. Gemini
(Google): architecture audit and structural design recommendations for the indexing,
historical text normalization, and batch-gating pipeline.

## Terms

Free. Robert Tilford gives the Read-Once Engine to anyone who wants it: use it,
copy it, build on it. No asking needed. The files it reads belong to everyone.
