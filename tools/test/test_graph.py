import json
import os
import unittest

import helpers
from kblib import graph as G
from kblib.graph import ArticleNode, SectionNode

FIX = helpers.fixture("kbgraph")
EXP = json.loads((FIX / "expected.json").read_text(encoding="utf-8"))


def build_fixture(**kw):
    kw.setdefault("hub_degree", EXP["hub_degree"])
    return G.build(FIX, **kw)


class TestBuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g = build_fixture()

    def test_counts(self):  # FR-001
        r = self.g.report
        self.assertEqual(r["articles"], EXP["articles"])
        self.assertEqual(r["sections"], EXP["sections"])
        self.assertEqual(r["section_edges"], EXP["section_edges"])
        self.assertEqual(r["article_edges"], EXP["article_edges"])
        self.assertEqual(r["relations"], dict(sorted(EXP["section_edges_by_rel"].items())))

    def test_index_files_skipped(self):
        self.assertNotIn("alpha/_index", self.g.articles)

    def test_section_edges_keep_relation_names(self):  # FR-003
        rels = {e.rel for e in self.g.edges if e.kind == G.SECTION_REL}
        self.assertEqual(rels, {"DETAILS", "EXAMPLE_OF", "PREREQUISITE_OF", "CONTRASTS_WITH"})
        self.assertTrue(rels <= G.RELATIONS)
        e = next(e for e in self.g.edges if e.rel == "DETAILS")
        self.assertEqual((e.src, e.dst), ("alpha/intro#Định nghĩa", "alpha/intro#Tổng quan"))

    def test_section_edge_reason(self):
        e = next(e for e in self.g.edges if e.rel == "EXAMPLE_OF")
        self.assertEqual(e.reason, "ví dụ cho thuật ngữ X")

    def test_dropped_reasons(self):  # FR-003, FR-015
        self.assertEqual(self.g.report["dropped"], dict(sorted(EXP["dropped"].items())))
        by = {d.reason: d for d in self.g.dropped}
        self.assertEqual(by["bad_relation_name"].rel, "FOO_BAR")
        self.assertEqual(by["article_not_found"].to_id, "nonexistent")
        self.assertEqual(by["article_ambiguous"].to_id, "shared")
        self.assertEqual(by["endpoint_not_heading"].to_id, "Không có heading này")

    def test_article_edges_keep_reason(self):  # FR-004
        e = next(e for e in self.g.edges if (e.src, e.dst) == ("alpha/intro", "alpha/guide"))
        self.assertEqual(e.kind, G.ARTICLE_REL)
        self.assertEqual(e.rel, G.RELATED)
        self.assertEqual(e.reason, "hướng dẫn dùng hệ thống Alpha")
        self.assertTrue(all(e.reason for e in self.g.edges if e.kind == G.ARTICLE_REL))

    def test_hub_by_degree_and_flags(self):  # FR-005
        self.assertEqual(self.g.report["hubs"], EXP["hubs"])
        self.assertEqual(self.g.report["article_edges_hub"], EXP["article_edges_hub"])
        for e in self.g.edges:
            if e.kind == G.ARTICLE_REL:
                self.assertEqual(e.hub, "alpha/hubby" in (e.src, e.dst), e)
        self.assertEqual(self.g.articles["alpha/hubby"].article_degree, 5)
        self.assertEqual(self.g.articles["alpha/intro"].article_degree, 3)

    def test_hub_by_explicit_list(self):
        g = G.build(FIX, hub_degree=100, hubs=frozenset({"alpha/guide"}))
        self.assertEqual(g.report["hubs"], ["alpha/guide"])

    def test_duplicate_heading_ids(self):
        for sid in EXP["duplicate_section_ids"]:
            self.assertIn(sid, self.g.sections)
        # link tới tiêu đề trùng trỏ vào heading đầu tiên
        e = next(e for e in self.g.edges if e.rel == "PREREQUISITE_OF")
        self.assertEqual(e.dst, "alpha/guide#Lặp")

    def test_two_cites_kept_and_desc_joined(self):
        s = self.g.sections[EXP["two_cites_section"]["id"]]
        self.assertEqual(s.cites, EXP["two_cites_section"]["cites"])
        self.assertEqual(s.desc, "Ví dụ thứ nhất về X Ví dụ thứ hai về X")

    def test_desc_empty_without_silver_row_or_todo(self):
        self.assertEqual(self.g.sections[EXP["empty_desc_section"]].desc, "")  # mô tả TODO bị bỏ
        self.assertEqual(self.g.sections["beta/nolinks#Chỉ có nội dung"].desc, "")  # silver không có hàng

    def test_no_article_edge_and_missing_lienket(self):
        self.assertEqual(self.g.report["no_article_edge"], EXP["no_article_edge"])

    def test_embed_text(self):
        s = self.g.sections["alpha/intro#Định nghĩa"]
        a = self.g.articles["alpha/intro"]
        # T034: thân bài ("Thuật ngữ X là đơn vị xử lý nhỏ nhất.") được nối sau mô tả silver
        self.assertEqual(G.embed_text(s, a),
                         "Giới thiệu hệ thống - Định nghĩa. Định nghĩa thuật ngữ X là đơn vị nhỏ nhất "
                         "Thuật ngữ X là đơn vị xử lý nhỏ nhất.")
        s2 = self.g.sections[EXP["empty_desc_section"]]
        self.assertEqual(G.embed_text(s2, a), "Giới thiệu hệ thống - Mở rộng. Phần mở rộng.")

    def test_body_lead(self):
        # T034: body_lead gộm khoảng trắng, không lấy dòng heading, cắt ở BODY_STORE
        self.assertEqual(G._body_lead("H\nA\nB\nH2\nC", 1, 4), "A B")
        dài = "x" * (G.BODY_STORE + 50)
        self.assertEqual(len(G._body_lead("H\n" + dài + "\nH2\nC", 1, 3)), G.BODY_STORE)
        s = SectionNode("t#A", "t", "A", 2, 1, [], "", "y" * (G.BODY_CHARS + 10))
        self.assertEqual(G.embed_text(s, ArticleNode("t", "t", "Tiêu đề")),
                         "Tiêu đề - A. " + "y" * G.BODY_CHARS)

    def test_title_and_updated(self):
        a = self.g.articles["alpha/guide"]
        self.assertEqual((a.title, a.updated, a.topic), ("Hướng dẫn dùng hệ thống", "2026-12-02", "alpha"))


