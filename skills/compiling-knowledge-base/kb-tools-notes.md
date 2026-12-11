# kb-tools notes

Reference for `compiling-knowledge-base`. The tool table is in `CLAUDE.md`; these are the rules and limits that go with it.

- `files` / `out` / `target` là đường dẫn tương đối từ gốc vault và phải nằm trong `bronze/` (không vào
  `bronze/_superseded/` hay `bronze/attachments/`); tool từ chối đường dẫn khác.
- `kb_verify` cho một bài mất khoảng 1–2 phút; cả vault lâu hơn nhiều (timeout 900 s).
- `kb-tools` cố ý **không** có: `kb_audit --update-baseline` / `--init-baseline`, `npm run check -- --update-baseline`
  (chỉ chạy bằng tay sau khi đã sửa vi phạm, theo luật baseline), `npm run verify` / `npm test` của clipper, và
  `compile_dbx_docs.py` (ghi lại cả bộ docs — chạy với `--out <scratchpad>` rồi chép trang mới vào vault).
- `kb_clip_check` trên một thư mục con có thể báo "N vi phạm trong baseline đã được sửa": số đó tính trên cả
  baseline, không phải thư mục đang kiểm — đừng `--update-baseline` theo gợi ý này.
- `kb_graph.py` cần `fastembed` (ghim trong `tools/requirements-kbgraph.txt`) và model đã tải; chạy shell bằng
  `uv run --no-project --with-requirements tools/requirements-kbgraph.txt python3 -I tools/kb_graph.py <lệnh>`.
  Sau mỗi lần **compile** sửa gold, chạy `kb_graph_build(apply=true)` để graph không cũ (`stale`).
