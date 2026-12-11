"""Truy xuất heading gold liên quan tới một câu hỏi: điểm vào (từ khoá + vector, gộp RRF) → mở rộng trên graph →
Personalized PageRank → đọc nội dung nguyên văn. Chỉ đọc; tất định.

Contract: specs/002-kb-graph-retrieval/contracts/kblib-api.md (kblib.retrieve), data-model.md, research.md R3–R4.
Mọi hằng số xếp hạng nằm trong DEFAULTS và có thể ghi đè bằng `params` (vòng tuning, research R7).
"""
from __future__ import annotations

import operator
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path

from . import fm as _fm
from . import graph as _g
from . import query as _query
from . import store, summaries as _summaries, textindex
from .parse import HEADING_RE, clean_title, code_mask

KINDS = ("definition", "comparison", "example", "how_it_works")
KIND_RELS = {
    "definition": frozenset({"DETAILS", "EXPLAINS", "PREREQUISITE_OF", "DEFINES_SCHEMA_OF"}),
    "comparison": frozenset({"CONTRASTS_WITH", "DETAILS"}),
    "example": frozenset({"EXAMPLE_OF", "DETAILS"}),
    "how_it_works": frozenset({"USES", "CONSUMES", "TRANSFORMS", "APPLIES_RULE", "SCHEDULES", "VERIFIES",
                               "RECORDS_CHANGE_OF", "DETAILS"}),
}

# Chỉnh bằng vòng tuning (research R7), không chỉnh bằng cảm tính. Giá trị không ghi chú là điểm xuất phát mà
# tuning 2026-12-08 không tìm được giá trị tốt hơn.
DEFAULTS: dict[str, float] = {
    "fts_w_heading": 3.0,
    "fts_w_desc": 1.5,
    "fts_w_title": 1.0,
    "min_fts": 0.01,             # điểm BM25 tối thiểu để một section từ khoá được nhận làm ứng viên
    "rrf_k": 60,
    "min_cos": 0.30,             # cosine tối thiểu để một section vector được nhận làm ứng viên
    "max_seeds_per_article": 3,  # tuning 2026-12-08 (reports/kbgraph-tuning-2026-12-08.md): 2 → 3
    "neighbor_sections": 3,
    "ppr_restart": 0.5,
    "ppr_iters": 20,
    "w_section_edge": 1.0,
    "w_article_edge": 0.5,
    "w_has_section": 0.3,
    "blend_ppr": 0.3,  # tuning 2026-12-08: 0.7 → 0.3
    "global_top": 10,          # global: bổ sung tối đa N bài có tóm tắt giống câu hỏi nhất (nếu chưa có hit)
}
PARAM_RANGES = {
    "fts_w_heading": (0.0, 100.0), "fts_w_desc": (0.0, 100.0), "fts_w_title": (0.0, 100.0),
    "min_fts": (0.0, 1000.0), "rrf_k": (1, 1000), "min_cos": (-1.0, 1.0),
    "max_seeds_per_article": (1, 20), "neighbor_sections": (0, 10), "ppr_restart": (0.01, 0.99),
    "ppr_iters": (1, 200), "w_section_edge": (0.0, 100.0), "w_article_edge": (0.0, 100.0),
    "w_has_section": (0.0, 100.0), "blend_ppr": (0.0, 1.0), "global_top": (0, 50),

}
FTS_POOL = 50
COS_POOL = 50
LIMITS = {"seeds": (1, 20), "depth": (0, 4), "limit": (1, 50), "max_chars": (200, 20000)}
STRATEGIES = ("default", "global")   # global: dùng kết quả default + bổ sung bài theo tóm tắt (GraphRAG global)
MAX_QUESTION = 1000


@dataclass
class Hit:
    section: str
    article: str
    topic: str
    heading: str
    updated: str
    score: float
    rrf: float
    ppr: float
    is_seed: bool
    path: list = field(default_factory=list)
    cites: list = field(default_factory=list)
    text: str = ""
    truncated: bool = False
    text_chars: int = 0
    parent: dict = field(default_factory=dict)  # section cha trong bài: {"id", "title"} hoặc {} (spec 005 US2)


