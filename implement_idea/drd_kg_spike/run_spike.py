"""Run the model-only DRD -> KG pipeline (L0 chunk, L1 NER, L2 coref, L3 relations) and score it against gold v2.

usage:
  python run_spike.py data/GORIC-2641_DRD_341382952.md --out out [--ner-mode cellcls|span]
                      [--ner-th 0.4] [--coref-th 0.88] [--rel-th 0.3] [--oracle-nodes]

--oracle-nodes  skip L1/L2 and feed the gold nodes (as mentions located in the text) into L3,
                to measure the relation layer on its own.
Outputs in --out: mentions.csv, nodes.csv, edges.csv, timing.json, report.md (evaluate_v2 output).
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
GOLD = os.path.join(HERE, "..", "..", "output", "drd_gold_v2")
sys.path.insert(0, HERE)

import chunker  # noqa: E402


def write_csv(path, rows, cols=None):
    cols = cols or (list(rows[0].keys()) if rows else ["doc"])
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def oracle_mentions(doc_id, units):
    """Gold nodes turned into mentions: each gold node text is searched in the units (first hit)."""
    with open(os.path.join(GOLD, f"gold_nodes_{doc_id}.csv"), encoding="utf-8-sig") as fh:
        gold = list(csv.DictReader(fh))
    import re
    out, found = [], set()
    for g in gold:
        typ = g["type"]
        surf = g["text"] if typ in ("FORMULA", "BUSINESS") else g["name"]
        ent = g["node_id"] if typ == "TABLE" else g["name"]
        forms = [g["node_id"], surf] if typ == "TABLE" else [surf]      # tables appear with or without schema
        for u in units:
            # only search cell values, never the "Header: " labels the chunker adds to table rows
            value_spans = [(0, len(u.text))]
            if u.kind == "table_row":
                value_spans, pos = [], 0
                for h, v in u.cells.items():
                    s = u.text.index(f"{h}: {v}", pos) + len(h) + 2
                    value_spans.append((s, s + len(v)))
                    pos = s + len(v)
            for f in forms:
                pat = re.escape(f) if typ in ("FORMULA", "BUSINESS") else rf"(?<![\w.]){re.escape(f)}(?![\w])"
                hits = [h for h in re.finditer(pat, u.text) if any(a <= h.start() and h.end() <= b for a, b in value_spans)]
                for h in hits:
                    out.append(dict(unit=u.uid, line=u.line, section=u.section, label=typ, surface=f, score=1.0,
                                    start=h.start(), end=h.end(), where="unit", cell="", context=u.text, entity=ent))
                    found.add(g["node_id"])
                if typ == "TABLE" and re.search(pat, u.section.split(" > ")[-1]):
                    out.append(dict(unit=u.uid, line=u.line, section=u.section, label=typ, surface=f, score=1.0,
                                    start=-1, end=-1, where="heading", cell="", context=u.text, entity=ent))
                    found.add(g["node_id"])
                if hits:
                    break
    return out, f"{len(found)}/{len(gold)}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("md")
    ap.add_argument("--out", default="out")
    ap.add_argument("--doc-id")
    ap.add_argument("--ner-mode", default="cellcls", choices=["cellcls", "span"])
    ap.add_argument("--ner-th", type=float, default=0.4)
    ap.add_argument("--coref-th", type=float, default=0.88)
    ap.add_argument("--rel-th", type=float, default=0.3)
    ap.add_argument("--oracle-nodes", action="store_true")
    ap.add_argument("--rel-scope", default="hybrid", choices=["chunk", "hybrid"],
                    help="hybrid = HAS pairs only inside one unit (+heading), TABLE-TABLE over the chunk")
    ap.add_argument("--has-scorer", default="glirel", choices=["glirel", "nli"],
                    help="model that scores HAS pairs in hybrid scope")
    ap.add_argument("--skip-rel", action="store_true", help="stop after L2 (node scores only)")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(a.out, exist_ok=True)
    doc_id = a.doc_id or os.path.splitext(os.path.basename(a.md))[0]
    timing = {}

    t = time.time()
    doc, units, chunks = chunker.load(a.md)
    timing["L0_chunk"] = round(time.time() - t, 2)

    if a.oracle_nodes:
        mentions, n_gold = oracle_mentions(doc_id, units)
        print(f"oracle: {n_gold} gold nodes located in the text, {len(mentions)} mentions")
    else:
        import ner
        import coref
        t = time.time()
        mentions = ner.extract(units, a.ner_mode, a.ner_th)
        timing["L1_ner"] = round(time.time() - t, 2)
        t = time.time()
        mentions, tmap = coref.resolve(mentions, a.coref_th)
        timing["L2_coref"] = round(time.time() - t, 2)
        with open(os.path.join(a.out, "coref_tables.json"), "w", encoding="utf-8") as fh:
            json.dump(tmap, fh, ensure_ascii=False, indent=1)
    write_csv(os.path.join(a.out, "mentions.csv"), [dict(m, doc=doc_id) for m in mentions],
              ["doc", "unit", "line", "label", "surface", "entity", "score", "where", "cell", "section"])

    import relate
    rels = []
    if not a.skip_rel:
        t = time.time()
        by_unit = {}
        for m in mentions:
            by_unit.setdefault(m["unit"], []).append(m)
        has = [n for n, (r, _) in relate.REL.items() if r == "HAS"]
        tt = [n for n, (r, _) in relate.REL.items() if r != "HAS"]
        if a.rel_scope == "chunk":
            plan = [(chunks, list(relate.REL))]
        else:   # hybrid: HAS inside one unit (+ its heading), table-table relations over the whole chunk
            plan = [(chunker.chunks_of(units, max_words=0), has), (chunks, tt)]
        for cs, names in plan:
            for c in cs:
                ms = [m for u in c.units for m in by_unit.get(u.uid, [])]
                if names == has and a.has_scorer == "nli":
                    rels += relate.predict_unit_nli(c, ms)
                else:
                    rels += relate.predict_chunk(c, ms, a.rel_th, rel_names=names)
        timing["L3_relate"] = round(time.time() - t, 2)
    nodes, edges = relate.build_graph(doc_id, mentions, rels)
    if a.skip_rel:
        # node-only run: keep TABLE nodes and column names under a placeholder owner (scored lenient by name only)
        nodes = [n for n in nodes if n["type"] == "TABLE"]
    write_csv(os.path.join(a.out, "nodes.csv"), nodes, ["doc", "node_id", "type", "name", "text"])
    write_csv(os.path.join(a.out, "edges.csv"), edges, ["doc", "head", "relation", "tail", "score"])
    write_csv(os.path.join(a.out, "relations_raw.csv"),
              [dict(doc=doc_id, head=h["surface"], head_type=h["label"], rel=n, tail=tl["surface"],
                    tail_type=tl["label"], score=round(s, 3), line=tl["line"]) for h, n, tl, s in rels])
    timing["mentions"] = len(mentions)
    timing["relations"] = len(rels)
    with open(os.path.join(a.out, "timing.json"), "w") as fh:
        json.dump(timing, fh, indent=1)
    print("timing", timing)

    subprocess.run([sys.executable, os.path.join(GOLD, "evaluate_v2.py"), "--gold", GOLD,
                    "--pred-nodes", os.path.join(a.out, "nodes.csv"), "--pred-edges", os.path.join(a.out, "edges.csv"),
                    "--out", os.path.join(a.out, "report.md")], stdout=subprocess.DEVNULL, check=True)
    print(open(os.path.join(a.out, "report.md"), encoding="utf-8").read().split("## lenient")[1][:2500])


if __name__ == "__main__":
    main()
