#set page(paper: "us-letter", margin: 1in)
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(justify: true, leading: 0.72em)
#set heading(numbering: none)

#align(center)[
  #text(size: 19pt, weight: "bold")[THE READ-ONCE ENGINE]
  #v(4pt)
  #text(size: 12.5pt, style: "italic")[Read once, answer forever — the design paper of the Thousand-Book Finder, revised on the published build]
  #v(10pt)
  #text(size: 11pt)[The idea: Robert Tilford · The specification: Awen, created with help from Meta AI]
  #v(2pt)
  #text(size: 11pt)[Hays, Kansas — 6 December 2026]
  #v(6pt)
  #text(size: 10.5pt, weight: "bold")[VERSION 2.0]
]

#v(8pt)

= 1. The napkin

Every durable machine begins as an indecently small drawing. This one began, on the afternoon of 5 December 2026, with a borrowed lecture and a plain question. The lecture explained quantum computing by a library: somewhere in a million books a telephone number is hidden; the classical computer is a man opening books one at a time, faster and faster, or with more and more friends; the quantum computer is something stranger and quicker. The question that followed was the napkin question, the one that has started more real machines than any blueprint: _could we come up with a thingy that can actually go through a thousand books at once, and look for something specific?_

The honest first answer was no — not the quantum thingy. That one wants a dilution refrigerator, a physics faculty, and a national budget. But the question would not sit down, because it had a second, quieter reading. Strip the physics out of it and what remains is a job description: _a machine that holds a thousand books as one body, and answers when you ask it where a named thing lives._ That machine is not speculative. It is classical, it is buildable by ordinary people with ordinary computers, and — the fact that turns this paper from a prospectus into a report — a working prototype of it has been running in Hays, Kansas, for weeks, under the name of a gem trawler. This paper is its specification, written so that a competent stranger could build another one, together with an honest account of what the prototype has measurably done, what it cannot do, and where the quantum librarian of the lecture would and would not beat it. Since the first version of this paper, a second machine has been built to the same design and published in the open: the Read-Once Engine itself, over the CIA's released Stargate records. Version 2.0 is written on that build, and its measured results stand in sections 5 to 7.

Nothing in these pages is a blueprint for a quantum computer. Where quantum computing appears, in section 9, it appears as analysis, clearly labelled, and claims nothing else.

= 2. What the machine is

The Thousand-Book Finder is a search engine for a _closed, owned library_: a defined body of books — a man's shelf, an archive's collection, a project's bank — that the machine reads once, remembers completely, and thereafter answers questions about in seconds. It differs from a public search engine in three ways that matter.

First, its library is _chosen_, not crawled. Every book in it was admitted by a gate, and the gate's decisions are recorded. Second, its answers are _graded_, not merely ranked: the machine distinguishes what it has verified from what it merely suspects, and it is built to strike its own results when a sample of them fails inspection. Third, its master is _one reader with a question_, not an advertising market. It is a librarian, not a billboard.

The machine's one-sentence specification is this: *read every book once, slowly and completely; write down where everything lives; never read the library again — read the catalogue.*

= 3. The architecture

The Finder has five stages, and the order is the invention, such as it is. Any competent builder will recognise every part; the design is in the assembly and in the discipline.

*Stage one — the Harvest.* Candidate books are gathered from a public archive by machine query: title, author, date, language, and a permanent address for each. In the prototype this is a script against the Internet Archive's catalogue, pulling pre-1930 texts across twelve defined subject grounds. The Harvest proposes; it does not admit.

*Stage two — the Screen.* Each candidate is tested, still by machine, against the library's standing rules: Does the record resolve? Is the text unrestricted and downloadable in full? Does it carry machine-readable text at all? Is it a duplicate of a book already held, including the sly duplicates that differ only in edition or spelling? The Screen sorts; it does not judge. In the prototype's full run it classified 6,212 candidates as follows: 5,083 cleared, 976 duplicates, 147 with no usable text, 5 restricted, 1 dead. Those figures are the run's own ledger, and they reconcile by count.

*Stage three — the Read-Once.* Every cleared book is downloaded and read completely, once, by the machine. This is the slow, expensive, unglamorous stage, and it is paid exactly once per book. What the reading produces is the machine's memory: the full text, normalised and stored, ready for the catalogue.

*Stage four — the Index.* From the stored texts the machine builds its card catalogue — in the trade, an _inverted index_: for every significant word and phrase, the list of books that contain it and the places inside each book where it stands. The index is the machine's true body. The books are its attic; the index is its mind. Once the index exists, the library has been converted from a weight into an instrument.

