"""Dựng graph từ gold: node bài, node section, cạnh section (## Liên kết), cạnh bài ↔ bài (## Liên quan).

Chỉ đọc. Không đoán cạnh nào gold không ghi (FR-001). Đọc gold qua kblib.gold, silver qua kblib.silver (FR-002).
Contract: specs/002-kb-graph-retrieval/contracts/kblib-api.md (kblib.graph), data-model.md.
"""
from __future__ import annotations

import bisect
import re
from dataclasses import dataclass, field
from pathlib import Path

from . import fm as _fm
from . import gold as _gold
from . import silver as _silver
from .parse import HEADING_RE, clean_title, code_mask

HUB_DEGREE_DEFAULT = 40
# T034 (nấc 3): nhúng thêm phần đầu thân bài vào embed_text. BODY_STORE là số ký tự giữ trong node
# (để đổi 200 ↔ 500 chỉ cần sửa BODY_CHARS, không phải dựng lại vector); BODY_CHARS là số dùng nhúng.
BODY_CHARS = 500
BODY_STORE = 500
RELATIONS = frozenset({
    "TRANSFORMS", "DEFINES_SCHEMA_OF", "APPLIES_RULE", "DETAILS", "VERIFIES", "CONSUMES", "SCHEDULES",
    "RECORDS_CHANGE_OF", "EXPLAINS", "EXAMPLE_OF", "CONTRASTS_WITH", "PREREQUISITE_OF", "USES",
})
SECTION_REL = "SECTION_REL"
ARTICLE_REL = "ARTICLE_REL"
RELATED = "RELATED"

_LIENQUAN_RE = re.compile(r"^\s*[-*]\s*\[\[([^\]|]+)(?:\|[^\]]*)?\]\]\s*[—–-]*\s*(.*)$")
_LK_REASON_RE = re.compile(r"→\s*\[\[[^\]]*\]\]\s*[—–-]*\s*(.*)$")


@dataclass
class ArticleNode:
    id: str
    topic: str
    title: str
    updated: str = ""
    mtime: float = 0.0
    article_degree: int = 0
    hub: bool = False


@dataclass
class SectionNode:
    id: str
    article: str
    title: str
    level: int
    line: int
    cites: list[str] = field(default_factory=list)
    desc: str = ""
    body_lead: str = ""      # phần đầu thân bài (BODY_STORE ký tự, gộp khoảng trắng), T034
    parent_id: str = ""      # section cha trực tiếp trong bài theo cấp heading (spec 005 US2); rỗng = cấp cao nhất


@dataclass
class Edge:
    src: str
    dst: str
    kind: str                # SECTION_REL | ARTICLE_REL
    rel: str = ""            # SECTION_REL: tên quan hệ; ARTICLE_REL: RELATED
    reason: str = ""
    line: int = 0
    hub: bool = False

    def key(self) -> tuple:
        return (self.src, self.dst, self.kind, self.rel, self.line)


@dataclass
class DroppedEdge:
    from_id: str
    to_id: str
    rel: str
    line: int
    article: str
    reason: str


@dataclass
class Graph:
    params: dict = field(default_factory=dict)
    articles: dict = field(default_factory=dict)
    sections: dict = field(default_factory=dict)
    edges: list = field(default_factory=list)
    dropped: list = field(default_factory=list)
    report: dict = field(default_factory=dict)
    _adj: dict | None = field(default=None, repr=False, compare=False)

    def index(self) -> dict:
        """Danh sách kề: node -> list (Edge, node đầu kia, hướng 'out'|'in'), sắp xếp tất định."""
        if self._adj is None:
            adj: dict[str, list] = {}
            for e in self.edges:
                adj.setdefault(e.src, []).append((e, e.dst, "out"))
                adj.setdefault(e.dst, []).append((e, e.src, "in"))
            for v in adj.values():
                # Hai bài trỏ tới nhau: ưu tiên cạnh đi ra từ node hiện tại ("out") khi hiển thị đường đi
                v.sort(key=lambda t: (t[1], t[0].kind, t[0].rel, 0 if t[2] == "out" else 1, t[0].line))
            self._adj = adj
        return self._adj


def neighbors(graph: Graph, node: str, *, rels: frozenset[str] | None = None,
              include_hubs: bool = False) -> list[tuple[Edge, str, str]]:
    """Láng giềng của một node (section hoặc bài). `rels` chỉ lọc cạnh section; cạnh bài ↔ bài không bị lọc."""
    out = []
    for e, other, direction in graph.index().get(node, []):
        if e.kind == ARTICLE_REL and e.hub and not include_hubs:
            continue
        if e.kind == SECTION_REL and rels is not None and e.rel not in rels:
            continue
        out.append((e, other, direction))
    return out


def article_key(path: Path) -> str:
    return f"{path.parent.name}/{path.stem}"


def _gold_files(vault: Path) -> list[Path]:
    return sorted(p for p in (Path(vault) / "gold").glob("*/*.md") if not p.name.startswith("_"))


