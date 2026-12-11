# Gold format

Reference for `compiling-knowledge-base`. Contents: gold layout, how articles are cut, article format, the three link levels and the relation vocabulary.

## gold/ — the wiki

Layout: `gold/_master-index.md` lists every topic with a one-line description; `gold/<topic>/_index.md`
lists the topic's articles; articles are `gold/<topic>/<article-slug>.md`.

How articles are cut (decision for this vault):
- An article covers one **subject** inside a topic, not necessarily one document. A DRD is usually one
  article; a long book/talk is split into several articles by subject; small sections from different
  documents about the same subject are merged into one article.
- **Full coverage**: every non-skipped silver section must be covered by exactly one article (its primary
  home). Covering means the content is all there — every rule, number, condition, column, example, table and
  code that matters — rewritten clearly, not reduced to takeaways. Keep tables as tables and SQL/code as code.
  Other articles may refer to the section but not duplicate it.

Article format:

```markdown
---
topic: drd-fpt-retail
sources: [GORIC-3378#s1-s16]              # every silver section this article is the home of
updated: 2026-11-19
---

# <Article title>

<2-3 sentence summary>

## <subject heading>   ^[GORIC-3378#s8]   (cite the source section(s) after each heading)
...full content...

## Liên kết
- [[#Build bảng fact]] **TRANSFORMS** → [[#Bảng nguồn]] — build fact từ các bảng nguồn
- [[#Build bảng serving]] **APPLIES_RULE** → [[#Rule P75]] — ...

## Key Takeaways
- ...

## Liên quan
- [[vaccine-wms-audit-trail]] — cùng dùng `lc_dw.dim_warehouse`, cùng pattern upsert theo checksum
- [[databricks-job-migration/_index|databricks-job-migration]] — job của pipeline này nằm trong kế hoạch migration

## Nguồn
- [[GORIC-3378]] (silver) — <source_url>
```

Links work at three levels — each level only links things of its own kind:

| level | where | form | typed? |
| --- | --- | --- | --- |
| section ↔ section | `## Liên kết` in the article | `[[#from heading]] **RELATION** → [[#to heading]] — reason` | yes |
| article ↔ article | `## Liên quan` in the article | `[[other-article]] — reason` (other topics: `[[topic/article]]`) | no |
| topic ↔ topic | `## Liên quan` in `gold/<topic>/_index.md` | `[[other-topic/_index\|other-topic]] — reason` | no |

- **Section links stay inside one article**: both ends are headings of the same article, written as
  `[[#heading]]`. Never point a `## Liên kết` line at another article; a dependency on another article's
  content goes to `## Liên quan` at article level instead.
- Relation vocabulary for section links (same as the lexical graph):
  `TRANSFORMS, DEFINES_SCHEMA_OF, APPLIES_RULE, DETAILS, VERIFIES, CONSUMES, SCHEDULES, RECORDS_CHANGE_OF`
  for data/pipeline documents, plus `EXPLAINS, EXAMPLE_OF, CONTRASTS_WITH, PREREQUISITE_OF, USES` for
  general knowledge. Do not invent other relation names; add one here first if really needed.
- Article links (`## Liên quan`) may go to any gold article, same topic or not; a one-line reason says what
  the two articles share. Topic links go only between topic indexes.
- Only link articles/topics that exist in gold. Leave out `## Liên quan` when there is nothing to link.
- Inline `[[...]]` mentions inside the article text are fine for reading; they are not exported.
- Only link what the sources state. No link is better than a guessed link.

