# Serving page format

Reference for `answering-from-gold`. Contents: page layout, the required business-term explanation, rules for saving and refreshing pages.

## serving/ — answers that connect several wikis

A serving page answers one question by combining gold articles, usually from more than one article or
topic. It replaces the old `output/` folder. Layout: `serving/_index.md` lists every saved question with
a one-line answer; pages are `serving/<question-slug>.md`.

```markdown
---
question: "Đổi bảng vac_stg.vac_wms_audit_log thì ảnh hưởng tới đâu?"
asked: 2026-11-19
topics: [drd-fpt-retail]
based_on:                                   # every gold heading the answer uses, with its `updated` date
  - drd-fpt-retail/vaccine-wms-audit-trail#Bảng fact  (2026-11-19)
  - drd-fpt-retail/vaccine-wms-audit-trail#Đối soát   (2026-11-19)
---

# <question>

<the answer: direct first sentence, then the reasoning; tables/code when they help>

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

<bài toán nghiệp vụ trong 1-2 câu>

### Từ điển thuật ngữ
| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| ... | ... |

### Từng bước bằng lời thường
<mỗi bước / ý chính của câu trả lời kể lại bằng lời thường>

## Dựa trên
- [[vaccine-wms-audit-trail#Bảng fact]] — fact đọc stg (CONSUMES Bảng stg) nên đổi cột stg phải sửa parse
- [[vaccine-wms-audit-trail#Đối soát]] — check số dòng stg vs fact phải chạy lại

## Câu hỏi liên quan
- [[<other-serving-page>]] — ...
```

Rules:
- **Business-term explanation is required on every serving page.** After the technical answer, add a
  `## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)` section that a non-IT reader can follow:
  - Open with the business problem the answer is about (what decision / process it serves), in 1-2 sentences.
  - `### Từ điển thuật ngữ`: a table defining every business term, abbreviation and metric the answer uses
    (e.g. NCC, SKU, PO, leadtime, P75) in plain words; give a concrete example (a number, a date) when the
    gold article has one.
  - `### Từng bước bằng lời thường`: retell each step / point of the answer without table names, column names,
    SQL or code (mention a technical name only in passing, in backticks, when the reader needs it to find it).
    Say *why* each rule exists when gold states it.
  - Same grounding rule as the rest of the page: explain only what gold says. Do not invent the meaning of a
    code or status that gold does not define; say "trạng thái được tính" / "chưa xác định" instead.
- Answer only from gold (follow `^[doc_id#sN]` to silver/bronze when exact wording is needed). If gold does
  not cover the question, say what is missing instead of filling it from memory; suggest the bronze
  material that would cover it.
- Every claim in the answer comes from a heading listed in `## Dựa trên`. Use section links
  (`## Liên kết`), article links and topic links (`## Liên quan`) to find the articles to combine.
- Save a page only when the user agrees (the answer is given in chat first). Before writing a new page,
  check `serving/_index.md`: update an existing page for the same question instead of adding a duplicate.
- A page is **stale** when an article in `based_on` has a newer `updated` date than the page; refresh it
  on "refresh serving" or when it is next used.

