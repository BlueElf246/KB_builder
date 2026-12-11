---

description: "Task list for 001-wms-audit-trail"
---

# Tasks: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving

**Input**: Design documents from `specs/001-wms-audit-trail/`

**Prerequisites**: [plan.md](plan.md), [spec.md](spec.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/), [quickstart.md](quickstart.md)

**Tests**: Spec không yêu cầu TDD, CI không có test. Kiểm tra bằng check trong `contracts/`, notebook đối soát và [quickstart.md](quickstart.md) (R11).

**Organization**: Task chia theo user story. US1 là MVP.

**Sửa 2026-11-26** theo yêu cầu datlm11, đối chiếu với bảng production `vac_serving.stream_agg_vac_shop_daily`:

| Thay đổi | Chi tiết |
| --- | --- |
| Target | Chỉ dùng workspace `uat`, **chạy notebook thủ công** (datlm11, 2026-11-26). Không `bundle deploy`, vì deploy ghi đè thư mục chung `/Shared/bundle_share/...` và job của người khác |
| Nguồn UAT | View `lc_test.lc_audit_log_audit_log` |
| Bảng config | Hoãn (Phase 7): ghi vào `vac_test.config_table_1`, `vac_dw.config_table`, `vac_serving.config_table` khi deploy qua Jenkins |
| Constitution | Lên 1.1.0: bỏ yêu cầu khai báo YAML (C2) và DDL trong `schema_manager/` (C4) |
| Task bị bỏ | Biến bundle `wms_audit_source`, DDL trong `schema_manager/`, 2 task YAML config |

## Format: `[ID] [P?] [Story] Description`

- **[P]**: chạy song song được (khác file, không chờ task chưa xong)
- **[Story]**: US1, US2, US3 theo spec

## Quy tắc chung cho mọi notebook

- Mở đầu bằng `# Databricks notebook source`.
- Cell markdown đầu file ghi grain, khóa, nguồn, link spec (theo mẫu `transform/platinum/core/stream_agg_vac_shop_daily.py`).
- Hàm lấy từ `shared_udf`; catalog lấy bằng `setup_catalog()` (C1).
- Khai báo widget có giá trị mặc định bằng `dbutils.widgets.text(...)` trước khi `get` (`tableName`, `primaryKey`, và với fact thêm `fromDate`, `toDate`, `sourceTable`), để chạy tay được. Khi chạy qua `load_table`, tham số job ghi đè mặc định (mẫu `stream_agg_vac_shop_daily`).
- Không ghi cứng catalog hay secret (C1, C7).

---

## Phase 1: Setup

- [X] T001 Tạo thư mục `transform/gold/wms_audit/` và `transform/platinum/wms_audit/`. Tên thư mục phải trùng `domain` trong config, vì `load_table` chạy `./{domain}/{table_name}`.

---

## Phase 2: Foundational (Blocking Prerequisites)

**⚠️ CRITICAL**: Chưa xong phase này thì không bắt đầu user story

- [X] T002 Kiểm điều kiện trước trên UAT, chỉ đọc, theo `quickstart.md` mục "Điều kiện trước" bước 1–2. Ghi kết quả vào `specs/001-wms-audit-trail/checks/precheck.md`.

**Checkpoint**: Nguồn đọc được, `dim_warehouse` không trùng khóa.

---

## Phase 3: User Story 1 - Xem toàn bộ thao tác theo số chứng từ (Priority: P1) 🎯 MVP

**Goal**: Báo cáo 6 cột dữ liệu của template (cộng STT do báo cáo tự đánh), 1 dòng / thao tác, sắp theo thời gian.

**Independent Test**: Chạy tay 3 notebook trên UAT, lọc view theo một `doc_no`, so với MongoDB theo `rootDoc.no` (SC-004); chạy F1–F6, D1–D5, V1–V5.

- [X] T006 [P] [US1] Tạo `transform/gold/wms_audit/dim_wms_audit_action.py`. **Kết quả:** seed có **60** dòng, không phải 61, vì REF-01 có `INPUT_TEMPERATURE` của `INTERNAL_TRANSFER` ở 2 STT (19, 22); `ref01_stt` lấy 19. datlm11 chốt giữ 60, spec SC-003 và D2 đã sửa.
  - **DDL trong notebook (R6):** cell `CREATE TABLE IF NOT EXISTS {catalog}.vac_dw.dim_wms_audit_action`.
    - Cột theo `data-model.md` → `dim_wms_audit_action.flow_code`, `.flow_name`, `.action_code`, `.action_name`, `.verb`, `.ref01_stt`, `.is_bu_required`, và các cột kỹ thuật.
    - `PRIMARY KEY(flow_code, action_code)`, có `COMMENT`.
  - **Seed:** `spark.createDataFrame` 60 dòng, theo mẫu `transform/gold/camera_ai/dim_camera_ai_vaccine_error.py`.
    - Nội dung lấy từ registry design 1.1 §5.5 (bản đọc được: `research_space/gold/drd-fpt-retail/wms-audit-action-registry.md`).
    - `ref01_stt` NULL với 3 thao tác bổ sung.
    - `is_bu_required` theo R4: `true` cho 15 thao tác khớp sheet, `false` cho các bước có dấu ❓ (Q10).
  - **Kiểm trùng:** khóa (`flow_code`, `action_code`) trùng thì `raise ValueError` kèm danh sách khóa (R5, FR-012).
  - **Ghi:** `add_checksums(df, primary_key)` → `upsert(df, path, primary_key)`. Không gọi `full_refresh` hay `update_load_type`.
