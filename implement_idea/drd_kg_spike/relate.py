"""L3: link nodes with zero-shot relation extraction (GLiREL) inside each chunk, then build the graph.

Edge schema (head type -> tail type). Only these type pairs are ever proposed to the model,
which is a schema constraint, not an extraction rule:
  has column            TABLE  -> COLUMN
  has formula           COLUMN -> FORMULA
  has business meaning  TABLE  -> BUSINESS, COLUMN -> BUSINESS
  joins with            TABLE  -> TABLE  (undirected)
  derived from          TABLE  -> TABLE  (head is built from tail)
"""
from __future__ import annotations

import re
from collections import defaultdict

GLIREL_MODEL = "jackboyla/glirel-large-v0"

REL = {
    "has column": ("HAS", [("TABLE", "COLUMN")]),
    "has formula": ("HAS", [("COLUMN", "FORMULA")]),
    "has business meaning": ("HAS", [("TABLE", "BUSINESS"), ("COLUMN", "BUSINESS")]),
    "joins with": ("JOIN", [("TABLE", "TABLE")]),
    "derived from": ("DERIVED_FROM", [("TABLE", "TABLE")]),
}

_m = None


def glirel():
    global _m
    if _m is None:
        from glirel import GLiREL
        # glirel 1.2.1 + huggingface_hub>=0.26: from_pretrained drops proxies/resume_download -> call the loader directly
        _m = GLiREL._from_pretrained(model_id=GLIREL_MODEL, revision=None, cache_dir=None, force_download=False,
                                     proxies=None, resume_download=False, local_files_only=False, token=None)
        _m.eval()
    return _m


TOKEN = re.compile(r"\S+")


def tokenize(text: str):
    toks, starts, ends = [], [], []
    for t in TOKEN.finditer(text):
        toks.append(t.group())
        starts.append(t.start())
        ends.append(t.end())
    return toks, starts, ends


def _tok_span(starts, ends, cs, ce):
    a = next((i for i, (s, e) in enumerate(zip(starts, ends)) if e > cs), None)
    b = next((i for i in range(len(starts) - 1, -1, -1) if starts[i] < ce), None)
    if a is None or b is None or b < a:
        return None
    return a, b


def locate(chunk, mentions):
    """Char span of each mention inside chunk.text (mentions carry unit-relative offsets or only a surface)."""
    out = []
    by_unit = {u.uid: (s, e) for u, s, e in chunk.spans}
    for m in mentions:
        if m["unit"] not in by_unit:
            continue
        us, ue = by_unit[m["unit"]]
        if m["where"] == "heading":
            i = chunk.text.find(m["surface"])
            cs = i if 0 <= i < us else -1
        elif m["start"] >= 0:
            cs = us + m["start"]
        else:
            i = chunk.text.find(m["surface"], us, ue)
            cs = i
        if cs < 0:
            continue
        out.append((m, cs, cs + len(m["surface"])))
    return out


def predict_chunk(chunk, mentions, threshold=0.3, top_k=1, rel_names=None):
    """Return [(head_mention, relation_label, tail_mention, score)] for one chunk.
    rel_names: restrict to these relation labels (default: all)."""
    rel_names = list(rel_names or REL)
    located = locate(chunk, mentions)
    if len(located) < 2:
        return []
    toks, st, en = tokenize(chunk.text)
    ner, keep = [], []
    seen = set()
    for m, cs, ce in located:
        sp = _tok_span(st, en, cs, ce)
        if not sp or (sp, m["label"]) in seen:
            continue
        seen.add((sp, m["label"]))
        ner.append([sp[0], sp[1], m["label"], m["surface"]])
        keep.append(m)
    if len(ner) < 2:
        return []
    # glirel 1.2.1 ignores per-label type constraints, so score every label for every pair (top_k=-1)
    # and keep, per pair, the best label whose (head type, tail type) is allowed by the edge schema.
    rels = glirel().predict_relations(toks, rel_names, threshold=0.0, ner=ner, top_k=-1)
    pos = {(n[0], n[1] + 1): k for n, k in zip(ner, keep)}      # output positions are end-exclusive
    best = {}
    for r in rels:
        h = pos.get(tuple(r["head_pos"][:2]))
        t = pos.get(tuple(r["tail_pos"][:2]))
        if h is None or t is None or h is t:
            continue
        name = r["label"]
        if name not in REL or (h["label"], t["label"]) not in REL[name][1]:
            continue           # type pair outside the edge schema
        k = (id(h), id(t))
        if k not in best or r["score"] > best[k][3]:
            best[k] = (h, name, t, float(r["score"]))
    return [x for x in best.values() if x[3] >= threshold]


# ------------------------------------------------------------------ alternative HAS scorer: zero-shot NLI
NLI_MODEL = "MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7"
HYP = {
    "has column": "{t} is a column of the table {h}.",
    "has formula": "{h} is computed as {t}.",
    "has business meaning": "\"{t}\" describes what {h} is or what it is used for.",
}
_nli = None


