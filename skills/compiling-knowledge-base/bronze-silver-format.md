# Bronze and silver format

Reference for `compiling-knowledge-base`. Contents: bronze rules (immutability, archiving superseded versions), silver file format, section index, descriptions, superseded block.

## bronze/ — raw

- Raw markdown as clipped / exported, with its front matter. Attachments go to `bronze/attachments/`.
  Collections may keep a sub-folder (e.g. `bronze/databricks-research/`).
- Never edit, rename or delete a bronze file. A new version of a document is a new file (or the user
  overwrites it; silver detects the change by hash).
- **One exception — archiving superseded versions.** When several bronze files are versions of the same
  document (same `source` URL in front matter, or same doc_id), only the latest is the live bronze file:
  - **Latest** = newest `created` in front matter; on a tie, newest file modification time.
  - silver `bronze:` / `bronze_sha1:` point to the latest; older versions are listed in silver
    `## Phiên bản bronze cũ` (format under silver/).
  - Once the latest is compiled into silver and gold, older versions are **moved** (never edited, never
    deleted) to `bronze/_superseded/<doc_id>/`, keeping their file name. If a file with that name already
    exists there, add ` (2)`, ` (3)`… before `.md`. The silver list records the new path.
  - Only `.md` clip files move; `bronze/attachments/` never moves.
  - Files in `bronze/_superseded/` are never compiled again and never moved back automatically.

## silver/ — classified and indexed

One file per bronze document: `silver/<topic>/<doc_id>.md`. It is an index, not a rewrite.

```markdown
---
doc_id: GORIC-3378
title: "[Design] GORIC-3378 — DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động"
bronze: "bronze/Design GORIC-3378 — DRD - ... .md"
bronze_sha1: <first 12 chars of sha1 of the bronze file with every CR removed>
source_url: https://confluence.frt.vn/...
doc_type: drd            # drd | brd | design | article | transcript | paper | repo | book | news | note
topic: drd-fpt-retail    # primary topic (a gold/ folder)
topics_secondary: [knowledge-graphs]
language: vi
indexed: 2026-11-19
---

# <title>

<1-3 sentence summary of the whole document>

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s4 | 2.1 Overview | L51-63 | table | Bảng 9 bảng: 7 EXIST (...) và 2 NOT EXIST cần tạo (...) | [[supplier-leadtime-booking#Bảng nguồn]] |
| s8 | 3.1 lc_dw.fact_supplier_delivery_leadtime | L123-138 | table, prose | Chuỗi 10 CTE build ... | [[supplier-leadtime-booking#Build bảng fact]] |
```

Rules:
- **Hash**: `bronze_sha1` ignores line endings, so a CRLF -> LF rewrite is not a change. Compute it with
  `tr -d '\r' <"<file>" | sha1sum | cut -c1-12`, never on the raw bytes.
- **Classify**: pick one primary `topic` from `silver/_topics.md` (the topic registry: slug + one-line scope).
  If `_topics.md` does not exist yet, create it (you may reuse topic slugs from `wiki_bk/_master-index.md`).
  Create a new topic only when none fits; add it to `_topics.md` and create `gold/<topic>/` at the same time.
  Use `topics_secondary` when a document clearly spans more than one topic.
- **Section index**: every heading becomes a row, in document order, with the parent path in `section`
  when helpful. `content` lists the block kinds in the section: `prose`, `table`, `code:<sql|ddl|mermaid|...>`.
- **description**: 1-2 sentences in the document's language, based ONLY on that section's own content
  (for a heading with no content of its own, on its sub-sections). Name the concrete things it holds:
  tables, columns, CTEs, rules, numbers, people, decisions. Do not repeat the heading; do not add facts.
- **Superseded versions** (one block per silver file, after `## Sections`), compact, oldest first:

  ````markdown
  ## Phiên bản bronze cũ

  Bản hiện hành: `<latest bronze file name>` (v<N>, clip <date>).

  ```yaml
  superseded:
    - bronze: "bronze/_superseded/<doc_id>/<file>.md"
      bronze_sha1: <12 hex>
      note: "v6, clip 2026-11-19"
  ```
  ````

  Every superseded file keeps its `bronze_sha1` here so it is never reported as pending.
- `gold` is filled in by the gold step: the article + heading that covers the section, or `skip: <reason>`
  for boilerplate (navigation, empty headings, ads, "subscribe" blocks).
- The section table (id, section path, lines, content) is produced by `python -I tools/kb_compile.py silver`;
  only `description` (and `doc_type`, `language`, the summary) is written by you. Line ranges must cover every
  non-blank bronze line (constitution C6, checked by `kb_audit`).

