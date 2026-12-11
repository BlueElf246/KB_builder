import unittest

import helpers
from kblib import gold

ARTICLE = """---
topic: t
sources: [DOC-1#s1-s3, other#s5]
updated: 2026-11-30
---

# Title

## Bảng nguồn   ^[DOC-1#s1-s2]
x
```md
## Not a heading
```
## Build   ^[DOC-1#s3] ^[other#s5]
y

## Liên kết
- [[#Build]] **TRANSFORMS** → [[#Bảng nguồn]] — build từ nguồn

## Key Takeaways
- k
"""


class TestGold(unittest.TestCase):
    def test_read(self):
        with helpers.TempVault() as v:
            p = v.write("gold/t/a.md", ARTICLE)
            a = gold.read(p)
        self.assertEqual(a.key, "t/a")
        self.assertEqual(a.sources, [("DOC-1", "s1"), ("DOC-1", "s2"), ("DOC-1", "s3"), ("other", "s5")])
        self.assertEqual([h.title for h in gold.content_headings(a)], ["Bảng nguồn", "Build"])
        self.assertEqual(gold.content_headings(a)[1].cites, [("DOC-1", "s3"), ("other", "s5")])
        self.assertTrue(a.has_lienket)
        self.assertEqual(a.lienket[0]["rel"], "TRANSFORMS")
        self.assertEqual(a.updated, "2026-11-30")


if __name__ == "__main__":
    unittest.main()
