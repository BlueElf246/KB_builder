"""Score L1 (NER) and L2 (coref) on their own, at mention level, against gold v2 nodes.

usage: python eval_layers.py <run_dir>/mentions.csv [--doc GORIC-2641_DRD_341382952] [--sim 0.5]

L1  per node type, is each gold node found at least once?
      TABLE   by table name without schema (lc_dw.dim_shop ~ dim_shop)
      COLUMN  by column name, case-insensitive (owner table not needed at this layer)
      FORMULA / BUSINESS  by text, token-F1 >= --sim, one-to-one
    precision counts distinct predicted names/texts that match no gold node.
L2  for each distinct TABLE surface the model found: is it mapped (entity) to the right gold table?
      right = the gold table whose bare name equals the surface's bare name; a surface with no such
      gold table (e.g. 'fact', a CTE name) is listed as 'no gold table'.
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
GOLD = os.path.join(HERE, "..", "..", "output", "drd_gold_v2")
sys.path.insert(0, GOLD)
from evaluate_v2 import token_f1  # noqa: E402


def bare(t):
    return t.strip().lower().split(".")[-1]


def prf(tp_p, n_p, tp_g, n_g):
    p = tp_p / n_p if n_p else 0.0
    r = tp_g / n_g if n_g else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mentions")
    ap.add_argument("--doc", default="GORIC-2641_DRD_341382952")
    ap.add_argument("--sim", type=float, default=0.5)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    gold = list(csv.DictReader(open(os.path.join(GOLD, f"gold_nodes_{a.doc}.csv"), encoding="utf-8-sig")))
    ments = list(csv.DictReader(open(a.mentions, encoding="utf-8-sig")))
    G = defaultdict(set)
    for g in gold:
        if g["type"] == "TABLE":
            G["TABLE"].add(bare(g["node_id"]))
        elif g["type"] == "COLUMN":
            G["COLUMN"].add(g["name"].lower())
    P = defaultdict(set)
    for m in ments:
        if m["label"] == "TABLE":
            P["TABLE"].add(bare(m["surface"]))
        elif m["label"] == "COLUMN":
            P["COLUMN"].add(m["surface"].strip().lower())

    print(f"# L1 / L2 mention-level evaluation — {a.doc}\n")
    print("## L1 NER\n\n| type | gold | pred (distinct) | P | R | F1 |\n|---|---|---|---|---|---|")
    details = {}
    for t in ("TABLE", "COLUMN"):
        tp = G[t] & P[t]
        p, r, f = prf(len(tp), len(P[t]), len(tp), len(G[t]))
        print(f"| {t} | {len(G[t])} | {len(P[t])} | {p:.2f} | {r:.2f} | {f:.2f} |")
        details[t] = (sorted(G[t] - P[t]), sorted(P[t] - G[t]))
    for t in ("FORMULA", "BUSINESS"):
        gt = sorted({g["text"] for g in gold if g["type"] == t})
        pt = sorted({m["surface"] for m in ments if m["label"] == t})
        cand = sorted(((token_f1(x, y), i, j) for i, x in enumerate(gt) for j, y in enumerate(pt)), reverse=True)
        ug, up = set(), set()
        for s, i, j in cand:
            if s < a.sim:
                break
            if i not in ug and j not in up:
                ug.add(i)
                up.add(j)
        p, r, f = prf(len(up), len(pt), len(ug), len(gt))
        print(f"| {t} | {len(gt)} | {len(pt)} | {p:.2f} | {r:.2f} | {f:.2f} |")
        details[t] = ([gt[i] for i in range(len(gt)) if i not in ug], [pt[j] for j in range(len(pt)) if j not in up])

    # predicted FORMULA/BUSINESS swapped with each other (type confusion)
    gtype = {g["text"]: g["type"] for g in gold if g["type"] in ("FORMULA", "BUSINESS")}
    conf = defaultdict(int)
    for m in ments:
        if m["label"] in ("FORMULA", "BUSINESS"):
            best = max(((token_f1(x, m["surface"]), x) for x in gtype), default=(0, None))
            if best[0] >= a.sim and gtype[best[1]] != m["label"]:
                conf[(gtype[best[1]], m["label"])] += 1
    if conf:
        print("\nType confusion (gold -> predicted): " + ", ".join(f"{g}->{p}: {n}" for (g, p), n in conf.items()))

    print("\n## L2 coref (TABLE surfaces)\n")
    gold_tables = {bare(g["node_id"]): g["node_id"] for g in gold if g["type"] == "TABLE"}
    seen, right, wrong, nogold = {}, 0, [], []
    for m in ments:
        if m["label"] == "TABLE":
            seen[m["surface"].strip()] = m.get("entity") or m["surface"]
    for s, e in sorted(seen.items()):
        g = gold_tables.get(bare(s))
        if g is None:
            nogold.append((s, e))
        elif bare(e) == bare(g):
            right += 1
        else:
            wrong.append((s, e, g))
    n = right + len(wrong)
    print(f"- surfaces with a gold table: {n}, mapped right: {right} ({right / n:.2f})" if n else "- no table surfaces")
    for s, e, g in wrong:
        print(f"  - WRONG `{s}` -> `{e}` (gold `{g}`)")
    print(f"- surfaces with no gold table: {len(nogold)}")
    for s, e in nogold:
        print(f"  - `{s}` -> `{e}`")

    print("\n## L1 misses / extras\n")
    for t, (fn, fp) in details.items():
        print(f"- **{t}** missed ({len(fn)}): {'; '.join(x[:60] for x in fn[:25])}")
        print(f"- **{t}** extra ({len(fp)}): {'; '.join(x[:60] for x in fp[:25])}")


if __name__ == "__main__":
    main()
