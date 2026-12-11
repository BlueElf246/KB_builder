import tempfile
import unittest
from pathlib import Path

import helpers
from kblib import embed, graph as G, retrieve as R, store

FIX = helpers.fixture("kbgraph")
Q1 = "định nghĩa thuật ngữ X là gì"
LOW = {"min_cos": 0.1}


def make_db(path: Path, vault: Path, *, with_vectors: bool = True, emb=None):
    emb = emb or helpers.FakeEmbedder()
    g = G.build(vault, hub_degree=3)
    con = store.open_db(path, create=True)
    store.save_graph(con, g)
    if with_vectors:
        sha = store.section_embed_sha1(con)
        items = [(sid, G.embed_text(s, g.articles[s.article])) for sid, s in g.sections.items()]
        vecs = emb.embed([t for _, t in items])
        store.upsert_vectors(con, [(sid, emb.name, emb.dim, sha[sid], embed.pack(v))
                                   for (sid, _), v in zip(items, vecs)])
    con.close()
    return g


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._td = tempfile.TemporaryDirectory()
        cls.db = Path(cls._td.name) / "k.db"
        cls.g = make_db(cls.db, FIX)
        cls.emb = helpers.FakeEmbedder()

    @classmethod
    def tearDownClass(cls):
        cls._td.cleanup()

    def q(self, question=Q1, **kw):
        kw.setdefault("embedder", self.emb)
        kw.setdefault("params", dict(LOW))
        kw.setdefault("auto", False)        # test retriever cô lập query processor (US1)
        kw.setdefault("strategy", "default")  # test retriever giữ strategy cũ (mặc định tool là global)
        con = store.open_db(self.db)
        try:
            return R.retrieve(con, FIX, question, **kw)
        finally:
            con.close()

    @staticmethod
    def ids(res):
        return [h.section for h in res.hits]


class TestRrfAndPpr(unittest.TestCase):
    def test_rrf_scores_and_order(self):
        out = R.seeds_rrf(["a", "b"], ["b", "c"], k=60)
        self.assertEqual([s for s, _ in out], ["b", "a", "c"])
        self.assertAlmostEqual(dict(out)["b"], 1 / 62 + 1 / 61)
        self.assertAlmostEqual(dict(out)["a"], 1 / 61)
        self.assertAlmostEqual(dict(out)["c"], 1 / 62)

    def test_rrf_tie_broken_by_id_and_top(self):
        self.assertEqual([s for s, _ in R.seeds_rrf(["b"], ["a"])], ["a", "b"])
        self.assertEqual(len(R.seeds_rrf(["a", "b", "c"], [], top=2)), 2)

    def test_rrf_item_in_one_list_still_counted(self):
        self.assertEqual([s for s, _ in R.seeds_rrf([], ["x"])], ["x"])

    def test_ppr_mass_and_locality(self):
        adj = {"a": [("b", 1.0)], "b": [("a", 1.0), ("c", 1.0)], "c": [("b", 1.0)]}
        p = R.ppr(adj, {"a": 1.0}, restart=0.5, iters=40)
        self.assertAlmostEqual(sum(p.values()), 1.0, places=9)
        self.assertGreater(p["a"], p["b"])
        self.assertGreater(p["b"], p["c"])
        self.assertEqual(p, R.ppr(adj, {"a": 1.0}, restart=0.5, iters=40))

    def test_ppr_dangling_node_keeps_mass(self):
        p = R.ppr({"a": []}, {"a": 1.0})
        self.assertAlmostEqual(p["a"], 1.0)

    def test_ppr_start_not_normalised_by_caller(self):
        p = R.ppr({"a": [("b", 1.0)], "b": [("a", 1.0)]}, {"a": 3.0, "b": 1.0})
        self.assertAlmostEqual(sum(p.values()), 1.0)


class TestValidate(unittest.TestCase):
    def v(self, **kw):
        base = dict(question="q", kind=None, seeds=5, depth=2, limit=15, max_chars=4000, strategy="default",
                    params=None)
        base.update(kw)
        return R.validate_params(**base)

    def test_defaults_returned(self):
        self.assertEqual(self.v()["blend_ppr"], R.DEFAULTS["blend_ppr"])

    def test_out_of_range_rejected(self):  # FR-010
        for bad in (dict(seeds=0), dict(seeds=21), dict(depth=-1), dict(depth=5), dict(limit=0), dict(limit=51),
                    dict(max_chars=199), dict(max_chars=20001), dict(seeds=True), dict(depth=1.5)):
            with self.assertRaises(ValueError, msg=str(bad)):
                self.v(**bad)

    def test_question_and_kind(self):
        for bad in (dict(question=""), dict(question="   "), dict(question="x" * 1001), dict(kind="bogus")):
            with self.assertRaises(ValueError, msg=str(bad)):
                self.v(**bad)
        for k in R.KINDS:
            self.v(kind=k)

    def test_params_override_and_validation(self):
        self.assertEqual(self.v(params={"ppr_restart": 0.2})["ppr_restart"], 0.2)
        for bad in ({"nope": 1}, {"blend_ppr": 2}, {"min_cos": "x"}, {"rrf_k": 0}, {"neighbor_sections": 11}):
            with self.assertRaises(ValueError, msg=str(bad)):
                self.v(params=bad)


