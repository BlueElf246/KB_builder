"""Tầng 1 cho spec 006 (T006): query processor — phân loại độ rộng, chọn `strategy`; không tự đặt `kind`."""
import unittest

import helpers  # noqa: F401  (nạp sys.path tools/)
from kblib import query


class TestQuery(unittest.TestCase):
    def test_broad_global(self):
        p = query.classify("Toàn bộ các retriever trong GraphRAG và khi nào dùng cái nào?")
        self.assertEqual(p.scope, "broad")
        self.assertEqual(p.strategy, "global")
        self.assertIsNone(p.kind)

    def test_broad_tong_quan(self):
        p = query.classify("Tổng quan kiến trúc data platform cho senior cần những gì?")
        self.assertEqual((p.scope, p.strategy), ("broad", "global"))

    def test_specific_default_and_kind_none(self):
        # Câu có "là gì" nhưng query processor KHÔNG tự đặt kind (tránh lọc cạnh làm mất heading)
        p = query.classify("Logic bảng lc_dw.fact_supplier_leadtime_level là gì?")
        self.assertEqual(p.scope, "specific")
        self.assertEqual(p.strategy, "default")
        self.assertIsNone(p.kind)

    def test_empty(self):
        p = query.classify("   ")
        self.assertEqual(p.scope, "specific")
        self.assertEqual(p.strategy, "default")
        self.assertIsNone(p.kind)
        self.assertEqual(p.tokens, [])

    def test_no_diacritics(self):
        p = query.classify("tinh nang moi")
        self.assertEqual(p.scope, "specific")
        self.assertIsNone(p.kind)

    def test_deterministic(self):
        q = "toàn bộ kiến trúc data platform"
        self.assertEqual(query.classify(q), query.classify(q))

    def test_merge_caller_strategy_wins(self):
        p = query.classify("Toàn bộ kiến trúc data platform")
        m = query.merge(p, strategy="default")
        self.assertEqual(m.strategy, "default")
        self.assertEqual(m.source, "caller")

    def test_merge_caller_kind_wins(self):
        # Người gọi vẫn truyền kind được; query processor không tự đặt
        p = query.classify("Logic bảng level là gì?")
        m = query.merge(p, kind="definition")
        self.assertEqual(m.kind, "definition")
        self.assertEqual(m.strategy, p.strategy)
        self.assertEqual(m.source, "caller")

    def test_merge_none_keeps_auto(self):
        p = query.classify("Toàn bộ kiến trúc")
        self.assertEqual(query.merge(p), p)
        self.assertEqual(query.merge(p).source, "auto")

    def test_to_dict(self):
        d = query.classify("toàn bộ kiến trúc").to_dict()
        self.assertEqual(d["scope"], "broad")
        self.assertIn("strategy", d)
        self.assertIn("source", d)


if __name__ == "__main__":
    unittest.main()
