# Tasks: kbgraph-test-app (003)

Mỗi task: một mục tiêu, đầu vào, đầu ra và **một phép kiểm nghiệm thu**. Tầng theo plan.md.
Đánh dấu `[x]` kèm ngày + số đo khi xong.

## Pha 4a — Tầng 1 (codebase + unit test)

- [x] T001 [tầng 1] Viết test `tools/test/test_kbgraph_app.py` dùng `FakeEmbedder` + fixture: `api_retrieve` trả
  `status=ok` và hits có đủ trường (section/heading/score/path/cites/text/truncated); hai lần gọi cùng tham số
  cho cùng kết quả (FR-009); `limit=0` và `kind="bogus"` trả `ValueError` với thông báo của tool; `global` có ít
  nhất một hit `ARTICLE_SUMMARY`; `global_top=0` tắt bổ sung; `api_info` trả model + số section
  (kiểm: `python -I -m unittest discover -s tools/test -p "test_kbgraph_app.py"`) — **xong 2026-12-10**, 11 test
  (gồm cả `test_sqlite_cross_thread` hồi quy bug thread)
- [x] T002 [tầng 1] Tách phần API thuần của `tools/kbgraph_test_app.py` thành `tools/kbgraph_app_api.py`
  (`api_retrieve`, `api_info`, `_typed`, `_state` — không gọi mạng, không khởi động server); app import lại từ
  module này; `api_retrieve` nhận `FakeEmbedder` qua tham số để test được
  (kiểm: T001 pass; app vẫn chạy — HTML 200, API trả kết quả như trước) — **xong 2026-12-10**; kèm sửa
  `store.open_db(check_same_thread=…)` + khóa Lock sau khi tầng 3 bắt bug SQLite thread

## Pha 4b — Tầng 2 (lint/scan)

- [x] T003 [tầng 2] Thêm case app vào `tools/test/test_kbgraph_static.py`: `kbgraph_test_app.py` +
  `kbgraph_app_api.py` chỉ import stdlib + `kblib`; không lệnh ghi file (`open(w)`, `write_text`, `os.replace`…);
  socket chỉ qua `http.server`; không gọi mạng ngoài nạp model của `kblib.embed`
  (kiểm: `unittest discover -p "test_kbgraph_static.py"` pass) — **xong 2026-12-10**, 9 test pass

## Pha 4c — Tầng 3 (verification chạy thật, chỉ đọc)

- [x] T004 [tầng 3] Chạy app thật (`uv … python -X utf8 -I tools/kbgraph_test_app.py --port 8768`) và verification
  bằng `Invoke-WebRequest`: (1) `/api/info` — model + số section; (2) `/api/retrieve` `default` — status ok + hits
  có `text` nguyên văn; (3) `/api/retrieve` `global` — có hit `ARTICLE_SUMMARY`; (4) `/api/retrieve` `limit=0` —
  JSON 400 đúng thông báo; (5) `/` — HTML 200; (6) hai lần gọi cùng câu hỏi — cùng kết quả; ghi thời gian lần
  đầu/lần sau
  (kiểm: `checks/us4-app-run.md` có 6 dòng kết quả) — **xong 2026-12-10**, 6/6 ĐẠT; tầng 3 bắt 2 bug thật
  (SQLite thread, vector tóm tắt nhúng lại) — sửa tầng 1 + test hồi quy
- [x] T005 Cập nhật `quickstart.md` §2 — giữ dòng app đã thêm; kiểm lại đường dẫn và cách chạy đúng
  (kiểm: lệnh trong quickstart chạy được) — **xong 2026-12-10** (app được chạy đúng bằng lệnh này ở các port thử)
- [x] T017 (bổ sung 2026-12-11) Hiển thị `parent` (US2 của spec 005) trong hit card (`↳ thuộc mục: …`) và nút
  **"Đọc full nội dung"** — chạy lại truy xuất gần nhất với `max_chars=20000` để mọi hit hiện hết văn bản
  (kiểm: API `max_chars=1200` trả `truncated=True` 1200/2111 ký tự; `max_chars=20000` trả `truncated=False`
  đủ 2111; HTML chứa nút; docstring ghi chú)
- [x] T018 (bổ sung 2026-12-11) **Bug nút "So sánh"**: JS gọi `GET /api/compare` nhưng server chỉ có
  `POST` → lỗi "không có /api/compare". Sửa: `call()` nhận `opts`; `compare()` gọi POST JSON (đã kiểm bằng
  curl: default 25 hit / global 25 hit). Kèm chặn body hỏng: `json.loads` lỗi → trả **400** thay vì crash
  (đã kiểm: body `not-json` → HTTP 400 JSON).

## Nghiệm thu

- [ ] T006 🛑 **DỪNG — người dùng nghiệm thu**: thử app trên trình duyệt, duyệt hoặc yêu cầu sửa

## Phân tích (tasks ↔ spec)

| Yêu cầu | Task |
| --- | --- |
| FR-1 (UI một trang + 2 nút) | T002 (giữ nguyên từ bản nháp), T004 (5) |
| FR-2 (render client, nguyên văn) | T001, T004 (2) |
| FR-3 (thời gian + tham số) | T001, T004 |
| FR-4 (lỗi tham số) | T001, T004 (4) |
| US2 — so sánh default/global | T004 (3) |
| US3 — chỉ đọc/offline/port | T002, T003, T004 |
| Chi phí lần gọi đầu | T004 (ghi thời gian) |