- [X] T007 [P] [US1] Tạo `transform/gold/wms_audit/fact_wms_audit_log.py`.
  - **DDL trong notebook (R6):** cell `CREATE TABLE IF NOT EXISTS {catalog}.vac_dw.fact_wms_audit_log`.
    - Cột theo `data-model.md` → `fact_wms_audit_log` (`audit_id` … `etl_by`).
    - `NOT NULL` chỉ cho `fact_wms_audit_log.audit_id`, `.primary_checksum`, `.record_checksum`.
    - `PRIMARY KEY(audit_id)`, `PARTITIONED BY (occurred_date_vn)`, có `COMMENT`.
  - **Widget:** `tableName`, `primaryKey`, `fromDate`, `toDate` (từ `load_table`). Thêm `sourceTable` với `dbutils.widgets.text("sourceTable", "lc_test.lc_audit_log_audit_log")`; `load_table` không truyền widget này, nên luôn dùng mặc định (R1).
  - **Đọc nguồn:** `spark.table(f"{catalog_name}.{source_table}")`, lọc `ingestedAt >= fromDate` và `ingestedAt < toDate` (FR-002, C5). Cửa sổ rỗng thì `dbutils.notebook.exit` thành công, không ghi.
  - **Chọn và đổi cột:** đúng 11 cột theo `data-model.md` → `fact_wms_audit_log.audit_id` … `.trace_seq`.
    - `warehouse_code = upper(warehouse)`.
    - `occurred_at = from_utc_timestamp(occurredAt, 'Asia/Ho_Chi_Minh')` (FR-006).
    - `occurred_date_vn = to_date(occurred_at)`.
    - Không lấy các trường FR-007 liệt kê.
  - **Kiểm trùng:** `audit_id` trùng thì `raise` (FR-003, R5).
  - **Ghi:** `add_checksums(df, primary_key)` → `upsert` (R6).
- [X] T008 [US1] Tạo `transform/platinum/wms_audit/view_wms_audit_trail_report.py`, theo mẫu `transform/platinum/core/view_dim_employee.py`. Dùng `CREATE OR REPLACE VIEW vac_serving.{table_name}`.
  - Chọn từ `vac_dw.fact_wms_audit_log F` left join `vac_dw.dim_wms_audit_action A` theo (`flow_code`, `action_code`).
  - Cột theo `data-model.md` → `view_wms_audit_trail_report.audit_id`, `.transaction_type`, `.doc_no`, `.action_name`, `.actor`, `.action_time`, `.occurred_at`, `.trace_seq`.
    - Ở story này: `transaction_type = A.flow_name`, `action_name = A.action_name`.
  - Không có STT, checksum hay `etl_*` (R8).
- [X] T009 [P] [US1] Tạo `resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml`, theo mẫu `resources/jobs/vac_realtime.yml`.
  - **Tên job:** `name: ${bundle.target}_VAC_WAREHOUSE_WMS_AUDIT`.
  - **Tham số job:** `fromDate`, `toDate`.
  - **Task gold:** `dim_wms_audit_action` và `fact_wms_audit_log` gọi `transform/gold/load_table`.
    - Tham số: `jobGroup: Gold`, `jobName: "{{job.name}}"`, `jobRunID: "{{job.id}}"`, `parentJobRunID: "{{job.run_id}}"`, `tableName`, `fromDate`, `toDate`.
  - **Task platinum:** `view_wms_audit_trail_report` gọi `transform/platinum/load_table` với `jobGroup: Serving`, `depends_on` 2 task gold.
  - **Cluster, retry:** `existing_cluster_id: ${var.cluster_id}`, `max_retries: 1`, `timeout_seconds: 3600`.
  - **Lịch:** `schedule` 06:00 hằng ngày, `timezone_id: Asia/Ho_Chi_Minh`, `pause_status: ${var.is_paused}` (R7; giờ chạy chờ Q5).
  - **Email báo lỗi:** `email_notifications.on_failure` ở cấp job, chờ người duyệt điền địa chỉ.
