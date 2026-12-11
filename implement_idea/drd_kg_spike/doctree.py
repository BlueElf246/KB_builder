"""Step 2: turn a DRD markdown file into a tree of sections and typed blocks.

Block kinds: table | code | prose | quote
Code blocks get a sub-kind: mermaid | ddl | sql | sql_fragment | python | json | yaml | text
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, field

HEADING_RE = re.compile(r"^(#{1,6})\s*(.*)$")
FENCE_RE = re.compile(r"^\s*```")


@dataclass
class Section:
    sid: str                    # stable anchor: "s3", "s3.2" ... (document order)
    level: int
    title: str                  # cleaned heading text
    path: list[str]             # titles from root to here

    def label(self) -> str:
        return " > ".join(p for p in self.path if p)


@dataclass
class Block:
    kind: str                   # table | code | prose | quote
    section: Section
    line: int                   # 1-based line number in the file
    text: str = ""              # raw text (code / prose)
    header: list[str] = field(default_factory=list)
    rows: list[list[str]] = field(default_factory=list)
    raw_rows: list[list[str]] = field(default_factory=list)   # cells before cleaning (keeps backticks)
    subkind: str = ""
    struck: list[bool] = field(default_factory=list)          # row fully struck through (~~x~~)


@dataclass
class Doc:
    path: str
    meta: dict
    title: str
    sections: list[Section]
    blocks: list[Block]


# ---------------------------------------------------------------- cleaning
def unescape_md(s: str) -> str:
    s = html.unescape(s)
    s = re.sub(r"\\([_*\[\]()#>|`~-])", r"\1", s)
    return s


def clean_cell(s: str) -> str:
    s = unescape_md(s)
    s = re.sub(r"<br\s*/?>", " ", s, flags=re.I)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"~~(.*?)~~", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def clean_heading(s: str) -> str:
    s = clean_cell(s)
    return s.strip(" #")


def parse_front_matter(md: str) -> tuple[dict, str]:
    if not md.startswith("---"):
        return {}, md
    end = md.find("\n---", 3)
    if end < 0:
        return {}, md
    meta = {}
    for line in md[3:end].splitlines():
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip().strip('"')
    return meta, md[end + 4:]


def _split_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def code_subkind(text: str) -> str:
    t = text.strip()
    first = t.splitlines()[0].strip() if t else ""
    if re.match(r"^(flowchart|graph|sequenceDiagram|erDiagram|classDiagram|stateDiagram)\b", first):
        return "mermaid"
    if re.search(r"^\s*(CREATE|ALTER)\s+(OR\s+REPLACE\s+)?(TABLE|VIEW)", t, re.I | re.M):
        return "ddl"
    if t.startswith("{") or t.startswith("["):
        return "json"
    if re.search(r"^\s*-\s+\w+:\s", t, re.M) and not re.search(r"\bSELECT\b", t, re.I):
        return "yaml"
    if re.search(r"spark\.|\.filter\(|\bdef\s+\w+\(|^\s*import\s", t, re.M):
        return "python"
    if re.search(r"^\s*(--\s.*\n\s*)*(WITH|SELECT|MERGE|INSERT)\b", t, re.I):
        return "sql"
    if re.search(r"\b(JOIN|WHERE|CASE\s+WHEN|COALESCE|SUM\(|COUNT\(|GROUP\s+BY)\b", t, re.I):
        return "sql_fragment"
    return "text"


# ---------------------------------------------------------------- parser
def parse(md_text: str, path: str = "") -> Doc:
    meta, body = parse_front_matter(md_text)
    offset = md_text[: len(md_text) - len(body)].count("\n")
    lines = body.splitlines()
    root = Section("s0", 0, "", [""])
    sections = [root]
    stack: list[Section] = [root]
    counters: dict[int, int] = {}
    blocks: list[Block] = []
    cur = root
    i = 0
    para: list[str] = []
    para_start = 0

    def flush_para():
        nonlocal para
        if para:
            txt = "\n".join(para).strip()
            if txt:
                kind = "quote" if all(l.lstrip().startswith(">") for l in para if l.strip()) else "prose"
                blocks.append(Block(kind, cur, para_start + offset, text=txt))
            para = []

    while i < len(lines):
        line = lines[i]
        if FENCE_RE.match(line):
            flush_para()
            start = i
            i += 1
            buf = []
            while i < len(lines) and not FENCE_RE.match(lines[i]):
                buf.append(lines[i])
                i += 1
            i += 1
            txt = "\n".join(buf)
            blocks.append(Block("code", cur, start + 1 + offset, text=txt, subkind=code_subkind(txt)))
            continue
        hm = HEADING_RE.match(line)
        if hm and len(hm.group(1)) <= 6 and not line.startswith("#!"):
            flush_para()
            level = len(hm.group(1))
            title = clean_heading(hm.group(2))
            if not title:
                i += 1
                continue
            while stack and stack[-1].level >= level:
                stack.pop()
            parent = stack[-1] if stack else root
            counters[level] = counters.get(level, 0) + 1
            for deeper in [k for k in counters if k > level]:
                counters[deeper] = 0
            sid = f"s{len(sections)}"
            cur = Section(sid, level, title, parent.path + [title])
            sections.append(cur)
            stack.append(cur)
            i += 1
            continue
        if line.lstrip().startswith("|"):
            flush_para()
            start = i
            raw = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                raw.append(lines[i])
                i += 1
            rows_raw = [_split_row(r) for r in raw]
            rows_raw = [r for r in rows_raw if not all(re.fullmatch(r"\s*:?-{2,}:?\s*", c or "") for c in r)]
            header_raw: list[str] = []
            if len(rows_raw) >= 2:
                header_raw, rows_raw = rows_raw[0], rows_raw[1:]
            header = [clean_cell(c) for c in header_raw]
            # drop trailing empty header cells
            while header and not header[-1]:
                header.pop()
            rows, keep_raw, struck = [], [], []
            for r in rows_raw:
                cells = [clean_cell(c) for c in r]
                if not any(cells):
                    continue
                if [c.lower() for c in cells[:len(header)]] == [h.lower() for h in header]:
                    continue  # header row repeated inside the table body
                rows.append(cells)
                keep_raw.append(r)
                nonempty = [c for c in r if c.strip()]
                struck.append(bool(nonempty) and all(re.fullmatch(r"\s*~~.*~~\s*", c) for c in nonempty))
            blocks.append(Block("table", cur, start + 1 + offset, header=header, rows=rows,
                                raw_rows=keep_raw, struck=struck))
            continue
        if not line.strip():
            flush_para()
            i += 1
            continue
        if not para:
            para_start = i + 1
        para.append(line)
        i += 1
    flush_para()
    title = meta.get("title") or next((s.title for s in sections if s.title), "")
    return Doc(path, meta, title, sections, blocks)
