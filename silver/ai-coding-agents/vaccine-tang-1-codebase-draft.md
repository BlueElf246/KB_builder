---
doc_id: vaccine-tang-1-codebase-draft
title: "Tầng 1 — đưa constitution vào code (DRAFT)"
bronze: "bronze/sdd-wms-audit-trail/vaccine-tang-1-codebase-draft.md"
bronze_sha1: fa9af90b8397
source_url: "file:///C:/Users/DatLM11/Documents/poc/docs/tang-1-codebase.draft.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-27
---

# Tầng 1 — đưa constitution vào code (DRAFT)

Draft thiết kế tầng 1 (codebase) của tháp niềm tin cho repo vaccine_dataplatform: module `common/guardrails.py` với các hàm chung (`save_table`, `get_window`, `filter_window`, `join_dim`, `read_layer`, `now_vn`, `table_path`) làm cho luật C1–C10 của constitution 1.1.0 thành đường mặc định, cùng mẫu bundle/cấu hình, luật không giải được ở tầng 1, ràng buộc `shared_udf`, lộ trình và câu hỏi cho người duyệt. Viết 2026-11-26, chưa duyệt.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Tầng 1 — đưa constitution vào code (DRAFT) | L1-15 | table, prose | Trạng thái draft, đi kèm constitution 1.1.0 và evidence; mục tiêu "đường đúng là đường dễ nhất", tầng 2 chặn đường vòng; 3 nguyên tắc chọn việc (chỉ làm luật hàm làm thay được, không đổi hành vi code cũ khi chưa duyệt, không động vào "Chưa quy định"). | [[vaccine-tang-1-codebase#Mục tiêu và nguyên tắc]] |
| s2 | 1. Vì sao cần: một notebook theo luật hôm nay trông thế nào | L16-31 | table, prose | 5 đoạn `fact_wms_audit_log.py` phải tự viết tay (widget ngày, lọc `[from, to)`, kiểm trùng khóa, `etl_*` + `add_checksums` + `upsert`, đổi giờ VN) gắn với C4, C5, C8, C9 và rủi ro khi chép lại (lỗi `to_date`, 15 file `<=`, chỉ 1 notebook kiểm trùng); view phải tự thêm `W.warehouse_code <> ''` vì 15 mã kho rỗng (C10). | [[vaccine-tang-1-codebase#1. Vì sao cần]] |
| s3 | 2. Thiết kế: module `common/guardrails.py` | L32-46 | table | Bảng 8 hàm của module `guardrails` (`table_path`, `get_window`, `filter_window`, `now_vn`/`today_vn`/`VN_TZ`, `assert_unique`, `join_dim`, `read_layer`, `save_table`), đoạn code mỗi hàm thay thế và luật cưỡng chế. | [[vaccine-tang-1-codebase#2. Module guardrails]] |
| s4 | 2. Thiết kế > 2.1 `save_table` — một cửa ghi gold / serving (C4, C9) | L47-73 | code:python, prose | Code `save_table`: chỉ nhận mode `upsert`/`full_refresh`, `assert_unique` trước khi ghi, thêm `etl_date`/`etl_by`, `add_checksums`; notebook không còn tự gọi hàm ghi, C9 thành đường ghi, lỗi chỉ luật và cách sửa, không tự chọn xóa-ghi / `replaceWhere` ("Chưa quy định" #4). | [[vaccine-tang-1-codebase#2.1 save_table]] |
| s5 | 2. Thiết kế > 2.2 `get_window` + `filter_window` (C5, C8) | L74-97 | code:python, prose | Code `get_window` trả `Window(start, end)` nửa mở, mặc định hôm qua → hôm nay giờ VN, báo lỗi khi thiếu một bên hoặc `start >= end`; `filter_window` lọc `>=` và `<`; bỏ biến `to_date`, không có tham số inclusive. | [[vaccine-tang-1-codebase#2.2 get_window và filter_window]] |
| s6 | 2. Thiết kế > 2.3 `join_dim` (C10) | L98-113 | code:python, prose | Code `join_dim`: mặc định bỏ khóa NULL/rỗng phía dim, `assert_unique` khóa dim rồi join; ca thật 15 `warehouse_code` rỗng ở `lc_dw.dim_warehouse` UAT; chi phí thêm một aggregation. | [[vaccine-tang-1-codebase#2.3 join_dim]] |
| s7 | 2. Thiết kế > 2.4 `read_layer` (C3) | L114-129 | code:python, prose | Code `read_layer` với `ALLOWED_READS` (gold: `vac_stg`, `vac_dw`; serving: `vac_dw`, `vac_serving`; gold đọc serving là "Chưa quy định" #1); không bắt được SQL chuỗi, để tầng 2. | [[vaccine-tang-1-codebase#2.4 read_layer]] |
| s8 | 2. Thiết kế > 2.5 Thời gian và catalog (C1, C8) | L130-141 | code:python, prose | Code `now_vn`, `today_vn`, `table_path`; đổi mặc định `get_current_timestamp` từ `Asia/Bangkok` sang `Asia/Ho_Chi_Minh` (cùng +07:00, PATCH). | [[vaccine-tang-1-codebase#2.5 Thời gian và catalog]] |
| s9 | 3. Phần không nằm trong notebook: bundle, cấu hình | L142-151 | table | 5 thay đổi ngoài notebook: `run_as` cấp target `uat`, mẫu job yml (`run_as`, `${var.is_paused}`, retry/timeout chờ #6), mẫu pipeline Kafka `reset.allowed = false`, `get_secret` thay token ghi cứng, mẫu notebook bảng. | [[vaccine-tang-1-codebase#3. Bundle và cấu hình]] |
| s10 | 4. Luật tầng 1 không giải được | L152-159 | table | C2 (nguồn sự thật là `config_table` từ 1.1.0 → tầng 3), C11 (cần chạy thật → tầng 3), C3 trong SQL chuỗi (→ tầng 2). | [[vaccine-tang-1-codebase#4. Luật tầng 1 không giải được]] |
| s11 | 5. Ràng buộc: `shared_udf` không nằm trong repo | L160-168 | prose | 108/112 gold, 129/129 platinum import `shared_udf`; lựa chọn A (đặt trong `shared_udf`) hay B (`common/guardrails.py`), gợi ý B thử trên `wms_audit` rồi chuyển A; phải đọc bản thật `upsert`, `add_checksums`, `load_table` trước. | [[vaccine-tang-1-codebase#5. Ràng buộc shared_udf]] |
| s12 | 6. Lộ trình | L169-181 | table, prose | 6 bước: chọn A/B, viết `guardrails` + unit test, thử trên 3 object `wms_audit` (20 check vẫn 0 fail), mẫu notebook/job + `run_as` uat, constitution MINOR thêm "Kiểm bởi", chuyển sang lint tầng 2; 3 số đo theo dõi. | [[vaccine-tang-1-codebase#6. Lộ trình tầng 1]] |
| s13 | 7. Câu hỏi cho người duyệt | L182-188 | prose | 4 câu hỏi: nơi đặt `guardrails`, `save_table` có bắt buộc cho `view_*`, khóa rỗng có hợp lệ ở bảng nào, `save_table` có kèm `CREATE TABLE IF NOT EXISTS` ("Chưa quy định" #8). | [[vaccine-tang-1-codebase#7. Câu hỏi cho người duyệt]] |
