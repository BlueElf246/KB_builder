"""kb_graph — graph truy xuất cho gold: model | build | query | stats | eval | check-serving.

Chạy từ gốc vault: python -I tools/kb_graph.py <lệnh> [tuỳ chọn]. Mặc định chỉ đọc.
Contract: specs/002-kb-graph-retrieval/contracts/cli.md
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from kblib import ROOT, embed, graph, retrieve, store  # noqa: E402

EXIT_OK, EXIT_FAIL, EXIT_ARGS, EXIT_MISSING = 0, 1, 2, 3
KINDS = ("definition", "comparison", "example", "how_it_works")
STRATEGIES = retrieve.STRATEGIES


def db_path(vault: Path) -> Path:
    return Path(vault) / "tools" / "_cache" / "kbgraph" / "kbgraph.db"


def format_report(g: graph.Graph, out) -> None:
    r = g.report
    rels = ", ".join(f"{k} {v}" for k, v in r["relations"].items()) or "không có"
    print(f"  bài: {r['articles']}", file=out)
    print(f"  section: {r['sections']}", file=out)
    print(f"  cạnh section: {r['section_edges']} ({rels})", file=out)
    print(f"  cạnh bài ↔ bài: {r['article_edges']} (trong đó cạnh hub: {r.get('article_edges_hub', 0)})", file=out)
    print(f"  hub (bậc > {g.params.get('hub_degree')}): {', '.join(r['hubs']) or 'không có'}", file=out)
    print(f"  bài không có cạnh bài ↔ bài: {len(r['no_article_edge'])}", file=out)
    for a in r["no_article_edge"][:20]:
        print(f"    - {a}", file=out)
    if len(r["no_article_edge"]) > 20:
        print(f"    … và {len(r['no_article_edge']) - 20} bài nữa", file=out)
    print(f"  cạnh bị bỏ: {len(g.dropped)}", file=out)
    for reason, n in r["dropped"].items():
        print(f"    {reason}: {n}", file=out)
    for d in g.dropped[:50]:
        print(f"    [{d.reason}] {d.article}:{d.line} {d.from_id!r} → {d.to_id!r} ({d.rel})", file=out)
    if len(g.dropped) > 50:
        print(f"    … và {len(g.dropped) - 50} cạnh nữa", file=out)
    if r["unreadable"]:
        print(f"  bài không đọc được: {len(r['unreadable'])}", file=out)
        for u in r["unreadable"]:
            print(f"    - {u['article']}: {u['error']}", file=out)


def cmd_stats(args, vault: Path, out, err, embedder_factory) -> int:
    if args.from_gold:
        g = graph.build(vault, hub_degree=args.hub_degree, hubs=frozenset(args.hub))
        print("Graph dựng từ gold (trong bộ nhớ, không ghi file)", file=out)
        format_report(g, out)
        if args.hash:
            con = store.open_memory()
            try:
                store.save_graph(con, g)
                print(f"structure_hash: {store.structure_hash(con)}", file=out)
            finally:
                con.close()
        return EXIT_OK
    try:
        con = store.open_db(db_path(vault))
    except store.StoreError as ex:
        print(f"Lỗi: {ex}", file=err)
        return EXIT_MISSING
    try:
        g = store.load_graph(con)
        print(f"Graph trong {db_path(vault)} (dựng lúc {store.built_at(con)})", file=out)
        format_report(g, out)
        stale = graph.stale(g, vault)
        print(f"  bài đổi từ lần dựng: {len(stale)}", file=out)
        for a in stale[:20]:
            print(f"    - {a}", file=out)
        for model, n in con.execute("SELECT model, COUNT(*) FROM vectors GROUP BY model ORDER BY model"):
            print(f"  vector: {n}/{len(g.sections)} section (model {model})", file=out)
        if args.hash:
            print(f"structure_hash: {store.structure_hash(con)}", file=out)
    finally:
        con.close()
    return EXIT_OK


def cmd_model(args, vault: Path, out, err, embedder_factory) -> int:
    print(f"model: {args.model}", file=out)
    print(f"thư mục lưu: {embed.cache_dir()}", file=out)
    if args.download:
        try:
            dim = embed.download_model(args.model)
        except embed.EmbedderUnavailable as ex:
            print(f"Lỗi: {ex}", file=err)
            return EXIT_MISSING
        print(f"đã tải, số chiều {dim}", file=out)
        return EXIT_OK
    try:
        e = embedder_factory(args.model)
    except embed.EmbedderUnavailable as ex:
        print(f"trạng thái: chưa dùng được — {ex}", file=out)
        return EXIT_MISSING
    print(f"trạng thái: đã tải, số chiều {e.dim}", file=out)
    return EXIT_OK


EMBED_BATCH = 64
INT_PARAMS = {"rrf_k", "max_seeds_per_article", "neighbor_sections", "ppr_iters"}


def parse_params(items: list[str]) -> dict:
    """`--param tên=giá trị` (lặp được) -> dict; kiểu số nguyên hay thực theo từng tham số."""
    out: dict = {}
    for item in items or []:
        if "=" not in item:
            raise ValueError(f"--param phải có dạng tên=giá trị: {item}")
        k, v = item.split("=", 1)
        try:
            out[k.strip()] = int(v) if k.strip() in INT_PARAMS else float(v)
        except ValueError:
            raise ValueError(f"giá trị của {k} không phải số: {v}") from None
    return out


def cmd_build(args, vault: Path, out, err, embedder_factory) -> int:
    g = graph.build(vault, hub_degree=args.hub_degree, hubs=frozenset(args.hub))
    path = db_path(vault)
    print(("Dựng graph (ghi file)" if args.apply else "Kế hoạch dựng graph (chưa ghi gì; thêm --apply để ghi)"),
          file=out)
    format_report(g, out)
    old = None
    if path.exists():
        try:
            old = store.open_db(path)
        except store.StoreError:
            old = None
    try:
        if not args.apply:
            needed = store.plan_vectors(old, g, args.model)
            print(f"  vector cần tính: {len(needed)}/{len(g.sections)} section (model {args.model})", file=out)
            print(f"  sẽ ghi vào: {path}", file=out)
            return EXIT_OK
        try:
            emb = embedder_factory(args.model)
        except embed.EmbedderUnavailable as ex:
            print(f"Lỗi: {ex}", file=err)
            return EXIT_MISSING
        needed = store.plan_vectors(old, g, emb.name)
        shas = store.embed_shas(g)
        rows = []
        for i in range(0, len(needed), EMBED_BATCH):
            batch = needed[i:i + EMBED_BATCH]
            vecs = emb.embed([graph.embed_text(g.sections[s], g.articles[g.sections[s].article]) for s in batch],
                             "passage")
            rows += [(s, emb.name, emb.dim, shas[s], embed.pack(v)) for s, v in zip(batch, vecs)]
            print(f"  đã nhúng {min(i + EMBED_BATCH, len(needed))}/{len(needed)}", file=out)
    finally:
        if old is not None:
            old.close()
    con = store.open_db(path, create=True)
    try:
        store.save_graph(con, g, vectors=rows)
        print(f"đã ghi {path}", file=out)
        print(f"  vector đã tính: {len(rows)}, dùng lại: {len(g.sections) - len(rows)}", file=out)
        print(f"  structure_hash: {store.structure_hash(con)}", file=out)
    finally:
        con.close()
    return EXIT_OK


def cmd_query(args, vault: Path, out, err, embedder_factory) -> int:
    params = parse_params(args.param)
    con = store.open_db(db_path(vault))
    try:
        try:
            emb = embedder_factory(args.model)
        except embed.EmbedderUnavailable as ex:
            print(f"Lỗi: {ex}", file=err)
            return EXIT_MISSING
        res = retrieve.retrieve(con, vault, args.question, embedder=emb, kind=args.kind, seeds=args.seeds,
                                depth=args.depth, limit=args.limit, include_hubs=args.include_hubs,
                                max_chars=args.max_chars, strategy=args.strategy, params=params,
                                auto=args.auto, organize=args.organize)
    finally:
        con.close()
    if args.json:
        print(json.dumps(res.to_dict(), ensure_ascii=False, indent=1), file=out)
        return EXIT_OK
    print(f"Câu hỏi: {res.question}", file=out)
    print(f"Kết quả: {res.status}; model {res.model}; chiến lược {res.params['strategy']}; "
          f"điểm vào: {len(res.seeds)}; heading: {len(res.hits)}", file=out)
    if res.plan:
        print(f"QueryPlan: scope={res.plan['scope']} strategy={res.plan['strategy']} "
              f"kind={res.plan['kind']} (nguồn: {res.plan['source']})", file=out)
    if res.stale:
        print(f"Cảnh báo: graph cũ hơn gold ở {len(res.stale)} bài: {', '.join(res.stale)}. "
              f"Chạy: {store.BUILD_CMD}", file=err)
    for n in res.notes:
        print(f"Ghi chú: {n}", file=out)
    if res.status != "ok":
        return EXIT_OK
    print("\n #  điểm    heading  ←  đường đi", file=out)
    for i, h in enumerate(res.hits, 1):
        via = "(điểm vào)" if h.is_seed else " ← ".join(
            f"{s['rel'] or s['kind']} {s['from']}" for s in reversed(h.path))
        parent = f"  [thuộc mục: {h.parent['title']}]" if h.parent else ""
        print(f"{i:2d}  {h.score:.3f}  {h.section}  {via}{parent}", file=out)
    print("\n--- nội dung ---", file=out)
    for i, h in enumerate(res.hits, 1):
        cut = f"  [cắt, đầy đủ {h.text_chars} ký tự]" if h.truncated else ""
        parent = f"  (thuộc mục: {h.parent['title']})" if h.parent else ""
        print(f"\n[{i}] {h.section}{parent}  (nguồn: {', '.join(h.cites) or 'không ghi'}){cut}\n{h.text}", file=out)
    return EXIT_OK


def cmd_eval(args, vault: Path, out, err, embedder_factory) -> int:
    from kblib import evaluate
    params = parse_params(args.param)
    if not 1 <= args.limit <= 50:
        raise ValueError(f"limit phải trong khoảng 1–50: {args.limit}")
    if args.page:
        p = (vault / args.page).resolve()
        if not re.fullmatch(r"serving/[a-z0-9][a-z0-9-]*\.md", args.page) or not p.is_file():
            raise ValueError(f"--page phải là serving/<slug>.md và tồn tại: {args.page}")
    con = store.open_db(db_path(vault))
    try:
        try:
            emb = embedder_factory(args.model)
        except embed.EmbedderUnavailable as ex:
            print(f"Lỗi: {ex}", file=err)
            return EXIT_MISSING
        rows = evaluate.run_eval(con, vault, emb, page=args.page, half=args.half, limit=args.limit, params=params,
                                 retrieve_kw={"strategy": args.strategy, "auto": args.auto},
                                 sources=args.eval_set)
    finally:
        con.close()
    summary = evaluate.summarize(rows)
    used = {**retrieve.DEFAULTS, **params}
    if args.json:
        print(json.dumps({"rows": [r.__dict__ for r in rows], "summary": summary, "model": emb.name,
                          "params": used, "limit": args.limit}, ensure_ascii=False, indent=1), file=out)
        return EXIT_OK
    today = date.today().isoformat()
    md = evaluate.format_markdown(rows, summary, model=emb.name, params=used, limit=args.limit, date=today,
                                  half=args.half)
    rp = vault / "reports" / f"kbgraph-eval-{today}.md"
    rp.parent.mkdir(parents=True, exist_ok=True)
    rp.write_text(md, encoding="utf-8", newline="\n")
    for k in ("all", "tune", "holdout"):
        s = summary[k]
        print(f"{k}: {s['scored']} trang, recall chuẩn hoá trung bình {evaluate._pct(s['mean_recall_norm'])} "
              f"(thấp nhất {evaluate._pct(s['min_recall_norm'])}, {s['pages_below_30_norm']} trang < 30%); "
              f"recall@{args.limit} {evaluate._pct(s['mean_recall'])}", file=out)
    print("bỏ sót theo nguyên nhân: " + ", ".join(f"{c} {n}" for c, n in summary["causes"].items()), file=out)
    print(f"báo cáo: {rp}", file=out)
    return EXIT_OK


def cmd_check_serving(args, vault: Path, out, err, embedder_factory) -> int:
    from kblib import evaluate
    params = parse_params(args.param)
    if not re.fullmatch(r"serving/[a-z0-9][a-z0-9-]*\.md", args.page) or not (vault / args.page).is_file():
        raise ValueError(f"trang phải là serving/<slug>.md và tồn tại: {args.page}")
    con = store.open_db(db_path(vault))
    try:
        try:
            emb = embedder_factory(args.model)
        except embed.EmbedderUnavailable as ex:
            print(f"Lỗi: {ex}", file=err)
            return EXIT_MISSING
        chk = evaluate.check_serving(con, vault, emb, vault / args.page, limit=args.limit, params=params,
                                     retrieve_kw={"strategy": args.strategy, "auto": args.auto})
    finally:
        con.close()
    if args.json:
        print(json.dumps({**chk.__dict__, "violations": chk.violations}, ensure_ascii=False, indent=1), file=out)
    else:
        print(f"{chk.page}: {len(chk.items)} heading trong ## Dựa trên, {chk.violations} không nằm trong kết quả",
              file=out)
        for it in chk.items:
            if it["status"] != "ok":
                print(f"  [{it['status']}] {it['ref']}", file=out)
        if chk.violations:
            print(f"  điểm vào đã dùng: {', '.join(chk.seeds) or 'không có'}", file=out)
    return EXIT_FAIL if chk.violations else EXIT_OK


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="kb_graph.py", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("stats", help="thống kê graph")
    s.add_argument("--from-gold", action="store_true", help="dựng trong bộ nhớ từ gold, không cần file .db")
    s.add_argument("--hash", action="store_true", help="in mã băm cấu trúc")
    s.add_argument("--hub-degree", type=int, default=graph.HUB_DEGREE_DEFAULT)
    s.add_argument("--hub", action="append", default=[], metavar="TOPIC/SLUG")
    s.set_defaults(run=cmd_stats)

    m = sub.add_parser("model", help="trạng thái hoặc tải model embedding")
    m.add_argument("--download", action="store_true", help="tải model (lệnh duy nhất cần mạng)")
    m.add_argument("--status", action="store_true")
    m.add_argument("--model", default=embed.DEFAULT_MODEL)
    m.set_defaults(run=cmd_model)

    b = sub.add_parser("build", help="dựng graph, chỉ mục chữ và vector vào file .db")
    b.add_argument("--apply", action="store_true", help="ghi file (mặc định chỉ in kế hoạch)")
    b.add_argument("--hub-degree", type=int, default=graph.HUB_DEGREE_DEFAULT)
    b.add_argument("--hub", action="append", default=[], metavar="TOPIC/SLUG")
    b.add_argument("--model", default=embed.DEFAULT_MODEL)
    b.set_defaults(run=cmd_build)

    q = sub.add_parser("query", help="truy xuất heading liên quan tới câu hỏi")
    q.add_argument("question")
    q.add_argument("--kind", choices=KINDS, default=None)
    q.add_argument("--seeds", type=int, default=5)
    q.add_argument("--depth", type=int, default=2)
    q.add_argument("--limit", type=int, default=25)
    q.add_argument("--include-hubs", action="store_true")
    q.add_argument("--max-chars", type=int, default=4000)
    q.add_argument("--strategy", choices=STRATEGIES, default=None,
                   help="default: seed từ khoá+vector, duyệt hẹp; global: default (duyệt tối thiểu 3 bước) + bổ sung theo tóm tắt topic+bài; bỏ trống = tự chọn (query processor)")
    q.add_argument("--auto", action="store_true",
                   help="bật query processor (tự chọn strategy theo độ rộng; mặc định tắt, dùng global)")
    q.add_argument("--organize", action="store_true", help="bật organizer (US3; mặc định tắt)")
    q.add_argument("--param", action="append", default=[], metavar="TÊN=GIÁ_TRỊ",
                   help="ghi đè hằng số xếp hạng (lặp được)")
    q.add_argument("--model", default=embed.DEFAULT_MODEL)
    q.add_argument("--json", action="store_true")
    q.set_defaults(run=cmd_query)

    ev = sub.add_parser("eval", help="đo recall trên các trang serving (based_on là đáp án chuẩn)")
    ev.add_argument("--page", default=None, metavar="serving/<slug>.md")
    ev.add_argument("--half", choices=("tune", "holdout"), default=None)
    ev.add_argument("--limit", type=int, default=25)
    ev.add_argument("--param", action="append", default=[], metavar="TÊN=GIÁ_TRỊ")
    ev.add_argument("--strategy", choices=STRATEGIES, default=None)
    ev.add_argument("--auto", action="store_true", help="bật query processor khi đo (mặc định tắt)")
    ev.add_argument("--set", dest="eval_set", choices=("serving", "fixture", "all"), default="all",
                    help="nguồn based_on: serving, fixture (eval_query), hoặc cả hai")
    ev.add_argument("--model", default=embed.DEFAULT_MODEL)
    ev.add_argument("--json", action="store_true", help="in JSON, không ghi báo cáo")
    ev.set_defaults(run=cmd_eval)

    cs = sub.add_parser("check-serving", help="kiểm ## Dựa trên của một trang serving nằm trong kết quả truy xuất")
    cs.add_argument("page", metavar="serving/<slug>.md")
    cs.add_argument("--limit", type=int, default=25)
    cs.add_argument("--param", action="append", default=[], metavar="TÊN=GIÁ_TRỊ")
    cs.add_argument("--strategy", choices=STRATEGIES, default=None)
    cs.add_argument("--auto", action="store_true")
    cs.add_argument("--model", default=embed.DEFAULT_MODEL)
    cs.add_argument("--json", action="store_true")
    cs.set_defaults(run=cmd_check_serving)
    return p


def main(argv: list[str] | None = None, *, embedder_factory=None, vault: Path = ROOT,
         out=None, err=None) -> int:
    out = out or sys.stdout
    err = err or sys.stderr
    factory = embedder_factory or embed.get_embedder
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as ex:  # argparse thoát bằng SystemExit; trả mã thay vì thoát tiến trình
        return int(ex.code or 0)
    try:
        return args.run(args, Path(vault), out, err, factory)
    except store.StoreError as ex:
        print(f"Lỗi: {ex}", file=err)
        return EXIT_MISSING
    except ValueError as ex:
        print(f"Lỗi: {ex}", file=err)
        return EXIT_ARGS


if __name__ == "__main__":
    sys.exit(main())