@dataclass
class Result:
    status: str
    question: str
    params: dict
    model: str
    seeds: list = field(default_factory=list)
    hits: list = field(default_factory=list)
    stale: list = field(default_factory=list)
    notes: list = field(default_factory=list)
    trace: dict | None = None      # chỉ có khi retrieve(trace=True); dùng cho `eval` phân loại nguyên nhân bỏ sót
    plan: dict | None = None       # QueryPlan đã dùng (US1)
    organized: bool = False        # có đi qua organizer không (US3)
    merged: list = field(default_factory=list)   # các nhóm hit bị gộp (US3)
    groups: dict = field(default_factory=dict)   # đóng gói cha/con (US3)

    def to_dict(self) -> dict:
        d = asdict(self)
        if d["trace"] is None:
            del d["trace"]
        return d


def _numpy():
    """numpy nếu có (đi kèm fastembed), không thì None; nạp lười để lõi vẫn chạy chỉ bằng stdlib."""
    try:
        import numpy  # noqa: PLC0415 — nạp lười có chủ đích
    except ImportError:
        return None
    return numpy


class Index:
    """Graph và vector đã nạp (vector chuẩn hoá độ dài 1), dùng lại giữa các truy vấn trong cùng tiến trình."""

    def __init__(self, con, model: str) -> None:
        self.model = model
        self.built = store.built_at(con)
        self.graph = store.load_graph(con)
        self.vectors = {k: _unit(v) for k, v in store.load_vectors(con, model).items()}
        self.dim = len(next(iter(self.vectors.values()))) if self.vectors else 0
        self._ids = sorted(self.vectors)
        np = _numpy()
        self._mat = (np.asarray([self.vectors[s] for s in self._ids], dtype=np.float64)
                     if np is not None and self._ids else None)

    def is_current(self, con) -> bool:
        return store.built_at(con) == self.built

    def cosines(self, qv: list[float]) -> dict[str, float]:
        """Cosine giữa vector câu hỏi (đã chuẩn hoá) và mọi section. Dùng numpy nếu có; kết quả như Python thuần."""
        if self._mat is not None:
            np = _numpy()
            sims = self._mat @ np.asarray(qv, dtype=np.float64)
            return dict(zip(self._ids, sims.tolist()))
        return {sid: sum(map(operator.mul, qv, self.vectors[sid])) for sid in self._ids}


def _unit(v: list[float]) -> list[float]:
    n = sum(x * x for x in v) ** 0.5
    return [x / n for x in v] if n > 0 else list(v)


def validate_params(*, question: str, kind, seeds: int, depth: int, limit: int, max_chars: int,
                    strategy: str, params: dict | None) -> dict:
    if not isinstance(question, str) or not question.strip():
        raise ValueError("question không được rỗng")
    if len(question) > MAX_QUESTION:
        raise ValueError(f"question dài quá {MAX_QUESTION} ký tự")
    if kind is not None and kind not in KINDS:
        raise ValueError(f"kind phải là một trong {', '.join(KINDS)}: {kind}")
    if strategy not in STRATEGIES:
        raise ValueError(f"strategy phải là một trong {', '.join(STRATEGIES)}: {strategy}")
    for name, val in (("seeds", seeds), ("depth", depth), ("limit", limit), ("max_chars", max_chars)):
        lo, hi = LIMITS[name]
        if not isinstance(val, int) or isinstance(val, bool) or not lo <= val <= hi:
            raise ValueError(f"{name} phải là số nguyên trong khoảng {lo}–{hi}: {val}")
    merged = dict(DEFAULTS)
    for k, v in (params or {}).items():
        if k not in DEFAULTS:
            raise ValueError(f"tham số không có: {k}. Hợp lệ: {', '.join(DEFAULTS)}")
        lo, hi = PARAM_RANGES[k]
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not lo <= v <= hi:
            raise ValueError(f"tham số {k} phải nằm trong khoảng {lo}–{hi}: {v}")
        merged[k] = v
    return merged


