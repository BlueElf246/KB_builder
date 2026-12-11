"""Chuẩn hoá chữ cho tìm kiếm không dấu và dựng câu MATCH an toàn cho FTS5.

Contract: specs/002-kb-graph-retrieval/contracts/kblib-api.md (kblib.textindex)
Chỉ stdlib, hàm thuần, không I/O.
"""
from __future__ import annotations

import re
import unicodedata

_PUNCT = re.compile(r"[\W_]+", re.UNICODE)
MAX_QUERY_TOKENS = 64


def normalize(s: str) -> str:
    """Chữ thường, bỏ dấu (NFD), `đ` -> `d`, ký tự không phải chữ/số -> khoảng trắng, gộp khoảng trắng.

    `đ` không tách thành chữ cái + dấu kết hợp nên phải đổi tay trước khi NFD.
    """
    s = (s or "").replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return _PUNCT.sub(" ", s.lower()).strip()


def tokens(s: str) -> list[str]:
    return normalize(s).split()


def fts_query(question: str) -> str:
    """Câu MATCH cho FTS5: mỗi token đặt trong dấu nháy, nối bằng OR.

    Token chỉ gồm chữ/số nên không chứa dấu nháy hay ký tự cú pháp; các từ AND/OR/NOT/NEAR bị đặt trong
    dấu nháy nên chỉ là từ thường. Không có token thì trả chuỗi rỗng.
    """
    seen: list[str] = []
    for t in tokens(question):
        if t not in seen:
            seen.append(t)
        if len(seen) >= MAX_QUERY_TOKENS:
            break
    return " OR ".join(f'"{t}"' for t in seen)
