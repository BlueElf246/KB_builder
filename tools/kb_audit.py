#!/usr/bin/env python3
"""Mechanical audit of the research_space knowledge base (read-only).

Runs every check from CLAUDE.md -> "audit" that does not need judgment, so the
nightly job (or a human) only has to look at what this script reports.

Usage (from anywhere):
    python -I tools/kb_audit.py                 # markdown report to stdout
    python -I tools/kb_audit.py --json          # same findings as JSON
    python -I tools/kb_audit.py --since 2026-11-25   # scope "changed gold" list
    python -I tools/kb_audit.py --baseline tools/kb_baseline.json   # tầng 2: chỉ vi phạm MỚI làm fail
    python -I tools/kb_audit.py --baseline tools/kb_baseline.json --update-baseline   # chỉ được rút ngắn
    python -I tools/kb_audit.py --changed gold/t/a.md silver/t/x.md   # chỉ báo cho các file này (hook agent)

Luật tầng 2 (constitution .specify/memory/constitution.md): C4, C6, C7, C8, C15, C18 + các check cũ gắn
C1, C9, C11, C15. Contract: specs/001-kb-compile/contracts/cli.md.

Chỉ ghi file khi --init-baseline / --update-baseline. Mã thoát: 0 không có vi phạm mới (hoặc không dùng
--baseline), 1 có vi phạm mới / baseline bị từ chối, 2 dùng sai lệnh.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kblib import fm as kfm, gold as kgold, ids as kids, parse as kparse, versions as kver  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BRONZE, SILVER, GOLD, SERVING, REPORTS = (ROOT / d for d in ("bronze", "silver", "gold", "serving", "reports"))
SUPERSEDED = BRONZE / "_superseded"


def set_root(root: Path) -> None:
    """Đổi vault cần kiểm (test dùng vault tạm)."""
    global ROOT, BRONZE, SILVER, GOLD, SERVING, REPORTS, SUPERSEDED
    ROOT = Path(root).resolve()
    BRONZE, SILVER, GOLD, SERVING, REPORTS = (ROOT / d for d in ("bronze", "silver", "gold", "serving", "reports"))
    SUPERSEDED = BRONZE / "_superseded"

RELATIONS = {
    "TRANSFORMS", "DEFINES_SCHEMA_OF", "APPLIES_RULE", "DETAILS", "VERIFIES", "CONSUMES", "SCHEDULES",
    "RECORDS_CHANGE_OF", "EXPLAINS", "EXAMPLE_OF", "CONTRASTS_WITH", "PREREQUISITE_OF", "USES",
}

LINK_RE = re.compile(r"\[\[([^\]\n]+?)\]\]")
CITE_RE = re.compile(r"\^\[([^\]\n]+?)\]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
SECTION_ID_RE = re.compile(r"^[sp]\d+$")


# ---------------------------------------------------------------- helpers
def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


sha12 = kids.sha12              # C2 — một chỗ duy nhất (kblib)
front_matter = kfm.parse
unquote = kfm.unquote


def strip_code(text: str) -> list[tuple[int, str]]:
    """(line_no, line) pairs outside fenced code blocks, inline `code` blanked. Khối code theo kblib (C5)."""
    lines = text.splitlines()
    mask = kparse.code_mask(lines)
    return [(i, re.sub(r"`[^`]*`", "", line)) for i, line in enumerate(lines, 1) if not mask[i - 1]]


def norm_heading(h: str) -> str:
    h = CITE_RE.sub("", h)  # "## Bảng stg   ^[GORIC-3687#s6]"
    h = unicodedata.normalize("NFC", h.replace("\\", ""))
    return re.sub(r"\s+", " ", h).strip().casefold()


def headings_of(text: str) -> set[str]:
    hs = set()
    for _, line in strip_code(text):
        m = HEADING_RE.match(line)
        if m:
            hs.add(norm_heading(m.group(2)))
    return hs


def sections_by_name(text: str) -> dict[str, list[str]]:
    """Map every heading (normalized) -> its own body lines, up to the next heading of any level."""
    res: dict[str, list[str]] = {}
    cur = None
    lines = text.splitlines()
    mask = kparse.code_mask(lines)
    for i, line in enumerate(lines):
        m = None if mask[i] else HEADING_RE.match(line)
        if m:
            cur = norm_heading(m.group(2))
            res.setdefault(cur, [])
            continue
        if cur is not None:
            res[cur].append(line)
    return res


expand_ids = kgold.expand_ids
parse_refs = kgold.parse_refs


def to_date(s: str) -> date | None:
    try:
        return datetime.strptime(s.strip()[:10], "%Y-%m-%d").date()
    except ValueError:
        return None


# ---------------------------------------------------------------- load vault
class Vault:
    def __init__(self) -> None:
        self.silver: dict[str, dict] = {}        # doc_id -> info
        self.silver_files: list[Path] = sorted(p for p in SILVER.rglob("*.md") if p.name != "_topics.md")
        self.known_sha: set[str] = set()
        for p in self.silver_files:
            text = read(p)
            fm = front_matter(text)
            doc_id = unquote(fm.get("doc_id", p.stem))
            rows = {}
            for ln, line in enumerate(text.splitlines(), 1):
                cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else []
                if cells and SECTION_ID_RE.match(cells[0]):
                    rows[cells[0]] = {"line": ln, "gold": cells[-1] if len(cells) >= 6 else ""}
            for m in re.finditer(r"^[ \t-]*bronze_sha1:\s*([0-9a-f]{12})", text, re.M):
                self.known_sha.add(m.group(1))
            self.silver[doc_id] = {"path": p, "text": text, "fm": fm, "rows": rows}

        self.gold: dict[str, dict] = {}          # "topic/slug" -> info (slug '_index' for topic index)
        self.gold_by_slug: dict[str, list[str]] = defaultdict(list)
        for p in sorted(GOLD.rglob("*.md")):
            if p.parent == GOLD:
                continue  # _master-index.md handled separately
            key = f"{p.parent.name}/{p.stem}"
            text = read(p)
            self.gold[key] = {"path": p, "text": text, "fm": front_matter(text), "headings": headings_of(text)}
            self.gold_by_slug[p.stem].append(key)

        self.serving: dict[str, dict] = {}
        for p in sorted(SERVING.glob("*.md")):
            text = read(p)
            self.serving[p.stem] = {"path": p, "text": text, "fm": front_matter(text), "headings": headings_of(text)}

        self.topics = set()
        tp = SILVER / "_topics.md"
        if tp.exists():
            for line in read(tp).splitlines():
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if line.lstrip().startswith("|") and cells and re.fullmatch(r"[a-z0-9][a-z0-9-]*", cells[0]):
                    self.topics.add(cells[0])

    # resolve "[[target#heading|alias]]" written in `src_key` context
    def resolve(self, target: str, own_headings: set[str] | None):
        target = target.split("|", 1)[0].strip()
        name, _, anchor = target.partition("#")
        name, anchor = name.strip(), anchor.strip()
        if not name:  # [[#heading]] -> same file
            if own_headings is None:
                return "ok", None
            return ("ok", None) if norm_heading(anchor) in own_headings else ("missing-heading", anchor)
        heads = None
        if (ROOT / name).is_file():  # embeds / file links: ![[bronze/attachments/x.png]]
            return "ok", None
        if "/" in name:
            if name in self.gold:
                heads = self.gold[name]["headings"]
            elif name.split("/")[-1] in self.serving and name.startswith("serving/"):
                heads = self.serving[name.split("/")[-1]]["headings"]
            else:
                return "missing-target", name
        elif name in self.gold_by_slug:
            keys = self.gold_by_slug[name]
            if len(keys) > 1:
                return "ambiguous", f"{name} -> {', '.join(keys)}"
            heads = self.gold[keys[0]]["headings"]
        elif name in self.serving:
            heads = self.serving[name]["headings"]
        elif name in self.silver:
            heads = headings_of(self.silver[name]["text"])
        elif (ROOT / name).exists() or (ROOT / f"{name}.md").exists():
            return "ok", None
        else:
            return "missing-target", name
        if anchor and norm_heading(anchor) not in heads:
            return "missing-heading", f"{name}#{anchor}"
        return "ok", None


# ---------------------------------------------------------------- checks
def check_bronze(v: Vault, F: dict) -> None:
    for p in sorted(BRONZE.rglob("*.md")):
        parts = p.relative_to(BRONZE).parts
        if parts[0] == "attachments":
            continue
        if sha12(p) not in v.known_sha:
            F["pending_bronze"].append({"file": rel(p), "sha1": sha12(p)})
    # nhóm phiên bản theo kblib (C3): doc_id silver trước, rồi source_key; hai doc_id khác nhau không gộp
    sil = {d: {"bronze": unquote(s["fm"].get("bronze", "")), "source_url": unquote(s["fm"].get("source_url", "")),
               "shas": {m for m in re.findall(r"bronze_sha1:\s*([0-9a-f]{12})", s["text"])}}
           for d, s in v.silver.items()}
    files = kver.live_bronze(ROOT, BRONZE)
    for g in kver.group_versions(files, sil):
        if g.older:
            F["old_versions_outside_superseded"].append(
                {"source": g.key, "latest": g.latest.rel, "older": [m.rel for m in g.older]})
    for f in files:
        if f.empty and f.sha1 not in v.known_sha:
            F["C4"].append(finding("C4", f.rel, None, f"C4|{f.rel}",
                                   "bronze rỗng — clip lại hoặc tự xoá; kb_compile bỏ qua file này"))


def check_silver(v: Vault, F: dict) -> None:
    for doc_id, s in v.silver.items():
        f = rel(s["path"])
        for sid, row in s["rows"].items():
            if not row["gold"]:
                F["silver_empty_gold_cell"].append({"file": f, "section": sid, "line": row["line"]})
        secs = sections_by_name(s["text"])
        old = secs.get(norm_heading("Phiên bản bronze cũ"))
        if old is not None:
            body = "\n".join(old)
            n_yaml = len(re.findall(r"^\s*```ya?ml", body, re.M))
            if "superseded:" not in body or n_yaml > 1:
                F["silver_not_compacted"].append({"file": f, "yaml_blocks": n_yaml})
        bronze = unquote(s["fm"].get("bronze", ""))
        if bronze and not (ROOT / bronze).exists():
            F["silver_bronze_missing"].append({"file": f, "bronze": bronze})
        for m in re.finditer(r'^\s*-?\s*bronze:\s*"?([^"\n]+)"?', "\n".join(old or []), re.M):
            if not (ROOT / m.group(1)).exists():
                F["silver_bronze_missing"].append({"file": f, "bronze": m.group(1), "in": "superseded list"})


def check_gold(v: Vault, F: dict) -> None:
    claims: dict[tuple[str, str], list[str]] = defaultdict(list)
    for key, g in v.gold.items():
        if g["path"].stem == "_index":
            continue
        f = rel(g["path"])
        for doc, sid in parse_refs(g["fm"].get("sources", "")):
            if doc not in v.silver:
                F["sources_missing_section"].append({"file": f, "ref": f"{doc}#{sid}", "why": "no silver doc"})
                continue
            if sid and sid not in v.silver[doc]["rows"]:
                F["sources_missing_section"].append({"file": f, "ref": f"{doc}#{sid}", "why": "no such section"})
                continue
            claims[(doc, sid)].append(key)
        # section links
        secs = sections_by_name(g["text"])
        for line in secs.get(norm_heading("Liên kết"), []):
            if not line.strip().startswith("-"):
                continue
            rels = re.findall(r"\*\*([A-Z_]+)\*\*", line)
            for r in rels:
                if r not in RELATIONS:
                    F["bad_relation_name"].append({"file": f, "relation": r, "line": line.strip()})
            for t in LINK_RE.findall(line):
                if not t.startswith("#"):
                    F["lienket_outside_article"].append({"file": f, "link": t, "line": line.strip()})
        # silver gold-cell back-reference: is every claimed section's gold cell pointing here?
    for (doc, sid), arts in claims.items():
        if len(set(arts)) > 1:
            F["section_claimed_twice"].append({"section": f"{doc}#{sid}", "articles": sorted(set(arts))})
    # sections not claimed by any article (non-skipped)
    for doc, s in v.silver.items():
        for sid, row in s["rows"].items():
            if (doc, sid) not in claims and not row["gold"].lower().startswith("skip"):
                F["section_not_in_any_sources"].append({"section": f"{doc}#{sid}", "gold_cell": row["gold"]})


def check_links(v: Vault, F: dict) -> None:
    def scan(path: Path, text: str, own: set[str] | None):
        for ln, line in strip_code(text):
            for t in LINK_RE.findall(line):
                status, detail = v.resolve(t, own)
                if status != "ok":
                    F["broken_links"].append({"file": rel(path), "line": ln, "link": f"[[{t}]]",
                                              "problem": status, "detail": detail})
            for c in CITE_RE.findall(line):
                for doc, sid in parse_refs(c):
                    if doc not in v.silver or (sid and sid not in v.silver[doc]["rows"]):
                        F["broken_citations"].append({"file": rel(path), "line": ln, "cite": f"^[{c}]"})
                        break
    for g in v.gold.values():
        scan(g["path"], g["text"], g["headings"])
    mi = GOLD / "_master-index.md"
    if mi.exists():
        scan(mi, read(mi), headings_of(read(mi)))
    for s in v.serving.values():
        scan(s["path"], s["text"], s["headings"])
    for s in v.silver.values():  # only the gold column of section rows
        for sid, row in s["rows"].items():
            for t in LINK_RE.findall(row["gold"]):
                status, detail = v.resolve(t, None)
                if status != "ok":
                    F["broken_links"].append({"file": rel(s["path"]), "line": row["line"], "link": f"[[{t}]]",
                                              "problem": status, "detail": detail})


def check_indexes(v: Vault, F: dict) -> None:
    master = read(GOLD / "_master-index.md") if (GOLD / "_master-index.md").exists() else ""
    for topic_dir in sorted(d for d in GOLD.iterdir() if d.is_dir()):
        t = topic_dir.name
        if t not in v.topics:
            F["gold_topic_missing_from_topics_md"].append({"topic": t})
        if f"[[{t}/_index" not in master:
            F["index_missing_row"].append({"index": "gold/_master-index.md", "missing": t})
        idx = topic_dir / "_index.md"
        itext = read(idx) if idx.exists() else ""
        if not idx.exists():
            F["index_missing_row"].append({"index": f"gold/{t}/_index.md", "missing": "(file missing)"})
        for p in sorted(topic_dir.glob("*.md")):
            if p.stem != "_index" and not re.search(rf"\[\[(?:{re.escape(t)}/)?{re.escape(p.stem)}(?:[\]|#])", itext):
                F["index_missing_row"].append({"index": f"gold/{t}/_index.md", "missing": p.stem})
    sidx = read(SERVING / "_index.md") if (SERVING / "_index.md").exists() else ""
    for name in v.serving:
        if name != "_index" and f"[[{name}]]" not in sidx and f"[[{name}|" not in sidx:
            F["index_missing_row"].append({"index": "serving/_index.md", "missing": name})


def check_serving(v: Vault, F: dict) -> None:
    for name, s in v.serving.items():
        if name == "_index":
            continue
        f = rel(s["path"])
        bo = s["fm"].get("based_on", "")
        for line in bo.splitlines():
            m = re.match(r"^-?\s*([\w.-]+/[\w.-]+)#(.+?)\s*\((\d{4}-\d{2}-\d{2})\)\s*$", line.strip())
            if not m:
                continue
            key, head, d = m.group(1), m.group(2).strip(), to_date(m.group(3))
            g = v.gold.get(key)
            if not g:
                F["serving_based_on_missing"].append({"file": f, "ref": f"{key}#{head}", "why": "no article"})
                continue
            if norm_heading(head) not in g["headings"]:
                F["serving_based_on_missing"].append({"file": f, "ref": f"{key}#{head}", "why": "no heading"})
            upd = to_date(g["fm"].get("updated", ""))
            if upd and d and upd > d:
                F["stale_serving"].append({"file": f, "article": key, "based_on_date": str(d), "updated": str(upd)})


def changed_gold(v: Vault, since: date | None, since_ts: float | None, F: dict) -> None:
    """Articles touched after the previous run: file mtime newer than that report, or `updated` after its date."""
    for key, g in v.gold.items():
        if g["path"].stem == "_index":
            continue
        upd = to_date(g["fm"].get("updated", ""))
        ts = g["path"].stat().st_mtime
        mtime = datetime.fromtimestamp(ts).date()
        if since is None or (since_ts and ts > since_ts) or (upd and upd > since):
            F["gold_changed_since_last_run"].append({"article": key, "updated": str(upd), "mtime": str(mtime)})


def dup_candidates(v: Vault, F: dict, min_len: int = 60) -> None:
    """Cheap pre-filter for the duplicated-content audit: identical long table rows / code lines
    that appear in two different gold articles. The model decides whether it is real duplication."""
    seen: dict[str, set[str]] = defaultdict(set)
    for key, g in v.gold.items():
        if g["path"].stem == "_index":
            continue
        in_fence = False
        for line in g["text"].splitlines():
            if FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            s = re.sub(r"\s+", " ", line).strip()
            if len(s) < min_len or s.startswith(("- [[", "^[", "#")) or set(s) <= set("|-: "):
                continue
            if in_fence or s.startswith("|"):
                seen[s].add(key)
    pairs: dict[tuple[str, ...], list[str]] = defaultdict(list)
    for s, arts in seen.items():
        if len(arts) > 1:
            pairs[tuple(sorted(arts))].append(s)
    for arts, lines in sorted(pairs.items(), key=lambda kv: -len(kv[1])):
        F["dup_candidates"].append({"articles": list(arts), "shared_lines": len(lines),
                                    "examples": [l[:160] for l in lines[:3]]})


# ---------------------------------------------------------------- tầng 2: luật mới (C6, C7, C8, C15, C18)
DOC_TYPES_FALLBACK = {"drd", "brd", "article", "transcript", "paper", "repo", "book", "news", "note"}
REL_MD_LINK_RE = re.compile(r"(?<!!)\[[^\]\n]*\]\(((?:\.\.?/)[^)\s]*|[^)\s:#]+\.md(?:#[^)\s]*)?)\)")
SENT_END_RE = re.compile(r"[.!?…](?=\s+[A-ZÀ-Ỹ\"'(`*]|\s*$)")


def finding(rule: str, file: str, line: int | None, key: str, message: str, **extra) -> dict:
    """data-model.md Finding: rule, file, line (có thể None), key (không chứa số dòng), message, severity."""
    return {"rule": rule, "file": file, "line": line, "key": key, "message": message, "severity": "fail", **extra}


def allowed_doc_types() -> set[str]:
    cm = ROOT / "CLAUDE.md"
    if cm.exists():
        m = re.search(r"^doc_type:\s*\w+\s*#\s*(.+)$", read(cm), re.M)
        if m:
            return {t.strip() for t in m.group(1).split("|") if t.strip()}
    return DOC_TYPES_FALLBACK


def sentences(text: str) -> int:
    t = re.sub(r"`[^`]*`", "x", text)
    t = re.sub(r"\[\[[^\]]*\]\]", "x", t)
    t = re.sub(r"\d+\.\d+", "0", t)  # 1.4, 3.000
    t = re.sub(r"\.{2,}|…(?=\s+[A-Z])", " ", t)  # "ALTER TABLE ... ADD": dấu lược, không phải hết câu
    t = re.sub(r"(?:\b[A-Z]\.\s?){2,}", "X ", t)  # chuỗi chữ viết tắt: "D. J. Patil"
    t = re.sub(r"\b(e\.g|i\.e|etc|vs|v\.v|Mr|Dr)\.", r"\1", t)
    return max(1, len(SENT_END_RE.findall(t.strip())))


def uncovered_ranges(bronze_text: str, spans: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Dòng có chữ trong thân bronze không thuộc khoảng nào của silver (research R2: dòng trống không tính)."""
    doc = kparse.parse(bronze_text)
    covered = set()
    for a, b in spans:
        covered.update(range(a, b + 1))
    # dòng trống và đường kẻ ngang (---, ***, ___) không mang nội dung
    miss = [n for n in range(doc.body_start, len(doc.lines) + 1)
            if doc.lines[n - 1].strip() and not re.fullmatch(r"\s*([-*_])(\s*\1){2,}\s*", doc.lines[n - 1])
            and n not in covered]
    out: list[tuple[int, int]] = []
    for n in miss:
        if out and n == out[-1][1] + 1:
            out[-1] = (out[-1][0], n)
        else:
            out.append((n, n))
    return out