def seeds_rrf(fts_ranked: list[str], cos_ranked: list[str], *, k: int = 60,
              top: int | None = None) -> list[tuple[str, float]]:
    """Reciprocal Rank Fusion: điểm = Σ 1/(k + hạng) trên hai danh sách (hạng bắt đầu từ 1); hoà điểm xếp theo id."""
    score: dict[str, float] = {}
    for ranked in (fts_ranked, cos_ranked):
        for i, sid in enumerate(ranked, 1):
            score[sid] = score.get(sid, 0.0) + 1.0 / (k + i)
    out = sorted(score.items(), key=lambda kv: (-kv[1], kv[0]))
    return out if top is None else out[:top]


def ppr(adj: dict[str, list[tuple[str, float]]], start: dict[str, float], *, restart: float = 0.5,
        iters: int = 20) -> dict[str, float]:
    """Personalized PageRank bằng lặp luỹ thừa. Node không có cạnh ra giữ khối lượng ở chính nó. Tất định."""
    nodes = sorted(set(adj) | {n for lst in adj.values() for n, _ in lst} | set(start))
    total = sum(start.values()) or 1.0
    p0 = {n: start.get(n, 0.0) / total for n in nodes}
    out_w = {n: sum(w for _, w in adj.get(n, ())) for n in nodes}
    p = dict(p0)
    for _ in range(iters):
        nxt = {n: restart * p0[n] for n in nodes}
        for n in nodes:
            m = p[n]
            if m == 0.0:
                continue
            if out_w[n] <= 0.0:
                nxt[n] += (1.0 - restart) * m
            else:
                f = (1.0 - restart) * m / out_w[n]
                for nb, w in adj[n]:
                    nxt[nb] += f * w
        p = nxt
    return p


def _article_lines(path: Path, cache: dict | None) -> tuple[list[str], list[bool]]:
    """Dòng và mặt nạ khối code của một bài gold; nhớ lại theo (đường dẫn, mtime) trong `cache` nếu có."""
    key = (str(path), path.stat().st_mtime_ns) if cache is not None else None
    if key is not None and key in cache:
        return cache[key]
    raw = path.read_text(encoding="utf-8").replace("\r", "")
    lines = raw.split("\n")
    _, fm_len = _fm.split(raw)
    val = (lines, code_mask(lines, fm_len))
    if key is not None:
        cache[key] = val
    return val


def section_text(vault: Path, section: _g.SectionNode, max_chars: int,
                 cache: dict | None = None) -> tuple[str, bool, int]:
    """Nội dung nguyên văn: từ dòng heading tới trước heading tiếp theo cùng cấp hoặc cao hơn (gồm heading con)."""
    topic, slug = section.article.split("/", 1)
    lines, mask = _article_lines(Path(vault) / "gold" / topic / f"{slug}.md", cache)
    i = section.line - 1
    m = HEADING_RE.match(lines[i]) if 0 <= i < len(lines) and not mask[i] else None
    if not m or clean_title(m.group(2)) != section.title:
        raise LookupError(f"heading {section.id} không còn ở dòng {section.line}")
    level = len(m.group(1))
    end = len(lines)
    for j in range(i + 1, len(lines)):
        if mask[j]:
            continue
        mj = HEADING_RE.match(lines[j])
        if mj and len(mj.group(1)) <= level:
            end = j
            break
    text = "\n".join(lines[i:end]).rstrip()
    full = len(text)
    return (text[:max_chars], True, full) if full > max_chars else (text, False, full)


def reach(graph: _g.Graph, seeds: list[str], *, rels, include_hubs: bool, max_depth: int = 10) -> dict[str, int]:
    """Section với tới được từ các điểm vào, kèm độ sâu nhỏ nhất, không giới hạn số section mỗi bài láng giềng.

    Dùng để phân biệt "không có đường tới" với "có đường nhưng sâu hơn `depth`" (FR-022).
    """
    by_article: dict[str, list[str]] = {}
    for s in graph.sections.values():
        by_article.setdefault(s.article, []).append(s.id)
    dist = {s: 0 for s in seeds}
    frontier = sorted(seeds)
    for d in range(max_depth):
        nxt: set[str] = set()
        for sid in frontier:
            for _e, other, _dir in _g.neighbors(graph, sid, rels=rels, include_hubs=include_hubs):
                if other not in dist:
                    dist[other] = d + 1
                    nxt.add(other)
            for e, other_art, _dir in _g.neighbors(graph, graph.sections[sid].article, include_hubs=include_hubs):
                if e.kind != _g.ARTICLE_REL:
                    continue
                for t in by_article.get(other_art, []):
                    if t not in dist:
                        dist[t] = d + 1
                        nxt.add(t)
        if not nxt:
            break
        frontier = sorted(nxt)
    return dist


