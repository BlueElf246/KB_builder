"""Kiểm wrapper MCP của spec 002 (bỏ qua khi môi trường không có thư viện `mcp`)."""
import inspect
import unittest
from unittest import mock

import helpers  # noqa: F401 — đặt tools/ vào sys.path

try:
    import kb_mcp
except ImportError:  # môi trường test không có mcp
    kb_mcp = None


def raw(fn):
    """FastMCP có thể bọc hàm; lấy hàm gốc nếu có."""
    return getattr(fn, "fn", fn)


@unittest.skipIf(kb_mcp is None, "thư viện mcp không có trong môi trường này")
class TestKbRetrieveValidation(unittest.TestCase):
    def test_bad_arguments_raise_value_error(self):  # FR-016
        v = kb_mcp.validate_retrieve_args
        ok = dict(question="q", kind=None, seeds=5, depth=2, limit=15, max_chars=4000, strategy="default")
        v(**ok)
        for bad in (dict(question=""), dict(question=" "), dict(question="x" * 1001), dict(kind="bogus"),
                    dict(strategy="bogus"), dict(seeds=0), dict(seeds=21), dict(depth=-1), dict(depth=5),
                    dict(limit=0), dict(limit=51), dict(max_chars=100), dict(max_chars=30000), dict(seeds=True)):
            with self.assertRaises(ValueError, msg=str(bad)):
                v(**{**ok, **bad})

    def test_retrieve_validates_before_touching_db(self):
        with self.assertRaises(ValueError):
            raw(kb_mcp.kb_retrieve)("", seeds=5)

    def test_missing_embedder_returns_fix_message(self):
        from kblib import embed
        kb_mcp._GRAPH_STATE.clear()
        with mock.patch.object(embed, "get_embedder", side_effect=embed.EmbedderUnavailable("thiếu fastembed")):
            out = raw(kb_mcp.kb_retrieve)("xin chào")
        self.assertIn("thiếu fastembed", out["error"])
        self.assertIn("--with fastembed", out["fix"])


@unittest.skipIf(kb_mcp is None, "thư viện mcp không có trong môi trường này")
class TestBuildAndEvalWrappers(unittest.TestCase):
    def test_build_defaults_to_dry_run(self):
        self.assertIs(inspect.signature(raw(kb_mcp.kb_graph_build)).parameters["apply"].default, False)
        with mock.patch.object(kb_mcp, "_run", return_value={}) as r:
            raw(kb_mcp.kb_graph_build)()
            r.assert_called_once_with("kb_graph.py", "build")
            raw(kb_mcp.kb_graph_build)(apply=True)
            r.assert_called_with("kb_graph.py", "build", "--apply")

    def test_eval_page_validation(self):
        with mock.patch.object(kb_mcp, "_run", return_value={}) as r:
            for bad in ("../gold/x.md", "serving/Upper.md", "gold/a.md", "serving/khong-ton-tai-xyz.md"):
                with self.assertRaises(ValueError, msg=bad):
                    raw(kb_mcp.kb_graph_eval)(page=bad)
            r.assert_not_called()
            raw(kb_mcp.kb_graph_eval)(as_json=True)
            r.assert_called_once_with("kb_graph.py", "eval", "--json")

    def test_old_tools_still_present(self):
        for name in ("kb_pending", "kb_silver", "kb_supersede", "kb_state_init", "kb_changed", "kb_bookkeep",
                     "kb_audit", "kb_verify", "kb_clip", "kb_clip_check"):
            self.assertTrue(hasattr(kb_mcp, name), name)


if __name__ == "__main__":
    unittest.main()
