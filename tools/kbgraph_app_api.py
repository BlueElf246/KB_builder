"""API thuần cho app thử US2 (spec 003-kbgraph-test-app): parse tham số, truy xuất, info.

Không HTTP, không mạng ngoài nạp model local (kblib.embed); chỉ đọc — không ghi vào
gold/silver/serving hay tools/_cache. Tier 1 của spec 003: hàm thuần để unit test bằng FakeEmbedder.
Kết nối SQLite mở với `check_same_thread=False` và có khóa tiến trình, vì server app chạy mỗi
request một thread (bug bắt được ở tầng 3, 2026-12-10).
"""
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from kblib import embed as _embed  # noqa: E402
from kblib import retrieve as R  # noqa: E402
from kblib import store as _store  # noqa: E402

STATE: dict = {}


def _state():
    """(con, emb, idx, vault, lock) thật — cache trong tiến trình; Index nạp lại nếu graph dựng lại."""
    if "emb" not in STATE:
        STATE["emb"] = _embed.get_embedder()
    if "con" not in STATE:
        STATE["con"] = _store.open_db(ROOT / "tools" / "_cache" / "kbgraph" / "kbgraph.db",
                                      check_same_thread=False)
        STATE["idx"] = R.Index(STATE["con"], STATE["emb"].name)
        STATE["lock"] = threading.Lock()
    elif not STATE["idx"].is_current(STATE["con"]):
        STATE["idx"] = R.Index(STATE["con"], STATE["emb"].name)
    return STATE["con"], STATE["emb"], STATE["idx"], ROOT


def _typed(q: dict) -> dict:
    """Parse + chuẩn kiểu cho tham số app (validate số/phạm vi do `retrieve` làm)."""
    return {"question": str(q.get("question", "")),
            "strategy": str(q.get("strategy", "global")),
            "kind": q.get("kind") or None,
            "seeds": int(q.get("seeds", 5)),
            "depth": int(q.get("depth", 2)),
            "limit": int(q.get("limit", 25)),
            "max_chars": int(q.get("max_chars", 1200)),
            "include_hubs": str(q.get("include_hubs", "false")).lower() == "true"}


def api_retrieve(args: dict, *, context=None, params=None) -> dict:
    """Truy xuất cho app. `context` = (con, emb, idx, vault) để unit test; bỏ trống dùng thật."""
    con, emb, idx, vault = context if context is not None else _state()
    lock = None if context is not None else STATE.get("lock")

    def _run():
        t0 = time.perf_counter()
        res = R.retrieve(con, vault, args["question"], embedder=emb, kind=args["kind"],
                         seeds=args["seeds"], depth=args["depth"], limit=args["limit"],
                         include_hubs=args["include_hubs"], max_chars=args["max_chars"],
                         strategy=args["strategy"], index=idx, params=params)
        dt = round(time.perf_counter() - t0, 3)
        d = res.to_dict()
        return {"status": d["status"], "elapsed": dt, "hits": d["hits"], "seeds": d["seeds"],
                "notes": d["notes"], "stale": d["stale"], "params": d["params"], "model": d["model"],
                "error": None}

    if lock is None:
        return _run()
    with lock:
        return _run()


def api_info(*, context=None) -> dict:
    """Model, số section và thời điểm dựng graph — cho khung thông tin của app."""
    con, emb, idx, _vault = context if context is not None else _state()
    return {"model": emb.name, "sections": len(idx.graph.sections), "built": idx.built}
