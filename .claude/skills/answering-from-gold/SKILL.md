---
name: answering-from-gold
description: Answers questions from the research_space gold layer through serving pages and kb_retrieve, cites gold headings, adds a business-term explanation for non-IT readers, and saves or refreshes serving pages. Use when a question may be covered by the knowledge base (AI/LLM techniques, Databricks, DRDs, tech companies, investing), or when the user says answer, refresh serving, or save as serving page.
---

# Answering from gold

Apply the grounding rule in `CLAUDE.md` ("Answering questions"). Every fact comes from a gold heading, and you write "Gold không ghi …" when gold is silent.

**Order is fixed: serving first, gold only when serving has nothing.** Read `serving/_index.md` (step 1) before
you touch any gold file or call `kb_retrieve`. Go to gold only when serving has no answer for the question, or the
serving page is stale. Never start from gold when a serving page already covers the question.

Check the knowledge base before you use any web search. Use the web only for a gap that gold leaves, and label that part as outside the vault.

## Workflow

Work through these steps in order and tick them off:

1. Check `serving/_index.md` for a saved answer to the same question; reuse it if not stale.
2. Otherwise call `kb_retrieve(question, kind=…)`. Query processor (US1) tự chọn `strategy`
   (`default`/`global`) theo độ rộng câu hỏi; truyền `strategy` nếu muốn ghi đè. `kind` do bạn chọn khi chắc
   chắn: `definition` ("X là gì"), `comparison` ("X khác Y"), `example` ("ví dụ"), `how_it_works`
   ("chạy ra sao, dùng gì"); để trống khi không chắc (tự đặt kind có thể làm mất heading).
   - `status = no_entry_point`: gold has nothing that matches — answer "Gold không ghi …" and name the bronze
     material that would cover it. Do not answer from memory.
   - `stale` not empty: say the graph is older than those articles (or run `kb_graph_build(apply=true)` first).
   - A hit with `truncated = true`: call again with a larger `max_chars`, or read that heading in the article,
     before using facts from its tail.
   - When `kb_retrieve` is not available (no `kb-tools`, or it returns an error), read `gold/_master-index.md`,
     then the topic `_index.md`, then the articles, as before.
3. Read the returned headings (their `text` is gold verbatim). If the answer needs a heading that was not
   returned, follow `## Liên kết` (sections inside an article) and `## Liên quan` (other articles, other topics)
   of the returned articles, or call `kb_retrieve` again with a narrower question.
4. When exact wording, numbers or code matter, follow `^[doc_id#sN]` to the silver index and read those
   lines in the bronze file.
5. Answer in chat, citing the gold headings; offer to save it under serving/. Before saving, run
   `kb_graph.py check-serving serving/<slug>.md`: every heading in `## Dựa trên` must be in the retrieval result
   for the page's `question`, or the page must say why it was added by hand (C19).

## Shape of the answer

- First sentence is the direct answer. Then only the facts, numbers, tables or code needed to answer. Do not copy whole articles.
- Cite the gold headings you used (`## Dựa trên` on a saved page).
- Add the business-term explanation for non-IT readers: the business problem, a glossary, and each step in plain words without table names, column names or code. Explain only what gold states. Format: [serving-format.md](serving-format.md).

## Saving and refreshing serving pages

- Save a page only when the user agrees. Give the answer in chat first.
- Before you write a new page, check `serving/_index.md`. Update the existing page for the same question instead of adding a duplicate.
- A page is stale when an article in its `based_on` has a newer `updated` date. On "refresh serving", re-answer every stale page from the current gold.
- Page layout and rules: [serving-format.md](serving-format.md).

## References

- [serving-format.md](serving-format.md): serving page layout, the required business-term section, rules for saving and refreshing.
