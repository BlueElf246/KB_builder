---
doc_id: sdd-wms-audit-check-run-us1
title: "US1 — kết quả chạy"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-check-run-us1.md"
bronze_sha1: a06c3b1d9e56
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/checks/run-us1.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# US1 — kết quả chạy

Nhật ký chạy US1 trên UAT: validate bundle, upload notebook, 5 lần chạy tay (một lần lỗi `to_date`), kết quả check F/D/V, schema và mẫu báo cáo. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | US1 — kết quả chạy | L1-2 | — | Nhật ký chạy US1 gồm T010, T005, T011. | [[sdd-wms-audit-implementation#Chạy US1]] |
| s2 | US1 — kết quả chạy > T010 — bundle validate -t uat | L3-11 | prose | T010 `bundle validate -t uat` đạt, 1 cảnh báo có sẵn về thư mục `/Workspace/Shared/bundle_share` ghi được bởi mọi user. | [[sdd-wms-audit-implementation#Chạy US1: T010 — bundle validate -t uat]] |
| s3 | US1 — kết quả chạy > T005 — upload notebook | L12-18 | prose | T005 upload 3 notebook vào `/Users/datlm11@fpt.com/wms_audit/` bằng `workspace import`, không đụng thư mục chung. | [[sdd-wms-audit-implementation#Chạy US1: T005 — upload notebook]] |
| s4 | US1 — kết quả chạy > T011 — chạy tay trên UAT (2026-11-26) | L19-38 | prose, table | T011 chạy tay bằng `jobs submit` trên cluster `Dev_Compute` (cluster bundle là SINGLE_USER của `uat-push-data`); 5 lần chạy, lần fact đầu lỗi `TypeError: 'str' object is not callable` do biến `to_date` che hàm Spark, đổi tên thành `window_from`/`window_to`. | [[sdd-wms-audit-implementation#Chạy US1: T011 — chạy tay trên UAT (2026-11-26)]] |
| s5 | US1 — kết quả chạy > T011 — chạy tay trên UAT (2026-11-26) > Kết quả check (sau lần chạy 3–4) | L39-61 | table | Bảng kết quả check F1–F6, D1–D6, V1–V7 đều đạt: 18/18 dòng, giờ +7, dim 60 dòng, F6 cùng `sum(hash(record_checksum)) = 13842417428`; V5 chưa có dữ liệu SYSTEM/JOB. | [[sdd-wms-audit-implementation#Chạy US1: Kết quả check (sau lần chạy 3–4)]] |
| s6 | US1 — kết quả chạy > T011 — chạy tay trên UAT (2026-11-26) > Schema sau khi tạo lại | L62-66 | prose | Schema sau khi tạo lại: fact 15 cột có PK `audit_id` và partition; dim dùng bảng cũ nên không có PK khai báo. | [[sdd-wms-audit-implementation#Chạy US1: Schema sau khi tạo lại]] |
| s7 | US1 — kết quả chạy > T011 — chạy tay trên UAT (2026-11-26) > Mẫu báo cáo (6 dòng đầu, sắp theo occurred_at, trace_seq) | L67-77 | table | Mẫu 6 dòng báo cáo luồng Nhập hàng NCC (Tạo chứng từ, Hoàn tất kiểm đếm) với số chứng từ, người thao tác `mã-tên`, giờ VN. | [[sdd-wms-audit-implementation#Chạy US1: Mẫu báo cáo (6 dòng đầu, sắp theo occurred_at, trace_seq)]] |
| s8 | US1 — kết quả chạy > T011 — chạy tay trên UAT (2026-11-26) > Chưa kiểm | L78-82 | prose | Chưa kiểm SC-004 (cần quyền đọc MongoDB) và SC-006 (cần người xem màn hình WMS). | [[sdd-wms-audit-implementation#Chạy US1: Chưa kiểm]] |
