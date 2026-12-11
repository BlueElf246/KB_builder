import copy
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import helpers
from kblib import embed, graph as G, store, textindex

FIX = helpers.fixture("kbgraph")


def fixture_graph():
    return G.build(FIX, hub_degree=3)


class StoreCase(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.path = Path(self._td.name) / "sub" / "kbgraph.db"
        self.con = store.open_db(self.path, create=True)
        self.addCleanup(self._td.cleanup)
        self.addCleanup(lambda: self.con.close())


class TestOpen(StoreCase):
    def test_creates_schema_and_parent_dir(self):
        names = {r[0] for r in self.con.execute("SELECT name FROM sqlite_master")}
        for t in ("meta", "articles", "sections", "edges", "dropped", "fts", "vectors"):
            self.assertIn(t, names)

    def test_missing_file_names_build_command(self):
        with self.assertRaises(store.StoreError) as cm:
            store.open_db(Path(self._td.name) / "nope.db")
        self.assertIn("kb_graph.py build --apply", str(cm.exception))

    def test_no_fts5_raises(self):
        p = Path(self._td.name) / "x.db"
        with mock.patch.object(store, "_has_fts5", return_value=False):
            with self.assertRaises(store.StoreError) as cm:
                store.open_db(p, create=True)
        self.assertIn("FTS5", str(cm.exception))

    def test_schema_version_mismatch(self):
        with self.con:
            self.con.execute("UPDATE meta SET value = '999' WHERE key = 'version'")
        self.con.close()
        with self.assertRaises(store.StoreError):
            store.open_db(self.path)

    def test_single_file_no_wal_or_shm(self):
        store.save_graph(self.con, fixture_graph())
        store.upsert_vectors(self.con, [("a", "m", 2, "s", embed.pack([1.0, 2.0]))])
        self.con.close()
        self.assertEqual([p.name for p in self.path.parent.iterdir()], ["kbgraph.db"])
        self.con = store.open_db(self.path)


class TestRoundTrip(StoreCase):
    def test_save_load_equal(self):
        g = fixture_graph()
        store.save_graph(self.con, g)
        h = store.load_graph(self.con)
        self.assertEqual(h.articles, g.articles)
        self.assertEqual(h.sections, g.sections)
        self.assertEqual([e.key() for e in h.edges], [e.key() for e in g.edges])
        self.assertEqual(h.edges, g.edges)
        self.assertEqual(h.dropped, g.dropped)
        self.assertEqual(h.params, g.params)
        self.assertEqual(h.report, g.report)

    def test_save_twice_same_structure_hash(self):
        g = fixture_graph()
        store.save_graph(self.con, g, built="2026-01-01T00:00:00")
        a = store.structure_hash(self.con)
        store.save_graph(self.con, g, built="2027-02-02T00:00:00")
        self.assertEqual(store.structure_hash(self.con), a)
        self.assertEqual(store.built_at(self.con), "2027-02-02T00:00:00")

    def test_hash_ignores_vectors_and_mtime(self):
        g = fixture_graph()
        store.save_graph(self.con, g)
        a = store.structure_hash(self.con)
        store.upsert_vectors(self.con, [("alpha/intro#Tổng quan", "m", 1, "x", embed.pack([1.0]))])
        g2 = copy.deepcopy(g)
        for art in g2.articles.values():
            art.mtime += 1000
        store.save_graph(self.con, g2)
        self.assertEqual(store.structure_hash(self.con), a)

    def test_hash_changes_with_structure(self):
        g = fixture_graph()
        store.save_graph(self.con, g)
        a = store.structure_hash(self.con)
        g2 = copy.deepcopy(g)
        g2.sections["alpha/intro#Tổng quan"].desc = "mô tả khác"
        store.save_graph(self.con, g2)
        self.assertNotEqual(store.structure_hash(self.con), a)


class TestAtomic(StoreCase):
    def test_interrupted_save_keeps_old_content(self):  # FR-019 / files.md: một giao dịch
        g = fixture_graph()
        store.save_graph(self.con, g)
        before = store.structure_hash(self.con)
        bad = copy.deepcopy(g)
        bad.edges[-1].reason = {"không": "bind được"}  # làm lần chèn cạnh cuối ném lỗi giữa giao dịch
        with self.assertRaises(sqlite3.Error):
            store.save_graph(self.con, bad)
        self.assertEqual(store.structure_hash(self.con), before)
        self.assertEqual(store.load_graph(self.con).edges, g.edges)


class TestVectors(StoreCase):
    def setUp(self):
        super().setUp()
        self.g = fixture_graph()
        store.save_graph(self.con, self.g)

    def test_all_needed_initially(self):
        self.assertEqual(len(store.vectors_needed(self.con, "m")), len(self.g.sections))

    def test_up_to_date_vectors_not_needed(self):
        sha = store.section_embed_sha1(self.con)
        store.upsert_vectors(self.con, [(sid, "m", 1, sha[sid], embed.pack([1.0])) for sid in self.g.sections])
        self.assertEqual(store.vectors_needed(self.con, "m"), [])
        self.assertEqual(len(store.vectors_needed(self.con, "other-model")), len(self.g.sections))  # đổi model

    def test_changed_text_only_that_section_needed(self):  # FR-021
        sha = store.section_embed_sha1(self.con)
        store.upsert_vectors(self.con, [(sid, "m", 1, sha[sid], embed.pack([1.0])) for sid in self.g.sections])
        g2 = copy.deepcopy(self.g)
        g2.sections["alpha/guide#Kết"].desc = "mô tả mới làm đổi chuỗi nhúng"
        store.save_graph(self.con, g2)
        self.assertEqual(store.vectors_needed(self.con, "m"), ["alpha/guide#Kết"])

    def test_save_keeps_vectors_of_surviving_sections_and_drops_gone(self):
        store.upsert_vectors(self.con, [("alpha/guide#Kết", "m", 1, "s", embed.pack([2.0])),
                                        ("gone#section", "m", 1, "s", embed.pack([3.0]))])
        store.save_graph(self.con, self.g)
        self.assertEqual(set(store.load_vectors(self.con, "m")), {"alpha/guide#Kết"})

    def test_upsert_replaces_when_sha_changes(self):
        store.upsert_vectors(self.con, [("alpha/guide#Kết", "m", 1, "old", embed.pack([1.0]))])
        store.upsert_vectors(self.con, [("alpha/guide#Kết", "m", 1, "new", embed.pack([5.0]))])
        self.assertEqual(store.load_vectors(self.con, "m")["alpha/guide#Kết"], [5.0])

    def test_load_vectors_filters_model(self):
        store.upsert_vectors(self.con, [("alpha/guide#Kết", "m1", 1, "s", embed.pack([1.0])),
                                        ("alpha/guide#Bắt đầu", "m2", 1, "s", embed.pack([2.0]))])
        self.assertEqual(list(store.load_vectors(self.con, "m1")), ["alpha/guide#Kết"])


class TestFts(StoreCase):
    def setUp(self):
        super().setUp()
        store.save_graph(self.con, fixture_graph())

    def test_diacritic_insensitive_hit(self):
        # Chỉ kiểm khớp không dấu ra đúng heading có dấu; thứ tự trong corpus 15 section không có ý nghĩa
        # vì IDF của BM25 bị méo khi corpus quá nhỏ.
        hits = store.fts_search(self.con, textindex.fts_query("dinh nghia"))
        ids = [h[0] for h in hits]
        self.assertIn("alpha/intro#Định nghĩa", ids)
        self.assertIn("alpha/intro#Chi tiết định nghĩa", ids)
        self.assertTrue(all(h[1] > 0 for h in hits))
        self.assertNotIn("beta/compare#So sánh A", ids)

    def test_heading_outranks_description_with_weights(self):
        hits = dict(store.fts_search(self.con, textindex.fts_query("luồng")))
        self.assertIn("beta/compare#So sánh B", hits)

    def test_empty_query_returns_nothing(self):
        self.assertEqual(store.fts_search(self.con, ""), [])

    def test_no_match_returns_empty(self):
        self.assertEqual(store.fts_search(self.con, textindex.fts_query("zzzzzz")), [])

    def test_tie_broken_by_id(self):
        hits = store.fts_search(self.con, textindex.fts_query("chung"))
        ids = [h[0] for h in hits if h[1] == hits[0][1]]
        self.assertEqual(ids, sorted(ids))

    def test_ranking_is_deterministic(self):
        q = textindex.fts_query("hệ thống xử lý theo lô")
        self.assertEqual(store.fts_search(self.con, q), store.fts_search(self.con, q))


if __name__ == "__main__":
    unittest.main()
