---
doc_id: sdd-wms-audit-contract-dim
title: "Contract: vac_dw.dim_wms_audit_action"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-contract-dim.md"
bronze_sha1: 01fc51ca0c2d
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/contracts/dim_wms_audit_action.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Contract: vac_dw.dim_wms_audit_action

Hợp đồng dữ liệu của `vac_dw.dim_wms_audit_action`: bất biến D1–D6 và hành vi lỗi của seed. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Contract: vac_dw.dim_wms_audit_action | L1-4 | prose | Bên dùng contract dim là view báo cáo; dẫn tới schema trong data model. | [[sdd-wms-audit-spec#Contract dim]] |
| s2 | Contract: vac_dw.dim_wms_audit_action > Bất biến | L5-15 | table | Bất biến D1–D6 kèm SQL: không trùng (`flow_code`, `action_code`), đúng 60 dòng, 6 luồng, nhãn không NULL, 3 dòng `ref01_stt` NULL, mọi cặp trong fact có trong dim. | [[sdd-wms-audit-spec#Contract dim: Bất biến]] |
| s3 | Contract: vac_dw.dim_wms_audit_action > Hành vi lỗi | L16-22 | table | Hành vi lỗi: seed trùng khóa thì raise (C9); seed bỏ một thao tác thì `upsert` không xóa, phải xóa tay. | [[sdd-wms-audit-spec#Contract dim: Hành vi lỗi]] |
