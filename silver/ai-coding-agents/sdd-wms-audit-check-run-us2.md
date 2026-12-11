---
doc_id: sdd-wms-audit-check-run-us2
title: "US2 — kết quả chạy (2026-11-26)"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-check-run-us2.md"
bronze_sha1: 8368a0b0843b
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/checks/run-us2.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# US2 — kết quả chạy (2026-11-26)

Nhật ký chạy US2: thêm join dim kho bỏ mã rỗng và cột lọc; kiểm V1, V2, V6 và lọc theo kho / giờ / thao tác. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | US2 — kết quả chạy (2026-11-26) | L1-2 | — | Nhật ký chạy US2 gồm T012, T013. | [[sdd-wms-audit-implementation#Chạy US2]] |
| s2 | US2 — kết quả chạy (2026-11-26) > T012 — sửa view | L3-9 | prose | T012 sửa view: left join `lc_dw.dim_warehouse` với `warehouse_code <> ''` để không nhân dòng (C10), thêm 5 cột lọc, không dùng `shop_type`. | [[sdd-wms-audit-implementation#Chạy US2: T012 — sửa view]] |
| s3 | US2 — kết quả chạy (2026-11-26) > T013 — chạy tay trên UAT | L10-35 | prose, table | T013 chạy view (run `469682118825807`), 13 cột; V1, V2, V6 (0%) đạt; lọc theo kho `57000001`, giờ VN 09:00–10:00 và `COMPLETE_COUNT` khớp nguồn; bảng 4 kho có tên. | [[sdd-wms-audit-implementation#Chạy US2: T013 — chạy tay trên UAT]] |
