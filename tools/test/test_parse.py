import unittest

import helpers  # noqa: F401
from kblib.parse import parse

FM = "---\ntitle: T\nsource: https://x\n---\n"   # 4 dòng front matter


class TestParse(unittest.TestCase):
    def ids(self, doc):
        return [(s.id, s.start, s.end) for s in doc.sections]

    def test_basic_and_contiguous(self):  # C6
        d = parse(FM + "intro\n\n# A\ntext\n## B\nmore\n# C\nlast\n")
        self.assertEqual(self.ids(d), [("s0", 5, 6), ("s1", 7, 8), ("s2", 9, 10), ("s3", 11, 12)])
        self.assertEqual(d.sections[-1].end, d.n_lines)

    def test_no_s0_when_preamble_blank(self):
        d = parse(FM + "\n# A\nx\n")
        self.assertEqual(d.sections[0].id, "s1")

    def test_preamble_in_s1_layout(self):
        d = parse(FM + "intro\n# A\nx\n", layout="preamble_in_s1")
        self.assertEqual(self.ids(d), [("s1", 5, 7)])

    def test_heading_in_backtick_fence_ignored(self):
        d = parse(FM + "# A\n```md\n# not\n```\n# B\n")
        self.assertEqual([s.title for s in d.sections], ["A", "B"])

    def test_heading_in_tilde_fence_ignored(self):  # C5: bộ tách cũ của compile_dbx_docs bỏ sót ~~~
        d = parse(FM + "# A\n~~~\n# not\n```\n# still not\n~~~\n# B\n")
        self.assertEqual([s.title for s in d.sections], ["A", "B"])

    def test_quoted_fence(self):
        d = parse(FM + "# A\n> ```\n> # not\n> ```\n# B\n")
        self.assertEqual([s.title for s in d.sections], ["A", "B"])

    def test_empty_heading_skipped(self):
        d = parse(FM + "# A\n#\n# B\n")
        self.assertEqual([s.title for s in d.sections], ["A", "B"])

    def test_path_children_level(self):
        d = parse(FM + "# A\n## B\n### C\n## D\n")
        self.assertEqual(d.get("s3").path, ["A", "B", "C"])
        self.assertEqual(d.get("s1").children, ["s2", "s4"])
        self.assertEqual([s.level for s in d.sections], [1, 2, 3, 2])

    def test_citation_stripped_from_title(self):
        d = parse(FM + "## Bảng stg   ^[GORIC-3687#s6]\n")
        self.assertEqual(d.sections[0].title, "Bảng stg")

    def test_long_headingless_is_s0(self):  # R1b
        para = " ".join(["w"] * 120)
        d = parse(FM + "\n\n".join([para] * 6) + "\n")
        self.assertEqual([s.id for s in d.sections], ["s0"])

    def test_p_groups_layout_when_no_heading(self):
        para = " ".join(["w"] * 120)
        d = parse(FM + "\n\n".join([para] * 6) + "\n", layout="p_groups")
        self.assertTrue(all(s.id.startswith("p") for s in d.sections))
        self.assertGreater(len(d.sections), 1)
        for a, b in zip(d.sections, d.sections[1:]):
            self.assertEqual(b.start, a.end + 1)

    def test_short_headingless_is_s0(self):
        d = parse(FM + "short page\n\nwith two paragraphs\n")
        self.assertEqual([(s.id, s.start, s.end) for s in d.sections], [("s0", 5, 7)])

    def test_section_sha_stable_when_other_section_grows(self):  # C16
        a = parse(FM + "# A\nx\n# B\ny\n")
        b = parse(FM + "# A\nx\nnew line\n# B\ny\n")
        self.assertEqual(a.get("s2").sha1, b.get("s2").sha1)
        self.assertNotEqual(a.get("s1").sha1, b.get("s1").sha1)

    def test_trailing_line_covered(self):  # nightly 2026-11-25 NSC-4653 L197
        d = parse(FM + "# Rủi ro\n- ưu tiên\n- Release mục tiêu còn 5 ngày\n\n")
        self.assertEqual(d.sections[-1].end, 7)

    def test_kinds(self):
        d = parse(FM + "# A\ntext\n| a | b |\n|---|---|\n```sql\nselect 1\n```\n")
        self.assertEqual(d.sections[0].kinds, ["prose", "table", "code:sql"])

    def test_empty_doc(self):  # C4
        self.assertTrue(parse("").empty)
        self.assertTrue(parse(FM + "\n\n").empty)

    def test_deterministic_and_crlf(self):
        t = FM + "# A\nx\n"
        self.assertEqual(self.ids(parse(t)), self.ids(parse(t.replace("\n", "\r\n"))))


if __name__ == "__main__":
    unittest.main()