def nli():
    global _nli
    if _nli is None:
        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer
        tok = AutoTokenizer.from_pretrained(NLI_MODEL)
        mod = AutoModelForSequenceClassification.from_pretrained(NLI_MODEL).eval()
        ent = next(i for i, l in mod.config.id2label.items() if l.lower().startswith("entail"))
        _nli = (tok, mod, ent, torch)
    return _nli


def nli_scores(premise, hyps, batch=16):
    tok, mod, ent, torch = nli()
    out = []
    for i in range(0, len(hyps), batch):
        enc = tok([premise] * len(hyps[i:i + batch]), hyps[i:i + batch], truncation=True, max_length=256,
                  padding=True, return_tensors="pt")
        with torch.no_grad():
            p = mod(**enc).logits.softmax(-1)[:, ent]
        out += p.tolist()
    return out


def predict_unit_nli(chunk, mentions, threshold=0.0):
    """HAS edges inside one unit (+ its heading): every allowed (head, tail) pair is scored by NLI entailment."""
    located = locate(chunk, mentions)
    uniq = {}
    for m, cs, ce in located:
        uniq.setdefault((cs, ce, m["label"]), m)
    ms = list(uniq.values())
    pairs = [(h, name, t) for name, (rel, allowed) in REL.items() if rel == "HAS"
             for h in ms for t in ms if h is not t and (h["label"], t["label"]) in allowed]
    if not pairs:
        return []
    hyps = [HYP[name].format(h=h["surface"], t=t["surface"]) for h, name, t in pairs]
    scores = nli_scores(chunk.text, hyps)
    return [(h, name, t, s) for (h, name, t), s in zip(pairs, scores) if s >= threshold]


# ------------------------------------------------------------------ graph assembly
def build_graph(doc_id, mentions, relations):
    """Turn mentions + scored relations into gold-format nodes/edges.

    COLUMN id = <owner table>.<column>, owner = best-scoring 'has column' edge (no owner -> column dropped).
    FORMULA/BUSINESS = one node per mention, owner = best-scoring 'has formula' / 'has business meaning' edge.
    """
    ent = lambda m: m.get("entity") or m["surface"]
    best_owner = {}                      # id(mention) -> (score, owner mention)
    tt_edges = defaultdict(float)        # (rel, a, b) -> score
    for h, name, t, s in relations:
        rel = REL[name][0]
        if rel == "HAS":
            cur = best_owner.get(id(t))
            if cur is None or s > cur[0]:
                best_owner[id(t)] = (s, h)
        else:
            a, b = ent(h), ent(t)
            if a == b and rel == "DERIVED_FROM":
                continue
            if rel == "JOIN":
                a, b = sorted([a, b])
            tt_edges[(rel, a, b)] = max(tt_edges[(rel, a, b)], s)

    nodes, edges = {}, {}

    def add_node(nid, typ, name, text=""):
        nodes.setdefault(nid, dict(doc=doc_id, node_id=nid, type=typ, name=name, text=text))

    def add_edge(h, rel, t, score):
        k = (h, rel, t)
        if k not in edges or edges[k]["score"] < score:
            edges[k] = dict(doc=doc_id, head=h, relation=rel, tail=t, score=round(score, 3))

    for m in mentions:
        if m["label"] == "TABLE":
            add_node(ent(m), "TABLE", ent(m).split(".")[-1])

    def column_id(m):
        own = best_owner.get(id(m))
        if not own or own[1]["label"] != "TABLE":
            return None, None
        tid = ent(own[1])
        return f"{tid}.{ent(m)}", (tid, own[0])

    col_ids = {}
    for m in mentions:
        if m["label"] == "COLUMN":
            cid, own = column_id(m)
            if cid:
                col_ids[id(m)] = cid
                add_node(cid, "COLUMN", ent(m))
                add_edge(own[0], "HAS", cid, own[1])

    for i, m in enumerate(mentions):
        if m["label"] not in ("FORMULA", "BUSINESS"):
            continue
        own = best_owner.get(id(m))
        if not own:
            continue
        o = own[1]
        oid = ent(o) if o["label"] == "TABLE" else col_ids.get(id(o))
        if oid is None:
            # owner column without a table: borrow the id of the same column name seen elsewhere
            oid = next((c for k, c in col_ids.items() if c.endswith("." + ent(o))), None)
        if oid is None:
            continue
        nid = f"{m['label'][0]}:{m['unit']}:{i}"
        add_node(nid, m["label"], m["label"].lower(), m["surface"])
        add_edge(oid, "HAS", nid, own[0])

    for (rel, a, b), s in tt_edges.items():
        add_node(a, "TABLE", a.split(".")[-1])
        add_node(b, "TABLE", b.split(".")[-1])
        add_edge(a, rel, b, s)
    return list(nodes.values()), list(edges.values())
