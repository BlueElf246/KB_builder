"""kb_mcp — MCP server (stdio) bọc các lệnh tất định của vault: kb_compile, kb_audit, verify_gold.

Mục đích: agent gọi tool và nhận stdout / stderr / exit code đầy đủ, không phụ thuộc terminal.
Chỉ chạy các lệnh cố định dưới đây, cwd = gốc vault, không qua shell. Tool có `apply` mặc định
chỉ in kế hoạch (giống CLI); `apply=True` mới ghi file.

Chạy (WSL):
  uv run --with "mcp~=1.0" python3 -I /mnt/c/Users/DatLM11/Documents/research_space/tools/kb_mcp.py
(mcp 2.x đổi FastMCP thành MCPServer; giữ "mcp~=1.0" cho tới khi chuyển code. Không dùng "mcp<2" trong
mcp.json: wsl.exe --shell-type login đưa args qua bash và "<2" bị hiểu là chuyển hướng stdin.)
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

from mcp.server.fastmcp import FastMCP

VAULT = Path(__file__).resolve().parent.parent
TOOLS = VAULT / "tools"
BRONZE = VAULT / "bronze"
CLIPPER = TOOLS / "clipper"
URL_ARG_RE = re.compile(r"^https?://[^\s]+$")
TAG_RE = re.compile(r"^[\w][\w.-]*$", re.U)
TIMEOUT = 900          # giây; verify_gold trên cả vault có thể chạy lâu
MAX_OUT = 60_000       # ký tự mỗi luồng trả về

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
ARTICLE_RE = re.compile(r"^[A-Za-z0-9][\w.-]*/[A-Za-z0-9][\w.-]*$")

mcp = FastMCP("kb-tools")


def _clip(s: str) -> str:
    return s if len(s) <= MAX_OUT else s[:MAX_OUT] + f"\n… [cắt, còn {len(s) - MAX_OUT} ký tự]"


def _run(script: str, *args: str) -> dict:
    cmd = [sys.executable, "-I", str(TOOLS / script), *args]
    try:
        p = subprocess.run(cmd, cwd=VAULT, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=TIMEOUT)
    except subprocess.TimeoutExpired as e:
        return {"command": " ".join(cmd[2:]), "exit_code": None, "error": f"timeout sau {TIMEOUT}s",
                "stdout": _clip(e.stdout or ""), "stderr": _clip(e.stderr or "")}
    return {"command": " ".join(cmd[2:]), "exit_code": p.returncode,
            "stdout": _clip(p.stdout), "stderr": _clip(p.stderr)}


def _node() -> str:
    """node trong PATH, nếu không có thì bản mới nhất trong ~/.nvm (nvm chỉ nạp PATH ở shell tương tác)."""
    found = shutil.which("node")
    if found:
        return found
    cands = sorted(Path.home().glob(".nvm/versions/node/*/bin/node"),
                   key=lambda p: [int(x) for x in re.findall(r"\d+", p.parent.parent.name)])
    if cands:
        return str(cands[-1])
    raise RuntimeError("không tìm thấy node (PATH hoặc ~/.nvm)")


def _run_node(script: str, *args: str) -> dict:
    cmd = [_node(), str(CLIPPER / script), *args]
    try:
        p = subprocess.run(cmd, cwd=CLIPPER, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=TIMEOUT)
    except subprocess.TimeoutExpired as e:
        return {"command": " ".join(cmd[1:]), "exit_code": None, "error": f"timeout sau {TIMEOUT}s",
                "stdout": _clip(e.stdout or ""), "stderr": _clip(e.stderr or "")}
    return {"command": " ".join(cmd[1:]), "exit_code": p.returncode,
            "stdout": _clip(p.stdout), "stderr": _clip(p.stderr)}


def _bronze_dir(d: str) -> str:
    """Thư mục đích / cần kiểm: bronze/ hoặc thư mục con của nó (đường dẫn tương đối từ gốc vault)."""
    p = (VAULT / d).resolve()
    b = BRONZE.resolve()
    if p != b and b not in p.parents:
        raise ValueError(f"phải là bronze/ hoặc thư mục con: {d}")
    if p == b / "_superseded" or (b / "_superseded") in p.parents or p == b / "attachments":
        raise ValueError(f"không clip / kiểm vào {d}")
    return str(p)


def _bronze_path(f: str) -> str:
    """Nhận đường dẫn tương đối từ gốc vault (bronze/...) và chặn mọi đường dẫn ra ngoài bronze/."""
    p = (VAULT / f).resolve()
    if BRONZE.resolve() not in p.parents or p.suffix != ".md":
        raise ValueError(f"không phải file .md trong bronze/: {f}")
    if not p.is_file():
        raise ValueError(f"không tìm thấy: {f}")
    return str(p.relative_to(VAULT))


@mcp.tool()
def kb_pending() -> dict:
    """Liệt kê bronze cần compile: NEW / CHANGED / EMPTY / VERSIONS (kb_compile pending)."""
    return _run("kb_compile.py", "pending")


@mcp.tool()
def kb_silver(files: list[str] | None = None, topic: str | None = None, apply: bool = False) -> dict:
    """Sinh / cập nhật silver (kb_compile silver). `files`: đường dẫn bronze tương đối từ gốc vault;
    bỏ trống = mọi bronze pending. `topic`: slug trong silver/_topics.md (bắt buộc cho bronze NEW).
    `apply=False` chỉ in kế hoạch."""
    args = ["silver", *[_bronze_path(f) for f in (files or [])]]
    if topic:
        if not SLUG_RE.match(topic):
            raise ValueError(f"topic không hợp lệ: {topic}")
        args += ["--topic", topic]
    if apply:
        args.append("--apply")
    return _run("kb_compile.py", *args)


@mcp.tool()
def kb_supersede(apply: bool = False) -> dict:
    """Chuyển bản bronze cũ vào bronze/_superseded/ và ghi khối superseded (kb_compile supersede)."""
    return _run("kb_compile.py", "supersede", *(["--apply"] if apply else []))


@mcp.tool()
def kb_state_init(apply: bool = False) -> dict:
    """Sinh silver/_state cho silver chưa có state (kb_compile state --init)."""
    return _run("kb_compile.py", "state", "--init", *(["--apply"] if apply else []))


@mcp.tool()
def kb_changed() -> dict:
    """Section silver đã đổi → bài gold nhà cần sửa (kb_compile changed). Chỉ đọc."""
    return _run("kb_compile.py", "changed")


@mcp.tool()
def kb_bookkeep(apply: bool = False) -> dict:
    """Điền ô gold trống (đúng một bài nhận) và dòng _index.md / _master-index.md (kb_compile bookkeep)."""
    return _run("kb_compile.py", "bookkeep", *(["--apply"] if apply else []))


@mcp.tool()
def kb_audit(as_json: bool = False, changed: list[str] | None = None) -> dict:
    """Kiểm tầng 2 với baseline tools/kb_baseline.json (kb_audit). Chỉ đọc.
    `changed`: chỉ báo vi phạm của các file này (đường dẫn tương đối từ gốc vault)."""
    args = ["--baseline", "tools/kb_baseline.json"]
    if as_json:
        args.append("--json")
    if changed:
        for f in changed:
            p = (VAULT / f).resolve()
            if VAULT.resolve() not in p.parents:
                raise ValueError(f"file ngoài vault: {f}")
        args += ["--changed", *changed]
    return _run("kb_audit.py", *args)


@mcp.tool()
def kb_verify(article: str | None = None, topic: str | None = None, as_json: bool = False) -> dict:
    """Kiểm tầng 3 (verify_gold): thiếu / có thể bịa / mô tả lệch. `article` = topic/slug,
    `topic` = cả một topic; bỏ trống cả hai = toàn vault (chậm). Ghi reports/verify-gold-<ngày>.md
    trừ khi `as_json=True`."""
    args: list[str] = []
    if article:
        if not ARTICLE_RE.match(article):
            raise ValueError(f"article phải có dạng topic/slug: {article}")
        args += ["--article", article]
    if topic:
        if not SLUG_RE.match(topic):
            raise ValueError(f"topic không hợp lệ: {topic}")
        args += ["--topic", topic]
    if as_json:
        args.append("--json")
    return _run("verify_gold.py", *args)


@mcp.tool()
def kb_clip(urls: list[str], out: str = "bronze", tags: list[str] | None = None, dry_run: bool = True,
            new_version: bool = False, strict: bool = False, no_images: bool = False) -> dict:
    """Clip URL thành markdown vào bronze (tools/clipper/clip.mjs): front matter kiểu Obsidian Web Clipper,
    ảnh vào bronze/attachments/, bỏ qua URL đã có trong bronze (so `source:`), lint tầng 2 sau mỗi trang.
    `out`: bronze/ hoặc thư mục con (vd bronze/openweathermap). `dry_run=True` (mặc định) không ghi file.
    `new_version`: vẫn clip khi URL đã có (bản mới). `strict`: không ghi trang vi phạm lint.
    Exit code 1 khi có URL lỗi hoặc vi phạm lint (xem ⚠ trong stdout)."""
    if not urls:
        raise ValueError("cần ít nhất một URL")
    for u in urls:
        if not URL_ARG_RE.match(u):
            raise ValueError(f"URL không hợp lệ (chỉ http/https, không khoảng trắng): {u}")
    args = [*urls, "--out", _bronze_dir(out)]
    for t in tags or []:
        if not TAG_RE.match(t):
            raise ValueError(f"tag không hợp lệ: {t}")
        args += ["--tag", t]
    if dry_run:
        args.append("--dry-run")
    if new_version:
        args.append("--new-version")
    if strict:
        args.append("--strict")
    if no_images:
        args.append("--no-images")
    return _run_node("clip.mjs", *args)


@mcp.tool()
def kb_clip_check(target: str = "bronze") -> dict:
    """Lint tầng 2 của clipper (npm run check) cho bronze/ hoặc một thư mục con. Chỉ đọc.
    Vi phạm cũ trong tools/clipper/lint-baseline.json không làm fail; chỉ vi phạm mới."""
    return _run_node("check.mjs", _bronze_dir(target))


# --- spec 002-kb-graph-retrieval: truy xuất gold bằng graph (contracts/mcp.md) ------------------------------
SERVING_PAGE_RE = re.compile(r"^serving/[a-z0-9][a-z0-9-]*\.md$")
_GRAPH_STATE: dict = {}       # embedder, kết nối .db và Index giữ giữa các lần gọi kb_retrieve


def _check_int(name: str, v, lo: int, hi: int) -> None:
    if isinstance(v, bool) or not isinstance(v, int) or not lo <= v <= hi:
        raise ValueError(f"{name} phải là số nguyên trong khoảng {lo}–{hi}: {v}")


def validate_retrieve_args(question, kind, seeds, depth, limit, max_chars, strategy, auto=False,
                           organize=False) -> None:
    if not isinstance(question, str) or not question.strip():
        raise ValueError("question không được rỗng")
    if len(question) > 1000:
        raise ValueError("question dài quá 1.000 ký tự")
    if kind is not None and kind not in ("definition", "comparison", "example", "how_it_works"):
        raise ValueError(f"kind phải là definition, comparison, example hoặc how_it_works: {kind}")
    if strategy is not None and strategy not in ("default", "global"):
        raise ValueError(f"strategy phải là default hoặc global: {strategy}")
    if not isinstance(auto, bool):
        raise ValueError(f"auto phải là boolean: {auto}")
    if not isinstance(organize, bool):
        raise ValueError(f"organize phải là boolean: {organize}")
    _check_int("seeds", seeds, 1, 20)
    _check_int("depth", depth, 0, 4)
    _check_int("limit", limit, 1, 50)
    _check_int("max_chars", max_chars, 200, 20000)


@mcp.tool()
def kb_graph_build(apply: bool = False) -> dict:
    """Dựng graph truy xuất (cạnh ## Liên kết, ## Liên quan), chỉ mục chữ FTS5 và vector embedding vào
    tools/_cache/kbgraph/kbgraph.db (kb_graph.py build). `apply=False` chỉ in kế hoạch. Cần fastembed và model đã tải."""
    return _run("kb_graph.py", "build", *(["--apply"] if apply else []))


@mcp.tool()
def kb_retrieve(question: str, kind: str | None = None, seeds: int = 5, depth: int = 2, limit: int = 25,
                include_hubs: bool = False, max_chars: int = 4000, strategy: str | None = None,
                auto: bool = False, organize: bool = False) -> dict:
    """Truy xuất heading gold liên quan tới câu hỏi: query processor (US1) → điểm vào (từ khoá + embedding) →
    mở rộng theo cạnh graph → xếp hạng → organizer (US3, tuỳ chọn). Trả mỗi heading kèm đường đi, trích
    dẫn ^[doc_id#sN] và nội dung nguyên văn từ gold. Chỉ đọc.
    `kind`: definition | comparison | example | how_it_works (lọc kiểu cạnh section; bỏ trống = theo mọi kiểu).
    `strategy`: bỏ trống = `global` (mặc định, recall bài tốt nhất); truyền `default` hoặc `global` để
    chọn. `auto=True` bật query processor (tự chọn strategy theo độ rộng; mặc định tắt).
    `organize=True` bật organizer.
    `status = no_entry_point` nghĩa là gold không có nội dung khớp: trả lời "Gold không ghi …", không đoán.
    `stale` khác rỗng: graph cũ hơn các bài đó, cần kb_graph_build(apply=True)."""
    validate_retrieve_args(question, kind, seeds, depth, limit, max_chars, strategy, auto, organize)
    if str(TOOLS) not in sys.path:
        sys.path.insert(0, str(TOOLS))
    from kblib import embed, retrieve, store  # noqa: PLC0415 — nạp lười, tool cũ không cần
    try:
        if "embedder" not in _GRAPH_STATE:
            _GRAPH_STATE["embedder"] = embed.get_embedder()
        db = VAULT / "tools" / "_cache" / "kbgraph" / "kbgraph.db"
        if "con" not in _GRAPH_STATE:
            _GRAPH_STATE["con"] = store.open_db(db)
        con, emb = _GRAPH_STATE["con"], _GRAPH_STATE["embedder"]
        idx = _GRAPH_STATE.get("index")
        if idx is None or not idx.is_current(con):
            idx = _GRAPH_STATE["index"] = retrieve.Index(con, emb.name)
        res = retrieve.retrieve(con, VAULT, question, embedder=emb, kind=kind, seeds=seeds, depth=depth,
                                limit=limit, include_hubs=include_hubs, max_chars=max_chars, index=idx,
                                strategy=strategy, auto=auto, organize=organize)
    except embed.EmbedderUnavailable as ex:
        return {"error": str(ex), "fix": "cài fastembed cho môi trường của kb-tools (thêm --with fastembed vào "
                                         "args trong mcp.json) và chạy kb_graph.py model --download"}
    except store.StoreError as ex:
        _GRAPH_STATE.pop("con", None)
        _GRAPH_STATE.pop("index", None)
        return {"error": str(ex)}
    return res.to_dict()


@mcp.tool()
def kb_graph_eval(page: str | None = None, as_json: bool = False, set: str = "all") -> dict:
    """Tầng 3: đo truy xuất trên các trang serving/ (based_on là đáp án chuẩn), kèm nguyên nhân bỏ sót
    (kb_graph.py eval). `page` = serving/<slug>.md để đo một trang. `set`: serving | fixture | all.
    Ghi reports/kbgraph-eval-<ngày>.md trừ khi `as_json=True`. Không bao giờ ghi vào serving/."""
    args = ["eval"]
    if page is not None:
        if not SERVING_PAGE_RE.match(page) or not (VAULT / page).is_file():
            raise ValueError(f"page phải là serving/<slug>.md và tồn tại: {page}")
        args += ["--page", page]
    if set not in ("serving", "fixture", "all"):
        raise ValueError(f"set phải là serving, fixture hoặc all: {set}")
    args += ["--set", set]
    if as_json:
        args.append("--json")
    return _run("kb_graph.py", *args)


if __name__ == "__main__":
    mcp.run()
