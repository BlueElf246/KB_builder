"""Đọc/ghi chỉ mục silver (format trong CLAUDE.md). Giữ nguyên chữ của phần không đổi.

SilverIndex giữ:
- head: mọi dòng trước hàng đầu tiên của bảng section (front matter, # title, tóm tắt, header bảng)
- rows: hàng bảng (raw giữ nguyên nếu không sửa)
- tail: mọi dòng sau bảng (mục "Phiên bản bronze cũ"…)
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from . import fm as _fm
from .parse import Doc

ROW_ID_RE = re.compile(r"^\|\s*([sp]\d+)\s*\|")
LINES_RE = re.compile(r"^L(\d+)(?:-(\d+))?$")
TODO = "TODO"
CHANGED = "⚠ changed"
TABLE_HEADER = ["| id | section | lines | content | description | gold |", "| --- | --- | --- | --- | --- | --- |"]


def esc(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def split_row(line: str) -> list[str]:
    cells, cur, i = [], "", 0
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur += "\\|"
            i += 2
            continue
        if s[i] == "|":
            cells.append(cur.strip())
            cur = ""
        else:
            cur += s[i]
        i += 1
    cells.append(cur.strip())
    return cells


@dataclass
class SilverRow:
    id: str
    section: str
    lines: str            # "L<a>-<b>"
    content: str
    description: str
    gold: str
    raw: str | None = None

    @property
    def span(self) -> tuple[int, int] | None:
        m = LINES_RE.match(self.lines.strip())
        if not m:
            return None
        a = int(m.group(1))
        return a, int(m.group(2) or a)

    def render(self) -> str:
        if self.raw is not None:
            return self.raw
        return "| " + " | ".join(esc(c) for c in (self.id, self.section, self.lines, self.content,
                                                    self.description, self.gold)) + " |"


@dataclass
class SilverIndex:
    head: list[str]
    rows: list[SilverRow]
    tail: list[str]
    path: Path | None = None
    layout: str = "standard"
    superseded: list[dict] = field(default_factory=list)

    @property
    def meta(self) -> dict:
        return {k: _fm.unquote(v) for k, v in _fm.parse("\n".join(self.head)).items()}

    @property
    def doc_id(self) -> str:
        return self.meta.get("doc_id") or (self.path.stem if self.path else "")

    def row(self, sid: str) -> SilverRow | None:
        return next((r for r in self.rows if r.id == sid), None)

    def set_meta(self, key: str, value: str) -> None:
        """Đổi một dòng `key: value` trong front matter (giữ chỗ cũ); không có thì thêm trước dòng --- đóng."""
        _, fm_len = _fm.split("\n".join(self.head))
        for i in range(1, max(fm_len - 1, 1)):
            if re.match(rf"^{re.escape(key)}:", self.head[i]):
                self.head[i] = f"{key}: {value}"
                return
        if fm_len:
            self.head.insert(fm_len - 1, f"{key}: {value}")

    def render(self) -> str:
        tail = list(self.tail)
        if self.superseded:
            tail = _with_superseded(tail, self.superseded)
        out = self.head + [r.render() for r in self.rows] + tail
        return "\n".join(out).rstrip("\n") + "\n"


SUP_ENTRY_RE = re.compile(r'^\s*-\s*bronze:\s*"?([^"\n]+)"?\s*$')


def _parse_superseded(tail: list[str]) -> list[dict]:
    out: list[dict] = []
    for line in tail:
        m = SUP_ENTRY_RE.match(line)
        if m:
            out.append({"bronze": m.group(1)})
            continue
        m = re.match(r"^\s+(bronze_sha1|note):\s*(.*)$", line)
        if m and out:
            out[-1][m.group(1)] = _fm.unquote(m.group(2))
    return out


def _sup_block(entries: list[dict]) -> list[str]:
    lines = ["```yaml", "superseded:"]
    for e in entries:
        lines.append(f'  - bronze: "{e["bronze"]}"')
        lines.append(f"    bronze_sha1: {e.get('bronze_sha1', '')}")
        if e.get("note"):
            lines.append(f'    note: "{e["note"]}"')
    lines.append("```")
    return lines


def _with_superseded(tail: list[str], entries: list[dict]) -> list[str]:
    """Thay khối yaml `superseded:` trong mục Phiên bản bronze cũ, hoặc thêm mục mới (C9)."""
    try:
        h = next(i for i, l in enumerate(tail) if l.strip() == "## Phiên bản bronze cũ")
    except StopIteration:
        while tail and not tail[-1].strip():
            tail = tail[:-1]
        return tail + ["", "## Phiên bản bronze cũ", ""] + _sup_block(entries)
    try:
        a = next(i for i in range(h, len(tail)) if tail[i].strip().startswith("```yaml"))
        b = next(i for i in range(a + 1, len(tail)) if tail[i].strip() == "```")
        return tail[:a] + _sup_block(entries) + tail[b + 1:]
    except StopIteration:
        return tail[:h + 1] + [""] + _sup_block(entries) + tail[h + 1:]


def parse_text(text: str, path: Path | None = None) -> SilverIndex:
    lines = text.replace("\r", "").split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    idx = [i for i, l in enumerate(lines) if ROW_ID_RE.match(l)]
    if not idx:
        return SilverIndex(lines, [], [], path)
    a, b = idx[0], idx[0]
    while b + 1 < len(lines) and lines[b + 1].lstrip().startswith("|"):
        b += 1
    rows = []
    for l in lines[a:b + 1]:
        c = split_row(l)
        c += [""] * (6 - len(c))
        rows.append(SilverRow(c[0], c[1], c[2], c[3], c[4], c[-1] if len(c) >= 6 else "", raw=l))
    tail = lines[b + 1:]
    si = SilverIndex(lines[:a], rows, tail, path)
    si.superseded = _parse_superseded(tail)
    return si


def read(path: Path) -> SilverIndex:
    path = Path(path)
    return parse_text(path.read_text(encoding="utf-8"), path)


def _row_from(sec, desc: str = TODO, gold: str = "") -> SilverRow:
    if sec.id == "s0":
        name = "(mở đầu)"
    elif sec.id.startswith("p"):
        name = f"(đoạn {sec.id[1:]})"
    else:
        name = " › ".join(sec.path)
    content = ", ".join(sec.kinds) or ("(chỉ có mục con)" if sec.children else "(trống)")
    return SilverRow(sec.id, name, f"L{sec.start}-{sec.end}", content, desc, gold)


def skeleton(doc: Doc, *, doc_id: str, bronze_rel: str, topic: str, today: str | None = None) -> SilverIndex:
    """Silver khung: trường tất định điền đủ; doc_type/language/tóm tắt/mô tả = TODO (FR-006, FR-008)."""
    title = doc.meta.get("title") or Path(bronze_rel).stem
    head = [
        "---",
        f"doc_id: {doc_id}",
        f'title: "{title.replace(chr(34), chr(39))}"',
        f'bronze: "{bronze_rel}"',
        f"bronze_sha1: {doc.sha1}",
        f"source_url: {doc.meta.get('source', '')}",
        f"doc_type: {TODO}",
        f"topic: {topic}",
        "topics_secondary: []",
        f"language: {TODO}",
        f"indexed: {today or date.today().isoformat()}",
        "---",
        "",
        f"# {title}",
        "",
        f"{TODO}: tóm tắt 1-3 câu.",
        "",
        "## Sections",
        "",
        *TABLE_HEADER,
    ]
    return SilverIndex(head, [_row_from(s) for s in doc.sections], [], None)


def merge(old: SilverIndex, doc: Doc, old_state: dict | None, *, bronze_rel: str,
          today: str | None = None) -> tuple[SilverIndex, dict]:
    """Refresh silver cũ theo bronze mới (FR-008).

    Section có sha1 không đổi (so StateFile cũ): giữ nguyên mô tả + ô gold.
    Section đổi / không có StateFile để so: giữ chữ cũ, gắn "⚠ changed" để LLM viết lại.
    Section mới: TODO. Trả (silver mới, thống kê).
    """
    old_secs = (old_state or {}).get("sections", {})
    stats = {"same": 0, "changed": 0, "added": 0, "removed": 0}
    rows = []
    for sec in doc.sections:
        prev = old.row(sec.id)
        if prev is None:
            rows.append(_row_from(sec))
            stats["added"] += 1
            continue
        same = sec.id in old_secs and old_secs[sec.id]["sha1"] == sec.sha1
        desc = prev.description
        if not same and not desc.startswith(CHANGED):
            desc = f"{CHANGED}: {desc}"
        stats["same" if same else "changed"] += 1
        rows.append(_row_from(sec, desc, prev.gold))
    stats["removed"] = len([r for r in old.rows if doc.get(r.id) is None])
    new = SilverIndex(list(old.head), rows, list(old.tail), old.path, "standard", list(old.superseded))
    new.set_meta("bronze", f'"{bronze_rel}"')
    new.set_meta("bronze_sha1", doc.sha1)
    new.set_meta("indexed", today or date.today().isoformat())
    return new, stats


def write(path: Path, index: SilverIndex, *, apply: bool = False) -> bool:
    """Ghi khi apply; trả True nếu nội dung khác file hiện có."""
    path = Path(path)
    text = index.render()
    old = path.read_text(encoding="utf-8").replace("\r", "") if path.exists() else None
    changed = old != text
    if apply and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    return changed