def check_rules(v: Vault, F: dict) -> None:
    from kblib import silver as ksilver
    types = allowed_doc_types()
    for doc_id, s in v.silver.items():
        f = rel(s["path"])
        idx = ksilver.parse_text(s["text"], s["path"])
        # C7
        topic = unquote(s["fm"].get("topic", ""))
        if topic and topic not in v.topics:
            F["C7"].append(finding("C7", f, None, f"C7|{f}|topic={topic}",
                                   f"topic '{topic}' không có trong silver/_topics.md — thêm vào registry hoặc chọn topic có sẵn"))
        dt = unquote(s["fm"].get("doc_type", ""))
        if dt and dt not in types:
            F["C7"].append(finding("C7", f, None, f"C7|{f}|doc_type={dt}",
                                   f"doc_type '{dt}' không thuộc danh sách CLAUDE.md ({' | '.join(sorted(types))})"))
        # C6
        bp = ROOT / unquote(s["fm"].get("bronze", ""))
        spans = [r.span for r in idx.rows if r.span]
        if bp.is_file() and spans:
            miss = uncovered_ranges(read(bp), spans)
            if miss:
                txt = ", ".join(f"L{a}" if a == b else f"L{a}-{b}" for a, b in miss[:6])
                F["C6"].append(finding("C6", f, None, f"C6|{f}",
                                       f"bronze {txt} không thuộc section nào — chạy kb_compile silver cho {doc_id}",
                                       ranges=len(miss)))
        # C8
        for r in idx.rows:
            d = r.description.strip()
            if not d or d == "TODO":
                continue
            heading = r.section.split("›")[-1].split(">")[-1].strip()
            n = sentences(d)
            if n > 2:
                F["C8"].append(finding("C8", f, None, f"C8|{f}|{r.id}|len", f"{r.id}: mô tả {n} câu, tối đa 2"))
            elif heading and d.rstrip(".").strip().casefold() == heading.casefold():
                F["C8"].append(finding("C8", f, None, f"C8|{f}|{r.id}|heading", f"{r.id}: mô tả chỉ lặp lại heading"))
    for key, g in v.gold.items():
        if g["path"].stem == "_index":
            continue
        f = rel(g["path"])
        # C15: link Markdown tương đối
        for ln, line in strip_code(g["text"]):
            for t in REL_MD_LINK_RE.findall(line):
                F["C15"].append(finding("C15", f, ln, f"C15|{f}|{t}",
                                        f"link tương đối ({t}) không mở được trong vault — đổi thành [[bài#heading]]"))
        # C18
        if not any(re.match(r"^##\s+Liên kết\s*$", l) for _, l in strip_code(g["text"])):
            F["C18"].append(finding("C18", f, None, f"C18|{f}", "thiếu mục ## Liên kết (constitution C18)"))