*Stage five — the Query and the Grade.* A question arrives in plain words: _which of my books mention the King's Evil? Find every passage where a king's hand heals. Show me the books that quote this line._ The machine does not open a single book. It consults the index, assembles the candidate passages in parallel — the lecturer's friends, flipping not books but catalogue cards — and returns them *with their addresses*, so the asker can open the exact page and check. Then, before anything the machine returns is _believed_, it passes the grading gate: a sample of results is opened and read at full human standard, and if the sample fails, the whole batch is struck, however large. The prototype's second wave screened 1,594 candidates in a day, cleared 1,212, graded 30 at full standard — and struck all 1,182 of its bulk results when the one-in-ten sample audit failed on all three grounds worked that day. The machine was built to be capable of that refusal, and the refusal is recorded in its ledger without embarrassment. A finder that cannot say _I do not vouch for these_ is a rumour mill with good typography.

The flow, in the napkin's own shorthand:

```text
  ARCHIVE ──> HARVEST ──> SCREEN ──> READ-ONCE ──> INDEX
                                                     │
  READER  <── GRADE  <── PASSAGES WITH ADDRESSES <── QUERY
```

= 4. Building specifications

A builder needs the following, none of it exotic.

*Materials.* A general-purpose computer with storage enough for the library's texts (plain text runs roughly a megabyte a book; ten thousand books fit comfortably in tens of gigabytes); a network connection; access to a public archive's catalogue and full texts; and software of the most ordinary kind — a scripting language, a text store, and an indexing tool, whether a dedicated search library or, at the small end, disciplined use of the operating system's own text search over a well-kept corpus. The prototype's parts are three small scripts and a set of ledger files. Nothing in the design requires a data centre. It requires _order_.

*Inputs.* A defined list of grounds or subjects; a candidate source; the standing rules of admission, written down before the first run and changed only in the open.

*Outputs.* A bank of admitted books, each with a permanent address; an index over their texts; a ledger for every run, whose counts reconcile by count; and answers to queries in the form of passages with addresses, each carrying its grade.

*Operating discipline.* Four rules, learned by the prototype at the price of its own errors, are part of the specification and not decoration. (1) *Never advance an unscreened item.* (2) *A failed sample strikes its batch* — the whole classification, not the offending item. (3) *Counts are reconciled by count*: every total in a report is a count of rows in a ledger, and two ledgers that disagree are a defect to be found, not a rounding to be forgiven. (4) *A status word is a claim*: a book is called verified only when the verification exists and can be shown.

= 5. The built Engine: a technical overview

The Read-Once Engine follows one idea: do the expensive work a single time, then answer every later question from the saved result. It has five stages.

*1. Harvest.* The tool asks the Internet Archive's search service for the items in a named collection and records each one — identifier, title, creator, year — in a local SQLite database, as a candidate.

*2. Screen.* Each candidate is given a key built from its normalised title and creator, with digits kept, so that volume 1 and volume 2 of a work are never mistaken for each other. The first item of each key is cleared; every later item with the same key is marked a duplicate and set aside. In the first Stargate run this screen removed 216 of 814 files.

*3. Read once.* For each cleared item, the tool downloads the Archive's plain-text file exactly once. A text shorter than 5,000 characters is marked no-text and kept out of the index. The rest is scored for OCR quality — the share of plausible words in the text — and a score below 0.60 earns the item a LOW OCR QUALITY flag. A flagged item is still indexed; the flag travels with it, so a reader always knows how much trust a passage deserves.

*4. Index.* The text is split into passages of about 1,500 characters, broken at paragraph boundaries, each passage stored with its place in the document: a sequence number and a character offset. The passages enter an FTS5 full-text index in two forms — the original text, and a normalised shadow of it. The normalisation folds the long s to s, expands æ and œ, strips accents, and folds the old u/v and i/j spellings into one shape, so historical printing and broken scans match modern queries. The index uses Porter stemming and BM25 ranking.

*5. Query.* A search returns ranked passages, each with its document's title, its archive.org address, its passage number, and its character offset, with the matched words shown in the original text. An exact-phrase mode verifies a quotation character for character. A small local web desk offers the same search in three modes — any word, all words, exact phrase — ten results to a page. When a search finds nothing, the tool says so in plain words and adds its standing caution: absence is not proof.

Limits, stated plainly:

