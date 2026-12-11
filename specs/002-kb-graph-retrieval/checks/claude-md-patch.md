# Bản vá `CLAUDE.md` (T043) — ĐÃ ÁP 2026-12-08 (T045, người dùng duyệt)

Khác nháp một điểm: bước 2 thêm đường lùi khi `kb_retrieve` không có (đọc master-index → topic index → bài như
trước), để phiên không có `kb-tools` vẫn trả lời được.

Chỉ thêm bước truy xuất và tool; không sửa "Grounding rule" hay định dạng serving.

## 1. Mục "Chạy công cụ qua MCP `kb-tools`" — thêm 3 dòng vào bảng tool

```markdown
| `kb_graph_build(apply)` | `kb_graph.py build [--apply]` | khi `apply=true` (chỉ `tools/_cache/kbgraph/kbgraph.db`) |
| `kb_retrieve(question, kind, seeds, depth, limit, include_hubs, max_chars)` | `kb_graph.py query --json` | không |
| `kb_graph_eval(page, as_json)` | `kb_graph.py eval [--page] [--json]` | báo cáo `reports/kbgraph-eval-<ngày>.md` trừ khi `as_json=true` |
```

và thêm một gạch đầu dòng dưới bảng:

```markdown
- `kb_graph.py` cần `fastembed` (ghim trong `tools/requirements-kbgraph.txt`) và model đã tải; chạy shell bằng
  `uv run --no-project --with-requirements tools/requirements-kbgraph.txt python3 -I tools/kb_graph.py <lệnh>`.
  Sau mỗi lần **compile** sửa gold, chạy `kb_graph_build(apply=true)` để graph không cũ (`stale`).
```

## 2. Mục "Answering questions" — thay danh sách bước 1–5 bằng

```markdown
1. Check `serving/_index.md` for a saved answer to the same question; reuse it if not stale.
2. Otherwise call `kb_retrieve(question, kind=…)`. Pick `kind` from the question: `definition` ("X là gì"),
   `comparison` ("X khác Y"), `example` ("ví dụ"), `how_it_works` ("chạy ra sao, dùng gì"); leave it empty when
   unsure.
   - `status = no_entry_point`: gold has nothing that matches — answer "Gold không ghi …" and name the bronze
     material that would cover it. Do not answer from memory.
   - `stale` not empty: say the graph is older than those articles (or run `kb_graph_build(apply=true)` first).
   - A hit with `truncated = true`: call again with a larger `max_chars`, or read that heading in the article,
     before using facts from its tail.
3. Read the returned headings (their `text` is gold verbatim). If the answer needs a heading that was not
   returned, follow `## Liên kết` / `## Liên quan` of the returned articles as before, or call `kb_retrieve` again
   with a narrower question.
4. When exact wording, numbers or code matter, follow `^[doc_id#sN]` to the silver index and read those lines in
   the bronze file.
5. Answer in chat, citing the gold headings; offer to save it under serving/. Before saving, run
   `kb_graph.py check-serving serving/<slug>.md`: every heading in `## Dựa trên` must be in the retrieval result
   for the page's `question`, or the page must say why it was added by hand (C19).
```

## 3. Không đổi

- Grounding rule, định dạng trang serving, phần giải thích non-IT.
- Luật C15 (`## Liên kết` chỉ trong một bài).
