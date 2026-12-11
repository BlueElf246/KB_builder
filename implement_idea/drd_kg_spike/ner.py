"""L1: named-entity recognition with zero-shot GLiNER-family models (CPU).

Node types: TABLE, COLUMN, FORMULA, BUSINESS.
  TABLE / COLUMN    spans, backend `gliner2` (fastino/gliner2-base-v1, default) or `gliner` (urchade/gliner_multi-v2.1)
  FORMULA/BUSINESS  mode `cellcls` (default): GLiNER2 text classification of each table cell / prose line
                    (a cell or a line is the natural unit of meaning, so there is no span-width limit);
                    mode `span`: the span backend also extracts FORMULA/BUSINESS spans (long spans are cut).
Every unit is sent as "[last heading]\n<unit text>" so the model sees which section it is in.
"""
from __future__ import annotations

GLINER_MODEL = "urchade/gliner_multi-v2.1"
GLINER2_MODEL = "fastino/gliner2-base-v1"

# type -> (gliner label text, gliner2 description)
ENT = {
    "TABLE": ("database table name", "name of a database table or view, often written schema.table, e.g. lc_dw.fact_x or dim_y"),
    "COLUMN": ("database column name", "name of a column / field of a table, usually snake_case or PascalCase"),
    "FORMULA": ("formula or calculation expression", "a calculation or SQL expression that computes a value"),
    "BUSINESS": ("business meaning or business rule description", "a plain-language description of meaning, purpose or a business rule"),
}
CLS_LABELS = {
    "formula": "a calculation, SQL expression, aggregation, condition or a description of how a value is computed from other fields",
    "business": "a natural-language description (any language) of what a table or field is, means or is used for, or a business rule",
    "other": "only an identifier, a data type, a key marker, a status value, a number, a date, a link or metadata",
}

_g1 = _g2 = None


def gliner():
    global _g1
    if _g1 is None:
        from gliner import GLiNER
        _g1 = GLiNER.from_pretrained(GLINER_MODEL)
    return _g1


def gliner2():
    global _g2
    if _g2 is None:
        from gliner2 import GLiNER2
        _g2 = GLiNER2.from_pretrained(GLINER2_MODEL)
    return _g2


def _prefix(u) -> str:
    return f"[{u.section.split(' > ')[-1]}]\n" if u.section else ""


def _mention(u, label, surface, score, start=-1, where="unit", cell=""):
    return dict(unit=u.uid, line=u.line, section=u.section, label=label, surface=surface.strip(),
                score=round(float(score), 3), start=start, end=start + len(surface) if start >= 0 else -1,
                where=where, cell=cell, context=u.text)


def _emit(out, u, pre, typ, text, start, score):
    if start < len(pre):
        out.append(_mention(u, typ, text, score, -1, "heading"))
    else:
        out.append(_mention(u, typ, text, score, start - len(pre)))


def spans(units, types, threshold=0.4, backend="gliner2"):
    out = []
    for u in units:
        pre = _prefix(u)
        text = pre + u.text
        if backend == "gliner":
            labels = {ENT[t][0]: t for t in types}
            for e in gliner().predict_entities(text, list(labels), threshold=threshold, flat_ner=True):
                _emit(out, u, pre, labels[e["label"]], e["text"], e["start"], e["score"])
        else:
            res = gliner2().extract_entities(text, {t.lower(): ENT[t][1] for t in types}, threshold=threshold,
                                             include_confidence=True, include_spans=True)
            for lab, items in res.get("entities", {}).items():
                for e in items:
                    _emit(out, u, pre, lab.upper(), e["text"], e["start"], e["confidence"])
    return out


def _segments(u):
    """Cells of a table row (with their header), or the whole line for prose/code."""
    if u.kind == "table_row":
        return list(u.cells.items())
    return [("", u.text)]


def classify_cells(units, threshold=0.5, batch=16):
    m = gliner2()
    items = [(u, h, v) for u in units for h, v in _segments(u)]
    texts = [f"{h}: {v}" if h else v for _, h, v in items]
    out = []
    for i in range(0, len(texts), batch):
        res = m.batch_classify_text(texts[i:i + batch], {"kind": CLS_LABELS}, include_confidence=True)
        for (u, h, v), r in zip(items[i:i + batch], res):
            k = r.get("kind") or {}
            label, score = k.get("label"), k.get("confidence", 0.0)
            if label in ("formula", "business") and score >= threshold:
                out.append(_mention(u, label.upper(), v, score, -1, "cell" if h else "line", h))
    return out


def extract(units, mode="cellcls", threshold=0.4, backend="gliner2"):
    if mode == "span":
        return spans(units, list(ENT), threshold, backend)
    return spans(units, ["TABLE", "COLUMN"], threshold, backend) + classify_cells(units)