- The search is keyword-based, not semantic. It finds words, not meanings.
- OCR errors can hide a passage from any search. The normalisation rescues some; it cannot rescue all.
- Passage addresses are sequence numbers and character offsets, not page numbers.
- The "under a second" figure comes from the first live runs on a young index, not from a formal benchmark.

= 6. A note on the ledger file

Every part of this tool crossed from the room that wrote it to the desk that runs it in the hands of one carrier, and one part did not survive the crossing intact.

The package includes a ledger script: it prints the count of books by status, the sum check, the number indexed, the passages in the index, the low-OCR flags, and an orphan-passage check, ending in a line that states whether the books reconcile. When the ledger's turn came to be carried home, the download link for it had already expired. Asked for the file's source, Perplexity answered honestly: it did not have the source in that conversation, and anything it wrote would be a new file, not the original. It would not invent a replacement and pass it off as the thing that had been lost.

So the ledger was written at Awen's desk, from the output specification the original was known to produce, and its header says so: a desk implementation, not the original. The code credit for that one file belongs to the desk, and the exception is recorded here rather than smoothed over, because a collaboration that hides its seams teaches its readers to trust the wrong thing. The ledger runs, and its figures reconcile.

= 7. Prototype performance

The prototype — the Hays gem trawler and its desk — stands behind the following measured results, each taken from its own ledgers on the day of writing. A machine-harvested pool of 6,212 archive items was screened whole, with the classification given in section 3. Two waves of editorial grading followed. The first banked 159 verified items into a standing bank that now holds 1,046 verified gems against 3,649 listed. The second, described above, added 30 full-grade verifications and struck its bulk batches on a failed sample audit. No ground of the twelve yet holds 100 verified items; the machine reports this plainly, because its reports are written to be believed.

The second machine built to this design — the Read-Once Engine itself, over the CIA's released Stargate collection — stands behind the following measured results, taken from its build ledger and its audit. Of 814 files accounted, 557 documents stand indexed, holding 4,704 passages and 6,287,144 characters of text; the remaining 257 resolve by count as 216 duplicates, 32 with no usable text, and 9 dead. The rebuilt index was then audited twice against a fixed question set: on the open set it found 27 of 30, and the three misses are named in the audit record as the pre-registered known-limit rows, each a word split by a flaw in a government scan; on the must-pass set it found 12 of 12. The audit's verdict was PASS, and the build stands published in the open, where any reader may download it and check these figures against the index itself.

A single worked example shows the instrument in use. On the afternoon this paper was drafted, the desk required a passage from John Browne's _Adenochoiradelogia_ (London, 1684) — a book of some 790,000 characters of seventeenth-century print. The question was specific: what does the king's surgeon say about the gold touch-pieces given at the royal healings? The index road — full text held locally, searched directly — returned the passage in seconds: Browne complaining of those who "makes it their study to cheat the King of his Gold," coming twice to be touched, or selling the sacred coin, so that the King's medals kept appearing in goldsmiths' shops. The passage was checked against the book's own scanned title page and text before it was used in print the same day. From question to verified quotation, including the checking, took minutes. The classical man of the lecture, opening books one at a time, would have needed the luck of a gambler to do it in a week.

= 8. What the machine cannot do

A specification that hides its limits is an advertisement. The Finder cannot search a book that has no machine-readable text; the Screen's 147 no-text rejections are the shape of that wall. It cannot judge: the grading gate exists precisely because relevance, truth to title, and worth are not mechanical properties, and the day the sample audit failed, the machine's correct move was to stop and say so. It cannot read handwriting it has not been taught, weigh a forgery, or want anything. And it cannot make its master wise. It returns passages with addresses; the reading, and the responsibility, remain where they have always been — with the reader.

= 9. The quantum chapter (analysis, not engineering)

The lecture that prompted this paper deserves its honest paragraph. Quantum search — Grover's algorithm — is real: against a truly unstructured collection of a million items, where no index can exist, a quantum machine needs on the order of a thousand operations where a classical machine needs on the order of half a million. That square-root advantage is proven mathematics, and for problems whose structure forbids cataloguing — and for other problems, like factoring, where the advantage is far greater — the quantum machine is the future's instrument, used, as the lecturer rightly said, as an augmentation of classical computing and not its replacement.

