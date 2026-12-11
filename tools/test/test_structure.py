"""Tầng 1 cho spec 005 (US2): build → store → retrieve tích hợp — hit có parent theo cấp heading."""
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  (nạp sys.path tools/)
from kblib import graph as G
from kblib import retrieve as R
from kblib import store as S

GOLD = """---
topic: alpha
sources: [doc-x#s1-s2]
updated: 2026-12-10
---

# Bài mẫu

Đoạn mở đầu.

## Tính năng X   ^[doc-x#s1]

Giới thiệu X.

### Hàm compute   ^[doc-x#s2]

Cách gọi compute.
"""

SILVER = """---
doc_id: doc-x
title: "Tài liệu X"
bronze: "bronze/doc-x.md"
bronze_sha1: bbbbbbbbbbbb
source_url: https://example.com/x
doc_type: article
topic: alpha
topics_secondary: []
language: vi
indexed: 2026-12-10
---

# Tài liệu X

Tóm tắt mẫu.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Tính năng X | L4-6 | prose | Mô tả tính năng X. |  |
| s2 | Hàm compute | L7-10 | prose | Hàm compute trong mã nguồn. |  |
"""

BRONZE = """# Tài liệu X

Đoạn mở đầu.

Tính năng X cho biết cách xử lý.

```python
def compute_vector(query):
    return query * 2
```

Kết thúc ví dụ.
"""


class TestParent(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._td = tempfile.TemporaryDirectory()
        root = Path(cls._td.name)
        (root / "gold" / "alpha").mkdir(parents=True)
        (root / "gold" / "alpha" / "bai.md").write_text(GOLD, encoding="utf-8")
        (root / "silver" / "alpha").mkdir(parents=True)
        (root / "silver" / "alpha" / "doc-x.md").write_text(SILVER, encoding="utf-8")
        (root / "bronze").mkdir()
        (root / "bronze" / "doc-x.md").write_text(BRONZE, encoding="utf-8")
        cls.vault = root
        cls.db = root / "k.db"
        cls.emb = helpers.FakeEmbedder()
        g = G.build(root)
        cls.g = g
        from kblib import embed as _embed
        con = S.open_db(cls.db, create=True)
        try:
            S.save_graph(con, g)
            sha = S.section_embed_sha1(con)
            items = [(sid, G.embed_text(s, g.articles[s.article])) for sid, s in g.sections.items()]
            vecs = cls.emb.embed([t for _, t in items])
            S.upsert_vectors(con, [(sid, cls.emb.name, cls.emb.dim, sha[sid], _embed.pack(v))
                                   for (sid, _), v in zip(items, vecs)])
        finally:
            con.close()

    @classmethod
    def tearDownClass(cls):
        cls._td.cleanup()

    def retrieve(self, **kw):
        con = S.open_db(self.db)
        try:
            return R.retrieve(con, self.vault, kw.pop("question", "tính năng X"),
                              embedder=self.emb, index=R.Index(con, self.emb.name), **kw)
        finally:
            con.close()

    def test_build_gán_parent(self):
        self.assertEqual(self.g.sections["alpha/bai#Hàm compute"].parent_id, "alpha/bai#Tính năng X")
        self.assertEqual(self.g.sections["alpha/bai#Tính năng X"].parent_id, "")

    def test_hit_có_parent_trong_kết_quả(self):
        res = self.retrieve(question="compute", limit=5)
        self.assertEqual(res.status, "ok")
        child = next((h for h in res.hits if h.heading == "Hàm compute"), None)
        self.assertIsNotNone(child, "câu hỏi khớp section con phải trả về section con")
        self.assertEqual(child.parent, {"id": "alpha/bai#Tính năng X", "title": "Tính năng X"})

    def test_hit_cấp_cao_nhất_parent_rỗng(self):
        res = self.retrieve(question="tính năng X", limit=5)
        top = next((h for h in res.hits if h.heading == "Tính năng X"), None)
        if top is not None:
            self.assertEqual(top.parent, {})

    def test_parent_là_metadata_không_tốn_slot(self):
        # parent chỉ là metadata: đóng gói parent vào JSON, không đổi điểm/section
        res = self.retrieve(question="tính năng X", limit=5)
        d = res.to_dict()
        self.assertIn("parent", d["hits"][0])
        self.assertEqual([h["section"] for h in d["hits"]],
                         [h.section for h in res.hits], "to_dict không được đổi thứ tự/số hit")


if __name__ == "__main__":
    unittest.main()