class TestNeighbors(unittest.TestCase):
    def setUp(self):
        self.g = build_fixture()

    def test_section_neighbors_both_directions(self):
        n = G.neighbors(self.g, "alpha/intro#Tổng quan")
        self.assertEqual([(o, d) for _, o, d in n], [("alpha/intro#Định nghĩa", "in")])

    def test_rel_filter_only_affects_section_edges(self):
        n = G.neighbors(self.g, "alpha/intro#Định nghĩa", rels=frozenset({"EXAMPLE_OF"}))
        self.assertEqual([e.rel for e, _, _ in n], ["EXAMPLE_OF"])

    def test_hub_edges_skipped_by_default(self):
        default = {o for _, o, _ in G.neighbors(self.g, "alpha/intro")}
        self.assertNotIn("alpha/hubby", default)
        with_hubs = {o for _, o, _ in G.neighbors(self.g, "alpha/intro", include_hubs=True)}
        self.assertIn("alpha/hubby", with_hubs)

    def test_deterministic_order(self):
        a = [(o, d) for _, o, d in G.neighbors(self.g, "alpha/intro", include_hubs=True)]
        b = [(o, d) for _, o, d in G.neighbors(build_fixture(), "alpha/intro", include_hubs=True)]
        self.assertEqual(a, b)


class TestRobustness(unittest.TestCase):
    def test_deterministic_rebuild(self):
        a, b = build_fixture(), build_fixture()
        self.assertEqual(a.report, b.report)
        self.assertEqual([e.key() for e in a.edges], [e.key() for e in b.edges])
        self.assertEqual(list(a.sections), list(b.sections))

    def test_unreadable_article_does_not_abort(self):
        with helpers.TempVault() as v:
            v.copy(FIX / "gold", "gold")
            v.copy(FIX / "silver", "silver")
            (v.root / "gold/alpha/broken.md").write_bytes(b"\xff\xfe\x00 not utf-8 \xc3\x28")
            g = G.build(v.root, hub_degree=3)
        self.assertEqual([u["article"] for u in g.report["unreadable"]], ["alpha/broken"])
        self.assertEqual(g.report["articles"], EXP["articles"])

    def test_build_does_not_write(self):  # FR-006, SC-006
        before = helpers.tree_sha(FIX)
        build_fixture()
        self.assertEqual(helpers.tree_sha(FIX), before)

    def test_missing_silver_dir_is_fine(self):
        with helpers.TempVault() as v:
            v.copy(FIX / "gold", "gold")
            g = G.build(v.root, hub_degree=3)
        self.assertTrue(all(s.desc == "" for s in g.sections.values()))


class TestStale(unittest.TestCase):
    def test_detects_updated_new_and_missing(self):  # FR-014
        with helpers.TempVault() as v:
            v.copy(FIX / "gold", "gold")
            v.copy(FIX / "silver", "silver")
            g = G.build(v.root, hub_degree=3)
            self.assertEqual(G.stale(g, v.root), [])
            p = v.root / "gold/alpha/guide.md"
            p.write_text(p.read_text(encoding="utf-8").replace("updated: 2026-12-02", "updated: 2026-12-09"),
                         encoding="utf-8", newline="\n")
            v.write("gold/alpha/fresh.md", "---\ntopic: alpha\nsources: []\nupdated: 2026-12-09\n---\n\n# Mới\n\n## A\nx\n")
            (v.root / "gold/beta/nolinks.md").unlink()
            self.assertEqual(G.stale(g, v.root), ["alpha/fresh", "alpha/guide", "beta/nolinks"])

    def test_mtime_only_change_is_stale(self):
        with helpers.TempVault() as v:
            v.copy(FIX / "gold", "gold")
            g = G.build(v.root, hub_degree=3)
            p = v.root / "gold/beta/compare.md"
            st = p.stat()
            os.utime(p, (st.st_atime, st.st_mtime + 100))
            self.assertEqual(G.stale(g, v.root), ["beta/compare"])


if __name__ == "__main__":
    unittest.main()