def _validate_vectors(index: Index, embedder) -> None:
    if not index.vectors:
        raise store.StoreError(f"chưa có vector của model {index.model}. Chạy: {store.BUILD_CMD}")
    if index.dim != embedder.dim:
        raise store.StoreError(f"vector trong DB có {index.dim} chiều, model {embedder.name} có {embedder.dim}. "
                               f"Chạy: {store.BUILD_CMD}")
    missing = len(index.graph.sections) - len(index.vectors)
    if missing > 0:
        raise store.StoreError(f"còn {missing} section chưa có vector. Chạy: {store.BUILD_CMD}")


def _article_summaries(vault: Path, index: "Index") -> dict[str, str]:
    """{bài: tóm tắt} cho mỗi bài gold: tiêu đề + đoạn tóm tắt, **cắt theo ranh giới heading**
    (dừng trước `## ` đầu tiên; bỏ mốc trích dẫn `^[…]`; gộp khoảng trắng). Cache trên Index.

    Trước 2026-12-11 cắt cứng 400 ký tự: 123 bài bị cắt giữa tóm tắt, 147 bài dính heading H2 đầu.
    Bài không có H2 (không heading nào) mới fallback cắt ký tự.
    """
    cached = getattr(index, "_art_sums", None)
    if cached is not None:
        return cached
    out: dict[str, str] = {}
    for p in sorted(Path(vault).glob("gold/*/*.md")):
        if p.name == "_index.md":
            continue
        art_id = f"{p.parent.name}/{p.stem}"
        try:
            text = p.read_text(encoding="utf-8")
        except OSError:
            continue
        m = re.search(r"(?m)^# (.+)$", text)
        title = m.group(1).strip() if m else p.stem
        body = re.sub(r"(?s)^---.*?---\s*", "", text[m.end():] if m else text)
        h2 = re.search(r"(?m)^##\s", body)
        para = body[:h2.start()] if h2 else body[:400]
        para = re.sub(r"\^\[[^\]]*\]", " ", para)                 # bỏ mốc trích dẫn
        para = " ".join(l.strip() for l in para.split("\n") if l.strip())
        out[art_id] = f"{title}. {para}".strip()
    index._art_sums = out
    return out


def _parent_of(graph, sec) -> dict:
    """{"id", "title"} của section cha trong bài, hoặc {} nếu không có (spec 005 US2 — chỉ metadata)."""
    pid = getattr(sec, "parent_id", "")
    if not pid:
        return {}
    p = graph.sections.get(pid)
    return {"id": pid, "title": p.title if p else pid}


