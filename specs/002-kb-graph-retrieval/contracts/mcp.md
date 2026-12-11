# Contract: tool MCP trong `kb-tools` (`tools/kb_mcp.py`)

Cùng khuôn với tool cũ: `_run("kb_graph.py", ...)`, trả `{command, exit_code, stdout, stderr}`, cắt ở `MAX_OUT`.
Kiểm tham số ở wrapper trước khi chạy lệnh. Tool cũ không đổi.

| Tool | Tham số | Lệnh | Ghi file |
| --- | --- | --- | --- |
| `kb_graph_build(apply=False)` | `apply` | `kb_graph.py build [--apply]` (tiến trình con) | khi `apply=true` (chỉ file `.db`) |
| `kb_retrieve(question, kind=None, seeds=5, depth=2, limit=25, include_hubs=False, max_chars=4000, strategy="default")` | xem `data-model.md` | gọi `kblib.retrieve.retrieve` **trong tiến trình MCP** (giữ model và kết nối `.db`) | không |
| `kb_graph_eval(page=None, as_json=False)` | `page` là `serving/<slug>.md` | `kb_graph.py eval [--page ...] [--json]` | báo cáo trừ khi `as_json=true` |

## Kiểm tham số

- `question`: không rỗng, ≤ 1.000 ký tự; truyền cho lệnh qua danh sách đối số, không qua shell, nên không cần escape.
- `kind`: `None` hoặc một trong `definition`, `comparison`, `example`, `how_it_works`.
- `seeds` 1–20, `depth` 0–4, `limit` 1–50, `max_chars` 200–20000. Ngoài khoảng: `ValueError` có thông báo rõ.
- `page`: khớp `^serving/[a-z0-9][a-z0-9-]*\.md$` và file tồn tại.

## Embedding trong MCP

`kb-tools` chạy qua `uv run --with "mcp~=1.0"`, nên môi trường chỉ có `mcp`. Muốn `kb_retrieve` dùng embedding, người
dùng thêm `--with fastembed` (cùng phiên bản ghim trong `tools/requirements-kbgraph.txt`) vào `args` của server trong
`mcp.json`. Không thêm thì `kb_retrieve` trả lỗi nêu đúng việc cần làm, không trả kết quả thay thế. Tôi không tự sửa `mcp.json`.
`kb_retrieve` nạp embedder một lần ở lần gọi đầu và giữ trong tiến trình; lần đầu chậm hơn các lần sau.

## Kết quả của `kb_retrieve`

Trả JSON của `Result` (không có `stdout` vì không qua tiến trình con). Phiên Claude đọc `status`; nếu `no_entry_point`
thì nói rõ "Gold không ghi …" thay vì trả lời từ trí nhớ. Nếu `stale` khác rỗng thì nêu trong câu trả lời rằng graph cũ
hơn các bài đó. 