- [X] T010 [US1] Kiểm file job `resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml` bằng `databricks bundle validate -t uat`. Lệnh này chỉ kiểm cấu hình, không upload hay sửa gì trên workspace. Job **không** được chạy thật ở feature này; kiểm khi team deploy qua Jenkins. Ghi kết quả vào `checks/run-us1.md`.
- [X] T005 [US1] Upload 3 notebook của T006–T008 vào thư mục cá nhân trên workspace UAT, ví dụ `/Users/<email>/wms_audit/`, bằng `databricks workspace import` từng file. **Không** dùng `bundle deploy` và không ghi vào `/Shared/bundle_share/`. `CLAUDE.md` giữ nguyên. (Giữ mã T005 để không đánh số lại; làm sau T008.)
- [X] T011 [US1] Chạy tay trên UAT theo `quickstart.md` mục "Chạy" (cần T005 xong và người duyệt trước khi chạy, vì notebook ghi vào `vac_dw`, `vac_serving` của UAT).
  - Thứ tự: `dim_wms_audit_action` → `fact_wms_audit_log` (widget `fromDate`, `toDate` phủ dữ liệu UAT) → `view_wms_audit_trail_report`.
  - Chạy lại fact cùng cửa sổ lần hai để có kết quả check F6.
  - Check F1–F6, D1–D5, V1–V5; SC-004 cho luồng `PO_RECEIPT`.
  - Ghi cluster đã dùng, widget đã nhập và kết quả vào `checks/run-us1.md`.

**Checkpoint**: MVP xong.

---

## Phase 4: User Story 2 - Lọc theo luồng, thao tác, người, kho, thời gian (Priority: P2)

**Goal**: View có cột lọc và tên kho (FR-015, FR-018).

**Independent Test**: Lọc view theo từng cột, so số dòng với stg cùng điều kiện; chạy V2, V6.

- [X] T012 [US2] Sửa `transform/platinum/wms_audit/view_wms_audit_trail_report.py`.
  - Thêm left join `lc_dw.dim_warehouse W` theo `warehouse_code`, thêm điều kiện `W.warehouse_code <> ''` (mã rỗng bị trùng, xem `checks/precheck.md`).
  - Thêm cột theo `data-model.md` → `view_wms_audit_trail_report.flow_code`, `.action_code`, `.actor_id`, `.warehouse_code`, `.warehouse_name` (FR-015).
  - Không dùng `W.shop_type` (FR-018); không làm mất dòng (FR-017).
- [X] T013 [US2] Upload lại và chạy tay notebook view trên UAT. Ghi kết quả V2, V6 và một lần lọc thử theo kho, theo khoảng thời gian vào `checks/run-us2.md`.

---

## Phase 5: User Story 3 - Thao tác chưa có nhãn vẫn hiện (Priority: P3)

**Goal**: Thiếu nhãn vẫn hiện dòng với mã thô (FR-014, FR-017).

**Independent Test**: Chạy tay trên UAT, dùng cặp (`flow`, `action`) chưa có trong dim; view vẫn có dòng, cột Thao tác hiện mã. Chạy V3, D6.

- [X] T014 [US3] Sửa `transform/platinum/wms_audit/view_wms_audit_trail_report.py`.
  - `transaction_type = coalesce(A.flow_name, F.flow_code)`.
  - `action_name = coalesce(A.action_name, F.action_code)`.
  - Xem `data-model.md` → `view_wms_audit_trail_report.transaction_type`, `.action_name`.
- [X] T015 [US3] Kiểm trên `uat` theo Independent Test ở trên. Khôi phục dim bằng cách chạy tay lại notebook dim sau khi thử. Ghi kết quả vào `checks/run-us3.md`.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T016 (làm cùng T007) Thêm cảnh báo `schemaVersion != 1` vào `transform/gold/wms_audit/fact_wms_audit_log.py` (R10): `print` kèm số dòng, vẫn ghi tiếp.
- [X] T017 [P] Tạo `unit_test/gold/reconcile_wms_audit_log.py` (R11).
  - Chạy check F1–F6, D1–D6, V1–V7 với widget `fromDate`, `toDate`, `sourceTable` (mặc định `lc_test.lc_audit_log_audit_log`).
  - In bảng kết quả; chỉ đọc.
- [X] T018 Upload và chạy tay T017, rồi làm `quickstart.md` mục "Kiểm tra" bước 1–6 trên UAT. Ghi kết quả vào `checks/final.md`.
- [X] T019 [P] Tạo `docs/constitution-evidence.md`. Constitution có link tới file này, nhưng repo chưa có.
  - Lấy từ bản soạn `research_space/implement_idea/vaccine_constitution/constitution-evidence.md`.
  - Cập nhật C2, C4 theo 1.1.0.
  - Ghi token ghi cứng ở `transform/gold/promotion/dim_voucher_code_series_map.py:51` là ngoại lệ C7, không ghi giá trị token.
