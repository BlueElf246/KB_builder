# Plan: kbgraph-test-app (003)

**Nguyên tắc từ constitution**: tool chỉ đọc (FR-006 kế thừa), offline (FR-007), tất định (FR-009),
không ghi vào `bronze/ silver/ gold/ serving/ tools/_cache/`; script chạy bằng `python -I`; **chỉ stdlib + kblib**.

## Kiến trúc

| Thành phần | Lựa chọn | Lý do |
| --- | --- | --- |
| Web server | `http.server.ThreadingHTTPServer` + `BaseHTTPRequestHandler` (`protocol_version = "HTTP/1.1"`) | stdlib, không thêm dependency; HTTP/1.1 + `Content-Length` để keep-alive đúng (bug đã gặp: client báo "connection closed" khi gọi liên tiếp trên HTTP/1.0) |
| API | `GET /` (HTML), `GET /api/info`, `GET /api/retrieve?…`, `POST /api/compare` | JSON cho phần động; render phía client |
| Truy xuất | gọi thẳng `kblib.retrieve.retrieve` với `index` cache trong tiến trình | cùng đường với `kb_retrieve` MCP → kết quả khớp CLI |
| State | cache `(con, emb, idx)` cấp tiến trình; `Index` nạp lại nếu `built` đổi | lần gọi đầu chậm (model 2,6 s), lần sau < 1 s |
| Frontend | một chuỗi HTML nhúng, render bằng JS từ JSON | không build step, không CDN (offline) |
| Vị trí | `tools/kbgraph_test_app.py`, `--port` (mặc định 8765), bind 127.0.0.1 | cùng chỗ với tool của spec 002 |

## Tham số & phạm vi giá trị (khớp `validate_params`)

`strategy` ∈ {`default`, `global`} · `kind` ∈ {rỗng, definition, comparison, example, how_it_works} ·
`seeds` 1–20 · `depth` 0–4 · `limit` 1–50 · `max_chars` 200–20000 · `include_hubs` true/false.
Lỗi tham số trả **JSON 400** với đúng thông báo của tool.

## Research tóm tắt (đã chạy thử thật trước khi viết plan)

- Nạp model 2,58 s; nạp graph+vector 0,19 s; truy vấn thường 0,17–0,33 s; **global lần đầu ~22 s** (nhúng
  tóm tắt ~330 bài, một lần rồi cache trên `Index`).
- HTTP/1.0 mặc định gây "connection closed" khi client dùng lại kết nối → phải `protocol_version = "HTTP/1.1"`.
- `/api/info` + `/api/retrieve` + `/` + lỗi tham số đã chạy được trên port thử 8766/8767.

## Phân tầng cho Pha 4

| Tầng | Nội dung | Kiểm |
| --- | --- | --- |
| 1. Codebase | `api_retrieve(args)`, `api_info()` là hàm thuần (nhận tham số đã parse, dùng `FakeEmbedder` + fixture được); `_typed()` parse an toàn | unit test: `ok`, tất định, lỗi tham số, `global` có hit `ARTICLE_SUMMARY`, `global_top=0` tắt bổ sung |
| 2. Lint | scan tĩnh kiểu `test_kbgraph_static`: app chỉ import stdlib + `kblib`; không lệnh ghi file; không socket ngoài HTTP server | 0 vi phạm mới |
| 3. Verification | chạy app thật, gọi bằng `Invoke-WebRequest`: `/api/info`, `/api/retrieve` (thường + global + lỗi tham số), `/`, `/api/compare` | `checks/us4-app-run.md` |

## Checklist chất lượng (cho Pha 5)

- [x] Spec có EARS + out of scope, đã duyệt (Pha 1)
- [x] Plan + checklist đã duyệt (Pha 2)
- [x] Tasks nguyên tử + analyze (Pha 3)
- [x] Tầng 1 unit test pass (`FakeEmbedder`) — 11 test `test_kbgraph_app.py` + 51 test `test_retrieve.py`
- [x] Tầng 2 scan tĩnh 0 vi phạm mới — `TestAppStatic` 9 test
- [x] Tầng 3 `checks/us4-app-run.md`: info / retrieve (thường + global) / compare / lỗi tham số / HTML — 6/6 ĐẠT, 2 bug thật đã sửa + test hồi quy
- [x] Ghi chú chi phí lần gọi đầu trên giao diện — `global` lần đầu ~13–14 s, lần sau < 1 s
- [x] `quickstart.md` §2 có đường dẫn app
- [ ] 🛑 T006 — người dùng nghiệm thu trên trình duyệt
