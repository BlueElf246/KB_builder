"""verify_gold — tầng 3: đối chiếu gold với bronze (CHỈ ĐỌC; chỉ ghi reports/verify-gold-<date>.md).

Chạy từ gốc vault:
  python -I tools/verify_gold.py                       # mọi bài gold có sources → báo cáo
  python -I tools/verify_gold.py --topic data-engineering-fundamentals
  python -I tools/verify_gold.py --article t/slug --json

So "mảnh cứng" không phụ thuộc ngôn ngữ (research R6): khối code, ô đầu dòng bảng, con số, định danh.
- missing (fail, C10 — không có ngoại lệ "cô đọng", FR-021): mảnh có trong section nguồn mà bài không có.
- maybe_invented (fail, C12): con số / định danh trong bài mà không có trong section nguồn nào của bài.
- desc_drift (C8): mô tả silver nêu số / định danh không có trong section, hoặc gần như không trùng từ với section.
- link_ratio (metric, FR-023): heading nội dung có mặt trong ## Liên kết.
Contract: specs/001-kb-compile/contracts/cli.md, contracts/files.md. Mã thoát: 0 mọi bài đạt; 1 có bài không đạt.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from kblib import ROOT, fm as kfm, gold as kgold, silver as ksilver  # noqa: E402
from kblib.parse import FENCE_RE, code_mask  # noqa: E402

EXCLUDED_HEADINGS = {"Liên quan", "Nguồn", "Liên kết"}      # không kiểm "bịa" trong các mục chỉ chứa link
NUM_RE = re.compile(r"(?<![A-Za-z0-9.,])\d[\d.,]*\d%?(?![A-Za-z0-9])|(?<![A-Za-z0-9.,])\d{2,}%?(?![A-Za-z0-9])")
BACKTICK_RE = re.compile(r"`([^`\n]{2,80})`")
SNAKE_RE = re.compile(r"\b[a-z][a-z0-9]*(?:_[a-z0-9]+)+\b")
CAMEL_RE = re.compile(r"\b[A-Z][a-z]+(?:[A-Z][a-z0-9]+)+\b")
TICKET_RE = re.compile(r"\b[A-Z]{2,}[A-Z0-9]*-\d{2,}\b")
WORD_RE = re.compile(r"[^\W\d_]{4,}", re.U)
STOP = {"with", "from", "that", "this", "into", "their", "they", "have", "which", "about", "each", "when",
        "where", "there", "these", "those", "than", "then", "also", "only", "more", "most", "such", "other",
        "between", "after", "before", "over", "under", "your", "will", "would", "should", "could", "được",
        "những", "trong", "theo", "không", "của", "cho", "một", "các", "người", "table", "columns", "code"}


# ---------------------------------------------------------------- mảnh cứng
def norm_number(s: str) -> str:
    s = s.rstrip("%")
    if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", s):
        return s.replace(",", "").replace(".", "")
    s = s.replace(",", ".")
    return re.sub(r"\.0+$", "", s)          # "$27.00" = "$27"


def spoken_numbers(text: str) -> str:
    """Số đọc thành lời trong transcript: '17 and 44 cents' = 17.44, '99 cents' = 0.99,
    '6 million 994 221' = 6994221; lỡ lời '6.7 6.877' = 6.877."""
    # "35 dollars" … (mốc thời gian / heading chen giữa) … "and 42 cents" = 35.42
    t = re.sub(r"\b(\d+) dollars\b(?:(?!\d+ dollars)[\s\S]){0,200}?\band (\d{2}) cents\b", r"\1.\2", text)
    t = re.sub(r"\b(\d+)\.\d\s+(\1\.\d{2,})", r"\2", t)          # lỡ lời "6.7 6.877"
    t = re.sub(r"\b(\d+) and (\d{2}) cents\b", r"\1.\2", t)
    t = re.sub(r"(?<![\d.])(?<!and )\b(\d{1,2}) cents\b", lambda m: "0." + m.group(1).zfill(2), t)  # 9 cents = 0.09
    t = re.sub(r"\b(\d{1,3}) million (\d{3}) (\d{3})\b", r"\1\2\3", t)
    t = re.sub(r"\b(\d+(?:\.\d+)?)\s+(\1\d+)", r"\2", t)
    return t


def numbers(text: str) -> set[str]:
    out = set()
    text = spoken_numbers(text)
    for m in NUM_RE.finditer(text):
        n = norm_number(m.group(0).rstrip(".,"))
        if len(re.sub(r"\D", "", n)) >= 2:
            out.add(n)
    return out


def _real_code_span(s: str) -> bool:
    """Loại span ghép nhầm cặp backtick (là đoạn văn, không phải code) và đường dẫn file đính kèm."""
    s = s.strip()
    if not s or s[0] in ",.;:)|→" or " | " in s:
        return False
    if s.count("(") != s.count(")") or s.count("[") != s.count("]"):   # ngoặc lệch: ghép nhầm cặp
        return False
    if re.search(r"\.(png|jpe?g|gif|svg|pdf|webp)$|^bronze/", s, re.I):
        return False
    words = re.findall(r"[^\W\d_]{2,}", s)
    return not (len(words) >= 5 and not re.search(r"[(){}=<>\[\]_.:/]", s))


def identifiers(text: str) -> set[str]:
    out = {m.strip() for m in BACKTICK_RE.findall(text) if _real_code_span(m)}
    for rx in (SNAKE_RE, CAMEL_RE, TICKET_RE):
        out |= set(rx.findall(text))
    return {i for i in out if len(i) >= 3}


def norm_code(line: str) -> str:
    return re.sub(r"\s+", " ", line).strip()


def code_blocks(lines: list[str]) -> list[list[str]]:
    """Các khối code (nội dung, đã chuẩn hoá khoảng trắng, bỏ dòng trống)."""
    mask = code_mask(lines)
    blocks, i = [], 0
    while i < len(lines):
        if not mask[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(lines) and mask[j + 1]:
            j += 1
        inner = lines[i + 1: j] if j > i and FENCE_RE.match(lines[j]) else lines[i + 1: j + 1]
        blk = [norm_code(l) for l in inner if l.strip()]
        if blk:
            blocks.append(blk)
        i = j + 1
    return blocks


def table_keys(lines: list[str]) -> list[str]:
    """Ô đầu mỗi dòng dữ liệu của bảng (bỏ dòng header và dòng ---)."""
    out, prev_table = [], False
    mask = code_mask(lines)
    for i, l in enumerate(lines):
        s = l.strip()
        is_row = s.startswith("|") and not mask[i]
        if is_row and not re.fullmatch(r"\|?[\s:|-]+\|?", s):
            nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
            header = not prev_table and re.fullmatch(r"\|?[\s:|-]+\|?", nxt or "x") is not None
            if not header:
                cell = plain(ksilver.split_row(s)[0])
                cell = re.sub(r"[`*]", "", cell).strip()
                if len(cell) >= 2:
                    out.append(cell)
        prev_table = is_row
    return out


def table_shapes(lines: list[str]) -> list[tuple[int, list[str]]]:
    """Mỗi bảng: (số cột, ô đầu các dòng dữ liệu)."""
    mask = code_mask(lines)
    out, cur = [], None
    for i, l in enumerate(lines + [""]):
        s = l.strip()
        if i < len(lines) and s.startswith("|") and not mask[i]:
            if cur is None:
                cur = []
            cur.append(s)
        elif cur is not None:
            rows = [r for r in cur if not re.fullmatch(r"\|?[\s:|-]+\|?", r)]
            if len(cur) >= 2 and re.fullmatch(r"\|?[\s:|-]+\|?", cur[1]):
                rows = rows[1:]          # bỏ header
            ncols = len(ksilver.split_row(cur[0]))
            # ô bị cắt ngang do ảnh/link xuống dòng: bỏ "<br>[" … ở cuối
            firsts = [re.sub(r"(?:<br\s*/?>)?\s*[\[\]!]+\s*$", "",
                             re.sub(r"[`*]", "", plain(ksilver.split_row(r)[0]))).strip() for r in rows]
            out.append((ncols, firsts))
            cur = None
    return out


ENDNOTE_RE = re.compile(r"^\s*(?:>\s*\d{1,3}\s+\S|\d{1,3}\s+\S.*\b(?:19|20)\d{2}\b|\[\^[^\]]+\]:)|"
                        r"^\s*\*\*\d{1,4}\*\*\s*$")   # chú thích cuối chương; dòng số trang in đậm "**115**"
# ký hiệu trình bày sách in: số trang, số chú thích, số hình/bảng
PRINT_REF_RE = re.compile(r"(?i)<sup>\s*\d+\s*</sup>|\bon pages?\s+\d+(?:[–-]\d+)?|\bpage\s+\d+|"
                          r"(?<![A-Za-z])(?:figure|table|example|hình|bảng)\s+\d+[-‑–]\d+")   # cả "_Figure 7-10._"
URL_RE = re.compile(r"https?://\S+|oreil\.ly/\S+")
COUNT_RE = re.compile(r"(?i)\b(?:about|around|khoảng|gần|hơn|over|~)?\s*(?<![\d.,])\d+\+?\s+(?:cột|dòng|bảng|mục|mục con|bước|"
                      r"câu|thao tác|action|node|link|luồng|trường|thuật ngữ|section|sections|columns?|rows?|tables?|"
                      r"questions?|items?|steps?|modules?|lessons?|chapters?|fields?|points?|tips?|skills?|ideas?|"
                      r"examples?|links?|pages?|features?|flags?|articles?|verb|samples?|trang|bài|"
                      r"khối|ý|câu hỏi|người)\b")
# tham chiếu chéo: "mục 5.2", "section 3", và số mục nhiều cấp đứng riêng "5.1.4", "(5.3.5)"
SECTION_REF_RE = re.compile(r"(?i)\b(?:mục|phần|section|chapter|chương|registry|§)\s*\d+(?:\.\d+)*"
                            r"(?:\s*(?:,|và|and|–|-)\s*\d+(?:\.\d+)+)*|"
                            r"(?<![\w.])\d+\.\d+\.\d+(?:\.\d+)*(?![\w.])")


TIMESTAMP_RE = re.compile(r"(?<![\w:])\d{1,2}:\d{2}(?::\d{2})?(?![\w:])(?!\s*(?:AM|PM|am|pm|giờ|GMT|UTC))")
HASHTAG_RE = re.compile(r"(?<![\w&])#[A-Za-z][\w]+")


def prose_lines(lines: list[str]) -> list[str]:
    """Dòng dùng để trích số / định danh: bỏ heading (số mục 5.1 là cấu trúc), khối code (so riêng),
    chú thích cuối sách (`> 10 Tác giả, "…", 2021`) — research R6b."""
    mask = code_mask(lines)
    out, in_svg = [], False
    for i, l in enumerate(lines):
        s = l.lstrip()
        if not mask[i] and re.match(r"<svg\b", s, re.I):
            in_svg = True
        if in_svg:                       # SVG nhúng (sơ đồ mermaid/draw.io): toạ độ không phải nội dung
            if re.search(r"</svg>", l, re.I):
                in_svg = False
            continue
        if mask[i] or re.match(r"^\s*#{1,6}\s", l) or ENDNOTE_RE.match(l) or s.startswith("<") \
                or s.startswith("[Source](") \
                or (re.fullmatch(r"[\w\\.-]+", s) and "-" in s):   # dòng nguồn ảnh / alt-text tên file do clipper sinh
            continue
        # chỉ lọc phần chữ thường, không động vào `code` (URL, chuỗi ngày giờ trong code là nội dung)
        parts = l.split("`")
        for k in range(0, len(parts), 2):
            p = SECTION_REF_RE.sub(" ", parts[k])
            p = PRINT_REF_RE.sub(" ", p)     # "on page 143", "<sup>12</sup>", "Figure 8-12"
            p = TIMESTAMP_RE.sub(" ", p)     # mốc thời gian transcript "5:09", "1:02:33"
            parts[k] = HASHTAG_RE.sub(" ", p)  # hashtag mô tả video "#CodingAgents"
        out.append("`".join(parts))
    return out


def plain(text: str) -> str:
    """Bỏ link [[...]], ^[...], ảnh, URL, escape Markdown — giữ phần chữ để so."""
    t = re.sub(r"!\[[^\]\n]*\]\([^)\n]*\)", " ", text)               # ảnh Markdown
    t = re.sub(r"(?<!\\)\[([^\]\n]*)\]\([^)\n]*\)", r"\1", t)         # [chữ](url) -> chữ (trước khi bỏ URL)
    t = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|<>~])", r"\1", t)           # bỏ escape
    t = URL_RE.sub(" ", t)
    t = re.sub(r"\^\[[^\]\n]*\]", " ", t)
    t = re.sub(r"!\[\[[^\]\n]*\]\]", " ", t)
    t = re.sub(r"\[\[([^\]|#\n]*)(?:#[^\]|\n]*)?(?:\|([^\]\n]*))?\]\]", lambda m: m.group(2) or m.group(1), t)
    return t


def fold(s: str) -> str:
    """Chuẩn hoá để so chuỗi: bỏ **, `, <br>, gộp khoảng trắng, casefold."""
    s = re.sub(r"<br\s*/?>", " ", s, flags=re.I)
    s = re.sub(r"[`*\"“”]", "", s)          # ngoặc kép quanh tham số không đổi nghĩa
    return re.sub(r"\s+", " ", s).strip().casefold()


