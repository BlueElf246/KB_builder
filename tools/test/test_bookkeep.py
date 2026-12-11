"""US4: bookkeep điền ô gold + dòng index; changed liệt kê bài nhà (T034–T036, C11, C14, C16)."""
import unittest

import helpers
from helpers import TempVault, fixture
from kblib import silver as S
from test_compile_cli import run, run_json


class TestBookkeep(unittest.TestCase):
    def setUp(self):
        self.v = TempVault().__enter__()
        self.v.copy(fixture("bookkeep"), ".")
        self.sil = self.v.root / "silver" / "t" / "ten.md"

    def tearDown(self):
        self.v.__exit__(None, None, None)

    def test_fill_gold_cells(self):  # C14, data-model.md SilverRow.gold
        rc, out = run(self.v.root, "bookkeep", "--apply")
        idx = S.read(self.sil)
        self.assertEqual(idx.row("s1").gold, "[[a#Phần đầu]]")
        self.assertEqual(idx.row("s4").gold, "[[a#Phần giữa]]")
        self.assertEqual(idx.row("s9").gold, "[[b#Phần sau]]")
        self.assertEqual(idx.row("s10").gold, "skip: phụ lục")         # không đụng ô skip

    def test_double_claim_not_filled(self):  # C11
        rc, out = run(self.v.root, "bookkeep", "--apply")
        self.assertEqual(rc, 1)
        self.assertIn("ten#s5 được 2 bài nhận", out)
        self.assertEqual(S.read(self.sil).row("s5").gold, "")

    def test_index_row_added(self):
        run(self.v.root, "bookkeep", "--apply")
        idx = (self.v.root / "gold" / "t" / "_index.md").read_text(encoding="utf-8")
        self.assertIn("- [[b]] — Bài B gom các mục sau.", idx)
        self.assertEqual(idx.count("[[a]]"), 1)

    def test_dry_run(self):
        before = helpers.tree_sha(self.v.root)
        run(self.v.root, "bookkeep")
        self.assertEqual(before, helpers.tree_sha(self.v.root))

    def test_idempotent(self):
        run(self.v.root, "bookkeep", "--apply")
        before = helpers.tree_sha(self.v.root)
        run(self.v.root, "bookkeep", "--apply")
        self.assertEqual(before, helpers.tree_sha(self.v.root))


class TestChanged(unittest.TestCase):
    def test_changed_section_lists_home_article(self):  # C16, nightly 2026-11-20
        with TempVault() as v:
            v.copy(fixture("bookkeep"), ".")
            rc, out = run(v.root, "state", "--init", "--apply")
            self.assertEqual(rc, 0, out)
            _, rows = run_json(v.root, "changed")
            self.assertEqual(rows, [])
            b = v.root / "bronze" / "ten.md"
            b.write_text(b.read_text(encoding="utf-8").replace("Nội dung mục 8.", "Nội dung mục 8 đã sửa."),
                         encoding="utf-8")
            _, rows = run_json(v.root, "changed")
            self.assertEqual([(r["sid"], r["kind"], r["home"]) for r in rows], [("s8", "changed", ["t/b"])])

    def test_parser_version_mismatch(self):  # data-model.md StateFile.parser_version
        with TempVault() as v:
            v.copy(fixture("bookkeep"), ".")
            run(v.root, "state", "--init", "--apply")
            p = v.root / "silver" / "_state" / "ten.json"
            p.write_text(p.read_text(encoding="utf-8").replace('"parser_version": 1', '"parser_version": 0'),
                         encoding="utf-8")
            _, out = run(v.root, "changed")
            self.assertIn("state --init", out)


if __name__ == "__main__":
    unittest.main()
