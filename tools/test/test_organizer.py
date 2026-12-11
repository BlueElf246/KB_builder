"""Tầng 1 cho spec 006 (T017): organizer — gộp trùng, đa dạng, đóng gói cha/con."""
import unittest

import helpers  # noqa: F401
from kblib import organizer
from kblib.retrieve import Hit, Result


def _hit(section, article, text, score, is_seed=False, parent=None):
    h = Hit(section, article, article.split("/")[0], section.split("#")[-1], "2026-12-11",
            score, 0.0, 0.0, is_seed, [], [], text)
    h.parent = parent or {}
    return h


def _res(hits):
    r = Result("ok", "q", {}, "m")
    r.hits = hits
    return r


class TestOrganizer(unittest.TestCase):
    def test_disabled_identical(self):
        r = _res([_hit("a#X", "a", "hello", 1.0)])
        out = organizer.organize(r, ".", enable=False)
        self.assertEqual([h.section for h in out.hits], ["a#X"])
        self.assertEqual(out.merged, [])

    def test_merge_same_section(self):
        r = _res([_hit("a#X", "a", "hello", 1.0), _hit("a#X", "a", "hello", 0.5)])
        out = organizer.organize(r, ".")
        self.assertEqual([h.section for h in out.hits], ["a#X"])
        self.assertEqual(out.merged[0].reason, "same_section")

    def test_merge_duplicate_text(self):
        r = _res([_hit("a#X", "a", "cùng nội dung", 1.0), _hit("a#Y", "a", "CÙNG NỘI DUNG", 0.5)])
        out = organizer.organize(r, ".")
        self.assertEqual([h.section for h in out.hits], ["a#X"])
        self.assertEqual(out.merged[0].reason, "duplicate_text")

    def test_max_per_article(self):
        r = _res([_hit(f"a#X{i}", "a", f"text {i}", 1.0 - i * 0.1) for i in range(5)])
        out = organizer.organize(r, ".", max_per_article=2)
        self.assertEqual(len(out.hits), 2)
        self.assertTrue(any("max_per_article" in n for n in out.notes))

    def test_groups(self):
        r = _res([_hit("a#Child", "a", "child", 1.0, parent={"id": "a#Parent", "title": "P"})])
        out = organizer.organize(r, ".")
        self.assertEqual(out.groups, {"a#Parent": ["a#Child"]})

    def test_text_unchanged(self):
        text = "# X\n\nnội dung"
        out = organizer.organize(_res([_hit("a#X", "a", text, 1.0)]), ".")
        self.assertEqual(out.hits[0].text, text)

    def test_rerank_seed_first(self):
        r = _res([_hit("a#Y", "a", "y", 1.0, is_seed=False), _hit("a#X", "a", "x", 0.5, is_seed=True)])
        out = organizer.organize(r, ".", rerank=True)
        self.assertEqual([h.section for h in out.hits], ["a#X", "a#Y"])


if __name__ == "__main__":
    unittest.main()