# ---------------------------------------------------------------- vault
class Vault:
    def __init__(self, root: Path):
        self.root = root
        self.silver: dict[str, ksilver.SilverIndex] = {}
        for p in sorted((root / "silver").rglob("*.md")):
            if p.name == "_topics.md" or "_state" in p.parts:
                continue
            si = ksilver.read(p)
            self.silver[si.doc_id] = si
        self._bronze: dict[str, list[str]] = {}

    def bronze_lines(self, doc_id: str) -> list[str] | None:
        if doc_id not in self._bronze:
            si = self.silver.get(doc_id)
            p = self.root / si.meta.get("bronze", "") if si else None
            self._bronze[doc_id] = (p.read_text(encoding="utf-8").replace("\r", "").split("\n")
                                    if p and p.is_file() else None)
        return self._bronze[doc_id]

    def linked_text(self, art) -> list[str]:
        """Nội dung các bài gold mà `art` link tới bằng [[bài]] / [[topic/bài]] (không tính chính nó)."""
        gd = self.root / "gold"
        out = []
        for name in sorted(set(re.findall(r"\[\[([^\]|#\n]+)", art.text))):
            name = name.strip()
            if not name or name.startswith("#"):
                continue
            cands = [gd / f"{name}.md"] if "/" in name else list(gd.glob(f"*/{name}.md"))
            for p in cands:
                if p.is_file() and p.resolve() != art.path.resolve():
                    out.append(p.read_text(encoding="utf-8"))
        return out

    def subtree_lines(self, doc_id: str, sid: str) -> list[str] | None:
        """Dòng của section và mọi mục con (tới section kế tiếp cùng cấp hoặc cao hơn)."""
        lines = self.bronze_lines(doc_id)
        si = self.silver.get(doc_id)
        row = si.row(sid) if si else None
        if lines is None or not row or not row.span:
            return None
        from kblib.parse import parse
        doc = parse("\n".join(lines))
        sec = doc.get(sid)
        if sec is None or sec.start != row.span[0] or sec.level == 0:
            return self.section_lines(doc_id, sid)
        end = sec.end
        for s in doc.sections:
            if s.start > sec.start and s.level > 0:
                if s.level <= sec.level:
                    break
                end = s.end
        return lines[sec.start - 1: end]

    def section_lines(self, doc_id: str, sid: str) -> list[str] | None:
        si, lines = self.silver.get(doc_id), self.bronze_lines(doc_id)
        row = si.row(sid) if si else None
        if not row or not row.span or lines is None:
            return None
        a, b = row.span
        return lines[a - 1: b]


