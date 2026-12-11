---
doc_id: sdd-wms-audit-check-precheck
title: "T002 — Kiểm điều kiện trước trên UAT"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-check-precheck.md"
bronze_sha1: 38d95232d5e5
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/checks/precheck.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# T002 — Kiểm điều kiện trước trên UAT

Kết quả kiểm điều kiện trước (T002) trên UAT: nguồn 18 dòng, mã kho rỗng bị trùng, bảng fact cũ sai schema, và việc DROP bảng cũ đã được duyệt. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | T002 — Kiểm điều kiện trước trên UAT | L1-8 | prose | Thông tin lần kiểm T002: ngày 2026-11-26, workspace UAT, warehouse `3b9aa14f9a51b940`, chỉ đọc. | [[sdd-wms-audit-implementation#Precheck]] |
| s2 | T002 — Kiểm điều kiện trước trên UAT > Kết quả | L9-18 | table | Kết quả 4 check: view nguồn 18 dòng không trùng `_id`, schema đủ; `dim_warehouse` 30.498 dòng trùng 15 chỉ ở mã rỗng; múi giờ phiên `Etc/UTC`; 3 bảng đích đã tồn tại 0 dòng. | [[sdd-wms-audit-implementation#Precheck: Kết quả]] |
| s3 | T002 — Kiểm điều kiện trước trên UAT > Chi tiết các điểm ⚠️ | L19-32 | prose | Chi tiết: mã kho rỗng sẽ nhân dòng 15 lần nếu join không bỏ; bảng fact cũ (2026-11-13, GORIC-3861) có 37 cột schema cũ nên `CREATE TABLE IF NOT EXISTS` sẽ bỏ qua; đề xuất xóa fact cũ. | [[sdd-wms-audit-implementation#Precheck: Chi tiết các điểm]] |
| s4 | T002 — Kiểm điều kiện trước trên UAT > Xử lý sau precheck | L33-38 | table | Xử lý sau precheck: `DROP TABLE` fact cũ (0 dòng) được datlm11 duyệt; notebook tạo lại ở T011. | [[sdd-wms-audit-implementation#Precheck: Xử lý sau precheck]] |
