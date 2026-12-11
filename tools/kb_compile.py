"""kb_compile — phần tất định của lệnh compile (tầng 1). Mặc định CHỈ IN KẾ HOẠCH; --apply mới ghi.

Chạy từ gốc vault:
  python -I tools/kb_compile.py pending
  python -I tools/kb_compile.py silver [<bronze>...] [--topic T] [--apply]
  python -I tools/kb_compile.py supersede [--apply]
  python -I tools/kb_compile.py state --init [--apply]
  python -I tools/kb_compile.py changed
  python -I tools/kb_compile.py bookkeep [--apply]

Contract: specs/001-kb-compile/contracts/cli.md. Constitution: .specify/memory/constitution.md.
Mã thoát: 0 xong / không có gì; 1 có việc bị từ chối (bronze rỗng, thiếu --topic, lệch silver); 2 dùng sai lệnh.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from kblib import ROOT, silver as S, state as ST, versions as V  # noqa: E402
from kblib.parse import parse  # noqa: E402


# ---------------------------------------------------------------- vault view
class Ctx:
    def __init__(self, root: Path, bronze: Path | None, out: Path | None, today: str):
        self.root = Path(root).resolve()
        self.bronze = Path(bronze).resolve() if bronze else self.root / "bronze"
        self.silver_dir = Path(out).resolve() if out else self.root / "silver"
        self.today = today
        self.silver: dict[str, dict] = {}
        for p in sorted(self.silver_dir.rglob("*.md")):
            if p.name == "_topics.md" or "_state" in p.parts:
                continue
            si = S.read(p)
            m = si.meta
            shas = {m.get("bronze_sha1", "")} | {e.get("bronze_sha1", "") for e in si.superseded}
            self.silver[si.doc_id] = {"path": p, "index": si, "bronze": m.get("bronze", ""),
                                      "source_url": m.get("source_url", ""), "topic": m.get("topic", ""),
                                      "shas": shas - {""}}
        self.files = V.live_bronze(self.root, self.bronze)
        self.groups = V.group_versions(self.files, self.silver)

    def rel(self, p: Path) -> str:
        try:
            return Path(p).resolve().relative_to(self.root).as_posix()
        except ValueError:
            return Path(p).as_posix()

    def status(self, g: V.VersionGroup) -> str:
        f = g.latest
        if f.empty:
            return "EMPTY"
        if not g.known:
            return "NEW"
        if f.sha1 in self.silver[g.key]["shas"]:
            return "OK"
        return "CHANGED"


def out(args, rows: list[dict], text_lines: list[str]) -> None:
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
    else:
        print("\n".join(text_lines) if text_lines else "(không có gì để làm)")


# ---------------------------------------------------------------- commands
def cmd_pending(c: Ctx, args) -> int:
    rows, lines = [], []
    for g in sorted(c.groups, key=lambda g: g.latest.rel):
        st = c.status(g)
        if st != "OK":
            r = {"status": st, "bronze": g.latest.rel, "doc_id": g.key, "sha1": g.latest.sha1}
            if st == "CHANGED":
                r["old_sha1"] = c.silver[g.key]["index"].meta.get("bronze_sha1", "")
            rows.append(r)
            extra = {"NEW": f"doc_id={g.key}", "CHANGED": f"doc_id={g.key}  sha1 {r.get('old_sha1')} -> {g.latest.sha1}",
                     "EMPTY": "(C4: bỏ qua, cần clip lại hoặc tự xoá)"}[st]
            lines.append(f"{st:<8} {g.latest.rel}  {extra}")
        if g.older:
            rows.append({"status": "VERSIONS", "doc_id": g.key, "latest": g.latest.rel,
                         "older": [m.rel for m in g.older]})
            lines.append(f"VERSIONS {g.key}  latest={g.latest.rel}  older={len(g.older)}")
    out(args, rows, lines)
    return 0


def cmd_silver(c: Ctx, args) -> int:
    wanted = {str(Path(p).resolve()) for p in args.files}
    rc, rows, lines = 0, [], []
    for g in sorted(c.groups, key=lambda g: g.latest.rel):
        f = g.latest
        if wanted and str(f.path.resolve()) not in wanted:
            continue
        st = c.status(g)
        if st == "OK":
            continue
        if st == "EMPTY":
            rc = 1
            lines.append(f"REFUSE   {f.rel}  C4: bronze rỗng")
            rows.append({"status": "refused", "bronze": f.rel, "rule": "C4"})
            continue
        doc = parse(f.path.read_text(encoding="utf-8"))
        bronze_rel = c.rel(f.path)
        if st == "NEW":
            if not args.topic:
                rc = 1
                lines.append(f"NEED     {f.rel}  doc_id={g.key}: cần --topic (phiên Claude chọn topic trước)")
                rows.append({"status": "need_topic", "bronze": f.rel, "doc_id": g.key})
                continue
            dest = c.silver_dir / args.topic / f"{g.key}.md"
            if dest.exists():
                rc = 1
                lines.append(f"REFUSE   {dest}: đã tồn tại")
                continue
            idx = S.skeleton(doc, doc_id=g.key, bronze_rel=bronze_rel, topic=args.topic, today=c.today)
            stats = {"added": len(doc.sections)}
        else:  # CHANGED
            dest = c.silver[g.key]["path"]
            old_state = ST.load(c.silver_dir, g.key)
            idx, stats = S.merge(c.silver[g.key]["index"], doc, old_state, bronze_rel=bronze_rel, today=c.today)
        changed = S.write(dest, idx, apply=args.apply)
        ST.save(c.silver_dir, ST.build(doc, g.key, bronze_rel, c.today), apply=args.apply)
        verb = ("WROTE" if args.apply else "WOULD") if changed else "SAME"
        lines.append(f"{verb:<8} {c.rel(dest)}  {st}  {len(doc.sections)} section  {stats}")
        rows.append({"status": verb.lower(), "silver": c.rel(dest), "kind": st, "stats": stats})
    if not lines:
        lines.append("0 thay đổi")
    out(args, rows, lines)
    return rc


def cmd_supersede(c: Ctx, args) -> int:
    rows, lines = [], []
    for g in c.groups:
        if not g.older or not g.known:
            continue
        info = c.silver[g.key]
        if info["bronze"] != g.latest.rel or g.latest.sha1 not in info["shas"]:
            lines.append(f"WAIT     {g.key}: bản mới nhất {g.latest.rel} chưa có silver — chạy `silver` trước")
            continue
        idx = info["index"]
        for m in sorted(g.older, key=lambda m: (m.created, m.path.stat().st_mtime)):
            mv = V.move_superseded(c.root, m.path, g.key, apply=args.apply)
            idx.superseded.append({"bronze": c.rel(mv.dst), "bronze_sha1": m.sha1,
                                   "note": f"clip {m.created or 'không rõ ngày'}"})
            lines.append(f"{'MOVED' if args.apply else 'WOULD'}    {m.rel} -> {c.rel(mv.dst)}")
            rows.append({"from": m.rel, "to": c.rel(mv.dst), "applied": args.apply})
        S.write(info["path"], idx, apply=args.apply)
    out(args, rows, lines)
    return 0


def same_span(a, b, lines: list[str]) -> bool:
    """Cùng dòng đầu; dòng cuối chỉ được khác nhau bởi dòng trống (research R2)."""
    if a is None or b is None or a[0] != b[0]:
        return False
    lo, hi = sorted((a[1], b[1]))
    return all(not (lines[n - 1].strip() if n - 1 < len(lines) else "") for n in range(lo + 1, hi + 1))


def compat(idx: S.SilverIndex, text: str) -> tuple[str, list[str]]:
    """So bảng silver cũ với parse(): trả (layout khớp | 'mismatch', danh sách lệch)."""
    want = {r.id: r.span for r in idx.rows if r.span}
    first: list[str] | None = None
    for layout in ("standard", "preamble_in_s1"):
        doc = parse(text, layout=layout)
        got = {s.id: (s.start, s.end) for s in doc.sections}
        problems = [f"{k}: silver {v} / parse {got.get(k)}" for k, v in want.items()
                    if not same_span(v, got.get(k), doc.lines)]
        problems += [f"{k}: chỉ có trong parse" for k in got if k not in want]
        if not problems:
            return layout, []
        first = first if first is not None else problems
    return "mismatch", first or []


def cmd_state(c: Ctx, args) -> int:
    if not args.init:
        print("dùng: state --init", file=sys.stderr)
        return 2
    rows, lines, ok, bad, skipped = [], [], 0, 0, 0
    for doc_id, info in sorted(c.silver.items()):
        if ST.load(c.silver_dir, doc_id) is not None:
            skipped += 1
            continue
        bp = c.root / info["bronze"]
        if not bp.exists():
            lines.append(f"MISSING  {doc_id}: không thấy bronze {info['bronze']}")
            bad += 1
            continue
        text = bp.read_text(encoding="utf-8")
        layout, problems = compat(info["index"], text)
        if layout == "mismatch":
            bad += 1
            lines.append(f"MISMATCH {c.rel(info['path'])}: {len(problems)} lệch, ví dụ {problems[:2]}")
            rows.append({"silver": c.rel(info["path"]), "match": False, "problems": problems})
            continue
        ok += 1
        ST.save(c.silver_dir, ST.build(parse(text, layout=layout), doc_id, info["bronze"], c.today, layout), apply=args.apply)
        rows.append({"silver": c.rel(info["path"]), "match": True, "layout": layout})
    total = ok + bad + skipped
    pct = 100 * (ok + skipped) / total if total else 100.0
    lines.append(f"khớp {ok + skipped}/{total} ({pct:.1f}%) · đã có state {skipped} · lệch {bad} · "
                 f"{'đã ghi' if args.apply else 'chưa ghi (thêm --apply)'} state cho {ok} file khớp")
    out(args, rows, lines)
    return 0 if pct >= 95 else 1


# ---------------------------------------------------------------- US4: sổ sách gold (C11, C14, C16)
def gold_articles(c: Ctx) -> list:
    from kblib import gold as G
    gd = c.root / "gold"
    return [G.read(p) for p in sorted(gd.rglob("*.md")) if p.parent != gd and p.stem != "_index"]


def claims_of(arts) -> dict[tuple[str, str], list]:
    out: dict[tuple[str, str], list] = {}
    for a in arts:
        for doc, sid in a.sources:
            if sid and a not in out.setdefault((doc, sid), []):
                out[(doc, sid)].append(a)
    return out


def link_for(a, doc: str, sid: str, arts) -> str:
    slug = a.path.stem
    name = slug if sum(1 for x in arts if x.path.stem == slug) == 1 else a.key
    head = next((h.title for h in a.headings if (doc, sid) in h.cites), None)
    return f"[[{name}#{head}]]" if head else f"[[{name}]]"


def first_sentence(a) -> str:
    """Câu đầu của đoạn tóm tắt ngay sau '# Tiêu đề'."""
    lines = a.text.split("\n")
    try:
        i = next(k for k, l in enumerate(lines) if l.startswith("# "))
    except StopIteration:
        return "TODO"
    para = []
    for l in lines[i + 1:]:
        if l.startswith("#"):
            break
        if l.strip():
            para.append(l.strip())
        elif para:
            break
    text = " ".join(para)
    m = re.match(r"(.+?[.!?])(\s|$)", text)
    return (m.group(1) if m else text)[:200] or "TODO"


def cmd_bookkeep(c: Ctx, args) -> int:
    arts = gold_articles(c)
    claims = claims_of(arts)
    rows, lines, rc = [], [], 0
    for doc_id, info in sorted(c.silver.items()):
        idx, changed = info["index"], False
        for r in idx.rows:
            if r.gold.strip() and r.gold.strip() != "TODO":
                continue
            owners = claims.get((doc_id, r.id), [])
            if len(owners) == 1:
                r.gold, r.raw, changed = link_for(owners[0], doc_id, r.id, arts), None, True
                lines.append(f"FILL     {c.rel(info['path'])} {r.id} -> {r.gold}")
                rows.append({"silver": c.rel(info["path"]), "sid": r.id, "gold": r.gold})
            elif len(owners) > 1:
                rc = 1
                lines.append(f"C11      {doc_id}#{r.id} được {len(owners)} bài nhận: "
                             f"{', '.join(a.key for a in owners)} — không điền, cần người quyết")
        if changed:
            S.write(info["path"], idx, apply=args.apply)
    gd = c.root / "gold"
    mi = gd / "_master-index.md"
    master = mi.read_text(encoding="utf-8") if mi.exists() else ""
    add_master = []
    for tdir in sorted(d for d in gd.iterdir() if d.is_dir()) if gd.exists() else []:
        t = tdir.name
        if f"[[{t}/_index" not in master:
            add_master.append(f"- [[{t}/_index|{t}]] — TODO mô tả topic")
        ip = tdir / "_index.md"
        itext = ip.read_text(encoding="utf-8") if ip.exists() else f"# {t}\n"
        add = []
        for a in [a for a in arts if a.path.parent == tdir]:
            if not re.search(rf"\[\[(?:{re.escape(t)}/)?{re.escape(a.path.stem)}(?:[\]|#])", itext):
                add.append(f"- [[{a.path.stem}]] — {first_sentence(a)}")
        if add:
            lines += [f"INDEX    {c.rel(ip)} + {x}" for x in add]
            rows += [{"index": c.rel(ip), "row": x} for x in add]
            if args.apply:
                ip.write_text(itext.rstrip("\n") + "\n" + "\n".join(add) + "\n", encoding="utf-8", newline="\n")
    if add_master:
        lines += [f"INDEX    gold/_master-index.md + {x}" for x in add_master]
        if args.apply:
            mi.write_text(master.rstrip("\n") + "\n" + "\n".join(add_master) + "\n", encoding="utf-8", newline="\n")
    if not lines:
        lines.append("0 thay đổi")
    elif not args.apply:
        lines.append("(chưa ghi — thêm --apply)")
    out(args, rows, lines)
    return rc


def cmd_changed(c: Ctx, args) -> int:
    """Section đổi (so StateFile với bronze hiện tại, hoặc đã gắn ⚠ changed khi refresh) → bài nhà cần sửa."""
    from kblib.parse import PARSER_VERSION
    claims = claims_of(gold_articles(c))
    rows, lines = [], []
    for doc_id, info in sorted(c.silver.items()):
        sids: dict[str, str] = {}
        old = ST.load(c.silver_dir, doc_id)
        bp = c.root / info["bronze"]
        if old and old.get("parser_version") != PARSER_VERSION:
            lines.append(f"STATE    {doc_id}: parser_version {old.get('parser_version')} ≠ {PARSER_VERSION} — chạy `state --init` lại")
        elif old and bp.is_file():
            lay = old.get("layout", "standard")
            d = ST.diff(old, ST.build(parse(bp.read_text(encoding="utf-8"), layout=lay), doc_id, info["bronze"], layout=lay))
            for kind in ("changed", "added", "removed"):
                for sid in d[kind]:
                    sids[sid] = kind
        for r in info["index"].rows:
            if r.description.startswith(S.CHANGED):
                sids.setdefault(r.id, "flagged")
        for sid, kind in sorted(sids.items(), key=lambda kv: (len(kv[0]), kv[0])):
            homes = [a.key for a in claims.get((doc_id, sid), [])] or ["(chưa có bài nhà)"]
            rows.append({"doc_id": doc_id, "sid": sid, "kind": kind, "home": homes})
            lines.append(f"{kind.upper():<8} {doc_id}#{sid} -> {', '.join(homes)}")
    out(args, rows, lines)
    return 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["pending", "silver", "supersede", "state", "changed", "bookkeep"])
    ap.add_argument("files", nargs="*", help="bronze cụ thể (lệnh silver)")
    ap.add_argument("--root", default=str(ROOT), help="gốc vault (mặc định: vault chứa tools/)")
    ap.add_argument("--bronze", help="thư mục bronze (mặc định <root>/bronze)")
    ap.add_argument("--out", help="thư mục silver (mặc định <root>/silver)")
    ap.add_argument("--topic", help="topic cho silver mới (phiên Claude chọn)")
    ap.add_argument("--init", action="store_true", help="state: sinh StateFile cho silver chưa có")
    ap.add_argument("--apply", action="store_true", help="ghi file (mặc định chỉ in kế hoạch)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--today", default=date.today().isoformat(), help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    c = Ctx(Path(args.root), args.bronze, args.out, args.today)
    return {"pending": cmd_pending, "silver": cmd_silver, "supersede": cmd_supersede, "state": cmd_state,
            "changed": cmd_changed, "bookkeep": cmd_bookkeep}[args.cmd](c, args)


if __name__ == "__main__":
    sys.exit(main())
