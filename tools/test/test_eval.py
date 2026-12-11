import io
import json
import tempfile
import unittest
from pathlib import Path

import helpers
import kb_graph
from kblib import evaluate as E, graph as G, retrieve as R, store

FIX = helpers.fixture("kbgraph")
LOW = {"min_cos": 0.1}


def vault_with_db():
    tv = helpers.TempVault()
    v = tv.__enter__()
    for d in ("gold", "silver", "serving"):
        v.copy(FIX / d, d)
    emb = helpers.FakeEmbedder()
    out, err = io.StringIO(), io.StringIO()
    code = kb_graph.main(["build", "--apply", "--hub-degree", "3"], vault=v.root, embedder_factory=lambda m: emb,
                         out=out, err=err)
    assert code == 0, err.getvalue()
    return tv, v.root, emb


def run(argv, root, emb):
    out, err = io.StringIO(), io.StringIO()
    code = kb_graph.main(argv, vault=root, embedder_factory=lambda m: emb, out=out, err=err)
    return code, out.getvalue(), err.getvalue()


class TestParsePages(unittest.TestCase):
    def test_question_and_refs_without_dates(self):
        pages = dict((p.page, p) for _, p in E.load_pages(FIX))
        p1 = pages["serving/page-one.md"]
        self.assertEqual(p1.question, "Định nghĩa của thuật ngữ X là gì?")
        self.assertEqual(p1.refs, [("alpha/intro", "Định nghĩa"), ("alpha/intro", "Tổng quan")])

    def test_index_skipped_and_split_by_name_order(self):
        pages = E.load_pages(FIX)
        self.assertEqual([p.page for _, p in pages], ["serving/page-one.md", "serving/page-two.md"])
        self.assertEqual([E.split_of(i) for i, _ in pages], ["tune", "holdout"])

    def test_bad_syntax_recorded(self):
        with helpers.TempVault() as v:
            v.write("serving/x.md", '---\nquestion: "q?"\nbased_on:\n  - khong-co-topic  (2026-01-01)\n'
                                    '  - a/b#H  (2026-01-01)\n---\n# q\n')
            (_, p), = E.load_pages(v.root)
        self.assertEqual(p.refs, [("a/b", "H")])
        self.assertEqual(p.bad_syntax, ["khong-co-topic"])

    def test_page_without_based_on_ignored(self):
        with helpers.TempVault() as v:
            v.write("serving/x.md", '---\nquestion: "q?"\n---\n# q\n')
            self.assertEqual(E.load_pages(v.root), [])


class TestClassify(unittest.TestCase):
    def res(self, status="ok", visited=(), pool=(), reach=None):
        r = R.Result(status, "q", {}, "m")
        r.trace = {"visited": list(visited), "pool": list(pool), "reach": reach or {}}
        return r

    def test_ranked_below_limit(self):
        self.assertEqual(E.classify_miss("a", self.res(visited=["a"], reach={"a": 1})), ("ranked_below_limit", True))

    def test_seed_cap(self):
        self.assertEqual(E.classify_miss("a", self.res(pool=["a"])), ("seed_cap", False))

    def test_beyond_depth(self):
        self.assertEqual(E.classify_miss("a", self.res(reach={"a": 4})), ("beyond_depth", True))

    def test_no_entry_point(self):
        self.assertEqual(E.classify_miss("a", self.res()), ("no_entry_point", False))
        self.assertEqual(E.classify_miss("a", self.res(status="no_entry_point")), ("no_entry_point", False))


