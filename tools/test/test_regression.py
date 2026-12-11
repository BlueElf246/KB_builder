"""SC-002: 9 lỗi thật trong reports/nightly-*.md, mỗi lỗi một test hồi quy (T039).

Mỗi test gọi lại đúng fixture của lỗi; docstring ghi lỗi + báo cáo đã phát hiện nó.
"""
import json
import os
import unittest

import helpers
from helpers import TempVault, fixture
from test_audit_rules import audit
from test_compile_cli import run, run_json


class TestRegression(unittest.TestCase):
    def test_01_nsc4653_tail_line(self):
        """NSC-4653: s24 dừng ở L196, mất L197 'Release mục tiêu…' (nightly 2026-11-25)."""
        with TempVault() as v:
            v.copy(fixture("nsc4653_tail"), ".")
            _, rows = run_json(v.root, "pending")
            self.assertEqual(rows[0]["status"], "CHANGED")
            run(v.root, "silver", "--apply")
            from kblib import silver as S
            idx = S.read(v.root / "silver/drd-fpt-retail/NSC-4653.md")
            n = len((v.root / "bronze/NSC-4653 yêu cầu audit.md").read_text(encoding="utf-8").rstrip("\n").split("\n"))
            self.assertEqual(idx.rows[-1].span[1], n)

    def test_02_doc_type_design(self):
        """`doc_type: design` không có trong danh sách (nightly 2026-11-25)."""
        with TempVault() as v:
            v.copy(fixture("lint"), ".")
            rc, out, _ = audit(v.root, "--json")
            self.assertIn("design", json.loads(out)["findings"]["C7"][0]["message"])

    def test_03_fode_s705_s706_description(self):
        """FoDE s705/s706 (tiểu sử tác giả, colophon) bị mô tả là index (nightly 2026-11-25)."""
        import verify_gold as VG
        import contextlib
        import io
        with TempVault() as v:
            v.copy(fixture("verify"), ".")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                VG.main(["--root", str(v.root), "--json"])
            self.assertEqual(len(json.loads(buf.getvalue())["desc_drift"]), 2)

    def test_04_relative_markdown_links(self):
        """25 link `](../data-model.md)` trong bài SDD không mở được (nightly 2026-11-27)."""
        with TempVault() as v:
            v.copy(fixture("lint"), ".")
            rc, out, _ = audit(v.root, "--json")
            self.assertEqual(len(json.loads(out)["findings"]["C15"]), 1)

    def test_05_confluence_url_forms(self):
        """GORIC-3378: viewpage.action?pageId= và /pages/N/ là một tài liệu (nightly 2026-11-26)."""
        from kblib import ids
        self.assertEqual(ids.source_key("https://c.x/pages/viewpage.action?pageId=341382952"),
                         ids.source_key("https://c.x/spaces/GOR/pages/341382952/DRD"))

    def test_06_created_tie_broken_by_mtime(self):
        """GORIC-3687: hai bản hoà `created` 2026-11-26, bản mtime mới hơn thắng (nightly 2026-11-26)."""
        from kblib import versions as V
        with TempVault() as v:
            v.copy(fixture("versions", "bronze"), "bronze")
            b = v.root / "bronze"
            os.utime(b / "DRD GORIC-3687 Workspace 2.md", (1_700_000_000, 1_700_000_000))
            os.utime(b / "DRD GORIC-3687 Workspace 3.md", (1_700_000_500, 1_700_000_500))
            files = [f for f in V.live_bronze(v.root) if "3687" in f.path.name]
            self.assertEqual(V.pick_latest(files).path.name, "DRD GORIC-3687 Workspace 3.md")

    def test_07_empty_bronze(self):
        """Bronze 0 byte nằm trong pending nhiều ngày (nightly 2026-11-30)."""
        with TempVault() as v:
            v.copy(fixture("empty_bronze"), ".")
            rc, _ = run(v.root, "silver", "--topic", "t", "--apply")
            self.assertEqual(rc, 1)
            self.assertFalse(any((v.root / "silver").rglob("*.md")))

    def test_08_three_parsers_agree(self):
        """Ba bộ tách heading lệch nhau: compile_dbx_docs không nhận `~~~` (đo 2026-12-01)."""
        import compile_dbx_docs
        import kb_audit
        from kblib.parse import parse
        p = fixture("three_parsers", "page.md")
        text = p.read_text(encoding="utf-8")
        k = [(s.id, s.title) for s in parse(text).sections]
        self.assertEqual(k, [("s1", "Một"), ("s2", "Hai"), ("s3", "Ba")])
        _, secs = compile_dbx_docs.parse(str(p))
        self.assertEqual([(s["sid"], s["title"]) for s in secs], k)
        heads = {h for h in kb_audit.headings_of(text)}
        self.assertEqual(heads, {kb_audit.norm_heading(t) for _, t in k})

    def test_09_changed_section_unknown(self):
        """Bronze đổi sha1 nhưng không biết section nào đổi, phải đọc lại cả file (nightly 2026-11-20)."""
        with TempVault() as v:
            v.copy(fixture("bookkeep"), ".")
            run(v.root, "state", "--init", "--apply")
            b = v.root / "bronze" / "ten.md"
            b.write_text(b.read_text(encoding="utf-8").replace("Nội dung mục 3.", "Mục 3 mới."), encoding="utf-8")
            _, rows = run_json(v.root, "changed")
            self.assertEqual([r["sid"] for r in rows], ["s3"])


if __name__ == "__main__":
    unittest.main()