class TestSectionText(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = G.build(FIX, hub_degree=3)

    def text(self, sid, n=4000):
        return R.section_text(FIX, self.g.sections[sid], n)

    def test_includes_children_and_stops_at_next_same_level(self):  # FR-008
        t, trunc, full = self.text("alpha/intro#Định nghĩa")
        self.assertIn("## Định nghĩa", t)
        self.assertIn("### Chi tiết định nghĩa", t)
        self.assertNotIn("## Ví dụ", t)
        self.assertFalse(trunc)
        self.assertEqual(full, len(t))

    def test_child_heading_stops_at_next_heading_of_same_or_higher_level(self):
        t, _, _ = self.text("alpha/intro#Chi tiết định nghĩa")
        self.assertTrue(t.startswith("### Chi tiết định nghĩa"))
        self.assertNotIn("## Ví dụ", t)

    def test_stops_before_meta_heading(self):
        t, _, _ = self.text("alpha/intro#Mở rộng")
        self.assertIn("Phần mở rộng.", t)
        self.assertNotIn("Liên kết", t)

    def test_text_is_verbatim_slice_of_gold(self):  # SC-004
        raw = (FIX / "gold/alpha/intro.md").read_text(encoding="utf-8").replace("\r", "")
        for sid, s in self.g.sections.items():
            if s.article == "alpha/intro":
                t, _, _ = self.text(sid)
                self.assertIn(t, raw)

    def test_truncation_flag_and_full_length(self):  # FR-008
        full, _, n = self.text("alpha/intro#Định nghĩa")
        t, trunc, full_len = self.text("alpha/intro#Định nghĩa", 10)
        self.assertTrue(trunc)
        self.assertEqual(t, full[:10])
        self.assertEqual(full_len, n)

    def test_duplicate_titles_use_their_own_line(self):
        a, _, _ = self.text("alpha/guide#Lặp")
        b, _, _ = self.text("alpha/guide#Lặp~2")
        self.assertIn("thứ nhất", a)
        self.assertIn("thứ hai", b)

    def test_moved_heading_raises_lookup_error(self):
        with helpers.TempVault() as v:
            v.copy(FIX / "gold", "gold")
            p = v.root / "gold/alpha/guide.md"
            p.write_text("\n\n" + p.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
            with self.assertRaises(LookupError):
                R.section_text(v.root, self.g.sections["alpha/guide#Kết"], 100)


class TestRetrieve(Base):
    def test_depth_zero_returns_only_seed(self):  # FR-010
        res = self.q(seeds=1, depth=0)
        self.assertEqual(res.status, "ok")
        self.assertEqual(self.ids(res), ["alpha/intro#Định nghĩa"])
        self.assertTrue(res.hits[0].is_seed)
        self.assertEqual(res.hits[0].path, [])

    def test_auto_sets_plan_and_no_auto_does_not(self):  # US1
        res = self.q(auto=True, strategy=None)
        self.assertIsNotNone(res.plan)
        self.assertEqual(res.plan["source"], "auto")
        self.assertIsNone(self.q(auto=False).plan)

    def test_depth_one_adds_section_neighbours_with_path(self):  # FR-008
        res = self.q(seeds=1, depth=1, limit=50)
        ids = self.ids(res)
        self.assertIn("alpha/intro#Tổng quan", ids)
        self.assertIn("alpha/intro#Ví dụ", ids)
        h = res.hits[ids.index("alpha/intro#Tổng quan")]
        self.assertEqual(len(h.path), 1)
        self.assertEqual((h.path[0]["kind"], h.path[0]["rel"], h.path[0]["direction"]),
                         ("SECTION_REL", "DETAILS", "out"))
        h2 = res.hits[ids.index("alpha/intro#Ví dụ")]
        self.assertEqual((h2.path[0]["rel"], h2.path[0]["direction"]), ("EXAMPLE_OF", "in"))

    def test_kind_filters_section_edges(self):  # FR-013
        ids = self.ids(self.q(seeds=1, depth=1, limit=50, kind="comparison"))
        self.assertIn("alpha/intro#Tổng quan", ids)      # DETAILS cho phép
        self.assertNotIn("alpha/intro#Ví dụ", ids)       # EXAMPLE_OF không thuộc comparison
        ids = self.ids(self.q(seeds=1, depth=1, limit=50, kind="example"))
        self.assertIn("alpha/intro#Ví dụ", ids)

    def test_no_kind_follows_all(self):
        ids = self.ids(self.q(seeds=1, depth=1, limit=50))
        self.assertIn("alpha/intro#Ví dụ", ids)

    def test_article_hop_adds_neighbour_article_sections(self):
        res = self.q(seeds=1, depth=1, limit=50)
        guide = [h for h in res.hits if h.article == "alpha/guide"]
        self.assertEqual(len(guide), 3)                  # neighbor_sections mặc định 3 trên 4 section
        step = guide[0].path[0]
        self.assertEqual((step["kind"], step["from"], step["to"]), ("ARTICLE_REL", "alpha/intro", "alpha/guide"))
        self.assertEqual(step["reason"], "hướng dẫn dùng hệ thống Alpha")
        self.assertTrue(any(h.article == "beta/compare" for h in res.hits))

    def test_depth_zero_has_no_article_hop(self):
        self.assertTrue(all(h.article == "alpha/intro" for h in self.q(seeds=1, depth=0, limit=50).hits))

    def test_neighbor_sections_param(self):
        res = self.q(seeds=1, depth=1, limit=50, params={**LOW, "neighbor_sections": 1})
        self.assertEqual(len([h for h in res.hits if h.article == "alpha/guide"]), 1)

    def test_hub_edges_skipped_by_default(self):  # FR-005
        res = self.q(seeds=1, depth=2, limit=50)
        self.assertFalse(any(h.article == "alpha/hubby" for h in res.hits))
        self.assertTrue(any("hub" in n and "alpha/intro" in n for n in res.notes), res.notes)

    def test_include_hubs_traverses_hub_edges(self):
        res = self.q(seeds=1, depth=1, limit=50, include_hubs=True)
        self.assertTrue(any(h.article == "alpha/hubby" for h in res.hits))
        res2 = self.q(seeds=1, depth=2, limit=50, include_hubs=True)
        self.assertTrue(any(h.article == "alpha/shared" for h in res2.hits))

    def test_depth_two_reaches_further_than_one(self):
        d1 = set(self.ids(self.q(seeds=1, depth=1, limit=50, include_hubs=True)))
        d2 = set(self.ids(self.q(seeds=1, depth=2, limit=50, include_hubs=True)))
        self.assertTrue(d1 < d2)

    def test_hit_text_is_gold_text_and_has_cites(self):  # FR-008, FR-018
        res = self.q(seeds=1, depth=0)
        h = res.hits[0]
        self.assertIn("### Chi tiết định nghĩa", h.text)
        self.assertEqual(h.cites, ["doc-a#s2"])
        self.assertEqual((h.topic, h.updated, h.heading), ("alpha", "2026-12-01", "Định nghĩa"))
        raw = (FIX / "gold/alpha/intro.md").read_text(encoding="utf-8")
        self.assertIn(h.text, raw)

    def test_max_chars_truncates_and_flags(self):
        res = self.q(seeds=1, depth=0, max_chars=200)
        self.assertFalse(res.hits[0].truncated)          # văn bản fixture ngắn hơn 200 ký tự
        self.assertEqual(res.hits[0].text_chars, len(res.hits[0].text))

    def test_no_entry_point(self):  # FR-012
        res = self.q("zzzz qqqq", params={"min_cos": 0.99})
        self.assertEqual(res.status, "no_entry_point")
        self.assertEqual(res.hits, [])
        self.assertTrue(res.notes)

    def test_diacritic_insensitive(self):  # FR-011
        a = self.q("định nghĩa thuật ngữ X là gì", seeds=3, depth=0)
        b = self.q("dinh nghia thuat ngu x la gi", seeds=3, depth=0)
        self.assertEqual(self.ids(a), self.ids(b))

    def test_deterministic(self):  # FR-009
        self.assertEqual(self.q(depth=2, include_hubs=True).to_dict(), self.q(depth=2, include_hubs=True).to_dict())

    def test_limit_respected(self):
        self.assertEqual(len(self.q(depth=2, limit=3).hits), 3)

    def test_results_sorted_by_score_then_id(self):
        res = self.q(depth=2, limit=50)
        keys = [(-h.score, h.section) for h in res.hits]
        self.assertEqual(keys, sorted(keys))

    def test_max_seeds_per_article(self):
        res = self.q(seeds=5, depth=0, params={**LOW, "max_seeds_per_article": 1, "min_cos": 0.0})
        arts = [h.article for h in res.hits]
        self.assertEqual(len(arts), len(set(arts)))

    def test_seeds_listed_with_both_rankings(self):
        res = self.q(seeds=2, depth=0)
        self.assertEqual(len(res.seeds), 2)
        top = res.seeds[0]
        self.assertEqual(top["section"], "alpha/intro#Định nghĩa")
        self.assertIsNotNone(top["fts_rank"])
        self.assertIsNotNone(top["cos"])
        self.assertGreater(top["rrf"], 0)

    def test_params_echoed_for_reproduction(self):
        res = self.q(seeds=2, depth=1, kind="definition")
        self.assertEqual((res.params["seeds"], res.params["depth"], res.params["kind"]), (2, 1, "definition"))
        self.assertEqual(res.params["blend_ppr"], R.DEFAULTS["blend_ppr"])
        self.assertEqual(res.model, "fake")

    def test_invalid_params_raise(self):  # FR-010
        with self.assertRaises(ValueError):
            self.q(seeds=0)
        with self.assertRaises(ValueError):
            self.q(kind="bogus")

    def test_retrieve_writes_nothing(self):
        before = helpers.tree_sha(FIX)
        self.q(depth=2, include_hubs=True)
        self.assertEqual(helpers.tree_sha(FIX), before)

    def test_min_fts_filters_weak_keyword_matches(self):
        # "là" chỉ có trong một mô tả của fixture: với min_fts mặc định nó là điểm vào, với min_fts rất cao thì không.
        # (Mục đích của min_fts: các từ quá phổ biến có điểm BM25 gần 0 không được nhận làm điểm vào.)
        loose = self.q("là", params={"min_cos": 0.99})
        self.assertEqual(loose.status, "ok")
        strict = self.q("là", params={"min_cos": 0.99, "min_fts": 100.0})
        self.assertEqual(strict.status, "no_entry_point")


class TestStoreProblems(unittest.TestCase):
    def test_missing_vectors_names_build(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "k.db"
            make_db(db, FIX, with_vectors=False)
            con = store.open_db(db)
            with self.assertRaises(store.StoreError) as cm:
                R.retrieve(con, FIX, Q1, embedder=helpers.FakeEmbedder())
            con.close()
        self.assertIn("build --apply", str(cm.exception))

    def test_partial_vectors_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "k.db"
            make_db(db, FIX)
            con = store.open_db(db)
            with con:
                con.execute("DELETE FROM vectors WHERE section_id = 'alpha/guide#Kết'")
            with self.assertRaises(store.StoreError) as cm:
                R.retrieve(con, FIX, Q1, embedder=helpers.FakeEmbedder())
            con.close()
        self.assertIn("1 section chưa có vector", str(cm.exception))

    def test_dimension_mismatch_rejected(self):
        class Other(helpers.FakeEmbedder):
            dim = 32
        with tempfile.TemporaryDirectory() as td:
            db = Path(td) / "k.db"
            make_db(db, FIX)
            con = store.open_db(db)
            with self.assertRaises(store.StoreError):
                R.retrieve(con, FIX, Q1, embedder=Other())
            con.close()


class TestStaleAndMovedHeading(unittest.TestCase):
    def test_stale_lists_changed_articles(self):  # FR-014
        with helpers.TempVault() as v:
            v.copy(FIX / "gold", "gold")
            v.copy(FIX / "silver", "silver")
            db = Path(v.root) / "k.db"
            make_db(db, v.root)
            p = v.root / "gold/alpha/guide.md"
            p.write_text(p.read_text(encoding="utf-8").replace("updated: 2026-12-02", "updated: 2026-12-09"),
                         encoding="utf-8", newline="\n")
            con = store.open_db(db)
            res = R.retrieve(con, v.root, Q1, embedder=helpers.FakeEmbedder(), params=dict(LOW))
            con.close()
        self.assertEqual(res.stale, ["alpha/guide"])

    def test_moved_heading_gives_note_and_empty_text(self):
        with helpers.TempVault() as v:
            v.copy(FIX / "gold", "gold")
            v.copy(FIX / "silver", "silver")
            db = Path(v.root) / "k.db"
            make_db(db, v.root)
            p = v.root / "gold/alpha/intro.md"
            raw = p.read_text(encoding="utf-8")
            p.write_text(raw.replace("# Giới thiệu hệ thống\n", "# Giới thiệu hệ thống\n\n\n"), encoding="utf-8", newline="\n")
            con = store.open_db(db)
            res = R.retrieve(con, v.root, Q1, embedder=helpers.FakeEmbedder(), seeds=1, depth=0, params=dict(LOW))
            con.close()
        self.assertEqual(res.hits[0].text, "")
        self.assertTrue(any("không đọc được nội dung" in n for n in res.notes))


class TestCosines(Base):
    def test_numpy_and_pure_python_agree(self):
        con = store.open_db(self.db)
        idx = R.Index(con, "fake")
        con.close()
        qv = R._unit(self.emb.embed([Q1], "query")[0])
        fast = idx.cosines(qv)
        idx._mat = None  # ép đường Python thuần
        slow = idx.cosines(qv)
        self.assertEqual(set(fast), set(slow))
        for k in fast:
            self.assertAlmostEqual(fast[k], slow[k], places=9)


class TestIndexReuse(Base):
    def test_index_reused_without_reload(self):
        con = store.open_db(self.db)
        idx = R.Index(con, "fake")
        a = R.retrieve(con, FIX, Q1, embedder=self.emb, index=idx, params=dict(LOW))
        b = R.retrieve(con, FIX, Q1, embedder=self.emb, index=idx, params=dict(LOW))
        con.close()
        self.assertEqual(a.to_dict(), b.to_dict())


class TestGlobalStrategy(Base):
    def test_global_runs_and_is_deterministic(self):
        a = self.q(strategy="global", limit=8)
        b = self.q(strategy="global", limit=8)
        self.assertEqual(a.status, "ok")
        self.assertEqual(self.ids(a), self.ids(b))
        self.assertEqual(a.params["strategy"], "global")

    def test_global_adds_article_summary_hits(self):
        res = self.q(strategy="global", limit=8, trace=True)
        kinds = [s.get("kind") for h in res.hits for s in h.path]
        self.assertIn("SUMMARY", kinds)
        self.assertTrue(res.trace.get("global_added"))

    def test_global_respects_global_top_zero(self):
        res = self.q(strategy="global", limit=8, params={"global_top": 0})
        kinds = [s.get("kind") for h in res.hits for s in h.path]
        self.assertNotIn("SUMMARY", kinds)

    def test_summaries_cắt_theo_ranh_giới_heading(self):
        # 2026-12-11: summary = tiêu đề + đúng đoạn tóm tắt (dừng trước ## đầu tiên), bỏ mốc ^[…]
        con = store.open_db(self.db)
        idx = R.Index(con, "fake")
        sums = R._article_summaries(FIX, idx)
        con.close()
        self.assertTrue(sums)
        for s in sums.values():
            self.assertNotIn("## ", s)
            self.assertNotIn("^[", s)
        # mỗi summary bắt đầu bằng tiêu đề bài tương ứng (kết thúc bằng dấu chấm)
        first = next(iter(sums.values()))
        self.assertIn(". ", first)

    def test_global_caches_summary_vectors(self):
        # Bug bắt được ở tầng 3 của spec 003: vector tóm tắt bị nhúng lại mỗi lần gọi global
        # (~266 bài → ~13 s mỗi request). Dùng chung Index như app thật: lần thứ hai không
        # được nhúng lại các tóm tắt (passage).
        con = store.open_db(self.db)
        idx = R.Index(con, "fake")

        class _KindCount(helpers.FakeEmbedder):
            def __init__(self):
                super().__init__()
                self.by_kind: dict[str, int] = {}

            def embed(self, texts, kind: str = "passage"):
                self.by_kind[kind] = self.by_kind.get(kind, 0) + len(texts)
                return super().embed(texts, kind)

        emb = _KindCount()
        R.retrieve(con, FIX, Q1, embedder=emb, index=idx, params=dict(LOW), strategy="global", limit=8)
        passage_first = emb.by_kind["passage"]
        a = R.retrieve(con, FIX, Q1, embedder=emb, index=idx, params=dict(LOW), strategy="global", limit=8)
        b = R.retrieve(con, FIX, Q1, embedder=emb, index=idx, params=dict(LOW), strategy="global", limit=8)
        con.close()
        # sau lần đầu, các tóm tắt không được nhúng lại: passage giữ nguyên
        self.assertEqual(emb.by_kind["passage"], passage_first)
        self.assertIsNotNone(getattr(idx, "_sum_vecs", None))
        self.assertEqual(idx._sum_vecs[0], "fake")
        # kết quả vẫn đúng và tất định
        self.assertEqual(a.status, "ok")
        self.assertEqual([h.section for h in a.hits], [h.section for h in b.hits])


if __name__ == "__main__":
    unittest.main()