- [X] T020 Soạn mô tả merge request vào `checks/mr-description.md`.
  - Link spec, plan; kết quả các check.
  - Thay đổi constitution 1.1.0 cần tech lead duyệt (mục "Sửa constitution": MR riêng).
  - Câu hỏi còn mở: Q2–Q7, Q9, Q10, FR-019 (R9), nguồn prod (R1).
  - Không commit hay push khi chưa được yêu cầu.

---

## Phase 7: Hoãn — làm khi deploy qua Jenkins

**Purpose**: Dòng config cho `load_table`. Chạy tay notebook không đọc config, nên phase này hoãn tới khi team deploy bundle qua Jenkins (datlm11, 2026-11-26). Mỗi môi trường deploy cần dòng config riêng, kể cả prod.

- [ ] T003 Chạy `DESCRIBE frt_uat_dataplatform_catalog.vac_test.config_table_1` để biết cột, rồi insert 3 dòng config vào `frt_uat_dataplatform_catalog.vac_test.config_table_1`, cùng tên cột với `config_table`:

  | table_name | primary_key | load_type | type | dim_type | domain |
  | --- | --- | --- | --- | --- | --- |
  | `fact_wms_audit_log` | `audit_id` | `incremental_load` | `fact` | NULL | `wms_audit` |
  | `dim_wms_audit_action` | `flow_code,action_code` | `full_load` | `dim` | `SCD0` | `wms_audit` |
  | `view_wms_audit_trail_report` | `audit_id` | `full_load` | `view` | NULL | `wms_audit` |

  - Mỗi lệnh có guard `WHERE NOT EXISTS` theo `table_name`, để chạy lại không sinh trùng.
  - Không khai báo trong YAML `config/` (C2 1.1.0).
  - Cần người duyệt câu lệnh trước khi chạy. Ghi lệnh đã chạy vào `checks/precheck.md`.
- [ ] T004 Insert cùng 3 dòng config của T003 vào `frt_uat_dataplatform_catalog.vac_dw.config_table` (fact, dim) và `frt_uat_dataplatform_catalog.vac_serving.config_table` (view), để `load_table` đọc được (datlm11 chốt phương án (a), 2026-11-26).
  - Lý do: `transform/gold/load_table.py:57` đọc `vac_dw.config_table`, `transform/platinum/load_table.py:57` đọc `vac_serving.config_table`; không chỗ nào đọc `vac_test.config_table_1`.
  - Chỉ `INSERT ... WHERE NOT EXISTS` theo `table_name`. Không `UPDATE`, `DELETE`, không chạy `config/insert_*_config_table.py`.
  - Cần người duyệt câu lệnh trước khi chạy. Ghi lệnh đã chạy vào `checks/precheck.md`.

---

## Dependencies & Execution Order

- **Phase 1 → Phase 2.** Trong Phase 2:
  - T002 chặn mọi story.
- **US1:**
  - T006, T007, T009 chạy song song.
  - T008 sau T006 và T007.
  - T010 sau T009.
  - T005 sau T006–T008; T011 sau T005.
- **US2 (T012–T013):** sau T008, vì cùng file view.
- **US3 (T014–T015):** sau T012, vì cùng file view.
- **Polish:**
  - T016 sau T007.
  - T017, T019 chạy song song được bất cứ lúc nào.
  - T018 sau mọi story và T017.
  - T020 cuối cùng trong phần làm ngay.
- **Hoãn (T003, T004):** làm khi deploy qua Jenkins; T004 sau T003. Không chặn task nào ở trên.

## Parallel Example: User Story 1

```text
Task: "T006 Tạo transform/gold/wms_audit/dim_wms_audit_action.py"
Task: "T007 Tạo transform/gold/wms_audit/fact_wms_audit_log.py"
Task: "T009 Tạo resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml"
# Sau đó: T008 (view) → T005 (upload) → T011 (chạy tay trên UAT); T010 (validate job) làm song song
```

## Implementation Strategy

1. Phase 1–2.
2. US1, rồi **dừng lại và kiểm** trên UAT (F1–F6, D1–D5, V1–V5, SC-004).
3. US2, rồi US3.
4. Polish.
5. Khi deploy qua Jenkins: Phase 7 (T003, T004).

## Notes

- Không `bundle deploy` bất kỳ target nào; không ghi `prod`. Ghi config và chạy notebook trên UAT đều cần người duyệt.
- Không chạy `config/insert_*_config_table.py`. Không commit, push hay đổi nhánh khi chưa được yêu cầu.
- Ngoài phạm vi: FR-019 (R9); nguồn prod `lc_stg.lc_audit_log_audit_log` (R1).
