# Checks — tầng 3 (verification chạy thật): app thử US2 (spec 003)

Ngày: 2026-12-10. App chạy thật trên port thử (8772→8775), gọi bằng `curl.exe` từ PowerShell.
Lệnh chạy app:

```
uv run --no-project --with-requirements tools/requirements-kbgraph.txt python -X utf8 -I tools/kbgraph_test_app.py --port 8775
```

## Kết quả 6 check (T004)

| # | Check | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | `GET /api/info` | **ĐẠT** | `{"model": "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", "sections": 3316, "built": "2026-12-10T10:30:13"}`; lần đầu nạp model + index: 6,87–7,86 s |
| 2 | `GET /api/retrieve` `default` | **ĐẠT** | `status=ok`, 3 hits, hit đầu `knowledge-graphs/text-chunking#Chunking là gì`, `text` nguyên văn (267 ký tự); tổng thời gian 0,94–0,18 s |
| 3 | `GET /api/retrieve` `global` | **ĐẠT** | có hit với đường đi `kind=ARTICLE_SUMMARY` (kế thừa FR của 002); **lần 1: 13,78–14,06 s** (nhúng tóm tắt bài một lần); **lần 2: 0,35 s** |
| 4 | lỗi tham số `limit=0` | **ĐẠT** | HTTP 400, JSON `{"error": "limit phải là số nguyên trong khoảng 1–50: 0"}` — đúng thông báo của tool, app không sập |
| 5 | `GET /` (HTML) | **ĐẠT** | HTTP 200, trang một file, không CDN |
| 6 | tất định (FR-009) | **ĐẠT** | 2 lần gọi cùng câu hỏi + tham số → `hits` giống hệt (so JSON); `elapsed` khác nhau là bình thường |

## Bug tầng 3 bắt được → sửa ở tầng 1 (vòng lặp bug)

| Bug | Dấu hiệu | Nguyên nhân | Sửa | Kiểm hồi quy |
|---|---|---|---|---|
| SQLite connection ràng buộc thread | Request thứ 2+ crash `sqlite3.ProgrammingError: SQLite objects created in a thread…` — server mỗi request một thread | `open_db` mở kết nối không cho dùng qua thread | `store.open_db` thêm `check_same_thread: bool`; app mở `check_same_thread=False` + khóa `threading.Lock` quanh truy xuất (`kbgraph_app_api._state`) | `test_kbgraph_app.test_sqlite_cross_thread` (3 worker thread) |
| Vector tóm tắt nhúng lại mỗi lần `global` | `global` lần 2 vẫn ~13,5 s | `_retrieve_global` cache chữ tóm tắt nhưng không cache vector → nhúng ~266 bài mỗi request | cache `(model, {a_id: vec})` trên `Index._art_sum_vecs` | `test_retrieve.test_global_caches_summary_vectors` (số passage không tăng ở lần 2) |

Cả hai test hồi quy pass; toàn bộ 282 test chỉ còn 1 lỗi môi trường có sẵn (`test_embed` mock xoá HOME — không liên quan).

## Tầng 2 (T003)

`test_kbgraph_static.py` thêm `TestAppStatic`: app chỉ import stdlib + `kblib` + `kbgraph_app_api`;
không module mạng ngoài `http.server`/`urllib.parse` (phục vụ HTTP cục bộ); không lệnh ghi file.
**Pass** — 9 test.

## Ghi rõ chỗ "đạt nhưng chưa thực sự được kiểm"

- `POST /api/compare` (so sánh 2 cột default vs global) đã chạy được ở vòng trước (port 8768) nhưng
  ở vòng cuối không chạy lại sau khi đổi cơ chế khóa — check này **chưa được kiểm lại lần cuối**.
- Giao diện render JS (đường đi, cite badge, JSON box) chưa kiểm bằng trình duyệt — việc của người
  dùng ở T006 (nghiệm thu).
