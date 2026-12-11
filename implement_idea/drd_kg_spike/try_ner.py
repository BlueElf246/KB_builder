"""Run only L1 (NER) on a DRD and show the mentions per unit.

Usage (from drd_kg_spike, with the implement_idea/.venv python):
  python try_ner.py data/GORIC-2641_DRD_341382952.md --limit 10           # first 10 units, quick check
  python try_ner.py data/GORIC-2641_DRD_341382952.md --section "2.2"      # only units whose section path contains "2.2"
  python try_ner.py data/GORIC-2641_DRD_341382952.md --out runs/l1_only   # all units, write mentions.csv
Options:
  --mode cellcls|span   cellcls (default): spans for TABLE/COLUMN + classify each cell as FORMULA/BUSINESS
  --th 0.4              threshold for TABLE/COLUMN spans
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
import time
from collections import Counter

os.environ.setdefault("HF_HUB_OFFLINE", "1")        # models are already in the HF cache

import chunker  # noqa: E402
import ner      # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--mode", default="cellcls", choices=["cellcls", "span"])
    ap.add_argument("--th", type=float, default=0.4)
    ap.add_argument("--limit", type=int, help="only the first N units")
    ap.add_argument("--section", help="only units whose section path contains this text")
    ap.add_argument("--out", help="folder to write mentions.csv")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    doc, units, _ = chunker.load(a.path)
    if a.section:
        units = [u for u in units if a.section in u.section]
    if a.limit:
        units = units[: a.limit]
    print(f"{len(units)} units -> L1 ({a.mode}, th={a.th}); first run loads the models (~30s)\n")

    t = time.time()
    mentions = ner.extract(units, a.mode, a.th)
    dt = time.time() - t

    by_unit = {}
    for m in mentions:
        by_unit.setdefault(m["unit"], []).append(m)
    for u in units:
        print(f"u{u.uid} L{u.line} [{u.section.split(' > ')[-1]}]")
        print(f"   {u.text[:150]}")
        for m in by_unit.get(u.uid, []):
            where = m["where"] + (f":{m['cell']}" if m["cell"] else "")
            print(f"   -> {m['label']:<8} {m['score']:.2f} {where:<16} {m['surface'][:80]}")
        print()

    c = Counter(m["label"] for m in mentions)
    w = Counter(m["where"] for m in mentions)
    print(f"{len(mentions)} mentions in {dt:.1f}s  by label {dict(c)}  by where {dict(w)}")

    if a.out:
        os.makedirs(a.out, exist_ok=True)
        p = os.path.join(a.out, "mentions.csv")
        cols = ["unit", "line", "label", "surface", "score", "where", "cell", "section", "context"]
        with open(p, "w", newline="", encoding="utf-8-sig") as fh:
            wr = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
            wr.writeheader()
            wr.writerows(mentions)
        print(f"written {p}")


if __name__ == "__main__":
    main()
