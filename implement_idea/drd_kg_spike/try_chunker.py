"""Run doctree + chunker on a DRD and show what the models will see.

Usage:
  python try_chunker.py data/GORIC-2641_DRD_341382952.md            # summary + all chunks
  python try_chunker.py <file.md> --tree                             # section tree + blocks only
  python try_chunker.py <file.md> --units                            # every unit (one line of meaning)
  python try_chunker.py <file.md> --chunk 5                          # one chunk in full
  python try_chunker.py <file.md> --out runs/chunks.md               # also write the report to a file
"""
from __future__ import annotations

import argparse
import io
import sys
from collections import Counter

import chunker


def show_tree(doc, w):
    w(f"# {doc.title}\n")
    by_sec = {}
    for b in doc.blocks:
        by_sec.setdefault(b.section.sid, []).append(b)
    for s in doc.sections:
        indent = "  " * max(s.level - 1, 0)
        if s.title:
            w(f"{indent}[{s.sid}] {s.title}")
        for b in by_sec.get(s.sid, []):
            if b.kind == "table":
                desc = f"table {len(b.rows)} rows, header={b.header}"
            elif b.kind == "code":
                desc = f"code ({b.subkind}) {len(b.text.splitlines())} lines"
            else:
                desc = f"{b.kind}: {b.text.splitlines()[0][:70]}"
            w(f"{indent}    L{b.line:<4} {desc}")
    w("")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--tree", action="store_true", help="show the section tree and blocks")
    ap.add_argument("--units", action="store_true", help="list every unit")
    ap.add_argument("--chunk", type=int, help="print one chunk by id")
    ap.add_argument("--out", help="also write the output to this file")
    a = ap.parse_args()

    sys.stdout.reconfigure(encoding="utf-8")
    buf = io.StringIO()

    def w(s=""):
        print(s)
        buf.write(s + "\n")

    doc, units, chunks = chunker.load(a.path)

    # summary
    kinds = Counter(b.kind for b in doc.blocks)
    ukinds = Counter(u.kind for u in units)
    sizes = [len(c.text.split()) for c in chunks]
    w(f"File     : {a.path}")
    w(f"Sections : {len(doc.sections) - 1}")
    w(f"Blocks   : {dict(kinds)}")
    w(f"Units    : {len(units)} {dict(ukinds)}")
    w(f"Chunks   : {len(chunks)}  words/chunk min={min(sizes)} max={max(sizes)} "
      f"(MAX_WORDS={chunker.MAX_WORDS})\n")

    if a.tree:
        show_tree(doc, w)
    elif a.units:
        for u in units:
            w(f"u{u.uid:<4} L{u.line:<4} {u.kind:<9} {u.text[:120]}")
    elif a.chunk is not None:
        c = chunks[a.chunk]
        w(f"--- chunk {c.cid} | {len(c.units)} units | {len(c.text.split())} words | "
          f"lines {c.units[0].line}-{c.units[-1].line}")
        w(c.text)
    else:
        for c in chunks:
            w(f"--- chunk {c.cid} | {len(c.units)} units | {len(c.text.split())} words | "
              f"lines {c.units[0].line}-{c.units[-1].line}")
            w(c.text + "\n")

    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(buf.getvalue())
        print(f"\n(written to {a.out})")


if __name__ == "__main__":
    main()
