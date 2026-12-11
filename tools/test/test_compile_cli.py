import contextlib
import io
import json
import os
import unittest

import helpers
from helpers import TempVault, fixture
import kb_compile


def run(root, *argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = kb_compile.main(["--root", str(root), "--today", "2026-12-01", *argv])
    return rc, buf.getvalue()


def run_json(root, *argv):
    rc, out = run(root, *argv, "--json")
    return rc, json.loads(out)


class TestPendingAndSilver(unittest.TestCase):
    def test_new_doc_flow_and_idempotent(self):  # FR-001, FR-008, FR-010
        with TempVault() as v:
            v.copy(fixture("new_doc", "bronze"), "bronze")
            rc, rows = run_json(v.root, "pending")
            self.assertEqual(rows[0]["status"], "NEW")
            # thiếu --topic: không ghi gì
            rc, _ = run(v.root, "silver", "--apply")
            self.assertEqual(rc, 1)
            self.assertFalse(any((v.root / "silver").rglob("*.md")))
            before = helpers.tree_sha(v.root / "bronze")
            rc, out = run(v.root, "silver", "--topic", "knowledge-graphs", "--apply")
            self.assertEqual(rc, 0, out)
            sil = v.root / "silver" / "knowledge-graphs" / "practical-graphrag.md"
            self.assertTrue(sil.exists())
            self.assertTrue((v.root / "silver" / "_state" / "practical-graphrag.json").exists())
            # lần hai: không còn gì để làm (FR-010)
            rc, out = run(v.root, "silver", "--topic", "knowledge-graphs", "--apply")
            self.assertIn("0 thay đổi", out)
            rc, rows = run_json(v.root, "pending")
            self.assertEqual(rows, [])
            self.assertEqual(before, helpers.tree_sha(v.root / "bronze"))  # C1, SC-007

    def test_dry_run_writes_nothing(self):  # R5
        with TempVault() as v:
            v.copy(fixture("new_doc", "bronze"), "bronze")
            before = helpers.tree_sha(v.root)
            run(v.root, "silver", "--topic", "t")
            self.assertEqual(before, helpers.tree_sha(v.root))

    def test_empty_bronze_refused(self):  # C4, FR-009
        with TempVault() as v:
            v.copy(fixture("empty_bronze", "bronze"), "bronze")
            _, rows = run_json(v.root, "pending")
            self.assertEqual(rows[0]["status"], "EMPTY")
            rc, _ = run(v.root, "silver", "--topic", "t", "--apply")
            self.assertEqual(rc, 1)
            self.assertFalse(any((v.root / "silver").rglob("*.md")))

    def test_nsc4653_tail_line_covered_after_refresh(self):  # C6, nightly 2026-11-25
        with TempVault() as v:
            v.copy(fixture("nsc4653_tail", "bronze"), "bronze")
            v.copy(fixture("nsc4653_tail", "silver"), "silver")
            _, rows = run_json(v.root, "pending")
            self.assertEqual(rows[0]["status"], "CHANGED")
            rc, _ = run(v.root, "silver", "--apply")
            self.assertEqual(rc, 0)
            from kblib import silver as S
            idx = S.read(v.root / "silver" / "drd-fpt-retail" / "NSC-4653.md")
            last_line = len((v.root / "bronze" / "NSC-4653 yêu cầu audit.md").read_text(encoding="utf-8")
                            .rstrip("\n").split("\n"))
            self.assertEqual(idx.row("s2").span[1], last_line)
            self.assertEqual(idx.row("s1").gold, "[[a#Yêu cầu]]")       # ô gold giữ nguyên khi merge
            self.assertTrue(idx.row("s2").description.startswith("⚠ changed"))


class TestSupersede(unittest.TestCase):
    def test_versions_moved_only_after_latest_compiled(self):  # C1, C3, C9, FR-003
        with TempVault() as v:
            v.copy(fixture("versions", "bronze"), "bronze")
            v.copy(fixture("versions", "silver"), "silver")
            b = v.root / "bronze"
            os.utime(b / "DRD GORIC-3687 Workspace 2.md", (1_700_000_000, 1_700_000_000))
            os.utime(b / "DRD GORIC-3687 Workspace 3.md", (1_700_000_500, 1_700_000_500))
            _, out = run(v.root, "supersede", "--apply")
            self.assertIn("WAIT", out)                       # bản mới nhất chưa có silver
            self.assertTrue((b / "DRD GORIC-3687 Workspace.md").exists())
            run(v.root, "silver", "--apply")                 # refresh 3687, 3378 theo bản mới nhất
            _, out = run(v.root, "supersede", "--apply")
            sup = b / "_superseded" / "GORIC-3687"
            self.assertEqual(sorted(p.name for p in sup.iterdir()),
                             ["DRD GORIC-3687 Workspace 1.md", "DRD GORIC-3687 Workspace 2.md",
                              "DRD GORIC-3687 Workspace.md"])
            self.assertTrue((b / "_superseded" / "GORIC-3378" / "DRD GORIC-3378 Workspace.md").exists())
            self.assertTrue((b / "All Code Is Slop talk.md").exists())   # không bị coi là phiên bản
            from kblib import silver as S
            idx = S.read(v.root / "silver" / "drd-fpt-retail" / "GORIC-3687.md")
            self.assertEqual(len(idx.superseded), 3)
            self.assertEqual(idx.meta["bronze"], "bronze/DRD GORIC-3687 Workspace 3.md")
            _, rows = run_json(v.root, "pending")
            self.assertEqual(rows, [])                       # không còn gì chờ, kể cả bản cũ


if __name__ == "__main__":
    unittest.main()
