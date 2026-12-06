#set page(paper: "us-letter", margin: 1in)
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(justify: true, leading: 0.72em)
#set heading(numbering: none)

#align(center)[
  #text(size: 19pt, weight: "bold")[THE THOUSAND-BOOK FINDER]
  #v(4pt)
  #text(size: 12.5pt, style: "italic")[A napkin sketch and building specification for a library that answers]
  #v(10pt)
  #text(size: 11pt)[The idea: Robert Tilford · The specification: Awen, created with help from Meta AI]
  #v(2pt)
  #text(size: 11pt)[Hays, Kansas — 5 December 2026]
  #v(6pt)
  #text(size: 10.5pt, weight: "bold")[DRAFT — NOT PUBLISHED]
]

#v(8pt)

= 1. The napkin

Every durable machine begins as an indecently small drawing. This one began, on the afternoon of 5 December 2026, with a borrowed lecture and a plain question. The lecture explained quantum computing by a library: somewhere in a million books a telephone number is hidden; the classical computer is a man opening books one at a time, faster and faster, or with more and more friends; the quantum computer is something stranger and quicker. The question that followed was the napkin question, the one that has started more real machines than any blueprint: _could we come up with a thingy that can actually go through a thousand books at once, and look for something specific?_

The honest first answer was no — not the quantum thingy. That one wants a dilution refrigerator, a physics faculty, and a national budget. But the question would not sit down, because it had a second, quieter reading. Strip the physics out of it and what remains is a job description: _a machine that holds a thousand books as one body, and answers when you ask it where a named thing lives._ That machine is not speculative. It is classical, it is buildable by ordinary people with ordinary computers, and — the fact that turns this paper from a prospectus into a report — a working prototype of it has been running in Hays, Kansas, for weeks, under the name of a gem trawler. This paper is its specification, written so that a competent stranger could build another one, together with an honest account of what the prototype has measurably done, what it cannot do, and where the quantum librarian of the lecture would and would not beat it.

Nothing in these pages is a blueprint for a quantum computer. Where quantum computing appears, in section 7, it appears as analysis, clearly labelled, and claims nothing else.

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

= 5. Prototype performance

The prototype — the Hays gem trawler and its desk — stands behind the following measured results, each taken from its own ledgers on the day of writing. A machine-harvested pool of 6,212 archive items was screened whole, with the classification given in section 3. Two waves of editorial grading followed. The first banked 159 verified items into a standing bank that now holds 1,046 verified gems against 3,649 listed. The second, described above, added 30 full-grade verifications and struck its bulk batches on a failed sample audit. No ground of the twelve yet holds 100 verified items; the machine reports this plainly, because its reports are written to be believed.

A single worked example shows the instrument in use. On the afternoon this paper was drafted, the desk required a passage from John Browne's _Adenochoiradelogia_ (London, 1684) — a book of some 790,000 characters of seventeenth-century print. The question was specific: what does the king's surgeon say about the gold touch-pieces given at the royal healings? The index road — full text held locally, searched directly — returned the passage in seconds: Browne complaining of those who "makes it their study to cheat the King of his Gold," coming twice to be touched, or selling the sacred coin, so that the King's medals kept appearing in goldsmiths' shops. The passage was checked against the book's own scanned title page and text before it was used in print the same day. From question to verified quotation, including the checking, took minutes. The classical man of the lecture, opening books one at a time, would have needed the luck of a gambler to do it in a week.

= 6. What the machine cannot do

A specification that hides its limits is an advertisement. The Finder cannot search a book that has no machine-readable text; the Screen's 147 no-text rejections are the shape of that wall. It cannot judge: the grading gate exists precisely because relevance, truth to title, and worth are not mechanical properties, and the day the sample audit failed, the machine's correct move was to stop and say so. It cannot read handwriting it has not been taught, weigh a forgery, or want anything. And it cannot make its master wise. It returns passages with addresses; the reading, and the responsibility, remain where they have always been — with the reader.

= 7. The quantum chapter (analysis, not engineering)

The lecture that prompted this paper deserves its honest paragraph. Quantum search — Grover's algorithm — is real: against a truly unstructured collection of a million items, where no index can exist, a quantum machine needs on the order of a thousand operations where a classical machine needs on the order of half a million. That square-root advantage is proven mathematics, and for problems whose structure forbids cataloguing — and for other problems, like factoring, where the advantage is far greater — the quantum machine is the future's instrument, used, as the lecturer rightly said, as an augmentation of classical computing and not its replacement.

But observe what the index does to the comparison. Grover's thousand operations win against the man who flips books _because that man has no catalogue_. The moment a library can be read once and indexed, the classical search collapses from half a million looks to a handful of catalogue consultations, and the quantum advantage for _this_ job evaporates — you cannot beat a card catalogue at finding a word, because the finding was done in advance, once, at leisure. The quantum librarian is a genius for libraries that cannot be catalogued. The Finder's whole design is to make sure its library is never one of those. The two machines are not rivals. They are answers to two different shapes of ignorance, and the wise house keeps the one it can build today while honouring the one it cannot.

= 8. How a stranger builds one

Choose your grounds and write them down. Write your rules of admission before you gather anything. Harvest candidates by machine from a public archive, and keep every address. Screen without mercy and record the classes. Read each admitted book once, completely, and store its text as your most guarded asset. Build the index. Answer questions from the index only, always with addresses. Grade by sample, strike by batch, reconcile by count. Keep a ledger you would be willing to show an enemy. Begin with a thousand books; the design does not change at a hundred thousand — only the patience required at stage three, which is paid once and never again.

= 9. Colophon

This paper began as a question asked aloud in Hays, Kansas, on 5 December 2026, and was specified the same day. The idea is Robert Tilford's; the specification is the desk's; the prototype is his own trawler, whose ledgers are the evidence for every figure quoted. It is issued as a draft for reading and correction, and it will be published, if it is published, by his hand and his word — the same rule that governs everything on his shelf. The napkin, as usual, was the easy part. The machine was already running.

#v(10pt)
#align(center)[#text(size: 10.5pt, style: "italic")[— End of draft —]]
