"""Compile bronze/databricks-docs-de-associate/*.md (174 trang docs.databricks.com) -> silver + gold.

Chạy:  python -I tools/compile_dbx_docs.py [--date YYYY-MM-DD]

Quy ước (research_space/CLAUDE.md):
- section id giống implement_idea/drd_kg_spike/doctree.py: s0 = phần trước heading đầu tiên, s1.. = heading
  theo thứ tự (bỏ heading nằm trong khối code).
- silver/databricks-docs/<doc_id>.md: index, mô tả mỗi section trích từ chính nội dung section đó
  (câu đầu, cột bảng, số khối code) — không thêm fact.
- gold/databricks-docs/<article>.md: một bài một trang, phủ đủ mọi section: nội dung gốc giữ nguyên
  (tiếng Anh), bảng là bảng, code là code; heading kèm ^[doc_id#sN].
- doc_id = "dbxdoc-" + slug tên file bronze; bài gold = "dbx-" + slug (tránh trùng tên với file bronze
  cùng tên trong Obsidian).
- Phân nhóm theo đề DE Associate lấy từ gold/de-learning-resources/databricks-de-associate-doc-links.md.
- "Liên quan" của bài chỉ gồm trang mà trang gốc có link tới (không đoán).
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
import unicodedata
from collections import Counter, OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kblib.parse import parse as kparse  # noqa: E402

VAULT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRONZE_DIR = os.path.join(VAULT, "bronze", "databricks-docs-de-associate")
TOPIC = "databricks-docs"
LINKS_ARTICLE = os.path.join(VAULT, "gold", "de-learning-resources", "databricks-de-associate-doc-links.md")

FENCE = re.compile(r"^[ \t>]*```")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def norm_url(u: str) -> str:
    return u.split("#")[0].rstrip("/").lower()


def sha12(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha1(f.read().replace(b"\r", b"")).hexdigest()[:12]


def plain(s: str) -> str:
    """markdown inline -> plain text (for headings / descriptions)."""
    s = re.sub(r"!\[\[[^\]]*\]\]", "", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|<>~])", r"\1", s)
    s = s.replace("**", "").replace("__", "").replace("`", "")
    return re.sub(r"\s+", " ", s).strip()


def clean_heading(s: str) -> str:
    """heading text safe for [[article#heading]] links."""
    s = plain(s).replace("​", "")
    s = re.sub(r"[#|^\[\]]", "", s)
    return re.sub(r"\s+", " ", s).strip(" :")


def cell(s: str) -> str:
    return s.replace("|", "/").replace("\n", " ").strip()


# ---------------------------------------------------------------- parse
def parse(path: str):
    """Tách section bằng kblib.parse — bộ tách DUY NHẤT của vault (constitution C5).

    Giữ đúng dạng dữ liệu cũ: s["lines"] = thân section (không gồm dòng heading, bỏ dòng trống đầu/cuối);
    `end` của section cuối = dòng cuối của file như bản cũ, để silver sinh ra không đổi số dòng.
    """
    raw = open(path, encoding="utf-8").read().replace("\r", "")
    doc = kparse(raw)
    total = len(raw.split("\n"))
    secs = []
    for i, s in enumerate(doc.sections):
        body_from = s.start if s.level > 0 else s.start - 1
        end = s.end if i + 1 < len(doc.sections) else total
        lines = doc.lines[body_from:end]
        while lines and not lines[-1].strip():
            lines.pop()
        while lines and not lines[0].strip():
            lines.pop(0)
        secs.append({"sid": s.id, "level": s.level, "title": s.title, "start": s.start, "end": end,
                     "lines": lines, "child_ids": list(s.children)})
    return dict(doc.meta), secs


def kinds(lines):
    out, langs, in_code = [], [], False
    has = Counter()
    for l in lines:
        fm = re.match(r"^[ \t>]*```(\S*)", l)
        if fm:
            if not in_code:
                langs.append(fm.group(1) or "text")
            in_code = not in_code
            continue
        if in_code or not l.strip():
            continue
        if l.lstrip().startswith("|"):
            has["table"] += 1
        elif re.match(r"^[ \t>]*> \[!", l) or re.match(r"^\s*> \[!", l):
            has["callout"] += 1
        elif "![[" in l:
            has["image"] += 1
        elif re.match(r"^\s*(?:[-*+]|\d+\.)\s", l):
            has["list"] += 1
        else:
            has["prose"] += 1
    for k in ("prose", "list", "table", "callout", "image"):
        if has[k]:
            out.append(k)
    for lang, n in Counter(langs).items():
        out.append(f"code:{lang}" + (f"×{n}" if n > 1 else ""))
    return out, langs


def describe(sec, children):
    """1-2 sentences built only from the section's own text."""
    lines, prose, table_head, in_code = sec["lines"], [], None, False
    for l in lines:
        if FENCE.match(l):
            in_code = not in_code
            continue
        if in_code or not l.strip():
            continue
        t = l.strip()
        if t.startswith("|"):
            if table_head is None:
                table_head = [plain(c) for c in t.strip("|").split("|")]
            continue
        if "![[" in t or re.match(r"^\[Source\]", t) or re.match(r"^>?\s*\[!", t.lstrip("> ")):
            continue
        is_item = bool(re.match(r"^[>\s]*(?:[-*+]|\d+\.)\s", t))
        p = plain(re.sub(r"^[>\s]*(?:[-*+]|\d+\.)?\s*", "", t))
        if p:
            prose.append(p + (";" if is_item and not re.search(r"[.!?:;]$", p) else ""))
    text = " ".join(prose).rstrip(";")
    first = ""
    if text:
        mm = re.match(r"(.{20,}?[.!?])(\s|$)", text)
        first = (mm.group(1) if mm else text)
        if len(first) > 220:
            first = first[:217].rsplit(" ", 1)[0] + "…"
    # bảng + code gộp thành MỘT câu, để mô tả tối đa 2 câu (constitution C8)
    extra = []
    if table_head:
        extra.append("table columns " + ", ".join(h for h in table_head if h))
    _, langs = kinds(lines)
    if langs:
        c = Counter(langs)
        extra.append("code " + ", ".join(f"{k}×{v}" if v > 1 else k for k, v in c.items()))
    tail = ("Contains " + "; ".join(extra) + ".") if extra else ""
    if not first and not tail:
        if children:
            names = ", ".join(children[:6]) + (", …" if len(children) > 6 else "")
            return cell(f"Heading only; sub-sections: {names}.")
        return cell("Heading only.")
    return cell(" ".join(x for x in (first, tail) if x))


# ---------------------------------------------------------------- exam mapping
def exam_map():
    """url -> (exam section, objective) from the curated links article (first occurrence = home)."""
    out, sec, obj = {}, None, None
    for line in open(LINKS_ARTICLE, encoding="utf-8"):
        h = re.match(r"^## (.+?)\s+\^\[", line)
        if h:
            sec = h.group(1).strip()
            continue
        b = re.match(r"^\*\*(.+?)\*\*\s+\^\[", line)
        if b:
            obj = b.group(1).strip()
            continue
        u = re.match(r"^- \[.*\]\((https://docs\.databricks\.com/[^)]+)\)", line)
        if u and sec and obj and sec not in ("Cách chọn tài liệu",):
            out.setdefault(norm_url(u.group(1)), (sec, obj))
    return out


SECTION_ORDER = ["Databricks Intelligence Platform", "Data Ingestion and Loading", "Data Transformation and Modeling",
                 "Working with Lakeflow Jobs", "Implementing CI/CD", "Troubleshooting, Monitoring, and Optimization",
                 "Governance and Security"]
WEIGHT = {"Databricks Intelligence Platform": "6%", "Data Ingestion and Loading": "21%", "Data Transformation and Modeling": "22%",
          "Working with Lakeflow Jobs": "16%", "Implementing CI/CD": "10%", "Troubleshooting, Monitoring, and Optimization": "10%",
          "Governance and Security": "15%"}


# ---------------------------------------------------------------- build
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default="2026-11-30")
    ap.add_argument("--out", default=VAULT, help="thư mục gốc để ghi silver/ và gold/ (mặc định: vault)")
    a = ap.parse_args()
    date = a.date
    emap = exam_map()
    silver_dir = os.path.join(a.out, "silver", TOPIC)
    gold_dir = os.path.join(a.out, "gold", TOPIC)
    os.makedirs(silver_dir, exist_ok=True)
    os.makedirs(gold_dir, exist_ok=True)

    docs = []
    for fn in sorted(os.listdir(BRONZE_DIR)):
        if not fn.endswith(".md"):
            continue
        path = os.path.join(BRONZE_DIR, fn)
        meta, secs = parse(path)
        stem = fn[:-3]
        d = dict(fn=fn, path=path, meta=meta, secs=secs, doc_id="dbxdoc-" + slug(stem), art="dbx-" + slug(stem),
                 url=meta.get("source", ""), title=meta.get("title", stem))
        d["exam"] = emap.get(norm_url(d["url"]))
        docs.append(d)
    by_url = {norm_url(d["url"]): d for d in docs}

    for d in docs:
        secs, doc_id, art = d["secs"], d["doc_id"], d["art"]
        # gold headings (clean, unique inside the article)
        seen = Counter()
        for s in secs:
            base = "Giới thiệu" if s["sid"] == "s0" else (clean_heading(s["title"]) or f"Mục {s['sid']}")
            seen[base] += 1
            s["gold_h"] = base if seen[base] == 1 else f"{base} ({seen[base]})"
        # children titles for heading-only descriptions
        for i, s in enumerate(secs):
            ch = []
            for t in secs[i + 1:]:
                if t["level"] <= s["level"] and s["sid"] != "s0":
                    break
                if t["level"] == s["level"] + 1:
                    ch.append(clean_heading(t["title"]))
            s["children"] = ch
        code_n = sum(len(kinds(s["lines"])[1]) for s in secs)
        sec_ids = f"{secs[0]['sid']}-{secs[-1]['sid']}" if len(secs) > 1 else secs[0]["sid"]
        exam = d["exam"]
        exam_txt = f" Thuộc phần *{exam[0]}* ({WEIGHT.get(exam[0], '')}), mục tiêu \"{exam[1]}\" của đề Data Engineer Associate." if exam else ""
        desc = d["meta"].get("description", "").strip()

        # ---------- silver ----------
        rel_bronze = f"bronze/databricks-docs-de-associate/{d['fn']}"
        S = ["---", f"doc_id: {doc_id}", f"title: \"{d['title']}\"", f"bronze: \"{rel_bronze}\"",
             f"bronze_sha1: {sha12(d['path'])}", f"source_url: {d['url']}", "doc_type: article", f"topic: {TOPIC}",
             "topics_secondary: [de-learning-resources]", "language: en", f"indexed: {date}", "---", "",
             f"# {d['title']}", "",
             (f"Trang tài liệu chính thức Databricks (AWS). {desc}" if desc else "Trang tài liệu chính thức Databricks (AWS).") + exam_txt,
             "", "## Sections", "", "| id | section | lines | content | description | gold |", "| --- | --- | --- | --- | --- | --- |"]
        for s in secs:
            k, _ = kinds(s["lines"])
            title = "(phần mở đầu)" if s["sid"] == "s0" else ("› " * max(0, s["level"] - 2)) + cell(clean_heading(s["title"]) or s["title"])
            S.append(f"| {s['sid']} | {title} | L{s['start']}-{s['end']} | {', '.join(k) or '—'} | {describe(s, s['children'])} | [[{art}#{s['gold_h']}]] |")
        open(os.path.join(silver_dir, doc_id + ".md"), "w", encoding="utf-8", newline="\n").write("\n".join(S) + "\n")

        # ---------- gold ----------
        G = ["---", f"topic: {TOPIC}", f"sources: [{doc_id}#{sec_ids}]", f"updated: {date}", "---", "", f"# {d['title']}", "",
             (f"Trang tài liệu chính thức Databricks (AWS): {desc}" if desc else "Trang tài liệu chính thức Databricks (AWS).")
             + f" Bài giữ nguyên nội dung gốc (tiếng Anh) của {len(secs)} mục, gồm {code_n} khối code." + exam_txt, ""]
        for s in secs:
            lvl = 2 if s["sid"] == "s0" else min(6, max(2, s["level"]))
            G.append(f"{'#' * lvl} {s['gold_h']}   ^[{doc_id}#{s['sid']}]")
            G.append("")
            if s["lines"]:
                G.extend(s["lines"])
                G.append("")
        # Liên kết (C18, FR-024): chỉ quan hệ cấu trúc có thật trong trang — heading cha → con trực tiếp
        by_sid = {s["sid"]: s for s in secs}
        G += ["## Liên kết"]
        n_lk = 0
        for s in secs:
            for cid in s.get("child_ids", []):
                ch = by_sid.get(cid)
                if ch:
                    G.append(f"- [[#{s['gold_h']}]] **DETAILS** → [[#{ch['gold_h']}]] — mục con *{ch['gold_h']}*")
                    n_lk += 1
        if not n_lk:
            G.append("- Trang không có mục con nên không có quan hệ cha–con giữa các mục.")
        G.append("")
        # Liên quan: only pages this page links to
        body = "\n".join(l for s in secs for l in s["lines"])
        linked = []
        for u in re.findall(r"\]\((https://docs\.databricks\.com/[^)\s]+)\)", body):
            t = by_url.get(norm_url(u))
            if t and t is not d and t not in linked:
                linked.append(t)
        G += ["## Liên quan"]
        for t in linked[:20]:
            G.append(f"- [[{t['art']}]] — trang gốc có link tới trang *{t['title']}*")
        G.append("- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này")
        G += ["", "## Nguồn", f"- [[{doc_id}]] (silver) — {d['url']}", ""]
        open(os.path.join(gold_dir, art + ".md"), "w", encoding="utf-8", newline="\n").write("\n".join(G))

    # ---------- topic index ----------
    grouped = OrderedDict((s, OrderedDict()) for s in SECTION_ORDER)
    loose = []
    for d in docs:
        if d["exam"] and d["exam"][0] in grouped:
            grouped[d["exam"][0]].setdefault(d["exam"][1], []).append(d)
        else:
            loose.append(d)
    I = [f"# {TOPIC}", "",
         f"Tài liệu chính thức Databricks (docs.databricks.com, bản AWS, tiếng Anh) — {len(docs)} trang chọn lọc để ôn đề "
         "Databricks Certified Data Engineer Associate, mỗi trang một bài giữ nguyên nội dung gốc, xếp theo 7 phần và mục tiêu của đề cương.", ""]
    for sec, objs in grouped.items():
        if not objs:
            continue
        I += [f"## {sec} ({WEIGHT[sec]})", ""]
        for obj, ds in objs.items():
            I.append(f"**{obj}**")
            for d in ds:
                desc = d["meta"].get("description", "").strip()
                I.append(f"- [[{d['art']}]] — {d['title']}" + (f": {desc}" if desc else ""))
            I.append("")
    if loose:
        I += ["## Khác", ""] + [f"- [[{d['art']}]] — {d['title']}" for d in loose] + [""]
    I += ["## Liên quan",
          "- [[de-learning-resources/_index|de-learning-resources]] — exam guide và danh sách link chọn lọc mà bộ tài liệu này bám theo", ""]
    open(os.path.join(gold_dir, "_index.md"), "w", encoding="utf-8", newline="\n").write("\n".join(I))
    print(f"compiled {len(docs)} docs, {sum(len(d['secs']) for d in docs)} sections; unmapped to exam: {len(loose)}")


if __name__ == "__main__":
    main()
