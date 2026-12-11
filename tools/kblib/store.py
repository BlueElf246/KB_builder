"""Lưu graph, chỉ mục chữ FTS5 và vector trong một file SQLite (stdlib sqlite3, không dịch vụ).

Ghi trong một giao dịch: nếu bị ngắt giữa chừng thì nội dung cũ còn nguyên. Không lưu văn bản thân bài gold (C13).
Contract: specs/002-kb-graph-retrieval/contracts/kblib-api.md (kblib.store), data-model.md.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from datetime import datetime
from pathlib import Path

from . import ROOT
from . import graph as _g
from . import textindex
from .embed import pack, unpack

DEFAULT_DB = ROOT / "tools" / "_cache" / "kbgraph" / "kbgraph.db"
SCHEMA_VERSION = 3  # 3: sections.parent_id (spec 005 US2); 2: body_lead (T034)
                     # (US1 đã bỏ: fts_code không còn — hai lần đo cho thấy không tăng recall, đều ở checks)
BUILD_CMD = "python -I tools/kb_graph.py build --apply"
DOWN_OK = {"4"}          # các bản được phép HẠ xuống SCHEMA_VERSION (bỏ US1: 4 → 3)
DDL_FTS = "CREATE VIRTUAL TABLE fts USING fts5(id UNINDEXED, heading, description, article_title)"

DDL = [
    "CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT)",
    "CREATE TABLE articles(id TEXT PRIMARY KEY, topic TEXT, title TEXT, updated TEXT, mtime REAL,"
    " article_degree INTEGER, hub INTEGER)",
    "CREATE TABLE sections(id TEXT PRIMARY KEY, article TEXT, title TEXT, level INTEGER, line INTEGER,"
    " cites TEXT, description TEXT, embed_sha1 TEXT, body_lead TEXT, parent_id TEXT DEFAULT '')",
    "CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT, rel TEXT, reason TEXT, line INTEGER, hub INTEGER)",
    "CREATE INDEX edges_src ON edges(src)",
    "CREATE INDEX edges_dst ON edges(dst)",
    "CREATE TABLE dropped(from_id TEXT, to_id TEXT, rel TEXT, line INTEGER, article TEXT, reason TEXT)",
    DDL_FTS,
    "CREATE TABLE vectors(section_id TEXT PRIMARY KEY, model TEXT, dim INTEGER, sha1 TEXT, vec BLOB)",
]
STRUCT_TABLES = ("articles", "sections", "edges", "dropped", "fts")


class StoreError(Exception):
    """Lỗi lưu trữ; thông báo nêu việc cần làm."""


def _has_fts5(con: sqlite3.Connection) -> bool:
    try:
        con.execute("CREATE VIRTUAL TABLE temp.kbgraph_fts5_probe USING fts5(x)")
        con.execute("DROP TABLE temp.kbgraph_fts5_probe")
        return True
    except sqlite3.Error:
        return False


def _migrate(con: sqlite3.Connection) -> None:
    """Nâng/hạ schema một file DB cũ. Thêm cột bằng ALTER, giữ nguyên vector (FR-021).

    v2→v3 chỉ thêm `sections.parent_id` (fts v2 đã đúng 4 cột, không đụng). v4→v3 (hạ): bỏ US1 —
    DROP bảng `fts_code`; `fts` ở v4 vốn đã 4 cột nên giữ nguyên.
    """
    v = int(_meta(con, "version", "0"))
    if v == SCHEMA_VERSION:
        return
    with con:
        if v > SCHEMA_VERSION:                       # hạ bớt US1 (spec 005: hai lần đo không tăng recall)
            con.execute("DROP TABLE IF EXISTS fts_code")
        elif v < 2:
            try:
                con.execute("ALTER TABLE sections ADD COLUMN body_lead TEXT")
            except sqlite3.Error:
                pass
        if v < 3:
            try:
                con.execute("ALTER TABLE sections ADD COLUMN parent_id TEXT DEFAULT ''")
            except sqlite3.Error:
                pass
        con.execute("INSERT OR REPLACE INTO meta VALUES ('version', ?)", (str(SCHEMA_VERSION),))



def open_db(path: Path = DEFAULT_DB, *, create: bool = False,
            check_same_thread: bool = True) -> sqlite3.Connection:
    path = Path(path)
    if not create and not path.exists():
        raise StoreError(f"không có file {path}. Chạy: {BUILD_CMD}")
    if create:
        path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(path), check_same_thread=check_same_thread)
    try:
        con.execute("PRAGMA journal_mode = DELETE")  # không để lại -wal / -shm: chỉ một file duy nhất
        if not _has_fts5(con):
            raise StoreError("SQLite của Python này không có FTS5; không thể dựng chỉ mục chữ")
        has_meta = con.execute("SELECT 1 FROM sqlite_master WHERE name = 'meta'").fetchone()
        if not has_meta:
            if not create:
                raise StoreError(f"{path} không phải file kbgraph hợp lệ. Chạy: {BUILD_CMD}")
            with con:
                for stmt in DDL:
                    con.execute(stmt)
                con.execute("INSERT INTO meta VALUES ('version', ?)", (str(SCHEMA_VERSION),))
        else:
            v = con.execute("SELECT value FROM meta WHERE key = 'version'").fetchone()
            if not v:
                raise StoreError(f"{path} thiếu meta.version. Chạy: {BUILD_CMD}")
            if v[0] != str(SCHEMA_VERSION):
                # hạ chỉ cho bản đã biết (bỏ US1: 4 → 3); các bản mới lạ thì báo thay vì tự sửa
                if int(v[0]) > SCHEMA_VERSION and v[0] not in DOWN_OK:
                    raise StoreError(f"phiên bản schema {v[0]} mới hơn {SCHEMA_VERSION}. Chạy: " + BUILD_CMD)
                _migrate(con)   # lên (cũ) hoặc hạ (4→3) — cả hai đều giữ vector
    except Exception:
        con.close()
        raise
    return con


def open_memory() -> sqlite3.Connection:
    """DB SQLite trong bộ nhớ, cùng schema; dùng để tính structure_hash mà không ghi file."""
    con = sqlite3.connect(":memory:")
    if not _has_fts5(con):
        con.close()
        raise StoreError("SQLite của Python này không có FTS5; không thể dựng chỉ mục chữ")
    with con:
        for stmt in DDL:
            con.execute(stmt)
        con.execute("INSERT INTO meta VALUES ('version', ?)", (str(SCHEMA_VERSION),))
    return con


def _sha(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def embed_shas(graph: _g.Graph) -> dict[str, str]:
    """sha1 (12 hex) của chuỗi được nhúng cho mỗi section của graph."""
    return {s.id: _sha(_g.embed_text(s, graph.articles[s.article])) for s in graph.sections.values()}


def plan_vectors(con: sqlite3.Connection | None, graph: _g.Graph, model: str) -> list[str]:
    """Section cần tính vector nếu lưu `graph` vào `con` (None = chưa có DB). Không ghi gì (FR-021)."""
    new = embed_shas(graph)
    have: dict[str, tuple[str, str]] = {}
    if con is not None:
        have = {r[0]: (r[1], r[2]) for r in con.execute("SELECT section_id, model, sha1 FROM vectors")}
    return sorted(sid for sid, sha in new.items() if have.get(sid) != (model, sha))


def save_graph(con: sqlite3.Connection, graph: _g.Graph, *, built: str | None = None,
               vectors: list[tuple[str, str, int, str, bytes]] | None = None) -> None:
    """Thay toàn bộ bảng cấu trúc trong một giao dịch; không đụng vector của section còn tồn tại.

    `vectors` (section_id, model, dim, sha1, blob) được ghi cùng giao dịch: lỗi giữa chừng thì không gì đổi.
    """
    with con:
        for t in STRUCT_TABLES:
            con.execute(f"DELETE FROM {t}")
        for a in graph.articles.values():
            con.execute("INSERT INTO articles VALUES (?,?,?,?,?,?,?)",
                        (a.id, a.topic, a.title, a.updated, a.mtime, a.article_degree, int(a.hub)))
        for s in graph.sections.values():
            art = graph.articles[s.article]
            con.execute("INSERT INTO sections VALUES (?,?,?,?,?,?,?,?,?,?)",
                        (s.id, s.article, s.title, s.level, s.line, json.dumps(s.cites, ensure_ascii=False),
                         s.desc, _sha(_g.embed_text(s, art)), s.body_lead or "", s.parent_id or ""))
            con.execute("INSERT INTO fts(id, heading, description, article_title) VALUES (?,?,?,?)",
                        (s.id, textindex.normalize(s.title), textindex.normalize(s.desc),
                         textindex.normalize(art.title)))
        for e in graph.edges:
            con.execute("INSERT INTO edges VALUES (?,?,?,?,?,?,?)",
                        (e.src, e.dst, e.kind, e.rel, e.reason, e.line, int(e.hub)))
        for d in graph.dropped:
            con.execute("INSERT INTO dropped VALUES (?,?,?,?,?,?)",
                        (d.from_id, d.to_id, d.rel, d.line, d.article, d.reason))
        con.execute("DELETE FROM vectors WHERE section_id NOT IN (SELECT id FROM sections)")
        if vectors:
            con.executemany("INSERT OR REPLACE INTO vectors VALUES (?,?,?,?,?)", vectors)
        for k, v in (("built", built or datetime.now().isoformat(timespec="seconds")),
                     ("params", json.dumps(graph.params, ensure_ascii=False, sort_keys=True)),
                     ("report", json.dumps(graph.report, ensure_ascii=False, sort_keys=True))):
            con.execute("INSERT OR REPLACE INTO meta VALUES (?, ?)", (k, v))


def _meta(con: sqlite3.Connection, key: str, default: str = "") -> str:
    r = con.execute("SELECT value FROM meta WHERE key = ?", (key,)).fetchone()
    return r[0] if r else default


def load_graph(con: sqlite3.Connection) -> _g.Graph:
    g = _g.Graph(params=json.loads(_meta(con, "params", "{}")), report=json.loads(_meta(con, "report", "{}")))
    for r in con.execute("SELECT id, topic, title, updated, mtime, article_degree, hub FROM articles ORDER BY id"):
        g.articles[r[0]] = _g.ArticleNode(r[0], r[1], r[2], r[3], r[4], r[5], bool(r[6]))
    for r in con.execute("SELECT id, article, title, level, line, cites, description, body_lead, parent_id FROM sections"
                         " ORDER BY article, line, id"):
        g.sections[r[0]] = _g.SectionNode(r[0], r[1], r[2], r[3], r[4], json.loads(r[5]), r[6], r[7] or "",
                                          r[8] or "")
    for r in con.execute("SELECT src, dst, kind, rel, reason, line, hub FROM edges"
                         " ORDER BY src, dst, kind, rel, line"):
        g.edges.append(_g.Edge(r[0], r[1], r[2], r[3], r[4], r[5], bool(r[6])))
    for r in con.execute("SELECT from_id, to_id, rel, line, article, reason FROM dropped"
                         " ORDER BY article, line, to_id, reason"):
        g.dropped.append(_g.DroppedEdge(*r))
    return g


def built_at(con: sqlite3.Connection) -> str:
    return _meta(con, "built")


def structure_hash(con: sqlite3.Connection) -> str:
    """Mã băm nội dung cấu trúc (SC-003). Không gồm meta.built, mtime, embed_sha1 và vectors."""
    h = hashlib.sha1()
    queries = (
        "SELECT id, topic, title, updated, article_degree, hub FROM articles ORDER BY id",
        "SELECT id, article, title, level, line, cites, description FROM sections ORDER BY id",
        "SELECT src, dst, kind, rel, reason, line, hub FROM edges ORDER BY src, dst, kind, rel, line",
        "SELECT from_id, to_id, rel, line, article, reason FROM dropped ORDER BY article, line, to_id, reason",
        "SELECT id, heading, description, article_title FROM fts ORDER BY id",
    )
    for q in queries:
        h.update(q.split(" FROM ")[1].split()[0].encode())
        for row in con.execute(q):
            h.update(json.dumps(list(row), ensure_ascii=False).encode("utf-8"))
    return h.hexdigest()


def upsert_vectors(con: sqlite3.Connection, rows: list[tuple[str, str, int, str, bytes]]) -> None:
    """rows: (section_id, model, dim, sha1, vec_blob)."""
    with con:
        con.executemany("INSERT OR REPLACE INTO vectors VALUES (?,?,?,?,?)", rows)


def load_vectors(con: sqlite3.Connection, model: str) -> dict[str, list[float]]:
    return {r[0]: unpack(r[1]) for r in
            con.execute("SELECT section_id, vec FROM vectors WHERE model = ? ORDER BY section_id", (model,))}


def vectors_needed(con: sqlite3.Connection, model: str) -> list[str]:
    """Section chưa có vector, hoặc có vector của model khác, hoặc chuỗi nhúng đã đổi (FR-021)."""
    q = ("SELECT s.id FROM sections s LEFT JOIN vectors v ON v.section_id = s.id"
         " WHERE v.section_id IS NULL OR v.model != ? OR v.sha1 != s.embed_sha1 ORDER BY s.id")
    return [r[0] for r in con.execute(q, (model,))]


def section_embed_sha1(con: sqlite3.Connection) -> dict[str, str]:
    return {r[0]: r[1] for r in con.execute("SELECT id, embed_sha1 FROM sections")}


def fts_search(con: sqlite3.Connection, match: str, *, w_heading: float = 3.0, w_desc: float = 1.5,
               w_title: float = 1.0, limit: int = 50) -> list[tuple[str, float]]:
    """Xếp hạng BM25 của FTS5; điểm trả về dương, cao hơn là tốt hơn; hoà điểm xếp theo id."""
    if not match:
        return []
    rows = con.execute(
        "SELECT id, bm25(fts, 0.0, ?, ?, ?) AS s FROM fts WHERE fts MATCH ? ORDER BY s ASC, id ASC LIMIT ?",
        (w_heading, w_desc, w_title, match, limit)).fetchall()
    return [(r[0], -float(r[1])) for r in rows]
