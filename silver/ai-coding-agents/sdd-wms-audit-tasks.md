---
doc_id: sdd-wms-audit-tasks
title: "Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving"
bronze: "bronze/sdd-wms-audit-trail/sdd-wms-audit-tasks.md"
bronze_sha1: cfe68fe74b20
source_url: "file:///C:/Users/DatLM11/Documents/poc/specs/001-wms-audit-trail/tasks.md"
doc_type: note
topic: ai-coding-agents
topics_secondary: [drd-fpt-retail]
language: vi
indexed: 2026-11-26
---

# Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving

Danh sách 20 task theo phase và user story (Setup, Foundational, US1 MVP, US2, US3, Polish, Phase 7 hoãn), kèm trạng thái [X], phụ thuộc và chiến lược triển khai. Bản chụp từ repo `poc` ngày 2026-11-26, use-case áp dụng SDD (Spec Kit) cùng tháp niềm tin cho feature audit trail WMS.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving | L6-25 | prose, table | Đầu tasks: tài liệu đầu vào, không TDD, chia theo user story; bảng sửa 2026-11-26 (chỉ UAT chạy tay, nguồn `lc_test`, config hoãn, constitution 1.1.0, các task bị bỏ). | [[sdd-wms-audit-implementation#Tasks]] |
| s2 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Format: [ID] [P?] [Story] Description | L26-30 | prose | Quy ước định dạng task `[ID] [P?] [Story]`. | [[sdd-wms-audit-implementation#Tasks: Format: ID P? Story Description]] |
| s3 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Quy tắc chung cho mọi notebook | L31-40 | prose | Quy tắc chung cho notebook: cell mô tả đầu file, `shared_udf`, `setup_catalog()`, không ghi cứng catalog/secret, widget có giá trị mặc định để chạy tay. | [[sdd-wms-audit-implementation#Tasks: Quy tắc chung cho mọi notebook]] |
| s4 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Phase 1: Setup | L41-46 | prose | Phase 1 T001: tạo thư mục `wms_audit` trùng `domain`. | [[sdd-wms-audit-implementation#Tasks: Phase 1: Setup]] |
| s5 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Phase 2: Foundational (Blocking Prerequisites) | L47-56 | prose | Phase 2 T002: kiểm điều kiện trước trên UAT (chỉ đọc), checkpoint nguồn đọc được và `dim_warehouse` không trùng khóa. | [[sdd-wms-audit-implementation#Tasks: Phase 2: Foundational (Blocking Prerequisites)]] |
| s6 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Phase 3: User Story 1 - Xem toàn bộ thao tác theo số chứng từ (Priority: P1) 🎯 MVP | L57-112 | prose | Phase 3 US1 (MVP): T006 dim seed 60 dòng, T007 fact (DDL, widget, lọc, 11 cột, kiểm trùng, upsert), T008 view, T009 job, T010 validate, T005 upload, T011 chạy tay; ghi chú dim 60 dòng. | [[sdd-wms-audit-implementation#Tasks: Phase 3: User Story 1 - Xem toàn bộ thao tác theo số chứng từ (Priority: P1) MVP]] |
| s7 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Phase 4: User Story 2 - Lọc theo luồng, thao tác, người, kho, thời gian (Priority: P2) | L113-126 | prose | Phase 4 US2: T012 thêm join `dim_warehouse` (bỏ mã rỗng) và cột lọc; T013 chạy lại view, kiểm V2/V6. | [[sdd-wms-audit-implementation#Tasks: Phase 4: User Story 2 - Lọc theo luồng, thao tác, người, kho, thời gian (Priority: P2)]] |
| s8 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Phase 5: User Story 3 - Thao tác chưa có nhãn vẫn hiện (Priority: P3) | L127-140 | prose | Phase 5 US3: T014 `coalesce` về mã thô; T015 xóa tạm nhãn để kiểm rồi khôi phục. | [[sdd-wms-audit-implementation#Tasks: Phase 5: User Story 3 - Thao tác chưa có nhãn vẫn hiện (Priority: P3)]] |
| s9 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Phase 6: Polish & Cross-Cutting Concerns | L141-159 | prose | Phase 6 Polish: T016 cảnh báo `schemaVersion`, T017 notebook đối soát, T018 chạy kiểm cuối, T019 `docs/constitution-evidence.md`, T020 mô tả MR. | [[sdd-wms-audit-implementation#Tasks: Phase 6: Polish & Cross-Cutting Concerns]] |
| s10 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Phase 7: Hoãn — làm khi deploy qua Jenkins | L160-181 | prose, table | Phase 7 hoãn tới khi deploy qua Jenkins: T003 insert 3 dòng config vào `vac_test.config_table_1`, T004 insert vào `vac_dw.config_table` / `vac_serving.config_table`. | [[sdd-wms-audit-implementation#Tasks: Phase 7: Hoãn — làm khi deploy qua Jenkins]] |
| s11 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Dependencies & Execution Order | L182-199 | prose | Thứ tự phụ thuộc giữa phase và task, task song song được. | [[sdd-wms-audit-implementation#Tasks: Dependencies & Execution Order]] |
| s12 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Parallel Example: User Story 1 | L200-208 | code:text | Ví dụ chạy song song trong US1: T006, T007, T009 rồi T008 → T005 → T011. | [[sdd-wms-audit-implementation#Tasks: Parallel Example: User Story 1]] |
| s13 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Implementation Strategy | L209-216 | prose | Chiến lược: Phase 1–2, US1 dừng kiểm, US2, US3, Polish, Phase 7 khi deploy. | [[sdd-wms-audit-implementation#Tasks: Implementation Strategy]] |
| s14 | Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving > Notes | L217-222 | prose | Ghi chú: không `bundle deploy`, không ghi prod, ghi config và chạy notebook cần duyệt, không chạy `insert_*_config_table.py`, không commit khi chưa yêu cầu; FR-019 và nguồn prod ngoài phạm vi. | [[sdd-wms-audit-implementation#Tasks: Notes]] |
