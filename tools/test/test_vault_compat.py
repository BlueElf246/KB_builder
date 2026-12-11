"""SC-004: bộ tách chung khớp silver hiện có của vault (CHỈ ĐỌC vault thật)."""
import unittest
from pathlib import Path

import helpers
import kb_compile
from kblib import silver as S

# research.md R1 + R2 (+ R1b: trang dài không heading mà script cũ đặt là s0)
KNOWN_MISMATCH = {
    "lauren-tan-30-agents-overnight-prs",       # R1: p<N> bên trong heading
    "GORIC-2968", "GORIC-3378", "GORIC-3687", "NSC-4653",     # R2: khoảng dòng hở / thiếu đuôi
    "data-engineering-with-databricks",         # R2: thiếu dòng cuối
    "dbxdoc-attribute-based-access-control-in-unity-catalog",   # R1b
    "dbxdoc-common-patterns-for-managed-ingestion-pipelines",   # R1b
}


@unittest.skipUnless((helpers.VAULT / "silver").is_dir(), "không có vault thật")
class TestVaultCompat(unittest.TestCase):
    def test_parse_matches_existing_silver(self):
        ok, bad = 0, []
        for p in sorted((helpers.VAULT / "silver").rglob("*.md")):
            if p.name == "_topics.md" or "_state" in p.parts:
                continue
            idx = S.read(p)
            bp = helpers.VAULT / idx.meta.get("bronze", "")
            if not bp.is_file():
                continue
            layout, _ = kb_compile.compat(idx, bp.read_text(encoding="utf-8"))
            if layout == "mismatch":
                bad.append(idx.doc_id)
            else:
                ok += 1
        total = ok + len(bad)
        self.assertGreaterEqual(ok / total, 0.95, f"{ok}/{total}")
        self.assertLessEqual(set(bad), KNOWN_MISMATCH, f"lệch mới: {set(bad) - KNOWN_MISMATCH}")


if __name__ == "__main__":
    unittest.main()
