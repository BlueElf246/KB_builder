---
doc_id: sdd-wms-audit-research
title: "Research: Audit trail giao dịch Kho Tổng Vaccine"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-research.md"
bronze_sha1: 1124efd9347b
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/research.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Research: Audit trail giao dịch Kho Tổng Vaccine

Research Phase 0: 11 quyết định thiết kế R1–R11 (nguồn theo môi trường, config, múi giờ, seed, kiểm trùng, DDL, job, view, phân quyền, cảnh báo version, cách kiểm tra) và cách xử lý câu hỏi còn mở. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Research: Audit trail giao dịch Kho Tổng Vaccine | L1-6 | prose | Mở đầu research Phase 0: mỗi mục ghi quyết định, lý do, phương án loại; mục cuối ghi cách xử lý các NEEDS CLARIFICATION. | [[sdd-wms-audit-plan#Research]] |
| s2 | Research: Audit trail giao dịch Kho Tổng Vaccine > R1. Bảng nguồn theo môi trường | L7-21 | prose | R1 nguồn theo môi trường: đọc view UAT `lc_test.lc_audit_log_audit_log` qua widget `sourceTable` mặc định; `load_table` chỉ truyền 5 tham số nên luôn dùng mặc định; bỏ biến bundle; nguồn prod `lc_stg` còn mở (lệch tinh thần C1). | [[sdd-wms-audit-plan#Research: R1. Bảng nguồn theo môi trường]] |
| s3 | Research: Audit trail giao dịch Kho Tổng Vaccine > R2. Vị trí code, domain và config | L22-34 | prose | R2 vị trí code và config: thư mục `wms_audit/`, domain trùng tên thư mục, không khai YAML (C2 1.1.0), dòng config vào `vac_test.config_table_1`; xung đột vì `load_table` đọc `vac_dw.config_table` / `vac_serving.config_table`; chốt insert cả hai; job riêng. | [[sdd-wms-audit-plan#Research: R2. Vị trí code, domain và config]] |
| s4 | Research: Audit trail giao dịch Kho Tổng Vaccine > R3. Đổi múi giờ | L35-46 | prose | R3 múi giờ: `occurred_at = from_utc_timestamp(occurredAt, 'Asia/Ho_Chi_Minh')`, không đổi `ingestedAt`; cửa sổ lọc theo UTC lệch 7 tiếng nhưng không mất dòng nhờ upsert. | [[sdd-wms-audit-plan#Research: R3. Đổi múi giờ]] |
| s5 | Research: Audit trail giao dịch Kho Tổng Vaccine > R4. Seed dim (60 dòng) | L47-63 | prose | R4 seed dim 60 dòng bằng `createDataFrame` theo registry §5.5; `is_bu_required` true cho thao tác khớp sheet, false cho bước ❓ (Q10); upsert không xóa dòng bị bỏ. | [[sdd-wms-audit-plan#Research: R4. Seed dim (60 dòng)]] |
| s6 | Research: Audit trail giao dịch Kho Tổng Vaccine > R5. Kiểm khóa trùng trước khi ghi (C9) | L64-73 | prose | R5 kiểm trùng trước khi ghi: so `count` với `distinct count`, raise kèm 10 khóa; không dùng `dropDuplicates` để che lỗi tầng trước. | [[sdd-wms-audit-plan#Research: R5. Kiểm khóa trùng trước khi ghi (C9)]] |
| s7 | Research: Audit trail giao dịch Kho Tổng Vaccine > R6. DDL | L74-86 | prose | R6 DDL: theo C4 1.1.0, mỗi notebook tự `CREATE TABLE IF NOT EXISTS` (PK, partition, COMMENT) rồi luôn upsert; không dùng mẫu `tableExists` → `full_refresh` vì mất PK/partition/COMMENT; thuộc "Chưa quy định" #8. | [[sdd-wms-audit-plan#Research: R6. DDL]] |
| s8 | Research: Audit trail giao dịch Kho Tổng Vaccine > R7. Job | L87-100 | prose | R7 job `VAC_WAREHOUSE_WMS_AUDIT`: dim và fact song song qua `transform/gold/load_table`, view phụ thuộc hai task; `max_retries: 1`, `timeout_seconds: 3600`, lịch tạm 06:00 chờ Q5. | [[sdd-wms-audit-plan#Research: R7. Job]] |
| s9 | Research: Audit trail giao dịch Kho Tổng Vaccine > R8. View: tạo bằng notebook | L101-109 | prose | R8 view tạo bằng notebook `CREATE OR REPLACE VIEW` theo mẫu `view_dim_employee`, dòng config `type: view`; không checksum. | [[sdd-wms-audit-plan#Research: R8. View: tạo bằng notebook]] |
| s10 | Research: Audit trail giao dịch Kho Tổng Vaccine > R9. Phân quyền theo kho và họ tên nhân viên (Q3) | L110-117 | prose | R9 hoãn phân quyền theo kho (FR-019, Q3); giữ `warehouse_code` để dùng row filter hoặc lọc dashboard sau; cần người duyệt việc hoãn. | [[sdd-wms-audit-plan#Research: R9. Phân quyền theo kho và họ tên nhân viên (Q3)]] |
| s11 | Research: Audit trail giao dịch Kho Tổng Vaccine > R10. Cảnh báo schemaVersion mới (Q9) | L118-125 | prose | R10 `schemaVersion` mới: đếm và `print` cảnh báo, vẫn nạp; kênh báo chờ Q9; không raise. | [[sdd-wms-audit-plan#Research: R10. Cảnh báo schemaVersion mới (Q9)]] |
| s12 | Research: Audit trail giao dịch Kho Tổng Vaccine > R11. Kiểm tra (không có test tự động trong CI) | L126-133 | prose | R11 kiểm tra: notebook đối soát `unit_test/gold/reconcile_wms_audit_log.py` chạy check trong contracts, chạy tay trên UAT, nộp kết quả kèm MR; so Mongo làm tay. | [[sdd-wms-audit-plan#Research: R11. Kiểm tra (không có test tự động trong CI)]] |
| s13 | Research: Audit trail giao dịch Kho Tổng Vaccine > Câu hỏi còn mở | L134-146 | table | Bảng cách plan xử lý câu hỏi còn mở Q2–Q7, Q9, Q10 và cái gì bị chặn. | [[sdd-wms-audit-plan#Research: Câu hỏi còn mở]] |