def article_body(art: kgold.GoldArticle) -> tuple[list[str], list[str]]:
    """(mọi dòng sau front matter, dòng dùng để kiểm 'bịa' — bỏ heading, Liên quan, Nguồn)."""
    lines = art.text.split("\n")
    _, fm_len = kfm.split(art.text)
    body = lines[fm_len:]
    check, skip = [], True   # phần tóm tắt trước heading ## đầu tiên là lời dẫn, không kiểm "bịa"
    mask = code_mask(body)
    for i, l in enumerate(body):
        m = None if mask[i] else re.match(r"^(#{1,6})\s+(.*)$", l)
        if m:
            if len(m.group(1)) >= 2:
                skip = m.group(2).split("^[")[0].strip() in EXCLUDED_HEADINGS
            continue
        if not skip:
            check.append(l)
    return body, prose_lines(check)


def verify_article(v: Vault, art: kgold.GoldArticle) -> dict:
    body, check = article_body(art)
    body_text = plain("\n".join(body))
    body_fold = fold(body_text)
    body_sq = re.sub(r"\s+", "", body_fold)          # "MAX (x)" ~ "MAX(x)"; code bị dính chữ khi clip
    art_code = {c for blk in code_blocks(body) for c in blk}
    art_tables = table_shapes(body)
    # khối code giống hệt đã có ở bài được link tới: một nhà + tham chiếu (C13) → tính là đã phủ
    linked = v.linked_text(art)
    art_code_sq = "\n".join(re.sub(r"\s+", "", "".join(blk)) for blk in code_blocks(body))
    for t in linked:
        art_code |= {c for blk in code_blocks(t.split("\n")) for c in blk}
        art_code_sq += "\n" + "\n".join(re.sub(r"\s+", "", "".join(blk)) for blk in code_blocks(t.split("\n")))
    art_nums = numbers(body_text)
    missing, src_text, unresolved = [], [], []
    for doc, sid in art.sources:
        if not sid:
            continue
        sec = v.section_lines(doc, sid)
        if sec is None:
            unresolved.append(f"{doc}#{sid}")
            continue
        ref = f"{doc}#{sid}"
        src_text.append("\n".join(sec))
        for blk in code_blocks(sec):
            hit = sum(1 for c in blk if c in art_code)
            squashed = re.sub(r"\s+", "", "".join(blk))   # cùng nội dung, khác cách xuống dòng (JSON gọn)
            if hit / len(blk) < 0.8 and squashed not in art_code_sq:
                missing.append({"sid": ref, "kind": "code", "value": " / ".join(blk[:3])[:160]})
        for ncols, firsts in table_shapes(sec):
            lost = [c for c in firsts if len(c) >= 2 and fold(c) not in body_fold]
            # bảng đã dịch (nhãn hàng tiếng Việt): coi là phủ khi bài có bảng cùng số cột, đủ số hàng
            if lost and any(nc == ncols and len(fs) >= len(firsts) for nc, fs in art_tables):
                lost = []
            missing += [{"sid": ref, "kind": "table_row", "value": c[:120]} for c in lost]
        sec_plain = plain("\n".join(prose_lines(sec)))   # thiếu: chỉ xét nội dung chính (R6b)
        # số trong nhãn link (tên bài khác: "Top 10 …", "30+ Experts") không phải nội dung của section
        sec_nolabel = plain(re.sub(r"(?<!!)\[([^\]\n]*)\]\([^)\n]*\)", " ", "\n".join(prose_lines(sec))))
        is_transcript = any(TIMESTAMP_RE.search(l) for l in sec)
        parts = {p for x in art_nums for p in x.split(".")} if is_transcript else set()
        for n in sorted(numbers(sec_nolabel) - art_nums):
            # transcript: số tiền đọc tách qua 2 section ("35 dollars" | "and 42 cents") → phần của 35.42
            if n in parts:
                continue
            missing.append({"sid": ref, "kind": "number", "value": n})
        for ident in sorted(identifiers(sec_plain)):
            f = fold(ident)
            if f not in body_fold and not (f.endswith("s") and f[:-1] in body_fold) \
                    and re.sub(r"\s+", "", f) not in body_sq:   # DataFrames ~ DataFrame; bỏ khoảng trắng
                missing.append({"sid": ref, "kind": "identifier", "value": ident})
    # "Có nguồn" cho phép kiểm 'bịa' (R6c): section nguồn + front matter / tên file của tài liệu nguồn
    # + bài gold mà bài này link tới (tham chiếu chéo hợp lệ: "Other articles may refer to the section").
    pool = list(src_text)
    for doc in {d for d, _ in art.sources}:
        si = v.silver.get(doc)
        if si:
            pool.append(" ".join(f"{k} {val}" for k, val in si.meta.items()))
            bl = v.bronze_lines(doc) or []
            _, fm_len = kfm.split("\n".join(bl))
            pool.append("\n".join(bl[:fm_len]))
            # chú thích cuối chương nằm ở section khác nhưng thuộc về đoạn văn của section này
            pool.append("\n".join(l for l in bl if re.match(r"^\s*>\s*\d{1,3}\s+\S", l)))
            for e in si.superseded:      # phiên bản bronze cũ cũng là nguồn (bài có thể nói "bản 1.1 đã thay thế")
                old = v.root / e.get("bronze", "")
                if old.is_file():
                    pool.append(old.read_text(encoding="utf-8"))
    pool += linked
    src_all = plain("\n".join(pool))
    raw_nums = set(re.findall(r"\d{4,}", "\n".join(pool)))   # số trong URL (pageId…) mà plain() đã bỏ
    src_fold, src_nums = fold(src_all), numbers(src_all) | raw_nums
    src_sq = re.sub(r"\s+", "", src_fold)
    invented = []
    if src_text:
        chk = COUNT_RE.sub(" ", plain("\n".join(check)))   # "20 bước", "61 thao tác": số tự đếm
        for n in sorted(numbers(chk) - src_nums, key=lambda x: (len(x), x)):
            invented.append({"kind": "number", "value": n,
                             "line": next((i + 1 for i, l in enumerate(art.text.split("\n")) if n in l
                                           or n in norm_number(l)), None)})
        for ident in sorted(identifiers(chk)):
            spoken = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", ident).lower()   # transcript: "set timeout" = setTimeout
            if fold(ident) not in src_fold and spoken not in src_fold \
                    and re.sub(r"\s+", "", fold(ident)) not in src_sq:
                invented.append({"kind": "identifier", "value": ident, "line": None})
    heads = kgold.content_headings(art)
    linked = {x["from"] for x in art.lienket} | {x["to"] for x in art.lienket}
    orphans = [h.title for h in heads if h.title not in linked]
    return {
        "article": art.key,
        "status": "fail" if (missing or invented) else "pass",
        "missing": missing,
        "maybe_invented": invented,
        "unresolved_sources": unresolved,
        "link_ratio": {"linked": len(heads) - len(orphans), "content": len(heads), "orphans": orphans,
                       "severity": "metric"},
    }


