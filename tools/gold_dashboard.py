#!/usr/bin/env python3
"""Build gold-reading-log.md: an Obsidian checklist of every gold article, grouped by compile date.

Open the note in Obsidian, click a title to read the article, tick its box when done.
Regenerating keeps your ticks: the script reads the existing note first.

Per article:
  - compile date: `updated:` in the article front matter.
  - ingest date: earliest `indexed:` among the silver files of the doc_ids in `sources:`.
  - read date: the date the script first saw the box ticked (written as "đọc YYYY-MM-DD").
If an article is recompiled after its read date, its box is unticked again and marked 🔄 so you re-read it;
ticking a 🔄 line records a new read date.

Writes only the output note (default: <vault>/gold-reading-log.md).

Usage:
    python -I tools/gold_dashboard.py
    python -I tools/gold_dashboard.py --out other.md
"""
from __future__ import annotations

import argparse
import re
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GOLD, SILVER = ROOT / "gold", ROOT / "silver"

FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
LINE_RE = re.compile(r"^- \[(?P<x>[ xX])\] \[\[gold/(?P<id>[^|\]]+)")
READ_RE = re.compile(r"đọc (\d{4}-\d{2}-\d{2})")


def front_matter(text: str) -> tuple[dict, str]:
    m = FM_RE.match(text)
    if not m:
        return {}, text
    fm: dict = {}
    key = None
    for line in m.group(1).splitlines():
        if re.match(r"^\s+-\s+", line) and key:  # block list item
            if isinstance(fm.get(key), list):
                fm[key].append(line.split("-", 1)[1].strip().strip("\"'"))
            continue
        kv = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not kv:
            continue
        key, val = kv.group(1), kv.group(2).strip()
        if val.startswith("[") and val.endswith("]"):
            fm[key] = [v.strip().strip("\"'") for v in val[1:-1].split(",") if v.strip()]
        elif val == "":
            fm[key] = []
        else:
            fm[key] = val.strip("\"'")
    return fm, text[m.end():]


def silver_indexed() -> dict[str, str]:
    out = {}
    for f in SILVER.glob("*/*.md"):
        fm, _ = front_matter(f.read_text(encoding="utf-8", errors="replace"))
        out[str(fm.get("doc_id") or f.stem)] = str(fm.get("indexed") or "")
    return out


def collect() -> list[dict]:
    sil = silver_indexed()
    arts = []
    for f in sorted(GOLD.glob("*/*.md")):
        if f.name.startswith("_"):
            continue
        fm, body = front_matter(f.read_text(encoding="utf-8", errors="replace"))
        title = next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")), f.stem)
        srcs = fm.get("sources", [])
        srcs = [srcs] if isinstance(srcs, str) else srcs
        doc_ids = {s.split("#")[0].strip() for s in srcs if s.strip()}
        idx = [sil[d] for d in doc_ids if sil.get(d)]
        arts.append({
            "id": f"{f.parent.name}/{f.stem}",
            "topic": fm.get("topic") or f.parent.name,
            "title": title.replace("|", "-").replace("]]", "] ]"),
            "updated": fm.get("updated") or datetime.fromtimestamp(f.stat().st_mtime).strftime("%Y-%m-%d"),
            "ingested": min(idx) if idx else "",
            "minutes": max(1, round(len(re.findall(r"\w+", body)) / 200)),
        })
    return arts


def previous_state(out: Path) -> dict[str, dict]:
    """id -> {checked, read_date, stale_marker} from the existing note."""
    state = {}
    if not out.exists():
        return state
    for line in out.read_text(encoding="utf-8", errors="replace").splitlines():
        m = LINE_RE.match(line)
        if not m:
            continue
        r = READ_RE.search(line)
        s = state.setdefault(m.group("id"), {"checked": False, "read": "", "stale": False})
        s["checked"] |= m.group("x").lower() == "x"
        s["read"] = s["read"] or (r.group(1) if r else "")
        s["stale"] |= "🔄" in line
    return state


def build(out: Path) -> None:
    arts = collect()
    prev = previous_state(out)
    today = date.today().isoformat()

    for a in arts:
        p = prev.get(a["id"], {})
        read = p.get("read", "")
        if p.get("checked") and (not read or p.get("stale")):
            read = today  # newly ticked (or re-read after an update)
        a["read"] = read
        a["checked"] = bool(p.get("checked")) and not (read and a["updated"] > read)
        a["stale"] = bool(read) and a["updated"] > read

    total, done = len(arts), sum(a["checked"] for a in arts)
    stale = sum(a["stale"] for a in arts)
    pct = round(done * 100 / total) if total else 0

    lines = [
        "---",
        f"generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "tags: [reading-log]",
        "---",
        "",
        "# Gold reading log",
        "",
        f"Đã đọc **{done}/{total}** bài gold ({pct}%) · còn {total - done} bài"
        + (f" · {stale} bài 🔄 cập nhật sau khi đọc" if stale else "") + ".",
        "",
        "> [!info] Cách dùng",
        "> Bấm tiêu đề để đọc, tick ô khi đọc xong. Ghi chú này được tạo lại mỗi tối (job nightly) hoặc khi chạy",
        "> `python -I tools/gold_dashboard.py`; dấu tick được giữ và ghi ngày đọc. Bài được compile lại sau ngày",
        "> bạn đọc sẽ bỏ tick và gắn 🔄 để đọc lại. Số liệu phía trên chỉ cập nhật khi ghi chú được tạo lại.",
        "",
    ]
    groups: dict[str, list[dict]] = {}
    for a in arts:
        groups.setdefault(a["updated"], []).append(a)
    for d in sorted(groups, reverse=True):
        arr = sorted(groups[d], key=lambda a: (a["topic"], a["title"]))
        lines.append(f"## {d} · {sum(a['checked'] for a in arr)}/{len(arr)} đã đọc")
        lines.append("")
        for a in arr:
            meta = [f"`{a['topic']}`", f"~{a['minutes']} phút"]
            if a["ingested"] and a["ingested"] != a["updated"]:
                meta.append(f"ingest {a['ingested']}")
            if a["stale"]:
                meta.append(f"🔄 cập nhật sau lần đọc {a['read']}")
            elif a["read"]:
                meta.append(f"đọc {a['read']}")
            box = "x" if a["checked"] else " "
            lines.append(f"- [{box}] [[gold/{a['id']}|{a['title']}]] · " + " · ".join(meta))
        lines.append("")

    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out.name}: {total} articles, {done} read, {stale} updated since read")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "gold-reading-log.md"))
    build(Path(ap.parse_args().out))
