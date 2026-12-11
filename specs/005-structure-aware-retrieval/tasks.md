# Tasks: structure-aware retrieval (005) — chỉ còn US2 (US1 đã bỏ)

US1 (cột FTS theo loại nội dung) **đã bỏ theo quyết định người dùng 2026-12-11** — 3 lần đo không tăng
recall (chi tiết: `checks/us1-structure.md`). Các task T002–T005, T008 (phần code/FTS), T011 (phần code)
đã revert; dưới đây là trạng thái cuối.

## US1 — ĐÃ BỎ (revert)

- [x] T001 [tầng 3] eval nền "trước" — xong 2026-12-10: global 82,5/89,7; default 79,8/87,8
- [x] T002–T005 silverread + splitsect + test — đã xong rồi **xoá** khi revert US1
- [x] T006 [tầng 1] cha theo cấp heading — **giữ** (thuộc US2)
- [x] T007 [tầng 1] schema v3/v4 + migration — xong; khi revert còn lại phần `parent_id` (v3), bỏ `fts_code`
- [x] T008 [tầng 1] nối build + query — phần `parent` giữ; phần code/FTS đã gỡ
- [x] T009 [tầng 2] scan tĩnh — giữ; gỡ 2 module US1 khỏi MODULES
- [x] T010 [tầng 3] migration thật — xong (v2→v4 rồi hạ v4→v3); vector 0 tính lại / 3.355 dùng lại
- [x] T011 [tầng 3] eval cổng — US1 không đạt (3 lần đo) → bỏ US1; US2 đo lại: bằng đúng baseline
- [x] T012 [tầng 3] walkthrough `parent` — xong 2026-12-11 (CLI + JSON)
- [x] T013 docs contracts — xong (đã cập nhật store v3/v4; giờ về v3 + `Hit.parent`)
- [x] T015 [tầng 1] hiển thị `parent` ở CLI (`[thuộc mục: …]` trong bảng + đầu khối nội dung) và app thử
  US2 (`↳ thuộc mục: …`) — xong 2026-12-11

## US2 — Parent-child context (còn hiệu lực)

- [x] T006 build gán `parent_id` theo cấp heading (stack; `content_headings` bỏ H1)
- [x] T008 `Hit.parent` + `_parent_of` cho cả hai nhánh tạo hit (`retrieve`, `_retrieve_global`)
- [x] T012 walkthrough: `read_layer` → parent `2. Module guardrails`; H2 → `{}`
- [x] T015 hiển thị parent ở CLI + app
- [x] T013 docs: `contracts/kblib-api.md` ghi `Hit.parent`; spec 005 ghi acceptance

## Nghiệm thu

- [ ] T016 🛑 **DỪNG — người dùng nghiệm thu**: xem `checks/us2-parent.md`, thử vài query có parent trên
  CLI/app, duyệt hoặc yêu cầu sửa

## Phân tích (tasks ↔ spec)

| Yêu cầu | Task |
| --- | --- |
| US2 acceptance 1 (parent đúng cấp) | T006, T008 |
| US2 acceptance 2 (không fabricate) | T008, T012 |
| US2 acceptance 3 (metadata, không tốn slot) | T008 (`test_structure.test_parent_là_metadata`) |
| US2 acceptance 4 (eval không đổi) | T011 (sau revert) |
| Hiển thị (CLI/app) | T015 |
| US1 | đã bỏ — lý do + số đo ở `checks/us1-structure.md` |
