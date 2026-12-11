"""Đọc bài gold: sources, heading kèm ^[...], dòng ## Liên kết."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from . import fm as _fm
from .parse import CITE_RE, HEADING_RE, clean_title, code_mask

META_HEADINGS = {"Liên kết", "Key Takeaways", "Liên quan", "Nguồn"}
LK_RE = re.compile(r"\[\[#([^\]|]+)(?:\|[^\]]*)?\]\]\s*\*\*([A-Z_]+)\*\*\s*→\s*\[\[([^\]|]+)(?:\|[^\]]*)?\]\]")


def expand_ids(spec: str) -> list[str]:
    """'s1-s10+s26' -> ['s1', ..., 's10', 's26']."""
    ids = []
    for part in spec.split("+"):
        part = part.strip()
        m = re.fullmatch(r"([sp])(\d+)(?:-[sp]?(\d+))?", part)
        if not m:
            if part:
                ids.append(part)
            continue
        p, a, b = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
        ids += [f"{p}{n}" for n in range(a, b + 1)]
    return ids


def parse_refs(raw: str) -> list[tuple[str, str]]:
    """'[A#s1-s3, B#s5]' -> [(A,s1),(A,s2),(A,s3),(B,s5)]; ref không có '#' -> (A,'')."""
    raw = (raw or "").strip().strip("[]")
    out = []
    for item in re.split(r"[,;]\s*|\s+(?=[\w.-]+#)", raw):
        item = item.strip()
        if not item:
            continue
        if "#" in item:
            doc, spec = item.split("#", 1)
            out += [(doc.strip(), sid) for sid in expand_ids(spec)]
        else:
            out.append((item, ""))
    return out


@dataclass
class Heading:
    title: str
    level: int
    line: int
    cites: list[tuple[str, str]] = field(default_factory=list)


@dataclass
class GoldArticle:
    key: str
    path: Path
    sources: list[tuple[str, str]]
    headings: list[Heading]
    lienket: list[dict]
    updated: str
    has_lienket: bool
    text: str = field(repr=False, default="")


def read(path: Path, root: Path | None = None) -> GoldArticle:
    path = Path(path)
    text = path.read_text(encoding="utf-8").replace("\r", "")
    meta = _fm.parse(text)
    lines = text.split("\n")
    _, fm_len = _fm.split(text)
    mask = code_mask(lines, fm_len)
    heads: list[Heading] = []
    for i in range(fm_len, len(lines)):
        if mask[i]:
            continue
        m = HEADING_RE.match(lines[i])
        if m:
            cites = []
            for c in CITE_RE.findall(m.group(2)):
                cites += parse_refs(c[2:-1])
            heads.append(Heading(clean_title(m.group(2)), len(m.group(1)), i + 1, cites))
    lienket, has_lk, in_lk = [], False, False
    for i in range(fm_len, len(lines)):
        if mask[i]:
            continue
        m = HEADING_RE.match(lines[i])
        if m:
            in_lk = clean_title(m.group(2)) == "Liên kết" and len(m.group(1)) == 2
            has_lk = has_lk or in_lk
            continue
        if in_lk:
            for a, rel, b in LK_RE.findall(lines[i]):
                lienket.append({"from": a.strip(), "rel": rel, "to": b.strip().lstrip("#"), "line": i + 1})
    key = f"{path.parent.name}/{path.stem}"
    return GoldArticle(key, path, parse_refs(meta.get("sources", "")), heads, lienket,
                       _fm.unquote(meta.get("updated", "")), has_lk, text)


def content_headings(article: GoldArticle) -> list[Heading]:
    return [h for h in article.headings if h.level >= 2 and h.title not in META_HEADINGS]