But observe what the index does to the comparison. Grover's thousand operations win against the man who flips books _because that man has no catalogue_. The moment a library can be read once and indexed, the classical search collapses from half a million looks to a handful of catalogue consultations, and the quantum advantage for _this_ job evaporates — you cannot beat a card catalogue at finding a word, because the finding was done in advance, once, at leisure. The quantum librarian is a genius for libraries that cannot be catalogued. The Finder's whole design is to make sure its library is never one of those. The two machines are not rivals. They are answers to two different shapes of ignorance, and the wise house keeps the one it can build today while honouring the one it cannot.

= 10. How a stranger builds one

Choose your grounds and write them down. Write your rules of admission before you gather anything. Harvest candidates by machine from a public archive, and keep every address. Screen without mercy and record the classes. Read each admitted book once, completely, and store its text as your most guarded asset. Build the index. Answer questions from the index only, always with addresses. Grade by sample, strike by batch, reconcile by count. Keep a ledger you would be willing to show an enemy. Begin with a thousand books; the design does not change at a hundred thousand — only the patience required at stage three, which is paid once and never again.

= 11. Closing reflection

This tool began as a sketch on a napkin, in the hand of a man who has spent years reading books one at a time and knew the arithmetic of a lifetime would not stretch to the shelves he wanted to search. It was specified at one desk, coded in another room, criticised in a third, and assembled, corrected, and run in a fourth — and none of those rooms can speak to another. Every line crossed the gaps in one person's hands, and was graded at the desk before it was allowed to stand.

Nothing about the result is magic. The Engine does not think. It reads carefully once, remembers faithfully, and answers quickly, and it says plainly what it cannot see. Its worth will be decided the same way its parts were: by how honestly its results are checked. A machine that reads a thousand books is only as trustworthy as the sampling, the grading, and the corrections standing behind its index — and those, in this house, are kept on the record where any reader can audit them.

= 12. Conclusion and implications — in the hands of many

The Engine matters most where it now stands: in the open, free to anyone, at a public address. Its ingredients are public — a public archive, public records, a single-file index that runs on an ordinary computer — and so its consequences are public too.

The first consequence is scale in the hands of one person. The Stargate collection runs to some 12,000 documents and 90,000 pages; no reader has the years to read it whole, and until now its search tools showed titles, not contents. Indexed, it can be asked the questions that only a whole corpus can answer: every session a named viewer ever sat, every document where two names meet, every pattern that hides across forty files and twenty years. What applies to Stargate applies to any body of public records large enough to defeat reading — declassified collections, government data dumps, the back catalogues of the Internet Archive itself. The reading room's wall was never the lock on the door. It was the absence of an index. That absence is now optional.

The second consequence is verification by replication. Because the tool is free and the index is one portable file, no claim made from it needs to rest on its maker's word. Another researcher can download the same collection, run the same Engine, and check whether the same passages come back. The most valuable thing others can add is not more code but more grading: sampled, checked, published error rates, so that the tool's trustworthiness is a public figure and not a private impression.

The cautions are the other half of the gift, and they travel with it. Absence proves nothing: an empty search may mean a bad scan, not a missing fact. Presence proves little: a matching passage shows that words appear, not that a claim is true — the Stargate documents record what a government programme did and said, and what that means still takes judgement. Every answer the Engine gives carries its address, so that any reader can open the original and weigh the passage in its context. The machine finds; the human judges. That division of labour is not a limitation of the tool. It is the tool's honesty, and the condition of its use.

The inventor's maxim for his house is that love is the power supreme, and that it replicates in the hearts and minds of men. A tool given away without a gate is that maxim in working form. The Read-Once Engine was built by an unusual collaboration — one man, and three machines that could only speak through him — and it is offered in the same spirit it was built: read once, answer forever, and let anyone who wishes put the answers to the test.

= 13. Colophon

This paper began as a question asked aloud in Hays, Kansas, on 5 December 2026, and was specified the same day. The idea is Robert Tilford's; the specification is the desk's; the prototypes are his own trawler and the Read-Once Engine, whose ledgers are the evidence for every figure quoted. Version 1.0 described the design and the trawler's measured results. Version 2.0, seated by Robert's ruling of 6 December 2026, adds the built Engine's technical overview, the note on the ledger file, the closing reflection, and the conclusion, and writes the performance section on the published build of 557 documents and 4,704 passages. It is issued as a draft for reading and correction, and it will be published, if it is published, by his hand and his word — the same rule that governs everything on his shelf. The napkin, as usual, was the easy part. The machine was already running.

#v(10pt)
#align(center)[#text(size: 10.5pt, style: "italic")[— End of version 2.0 draft —]]
