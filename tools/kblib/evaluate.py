"""Tầng 3: đo truy xuất trên các trang serving đã lưu (`based_on` là đáp án chuẩn) và kiểm `## Dựa trên`.

Chỉ đọc. Không bao giờ ghi vào serving/. Contract: specs/002-kb-graph-retrieval/contracts/cli.md (eval, check-serving),
research.md R5.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from . import fm as _fm
from . import retrieve as R

_DATE_TAIL = re.compile(r"\s*\(\d{4}-\d{2}-\d{2}\)\s*$")
_DUATREN_REF = re.compile(r"\[\[([^\]|#]+)#([^\]|]+)(?:\|[^\]]*)?\]\]")
CAUSES = ("no_entry_point", "seed_cap", "beyond_depth", "ranked_below_limit")


@dataclass
class Page:
    page: str                       # serving/<slug>.md
    question: str
    refs: list = field(default_factory=list)       # [(article, heading)]
    bad_syntax: list = field(default_factory=list)


@dataclass
class EvalRow:
    page: str
    question: str
    split: str
    gold_set: list
    invalid_refs: list
    hits: list
    recall: float | None            # tìm được / số heading chuẩn
    missing: list                   # [{"section", "cause", "connected"}]
    recall_norm: float | None = None  # tìm được / min(limit, số heading chuẩn)
    gold_articles: list = field(default_factory=list)   # các bài (topic/slug) mà các heading chuẩn thuộc về
    hit_articles: list = field(default_factory=list)
    recall_article: float | None = None  # bài đúng / số bài cần — thước đo SC-001 (người dùng đổi 2026-12-09)


def split_of(index: int) -> str:
    """Nửa chẵn (theo thứ tự tên file) để chỉnh tham số, nửa lẻ để báo cáo số cuối (R5)."""
    return "tune" if index % 2 == 0 else "holdout"


def parse_page(path: Path, vault: Path) -> Page | None:
    meta = _fm.parse(Path(path).read_text(encoding="utf-8"))
    question = _fm.unquote(meta.get("question", ""))
    if not question or "based_on" not in meta:
        return None
    pg = Page(Path(path).relative_to(vault).as_posix(), question)
    for line in meta["based_on"].splitlines():
        s = _DATE_TAIL.sub("", line.strip().lstrip("-").strip()).strip()
        if not s:
            continue
        if "#" not in s or "/" not in s.split("#", 1)[0]:
            pg.bad_syntax.append(s)
            continue
        art, heading = s.split("#", 1)
        pg.refs.append((art.strip(), heading.strip()))
    return pg


def _eval_files(vault: Path, sources: str) -> list[Path]:
    """Nguồn `based_on`: `serving`, `fixture` (eval_query) hoặc `all`."""
    vault = Path(vault)
    files: list[Path] = []
    if sources in ("serving", "all"):
        files += sorted(p for p in (vault / "serving").glob("*.md") if not p.name.startswith("_"))
    if sources in ("fixture", "all"):
        files += sorted((vault / "tools" / "test" / "fixtures" / "eval_query").glob("*.md"))
    return files


def load_pages(vault: Path, sources: str = "all") -> list[tuple[int, Page]]:
    """(chỉ số trong danh sách đầy đủ, Page), sắp theo đường dẫn; chỉ số quyết định nửa tune/holdout."""
    out = []
    for i, p in enumerate(_eval_files(vault, sources)):
        pg = parse_page(p, Path(vault))
        if pg is not None:
            out.append((i, pg))
    return out


def classify_miss(sid: str, res: R.Result) -> tuple[str, bool]:
    """Nguyên nhân một heading chuẩn bị bỏ sót, và `connected` = có đường từ điểm vào tới nó ở độ sâu bất kỳ."""
    tr = res.trace or {}
    reach = tr.get("reach", {})
    connected = sid in reach
    if res.status == "no_entry_point":
        return "no_entry_point", False
    if sid in set(tr.get("visited", ())):
        return "ranked_below_limit", connected
    if sid in set(tr.get("pool", ())):
        return "seed_cap", connected
    if connected:
        return "beyond_depth", True
    return "no_entry_point", False


def evaluate_page(con, vault: Path, embedder, page: Page, split: str, *, index: R.Index, limit: int = 15,
                  params: dict | None = None, retrieve_kw: dict | None = None) -> EvalRow:
    sections = index.graph.sections
    gold_set, invalid = [], []
    for art, heading in page.refs:
        sid = f"{art}#{heading}"
        (gold_set if sid in sections else invalid).append(sid)
    invalid += [f"(cú pháp) {b}" for b in page.bad_syntax]
    res = R.retrieve(con, vault, page.question, embedder=embedder, limit=limit, params=params, index=index,
                     trace=True, **(retrieve_kw or {}))
    hit_ids = [h.section for h in res.hits]
    missing = []
    for sid in gold_set:
        if sid not in hit_ids:
            cause, connected = classify_miss(sid, res)
            missing.append({"section": sid, "cause": cause, "connected": connected})
    found = len(gold_set) - len(missing)
    recall = found / len(gold_set) if gold_set else None
    recall_norm = found / min(limit, len(gold_set)) if gold_set else None
    gold_articles = sorted({a for a, _h in page.refs if f"{a}#{_h}" in sections})
    hit_articles = sorted({sections[s].article for s in hit_ids if s in sections})
    found_a = len(set(gold_articles) & set(hit_articles))
    recall_article = found_a / len(gold_articles) if gold_articles else None
    return EvalRow(page.page, page.question, split, gold_set, invalid, hit_ids, recall, missing, recall_norm,
                   gold_articles, hit_articles, recall_article)


def run_eval(con, vault: Path, embedder, *, page: str | None = None, half: str | None = None, limit: int = 15,
             params: dict | None = None, retrieve_kw: dict | None = None,
             sources: str = "all") -> list[EvalRow]:
    if half not in (None, "tune", "holdout"):
        raise ValueError(f"half phải là tune hoặc holdout: {half}")
    index = R.Index(con, embedder.name)
    rows = []
    for i, pg in load_pages(vault, sources):
        if page and pg.page != page:
            continue
        sp = split_of(i)
        if half and sp != half:
            continue
        rows.append(evaluate_page(con, vault, embedder, pg, sp, index=index, limit=limit, params=params,
                                  retrieve_kw=retrieve_kw))
    if page and not rows:
        raise ValueError(f"không có trang {page} (hoặc trang không có question/based_on)")
    return rows


def _mean(xs: list[float]) -> float | None:
    return sum(xs) / len(xs) if xs else None


def summarize(rows: list[EvalRow]) -> dict:
    def part(sel):
        rs = [r.recall for r in sel if r.recall is not None]
        ns = [r.recall_norm for r in sel if r.recall_norm is not None]
        as_ = [r.recall_article for r in sel if r.recall_article is not None]
        return {"pages": len(sel), "scored": len(rs), "mean_recall": _mean(rs), "min_recall": min(rs, default=None),
                "mean_recall_norm": _mean(ns), "min_recall_norm": min(ns, default=None),
                "mean_recall_article": _mean(as_), "min_recall_article": min(as_, default=None),
                "pages_below_30_norm": sum(1 for x in ns if x < 0.30),
                "pages_below_30_article": sum(1 for x in as_ if x < 0.30)}
    causes = {c: 0 for c in CAUSES}
    disconnected = 0
    for r in rows:
        for m in r.missing:
            causes[m["cause"]] += 1
            disconnected += 0 if m["connected"] else 1
    return {"all": part(rows), "tune": part([r for r in rows if r.split == "tune"]),
            "holdout": part([r for r in rows if r.split == "holdout"]),
            "misses": sum(causes.values()), "causes": causes, "misses_not_connected": disconnected,
            "invalid_refs": sum(len(r.invalid_refs) for r in rows)}


def classification_accuracy(vault: Path, sources: str = "fixture") -> dict:
    """Đo % phân loại `scope` đúng trên fixture `eval_query` — SC-002.

    So `kblib.query.classify(question).scope` với nhãn `expect_scope` trong front matter.
    (`kind` không tự đặt, nên không đo.)
    """
    from . import query as _query
    rows = []
    for p in _eval_files(vault, sources):
        meta = _fm.parse(p.read_text(encoding="utf-8"))
        q = _fm.unquote(meta.get("question", ""))
        if not q:
            continue
        exp_scope = (meta.get("expect_scope") or "").strip() or None
        plan = _query.classify(q)
        rows.append({"file": p.name, "expect_scope": exp_scope, "got_scope": plan.scope,
                     "scope_ok": exp_scope is None or plan.scope == exp_scope})
    n = len(rows)
    s_ok = sum(r["scope_ok"] for r in rows)
    return {"n": n, "scope_ok": s_ok, "scope_pct": (s_ok / n) if n else None, "rows": rows}


def _pct(x: float | None) -> str:
    return "—" if x is None else f"{x * 100:.1f}%"


def format_markdown(rows: list[EvalRow], summary: dict, *, model: str, params: dict, limit: int, date: str,
                    half: str | None = None) -> str:
    out = [f"# Đo truy xuất bằng trang serving — {date}", "",
           f"Model embedding: `{model}`. `limit` = {limit}."
           + (f" Chỉ chạy nửa `{half}`." if half else ""), "",
           f"`recall chuẩn hoá` = tìm được / min({limit}, số heading chuẩn). `recall bài` = số bài cần tìm được / số bài cần (SC-001, đổi cách đo 2026-12-09).", "",
           "| trang | recall | recall bài | recall chuẩn hoá | số heading chuẩn | bỏ sót (nguyên nhân) | ref hỏng | nửa |",
           "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        miss = "; ".join(f"{m['section']} ({m['cause']}{'' if m['connected'] else ', không nối'})"
                         for m in r.missing) or "—"
        bad = "; ".join(r.invalid_refs) or "—"
        art = "—" if r.recall_article is None else _pct(r.recall_article)
        out.append(f"| {r.page} | {_pct(r.recall)} | {art} | {_pct(r.recall_norm)} | {len(r.gold_set)} | {miss} | {bad} "
                   f"| {r.split} |")
    out += ["", "## Trung bình", "",
            "| nhóm | số trang | có điểm | recall TB | thấp nhất | recall chuẩn hoá TB | thấp nhất | recall bài TB | thấp nhất | trang < 30% (chuẩn hoá / bài) |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for k in ("all", "tune", "holdout"):
        s = summary[k]
        out.append(f"| {k} | {s['pages']} | {s['scored']} | {_pct(s['mean_recall'])} | {_pct(s['min_recall'])} "
                   f"| {_pct(s['mean_recall_norm'])} | {_pct(s['min_recall_norm'])} "
                   f"| {_pct(s['mean_recall_article'])} | {_pct(s['min_recall_article'])} "
                   f"| {s['pages_below_30_norm']} / {s['pages_below_30_article']} |")
    out += ["", "## Nguyên nhân bỏ sót", "", "| nguyên nhân | số heading |", "| --- | --- |"]
    out += [f"| {c} | {n} |" for c, n in summary["causes"].items()]
    out += ["", f"Tổng bỏ sót: {summary['misses']}. Trong đó không có đường từ điểm vào ở độ sâu bất kỳ: "
                f"{summary['misses_not_connected']}. Ref `based_on` không có trong gold: {summary['invalid_refs']}.",
            "", "## Tham số", ""]
    out += [f"- `{k}` = {v}" for k, v in sorted(params.items())]
    return "\n".join(out) + "\n"


@dataclass
class ServingCheck:
    page: str
    question: str
    items: list = field(default_factory=list)      # [{"ref", "section", "status"}]
    seeds: list = field(default_factory=list)

    @property
    def violations(self) -> int:
        return sum(1 for i in self.items if i["status"] != "ok")


def duatren_refs(text: str) -> list[tuple[str, str]]:
    """Các `[[slug#heading]]` trong mục `## Dựa trên`."""
    body = text.replace("\r", "")
    m = re.search(r"^## Dựa trên[ \t]*\n(.*?)(?=^## |\Z)", body, re.S | re.M)
    return [(a.strip(), b.strip()) for a, b in _DUATREN_REF.findall(m.group(1))] if m else []


def check_serving(con, vault: Path, embedder, page_path: Path, *, limit: int = 15, params: dict | None = None,
                  index: R.Index | None = None, retrieve_kw: dict | None = None) -> ServingCheck:
    page_path = Path(page_path)
    text = page_path.read_text(encoding="utf-8")
    question = _fm.unquote(_fm.parse(text).get("question", ""))
    if not question:
        raise ValueError(f"{page_path.name} không có question trong front matter")
    index = index or R.Index(con, embedder.name)
    res = R.retrieve(con, vault, question, embedder=embedder, limit=limit, params=params, index=index,
                     **(retrieve_kw or {}))
    hit_ids = {h.section for h in res.hits}
    g = index.graph
    chk = ServingCheck(page_path.name, question, seeds=[s["section"] for s in res.seeds])
    for slug, heading in duatren_refs(text):
        ref = f"{slug}#{heading}"
        if "/" in slug:
            cands = [slug] if slug in g.articles else []
        else:
            cands = [k for k in g.articles if k.split("/", 1)[1] == slug]
        if len(cands) > 1:
            chk.items.append({"ref": ref, "section": None, "status": "ambiguous"})
        elif not cands:
            chk.items.append({"ref": ref, "section": None, "status": "unknown_article"})
        else:
            sid = f"{cands[0]}#{heading}"
            if sid not in g.sections:
                chk.items.append({"ref": ref, "section": sid, "status": "unknown_heading"})
            else:
                chk.items.append({"ref": ref, "section": sid, "status": "ok" if sid in hit_ids else "missing"})
    return chk