def _silver_paths(vault: Path) -> dict[str, Path]:
    out: dict[str, Path] = {}
    for p in sorted((Path(vault) / "silver").glob("*/*.md")):
        if not p.name.startswith("_"):
            out.setdefault(p.stem, p)
    return out


class _SilverDescs:
    """Mô tả silver theo (doc_id, section id), đọc lười và nhớ lại."""

    def __init__(self, vault: Path) -> None:
        self.paths = _silver_paths(vault)
        self.cache: dict[str, dict[str, str]] = {}

    def get(self, doc: str, sid: str) -> str:
        if doc not in self.cache:
            rows: dict[str, str] = {}
            p = self.paths.get(doc)
            if p is not None:
                try:
                    for r in _silver.read(p).rows:
                        rows[r.id] = r.description.replace("\\|", "|").strip()
                except (OSError, UnicodeDecodeError):
                    rows = {}
            self.cache[doc] = rows
        d = self.cache[doc].get(sid, "")
        return "" if d.startswith("TODO") else d


def _title(a) -> str:
    for h in a.headings:
        if h.level == 1:
            return h.title
    return a.key.split("/", 1)[1]


def _related(a) -> list[tuple[str, str, int]]:
    """Các dòng `- [[target]] — lý do` trong `## Liên quan`: (target, reason, line)."""
    lines = a.text.split("\n")
    _, fm_len = _fm.split(a.text)
    mask = code_mask(lines, fm_len)
    out, inside = [], False
    for i in range(fm_len, len(lines)):
        if mask[i]:
            continue
        m = HEADING_RE.match(lines[i])
        if m:
            inside = clean_title(m.group(2)) == "Liên quan" and len(m.group(1)) == 2
            continue
        if inside:
            mm = _LIENQUAN_RE.match(lines[i])
            if mm:
                out.append((mm.group(1).strip().split("#", 1)[0].strip(), mm.group(2).strip(), i + 1))
    return out


def _body_lead(text: str, start: int, end: int, limit: int = BODY_STORE) -> str:
    """Phần đầu thân bài của một section: từ dòng sau heading tới dòng heading kế (T034).

    `start` = heading.line (1-based) nên nội dung bắt đầu ở chỉ số `start`;
    `end` = heading.line của heading nội dung kế tiếp (1-based), chưa gồm dòng heading đó.
    """
    lines = text.split("\n")[start:end - 1]
    body = " ".join(l.strip() for l in lines if l.strip())
    return body[:limit].strip()


def embed_text(section: SectionNode, article: ArticleNode) -> str:
    """Chuỗi được nhúng cho một section (research R3 + T034).

    R3: "<tên bài> - <heading>. <mô tả silver>". T034 thêm phần đầu thân bài (BODY_CHARS ký tự)
    để xếp hạng có thêm tín hiệu nội dung, không chỉ tiêu đề + mô tả.
    """
    head = f"{article.title} - {section.title}."
    parts = [head]
    if section.desc:
        parts.append(section.desc)
    lead = section.body_lead[:BODY_CHARS].strip()
    if lead:
        parts.append(lead)
    return " ".join(parts)


