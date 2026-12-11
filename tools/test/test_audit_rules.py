"""US2: mỗi lỗi cơ học trong fixture lint/ cho đúng một vi phạm (T021, T022)."""
import contextlib
import io
import json
import unittest

import helpers
from helpers import TempVault, fixture
import kb_audit


def audit(root, *argv):
    buf, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
        rc = kb_audit.main(["--root", str(root), "--since", "2026-12-01", *argv])
    return rc, buf.getvalue(), err.getvalue()


def findings(root):
    rc, out, _ = audit(root, "--json")
    return json.loads(out)["findings"]


class TestRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v = TempVault().__enter__()
        cls.v.copy(fixture("lint"), ".")
        cls.F = findings(cls.v.root)

    @classmethod
    def tearDownClass(cls):
        cls.v.__exit__(None, None, None)

    def one(self, rule):
        self.assertEqual(len(self.F[rule]), 1, self.F[rule])
        f = self.F[rule][0]
        # data-model.md Finding: rule, file, line (có thể None), key không chứa số dòng, severity = fail
        self.assertEqual(f["rule"], rule)
        self.assertEqual(f["severity"], "fail")
        self.assertTrue(f["message"])
        self.assertNotRegex(f["key"], r"\|L?\d+$")
        return f

    def test_C4_empty_bronze(self):
        self.assertIn("rỗng.md", self.one("C4")["file"])

    def test_C6_tail_not_covered(self):  # nightly 2026-11-25 NSC-4653
        f = self.one("C6")
        self.assertIn("L11", f["message"])
        self.assertIn("kb_compile silver", f["message"])

    def test_C7_doc_type(self):  # nightly 2026-11-25 doc_type: design
        self.assertIn("design", self.one("C7")["message"])

    def test_C8_long_and_heading(self):
        self.assertEqual(len(self.F["C8"]), 2)
        msgs = " ".join(f["message"] for f in self.F["C8"])
        self.assertIn("4 câu", msgs)
        self.assertIn("lặp lại heading", msgs)

    def test_C15_relative_link(self):  # nightly 2026-11-27, 25 link tương đối
        f = self.one("C15")
        self.assertIsNotNone(f["line"])
        self.assertIn("../data-model.md", f["message"])

    def test_C18_missing_lienket_but_not_index(self):
        self.assertEqual(self.one("C18")["file"], "gold/t/a.md")

    def test_sentence_counter_ignores_initials(self):
        self.assertEqual(kb_audit.sentences("Defines a data product (D. J. Patil) and lists three questions."), 1)
        self.assertEqual(kb_audit.sentences("Version 1.4 adds X. Table columns: A, B."), 2)
        self.assertEqual(kb_audit.sentences("Use ALTER TABLE ... ADD COLUMNS to add columns. Contains code sql."), 2)


if __name__ == "__main__":
    unittest.main()
