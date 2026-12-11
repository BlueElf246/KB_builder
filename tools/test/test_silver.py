import unittest

import helpers  # noqa: F401
from helpers import fixture
from kblib import silver as S, state as ST
from kblib.parse import parse

NEW = fixture("new_doc", "bronze", "Practical GraphRAG.md")


class TestSilver(unittest.TestCase):
    def test_skeleton_fields(self):  # FR-006, FR-008
        doc = parse(NEW.read_text(encoding="utf-8"))
        idx = S.skeleton(doc, doc_id="practical-graphrag", bronze_rel="bronze/Practical GraphRAG.md",
                         topic="knowledge-graphs", today="2026-12-01")
        m = idx.meta
        self.assertEqual(m["doc_id"], "practical-graphrag")
        self.assertEqual(m["bronze_sha1"], doc.sha1)
        self.assertEqual(m["source_url"], "https://example.com/graphrag")
        self.assertEqual(m["topic"], "knowledge-graphs")
        self.assertEqual((m["doc_type"], m["language"]), ("TODO", "TODO"))
        self.assertEqual([r.id for r in idx.rows], ["s0", "s1", "s2", "s3", "s4"])
        self.assertTrue(all(r.description == "TODO" for r in idx.rows))
        self.assertEqual(idx.row("s3").content, "code:python")          # ~~~ chứa ``` và "# không phải heading"
        self.assertEqual(idx.row("s4").section, "GraphRAG › Code › Ghi chú")
        spans = [r.span for r in idx.rows]                                # SilverRow.lines
        for a, b in zip(spans, spans[1:]):
            self.assertEqual(b[0], a[1] + 1)

    def test_render_read_roundtrip(self):
        doc = parse(NEW.read_text(encoding="utf-8"))
        idx = S.skeleton(doc, doc_id="d", bronze_rel="bronze/x.md", topic="t", today="2026-12-01")
        idx.superseded = [{"bronze": "bronze/_superseded/d/x.md", "bronze_sha1": "abc123abc123", "note": "v1"}]
        text = idx.render()
        again = S.parse_text(text)
        self.assertEqual(again.render(), text)
        self.assertEqual(again.superseded[0]["bronze_sha1"], "abc123abc123")
        self.assertEqual(text.count("```yaml"), 1)  # C9 khối gọn

    def test_merge_keeps_unchanged_rows(self):  # FR-008
        old_text = "---\ntitle: T\n---\n# A\nx\n# B\ny\n"
        new_text = "---\ntitle: T\n---\n# A\nx đổi\n# B\ny\n# C\nz\n"
        old_doc = parse(old_text)
        old = S.skeleton(old_doc, doc_id="d", bronze_rel="bronze/d.md", topic="t", today="2026-11-01")
        old.row("s1").description, old.row("s1").gold = "mô tả A", "[[a#A]]"
        old.row("s2").description, old.row("s2").gold = "mô tả B", "[[a#B]]"
        old = S.parse_text(old.render())
        new, stats = S.merge(old, parse(new_text), ST.build(old_doc, "d", "bronze/d.md"),
                             bronze_rel="bronze/d.md", today="2026-12-01")
        self.assertEqual(new.row("s2").description, "mô tả B")             # sha1 không đổi
        self.assertEqual(new.row("s2").gold, "[[a#B]]")                    # SilverRow.gold giữ nguyên
        self.assertTrue(new.row("s1").description.startswith(S.CHANGED))  # đổi → gắn cờ
        self.assertEqual(new.row("s1").gold, "[[a#A]]")
        self.assertEqual(new.row("s3").description, "TODO")
        self.assertEqual(stats, {"same": 1, "changed": 1, "added": 1, "removed": 0})
        self.assertEqual(new.meta["indexed"], "2026-12-01")

    def test_layout_preamble_in_s1_reads_old_silver(self):  # SilverIndex.layout
        text = "---\ntitle: T\n---\nintro\n# A\nx\n"
        d = parse(text, layout="preamble_in_s1")
        self.assertEqual((d.sections[0].id, d.sections[0].start), ("s1", 4))


class TestState(unittest.TestCase):
    def test_diff(self):  # C16
        a = ST.build(parse("# A\nx\n# B\ny\n"), "d", "b.md")
        b = ST.build(parse("# A\nx\n# B\ny2\n# C\nz\n"), "d", "b.md")
        self.assertEqual(ST.diff(a, b), {"changed": ["s2"], "added": ["s3"], "removed": []})
        self.assertEqual(a["parser_version"], 1)  # StateFile.parser_version


if __name__ == "__main__":
    unittest.main()
