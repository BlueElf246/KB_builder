"""Tầng 1 cho spec 005 (T006): mỗi section gold biết section cha theo cấp heading (H2 > H3 > H4)."""
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  (nạp sys.path tools/)
from kblib import graph as G

ARTICLE = """---
topic: alpha
sources: [doc-a#s1]
updated: 2026-12-10
---

# Tổng quan

Đoạn mở đầu bài.

## Xử lý dữ liệu đổi

Giới thiệu mục.

### Auto CDC

Chi tiết Auto CDC.

#### SCD Type 2

Chi tiết SCD2.

### Expectations

Chi tiết expectations.

## Triển khai

Mục triển khai không có con.
"""


class TestParentByLevel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._td = tempfile.TemporaryDirectory()
        root = Path(cls._td.name)
        (root / "gold" / "alpha").mkdir(parents=True)
        (root / "gold" / "alpha" / "bai.md").write_text(ARTICLE, encoding="utf-8")
        (root / "bronze").mkdir()
        (root / "silver").mkdir()
        cls.g = G.build(root)

    @classmethod
    def tearDownClass(cls):
        cls._td.cleanup()

    def parent_of(self, title):
        sid = f"alpha/bai#{title}"
        return self.g.sections[sid].parent_id

    def test_h3_có_cha_là_h2_gần_nhất(self):
        self.assertEqual(self.parent_of("Auto CDC"), "alpha/bai#Xử lý dữ liệu đổi")
        self.assertEqual(self.parent_of("Expectations"), "alpha/bai#Xử lý dữ liệu đổi")

    def test_h4_có_cha_là_h3_gần_nhất(self):
        self.assertEqual(self.parent_of("SCD Type 2"), "alpha/bai#Auto CDC")

    def test_h2_không_có_cha_trong_bài(self):
        self.assertEqual(self.parent_of("Xử lý dữ liệu đổi"), "")
        self.assertEqual(self.parent_of("Triển khai"), "")

    def test_cha_không_bao_giờ_là_chính_nó_hoặc_cấp_bằng_nhau(self):
        for sid, sec in self.g.sections.items():
            if sec.parent_id:
                self.assertLess(self.g.sections[sec.parent_id].level, sec.level, sid)

    def test_tất_định(self):
        g2 = G.build(self._td_root())
        self.assertEqual({k: v.parent_id for k, v in self.g.sections.items()},
                         {k: v.parent_id for k, v in g2.sections.items()})

    def _td_root(self):
        return Path(self._td.name)


if __name__ == "__main__":
    unittest.main()
