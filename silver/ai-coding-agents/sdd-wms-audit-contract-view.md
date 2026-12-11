---
doc_id: sdd-wms-audit-contract-view
title: "Contract: vac_serving.view_wms_audit_trail_report"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-contract-view.md"
bronze_sha1: c0e91fd1d7db
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/contracts/view_wms_audit_trail_report.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Contract: vac_serving.view_wms_audit_trail_report

Hợp đồng dữ liệu của `vac_serving.view_wms_audit_trail_report`: thứ tự cột template, bất biến V1–V7 và ví dụ nghiệm thu. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Contract: vac_serving.view_wms_audit_trail_report | L1-4 | prose | Bên dùng contract view là báo cáo / dashboard Audit trail Kho Tổng Vaccine của QA. | [[sdd-wms-audit-spec#Contract view]] |
| s2 | Contract: vac_serving.view_wms_audit_trail_report > Cột cho người dùng (template Excel 7 cột) | L5-10 | prose | Thứ tự cột hiển thị theo template Excel 7 cột (STT báo cáo tự tính, Diễn giải cho ISC không phải dữ liệu) và thứ tự dòng `occurred_at`, `trace_seq`. | [[sdd-wms-audit-spec#Contract view: Cột cho người dùng (template Excel 7 cột)]] |
| s3 | Contract: vac_serving.view_wms_audit_trail_report > Bất biến | L11-22 | table | Bất biến V1–V7 kèm SQL: 1 dòng/`audit_id`, số dòng view = fact, nhãn không trống, định dạng giờ, `system` cho SYSTEM/JOB, tỷ lệ kho không khớp (Q6), `actor` NULL. | [[sdd-wms-audit-spec#Contract view: Bất biến]] |
| s4 | Contract: vac_serving.view_wms_audit_trail_report > Ví dụ nghiệm thu (spec US1) | L23-30 | table, prose | Ví dụ nghiệm thu US1: dòng `Nhập hàng NCC | 12345 | In lại tem QR | 345-Lê Nguyễn Thanh Trúc | 2026-12-01 10:00:00` từ `occurredAt` 03:00 UTC. | [[sdd-wms-audit-spec#Contract view: Ví dụ nghiệm thu (spec US1)]] |