# check cũ được gắn mã luật để đi qua baseline (các check còn lại chỉ để thông tin)
RULE_OF = {
    "silver_bronze_missing": "C1", "silver_not_compacted": "C9",
    "section_claimed_twice": "C11", "section_not_in_any_sources": "C11", "sources_missing_section": "C11",
    "broken_links": "C15", "broken_citations": "C15", "bad_relation_name": "C15", "lienket_outside_article": "C15",
}
RULE_CHECKS = ("C4", "C6", "C7", "C8", "C15", "C18")


def rule_findings(F: dict) -> list[dict]:
    """Mọi vi phạm có mã luật, dạng Finding (key ổn định, không chứa số dòng)."""
    out = []
    for k in RULE_CHECKS:
        out += F[k]
    for k, rule in RULE_OF.items():
        for item in F[k]:
            detail = "|".join(str(item[x]) for x in sorted(item) if x not in ("line",))
            out.append(finding(rule, item.get("file", item.get("section", "")), item.get("line"),
                               f"{rule}|{k}|{detail}", f"{TITLES[k]}: {item}"))
    return out


def load_baseline(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    return {r: set(v) for r, v in data.get("keys", {}).items()}


def save_baseline(path: Path, keys: dict[str, set], created: str | None) -> None:
    data = {"version": 1, "created": created or str(date.today()), "updated": str(date.today()),
            "keys": {r: sorted(v) for r, v in sorted(keys.items()) if v}}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- report
TITLES = {
    "pending_bronze": "Bronze pending compile (sha1 không có trong silver)",
    "old_versions_outside_superseded": "Bản bronze cũ còn nằm ngoài bronze/_superseded",
    "silver_not_compacted": "Silver chưa compact mục 'Phiên bản bronze cũ'",
    "silver_bronze_missing": "Silver trỏ tới file bronze không tồn tại",
    "silver_empty_gold_cell": "Silver section có ô gold trống",
    "section_claimed_twice": "Section được 2 bài gold nhận (sources)",
    "section_not_in_any_sources": "Section không skip nhưng không bài gold nào nhận",
    "sources_missing_section": "Gold `sources` trỏ tới section không tồn tại",
    "broken_links": "[[link]] gãy (không có trang/heading, hoặc trùng tên)",
    "broken_citations": "^[citation] gãy",
    "bad_relation_name": "Tên relation ngoài vocabulary (## Liên kết)",
    "lienket_outside_article": "## Liên kết trỏ ra ngoài bài",
    "gold_topic_missing_from_topics_md": "Thư mục topic gold thiếu trong silver/_topics.md",
    "index_missing_row": "Index thiếu dòng (safe fix)",
    "stale_serving": "Serving stale (bài gold updated mới hơn based_on)",
    "serving_based_on_missing": "Serving based_on trỏ tới bài/heading không tồn tại",
    "gold_changed_since_last_run": "Bài gold thay đổi kể từ lần chạy trước (phạm vi dò trùng lặp)",
    "dup_candidates": "Ứng viên trùng lặp nội dung giữa 2 bài gold (cần model xác nhận)",
    "C4": "C4 Bronze rỗng",
    "C6": "C6 Khoảng dòng silver không phủ kín bronze",
    "C7": "C7 topic / doc_type ngoài danh sách",
    "C8": "C8 Mô tả section quá dài hoặc lặp heading",
    "C15": "C15 Link Markdown tương đối trong gold",
    "C18": "C18 Bài gold thiếu ## Liên kết",
}


def last_report() -> tuple[date | None, float | None]:
    """(date, mtime) of the previous nightly report; a report written today belongs to this day's run,
    so the one before it is used when it exists."""
    reps = []
    for p in (REPORTS.glob("nightly-*.md") if REPORTS.exists() else []):
        d = to_date(p.stem.replace("nightly-", ""))
        if d:
            reps.append((d, p.stat().st_mtime))
    if not reps:
        return None, None
    earlier = [r for r in reps if r[0] < date.today()]
    return max(earlier or reps)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    ap.add_argument("--since", help="YYYY-MM-DD for the changed-gold list (default: date of the latest nightly report)")
    ap.add_argument("--root", help="vault cần kiểm (mặc định: vault chứa tools/)")
    ap.add_argument("--baseline", help="file baseline; vi phạm có khoá trong đó không làm fail")
    ap.add_argument("--update-baseline", action="store_true", help="ghi baseline mới — chỉ được rút ngắn")
    ap.add_argument("--init-baseline", action="store_true", help="lập baseline lần đầu (từ chối nếu file đã có)")
    ap.add_argument("--changed", nargs="+", metavar="FILE", help="chỉ báo vi phạm luật của các file này")
    args = ap.parse_args(argv)
    if args.root:
        set_root(Path(args.root))
    if (args.update_baseline or args.init_baseline) and not args.baseline:
        print("--update-baseline / --init-baseline cần --baseline <file>", file=sys.stderr)
        return 2
    if args.since:
        since, since_ts = to_date(args.since), None
    else:
        since, since_ts = last_report()

    v = Vault()
    F: dict[str, list] = {k: [] for k in TITLES}
    check_bronze(v, F)
    check_silver(v, F)
    check_gold(v, F)
    check_links(v, F)
    check_indexes(v, F)
    check_serving(v, F)
    changed_gold(v, since, since_ts, F)
    dup_candidates(v, F)
    check_rules(v, F)

    rules = rule_findings(F)
    if args.changed:
        want = {Path(c).resolve() for c in args.changed}
        rules = [r for r in rules if r["file"] and (ROOT / r["file"]).resolve() in want]
    cur: dict[str, set] = defaultdict(set)
    for r in rules:
        cur[r["rule"]].add(r["key"])

    rc = 0
    bpath = Path(args.baseline) if args.baseline else None
    if bpath and not bpath.is_absolute():
        bpath = (Path.cwd() / bpath)
    if args.init_baseline:
        if bpath.exists():
            print(f"từ chối: {bpath} đã tồn tại — dùng --update-baseline", file=sys.stderr)
            return 1
        save_baseline(bpath, cur, None)
        print(f"đã lập baseline {bpath}: " + ", ".join(f"{r}={len(k)}" for r, k in sorted(cur.items())))
        return 0
    base = load_baseline(bpath) if bpath and bpath.exists() else None
    new = [r for r in rules if base is not None and r["key"] not in base.get(r["rule"], set())]
    if args.update_baseline:
        if base is None:
            print(f"không có baseline {bpath} — dùng --init-baseline", file=sys.stderr)
            return 2
        if new:
            print(f"từ chối cập nhật baseline: {len(new)} vi phạm mới (baseline chỉ được rút ngắn)", file=sys.stderr)
            for r in new[:20]:
                print(f"  {r['rule']} {r['file']}: {r['message']}", file=sys.stderr)
            return 1
        created = json.loads(bpath.read_text(encoding="utf-8")).get("created")
        removed = sum(len(base[r] - cur.get(r, set())) for r in base)
        save_baseline(bpath, cur, created)
        print(f"đã cập nhật baseline: bỏ {removed} khoá đã sửa")
        return 0
    if base is not None and new:
        rc = 1

    if args.json:
        print(json.dumps({"since": str(since), "findings": F, "new_violations": new if base is not None else None},
                         ensure_ascii=False, indent=2))
        return rc
    print(f"# kb_audit — {date.today()}  (vault: {ROOT})\n")
    print(f"Silver docs: {len(v.silver)} · gold pages: {len(v.gold)} · serving pages: {len(v.serving)} · "
          f"changed-gold scope since: {since}\n")
    if base is not None:
        print(f"**Tầng 2 (baseline {bpath.name})**: {len(rules)} vi phạm có mã luật, "
              f"**{len(new)} vi phạm mới**, {len(rules) - len(new)} nằm trong baseline.\n")
        for r in new[:100]:
            loc = f"{r['file']}:{r['line']}" if r["line"] else r["file"]
            print(f"- **{r['rule']}** {loc} — {r['message']}")
        print()
    if args.changed:
        return rc
    print("| Check | Findings |\n| --- | --- |")
    for k, t in TITLES.items():
        print(f"| {t} | {len(F[k])} |")
    for k, t in TITLES.items():
        if not F[k]:
            continue
        print(f"\n## {t} ({len(F[k])})\n")
        for item in F[k][:200]:
            print("- " + " · ".join(f"{a}: {b}" for a, b in item.items() if a not in ("key", "severity")))
        if len(F[k]) > 200:
            print(f"- … {len(F[k]) - 200} more (use --json)")
    return rc


if __name__ == "__main__":
    sys.exit(main())
