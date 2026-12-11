import os
import unittest

import helpers
from helpers import TempVault, fixture
from kblib import versions as V
from kblib import silver as S


def silver_index(root):
    out = {}
    for p in (root / "silver").rglob("*.md"):
        si = S.read(p)
        m = si.meta
        out[si.doc_id] = {"bronze": m["bronze"], "source_url": m.get("source_url", ""),
                          "shas": {m["bronze_sha1"]}}
    return out


class TestVersions(unittest.TestCase):
    def setUp(self):
        self.v = TempVault().__enter__()
        self.v.copy(fixture("versions", "bronze"), "bronze")
        self.v.copy(fixture("versions", "silver"), "silver")
        b = self.v.root / "bronze"
        # GORIC-3687: bản 2 và 3 hoà `created` 2026-11-26 → bản 3 thắng nhờ mtime (nightly 2026-11-26)
        os.utime(b / "DRD GORIC-3687 Workspace 2.md", (1_700_000_000, 1_700_000_000))
        os.utime(b / "DRD GORIC-3687 Workspace 3.md", (1_700_000_500, 1_700_000_500))
        self.groups = {g.key: g for g in V.group_versions(V.live_bronze(self.v.root), silver_index(self.v.root))}

    def tearDown(self):
        self.v.__exit__(None, None, None)

    def test_tie_on_created_broken_by_mtime(self):  # C3
        g = self.groups["GORIC-3687"]
        self.assertEqual(g.latest.path.name, "DRD GORIC-3687 Workspace 3.md")
        self.assertEqual(len(g.older), 3)  # VersionGroup.older

    def test_confluence_url_forms_one_document(self):  # C3, nightly 2026-11-26
        g = self.groups["GORIC-3378"]
        self.assertEqual({m.path.name for m in g.members},
                         {"DRD GORIC-3378 Workspace.md", "DRD GORIC-3378 Workspace 1.md"})
        self.assertEqual(g.latest.path.name, "DRD GORIC-3378 Workspace 1.md")

    def test_same_video_different_doc_ids_not_grouped(self):
        self.assertEqual(len(self.groups["all-code-is-slop"].members), 1)
        self.assertEqual(len(self.groups["poteto-pyramid-slide"].members), 1)

    def test_superseded_target_collision(self):
        p = self.v.root / "bronze" / "DRD GORIC-3687 Workspace.md"
        d = self.v.root / "bronze" / "_superseded" / "GORIC-3687"
        d.mkdir(parents=True)
        (d / p.name).write_text("x")
        self.assertEqual(V.superseded_target(self.v.root, "GORIC-3687", p).name, "DRD GORIC-3687 Workspace (2).md")

    def test_move_dry_run_touches_nothing(self):  # C1
        before = helpers.tree_sha(self.v.root)
        mv = V.move_superseded(self.v.root, self.v.root / "bronze" / "DRD GORIC-3687 Workspace.md", "GORIC-3687")
        self.assertFalse(mv.applied)
        self.assertEqual(before, helpers.tree_sha(self.v.root))

    def test_move_apply_keeps_bytes(self):  # C1
        src = self.v.root / "bronze" / "DRD GORIC-3687 Workspace.md"
        data = src.read_bytes()
        mv = V.move_superseded(self.v.root, src, "GORIC-3687", apply=True)
        self.assertFalse(src.exists())
        self.assertEqual(mv.dst.read_bytes(), data)
        self.assertEqual(mv.dst.parent.name, "GORIC-3687")

    def test_move_refuses_outside_bronze(self):  # C1
        p = self.v.write("silver/x.md", "x")
        with self.assertRaises(ValueError):
            V.move_superseded(self.v.root, p, "x")
        a = self.v.write("bronze/attachments/a.md", "x")
        with self.assertRaises(ValueError):
            V.move_superseded(self.v.root, a, "x")


if __name__ == "__main__":
    unittest.main()