def build(vault: Path, *, hub_degree: int = HUB_DEGREE_DEFAULT, hubs: frozenset[str] = frozenset()) -> Graph:
    vault = Path(vault)
    silver = _SilverDescs(vault)
    parsed: dict[str, tuple] = {}     # key -> (GoldArticle, path)
    unreadable: list[dict] = []
    for p in _gold_files(vault):
        key = article_key(p)
        try:
            parsed[key] = (_gold.read(p), p)
        except Exception as ex:  # bài hỏng không làm hỏng cả lần dựng
            unreadable.append({"article": key, "error": f"{type(ex).__name__}: {ex}"})

    g = Graph(params={"hub_degree": hub_degree, "hubs": sorted(hubs)})
    first_id: dict[str, dict[str, str]] = {}
    for key, (a, p) in parsed.items():
        g.articles[key] = ArticleNode(key, p.parent.name, _title(a), a.updated, p.stat().st_mtime)
        seen: dict[str, int] = {}
        first_id[key] = {}
        chs = _gold.content_headings(a)
        lines = a.text.split("\n")
        all_lines = sorted(h.line for h in a.headings)   # mọi heading, kể cả Liên kết/Liên quan
        stack: list[tuple[int, str]] = []                 # (cấp, sid) — ngăn xếp cha theo cấp heading
        for idx, h in enumerate(chs):
            n = seen.get(h.title, 0) + 1
            seen[h.title] = n
            sid = f"{key}#{h.title}" if n == 1 else f"{key}#{h.title}~{n}"
            first_id[key].setdefault(h.title, sid)
            while stack and stack[-1][0] >= h.level:
                stack.pop()
            parent_sid = stack[-1][1] if stack else ""
            stack.append((h.level, sid))
            cites = [f"{d}#{s}" for d, s in h.cites]
            descs, seen_d = [], set()
            for d, s in h.cites:
                t = silver.get(d, s) if s else ""
                if t and t not in seen_d:
                    seen_d.add(t)
                    descs.append(t)
            j = bisect.bisect_right(all_lines, h.line)
            nxt = all_lines[j] if j < len(all_lines) else len(lines) + 1
            g.sections[sid] = SectionNode(sid, key, h.title, h.level, h.line, cites, " ".join(descs),
                                           _body_lead(a.text, h.line, nxt), parent_sid)

    by_stem: dict[str, list[str]] = {}
    for key in parsed:
        by_stem.setdefault(key.split("/", 1)[1], []).append(key)

    def drop(frm, to, rel, line, art, reason):
        g.dropped.append(DroppedEdge(frm, to, rel, line, art, reason))

    art_edges: dict[tuple[str, str], Edge] = {}
    for key, (a, _p) in parsed.items():
        lines = a.text.split("\n")
        for e in a.lienket:
            src, dst = first_id[key].get(e["from"]), first_id[key].get(e["to"])
            if src is None or dst is None:
                drop(e["from"], e["to"], e["rel"], e["line"], key, "endpoint_not_heading")
                continue
            if e["rel"] not in RELATIONS:
                drop(e["from"], e["to"], e["rel"], e["line"], key, "bad_relation_name")
                continue
            mm = _LK_REASON_RE.search(lines[e["line"] - 1]) if 0 < e["line"] <= len(lines) else None
            g.edges.append(Edge(src, dst, SECTION_REL, e["rel"], mm.group(1).strip() if mm else "", e["line"]))
        for tgt, reason, line in _related(a):
            if tgt == "_index" or tgt.endswith("/_index"):
                drop(key, tgt, RELATED, line, key, "topic_link")
                continue
            if "/" in tgt:
                dst = tgt if tgt in parsed else None
                why = "article_not_found"
            else:
                cands = by_stem.get(tgt, [])
                dst = cands[0] if len(cands) == 1 else None
                why = "article_ambiguous" if len(cands) > 1 else "article_not_found"
            if dst is None:
                drop(key, tgt, RELATED, line, key, why)
            elif dst == key:
                drop(key, tgt, RELATED, line, key, "self_link")
            elif (key, dst) not in art_edges:
                art_edges[(key, dst)] = Edge(key, dst, ARTICLE_REL, RELATED, reason, line)

    neigh: dict[str, set[str]] = {}
    for (s, d) in art_edges:
        neigh.setdefault(s, set()).add(d)
        neigh.setdefault(d, set()).add(s)
    for key, node in g.articles.items():
        node.article_degree = len(neigh.get(key, ()))
        node.hub = node.article_degree > hub_degree or key in hubs
    for e in art_edges.values():
        e.hub = g.articles[e.src].hub or g.articles[e.dst].hub
        g.edges.append(e)

    g.edges.sort(key=Edge.key)
    g.dropped.sort(key=lambda d: (d.article, d.line, d.to_id, d.reason))
    rel_counts: dict[str, int] = {}
    for e in g.edges:
        if e.kind == SECTION_REL:
            rel_counts[e.rel] = rel_counts.get(e.rel, 0) + 1
    drop_counts: dict[str, int] = {}
    for d in g.dropped:
        drop_counts[d.reason] = drop_counts.get(d.reason, 0) + 1
    g.report = {
        "articles": len(g.articles),
        "sections": len(g.sections),
        "section_edges": sum(1 for e in g.edges if e.kind == SECTION_REL),
        "article_edges": len(art_edges),
        "article_edges_hub": sum(1 for e in art_edges.values() if e.hub),
        "relations": dict(sorted(rel_counts.items())),
        "hubs": sorted(k for k, n in g.articles.items() if n.hub),
        "no_article_edge": sorted(k for k, n in g.articles.items() if n.article_degree == 0),
        "dropped": dict(sorted(drop_counts.items())),
        "unreadable": unreadable,
    }
    return g


def stale(graph: Graph, vault: Path) -> list[str]:
    """Bài có `updated` hoặc mtime mới hơn lúc dựng, bài mới chưa có trong graph, và bài đã mất (FR-014)."""
    out: set[str] = set()
    seen: set[str] = set()
    for p in _gold_files(vault):
        key = article_key(p)
        seen.add(key)
        node = graph.articles.get(key)
        if node is None:
            out.add(key)
            continue
        if p.stat().st_mtime <= node.mtime + 1e-6:
            continue  # file không đổi kể từ lúc dựng thì `updated` cũng không đổi: không cần đọc lại
        try:
            updated = _fm.unquote(_fm.parse(p.read_text(encoding="utf-8")).get("updated", ""))
        except (OSError, UnicodeDecodeError):
            updated = node.updated
        if updated != node.updated or p.stat().st_mtime > node.mtime + 1e-6:
            out.add(key)
    out |= set(graph.articles) - seen
    return sorted(out)