def _retrieve_global(con, vault: Path, question: str, *, embedder, kind, seeds: int, depth: int, limit: int,
                     include_hubs: bool, max_chars: int, params: dict, index: "Index", trace: bool,
                     res: "Result") -> "Result":
    """Chiến lược `global`: kết quả `default` (duyệt tối thiểu 3 bước) + bổ sung bài theo **tóm tắt
    topic + bài** (US2) giống câu hỏi nhất mà chưa có hit nào. Đường đi ghi `SUMMARY`. Dùng cho câu
    hỏi rộng gom nhiều bài."""
    base = _retrieve_impl(con, vault, question, embedder=embedder, kind=kind, seeds=seeds,
                    depth=max(depth, 3), limit=limit, include_hubs=include_hubs, max_chars=max_chars,
                    strategy="default", params=params, index=index, trace=trace)
    res.status, res.seeds, res.notes, res.stale, res.trace = base.status, base.seeds, base.notes, base.stale, base.trace
    if base.status != "ok" or params["global_top"] <= 0:
        res.hits = base.hits
        return res
    layer = _summaries.build(vault)
    # Vector tóm tắt cache trên Index kèm tên model: không nhúng lại ở mỗi lần gọi.
    vec_cache = getattr(index, "_sum_vecs", None)
    if vec_cache is None or vec_cache[0] != embedder.name:
        vecs = [_unit(v) for v in embedder.embed([e.text for e in layer], "passage")]
        vec_cache = (embedder.name, dict(zip([e.key for e in layer], vecs)))
        index._sum_vecs = vec_cache
    vecs = vec_cache[1]
    qv = _unit(embedder.embed([question], "query")[0])
    ranked = _summaries.rank(layer, qv, vecs, top=int(params["global_top"]))
    covered = {h.article for h in base.hits}
    added: list[Hit] = []
    for e, score in ranked:
        if e.level == "article":
            a_id, why = e.key, "tóm tắt bài"
        else:
            art = _summaries.best_article(layer, e.key, qv, vecs)
            if art is None:
                continue
            a_id, why = art.key, "tóm tắt topic"
        if a_id in covered:
            continue
        node = index.graph.articles.get(a_id)
        if node is None:
            continue
        best = max((s for s in index.graph.sections.values() if s.article == a_id),
                   key=lambda s: index.cosines(qv).get(s.id, -1.0))
        hit = Hit(best.id, a_id, node.topic, best.title, node.updated, round(score, 6), None, None, False,
                  [{"from": "sum:" + e.key, "to": best.id, "kind": "SUMMARY", "rel": "",
                    "reason": why, "direction": "out"}], list(best.cites))
        hit.parent = _parent_of(index.graph, best)
        try:
            hit.text, hit.truncated, hit.text_chars = section_text(vault, best, max_chars, {})
        except (LookupError, OSError) as ex:
            res.notes.append(f"không đọc được nội dung {best.id}: {ex}. Graph cũ so với gold; chạy {store.BUILD_CMD}")
        added.append(hit)
        covered.add(a_id)
        if len(added) >= limit - len(base.hits):
            break
    res.hits = base.hits[:limit - len(added)] + added
    if trace:
        res.trace["global_added"] = [h.section for h in added]
    return res