class TestRunEval(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tv, cls.root, cls.emb = vault_with_db()

    @classmethod
    def tearDownClass(cls):
        cls.tv.__exit__(None, None, None)

    def rows(self, **kw):
        kw.setdefault("params", dict(LOW))
        kw.setdefault("retrieve_kw", {"strategy": "default"})   # test eval giữ strategy cũ
        con = store.open_db(kb_graph.db_path(self.root))
        try:
            return E.run_eval(con, self.root, self.emb, **kw)
        finally:
            con.close()

    def test_invalid_ref_not_in_denominator(self):
        r2 = {r.page: r for r in self.rows()}["serving/page-two.md"]
        self.assertEqual(r2.invalid_refs, ["alpha/guide#Không tồn tại"])
        self.assertEqual(r2.gold_set, ["alpha/guide#Bắt đầu"])
        self.assertIn(r2.recall, (0.0, 1.0))

    def test_recall_computed_and_missing_have_cause(self):
        r1 = {r.page: r for r in self.rows()}["serving/page-one.md"]
        self.assertEqual(r1.recall, 1.0)
        self.assertEqual(r1.missing, [])
        self.assertEqual(r1.recall_norm, 1.0)
        r1b = {r.page: r for r in self.rows(limit=1)}["serving/page-one.md"]
        self.assertEqual(r1b.recall, 0.5)
        self.assertEqual(r1b.recall_norm, 1.0)  # 1 tìm được / min(limit 1, 2 heading chuẩn)
        self.assertEqual(len(r1b.missing), 1)
        self.assertIn(r1b.missing[0]["cause"], E.CAUSES)

    def test_half_filter_and_page_filter(self):
        self.assertEqual([r.page for r in self.rows(half="tune")], ["serving/page-one.md"])
        self.assertEqual([r.page for r in self.rows(half="holdout")], ["serving/page-two.md"])
        self.assertEqual([r.page for r in self.rows(page="serving/page-two.md")], ["serving/page-two.md"])
        with self.assertRaises(ValueError):
            self.rows(page="serving/nope.md")
        with self.assertRaises(ValueError):
            self.rows(half="bogus")

    def test_summary(self):
        s = E.summarize(self.rows(limit=1))
        self.assertEqual(s["all"]["pages"], 2)
        self.assertIn("mean_recall_norm", s["all"])
        self.assertEqual(s["all"]["pages_below_30_norm"],
                         sum(1 for r in self.rows(limit=1) if r.recall_norm is not None and r.recall_norm < 0.3))
        self.assertEqual(s["invalid_refs"], 1)
        self.assertEqual(s["misses"], sum(s["causes"].values()))

    def test_deterministic(self):
        a = [r.__dict__ for r in self.rows()]
        b = [r.__dict__ for r in self.rows()]
        self.assertEqual(a, b)


class TestCli(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tv, cls.root, cls.emb = vault_with_db()

    @classmethod
    def tearDownClass(cls):
        cls.tv.__exit__(None, None, None)

    def test_eval_writes_report_never_serving(self):
        before = helpers.tree_sha(self.root / "serving")
        code, out, err = run(["eval", "--param", "min_cos=0.1"], self.root, self.emb)
        self.assertEqual(code, 0, err)
        self.assertEqual(helpers.tree_sha(self.root / "serving"), before)
        reports = list((self.root / "reports").glob("kbgraph-eval-*.md"))
        self.assertEqual(len(reports), 1)
        text = reports[0].read_text(encoding="utf-8")
        for part in ("serving/page-one.md", "## Trung bình", "## Nguyên nhân bỏ sót", "min_cos` = 0.1"):
            self.assertIn(part, text)
        self.assertIn("báo cáo:", out)

    def test_eval_json_writes_no_report(self):
        with helpers.TempVault() as v:
            for d in ("gold", "silver", "serving"):
                v.copy(FIX / d, d)
            run(["build", "--apply", "--hub-degree", "3"], v.root, self.emb)
            code, out, _ = run(["eval", "--json", "--half", "tune", "--param", "min_cos=0.1"], v.root, self.emb)
            self.assertEqual(code, 0)
            data = json.loads(out)
            self.assertEqual([r["page"] for r in data["rows"]], ["serving/page-one.md"])
            self.assertFalse((v.root / "reports").exists())

    def test_eval_bad_page_exit_2(self):
        code, _, _ = run(["eval", "--page", "../gold/x.md"], self.root, self.emb)
        self.assertEqual(code, 2)

    def test_check_serving_ok_and_violation(self):
        code, out, _ = run(["check-serving", "serving/page-one.md", "--param", "min_cos=0.1"], self.root, self.emb)
        self.assertEqual(code, 0, out)
        self.assertIn("0 không nằm trong kết quả", out)
        code, out, _ = run(["check-serving", "serving/page-two.md", "--limit", "1", "--param", "min_cos=0.1"],
                           self.root, self.emb)
        self.assertEqual(code, 1)
        self.assertIn("[missing]", out)

    def test_check_serving_ambiguous_and_unknown(self):
        with helpers.TempVault() as v:
            for d in ("gold", "silver"):
                v.copy(FIX / d, d)
            v.write("serving/amb.md", '---\nquestion: "Định nghĩa X?"\n---\n# q\n\n## Dựa trên\n'
                                      "- [[shared#Chung]] — slug trùng\n- [[intro#Không có]] — heading lạ\n"
                                      "- [[khong-co#A]] — bài lạ\n")
            run(["build", "--apply", "--hub-degree", "3"], v.root, self.emb)
            code, out, _ = run(["check-serving", "serving/amb.md", "--json", "--param", "min_cos=0.1"], v.root, self.emb)
        data = json.loads(out)
        self.assertEqual(code, 1)
        self.assertEqual([i["status"] for i in data["items"]], ["ambiguous", "unknown_heading", "unknown_article"])

    def test_check_serving_bad_path_exit_2(self):
        code, _, _ = run(["check-serving", "gold/alpha/intro.md"], self.root, self.emb)
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
