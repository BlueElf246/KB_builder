---
doc_id: sdd-wms-audit-contract-fact
title: "Contract: vac_dw.fact_wms_audit_log"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-contract-fact.md"
bronze_sha1: 1b2f3ac5421c
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/contracts/fact_wms_audit_log.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Contract: vac_dw.fact_wms_audit_log

Hợp đồng dữ liệu của `vac_dw.fact_wms_audit_log`: tham số đầu vào, bất biến F1–F6 viết bằng SQL và hành vi lỗi. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Contract: vac_dw.fact_wms_audit_log | L1-4 | prose | Bên dùng contract fact là view báo cáo; dẫn tới schema trong data model. | [[sdd-wms-audit-spec#Contract fact]] |
| s2 | Contract: vac_dw.fact_wms_audit_log > Đầu vào | L5-14 | table | Tham số đầu vào: `tableName`, `primaryKey`, `loadType` (notebook không dùng, luôn upsert), `fromDate`/`toDate`, `sourceTable` mặc định `lc_test.lc_audit_log_audit_log` mà `load_table` không truyền. | [[sdd-wms-audit-spec#Contract fact: Đầu vào]] |
| s3 | Contract: vac_dw.fact_wms_audit_log > Bất biến (kiểm sau mỗi lần chạy) | L15-25 | table | Bất biến F1–F6 kèm SQL và kỳ vọng: không trùng `audit_id`, đủ dòng so với stg, giờ VN = UTC + 7, cột bắt buộc không NULL, mã kho viết hoa, chạy lại không đổi checksum. | [[sdd-wms-audit-spec#Contract fact: Bất biến (kiểm sau mỗi lần chạy)]] |
| s4 | Contract: vac_dw.fact_wms_audit_log > Hành vi lỗi | L26-33 | table | Hành vi lỗi: trùng `audit_id` thì raise và không ghi (C9); `schemaVersion` khác 1 chỉ cảnh báo; cửa sổ rỗng kết thúc thành công. | [[sdd-wms-audit-spec#Contract fact: Hành vi lỗi]] |
