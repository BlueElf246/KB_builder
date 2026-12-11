"""US2: baseline chỉ được rút ngắn; lint không ghi file (T023, FR-013, FR-014)."""
import json
import unittest

import helpers
from helpers import TempVault, fixture
from test_audit_rules import audit


class TestBaseline(unittest.TestCase):
    def setUp(self):
        self.v = TempVault().__enter__()
        self.v.copy(fixture("lint"), ".")
        self.b = self.v.root / "kb_baseline.json"

    def tearDown(self):
        self.v.__exit__(None, None, None)

    def test_without_baseline_exit_0(self):
        rc, _, _ = audit(self.v.root)
        self.assertEqual(rc, 0)

    def test_init_then_clean(self):
        rc, out, _ = audit(self.v.root, "--baseline", str(self.b), "--init-baseline")
        self.assertEqual(rc, 0, out)
        keys = json.loads(self.b.read_text(encoding="utf-8"))["keys"]   # Baseline.keys
        self.assertEqual(set(keys), {"C4", "C6", "C7", "C8", "C15", "C18"})
        rc, out, _ = audit(self.v.root, "--baseline", str(self.b))
        self.assertEqual(rc, 0, out)
        self.assertIn("0 vi phạm mới", out)

    def test_init_refuses_existing(self):
        audit(self.v.root, "--baseline", str(self.b), "--init-baseline")
        rc, _, err = audit(self.v.root, "--baseline", str(self.b), "--init-baseline")
        self.assertEqual(rc, 1)
        self.assertIn("từ chối", err)

    def test_new_violation_fails_and_update_refused(self):
        audit(self.v.root, "--baseline", str(self.b), "--init-baseline")
        before = self.b.read_text(encoding="utf-8")
        self.v.write("gold/t/b.md", "---\ntopic: t\nsources: []\nupdated: 2026-12-01\n---\n# b\n\n## X\n"
                                     "[y](notes.md)\n\n## Liên kết\n")
        rc, out, _ = audit(self.v.root, "--baseline", str(self.b))
        self.assertEqual(rc, 1)
        self.assertIn("C15", out)
        rc, _, err = audit(self.v.root, "--baseline", str(self.b), "--update-baseline")
        self.assertEqual(rc, 1)
        self.assertIn("chỉ được rút ngắn", err)
        self.assertEqual(before, self.b.read_text(encoding="utf-8"))

    def test_update_accepts_fix(self):
        audit(self.v.root, "--baseline", str(self.b), "--init-baseline")
        a = self.v.root / "gold" / "t" / "a.md"
        a.write_text(a.read_text(encoding="utf-8").replace("[data-model.md](../data-model.md#x)", "x")
                     + "\n## Liên kết\n", encoding="utf-8")
        rc, out, _ = audit(self.v.root, "--baseline", str(self.b), "--update-baseline")
        self.assertEqual(rc, 0, out)
        keys = json.loads(self.b.read_text(encoding="utf-8"))["keys"]
        self.assertNotIn("C15", keys)
        self.assertNotIn("C18", keys)

    def test_changed_filter(self):
        audit(self.v.root, "--baseline", str(self.b), "--init-baseline")
        self.v.write("gold/t/c.md", "---\ntopic: t\nsources: []\nupdated: 2026-12-01\n---\n# c\n")
        rc, out, _ = audit(self.v.root, "--baseline", str(self.b), "--changed", str(self.v.root / "gold/t/a.md"))
        self.assertEqual(rc, 0, out)                     # vi phạm mới của c.md bị lọc ra
        rc, out, _ = audit(self.v.root, "--baseline", str(self.b), "--changed", str(self.v.root / "gold/t/c.md"))
        self.assertEqual(rc, 1)
        self.assertIn("C18", out)

    def test_read_only(self):  # FR-014
        audit(self.v.root, "--baseline", str(self.b), "--init-baseline")
        before = helpers.tree_sha(self.v.root)
        audit(self.v.root, "--baseline", str(self.b))
        audit(self.v.root, "--json")
        self.assertEqual(before, helpers.tree_sha(self.v.root))


if __name__ == "__main__":
    unittest.main()
