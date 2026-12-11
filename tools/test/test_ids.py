import unittest
from pathlib import Path

import helpers  # noqa: F401  (sys.path)
from kblib import ids


class TestIds(unittest.TestCase):
    def test_sha12_ignores_cr(self):  # C2
        self.assertEqual(ids.sha12(b"a\r\nb\r\n"), ids.sha12(b"a\nb\n"))
        self.assertEqual(len(ids.sha12("x")), 12)

    def test_doc_id_ticket_from_name(self):
        self.assertEqual(ids.doc_id("bronze/[Design] GORIC-3378 — DRD - Data Lead Time.md"), "GORIC-3378")

    def test_doc_id_ticket_from_title(self):
        self.assertEqual(ids.doc_id("bronze/DRD — Luồng.md", {"title": "NSC-4653 yêu cầu"}), "NSC-4653")

    def test_doc_id_slug(self):
        self.assertEqual(ids.doc_id(Path("bronze/Kỹ sư IT ngoài 40 tuổi đổi nghề.md")),
                         "ky-su-it-ngoai-40-tuoi-doi-nghe")

    def test_doc_id_not_fooled_by_utf8(self):
        self.assertEqual(ids.doc_id("bronze/UTF-8 encoding notes.md"), "utf-8-encoding-notes")

    def test_source_key_confluence_forms(self):  # C3, nightly 2026-11-26
        a = ids.source_key("https://confluence.frt.vn/pages/viewpage.action?pageId=341382952&spaceKey=GOR")
        b = ids.source_key("https://confluence.frt.vn/spaces/GOR/pages/341382952/DRD+Data")
        self.assertEqual(a, b)

    def test_source_key_youtube_time(self):
        self.assertEqual(ids.source_key("https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12s"),
                         ids.source_key("https://www.youtube.com/watch?v=O_zcc6Xl12g"))


if __name__ == "__main__":
    unittest.main()
