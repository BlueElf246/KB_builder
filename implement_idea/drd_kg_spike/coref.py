"""L2: group TABLE mentions that refer to the same table (coreference / in-document entity linking).

Each TABLE mention is embedded with a small multilingual encoder (surface + a bit of its context),
then mentions are clustered by cosine similarity (agglomerative, average linkage).
The canonical name of a cluster is its most complete surface (most dots, then longest).
COLUMN mentions are only case-folded here; which table a column belongs to is decided in L3 (HAS edge).
"""
from __future__ import annotations

from collections import Counter, defaultdict

import numpy as np

E5 = "intfloat/multilingual-e5-small"
_model = None


def encoder(name: str = E5):
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(name, device="cpu")
    return _model


def _canonical(surfaces: list[str]) -> str:
    c = Counter(s.strip() for s in surfaces)
    return max(c, key=lambda s: (s.count("."), len(s), c[s]))


def cluster_tables(mentions: list[dict], threshold: float = 0.88, context_chars: int = 0) -> dict[str, str]:
    """Return {surface -> canonical table id}. threshold = min cosine similarity inside a cluster."""
    surfaces = sorted({m["surface"].strip() for m in mentions if m["label"] == "TABLE"})
    if not surfaces:
        return {}
    if len(surfaces) == 1:
        return {surfaces[0]: surfaces[0]}
    ctx = defaultdict(str)
    if context_chars:
        for m in mentions:
            if m["label"] == "TABLE" and not ctx[m["surface"].strip()]:
                ctx[m["surface"].strip()] = m.get("context", "")[:context_chars]
    texts = [f"query: {s} {ctx[s]}".strip() for s in surfaces]
    emb = encoder().encode(texts, normalize_embeddings=True, batch_size=32)
    from sklearn.cluster import AgglomerativeClustering
    labels = AgglomerativeClustering(n_clusters=None, metric="cosine", linkage="average",
                                     distance_threshold=1 - threshold).fit_predict(np.asarray(emb))
    groups = defaultdict(list)
    for s, l in zip(surfaces, labels):
        groups[l].append(s)
    out = {}
    for members in groups.values():
        canon = _canonical(members)
        for s in members:
            out[s] = canon
    return out


def resolve(mentions: list[dict], threshold: float = 0.88) -> tuple[list[dict], dict]:
    """Attach `entity` to each TABLE/COLUMN mention. Returns (mentions, table_map)."""
    tmap = cluster_tables(mentions, threshold)
    for m in mentions:
        if m["label"] == "TABLE":
            m["entity"] = tmap.get(m["surface"].strip(), m["surface"].strip())
        elif m["label"] == "COLUMN":
            m["entity"] = m["surface"].strip()
        else:
            m["entity"] = None
    return mentions, tmap