def desc_drift(v: Vault, doc_ids: set[str]) -> list[dict]:
    out = []
    for doc in sorted(doc_ids):
        si = v.silver.get(doc)
        if not si:
            continue
        for r in si.rows:
            d = r.description.strip()
            if not d or d == "TODO" or d.startswith("⚠"):
                continue
            sec = v.subtree_lines(doc, r.id)   # heading không nội dung riêng: mô tả theo mục con (CLAUDE.md)
            if sec is None:
                continue
            st = plain("\n".join(sec))
            sf = fold(st)
            dn = COUNT_RE.sub(" ", d)            # "24 cột", "about 15 questions": số người mô tả tự đếm
            bad = sorted(numbers(dn) - numbers(st)) + sorted(i for i in identifiers(d) if fold(i) not in sf)
            words = {w.casefold() for w in WORD_RE.findall(d)} - STOP
            overlap = sum(1 for w in words if w in sf) / len(words) if words else 1.0
            if bad or (len(words) >= 4 and overlap < 0.2):
                out.append({"sid": f"{doc}#{r.id}", "value": ", ".join(bad[:5]) or f"trùng từ {overlap:.0%}",
                            "description": d[:160]})
    return out


# ---------------------------------------------------------------- report
def render(results: list[dict], drift: list[dict], today: str) -> str:
    fail = [r for r in results if r["status"] == "fail"]
    L = ["---", "run: verify-gold", f"date: {today}", f"articles: {len(results)}", f"fail: {len(fail)}",
         f"desc_drift: {len(drift)}", "---", "", f"# Verify gold — {today}", "",
         "Chỉ đọc. Thiếu và có thể bịa là **không đạt** (constitution C10, C12; không có ngoại lệ cô đọng). "
         "Heading có liên kết là số đo (C18).", "",
         "| Bài | Thiếu | Có thể bịa | Heading có liên kết | Kết quả |", "| --- | --- | --- | --- | --- |"]
    for r in sorted(results, key=lambda r: (r["status"] != "fail", -len(r["missing"]), r["article"])):
        lr = r["link_ratio"]
        L.append(f"| {r['article']} | {len(r['missing'])} | {len(r['maybe_invented'])} | "
                 f"{lr['linked']}/{lr['content']} | {'KHÔNG ĐẠT' if r['status'] == 'fail' else 'đạt'} |")
    for r in fail:
        L += ["", f"## {r['article']} — KHÔNG ĐẠT", ""]
        if r["missing"]:
            L += ["| Section | Loại | Giá trị thiếu trong bài |", "| --- | --- | --- |"]
            L += [f"| {m['sid']} | {m['kind']} | {ksilver.esc(m['value'])} |" for m in r["missing"][:300]]
            if len(r["missing"]) > 300:
                L.append(f"| … | | {len(r['missing']) - 300} dòng nữa (dùng --json) |")
        if r["maybe_invented"]:
            L += ["", "| Dòng | Loại | Có trong bài nhưng không có trong nguồn |", "| --- | --- | --- |"]
            L += [f"| {m['line'] or ''} | {m['kind']} | {ksilver.esc(m['value'])} |" for m in r["maybe_invented"][:100]]
        if r["link_ratio"]["orphans"]:
            L += ["", "Heading chưa có liên kết: " + "; ".join(r["link_ratio"]["orphans"][:30])]
    if drift:
        L += ["", "## Mô tả silver lệch section (C8)", "", "| Section | Lệch | Mô tả |", "| --- | --- | --- |"]
        L += [f"| {d['sid']} | {ksilver.esc(d['value'])} | {ksilver.esc(d['description'])} |" for d in drift]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--article", help="topic/slug")
    ap.add_argument("--topic")
    ap.add_argument("--json", action="store_true", help="in JSON, không ghi báo cáo")
    ap.add_argument("--today", default=date.today().isoformat(), help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    v = Vault(root)
    results, docs = [], set()
    for p in sorted((root / "gold").rglob("*.md")):
        if p.parent == root / "gold" or p.stem == "_index":
            continue
        art = kgold.read(p)
        if args.article and art.key != args.article:
            continue
        if args.topic and p.parent.name != args.topic:
            continue
        if not any(sid for _, sid in art.sources):
            continue
        results.append(verify_article(v, art))
        docs |= {d for d, _ in art.sources}
    drift = desc_drift(v, docs)
    rc = 1 if any(r["status"] == "fail" for r in results) else 0
    if args.json:
        print(json.dumps({"date": args.today, "articles": results, "desc_drift": drift}, ensure_ascii=False, indent=1))
        return rc
    out = root / "reports" / f"verify-gold-{args.today}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(render(results, drift, args.today), encoding="utf-8", newline="\n")
    fail = sum(r["status"] == "fail" for r in results)
    print(f"{len(results)} bài, {fail} không đạt, {len(drift)} mô tả lệch → {out}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
