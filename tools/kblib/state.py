"""silver/_state/<doc_id>.json — hash từng section để biết section nào đổi (C16)."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from .parse import PARSER_VERSION, Doc


def build(doc: Doc, doc_id: str, bronze_rel: str, today: str | None = None, layout: str = "standard") -> dict:
    return {
        "layout": layout,
        "doc_id": doc_id,
        "bronze": bronze_rel,
        "bronze_sha1": doc.sha1,
        "parser_version": PARSER_VERSION,
        "written": today or date.today().isoformat(),
        "sections": {s.id: {"start": s.start, "end": s.end, "sha1": s.sha1} for s in doc.sections},
    }


def path_for(silver_dir: Path, doc_id: str) -> Path:
    return Path(silver_dir) / "_state" / f"{doc_id}.json"


def load(silver_dir: Path, doc_id: str) -> dict | None:
    p = path_for(silver_dir, doc_id)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def save(silver_dir: Path, state: dict, *, apply: bool = False) -> Path:
    p = path_for(silver_dir, state["doc_id"])
    if apply:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return p


def diff(old: dict | None, new: dict) -> dict[str, list[str]]:
    """{'changed': [...], 'added': [...], 'removed': [...]} theo sha1 từng section."""
    o = (old or {}).get("sections", {})
    n = new.get("sections", {})
    return {
        "changed": [k for k in n if k in o and o[k]["sha1"] != n[k]["sha1"]],
        "added": [k for k in n if k not in o],
        "removed": [k for k in o if k not in n],
    }
