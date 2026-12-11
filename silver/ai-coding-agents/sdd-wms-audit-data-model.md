---
doc_id: sdd-wms-audit-data-model
title: "Data Model: Audit trail giao dịch Kho Tổng Vaccine"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-data-model.md"
bronze_sha1: ae5a7cd9dbf8
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/data-model.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Data Model: Audit trail giao dịch Kho Tổng Vaccine

Data model Phase 1 của feature: nguồn stg, schema fact 15 cột, dim 60 dòng, dim kho có sẵn và view 13 cột kèm công thức từng cột. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Data Model: Audit trail giao dịch Kho Tổng Vaccine | L1-13 | prose, code:mermaid | Mở đầu data model và sơ đồ mermaid: stg (UTC) → fact theo `ingestedAt`; seed → dim; fact + dim + `lc_dw.dim_warehouse` → view. | [[sdd-wms-audit-spec#Data model]] |
| s2 | Data Model: Audit trail giao dịch Kho Tổng Vaccine > Nguồn: lc_stg.lc_audit_log_audit_log (chỉ đọc) | L14-29 | prose, table | Bảng 9 trường nguồn được dùng: `_id`, `schemaVersion`, `flow`, `action`, `rootDoc.no`, `actor.*`, `warehouse`, `trace.seq`, `occurredAt`/`ingestedAt` (UTC). | [[sdd-wms-audit-spec#Data model: Nguồn: lc_stg.lc_audit_log_audit_log (chỉ đọc)]] |
| s3 | Data Model: Audit trail giao dịch Kho Tổng Vaccine > vac_dw.fact_wms_audit_log | L30-56 | prose, table | Fact: grain 1 dòng/thao tác, PK `audit_id`, partition `occurred_date_vn`, ghi `upsert`; bảng 15 cột (11 nghiệp vụ + 4 kỹ thuật) kèm công thức; DDL chỉ đặt NOT NULL cho `audit_id` và checksum. | [[sdd-wms-audit-spec#Data model: vac_dw.fact_wms_audit_log]] |
| s4 | Data Model: Audit trail giao dịch Kho Tổng Vaccine > vac_dw.dim_wms_audit_action | L57-75 | prose, table | Dim: grain luồng × thao tác, 60 dòng (61 thao tác registry, `INPUT_TEMPERATURE` LCNB có 2 STT 19/22), bảng 11 cột; 6 giá trị `flow_code`. | [[sdd-wms-audit-spec#Data model: vac_dw.dim_wms_audit_action]] |
| s5 | Data Model: Audit trail giao dịch Kho Tổng Vaccine > lc_dw.dim_warehouse (có sẵn, chỉ đọc) | L76-84 | table, prose | Dim kho có sẵn: dùng `warehouse_code` (8 số = shop 5 + subtype 3) và `warehouse_name`; không dùng `shop_type` (NULL với 6 Kho tổng vaccine). | [[sdd-wms-audit-spec#Data model: lc_dw.dim_warehouse (có sẵn, chỉ đọc)]] |
| s6 | Data Model: Audit trail giao dịch Kho Tổng Vaccine > vac_serving.view_wms_audit_trail_report (VIEW) | L85-106 | prose, table | View: grain 1 dòng/`audit_id`; join dim theo cặp khóa và dim kho bỏ mã rỗng; bảng 13 cột kèm công thức (`coalesce` mã thô, `case` ra `system`, `date_format`); STT tính bằng `row_number`; lưu ý `concat` ra NULL khi thiếu tên. | [[sdd-wms-audit-spec#Data model: vac_serving.view_wms_audit_trail_report (VIEW)]] |
