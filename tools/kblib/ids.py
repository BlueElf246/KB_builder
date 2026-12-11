"""Hash, slug, doc_id, source_key (C2, C3, FR-004)."""
from __future__ import annotations

import hashlib
import re
import unicodedata
from pathlib import Path

TICKET_RE = re.compile(r"\b([A-Z]{2,}[A-Z0-9]*-\d{2,})\b")


def sha12(obj: str | bytes | Path) -> str:
    """12 hex đầu của sha1 sau khi bỏ mọi CR (C2). Nhận Path, bytes hoặc text."""
    if isinstance(obj, Path):
        data = obj.read_bytes()
    elif isinstance(obj, str):
        data = obj.encode("utf-8")
    else:
        data = obj
    return hashlib.sha1(data.replace(b"\r", b"")).hexdigest()[:12]


def slug(s: str) -> str:
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def ticket(s: str) -> str | None:
    m = TICKET_RE.search(s or "")
    return m.group(1) if m else None


def doc_id(bronze_path: str | Path, meta: dict | None = None) -> str:
    """Mã ticket trong tên file hoặc title; không có thì slug tên file."""
    stem = Path(bronze_path).stem
    t = ticket(stem) or ticket((meta or {}).get("title", ""))
    return t or slug(stem)


def source_key(url: str) -> str:
    """Chuẩn hoá URL nguồn để nhận phiên bản: Confluence pageId và /pages/N/ là một; bỏ fragment, &t=."""
    url = (url or "").strip().strip('"').strip("'")
    if not url:
        return ""
    m = re.search(r"(?:pageId=|/pages/)(\d+)", url)
    if m:
        host = re.sub(r"^https?://", "", url).split("/", 1)[0]
        return f"{host}#page{m.group(1)}"
    url = url.split("#", 1)[0]
    url = re.sub(r"([?&])t=\d+s?(&|$)", lambda k: k.group(1) if k.group(2) else "", url).rstrip("?&")
    return url.rstrip("/")
