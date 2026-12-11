---
name: compiling-knowledge-base
description: Compiles bronze documents into silver indexes and gold wiki articles in the research_space vault (pending, silver, supersede, changed, bookkeep, audit, verify). Use when the user says compile, ingest, silver, gold, or pending bronze, or asks to add, update, re-cut or fix a document or article in the knowledge base.
---

# Compiling the knowledge base

Tools do the deterministic parts and you do the judgment parts. Run tools from the vault root. Write steps preview first and write only with `apply=true`.

## Division of labour

| Bước | Công cụ (tất định) | Bạn làm (phán đoán) |
| --- | --- | --- |
| Tìm việc | `python -I tools/kb_compile.py pending` — NEW / CHANGED / EMPTY / VERSIONS | — |
| Silver mới | `kb_compile.py silver <bronze> --topic <slug> --apply` — front matter, bảng section, khoảng dòng, loại khối, `silver/_state/` | chọn `topic` (trước khi chạy), điền `doc_type`, `language`, tóm tắt, mô tả mỗi section (thay `TODO`) |
| Silver đổi | `kb_compile.py silver --apply` — giữ mô tả + ô gold của section không đổi, gắn `⚠ changed` cho section đổi | viết lại mô tả có `⚠ changed` |
| Bản cũ | `kb_compile.py supersede --apply` — chuyển bản cũ vào `bronze/_superseded/`, ghi khối `superseded:` | — |
| Bài gold cần sửa | `kb_compile.py changed` — section đổi → bài nhà | cắt / viết / sửa bài gold, `## Liên kết`, `## Liên quan` |
| Sổ sách | `kb_compile.py bookkeep --apply` — ô `gold` trống (đúng một bài nhận), dòng `_index.md` / `_master-index.md` | sửa câu mô tả dòng index nếu cần; quyết section bị hai bài nhận |
| Kiểm | `kb_audit.py --baseline tools/kb_baseline.json` (tầng 2) · `verify_gold.py` (tầng 3) | đọc báo cáo, sửa phần thiếu / có thể bịa |

## Workflow

Copy this checklist and tick each item as you finish it:

```
Compile progress:
- [ ] 1. Find work: kb_pending (NEW, CHANGED, EMPTY, VERSIONS)
- [ ] 2. Silver: kb_silver per file (a NEW file needs a topic from silver/_topics.md)
- [ ] 3. Fill every TODO and every "⚠ changed" description in the silver file
- [ ] 4. Supersede: kb_supersede (only after the latest version has silver)
- [ ] 5. Gold: kb_changed, then write or fix the home article of each new or changed section
- [ ] 6. Bookkeeping: kb_bookkeep (preview, then apply); rewrite weak index lines
- [ ] 7. Audit: kb_audit with changed=[the files you touched]; fix, then rerun
- [ ] 8. Verify: kb_verify for each edited article, one at a time; fix, then rerun
- [ ] 9. Rebuild the retrieval graph: kb_graph_build(apply=true)
```

An EMPTY bronze file is never compiled. List it as an open issue.

## Decisions

- **Topic:** pick one from `silver/_topics.md`. Add a new topic only when none fits, and create `gold/<topic>/` in the same step. Report every new topic.
- **Version:** the latest is the newest front-matter `created` (tie: newest modification time). Compile only the latest (C3).
- **Description:** at most 2 sentences, in the section's own words, naming concrete things (tables, rules, numbers). Do not repeat the heading. Longer descriptions fail audit rule C8.
- **Article:** cut by subject. Every non-skipped section has exactly one home article. Cover every rule, number, table and code block of the section. Do not copy content that another article already holds. Format: [gold-format.md](gold-format.md).
- **Links:** section links stay inside one article and use only the relation vocabulary. Do not guess a link.
- **Changed section:** edit its home article in place (C16). Never append a duplicate.
- **Failed verify:** fix the article. There is no "condensed" exception (C10).

## When a CHANGED bronze file looks worse than the old one

`kb_supersede` moves the old version to `bronze/_superseded/<doc_id>/`, so you can diff old against new before you rewrite gold. If the new clip lost content (a code tab, callouts, a code block), it is a clipping defect and not a content change:

1. Do not rewrite gold from it and do not edit bronze.
2. Report it and propose a re-clip with `kb_clip(new_version=true)`. See the `ingesting-web-sources` skill.

## Gotchas

- `kb_verify` writes one report file per day. Parallel runs overwrite each other, so run one article at a time or pass `as_json=true`.
- A full-vault `kb_audit` prints every known finding. Pass `changed=[...]` to see only your files.
- `verify_gold` reported an identifier that appeared in the source only inside a link URL as invented. Describe the link in plain words instead of copying the URL path.
- `kb_bookkeep` builds an index line from the article's first sentence. Rewrite it when it does not say what the article covers.
- After any gold change, rebuild the graph, or retrieval answers from stale data.
- `kb_audit --update-baseline` runs only after you fixed the violations. Never add baseline keys by hand.

## References

- [bronze-silver-format.md](bronze-silver-format.md): bronze rules, superseded versions, silver file and section table.
- [gold-format.md](gold-format.md): article layout, how to cut articles, link levels, relation vocabulary.
- [kb-tools-notes.md](kb-tools-notes.md): limits and rules that go with the `kb-tools` MCP table in `CLAUDE.md`.
