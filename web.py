"""Local search page, GROUPED variant (desk-staged 2026-12-05, not yet live).
One card per book: best passage first, with a count of further matches in that book.
Run: python web_grouped.py   then open http://localhost:8000
Standard library only. Needs common.py and finder.db in the same folder.
Modes: any word (OR), all words (AND), exact phrase (in order). Results are paged, 10 per page."""
import html, re, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
from common import connect, normalise

S, E = "\x02", "\x03"
WORD = re.compile(r"\w+", re.UNICODE)
CONTEXT = 220
PER_PAGE = 10
MODES = {"any": "any of the words", "all": "all the words", "exact": "exact phrase"}

PAGE = """<!doctype html><meta charset=utf-8><title>Thousand-Book Finder</title>
<style>body{font:16px Georgia,serif;max-width:780px;margin:2em auto;padding:0 1em;color:#222}
input[type=text]{width:60%%;padding:.5em;font-size:1em}button,select{padding:.5em;font-size:1em}
.hit{margin:1.2em 0;padding-bottom:.8em;border-bottom:1px solid #ddd}.meta{color:#666;font-size:.85em}
mark{background:#ffe58a}.warn{color:#8a4b00}.pager{margin:1.5em 0}.pager a{margin-right:1em}</style>
<h1>Thousand-Book Finder</h1>
<form><input type=text name=q value="%(q)s" autofocus placeholder="word or phrase">
<select name=mode>%(opts)s</select>
<button>Search</button></form>%(body)s
<p class=meta>Matches words, not meaning. A miss is not proof of absence: OCR errors can hide a word.</p>"""

SQL = """SELECT p.id, p.identifier, b.title, b.year, p.seq, p.char_offset, p.text,
                snippet(fts, 1, ?, ?, ' ', 64)
         FROM fts JOIN passages p ON p.id = fts.rowid JOIN books b ON b.identifier = p.identifier
         WHERE fts MATCH ? ORDER BY bm25(fts) LIMIT ? OFFSET ?"""
COUNT = "SELECT COUNT(*) FROM fts WHERE fts MATCH ?"

def query_words(q):
    nq = normalise(q)
    return [w for w in "".join(c if c.isalnum() or c == " " else " " for c in nq).split() if w]

def build_match(words, mode):
    if mode == "exact": inner = '"' + " ".join(words) + '"'
    elif mode == "all": inner = " AND ".join(words)
    else: inner = " OR ".join(words)
    return "norm:(" + inner + ")"

def hit_words(norm_snippet):
    found = set()
    for m in re.finditer(S + "(.*?)" + E, norm_snippet, re.S):
        found.update(WORD.findall(m.group(1)))
    return found

def similar(tok, w):
    if tok == w: return True
    k = max(3, min(len(tok), len(w)) - 2)
    return tok[:k] == w[:k] and abs(len(tok) - len(w)) <= 4

def ordered_hits(toks, phrase):
    norm = [normalise(t.group()) for t in toks]
    n, keep = len(phrase), set()
    for i in range(len(toks) - n + 1):
        if all(similar(norm[i + j], phrase[j]) for j in range(n)):
            keep.update(range(i, i + n))
    return keep

def excerpt(original, targets, phrase=None):
    toks = list(WORD.finditer(original))
    if phrase and len(phrase) > 1:
        hits = [toks[i] for i in sorted(ordered_hits(toks, phrase))]
    else:
        hits = [t for t in toks if normalise(t.group()) in targets]
    first = hits[0].start() if hits else 0
    a = max(0, first - CONTEXT); b = min(len(original), first + CONTEXT)
    a = original.rfind(" ", 0, a) + 1 if a else 0
    b = original.find(" ", b) if b < len(original) else len(original)
    b = len(original) if b == -1 else b
    out, pos = [], a
    for t in hits:
        if t.start() < a or t.end() > b: continue
        out.append(html.escape(original[pos:t.start()]))
        out.append("<mark>" + html.escape(t.group()) + "</mark>")
        pos = t.end()
    out.append(html.escape(original[pos:b]))
    return ("... " if a else "") + "".join(out).replace("\n", " ") + (" ..." if b < len(original) else "")

def pager(q, mode, page, pages):
    if pages <= 1: return ""
    def link(p, label):
        qs = urllib.parse.urlencode({"q": q, "mode": mode, "page": p})
        return f"<a href='/?{html.escape(qs)}'>{label}</a>"
    parts = []
    if page > 1: parts.append(link(page - 1, "&laquo; previous"))
    parts.append(f"page {page} of {pages}")
    if page < pages: parts.append(link(page + 1, "next &raquo;"))
    return "<div class=pager>" + " ".join(parts) + "</div>"

def group_rows(rows):
    """rows: (pid, identifier, title, year, seq, char_offset, text, norm_snippet) in rank order.
    Returns one entry per book, first-seen order, best passage kept, extras counted."""
    g, order = {}, []
    for row in rows:
        ident = row[1]
        if ident not in g:
            g[ident] = {"row": row, "extra": 0}
            order.append(ident)
        else:
            g[ident]["extra"] += 1
    return [g[i] for i in order]

def render(q, mode="any", page=1):
    words = query_words(q)
    if not words: return ""
    mode = mode if mode in MODES else "any"
    match = build_match(words, mode)
    db = connect()
    total = db.execute(COUNT, (match,)).fetchone()[0]
    if not total: return "<p class=warn>No hits.</p>"
    rows = db.execute(SQL, (S, E, match, 1000, 0)).fetchall()
    books = group_rows(rows)
    pages = (len(books) + PER_PAGE - 1) // PER_PAGE
    page = max(1, min(page, pages))
    out = []
    for entry in books[(page - 1) * PER_PAGE: page * PER_PAGE]:
        pid, ident, title, year, seq, off, original, nsnip = entry["row"]
        targets = hit_words(nsnip) or set(words)
        more = f" &middot; {entry['extra']} more match{'es' if entry['extra'] != 1 else ''} in this book" if entry["extra"] else ""
        out.append(f"<div class=hit><b>{html.escape(title or ident)}</b> ({year})<br>{excerpt(original, targets, words if mode == 'exact' else None)}<br>"
                   f"<span class=meta>passage {seq}, char {off}{more} &middot; "
                   f"<a href='https://archive.org/details/{html.escape(ident)}' target=_blank>open book</a></span></div>")
    first, last = (page - 1) * PER_PAGE + 1, (page - 1) * PER_PAGE + min(PER_PAGE, len(books) - (page - 1) * PER_PAGE)
    head = f"<p class=meta>{total} passages in {len(books)} books match; showing books {first}-{last}, best first</p>"
    return head + "".join(out) + pager(q, mode, page, pages)

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        q = qs.get("q", [""])[0].strip()
        mode = qs.get("mode", ["any"])[0]
        mode = mode if mode in MODES else "any"
        try: page = int(qs.get("page", ["1"])[0])
        except ValueError: page = 1
        try: body = render(q, mode, page)
        except Exception as e: body = f"<p class=warn>Error: {html.escape(str(e))}</p>"
        opts = "".join(f"<option value={k}{' selected' if k == mode else ''}>{v}</option>" for k, v in MODES.items())
        data = (PAGE % {"q": html.escape(q, quote=True), "opts": opts, "body": body}).encode("utf-8")
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def log_message(self, *a): pass

if __name__ == "__main__":
    print("Open http://localhost:8000  (Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", 8000), H).serve_forever()
