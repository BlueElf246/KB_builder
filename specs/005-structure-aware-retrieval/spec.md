---
feature: 005-structure-aware-retrieval
status: US1 đã bỏ (revert 2026-12-11) · US2 còn hiệu lực — chờ nghiệm thu
created: 2026-12-10
based_on: specs/002-kb-graph-retrieval (tool kb_retrieve hiện hành)
---

# Feature Specification: structure-aware retrieval — chỉ còn parent-child context

**Input (người dùng)**: sau khi compile 2 bài TreeSearch, chọn triển khai **mục 2** của so sánh — hai điểm
TreeSearch mạnh mà tool `kb_retrieve` chưa có: (a) cột FTS tách theo loại nội dung; (b) parent-child context.
Ngày 2026-12-11 người dùng quyết **bỏ (a), giữ (b)**.

## US1 — Cột FTS theo loại nội dung: **ĐÃ BỎ (revert 2026-12-11)**

Ba lần đo trên vault thật (chi tiết + số ở `checks/us1-structure.md`):

| Lần | Thiết kế | global tune (baseline 82,5) | Kết luận |
| --- | --- | --- | --- |
| 1 | code/front **chung cột** trong `fts` | 82,1 | FTS5 tính doc-length trên mọi cột → đổi điểm cột cũ; quét 18 cấu hình không cứu được |
| 2 | bảng riêng `fts_code` + RRF **ngang hạng** | 79,7 | code hit đẩy lệch seed; 9 trang đổi |
| 3 | bảng riêng + **fallback** (chỉ khi không có seed chính) | 82,5 | giữ baseline nhưng code gần như không tham gia |

Trên bộ eval 34 câu **không có câu nào khớp code** → tính năng không phát huy giá trị, rủi ro perturb cao.
Đã xoá: `fts_code`, `fts_code_search`, `w_code`/`w_front`/`code_rrf_k`, `kblib/silverread.py`,
`kblib/splitsect.py`, toàn bộ test US1; schema hạ v4 → v3. Lý do giữ tài liệu để không làm lại.

## US2 — Parent-child context (còn hiệu lực)

WHEN dựng graph (`build`), THEN mỗi section node SHALL biết section cha trực tiếp (theo cấp heading
H2/H3/H4 — cây trong bài, tương tự `parent_node_id` của TreeSearch). WHEN truy vấn trả về một hit, THEN
kết quả SHALL kèm **tên + id section cha** (`Hit.parent`) để người đọc thấy ngữ cảnh phân cấp.

**Acceptance**:
1. GIVEN heading H3 "Auto CDC" trong bài, cha là H2 "Xử lý dữ liệu đổi" THEN hit "Auto CDC" có `parent`
   = id + title của H2 đó — unit test fixture.
2. GIVEN section cấp cao nhất (không có cha) THEN `parent` rỗng — không fabricate.
3. GIVEN `limit` đầy THEN hiển thị cha KHÔNG tốn slot hit (chỉ metadata).
4. GIVEN cùng vault, WHEN chạy eval trước/sau THEN recall bài **không đổi** (US2 không đụng FTS/seed/duyệt):
   global 82,5/89,7, default 79,8/87,8 — bằng đúng baseline.

## Yêu cầu phi chức năng

- Tất định (FR-009 kế thừa); `build` không gọi mạng; chỉ đọc gold/silver/bronze.
- Schema migration có test (v2 file cũ mở được → v3; hạ 4→3 khi bỏ US1 đều giữ vector).

## Out of scope

- Thay đổi chiến lược `default`/`global` (cơ chế seed/PPR/duyệt giữ nguyên — US2 chỉ thêm metadata hit).
- Trả thêm **nội dung cha** khi trúng mục con ngắn (chỉ trả metadata cha; tự trả nội dung là đổi kết quả,
  cần đo riêng nếu muốn).
- Làm US1 theo hướng khác (muốn thử lại thì phải có câu hỏi eval khớp code trước — hiện bộ eval không có).

## Ghi chú triển khai (Pha 4 — US2)

- Tầng 1: `SectionNode.parent_id` + stack cấp heading trong `build`; `Hit.parent` + `_parent_of`; unit test.
- Tầng 2: `test_kbgraph_static` (không mạng ở module graph/retrieve).
- Tầng 3: eval trước/sau (US2: bằng baseline) + walkthrough `parent` trên query thật → `checks/us2-parent.md`.
