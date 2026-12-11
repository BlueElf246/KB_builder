"""Tầng 1 cho spec 006 (T013): tầng tóm tắt topic + bài cho `global`."""
import unittest

import helpers  # noqa: F401
from helpers import TempVault
from kblib import summaries


class TestSummaries(unittest.TestCase):
    def _vault(self):
        with TempVault() as v:
            v.write("gold/t/_index.md", "# Topic T\n\nTóm tắt topic.^[x#s1]\n\n## Bài viết\n- [[a]]")
            v.write("gold/t/a.md", "# Bài A\n\nNội dung bài A.\n\n## Mục\nn")
            v.write("gold/u/_index.md", "# Topic U\n\nTóm tắt U.\n")
            v.write("gold/u/b.md", "# Bài B\n\nNội dung bài B.\n")
            return summaries.build(v.root)

    def test_build(self):
        layer = self._vault()
        topics = [e for e in layer if e.level == "topic"]
        arts = [e for e in layer if e.level == "article"]
        self.assertEqual({e.key for e in topics}, {"t", "u"})
        self.assertEqual({e.key for e in arts}, {"t/a", "u/b"})
        t = next(e for e in topics if e.key == "t")
        self.assertEqual(t.articles, ["t/a"])
        self.assertIn("Tóm tắt topic.", t.text)
        self.assertNotIn("## ", t.text)
        self.assertNotIn("^[", t.text)

    def test_lead_cuts_at_heading(self):
        s = summaries._lead("# Tiêu đề\n\nTóm tắt.^[a#s1]\n\n## Bài viết\n- x")
        self.assertEqual(s, "Tiêu đề. Tóm tắt.")

    def test_rank(self):
        layer = [summaries.LevelSummary("topic", "t", "topic text", ["t/a"]),
                 summaries.LevelSummary("article", "t/a", "article text", [])]
        vectors = {"t": [1.0, 0.0], "t/a": [0.0, 1.0]}
        self.assertEqual(summaries.rank(layer, [1.0, 0.0], vectors, top=1)[0][0].key, "t")
        self.assertEqual(summaries.rank(layer, [0.0, 1.0], vectors, top=1)[0][0].key, "t/a")

    def test_best_article(self):
        layer = [summaries.LevelSummary("topic", "t", "topic text", ["t/a", "t/b"]),
                 summaries.LevelSummary("article", "t/a", "a", []),
                 summaries.LevelSummary("article", "t/b", "b", [])]
        vectors = {"t/a": [1.0, 0.0], "t/b": [0.0, 1.0]}
        self.assertEqual(summaries.best_article(layer, "t", [0.0, 1.0], vectors).key, "t/b")
        self.assertIsNone(summaries.best_article(layer, "zz", [1.0, 0.0], vectors))

    def test_unique_keys(self):
        layer = self._vault()
        keys = [(e.level, e.key) for e in layer]
        self.assertEqual(len(keys), len(set(keys)))
        self.assertTrue(all(e.text.strip() for e in layer))


if __name__ == "__main__":
    unittest.main()
