"""L0: split a DRD markdown into units and chunks for the models.

Only document *format* is used here (headings, table rows, list lines, code lines) -- no domain rules.
A unit is one line of meaning: a prose/list line, a code line, or a table row written as
"Header: value | Header: value" so the model sees which column a value sits in.
A chunk = section heading path + consecutive units of that section, up to MAX_WORDS words.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

import doctree as dt

MAX_WORDS = 220      # GLiNER encoders see ~384 subword tokens; Vietnamese + snake_case ~1.6 tokens/word


@dataclass
class Unit:
    uid: int
    line: int
    section: str          # heading path
    kind: str             # prose | quote | table_row | code
    text: str             # text given to the model
    cells: dict = field(default_factory=dict)   # table_row: header -> value


@dataclass
class Chunk:
    cid: int
    section: str
    units: list
    text: str = ""
    spans: list = field(default_factory=list)   # (unit, start, end) char offsets of each unit inside text


def _clean(s: str) -> str:
    s = dt.unescape_md(s)
    s = s.replace("**", "").replace("`", "")
    return re.sub(r"[ \t]+", " ", s).strip()


def units_of(doc: dt.Doc) -> list[Unit]:
    out: list[Unit] = []
    for b in doc.blocks:
        sec = b.section.label()
        if b.kind in ("prose", "quote"):
            for i, ln in enumerate(b.text.splitlines()):
                t = _clean(ln.lstrip("> ").lstrip("-* ").strip())
                if t and t != "---":
                    out.append(Unit(len(out), b.line + i, sec, b.kind, t))
        elif b.kind == "code":
            for i, ln in enumerate(b.text.splitlines()):
                t = _clean(ln)
                t = re.sub(r"[│├└─▼←]+", " ", t).strip()     # box-drawing characters of ASCII flow diagrams
                if t:
                    out.append(Unit(len(out), b.line + 1 + i, sec, "code", t))
        elif b.kind == "table":
            for i, r in enumerate(b.rows):
                cells = {}
                for j, v in enumerate(r):
                    h = b.header[j] if j < len(b.header) and b.header[j] else f"col{j + 1}"
                    if v and h != "#":
                        cells[h] = v
                if not cells:
                    continue
                text = " | ".join(f"{h}: {v}" for h, v in cells.items())
                out.append(Unit(len(out), b.line + 2 + i, sec, "table_row", text, cells))
    return out


def chunks_of(units: list[Unit], max_words: int = MAX_WORDS) -> list[Chunk]:
    chunks: list[Chunk] = []
    cur: list[Unit] = []

    def flush():
        if not cur:
            return
        sec = cur[0].section
        head = f"[{sec}]\n" if sec else ""
        text, spans = head, []
        for u in cur:
            s = len(text)
            text += u.text
            spans.append((u, s, len(text)))
            text += "\n"
        chunks.append(Chunk(len(chunks), sec, list(cur), text, spans))
        cur.clear()

    words = 0
    for u in units:
        n = len(u.text.split())
        if cur and (u.section != cur[0].section or words + n > max_words):
            flush()
            words = 0
        cur.append(u)
        words += n
    flush()
    return chunks


def load(path: str):
    with open(path, encoding="utf-8") as fh:
        doc = dt.parse(fh.read(), path)
    units = units_of(doc)
    return doc, units, chunks_of(units)


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    doc, units, chunks = load(sys.argv[1])
    print(f"{len(units)} units, {len(chunks)} chunks, max words/chunk "
          f"{max(len(c.text.split()) for c in chunks)}")
    for c in chunks[:3] + chunks[10:12]:
        print(f"--- chunk {c.cid} ({len(c.units)} units)\n{c.text[:600]}")
