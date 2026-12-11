---
doc_id: sdd-wms-audit-plan
title: "Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-plan.md"
bronze_sha1: 0c4492204eef
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/plan.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving

Implementation plan của feature: bối cảnh kỹ thuật, constitution check hai lần (gate PASS), cấu trúc tài liệu và source code, rủi ro thực thi. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving | L1-6 | prose | Đầu plan: nhánh/thư mục `001-wms-audit-trail` (code ở nhánh `feature/ssd-constitution`), ngày 2026-11-26, link spec. | [[sdd-wms-audit-plan#Plan]] |
| s2 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Summary | L7-16 | prose | Tóm tắt: fact đọc stg có sẵn theo `ingestedAt` và đổi UTC sang giờ VN, dim 60 dòng viết trong notebook, view ghép nhãn và tên kho; chạy qua `load_table`, có dòng `config_table`, job mới; chạy tay và kiểm trên UAT. | [[sdd-wms-audit-plan#Plan: Summary]] |
| s3 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Technical Context | L17-45 | prose | Technical context: PySpark/Spark SQL notebook, `shared_udf` (không trong repo), Delta trong Unity Catalog, kiểm tra bằng SQL vì CI không có test, workspace UAT chạy tay không `bundle deploy`, ràng buộc idempotent và giờ VN, quy mô 3 bảng / 6 luồng / 61 thao tác. | [[sdd-wms-audit-plan#Plan: Technical Context]] |
| s4 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Constitution Check | L46-70 | prose, table | Constitution Check trước Phase 0 và sau thiết kế cho C1–C11 (C1 cảnh báo nguồn mặc định `lc_test`, C2 config_table_1 khác bảng `load_table` đọc, C4 DDL trong notebook); gate PASS; ghi lựa chọn cho "Chưa quy định" #3, #5, #6. | [[sdd-wms-audit-plan#Plan: Constitution Check]] |
| s5 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Project Structure | L71-72 | — | Nhóm cấu trúc dự án: cây tài liệu và cây source code. | [[sdd-wms-audit-plan#Plan: Project Structure]] |
| s6 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Project Structure > Documentation (this feature) | L73-88 | code:text | Cây tài liệu feature: spec, plan, research, data-model, quickstart, contracts (3 file), tasks. | [[sdd-wms-audit-plan#Plan: Documentation (this feature)]] |
| s7 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Project Structure > Source Code (repository root) | L89-102 | code:text, prose | Cây source code: 2 notebook gold và 1 notebook platinum trong `wms_audit/`, job `VAC_WAREHOUSE_WMS_AUDIT.yml`, notebook đối soát `unit_test/gold/`; quyết định cấu trúc theo bản đồ repo. | [[sdd-wms-audit-plan#Plan: Source Code (repository root)]] |
| s8 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Rủi ro thực thi | L103-111 | table | Rủi ro thực thi: `shared_udf` thật có thể khác `common/`; dữ liệu UAT chỉ PO_RECEIPT; nhãn seed chưa chốt (Q10); nguồn A gửi GMT+7 (RISK-02) — kèm cách xử lý. | [[sdd-wms-audit-plan#Plan: Rủi ro thực thi]] |
| s9 | Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Complexity Tracking | L112-115 | prose | Complexity tracking: không có vi phạm constitution. | [[sdd-wms-audit-plan#Plan: Complexity Tracking]] |
