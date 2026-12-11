---
doc_id: sdd-wms-audit-mr-description
title: "GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-mr-description.md"
bronze_sha1: 938f25a4be3f
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/checks/mr-description.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view

Bản nháp mô tả merge request GORIC-3687: tóm tắt thay đổi, constitution 1.1.0 cần duyệt riêng, kết quả kiểm UAT và việc còn mở. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view | L1-2 | — | Mô tả merge request GORIC-3687 cho fact, dim, view. | [[sdd-wms-audit-implementation#Mô tả MR]] |
| s2 | GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view > Tóm tắt | L3-17 | prose, table | Tóm tắt 3 bảng và notebook, kèm job, notebook đối soát, `docs/constitution-evidence.md`. | [[sdd-wms-audit-implementation#Mô tả MR: Tóm tắt]] |
| s3 | GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view > Tài liệu | L18-25 | prose | Tài liệu: thư mục spec và nguồn nghiệp vụ (DRD v11, file Excel, design 1.1). | [[sdd-wms-audit-implementation#Mô tả MR: Tài liệu]] |
| s4 | GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view > Thay đổi constitution (cần tech lead duyệt riêng) | L26-34 | prose | Thay đổi constitution 1.1.0 (C2 bỏ YAML, C4 bỏ DDL trong `schema_manager/`, thêm "Chưa quy định" #8) cần tech lead duyệt bằng MR riêng. | [[sdd-wms-audit-implementation#Mô tả MR: Thay đổi constitution (cần tech lead duyệt riêng)]] |
| s5 | GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view > Kiểm tra trên UAT (chạy tay, không bundle deploy) | L35-53 | prose, table | Bảng kết quả kiểm trên UAT (fact, dim, view, US3, đối soát đạt; SC-004/006 chưa) và các thao tác ghi đã làm có duyệt. | [[sdd-wms-audit-implementation#Mô tả MR: Kiểm tra trên UAT (chạy tay, không bundle deploy)]] |
| s6 | GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view > Chưa làm / còn mở | L54-74 | prose | Còn mở: config_table (T003/T004), nguồn prod (R1), dim không PK, các câu hỏi Q2–Q10, email báo lỗi trống, token API ghi cứng ngoài phạm vi. | [[sdd-wms-audit-implementation#Mô tả MR: Chưa làm / còn mở]] |
