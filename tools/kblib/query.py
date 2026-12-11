"""Query processor tất định (US1 — spec 006): phân loại độ rộng câu hỏi và chọn `strategy`.

Không I/O, không mạng, không LLM. Chỉ dùng `kblib.textindex` để chuẩn hoá (dấu, hoa/thường).
`kind` do người gọi truyền (mặc định `None`) — không tự đặt, vì đo cho thấy lọc cạnh theo `kind`
làm giảm recall heading (xem checks/us1-query.md).
Contract: specs/006-graphrag-retrievers/contracts/kblib-api.md (kblib.query), research R1.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace

from . import textindex

# Tín hiệu rộng/toàn cục -> `global` (research R1). Đã chuẩn hoá (không dấu).
SCOPE_MARKERS = frozenset({
    "toan bo", "tat ca", "tong quat", "tong quan", "tong hop", "toan cuc", "toan tap", "toan bo kho",
    "nhung chu de", "cac chu de",
    "main topics", "overview", "whole dataset", "summary of",
})


@dataclass
class QueryPlan:
    question: str
    normalized: str
    tokens: list[str] = field(default_factory=list)
    scope: str = "specific"
    strategy: str = "default"
    kind: str | None = None
    source: str = "auto"

    def to_dict(self) -> dict:
        return {
            "question": self.question,
            "normalized": self.normalized,
            "tokens": list(self.tokens),
            "scope": self.scope,
            "strategy": self.strategy,
            "kind": self.kind,
            "source": self.source,
        }


def _grams(tokens: list[str]) -> set[str]:
    """Tập unigram + bigram đã chuẩn hoá, dùng so với các tín hiệu."""
    out = set(tokens)
    out |= {f"{a} {b}" for a, b in zip(tokens, tokens[1:])}
    return out


def classify(question: str) -> QueryPlan:
    """Phân loại độ rộng câu hỏi và chọn `strategy`. Cùng `question` → cùng `QueryPlan` (tất định).

    `kind` luôn `None`: để người gọi truyền (không tự lọc cạnh).
    """
    normalized = textindex.normalize(question)
    tokens = list(dict.fromkeys(textindex.tokens(question)))
    scope = "broad" if _grams(tokens) & SCOPE_MARKERS else "specific"
    strategy = "global" if scope == "broad" else "default"
    return QueryPlan(question, normalized, tokens, scope, strategy, None, "auto")


def merge(plan: QueryPlan, *, strategy: str | None = None, kind: str | None = None) -> QueryPlan:
    """Người gọi truyền `strategy`/`kind` thì thắng; đánh dấu `source="caller"`."""
    if strategy is None and kind is None:
        return plan
    return replace(plan, strategy=strategy or plan.strategy,
                   kind=kind if kind is not None else plan.kind, source="caller")
