"""Organizer (US3 — spec 006): đóng gói kết quả retriever trước khi trả về.

Thuần, không ghi file. Contract: specs/006-graphrag-retrievers/contracts/kblib-api.md (kblib.organizer).
`enable=False` (mặc định hành vi cũ) trả y hệt kết quả đầu vào.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from . import textindex


@dataclass
class Merged:
    kept: str
    dropped: list[str] = field(default_factory=list)
    reason: str = ""


@dataclass
class OrganizerOutput:
    hits: list = field(default_factory=list)
    merged: list = field(default_factory=list)
    groups: dict = field(default_factory=dict)
    notes: list = field(default_factory=list)


def _norm(text: str) -> str:
    return " ".join(textindex.normalize(text).split())


def organize(result, vault, *, enable: bool = True, max_per_article: int = 0,
             rerank: bool = False) -> OrganizerOutput:
    """Gộp hit trùng, giới hạn mỗi bài, đóng gói cha/con. Không sửa nội dung gold.

    `max_per_article=0` (mặc định) không giới hạn — chỉ gộp trùng và đóng gói.
    """
    if not enable:
        return OrganizerOutput(hits=list(result.hits), notes=list(result.notes))
    merged: list[Merged] = []
    kept: list = []
    idx_section: dict[str, int] = {}
    idx_text: dict[str, int] = {}
    for h in result.hits:
        target = None
        reason = ""
        if h.section in idx_section:
            target, reason = idx_section[h.section], "same_section"
        else:
            tk = _norm(h.text) if h.text else ""
            if tk and tk in idx_text:
                target, reason = idx_text[tk], "duplicate_text"
        if target is not None:
            merged.append(Merged(kept=kept[target].section, dropped=[h.section], reason=reason))
            continue
        idx_section[h.section] = len(kept)
        tk = _norm(h.text) if h.text else ""
        if tk:
            idx_text[tk] = len(kept)
        kept.append(h)
    # đa dạng: giới hạn số hit mỗi bài
    per_article: dict[str, int] = {}
    final: list = []
    dropped = 0
    for h in kept:
        n = per_article.get(h.article, 0)
        if max_per_article and n >= max_per_article:
            dropped += 1
            continue
        per_article[h.article] = n + 1
        final.append(h)
    notes = list(result.notes)
    if dropped:
        notes.append(f"organizer: bỏ {dropped} hit vì max_per_article={max_per_article}")
    # đóng gói cha/con (dùng Hit.parent, spec 005)
    groups: dict[str, list[str]] = {}
    for h in final:
        pid = (h.parent or {}).get("id")
        if pid:
            groups.setdefault(pid, []).append(h.section)
    if groups:
        notes.append(f"organizer: đóng gói {len(groups)} mục cha")
    if rerank:
        # rerank tất định, không dùng model: hit điểm vào lên đầu, rồi theo điểm.
        final.sort(key=lambda h: (0 if h.is_seed else 1, -h.score))
        notes.append("organizer: rerank (điểm vào trước, rồi điểm)")
    return OrganizerOutput(hits=final, merged=merged, groups=groups, notes=notes)
