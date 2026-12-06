import sqlite3, re, unicodedata
DB = "finder.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS books(
  identifier TEXT PRIMARY KEY, title TEXT, creator TEXT, year INTEGER,
  language TEXT, ground TEXT, dedupe_key TEXT,
  status TEXT DEFAULT 'candidate',
  ocr_score REAL, n_chars INTEGER, note TEXT);
CREATE TABLE IF NOT EXISTS passages(
  id INTEGER PRIMARY KEY, identifier TEXT, seq INTEGER, char_offset INTEGER, text TEXT);
CREATE VIRTUAL TABLE IF NOT EXISTS fts USING fts5(
  text, norm, tokenize='porter unicode61 remove_diacritics 2');
CREATE TABLE IF NOT EXISTS grades(
  id INTEGER PRIMARY KEY, batch TEXT, identifier TEXT, grade TEXT, reviewed_at TEXT, note TEXT);
CREATE TABLE IF NOT EXISTS batches(
  batch TEXT PRIMARY KEY, ground TEXT, size INTEGER, sampled INTEGER, passed INTEGER, struck INTEGER DEFAULT 0);
"""

def connect():
    c = sqlite3.connect(DB)
    c.executescript(SCHEMA)
    return c

def normalise(s):
    s = unicodedata.normalize("NFKD", s).lower()
    s = s.replace("\u017f", "s").replace("\u00e6", "ae").replace("\u0153", "oe")
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace("v", "u").replace("j", "i")
    return re.sub(r"\s+", " ", s).strip()

def dedupe_key(title, creator, identifier=""):
    t = re.sub(r"[^a-z0-9 ]", "", normalise(title or "")).strip()[:80]
    a = re.sub(r"[^a-z0-9 ]", "", normalise(creator or "")).strip()[:30]
    if not t and not a:
        return "id:" + identifier
    return t + "|" + a
