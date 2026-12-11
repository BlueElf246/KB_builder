import sqlite3
import unittest

import helpers
from kblib import textindex as ti


class TestNormalize(unittest.TestCase):
    def test_diacritics_and_case(self):
        self.assertEqual(ti.normalize("Vòng lặp 4 pha"), "vong lap 4 pha")
        self.assertEqual(ti.normalize("TINH NANG MOI"), "tinh nang moi")

    def test_d_stroke(self):
        self.assertEqual(ti.normalize("Định nghĩa Đầu vào"), "dinh nghia dau vao")

    def test_identifiers_split_on_punctuation(self):
        self.assertEqual(ti.tokens("lc_dw.dim_warehouse"), ["lc", "dw", "dim", "warehouse"])

    def test_tokens_empty(self):
        self.assertEqual(ti.tokens("  ... --- "), [])
        self.assertEqual(ti.tokens(""), [])

    def test_pure(self):
        self.assertEqual(ti.normalize("Spec Kit 1.4.5"), ti.normalize("Spec Kit 1.4.5"))
        self.assertEqual(ti.normalize("Spec Kit 1.4.5"), "spec kit 1 4 5")


class TestFtsQuery(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(":memory:")
        self.con.execute("CREATE VIRTUAL TABLE t USING fts5(x)")
        self.con.execute("INSERT INTO t(x) VALUES (?)", (ti.normalize("Vòng lặp 4 pha AND OR NEAR"),))

    def tearDown(self):
        self.con.close()

    def test_empty_when_no_tokens(self):
        self.assertEqual(ti.fts_query("  ?!  "), "")

    def test_special_characters_never_break_match(self):
        for ch in ['"', "*", "(", ")", ":", "^", "-", "'", "+", "{", "}", "~", "AND", "OR", "NOT", "NEAR", "a OR"]:
            q = ti.fts_query(f"vong {ch} lap")
            self.assertNotEqual(q, "", ch)
            self.con.execute("SELECT * FROM t WHERE t MATCH ?", (q,)).fetchall()  # không được ném lỗi

    def test_matches_without_diacritics(self):
        rows = self.con.execute("SELECT * FROM t WHERE t MATCH ?", (ti.fts_query("vòng lặp"),)).fetchall()
        self.assertEqual(len(rows), 1)

    def test_operator_words_are_plain_terms(self):
        q = ti.fts_query("near and or")
        self.assertEqual(q.count('"'), 6)
        self.assertEqual(len(self.con.execute("SELECT * FROM t WHERE t MATCH ?", (q,)).fetchall()), 1)


class TestFakeEmbedder(unittest.TestCase):
    def test_shared_tokens_closer(self):
        e = helpers.FakeEmbedder()
        a, b, c = e.embed(["a b c", "a b d", "x y z"])

        def dot(u, v):  # vector đã có độ dài 1 nên tích vô hướng = cosine
            return sum(x * y for x, y in zip(u, v))

        self.assertGreater(dot(a, b), dot(a, c))

    def test_deterministic_and_counted(self):
        e = helpers.FakeEmbedder()
        self.assertEqual(e.embed(["xin chao"]), e.embed(["xin chao"]))
        self.assertEqual((e.calls, e.texts), (2, 2))


if __name__ == "__main__":
    unittest.main()
