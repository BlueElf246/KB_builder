"""Tầng tóm tắt (US2 — spec 006): tóm tắt mức topic + bài cho chiến lược `global`.

Contract: specs/006-graphrag-retrievers/contracts/kblib-api.md (kblib.summaries).
Tóm tắt suy từ chữ gold, không LLM; cắt theo ranh giới heading, bỏ mốc `^[…]`.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace

from . import retrieve as _retrieve

_H1_RE = re.compile(r"(?m)^# (.+)$")
_H2_RE = re.compile(r"(?m)^##\s")
_CITE_RE = re.compile(r"\^\[[^\]]*\]")


@dataclass
class LevelSummary:
    level: str                                   # "topic" | "article"
    key: str                                     # topic slug | "topic/slug"
    text: str
    articles: list[str] = field(default_factory=list)


def _lead(text: str) -> str:
    """Tiêu đề + đoạn tới trước `## ` đầu; bỏ mốc `^[…]`; gộp khoảng trắng."""
    m = _H1_RE.search(text)
    title = m.group(1).strip() if m else ""
    body = text[m.end():] if m else text
    h2 = _H2_RE.search(body)
    para = body[:h2.start()] if h2 else body
    para = _CITE_RE.sub(" ", para)
    para = " ".join(l.strip() for l in para.split("\n") if l.strip())
    return f"{title}. {para}".strip()


def build(vault: Path) -> list[LevelSummary]:
    """Tóm tắt topic (`gold/<topic>/_index.md`) + tóm tắt bài (thân bài trước `##` đầu)."""
    vault = Path(vault)
    entries: list[LevelSummary] = []
    for idx in sorted((vault / "gold").glob("*/_index.md")):
        topic = idx.parent.name
        try:
            text = idx.read_text(encoding="utf-8")
        except OSError:
            continue
        t = _lead(text)
        if t:
            arts = sorted(f"{topic}/{p.stem}" for p in idx.parent.glob("*.md") if p.name != "_index.md")
            entries.append(LevelSummary("topic", topic, t, arts))
    dummy = SimpleNamespace(_art_sums=None)
    for key, text in _retrieve._article_summaries(vault, dummy).items():
        entries.append(LevelSummary("article", key, text))
    return entries


def rank(layer: list[LevelSummary], qv: list[float], vectors: dict[str, list[float]],
         *, top: int) -> list[tuple[LevelSummary, float]]:
    """Xếp hạng entry theo cosine với vector câu hỏi; hoà điểm theo key."""
    out: list[tuple[LevelSummary, float]] = []
    for e in layer:
        v = vectors.get(e.key)
        if v is None:
            continue
        out.append((e, sum(a * b for a, b in zip(qv, v))))
    out.sort(key=lambda t: (-t[1], t[0].key))
    return out[:top]


def best_article(layer: list[LevelSummary], topic_key: str, qv: list[float],
                 vectors: dict[str, list[float]]) -> LevelSummary | None:
    """Trúng một topic → bài có vector tốt nhất trong topic đó."""
    best: LevelSummary | None = None
    best_score = -1.0
    for e in layer:
        if e.level != "article" or not e.key.startswith(topic_key + "/"):
            continue
        v = vectors.get(e.key)
        if v is None:
            continue
        s = sum(a * b for a, b in zip(qv, v))
        if s > best_score:
            best, best_score = e, s
    return best
