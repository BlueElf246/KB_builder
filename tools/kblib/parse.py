"""Tách bronze thành section — bộ tách DUY NHẤT của vault (C5, C6).

Quy ước (CLAUDE.md + research R1):
- Dòng đánh số 1-based trên cả file (kể cả front matter), sau khi bỏ CR.
- Heading = `#{1,6} text` ngoài khối code. Khối mở bằng ``` chỉ đóng bằng ```, mở bằng ~~~ chỉ đóng bằng ~~~
  (độ dài ≥ lúc mở). Fence có thể thụt lề hoặc có tiền tố `>`.
- `s0` = phần mở đầu (giữa front matter và heading đầu), chỉ có khi phần đó có chữ.
  layout="preamble_in_s1": phần mở đầu gộp vào s1 (chỉ để ĐỌC 4 silver cũ).
- File không có heading: cả thân là `s0` (research R1b, người dùng chọn 2026-12-02; khớp silver cũ).
  layout="p_groups" chỉ để đọc silver kiểu nhóm đoạn `p<N>` ~300 từ nếu có.
- Các section liên tiếp; section cuối kết thúc ở dòng có chữ cuối cùng.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field

from . import fm as _fm
from .ids import sha12

PARSER_VERSION = 1
P_GROUP_WORDS = 300

FENCE_RE = re.compile(r"^[ \t]*(?:>[ \t]?)*[ \t]*(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.*?)[ \t]*$")
CITE_RE = re.compile(r"\^\[[^\]\n]*\]")


@dataclass
class Section:
    id: str
    level: int            # 0 = mở đầu / nhóm đoạn; 1–6 = heading
    title: str
    path: list[str]
    start: int
    end: int
    kinds: list[str] = field(default_factory=list)
    sha1: str = ""
    children: list[str] = field(default_factory=list)
    parent: str | None = None


@dataclass
class Doc:
    meta: dict
    sha1: str
    n_lines: int
    body_start: int
    sections: list[Section]
    empty: bool
    lines: list[str] = field(default_factory=list, repr=False)

    def get(self, sid: str) -> Section | None:
        return next((s for s in self.sections if s.id == sid), None)

    def text_of(self, sec: Section) -> str:
        return "\n".join(self.lines[sec.start - 1: sec.end])


def clean_title(raw: str) -> str:
    t = CITE_RE.sub("", raw)
    t = re.sub(r"[ \t]+#+[ \t]*$", "", t)  # closing #'s
    return re.sub(r"\s+", " ", t).strip()


def code_mask(lines: list[str], start: int = 0) -> list[bool]:
    """True cho dòng nằm trong (hoặc là fence của) khối code. Index 0-based."""
    mask = [False] * len(lines)
    open_ch, open_len = None, 0
    for i in range(start, len(lines)):
        m = FENCE_RE.match(lines[i])
        if open_ch is None:
            if m:
                open_ch, open_len = m.group(1)[0], len(m.group(1))
                mask[i] = True
        else:
            mask[i] = True
            if _closes(lines[i], m, open_ch, open_len):
                open_ch = None
    return mask


def _closes(line: str, m, open_ch: str, open_len: int) -> bool:
    """Fence đóng: cùng ký tự, dài ≥ lúc mở, không có chữ sau fence."""
    return bool(m) and m.group(1)[0] == open_ch and len(m.group(1)) >= open_len \
        and line.strip().lstrip(">").strip().strip(open_ch) == ""


def kinds_of(lines: list[str]) -> list[str]:
    """Loại khối trong các dòng của một section (bỏ dòng heading)."""
    out: list[str] = []
    langs: list[str] = []
    open_ch, open_len = None, 0

    def add(k):
        if k not in out:
            out.append(k)
    for l in lines:
        m = FENCE_RE.match(l)
        if open_ch is None and m:
            open_ch, open_len = m.group(1)[0], len(m.group(1))
            lang = l.strip().lstrip(">").strip()[open_len:].strip().split(" ")[0] or "text"
            langs.append(lang)
            add(f"code:{lang}")
            continue
        if open_ch is not None:
            if _closes(l, m, open_ch, open_len):
                open_ch = None
            continue
        s = l.strip()
        if not s:
            continue
        if s.startswith("|"):
            add("table")
        elif re.match(r"^>\s*\[!", s):
            add("callout")
        elif s.startswith("![[") or re.match(r"^!\[[^\]]*\]\(", s):
            add("image")
        elif re.match(r"^(?:[-*+]|\d+[.)])\s", s):
            add("list")
        elif s.startswith("<svg") or s.startswith("</svg"):
            add("svg")
        else:
            add("prose")
    return out


def _sec_sha(lines: list[str], start: int, end: int) -> str:
    body = lines[start - 1: end]
    while body and not body[-1].strip():
        body = body[:-1]
    return hashlib.sha1("\n".join(body).encode("utf-8")).hexdigest()[:12]


def _last_text_line(lines: list[str], lo: int) -> int:
    """1-based số dòng có chữ cuối cùng (≥ lo); không có thì lo-1."""
    for i in range(len(lines), lo - 1, -1):
        if lines[i - 1].strip():
            return i
    return lo - 1


def _p_groups(lines: list[str], body_start: int, last: int, mask: list[bool]) -> list[tuple[int, int]]:
    groups, start, words = [], body_start, 0
    for n in range(body_start, last + 1):
        words += len(lines[n - 1].split())
        blank_out_of_code = not lines[n - 1].strip() and not mask[n - 1]
        if words >= P_GROUP_WORDS and blank_out_of_code and n < last:
            groups.append((start, n))
            start, words = n + 1, 0
    groups.append((start, last))
    return groups


def parse(text: str, *, layout: str = "standard") -> Doc:
    text = text.replace("\r", "")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    meta = {k: _fm.unquote(v) for k, v in _fm.parse(text).items()}
    _, fm_len = _fm.split(text)
    body_start = fm_len + 1
    last = _last_text_line(lines, body_start)
    empty = last < body_start
    doc = Doc(meta=meta, sha1=sha12(text), n_lines=len(lines), body_start=body_start,
              sections=[], empty=empty, lines=lines)
    if empty:
        return doc
    mask = code_mask(lines, fm_len)

    heads: list[tuple[int, int, str]] = []   # (line, level, title)
    for i in range(fm_len, len(lines)):
        if mask[i]:
            continue
        m = HEADING_RE.match(lines[i])
        if m:
            title = clean_title(m.group(2))
            if title:
                heads.append((i + 1, len(m.group(1)), title))

    secs: list[Section] = []
    if not heads:
        # R1b (người dùng chọn 2026-12-02): file không heading → cả thân là s0, bất kể độ dài.
        # layout="p_groups" giữ cách chia nhóm đoạn ~300 từ cũ, chỉ để đọc silver kiểu p<N> nếu có.
        if layout == "p_groups":
            for k, (a, b) in enumerate(_p_groups(lines, body_start, last, mask), 1):
                secs.append(Section(f"p{k}", 0, "", [], a, b))
        else:
            secs.append(Section("s0", 0, "", [], body_start, last))
    else:
        first = heads[0][0]
        pre_has_text = any(lines[n - 1].strip() for n in range(body_start, first))
        if pre_has_text and layout == "standard":
            secs.append(Section("s0", 0, "", [], body_start, first - 1))
        stack: list[Section] = []
        for k, (ln, level, title) in enumerate(heads, 1):
            while stack and stack[-1].level >= level:
                stack.pop()
            parent = stack[-1] if stack else None
            sec = Section(f"s{k}", level, title, (parent.path if parent else []) + [title], ln, ln,
                          parent=parent.id if parent else None)
            if parent:
                parent.children.append(sec.id)
            secs.append(sec)
            stack.append(sec)
        if layout == "preamble_in_s1" and pre_has_text:
            next(s for s in secs if s.id == "s1").start = body_start
    for i, s in enumerate(secs):
        if s.id.startswith("s") and s.id != "s0":
            nxt = secs[i + 1].start - 1 if i + 1 < len(secs) else last
            s.end = max(s.start, nxt)
        if i == len(secs) - 1:
            s.end = max(s.start, last)
        own = lines[s.start - 1: s.end]
        if s.level > 0 and own:
            own = own[1:]  # bỏ dòng heading
        s.kinds = kinds_of(own)
        s.sha1 = _sec_sha(lines, s.start, s.end)
    doc.sections = secs
    return doc
