---
doc_id: vaccine-dataplatform-constitution
title: "Constitution — vaccine_dataplatform"
bronze: "bronze/sdd-wms-audit-trail/vaccine-dataplatform-constitution.md"
bronze_sha1: 67936d70086c
source_url: "file:///C:/Users/DatLM11/Documents/poc/.specify/memory/constitution.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Constitution — vaccine_dataplatform

Constitution 1.1.0 của repo vaccine_dataplatform: 11 luật C1–C11 viết theo EARS (7 quy ước, 4 mục tiêu), việc cần phán đoán, 8 điểm chưa quy định, thứ tự ưu tiên, cách sửa và lịch sử phiên bản. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Constitution — vaccine_dataplatform | L1-28 | table, prose | Thông tin constitution: phiên bản 1.1.0, phê duyệt 2026-11-26, rút từ commit `e75b6628`; nhãn QUY ƯỚC / MỤC TIÊU; bảng 11 luật C1–C11. | [[vaccine-dataplatform-constitution#Constitution]] |
| s2 | Constitution — vaccine_dataplatform > Luật quy ước | L29-44 | prose | Luật quy ước C1–C7 viết theo EARS: `setup_catalog()`; chạy qua `load_table` và có dòng `config_table` (không bắt buộc YAML); gold không đọc `vac_lnd`, serving không đọc `vac_lnd`/`vac_stg`; checksum + `etl_*` + hàm ghi chung (không bắt buộc DDL trong `schema_manager/`); `[fromDate, toDate)`; landing không reset; secret scope, `run_as`, `${var.is_paused}`. | [[vaccine-dataplatform-constitution#Constitution: Luật quy ước]] |
| s3 | Constitution — vaccine_dataplatform > Luật mục tiêu | L45-54 | prose | Luật mục tiêu C8–C11: giờ Việt Nam tường minh; khóa chính trùng thì báo lỗi và không ghi; khóa join phía dim duy nhất; chạy lại cho cùng kết quả. | [[vaccine-dataplatform-constitution#Constitution: Luật mục tiêu]] |
| s4 | Constitution — vaccine_dataplatform > Việc cần phán đoán | L55-59 | prose | Việc cần phán đoán: chọn `full_load` hay `incremental_load`; dedup phải ghi lý do. | [[vaccine-dataplatform-constitution#Constitution: Việc cần phán đoán]] |
| s5 | Constitution — vaccine_dataplatform > Chưa quy định | L60-72 | prose | 8 điểm chưa quy định (gold đọc serving, decimal/double, PK/CLUSTER BY/COMMENT, xóa-ghi hay giao dịch, PII ở serving, retry/timeout/email, quyền ghi của agent, nơi đặt DDL); gặp thì ghi lựa chọn vào spec. | [[vaccine-dataplatform-constitution#Constitution: Chưa quy định]] |
| s6 | Constitution — vaccine_dataplatform > Thứ tự ưu tiên | L73-78 | prose | Thứ tự ưu tiên: constitution thắng spec/plan/code; ngoại lệ ghi luật, lý do, người duyệt; ngoại lệ lặp lại là dấu hiệu nên sửa luật. | [[vaccine-dataplatform-constitution#Constitution: Thứ tự ưu tiên]] |
| s7 | Constitution — vaccine_dataplatform > Sửa constitution | L79-88 | prose | Sửa constitution: MR riêng có tech lead duyệt; luật mới kèm dẫn chứng và cách máy kiểm tra; MAJOR/MINOR/PATCH. | [[vaccine-dataplatform-constitution#Constitution: Sửa constitution]] |
| s8 | Constitution — vaccine_dataplatform > Lịch sử thay đổi | L89-95 | table | Lịch sử: 1.0.0 bản đầu; 1.1.0 nới C2, C4, thêm "Chưa quy định" #8, chờ tech lead duyệt. | [[vaccine-dataplatform-constitution#Constitution: Lịch sử thay đổi]] |
