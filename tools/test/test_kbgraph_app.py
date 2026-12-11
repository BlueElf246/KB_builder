"""Tầng 1 cho spec 003: test API thuần của app thử US2 (kbgraph_app_api) bằng FakeEmbedder."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "test"))

import helpers  # noqa: E402
from kblib import graph as G  # noqa: E402
from kblib import retrieve as R  # noqa: E402
from kblib import store as _store  # noqa: E402
from kblib import embed as _embed  # noqa: E402

import kbgraph_app_api as A  # noqa: E402

FIX = helpers.fixture("kbgraph")
Q = "định nghĩa thuật ngữ X là gì"


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._td = tempfile.TemporaryDirectory()
        cls.db = Path(cls._td.name) / "k.db"
        cls.emb = helpers.FakeEmbedder()
        g = G.build(FIX, hub_degree=3)
        con = _store.open_db(cls.db, create=True)
        _store.save_graph(con, g)
        sha = _store.section_embed_sha1(con)
        items = [(sid, G.embed_text(s, g.articles[s.article])) for sid, s in g.sections.items()]
        vecs = cls.emb.embed([t for _, t in items])
        _store.upsert_vectors(con, [(sid, cls.emb.name, cls.emb.dim, sha[sid], _embed.pack(v))
                                    for (sid, _), v in zip(items, vecs)])
        con.close()
        # App mở kết nối dùng chung qua các thread của HTTP server (check_same_thread=False) —
        # test bắc cầu thread phải mở cùng kiểu đó.
        cls.con = _store.open_db(cls.db, check_same_thread=False)
        cls.idx = R.Index(cls.con, cls.emb.name)
        cls.ctx = (cls.con, cls.emb, cls.idx, FIX)

    @classmethod
    def tearDownClass(cls):
        cls.con.close()
        cls._td.cleanup()

    def retrieve(self, q=Q, strategy="default", limit=5, params=None, **over):
        args = A._typed({"question": q, "strategy": strategy, "limit": limit, **over})
        return A.api_retrieve(args, context=self.ctx, params=params)


class TestApiRetrieve(Base):
    def test_ok_and_hit_fields(self):
        d = self.retrieve()
        self.assertEqual(d["status"], "ok")
        self.assertTrue(d["hits"])
        h = d["hits"][0]
        for field in ("section", "article", "heading", "score", "path", "cites", "text", "truncated"):
            self.assertIn(field, h)
        self.assertIn("Chi tiết định nghĩa", h["text"])  # nguyên văn từ gold
        self.assertEqual(d["model"], "fake")

    def test_deterministic(self):
        a = self.retrieve()
        b = self.retrieve()
        self.assertEqual([(x["section"], x["text"]) for x in a["hits"]],
                         [(x["section"], x["text"]) for x in b["hits"]])

    def test_bad_limit_returns_tool_message(self):
        with self.assertRaises(ValueError) as cm:
            self.retrieve(limit=0)
        self.assertIn("limit", str(cm.exception))

    def test_bad_kind_returns_tool_message(self):
        with self.assertRaises(ValueError) as cm:
            self.retrieve(kind="bogus")
        self.assertIn("kind", str(cm.exception))

    def test_global_adds_article_summary_hit(self):
        d = self.retrieve(strategy="global", limit=10, params={"min_cos": 0.1, "global_top": 5})
        kinds = [s.get("kind") for h in d["hits"] for s in h["path"]]
        self.assertIn("SUMMARY", kinds)

    def test_global_top_zero_disables_summary(self):
        d = self.retrieve(strategy="global", limit=10, params={"min_cos": 0.1, "global_top": 0})
        kinds = [s.get("kind") for h in d["hits"] for s in h["path"]]
        self.assertNotIn("SUMMARY", kinds)

    def test_elapsed_and_params_echoed(self):
        d = self.retrieve(limit=7)
        self.assertGreaterEqual(d["elapsed"], 0.0)
        self.assertEqual(d["params"]["limit"], 7)

    def test_sqlite_cross_thread(self):
        # Tầng 3 bắt được bug: server mỗi request một thread → kết nối phải dùng được qua thread
        import threading
        errs = []

        def worker():
            try:
                d = self.retrieve(limit=3)
                self.assertEqual(d["status"], "ok")
            except Exception as ex:  # noqa: BLE001
                errs.append(ex)

        threads = [threading.Thread(target=worker) for _ in range(3)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertFalse(errs, errs)


class TestApiInfo(Base):
    def test_info(self):
        d = A.api_info(context=self.ctx)
        self.assertEqual(d["model"], "fake")
        self.assertGreater(d["sections"], 0)
        self.assertTrue(d["built"])


class TestTyped(unittest.TestCase):
    def test_defaults(self):
        d = A._typed({})
        self.assertEqual(d["strategy"], "global")
        self.assertIsNone(d["kind"])
        self.assertEqual((d["seeds"], d["depth"], d["limit"], d["max_chars"]), (5, 2, 25, 1200))
        self.assertFalse(d["include_hubs"])

    def test_parses_and_bools(self):
        d = A._typed({"question": "q", "strategy": "global", "seeds": "3", "depth": "1",
                      "limit": "10", "max_chars": "500", "include_hubs": "true"})
        self.assertEqual((d["seeds"], d["depth"], d["limit"], d["max_chars"]), (3, 1, 10, 500))
        self.assertTrue(d["include_hubs"])
        self.assertEqual(d["strategy"], "global")


if __name__ == "__main__":
    unittest.main()