def _retrieve_impl(con, vault: Path, question: str, *, embedder, kind: str | None = None, seeds: int = 5,
                   depth: int = 2, limit: int = 25, include_hubs: bool = False, max_chars: int = 4000,
                   strategy: str = "global", params: dict | None = None, index: Index | None = None,
                   trace: bool = False) -> Result:
    P = validate_params(question=question, kind=kind, seeds=seeds, depth=depth, limit=limit,
                        max_chars=max_chars, strategy=strategy, params=params)
    vault = Path(vault)
    if index is None or index.model != embedder.name or not index.is_current(con):
        index = Index(con, embedder.name)
    _validate_vectors(index, embedder)
    g = index.graph
    used = {"kind": kind, "seeds": seeds, "depth": depth, "limit": limit, "include_hubs": include_hubs,
            "strategy": strategy, "max_chars": max_chars, **{k: P[k] for k in DEFAULTS}}
    res = Result("ok", question, used, embedder.name, stale=_g.stale(g, vault))
    if strategy == "global":
        return _retrieve_global(con, vault, question, embedder=embedder, kind=kind, seeds=seeds, depth=depth,
                                limit=limit, include_hubs=include_hubs, max_chars=max_chars, params=P,
                                index=index, trace=trace, res=res)

    # 1. Điểm vào: từ khoá (FTS5) + vector, gộp RRF
    fts = [(sid, s) for sid, s in store.fts_search(
        con, textindex.fts_query(question), w_heading=P["fts_w_heading"], w_desc=P["fts_w_desc"],
        w_title=P["fts_w_title"], limit=FTS_POOL) if s >= P["min_fts"]]
    qv = _unit(embedder.embed([question], "query")[0])
    cos_all = index.cosines(qv)
    cos_ranked_all = sorted(cos_all.items(), key=lambda kv: (-kv[1], kv[0]))
    cos = [(sid, c) for sid, c in cos_ranked_all[:COS_POOL] if c >= P["min_cos"]]
    if not fts and not cos:
        res.status = "no_entry_point"
        res.notes.append("không có điểm vào: không section nào khớp từ khoá hoặc đủ gần về nghĩa. "
                         "Gold không ghi nội dung này, hoặc câu hỏi cần đổi từ khoá.")
        return res
    fused = seeds_rrf([s for s, _ in fts], [s for s, _ in cos], k=int(P["rrf_k"]))
    fts_rank = {sid: i for i, (sid, _) in enumerate(fts, 1)}
    cos_val = dict(cos)
    rrf = dict(fused)
    chosen: list[str] = []
    per_article: dict[str, int] = {}
    for sid, _ in fused:
        art = g.sections[sid].article
        if per_article.get(art, 0) >= P["max_seeds_per_article"]:
            continue
        per_article[art] = per_article.get(art, 0) + 1
        chosen.append(sid)
        if len(chosen) >= seeds:
            break
    res.seeds = [{"section": s, "fts_rank": fts_rank.get(s), "cos": cos_val.get(s), "rrf": rrf[s]} for s in chosen]

    # 2. Mở rộng theo độ sâu: cạnh section có kiểu, rồi cạnh bài ↔ bài (cạnh hub bỏ trừ khi include_hubs)
    rels = KIND_RELS[kind] if kind else None
    by_article: dict[str, list[str]] = {}
    for s in g.sections.values():
        by_article.setdefault(s.article, []).append(s.id)
    dist: dict[str, int] = {s: 0 for s in chosen}
    parent: dict[str, tuple[str, dict]] = {}
    hub_skipped: set[str] = set()
    frontier = sorted(chosen)
    for d in range(depth):
        nxt: list[str] = []
        for sid in frontier:
            for e, other, direction in _g.neighbors(g, sid, rels=rels, include_hubs=include_hubs):
                if other not in dist:
                    dist[other] = d + 1
                    parent[other] = (sid, _step(sid, other, e, direction))
                    nxt.append(other)
            art = g.sections[sid].article
            if not include_hubs:
                for e, other, direction in g.index().get(art, []):
                    if e.kind == _g.ARTICLE_REL and e.hub:
                        hub_skipped.add(art)
            for e, other_art, direction in _g.neighbors(g, art, include_hubs=include_hubs):
                if e.kind != _g.ARTICLE_REL:
                    continue
                cand = sorted(by_article.get(other_art, []), key=lambda x: (-cos_all.get(x, -1.0), x))
                for t in cand[:int(P["neighbor_sections"])]:
                    if t not in dist:
                        dist[t] = d + 1
                        parent[t] = (sid, _step(art, other_art, e, direction))
                        nxt.append(t)
        frontier = sorted(set(nxt))
    if hub_skipped:
        res.notes.append(f"bỏ qua cạnh hub của {len(hub_skipped)} bài (include_hubs=False): "
                         + ", ".join(sorted(hub_skipped)))

    # 3. PPR trên tập đã duyệt: section ↔ section, section ↔ bài của nó, bài ↔ bài
    cand_set = set(dist)
    adj: dict[str, list[tuple[str, float]]] = {}

    def link(a: str, b: str, w: float) -> None:
        if w > 0:
            adj.setdefault(a, []).append((b, w))
            adj.setdefault(b, []).append((a, w))

    arts_in = sorted({g.sections[s].article for s in cand_set})
    for sid in sorted(cand_set):
        link(sid, "art:" + g.sections[sid].article, P["w_has_section"])
        for e, other, _dir in _g.neighbors(g, sid, rels=rels):
            if other in cand_set and sid < other:
                link(sid, other, P["w_section_edge"])
    for a in arts_in:
        for e, other_art, _dir in _g.neighbors(g, a, include_hubs=include_hubs):
            if e.kind == _g.ARTICLE_REL and other_art in arts_in and a < other_art:
                link("art:" + a, "art:" + other_art, P["w_article_edge"])
    for v in adj.values():
        v.sort()
    pr = ppr(adj, {s: rrf[s] for s in chosen}, restart=P["ppr_restart"], iters=int(P["ppr_iters"]))

    # 4. Điểm cuối = blend_ppr × PPR chuẩn hoá + (1 − blend_ppr) × RRF chuẩn hoá; lấy `limit` section đầu bảng
    pmax = max((pr.get(s, 0.0) for s in cand_set), default=0.0) or 1.0
    rmax = max((rrf.get(s, 0.0) for s in cand_set), default=0.0) or 1.0
    scored = []
    for s in cand_set:
        score = P["blend_ppr"] * pr.get(s, 0.0) / pmax + (1 - P["blend_ppr"]) * rrf.get(s, 0.0) / rmax
        scored.append((s, score))
    scored.sort(key=lambda kv: (-kv[1], kv[0]))

    if trace:
        res.trace = {"pool": sorted({s for s, _ in fts} | {s for s, _ in cos}), "visited": sorted(dist),
                     "seeds": list(chosen), "reach": reach(g, chosen, rels=rels, include_hubs=include_hubs)}

    # 5. Đọc nội dung nguyên văn và dựng đường đi
    text_cache: dict = {}
    for sid, score in scored[:limit]:
        sec = g.sections[sid]
        art = g.articles[sec.article]
        hit = Hit(sid, sec.article, art.topic, sec.title, art.updated, round(score, 6), round(rrf.get(sid, 0.0), 6),
                  round(pr.get(sid, 0.0), 6), sid in chosen, _path(sid, parent), list(sec.cites))
        hit.parent = _parent_of(g, sec)
        try:
            hit.text, hit.truncated, hit.text_chars = section_text(vault, sec, max_chars, text_cache)
        except (LookupError, OSError) as ex:
            res.notes.append(f"không đọc được nội dung {sid}: {ex}. Graph cũ so với gold; chạy {store.BUILD_CMD}")
        res.hits.append(hit)
    return res


