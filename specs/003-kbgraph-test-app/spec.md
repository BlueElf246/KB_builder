---
feature: 003-kbgraph-test-app
status: Draft — chờ người dùng duyệt (Pha 1)
created: 2026-12-10
---

# Feature Specification: kbgraph-test-app — app thử US2 cho kb-graph-retrieval

**Feature Branch**: `003-kbgraph-test-app` (vault không dùng git; chỉ là tên thư mục spec)

**Input (người dùng)**: "tôi muốn bạn viết một app để test phần US2" — app **web cục bộ** để tester
thử truy xuất heading gold theo câu hỏi, xem điểm/đường đi/nội dung nguyên văn, so sánh chiến lược —
thay vì chạy CLI mỗi lần. **Lưu ý**: đã có bản nháp `tools/kbgraph_test_app.py` viết trước khi có spec;
Pha 4 sẽ refactor bản này theo tầng (không viết lại từ đầu).

## User Story & Testing

**Người dùng**: tester của vault (datlm11) — người chạy `checks/` và nghiệm thu `002-kb-graph-retrieval`.

### User Story 1 — Thử truy xuất theo câu hỏi (P1)

WHEN tester nhập một câu hỏi (và tham số: `strategy` ∈ {`default`, `global`}, `kind` ∈ {rỗng, `definition`,
`comparison`, `example`, `how_it_works`}, `seeds` 1–20, `depth` 0–4, `limit` 1–50, `max_chars` 200–20000,
`include_hubs` true/false) THEN the app SHALL gọi `kblib.retrieve` với đúng tham số đó và hiển thị:

1. Mỗi hit: **điểm**, bài, heading, `updated`, **đường đi** (kiểu cạnh + `from`), **trích dẫn** `^[doc_id#sN]`,
   **nội dung nguyên văn** từ gold (kèm cờ `truncated` và độ dài đầy đủ khi bị cắt), badge **điểm vào**.
2. Danh sách **điểm vào** (cos/rrf), **notes** (vd: bỏ qua cạnh hub), cảnh báo **stale**.
3. Tham số đã dùng, tên model, **thời gian** truy xuất (SC-002).
4. Lỗi tham số: đúng thông báo của tool (vd `limit phải là số nguyên trong khoảng 1–50: 0`).

**Acceptance**:
1. GIVEN cùng câu hỏi + cùng tham số, WHEN truy xuất hai lần THEN hai kết quả giống hệt (FR-009).
2. GIVEN `strategy="global"`, THEN kết quả có ít nhất một hit mang đường đi `ARTICLE_SUMMARY` (tóm tắt bài).
3. GIVEN `limit=0`, THEN hiển thị đúng thông báo lỗi, không crashes.
4. GIVEN câu hỏi "SDD khac thap niem tin the nao" (không dấu), THEN vẫn tìm được heading có dấu (FR-011).

### User Story 2 — So sánh hai chiến lược (P2)

WHEN tester bấm "So sánh" THEN the app SHALL chạy **cả `default` và `global`** với cùng tham số và hiển thị
hai cột cạnh nhau, kèm thời gian từng bên.

**Acceptance**: hai cột có cùng bộ tham số trong phần "tham số đã dùng".

### User Story 3 — Chỉ đọc, chạy cục bộ (P3)

The app SHALL chỉ đọc `tools/_cache/kbgraph/kbgraph.db` và `gold/`; SHALL NOT ghi vào `bronze/`, `silver/`,
`gold/`, `serving/`, `tools/_cache/` (kế thừa FR-006). SHALL chạy offline (model local, không gọi mạng —
kế thừa FR-007). SHALL bind **127.0.0.1** với `--port` (mặc định 8765).

## Yêu cầu chức năng

- **FR-1**: One page web UI với các trường ở US1 và hai nút **Truy xuất** / **So sánh default vs global**.
- **FR-2**: Kết quả render phía client từ JSON; nội dung gold hiển thị dạng nguyên văn (không render HTML).
- **FR-3**: Mỗi lần truy xuất ghi **thời gian** và tham số đã dùng.
- **FR-4**: Tham số sai SHALL trả lỗi có thông báo của tool, không làm sập app.

## Yêu cầu phi chức năng

- Chỉ stdlib (`http.server`, `json`, `re`…) + `kblib` + fastembed (đã có trong môi trường uv).
- Lần gọi đầu chậm được chấp nhận và phải ghi chú trên giao diện: nạp model ~2,6 s; `global` nhúng tóm tắt
  bài một lần (~20–30 s); các lần sau trong cùng tiến trình < 1 s.

## Out of scope

- Lưu lịch sử câu hỏi / phiên; xác thực, phân quyền; chạy `eval`; sửa bất kỳ dữ liệu nào; đóng gói/exe;
  truy cập từ máy khác (chỉ 127.0.0.1).

## Ghi chú triển khai (Pha 4)

- **Tầng 1**: `api_retrieve(args)` và `api_info()` là hàm thuần nhận tham số kiểu đã parse — unit test bằng
  `FakeEmbedder` trên fixture (không mạng); test các trường hợp lỗi tham số.
- **Tầng 2**: scan tĩnh kiểu `test_kbgraph_static`: app chỉ import stdlib + `kblib`, không ghi file nào
  ngoài stdout/HTTP body.
- **Tầng 3**: verification bằng `Invoke-WebRequest`/`curl` trên app chạy thật: `checks/us4-app-run.md`.
