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

`stargate-index.db` in this repository is the index from that completed first
run — 227 documents and 3,058 passages. Open it with any SQLite tool, or with
`search.py` below. Measured on that index: across 24 test queries, the median
answer took 5 milliseconds and the slowest 22.

## The files

- `harvest.py` — pull a collection's catalogue from the Internet Archive
- `read_once.py` — read each cleared text once into the index
- `search.py` — ranked search, plus `--quote` for exact-phrase verification
- `web.py` — a small local web desk for the index (any / all / exact modes)
- `grade.py` — sample-audit gate for bulk work
- `ledger.py` — reconcile the index's books, to the count
- `verify_migration.py`, `migrate.py`, `common.py` — index integrity and upkeep
- `test_normalise.py` — the test suite the code had to pass before it ran
- `THOUSAND-BOOK-FINDER-DRAFT-2026-12-05.pdf` — the design paper (DRAFT — NOT PUBLISHED)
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
