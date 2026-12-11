---
topic: ai-coding-agents
sources: [sdd-wms-audit-tasks#s1-s14, sdd-wms-audit-check-precheck#s1-s4, sdd-wms-audit-check-run-us1#s1-s8, sdd-wms-audit-check-run-us2#s1-s3, sdd-wms-audit-check-run-us3#s1-s4, sdd-wms-audit-check-final#s1-s4, sdd-wms-audit-mr-description#s1-s6]
updated: 2026-11-26
---

# Tasks, chạy và verification trên UAT — feature audit trail WMS (001-wms-audit-trail)

Bước Tasks và Implement của use-case SDD: 20 task theo user story, và nhật ký chạy tay trên UAT ngày 2026-11-26. Verification (tầng 3 của tháp niềm tin) bắt được 3 vấn đề trước khi ra báo cáo: bảng fact cũ sai schema, mã kho rỗng bị trùng trong `lc_dw.dim_warehouse`, và lỗi biến `to_date` che hàm Spark. Kết quả cuối: notebook đối soát 20 check, 0 không đạt; SC-004 (so MongoDB) và SC-006 (so giờ WMS) chưa làm.

## Tasks   ^[sdd-wms-audit-tasks#s1]

**Input**: Design documents from `specs/001-wms-audit-trail/`

**Prerequisites**: [[sdd-wms-audit-plan#Plan|plan.md]], [[sdd-wms-audit-spec#Spec|spec.md]], [[sdd-wms-audit-plan#Research|research.md]], [[sdd-wms-audit-spec#Data model|data-model.md]], [contracts/](contracts/), [[sdd-wms-audit-plan#Quickstart|quickstart.md]]

**Tests**: Spec không yêu cầu TDD, CI không có test. Kiểm tra bằng check trong `contracts/`, notebook đối soát và [[sdd-wms-audit-plan#Quickstart|quickstart.md]] (R11).

**Organization**: Task chia theo user story. US1 là MVP.

**Sửa 2026-11-26** theo yêu cầu datlm11, đối chiếu với bảng production `vac_serving.stream_agg_vac_shop_daily`:

| Thay đổi | Chi tiết |
| --- | --- |
| Target | Chỉ dùng workspace `uat`, **chạy notebook thủ công** (datlm11, 2026-11-26). Không `bundle deploy`, vì deploy ghi đè thư mục chung `/Shared/bundle_share/...` và job của người khác |
| Nguồn UAT | View `lc_test.lc_audit_log_audit_log` |
| Bảng config | Hoãn (Phase 7): ghi vào `vac_test.config_table_1`, `vac_dw.config_table`, `vac_serving.config_table` khi deploy qua Jenkins |
| Constitution | Lên 1.1.0: bỏ yêu cầu khai báo YAML (C2) và DDL trong `schema_manager/` (C4) |
| Task bị bỏ | Biến bundle `wms_audit_source`, DDL trong `schema_manager/`, 2 task YAML config |

### Tasks: Format: ID P? Story Description   ^[sdd-wms-audit-tasks#s2]

- **[P]**: chạy song song được (khác file, không chờ task chưa xong)
- **[Story]**: US1, US2, US3 theo spec

### Tasks: Quy tắc chung cho mọi notebook   ^[sdd-wms-audit-tasks#s3]

- Mở đầu bằng `# Databricks notebook source`.
- Cell markdown đầu file ghi grain, khóa, nguồn, link spec (theo mẫu `transform/platinum/core/stream_agg_vac_shop_daily.py`).
- Hàm lấy từ `shared_udf`; catalog lấy bằng `setup_catalog()` (C1).
- Khai báo widget có giá trị mặc định bằng `dbutils.widgets.text(...)` trước khi `get` (`tableName`, `primaryKey`, và với fact thêm `fromDate`, `toDate`, `sourceTable`), để chạy tay được. Khi chạy qua `load_table`, tham số job ghi đè mặc định (mẫu `stream_agg_vac_shop_daily`).
- Không ghi cứng catalog hay secret (C1, C7).

---

### Tasks: Phase 1: Setup   ^[sdd-wms-audit-tasks#s4]

- [X] T001 Tạo thư mục `transform/gold/wms_audit/` và `transform/platinum/wms_audit/`. Tên thư mục phải trùng `domain` trong config, vì `load_table` chạy `./{domain}/{table_name}`.

---

### Tasks: Phase 2: Foundational (Blocking Prerequisites)   ^[sdd-wms-audit-tasks#s5]

**⚠️ CRITICAL**: Chưa xong phase này thì không bắt đầu user story

- [X] T002 Kiểm điều kiện trước trên UAT, chỉ đọc, theo `quickstart.md` mục "Điều kiện trước" bước 1–2. Ghi kết quả vào `specs/001-wms-audit-trail/checks/precheck.md`.

**Checkpoint**: Nguồn đọc được, `dim_warehouse` không trùng khóa.

---

### Tasks: Phase 3: User Story 1 - Xem toàn bộ thao tác theo số chứng từ (Priority: P1) MVP   ^[sdd-wms-audit-tasks#s6]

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

### Tasks: Phase 4: User Story 2 - Lọc theo luồng, thao tác, người, kho, thời gian (Priority: P2)   ^[sdd-wms-audit-tasks#s7]

**Goal**: View có cột lọc và tên kho (FR-015, FR-018).

**Independent Test**: Lọc view theo từng cột, so số dòng với stg cùng điều kiện; chạy V2, V6.

- [X] T012 [US2] Sửa `transform/platinum/wms_audit/view_wms_audit_trail_report.py`.
  - Thêm left join `lc_dw.dim_warehouse W` theo `warehouse_code`, thêm điều kiện `W.warehouse_code <> ''` (mã rỗng bị trùng, xem `checks/precheck.md`).
  - Thêm cột theo `data-model.md` → `view_wms_audit_trail_report.flow_code`, `.action_code`, `.actor_id`, `.warehouse_code`, `.warehouse_name` (FR-015).
  - Không dùng `W.shop_type` (FR-018); không làm mất dòng (FR-017).
- [X] T013 [US2] Upload lại và chạy tay notebook view trên UAT. Ghi kết quả V2, V6 và một lần lọc thử theo kho, theo khoảng thời gian vào `checks/run-us2.md`.

---

### Tasks: Phase 5: User Story 3 - Thao tác chưa có nhãn vẫn hiện (Priority: P3)   ^[sdd-wms-audit-tasks#s8]

**Goal**: Thiếu nhãn vẫn hiện dòng với mã thô (FR-014, FR-017).

**Independent Test**: Chạy tay trên UAT, dùng cặp (`flow`, `action`) chưa có trong dim; view vẫn có dòng, cột Thao tác hiện mã. Chạy V3, D6.

- [X] T014 [US3] Sửa `transform/platinum/wms_audit/view_wms_audit_trail_report.py`.
  - `transaction_type = coalesce(A.flow_name, F.flow_code)`.
  - `action_name = coalesce(A.action_name, F.action_code)`.
  - Xem `data-model.md` → `view_wms_audit_trail_report.transaction_type`, `.action_name`.
- [X] T015 [US3] Kiểm trên `uat` theo Independent Test ở trên. Khôi phục dim bằng cách chạy tay lại notebook dim sau khi thử. Ghi kết quả vào `checks/run-us3.md`.

---

### Tasks: Phase 6: Polish & Cross-Cutting Concerns   ^[sdd-wms-audit-tasks#s9]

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

### Tasks: Phase 7: Hoãn — làm khi deploy qua Jenkins   ^[sdd-wms-audit-tasks#s10]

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

### Tasks: Dependencies & Execution Order   ^[sdd-wms-audit-tasks#s11]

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

### Tasks: Parallel Example: User Story 1   ^[sdd-wms-audit-tasks#s12]

```text
Task: "T006 Tạo transform/gold/wms_audit/dim_wms_audit_action.py"
Task: "T007 Tạo transform/gold/wms_audit/fact_wms_audit_log.py"
Task: "T009 Tạo resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml"
# Sau đó: T008 (view) → T005 (upload) → T011 (chạy tay trên UAT); T010 (validate job) làm song song
```

### Tasks: Implementation Strategy   ^[sdd-wms-audit-tasks#s13]

1. Phase 1–2.
2. US1, rồi **dừng lại và kiểm** trên UAT (F1–F6, D1–D5, V1–V5, SC-004).
3. US2, rồi US3.
4. Polish.
5. Khi deploy qua Jenkins: Phase 7 (T003, T004).

### Tasks: Notes   ^[sdd-wms-audit-tasks#s14]

- Không `bundle deploy` bất kỳ target nào; không ghi `prod`. Ghi config và chạy notebook trên UAT đều cần người duyệt.
- Không chạy `config/insert_*_config_table.py`. Không commit, push hay đổi nhánh khi chưa được yêu cầu.
- Ngoài phạm vi: FR-019 (R9); nguồn prod `lc_stg.lc_audit_log_audit_log` (R1).

## Precheck   ^[sdd-wms-audit-check-precheck#s1]

- **Ngày:** 2026-11-26
- **Người chạy:** datlm11, qua Claude
- **Workspace:** UAT `adb-1561963850706808` (profile `datlm11`)
- **Warehouse:** `3b9aa14f9a51b940` (Serverless Starter Warehouse)
- **Cách chạy:** chỉ đọc (SELECT / DESCRIBE / SHOW); không ghi gì

### Precheck: Kết quả   ^[sdd-wms-audit-check-precheck#s2]

| # | Check | Kết quả | Đạt? |
| --- | --- | --- | --- |
| 1 | View nguồn `lc_test.lc_audit_log_audit_log` đọc được | 18 dòng; trùng `_id`: 0. `ingestedAt` từ 2026-11-25 01:12:45 đến 2026-11-25 09:02:30; `occurredAt` nhỏ nhất 2026-11-25 01:12:41 | ✅ |
| 1b | Schema nguồn | 20 cột, khớp DRD v10. Fact cần các trường `_id`, `flow`, `action`, `rootDoc.no`, `actor.*`, `warehouse`, `occurredAt`, `ingestedAt`, `trace.seq`, `schemaVersion`: đều có | ✅ |
| 2 | `lc_dw.dim_warehouse` không trùng `warehouse_code` (C10) | 30.498 dòng. Trùng 15: **chỉ ở `warehouse_code` rỗng** (`''`), gồm 15 kho `L80`, `L2001`…`L2014`. Mã khác đều duy nhất | ⚠️ |
| 3 | Múi giờ phiên của SQL warehouse | `Etc/UTC` | ℹ️ |
| 4 | Bảng đích đã có trên UAT? | **Đã có**, đều 0 dòng: `vac_dw.fact_wms_audit_log`, `vac_dw.dim_wms_audit_action`, `vac_serving.view_wms_audit_trail_report` | ⚠️ |

### Precheck: Chi tiết các điểm   ^[sdd-wms-audit-check-precheck#s3]

**Check 2: mã kho rỗng bị trùng.**
- Nếu fact có `warehouse_code = ''` thì left join ở US2 (T012) sẽ nhân dòng lên 15 lần, và check V1, V2 sai.
- Đề xuất: điều kiện join thêm `W.warehouse_code <> ''`.

**Check 4: bảng tạo từ bản nháp cũ.**
- Fact được tạo ngày 2026-11-13, owner `datlm11@fpt.com`, comment "GORIC-3861…". Có **37 cột theo schema cũ** (`subject_*`, `change_*`, `reason`, `origin_*`, `data_json`, `barcode_count`, `ingested_at`…).
- Schema dim cũ giống schema mới (11 cột).
- Vì vậy notebook fact mới (`CREATE TABLE IF NOT EXISTS`) sẽ **không** tạo lại bảng.
  - `upsert` vẫn chạy được: MERGE chỉ ghi các cột có trong nguồn, các cột thừa để NULL.
  - Nhưng bảng không đúng data-model, vẫn giữ comment cũ, và khai báo PK theo DDL mới không được áp dụng.
- Đề xuất: xóa bảng fact cũ (0 dòng) rồi để notebook tạo lại. Việc này cần datlm11 duyệt. Dim cũ có thể giữ.

### Precheck: Xử lý sau precheck   ^[sdd-wms-audit-check-precheck#s4]

| Thời điểm | Lệnh | Người duyệt | Kết quả |
| --- | --- | --- | --- |
| 2026-11-26 | `select count(*)` trên `vac_dw.fact_wms_audit_log`, rồi `DROP TABLE frt_uat_dataplatform_catalog.vac_dw.fact_wms_audit_log` | datlm11 ("Xóa, tạo lại") | Trước khi xóa: 0 dòng. Sau khi xóa: `vac_dw` chỉ còn `dim_wms_audit_action`. Notebook fact sẽ tạo lại bảng theo data-model ở lần chạy đầu (T011) |

## Chạy US1   ^[sdd-wms-audit-check-run-us1#s1]

### Chạy US1: T010 — bundle validate -t uat   ^[sdd-wms-audit-check-run-us1#s2]

- **Ngày:** 2026-11-26
- **Profile:** `datlm11`
- **Lệnh:** `databricks bundle validate -t uat --profile datlm11`. Lệnh chỉ kiểm cấu hình, không deploy.
- **Kết quả:** đạt, 1 cảnh báo.
  - Cảnh báo: thư mục `/Workspace/Shared/bundle_share/.bundle/vaccine_dataplatform` cho mọi user ghi được. Cảnh báo này đã có từ trước, không do feature này tạo ra.
  - Job mới `VAC_WAREHOUSE_WMS_AUDIT` không gây lỗi.

### Chạy US1: T005 — upload notebook   ^[sdd-wms-audit-check-run-us1#s3]

- **Thư mục:** `/Users/datlm11@fpt.com/wms_audit/` trên UAT.
- **Notebook:** `dim_wms_audit_action`, `fact_wms_audit_log`, `view_wms_audit_trail_report`.
- **Lệnh:** `databricks workspace import --format SOURCE --language PYTHON --overwrite --profile datlm11`.
- Không đụng tới `/Shared/bundle_share/`.

### Chạy US1: T011 — chạy tay trên UAT (2026-11-26)   ^[sdd-wms-audit-check-run-us1#s4]

**Cluster:** `Dev_Compute` (`0206-043420-rayla6nc`, USER_ISOLATION, có `shared-udf`).
- Không dùng cluster của bundle `0401-031647-s2mhprty`: cluster này là SINGLE_USER, gán cho `uat-push-data`.

**Cách chạy:** mỗi notebook một lần chạy tạm bằng `databricks jobs submit`, không tạo job.

| # | Notebook | Widget | Run ID | Kết quả |
| --- | --- | --- | --- | --- |
| 1 | dim | `tableName=dim_wms_audit_action`, `primaryKey=flow_code,action_code` | 555746976933580 | SUCCESS |
| 2 | fact | `fromDate=2026-11-01`, `toDate=2026-12-01`, `sourceTable=lc_test.lc_audit_log_audit_log` | 422649721451092 | **FAILED** |
| 3 | fact (sau khi sửa) | như trên | 1114515137713353 | SUCCESS |
| 4 | view | `tableName=view_wms_audit_trail_report` | 782053890212870 | SUCCESS |
| 5 | fact lần 2 (F6) | như trên | 1069767365538514 | SUCCESS |

**Lỗi ở lần chạy 2:** `TypeError: 'str' object is not callable`.
- Nguyên nhân: biến `to_date` (lấy từ widget `toDate`) trùng tên hàm `to_date` của Spark.
- Đã sửa: đổi tên biến thành `window_from` / `window_to`, upload lại.
- Bảng fact được tạo ở lần chạy 2 (DDL chạy trước chỗ lỗi), còn rỗng.

#### Chạy US1: Kết quả check (sau lần chạy 3–4)   ^[sdd-wms-audit-check-run-us1#s5]

| Check | Giá trị | Kỳ vọng | Đạt |
| --- | --- | --- | --- |
| F1 trùng `audit_id` | 0 (18 dòng / 18 khóa) | 0 | ✅ |
| F2 đủ dòng | stg trong cửa sổ 18, fact khớp 18 | Bằng nhau | ✅ |
| F3 giờ VN = UTC + 7 | 0 dòng lệch | 0 | ✅ |
| F4 cột bắt buộc NULL | 0 | 0 | ✅ |
| F5 mã kho viết hoa | 0 dòng sai | 0 | ✅ |
| F6 chạy lại không đổi | Lần 1 và lần 2: 18 dòng, `sum(hash(record_checksum)) = 13842417428`, `max(etl_date)` không đổi | Bằng nhau | ✅ |
| D1 trùng khóa dim | 0 | 0 | ✅ |
| D2 số dòng dim | 60 | 60 | ✅ |
| D3 số luồng | 6 | 6 | ✅ |
| D4 nhãn NULL | 0 | 0 | ✅ |
| D5 `ref01_stt` NULL | 3 | 3 | ✅ |
| D6 cặp trong fact thiếu ở dim | 0 | 0 | ✅ |
| V1 trùng `audit_id` | 0 | 0 | ✅ |
| V2 số dòng view = fact | 18 = 18 | Bằng nhau | ✅ |
| V3 nhãn trống | 0 | 0 | ✅ |
| V4 sai định dạng giờ | 0 | 0 | ✅ |
| V5 SYSTEM/JOB không hiện `system` | 0 (dữ liệu chưa có SYSTEM/JOB) | 0 | ✅ (chưa có dữ liệu kiểm) |
| V7 `actor` NULL | 0 | Đo | ℹ️ |

#### Chạy US1: Schema sau khi tạo lại   ^[sdd-wms-audit-check-run-us1#s6]

- **Fact:** 15 cột đúng data-model; có `PRIMARY KEY (audit_id)`; partition `occurred_date_vn`.
- **Dim:** dùng bảng cũ, tạo ngày 2026-11-13, cùng 11 cột với data-model, nhưng **không có ràng buộc PRIMARY KEY**, vì `CREATE TABLE IF NOT EXISTS` bỏ qua bảng đã có. Khóa vẫn được kiểm bằng code (C9). Muốn có PK khai báo thì xóa bảng dim rồi chạy lại notebook.

#### Chạy US1: Mẫu báo cáo (6 dòng đầu, sắp theo occurred_at, trace_seq)   ^[sdd-wms-audit-check-run-us1#s7]

| Loại giao dịch | Số chứng từ | Thao tác | Người thao tác | Thời gian thao tác |
| --- | --- | --- | --- | --- |
| Nhập hàng NCC | N0025251126001 | Tạo chứng từ | 54090-Nguyễn Ngọc Yến Nhi | 2026-11-25 08:12:41 |
| Nhập hàng NCC | N0025251126001 | Hoàn tất kiểm đếm | 54090-Nguyễn Ngọc Yến Nhi | 2026-11-25 08:53:25 |
| Nhập hàng NCC | N0025251126005 | Tạo chứng từ | 01649-Thái Hoàng Yến | 2026-11-25 09:25:14 |
| Nhập hàng NCC | N0025251126005 | Hoàn tất kiểm đếm | 01649-Thái Hoàng Yến | 2026-11-25 09:27:53 |
| Nhập hàng NCC | N1915251126001 | Tạo chứng từ | 69841-Nguyễn Thị Bích Ngọc | 2026-11-25 09:41:25 |
| Nhập hàng NCC | N1915251126001 | Hoàn tất kiểm đếm | 69841-Nguyễn Thị Bích Ngọc | 2026-11-25 09:45:53 |

#### Chạy US1: Chưa kiểm   ^[sdd-wms-audit-check-run-us1#s8]

- **SC-004:** đối chiếu từng dòng với MongoDB theo `rootDoc.no`. Cần quyền đọc MongoDB, chưa có.
- **SC-006:** so `action_time` với giờ thao tác hiển thị trên WMS. Cần người xem màn hình WMS.

## Chạy US2   ^[sdd-wms-audit-check-run-us2#s1]

### Chạy US2: T012 — sửa view   ^[sdd-wms-audit-check-run-us2#s2]

- Thêm left join `lc_dw.dim_warehouse W` với điều kiện `W.warehouse_code = F.warehouse_code AND W.warehouse_code <> ''`.
  - Điều kiện `<> ''` cần vì UAT có 15 dòng `warehouse_code` rỗng (xem `precheck.md`); thiếu điều kiện này thì dòng fact có mã kho rỗng bị nhân lên (C10).
- Thêm cột lọc `flow_code`, `action_code`, `actor_id`, `warehouse_code`, `warehouse_name` (FR-015).
- Không dùng `shop_type` (FR-018).

### Chạy US2: T013 — chạy tay trên UAT   ^[sdd-wms-audit-check-run-us2#s3]

- **Notebook:** `/Users/datlm11@fpt.com/wms_audit/view_wms_audit_trail_report`, upload lại.
- **Cluster:** `Dev_Compute` (`0206-043420-rayla6nc`).
- **Run ID:** 469682118825807, SUCCESS.
- **Cột view (13):** `audit_id`, `transaction_type`, `doc_no`, `action_name`, `actor`, `action_time`, `flow_code`, `action_code`, `actor_id`, `warehouse_code`, `warehouse_name`, `occurred_at`, `trace_seq`.

| Check | Giá trị | Kỳ vọng | Đạt |
| --- | --- | --- | --- |
| V1 trùng `audit_id` | 0 | 0 | ✅ |
| V2 số dòng view = fact | 18 = 18 | Bằng nhau | ✅ |
| V6 tỷ lệ mã kho không khớp `dim_warehouse` | 0% | Đo (ngưỡng chờ Q6) | ✅ |
| Mã kho NULL hoặc rỗng trong view | 0 | Đo | ℹ️ |
| Lọc kho `57000001` | view 4 = nguồn 4 | Bằng nhau | ✅ |
| Lọc giờ VN 09:00–10:00 ngày 2026-11-25 (UTC 02:00–03:00) | view 4 = nguồn 4 | Bằng nhau | ✅ |
| Lọc thao tác `PO_RECEIPT` / `COMPLETE_COUNT` | view 9 = nguồn 9 | Bằng nhau | ✅ |

**Kho có trong dữ liệu UAT:**

| `warehouse_code` | `warehouse_name` |
| --- | --- |
| 57000001 | KT VAC MN - Kho hàng Nhập |
| 57013001 | HVX13 - Kho hàng Nhập |
| 57051001 | HVX51 - Kho hàng Nhập |
| 57074001 | HVX074 - Kho hàng Nhập |

## Chạy US3   ^[sdd-wms-audit-check-run-us3#s1]

### Chạy US3: T014 — sửa view   ^[sdd-wms-audit-check-run-us3#s2]

Hai cột đổi sang dùng `coalesce`:
- `transaction_type = coalesce(A.flow_name, F.flow_code)`
- `action_name = coalesce(A.action_name, F.action_code)`

Upload lại notebook và chạy: run `78351141578051`, SUCCESS.

### Chạy US3: T015 — kiểm trên UAT   ^[sdd-wms-audit-check-run-us3#s3]

| Bước | Lệnh / run | Kết quả |
| --- | --- | --- |
| 1. Lưu dòng dim trước khi xóa | `select` cặp `PO_RECEIPT` / `COMPLETE_COUNT` | Nhập hàng NCC / Hoàn tất kiểm đếm, `record_checksum = 9ef4d0d52bf774fa15c3d3027e293fe2` |
| 2. Tạm xóa nhãn | `DELETE FROM vac_dw.dim_wms_audit_action WHERE flow_code='PO_RECEIPT' AND action_code='COMPLETE_COUNT'` | 1 dòng bị xóa; dim còn 59 dòng |
| 3. Kiểm view | query | Xem bảng ngay dưới |
| 4. Khôi phục | chạy lại notebook dim, run `429236959135825` | SUCCESS |
| 5. Kiểm sau khôi phục | query | Xem bảng ngay dưới |

**Kết quả kiểm view khi thiếu nhãn (bước 3):**

| Check | Kết quả | Đạt |
| --- | --- | --- |
| Số dòng view | 18, không mất dòng | ✅ |
| V3 nhãn NULL | 0 | ✅ |
| Nhãn hiển thị | `PO_RECEIPT / COMPLETE_COUNT` (mã thô) và `Nhập hàng NCC / Tạo chứng từ` | ✅ |
| D6 cặp trong fact thiếu ở dim | 1 (phát hiện đúng) | ✅ |

**Kết quả sau khôi phục (bước 5):**

| Check | Kết quả | Đạt |
| --- | --- | --- |
| D2 số dòng dim | 60 | ✅ |
| `record_checksum` của dòng khôi phục | Giống trước khi xóa | ✅ |
| D6 | 0 | ✅ |
| Số dòng view | 18 | ✅ |
| Nhãn hiển thị | Nhập hàng NCC / Hoàn tất kiểm đếm; Nhập hàng NCC / Tạo chứng từ | ✅ |

### Chạy US3: Nhận xét   ^[sdd-wms-audit-check-run-us3#s4]

- Khi thiếu cặp (`flow`, `action`) trong dim, **cả cột Loại giao dịch** cũng hiện mã thô (`PO_RECEIPT`), dù luồng đó vẫn có nhãn ở các dòng dim khác.
- Nguyên nhân: nhãn luồng lấy từ cùng dòng dim đã join theo cả cặp khóa.
- Cách làm này đúng FR-014 (thiếu nhãn thì hiện mã). Nếu muốn giữ nhãn luồng trong trường hợp này, cần lấy `flow_name` theo riêng `flow_code`. Việc đó là thay đổi spec, chưa làm.

## Kiểm tra cuối   ^[sdd-wms-audit-check-final#s1]

### Kiểm tra cuối: Notebook đối soát (T017)   ^[sdd-wms-audit-check-final#s2]

- **Notebook:** `unit_test/gold/reconcile_wms_audit_log.py`
- **Bản đã upload:** `/Users/datlm11@fpt.com/wms_audit/reconcile_wms_audit_log`
- **Cluster:** `Dev_Compute` (`0206-043420-rayla6nc`)
- **Run:** `339049895362809`, task run `145762774027274`, SUCCESS
- **Widget:** `fromDate=2026-11-01`, `toDate=2026-12-01`, `sourceTable=lc_test.lc_audit_log_audit_log`
- **Kết quả notebook trả về:** `20 check, 0 không đạt hoặc lỗi`
  - Gồm F1–F5, D1–D6, V1–V7 và W1 (mã kho khác rỗng trong `dim_warehouse` không trùng).
  - Giá trị chi tiết từng check: `run-us1.md`, `run-us2.md`, `run-us3.md`.

### Kiểm tra cuối: quickstart.md, mục "Kiểm tra"   ^[sdd-wms-audit-check-final#s3]

| Bước | Nội dung | Kết quả |
| --- | --- | --- |
| 1 | Dim D1–D6 | ✅ 60 dòng, 6 luồng, không trùng, fact không thiếu nhãn |
| 2 | Fact F1–F6 | ✅ F6: 2 lần chạy cùng 18 dòng, cùng `sum(hash(record_checksum)) = 13842417428`, `etl_date` không đổi |
| 3 | View V1–V7 | ✅ 18 dòng, 13 cột, mã kho khớp 100% |
| 4 | SC-004: so với MongoDB theo `rootDoc.no` | ⏸ **Chưa làm**: chưa có quyền đọc MongoDB `wms_audit_log` |
| 5 | SC-006: so `action_time` với giờ trên WMS | ⏸ **Chưa làm**: cần người xem màn hình WMS (ví dụ chứng từ `N0025251126001`, Tạo chứng từ lúc 2026-11-25 08:12:41 giờ VN) |
| 6 | Notebook đối soát | ✅ như trên |

### Kiểm tra cuối: Giới hạn của dữ liệu UAT   ^[sdd-wms-audit-check-final#s4]

- Chỉ có 18 dòng, chỉ luồng `PO_RECEIPT` với 2 thao tác (`CREATE_DOC`, `COMPLETE_COUNT`), chỉ đến từ nguồn A.
- Không có thao tác SYSTEM/JOB, nên V5 đạt nhưng chưa thực sự được kiểm.
- Không có dòng `rootDoc.no` rỗng hay mã kho rỗng, nên các nhánh xử lý NULL hoặc rỗng chưa được dữ liệu thật kiểm.

## Mô tả MR   ^[sdd-wms-audit-mr-description#s1]

### Mô tả MR: Tóm tắt   ^[sdd-wms-audit-mr-description#s2]

Thêm 3 bảng cho báo cáo audit trail Kho Tổng Vaccine theo template Excel 7 cột:

| Bảng | Notebook | Nội dung |
| --- | --- | --- |
| `vac_dw.dim_wms_audit_action` | `transform/gold/wms_audit/dim_wms_audit_action.py` | 60 nhãn luồng × thao tác, seed theo registry design `lc-wms-audit-log` 1.1 |
| `vac_dw.fact_wms_audit_log` | `transform/gold/wms_audit/fact_wms_audit_log.py` | 1 dòng / thao tác, đọc `lc_test.lc_audit_log_audit_log` theo `ingestedAt [fromDate, toDate)`, giờ UTC → VN |
| `vac_serving.view_wms_audit_trail_report` | `transform/platinum/wms_audit/view_wms_audit_trail_report.py` | Cột template + cột lọc; thiếu nhãn thì hiện mã thô |

Kèm theo:
- Job `resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml`, chưa chạy thật.
- Notebook đối soát `unit_test/gold/reconcile_wms_audit_log.py`.
- `docs/constitution-evidence.md`.

### Mô tả MR: Tài liệu   ^[sdd-wms-audit-mr-description#s3]

- **Spec, plan, tasks:** `specs/001-wms-audit-trail/` (`spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `tasks.md`).
- **Nguồn nghiệp vụ:**
  - DRD GORIC-3687 v11 (Confluence FDP 358385267).
  - File Excel "Mô tả yêu cầu report audit trail".
  - Design `lc-wms-audit-log` 1.1 (Confluence 356385910).

### Mô tả MR: Thay đổi constitution (cần tech lead duyệt riêng)   ^[sdd-wms-audit-mr-description#s4]

`.specify/memory/constitution.md` lên **1.1.0**:
- C2 bỏ yêu cầu khai báo bảng trong YAML `config/`.
- C4 bỏ yêu cầu DDL trong `schema_manager/`.
- Thêm mục "Chưa quy định" #8 (DDL đặt ở đâu).

Theo mục "Sửa constitution", thay đổi này nên tách thành MR riêng.

### Mô tả MR: Kiểm tra trên UAT (chạy tay, không bundle deploy)   ^[sdd-wms-audit-mr-description#s5]

- **Cách chạy:** chạy tay notebook từ `/Users/datlm11@fpt.com/wms_audit/` trên cluster `Dev_Compute`.
- **Kết quả:** chi tiết ở `specs/001-wms-audit-trail/checks/`.

| Nhóm | Kết quả |
| --- | --- |
| Fact F1–F6 | ✅ 18/18 dòng, không trùng, giờ VN = UTC + 7, chạy lại không đổi checksum |
| Dim D1–D6 | ✅ 60 dòng, 6 luồng |
| View V1–V7, lọc theo kho / giờ / thao tác | ✅ |
| US3: thiếu nhãn vẫn hiện dòng | ✅ đã thử xóa tạm một nhãn rồi khôi phục |
| Notebook đối soát | ✅ 20 check, 0 không đạt |
| SC-004 (so MongoDB), SC-006 (so giờ trên WMS) | ⏸ chưa làm |

**Thao tác ghi đã làm trên UAT (đều được datlm11 duyệt):**
- `DROP TABLE vac_dw.fact_wms_audit_log` bản nháp cũ, 0 dòng, 37 cột.
- Ghi 3 bảng mới.
- Xóa tạm 1 dòng dim cho test US3 rồi khôi phục.

### Mô tả MR: Chưa làm / còn mở   ^[sdd-wms-audit-mr-description#s6]

- **Dòng config `config_table`** (tasks T003, T004): hoãn tới khi deploy qua Jenkins. Thiếu config thì job lỗi ở `load_table`.
- **Nguồn khi lên prod** (research R1):
  - Notebook fact mặc định đọc `lc_test.lc_audit_log_audit_log`, còn prod cần `lc_stg.lc_audit_log_audit_log`.
  - `load_table` không truyền được widget `sourceTable`, nên trước khi lên prod phải đổi giá trị mặc định hoặc sửa `load_table`.
- **Dim UAT dùng lại bảng cũ** nên không có ràng buộc PRIMARY KEY khai báo. Khóa vẫn được kiểm trùng trong code.
- **Câu hỏi mở của spec:**
  - Q2 `draftId`.
  - Q3 phân quyền theo kho / dữ liệu cá nhân. FR-019 hoãn theo R9.
  - Q4 YCDC.
  - Q5 giờ chạy (lịch tạm 06:00).
  - Q6 ngưỡng mã kho không khớp.
  - Q7 thời hạn lưu.
  - Q9 kênh cảnh báo `schemaVersion`.
  - Q10 nhãn và cờ BU: 16 thao tác `is_bu_required = true`, nhãn theo registry.
- **`email_notifications.on_failure`** của job đang để trống.
- **Ngoài phạm vi, nhưng cần xử lý:** token API ghi cứng ở `transform/gold/promotion/dim_voucher_code_series_map.py:51`. Cần chuyển sang secret scope và thu hồi token.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

## Liên kết
- [[#Precheck]] **VERIFIES** → [[#Tasks: Phase 2: Foundational (Blocking Prerequisites)]] — kết quả T002
- [[#Chạy US1]] **VERIFIES** → [[#Tasks: Phase 3: User Story 1 - Xem toàn bộ thao tác theo số chứng từ (Priority: P1) MVP]] — T010, T005, T011
- [[#Chạy US2]] **VERIFIES** → [[#Tasks: Phase 4: User Story 2 - Lọc theo luồng, thao tác, người, kho, thời gian (Priority: P2)]] — T012, T013
- [[#Chạy US3]] **VERIFIES** → [[#Tasks: Phase 5: User Story 3 - Thao tác chưa có nhãn vẫn hiện (Priority: P3)]] — T014, T015
- [[#Kiểm tra cuối]] **VERIFIES** → [[#Tasks: Phase 6: Polish & Cross-Cutting Concerns]] — T017, T018
- [[#Precheck: Chi tiết các điểm]] **DETAILS** → [[#Chạy US2: T012 — sửa view]] — mã kho rỗng dẫn tới điều kiện join `<> ''`
- [[#Precheck: Xử lý sau precheck]] **RECORDS_CHANGE_OF** → [[#Chạy US1: Schema sau khi tạo lại]] — DROP fact cũ rồi tạo lại đúng schema
- [[#Chạy US1: T011 — chạy tay trên UAT (2026-11-26)]] **EXAMPLE_OF** → [[#Tasks: Quy tắc chung cho mọi notebook]] — lỗi `to_date` cho thấy chưa có kiểm tra tĩnh
- [[#Mô tả MR: Chưa làm / còn mở]] **DETAILS** → [[#Tasks: Phase 7: Hoãn — làm khi deploy qua Jenkins]] — config_table và nguồn prod

## Key Takeaways
- Verification chạy thật trên UAT bắt được 3 vấn đề trước khi ra báo cáo: bảng fact cũ 37 cột, 15 mã kho rỗng trùng trong `dim_warehouse`, và biến `to_date` che hàm Spark.
- Mỗi lần ghi lên UAT (DROP bảng cũ, xóa tạm dòng dim, chạy notebook) đều được người duyệt trước và ghi lại.
- Kết quả: F1–F6, D1–D6, V1–V7 đạt; notebook đối soát 20 check, 0 không đạt; chạy lại cho cùng checksum.
- Chưa có: SC-004 (so MongoDB), SC-006 (so giờ WMS), dòng config cho job, nguồn prod; dữ liệu UAT chỉ 18 dòng PO_RECEIPT nên nhiều nhánh chưa được dữ liệu thật kiểm.
- Lỗi `to_date` chỉ lộ khi chạy vì repo chưa có lint trong CI (tầng 2 còn thiếu).

## Liên quan
- [[sdd-wms-audit-spec]] — contract F/D/V được chạy ở đây
- [[sdd-wms-audit-plan]] — quyết định R1–R11 và quickstart
- [[vaccine-dataplatform-constitution]] — dẫn chứng C7, C10 được bổ sung từ lần chạy này
- [[trusted-agent-environment]] — verification (tầng 3) của tháp niềm tin

## Nguồn
- [[sdd-wms-audit-tasks]] (silver) — `poc/specs/001-wms-audit-trail/tasks.md`
- [[sdd-wms-audit-check-precheck]], [[sdd-wms-audit-check-run-us1]], [[sdd-wms-audit-check-run-us2]], [[sdd-wms-audit-check-run-us3]], [[sdd-wms-audit-check-final]] (silver) — `poc/specs/001-wms-audit-trail/checks/`
- [[sdd-wms-audit-mr-description]] (silver) — `poc/specs/001-wms-audit-trail/checks/mr-description.md`