def retrieve(con, vault: Path, question: str, *, embedder, kind: str | None = None, seeds: int = 5,
             depth: int = 2, limit: int = 25, include_hubs: bool = False, max_chars: int = 4000,
             strategy: str | None = None, params: dict | None = None, index: Index | None = None,
             trace: bool = False, auto: bool = False, organize: bool = False,
             organize_max_per_article: int = 0) -> Result:
    """Truy xuất (có query processor US1 và organizer US3). Người truyền `strategy`/`kind` thắng.

    Mặc định `strategy="global"` (recall bài tốt nhất). `auto=True`: gọi `query.classify` chọn
    `strategy` theo độ rộng câu hỏi (tuỳ chọn; để False thì dùng mặc định global).
    `organize=True`: đưa kết quả qua `kblib.organizer` (US3); `organize_max_per_article=0` không giới hạn.
    """
    plan = _query.merge(_query.classify(question), strategy=strategy, kind=kind) if auto else None
    eff_strategy = strategy if strategy is not None else (plan.strategy if plan is not None else "global")
    eff_kind = kind if kind is not None else (plan.kind if plan is not None else None)
    res = _retrieve_impl(con, vault, question, embedder=embedder, kind=eff_kind, seeds=seeds,
                         depth=depth, limit=limit, include_hubs=include_hubs, max_chars=max_chars,
                         strategy=eff_strategy, params=params, index=index, trace=trace)
    res.plan = plan.to_dict() if plan is not None else None
    if organize:
        from . import organizer as _org
        out = _org.organize(res, vault, max_per_article=organize_max_per_article)
        res.hits = out.hits
        res.merged = out.merged
        res.groups = out.groups
        res.notes.extend(out.notes)
        res.organized = True
    return res


def _step(frm: str, to: str, e: _g.Edge, direction: str) -> dict:
    return {"from": frm, "to": to, "kind": e.kind, "rel": e.rel, "reason": e.reason, "direction": direction}


def _path(sid: str, parent: dict) -> list[dict]:
    steps: list[dict] = []
    while sid in parent:
        sid, step = parent[sid]
        steps.append(step)
    return steps[::-1]
