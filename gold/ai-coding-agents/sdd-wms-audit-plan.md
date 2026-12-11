---
topic: ai-coding-agents
sources: [sdd-wms-audit-plan#s1-s9, sdd-wms-audit-research#s1-s13, sdd-wms-audit-quickstart#s1-s5]
updated: 2026-11-26
---

# Plan, research và quickstart — feature audit trail WMS (001-wms-audit-trail)

Bước Plan của use-case SDD: bối cảnh kỹ thuật trên Databricks, constitution check trước và sau thiết kế, 11 quyết định thiết kế R1–R11 kèm lý do và phương án loại, và hướng dẫn chạy tay trên UAT. Nhiều quyết định được sửa sau khi đối chiếu bảng production `stream_agg_vac_shop_daily` và theo yêu cầu chỉ dùng UAT, chạy tay, không bundle deploy.

## Plan   ^[sdd-wms-audit-plan#s1]

**Branch**: `001-wms-audit-trail` (thư mục spec; code hiện ở nhánh `feature/ssd-constitution`) | **Date**: 2026-11-26 | **Spec**: [[sdd-wms-audit-spec#Spec|spec.md]]

**Input**: Feature specification from `specs/001-wms-audit-trail/spec.md`

### Plan: Summary   ^[sdd-wms-audit-plan#s2]

Dựng 3 bảng cho báo cáo audit trail Kho Tổng Vaccine theo template Excel 7 cột:

- **Fact** `vac_dw.fact_wms_audit_log`: đọc bảng stg có sẵn `lc_stg.lc_audit_log_audit_log` theo `ingestedAt [fromDate, toDate)`, giữ 11 cột, đổi giờ UTC sang giờ VN.
- **Dim** `vac_dw.dim_wms_audit_action`: 60 dòng (61 thao tác registry, `INPUT_TEMPERATURE` LCNB gộp 1 dòng), viết thẳng trong notebook như các dim seed hiện có.
- **View** `vac_serving.view_wms_audit_trail_report`: ghép nhãn và tên kho.

Cả 3 bảng chạy qua `load_table`, có dòng trong `config_table` và nằm trong một job mới; chạy tay và kiểm trên workspace UAT. Không đụng tới nạp stg.

### Plan: Technical Context   ^[sdd-wms-audit-plan#s3]

**Language/Version**: PySpark + Spark SQL trên Databricks notebook (`# Databricks notebook source`)

**Primary Dependencies**:
- `shared_udf`: `setup_catalog`, `add_checksums`, `upsert`. Package này không có trong repo.
- `transform/gold/load_table`, `transform/platinum/load_table`.

**Storage**: Delta trong Unity Catalog `frt_<env>_dataplatform_catalog`. Đọc `lc_stg`, `lc_dw`; ghi `vac_dw`, `vac_serving`.

**Testing**: CI chỉ `bundle validate` / `deploy`, không có test tự động. Kiểm tra bằng SQL trên workspace UAT theo [[sdd-wms-audit-plan#Quickstart|quickstart.md]], cùng notebook đối soát trong `unit_test/gold/`.

**Target Platform**: Workspace UAT, **chạy tay notebook** từ thư mục cá nhân (datlm11, 2026-11-26). Không `bundle deploy` target nào; file job chỉ `bundle validate`, chạy thật khi team deploy qua Jenkins.

**Project Type**: Data pipeline (batch, chạy theo ngày)

**Performance Goals**: Thao tác ngày D có trên báo cáo trong ngày D+1. Giờ chạy phụ thuộc lịch cập nhật stg (Q5).

**Constraints**:
- Idempotent theo `_id`.
- Không mất dòng khi thiếu nhãn hoặc thiếu kho.
- Giờ VN tường minh.
- Không ghi cứng catalog.

**Scale/Scope**:
- 3 bảng, 6 luồng, 61 thao tác registry = 60 dòng dim.
- Dữ liệu UAT hiện có 18 dòng (snapshot 2026-11-26).
- Mongo giữ 36 tháng, nên fact tăng dần theo thời gian; partition theo `occurred_date_vn`.

### Plan: Constitution Check   ^[sdd-wms-audit-plan#s4]

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Luật | Trước Phase 0 | Sau Phase 1 (thiết kế) |
| --- | --- | --- |
| C1 Catalog | ✅ FR không ghi cứng catalog | ⚠️ Nguồn là widget `sourceTable`, mặc định `lc_test.lc_audit_log_audit_log` (view UAT). `load_table` không truyền được widget này, nên lên prod phải đổi mặc định ([[sdd-wms-audit-plan#Research\|research R1]]) |
| C2 Đăng ký, `load_table` | ✅ FR-020 | ✅ Dòng config trong `config_table` (C2 1.1.0, không cần YAML), job mới gọi `load_table`. ⚠️ Bảng config chỉ định `vac_test.config_table_1` khác bảng `load_table` đọc ([[sdd-wms-audit-plan#Research\|R2]]) |
| C3 Phân tầng | ✅ Gold đọc `lc_stg`, serving đọc `vac_dw` + `lc_dw` | ✅ Có tiền lệ gold đọc `lc_stg` (`camera_ai`, `customer`) |
| C4 Cách ghi, DDL | ✅ FR-009 | ✅ DDL `CREATE TABLE IF NOT EXISTS` đặt trong notebook (C4 1.1.0, "Chưa quy định" #8, [[sdd-wms-audit-plan#Research\|R6]]); view tạo trong notebook như `view_dim_employee` |
| C5 `[fromDate, toDate)` | ✅ FR-002 | ✅ |
| C6 Landing | Không áp dụng (không đụng `vac_lnd`) | Không áp dụng |
| C7 Secret, `run_as`, `is_paused` | ✅ Không cần secret | ✅ Job mới dùng `${var.is_paused}`; `run_as` theo target của bundle |
| C8 Giờ VN | ✅ FR-006 | ✅ `from_utc_timestamp(..., 'Asia/Ho_Chi_Minh')` |
| C9 PK duy nhất | ✅ FR-003, FR-012 | ✅ Kiểm `count = count distinct` trước khi ghi, sai thì `raise` |
| C10 Khóa join dim | ✅ | ✅ Dim action PK (`flow_code`, `action_code`); `lc_dw.dim_warehouse` 1 dòng / `warehouse_code` (theo DRD), có kiểm tra trong quickstart |
| C11 Chạy lại | ✅ FR-008 | ✅ `upsert` theo `audit_id`; `record_checksum` không đổi khi stg không đổi |

**Gate: PASS.** Không có ngoại lệ, nên bỏ trống Complexity Tracking.

Các điểm thuộc "Chưa quy định" của constitution, đã ghi lựa chọn ở research:
- #3 PK / partition: [[sdd-wms-audit-plan#Research|R6]].
- #5 dữ liệu cá nhân: [[sdd-wms-audit-plan#Research|R9]].
- #6 retry / timeout: [[sdd-wms-audit-plan#Research|R7]].

### Plan: Project Structure   ^[sdd-wms-audit-plan#s5]

#### Plan: Documentation (this feature)   ^[sdd-wms-audit-plan#s6]

```text
specs/001-wms-audit-trail/
├── spec.md
├── plan.md              # file này
├── research.md          # Phase 0: quyết định thiết kế R1–R11
├── data-model.md        # Phase 1: schema 3 bảng + quan hệ
├── quickstart.md        # Phase 1: cách chạy trên target uat và kiểm tra
├── contracts/           # Phase 1: hợp đồng dữ liệu từng bảng (bất biến phải kiểm)
│   ├── fact_wms_audit_log.md
│   ├── dim_wms_audit_action.md
│   └── view_wms_audit_trail_report.md
└── tasks.md             # Phase 2 (/speckit-tasks), chưa tạo
```

#### Plan: Source Code (repository root)   ^[sdd-wms-audit-plan#s7]

```text
transform/gold/wms_audit/
├── dim_wms_audit_action.py          # MỚI: seed 60 dòng, kiểm trùng, upsert
└── fact_wms_audit_log.py            # MỚI: đọc stg, parse 11 cột, đổi giờ VN, kiểm trùng, full_refresh/upsert
transform/platinum/wms_audit/
└── view_wms_audit_trail_report.py   # MỚI: CREATE OR REPLACE VIEW
resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml  # MỚI: dim → fact → view
unit_test/gold/reconcile_wms_audit_log.py   # MỚI: đối soát stg vs fact vs view
```

**Structure Decision**: theo bản đồ repo trong CLAUDE.md. Domain mới `wms_audit` có thư mục riêng ở gold và platinum. Không sửa notebook đang chạy của domain khác.

### Plan: Rủi ro thực thi   ^[sdd-wms-audit-plan#s8]

| Rủi ro | Xử lý |
| --- | --- |
| Hành vi thật của `shared_udf` (`upsert`, `add_checksums`) có thể khác bản trong `common/` | Chạy tay trên UAT, so số dòng và checksum trước / sau (SC-007) |
| Dữ liệu UAT mới có `PO_RECEIPT` (2 thao tác) | SC-004 chỉ kiểm được luồng này; các luồng khác kiểm khi có dữ liệu |
| Nhãn seed chưa chốt (Q10) | Seed theo registry design 1.1; chốt nhãn thì sửa seed và chạy lại dim (upsert) |
| Nguồn A gửi GMT+7 (RISK-02) | SC-006: so 10 thao tác với giờ trên WMS |

### Plan: Complexity Tracking   ^[sdd-wms-audit-plan#s9]

Không có vi phạm constitution.

## Research   ^[sdd-wms-audit-research#s1]

Phase 0 của [[sdd-wms-audit-plan#Plan|plan.md]]. Mỗi mục ghi ba phần: quyết định, lý do, phương án đã loại.

Mục "Câu hỏi còn mở" ở cuối file ghi cách plan xử lý từng `[NEEDS CLARIFICATION]` còn lại trong spec. Các câu hỏi này không chặn thiết kế, nhưng phải trả lời trước khi nghiệm thu.

### Research: R1. Bảng nguồn theo môi trường   ^[sdd-wms-audit-research#s2]

- **Quyết định (sửa 2026-11-26):**
  - Bảng chính đọc trên UAT là view `lc_test.lc_audit_log_audit_log` (datlm11 chốt).
  - Notebook fact khai báo widget `sourceTable`, mặc định `lc_test.lc_audit_log_audit_log`, đọc `{catalog_name}.{sourceTable}`.
  - `load_table` chỉ truyền 5 tham số (`tableName`, `primaryKey`, `loadType`, `fromDate`, `toDate`), nên job **không** truyền được `sourceTable`; giá trị mặc định luôn được dùng.
  - Bỏ biến bundle `wms_audit_source`.
- **Lý do:**
  - DRD: trên UAT, bảng này chỉ đọc được qua view `lc_test.lc_audit_log_audit_log`.
  - Constitution C1: tham số theo môi trường đi qua widget hoặc biến bundle, không ghi cứng.
- **Đã loại:**
  - Ghi cứng `lc_stg` trong notebook: UAT không chạy được.
  - `if env == 'uat'` trong code: vi phạm tinh thần C1.
- **Còn mở:** khi lên prod, nguồn là `lc_stg.lc_audit_log_audit_log`. Lúc đó phải đổi mặc định của widget, hoặc sửa `load_table` để truyền thêm tham số. Cách đổi mặc định vẫn là tên theo môi trường nằm trong code (lệch tinh thần C1).

### Research: R2. Vị trí code, domain và config   ^[sdd-wms-audit-research#s3]

- **Quyết định:**
  - Đặt notebook ở `transform/gold/wms_audit/` và `transform/platinum/wms_audit/`; dòng config có `domain: wms_audit` (tên thư mục, vì `load_table` chạy `./{domain}/{table_name}`).
  - Không khai báo trong YAML `config/` (C2 1.1.0), giống `stream_agg_vac_shop_daily`.
  - Dòng config ghi vào `frt_uat_dataplatform_catalog.vac_test.config_table_1` (datlm11 chốt).
  - **Xung đột:** `transform/gold/load_table.py:57` đọc `{catalog}.vac_dw.config_table`, `transform/platinum/load_table.py:57` đọc `{catalog}.vac_serving.config_table`. Repo không có chỗ nào đọc `vac_test.config_table_1`. Nếu chỉ ghi vào `config_table_1` thì job gọi `load_table` sẽ lỗi ở `collect()[0]`. **Đã chốt (datlm11, 2026-11-26):** insert cùng dòng config vào cả `vac_dw.config_table` và `vac_serving.config_table` trên UAT (tasks T004).
  - Tạo job riêng `VAC_WAREHOUSE_WMS_AUDIT`.
- **Lý do:**
  - Domain mới, không thuộc domain nào hiện có.
  - Job riêng thì chạy lại hoặc tạm dừng được mà không ảnh hưởng `VAC_WAREHOUSE_CORE_FACT`.
- **Đã loại:** thêm task vào `VAC_WAREHOUSE_CORE_FACT`. Lịch chạy của stg audit log (Q5) có thể khác lịch nguồn vaccine.

### Research: R3. Đổi múi giờ   ^[sdd-wms-audit-research#s4]

- **Quyết định:**
  - `occurred_at = from_utc_timestamp(occurredAt, 'Asia/Ho_Chi_Minh')`.
  - `occurred_date_vn = to_date(occurred_at)`.
  - Không đổi `ingestedAt`, vì cột này chỉ dùng để lọc cửa sổ.
- **Lý do:** Q8 đã chốt stg lưu UTC; constitution C8 yêu cầu ghi múi giờ tường minh.
- **Hệ quả lọc cửa sổ:**
  - `fromDate`, `toDate` so trực tiếp với `ingestedAt` (UTC), đúng như DRD.
  - Cửa sổ ngày theo UTC lệch 7 tiếng so với ngày VN. Lệch này không làm mất dòng: cửa sổ liền nhau, và upsert theo `_id`.
- **Đã loại:** đổi `ingestedAt` sang giờ VN trước khi lọc. DRD không ghi cách này, và đổi múi giờ làm lệch cửa sổ.

### Research: R4. Seed dim (60 dòng)   ^[sdd-wms-audit-research#s5]

- **Quyết định:**
  - Viết 60 dòng thẳng trong notebook (61 thao tác của registry gộp thành 60 cặp (`flow_code`, `action_code`): `INPUT_TEMPERATURE` của `INTERNAL_TRANSFER` có 2 STT REF-01 là 19 và 22; datlm11 chốt 2026-11-26), bằng `spark.createDataFrame(data, schema)`, theo mẫu `transform/gold/camera_ai/dim_camera_ai_vaccine_error.py`.
  - Nội dung lấy từ registry design 1.1 §5.5: `flow_code`, `flow_name`, `action_code`, `action_name`, `verb`, `ref01_stt`.
  - Ghi bằng `upsert` theo (`flow_code`, `action_code`), theo DRD; bảng tạo bằng DDL trong notebook (R6).
- **Cờ `is_bu_required`:**
  - `true` cho 15 thao tác khớp nhãn với sheet "Audit trail cần show".
  - `false` cho 5 bước có dấu ❓, cho tới khi BA chốt (Q10).
- **Lý do:** repo chưa có file seed CSV; các dim tĩnh đều viết trong notebook.
- **Đã loại:**
  - File CSV trong repo: cần thêm cách đọc file trong bundle, chưa có tiền lệ.
  - Bảng config: thêm một bảng phải quản lý.
- **Hạn chế:**
  - `upsert` không xóa dòng bị bỏ khỏi seed. Khi BA đổi mã thì phải xóa tay, hoặc chuyển dim sang `full_refresh`.
  - Phần "Việc cần phán đoán" của constitution yêu cầu ghi rõ điều này. Dim không gọi `update_load_type`.

### Research: R5. Kiểm khóa trùng trước khi ghi (C9)   ^[sdd-wms-audit-research#s6]

- **Quyết định:** trước khi ghi, so `df.count()` với `df.select(pk).distinct().count()`. Lệch thì `raise ValueError` kèm 10 khóa trùng đầu tiên.
- **Áp dụng:**
  - Fact: PK `audit_id`.
  - Dim: PK (`flow_code`, `action_code`).
- **Lý do:** constitution C9. Repo chỉ có một tiền lệ kiểm bằng `assert`; `raise` cho thông báo rõ hơn, và `load_table` ghi log rồi ném lại lỗi (C2).
- **Đã loại:**
  - `dropDuplicates` trên fact: che lỗi tầng trước. Stg đã có grain 1 dòng / `_id`.

### Research: R6. DDL   ^[sdd-wms-audit-research#s7]

- **Quyết định (sửa 2026-11-26):** C4 1.1.0 không còn bắt buộc DDL trong `schema_manager/`. Mỗi notebook fact và dim tự chạy `CREATE TABLE IF NOT EXISTS` ở đầu, rồi luôn ghi bằng `upsert`. Không dùng `loadType` / `update_load_type` / `full_refresh`.
  - Lý do chọn thay vì mẫu `stream_agg_vac_shop_daily` (`tableExists` → `full_refresh`): `full_refresh` tạo bảng không có PK, partition, COMMENT mà DRD yêu cầu.
  - Lựa chọn này thuộc "Chưa quy định" #8 của constitution.
  - **Fact:** `CONSTRAINT fact_wms_audit_log_pk PRIMARY KEY(audit_id)`, `PARTITIONED BY (occurred_date_vn)`.
  - **Dim:** PK (`flow_code`, `action_code`).
  - Có `COMMENT` cho bảng và cột, ghi nghĩa theo cột template.
- **Lý do:** DRD ghi PK và partition `occurred_date_vn`. Mục "Chưa quy định" #3 của constitution cho phép chọn, và lựa chọn đã ghi ở đây.
- **Đã loại:**
  - `CLUSTER BY`: chỉ 1/74 bảng gold dùng, và DRD không yêu cầu.
  - Không khai báo PK: mất tài liệu về khóa.

### Research: R7. Job   ^[sdd-wms-audit-research#s8]

- **Quyết định:** tạo `resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml`.
  - **Tham số job:** `fromDate`, `toDate`.
  - **Task:** `dim_wms_audit_action` và `fact_wms_audit_log` chạy song song, cùng gọi `transform/gold/load_table`. Sau đó `view_wms_audit_trail_report` gọi `transform/platinum/load_table`, `depends_on` 2 task trên.
  - **Retry và timeout:** mỗi task `max_retries: 1`, `timeout_seconds: 3600`.
  - **Lịch:** `pause_status: ${var.is_paused}`.
  - **Báo lỗi:** email cho người sở hữu job.
- **Lý do:**
  - C2, C7.
  - Mục "Chưa quy định" #6: chọn có retry và timeout vì 111/316 task hiện có thiếu `max_retries`.
- **Giờ chạy:** để `quartz_cron_expression` tạm 06:00 hằng ngày, ghi chú chờ Q5.
- **Đã loại:** không đặt lịch. Khi đó không đạt SC-006 (D+1).

### Research: R8. View: tạo bằng notebook   ^[sdd-wms-audit-research#s9]

- **Quyết định:**
  - `transform/platinum/wms_audit/view_wms_audit_trail_report.py` chạy `CREATE OR REPLACE VIEW vac_serving.{table_name}`, theo mẫu `transform/platinum/core/view_dim_employee.py`.
  - Dòng config với `type: view`, `load_type: full_load`, `primary_key: audit_id`.
  - Không có checksum và cột `etl_*`: view không ghi bảng Delta, nên C4 không áp dụng.
- **Lý do:** đúng mẫu view hiện có trong repo.
- **Đã loại:** materialize thành bảng `serv_`. DRD chọn VIEW, và dữ liệu nhỏ.

### Research: R9. Phân quyền theo kho và họ tên nhân viên (Q3)   ^[sdd-wms-audit-research#s10]

- **Quyết định:** feature này **không** làm phân quyền theo kho trong view. FR-019 hoãn sang việc riêng khi chốt Q3.
  - View vẫn có `warehouse_code`, để sau này dùng được row filter của Unity Catalog hoặc lọc trên dashboard.
  - Quyền đọc view mặc định theo quyền schema `vac_serving` hiện có.
- **Lý do:** Q3 chưa chốt nơi làm (view, dashboard hay Unity Catalog). Chọn sai sẽ phải làm lại.
- **Cần người duyệt:** việc hoãn FR-019 phải được datlm11 hoặc QA đồng ý trước `/speckit-tasks`.

### Research: R10. Cảnh báo schemaVersion mới (Q9)   ^[sdd-wms-audit-research#s11]

- **Quyết định:**
  - Notebook fact đếm số dòng trong cửa sổ có `schemaVersion != 1`.
  - Nếu > 0: `print` cảnh báo kèm số dòng; fact vẫn nạp (DRD §Schema evolution).
  - Kênh báo (email, chat) chờ Q9.
- **Đã loại:** `raise` lỗi. Như vậy dừng cả báo cáo, trái DRD.

### Research: R11. Kiểm tra (không có test tự động trong CI)   ^[sdd-wms-audit-research#s12]

- **Quyết định:**
  - Thêm notebook `unit_test/gold/reconcile_wms_audit_log.py` chạy các check trong [contracts/](contracts/) và in kết quả.
  - Chạy tay trên workspace UAT sau mỗi lần sửa notebook. Kết quả (số dòng, trùng khóa, so trước / sau) nộp kèm merge request (CLAUDE.md).
  - So số dòng với Mongo (SC-001) làm tay cho tới khi có kết nối Mongo (Q5).
- **Đã loại:** thêm bước test vào Jenkinsfile. Ngoài phạm vi; thuộc constitution và quy trình CI.

### Research: Câu hỏi còn mở   ^[sdd-wms-audit-research#s13]

| Spec | Cách plan xử lý | Chặn gì |
| --- | --- | --- |
| Q2 `draftId` | Không thiết kế; dòng có `rootDoc.no` rỗng hiện `doc_no` rỗng | Không |
| Q3 phân quyền (FR-019) | Hoãn (R9) | Cần đồng ý hoãn |
| Q4 YCDC | Không ảnh hưởng schema | Không |
| Q5 giờ chạy | Lịch tạm 06:00 (R7) | SC-006 |
| Q6 ngưỡng kho | Đo và in tỷ lệ; không chặn job | SC-005 |
| Q7 retention | Không xóa dữ liệu (DRD #5) | Không |
| Q9 kênh cảnh báo | `print` (R10) | Không |
| Q10 nhãn, cờ BU | Seed theo registry; ❓ = `false` (R4) | Nghiệm thu nhãn |

## Quickstart   ^[sdd-wms-audit-quickstart#s1]

Chạy tay 3 notebook trên workspace UAT (datlm11, 2026-11-26). **Không** `bundle deploy`: deploy ghi đè thư mục chung `/Shared/bundle_share/...` và job của người khác. Không ghi `prod`. Câu SQL cụ thể nằm trong [contracts/](contracts/).

### Quickstart: Điều kiện trước   ^[sdd-wms-audit-quickstart#s2]

1. View nguồn đọc được trên UAT:

   ```sql
   select count(*), min(ingestedAt), max(ingestedAt)
   from frt_uat_dataplatform_catalog.lc_test.lc_audit_log_audit_log;
   ```

2. `lc_dw.dim_warehouse` có 1 dòng / `warehouse_code` (C10):

   ```sql
   select count(*) - count(distinct warehouse_code) from frt_uat_dataplatform_catalog.lc_dw.dim_warehouse;  -- 0
   ```

3. Cluster chạy notebook cài sẵn `shared_udf` (ví dụ cluster của bundle `0401-031647-s2mhprty`; cần kiểm).

### Quickstart: Chạy   ^[sdd-wms-audit-quickstart#s3]

1. Upload 3 notebook vào thư mục cá nhân trên UAT, từng file một:

   ```powershell
   databricks workspace import /Users/<email>/wms_audit/dim_wms_audit_action --file transform/gold/wms_audit/dim_wms_audit_action.py --language PYTHON --format SOURCE --overwrite --profile <profile-uat>
   ```

   Làm tương tự với `fact_wms_audit_log` và `view_wms_audit_trail_report`.

2. Mở từng notebook trên UAT, gắn cluster, nhập widget rồi Run all, theo thứ tự:

   | Notebook | Widget |
   | --- | --- |
   | `dim_wms_audit_action` | `tableName=dim_wms_audit_action`, `primaryKey=flow_code,action_code` |
   | `fact_wms_audit_log` | `tableName=fact_wms_audit_log`, `primaryKey=audit_id`, `fromDate=2026-11-01`, `toDate=2026-12-01`, `sourceTable=lc_test.lc_audit_log_audit_log` |
   | `view_wms_audit_trail_report` | `tableName=view_wms_audit_trail_report` |

   Bảng fact và dim tự tạo ở lần chạy đầu bằng DDL trong notebook (R6).

3. Chạy lại `fact_wms_audit_log` cùng widget lần hai, để có kết quả check F6.

### Quickstart: Kiểm tra   ^[sdd-wms-audit-quickstart#s4]

| Bước | Check | Kỳ vọng |
| --- | --- | --- |
| 1 | D1–D6 ([[sdd-wms-audit-spec#Contract dim\|dim]]) | 60 dòng, không trùng, fact không thiếu nhãn |
| 2 | F1–F6 ([[sdd-wms-audit-spec#Contract fact\|fact]]) | Không trùng, đủ dòng, giờ + 7, chạy lại không đổi |
| 3 | V1–V7 ([[sdd-wms-audit-spec#Contract view\|view]]) | Đủ dòng, đúng định dạng |
| 4 | Lọc view theo một `doc_no` có trong UAT, so với MongoDB `wms_audit_log` theo `rootDoc.no` | Khớp từng dòng ở 6 cột dữ liệu (SC-004) |
| 5 | Chọn 10 thao tác, so `action_time` với giờ trên màn hình WMS | Bằng nhau (SC-006, RISK-02) |
| 6 | Chạy `unit_test/gold/reconcile_wms_audit_log.py` | In đủ kết quả các check trên |

Snapshot ngày 2026-11-26: UAT mới có `PO_RECEIPT` với `CREATE_DOC` và `COMPLETE_COUNT`, tổng 18 dòng. Bước 4 và 5 chỉ kiểm được 2 thao tác này.

### Quickstart: Nộp kèm merge request   ^[sdd-wms-audit-quickstart#s5]

Số dòng dim, fact, view; kết quả F1–F6, D1–D6, V1–V7; bảng so sánh 2 lần chạy (F6).

## Liên kết
- [[#Research]] **DETAILS** → [[#Plan: Summary]] — quyết định R1–R11 cho cách làm trong plan
- [[#Plan: Constitution Check]] **VERIFIES** → [[#Research: R6. DDL]] — C4 1.1.0, DDL trong notebook
- [[#Plan: Constitution Check]] **VERIFIES** → [[#Research: R1. Bảng nguồn theo môi trường]] — cảnh báo C1 vì nguồn mặc định `lc_test`
- [[#Research: R2. Vị trí code, domain và config]] **APPLIES_RULE** → [[#Plan: Source Code (repository root)]] — thư mục `wms_audit/`, không YAML
- [[#Research: R7. Job]] **SCHEDULES** → [[#Plan: Source Code (repository root)]] — job dim + fact → view
- [[#Research: R11. Kiểm tra (không có test tự động trong CI)]] **DETAILS** → [[#Quickstart: Kiểm tra]] — notebook đối soát và các bước kiểm
- [[#Quickstart: Chạy]] **APPLIES_RULE** → [[#Plan: Technical Context]] — chạy tay trên UAT, không bundle deploy
- [[#Plan: Rủi ro thực thi]] **CONTRASTS_WITH** → [[#Research: R3. Đổi múi giờ]] — RISK-02 nguồn A có thể gửi GMT+7

## Key Takeaways
- Plan kiểm constitution hai lần (trước và sau thiết kế); gate PASS, các cảnh báo được ghi rõ (C1 nguồn mặc định, C2 bảng config).
- Mỗi quyết định trong research có lý do và phương án loại; một số được sửa sau khi đối chiếu bảng production và yêu cầu chỉ chạy tay trên UAT.
- `load_table` chỉ truyền 5 tham số, nên chọn nguồn theo môi trường phải dùng giá trị mặc định của widget; nguồn prod còn mở.
- DDL đặt trong notebook (`CREATE TABLE IF NOT EXISTS`) để giữ PK, partition, COMMENT; luôn `upsert`.

## Liên quan
- [[sdd-wms-audit-spec]] — spec là đầu vào của plan
- [[sdd-wms-audit-implementation]] — tasks sinh từ plan và kết quả chạy
- [[vaccine-dataplatform-constitution]] — luật dùng trong constitution check
- [[sdd-tools-and-workflows]] — Spec Kit và lệnh `/speckit-plan`

## Nguồn
- [[sdd-wms-audit-plan]] (silver) — `poc/specs/001-wms-audit-trail/plan.md`
- [[sdd-wms-audit-research]] (silver) — `poc/specs/001-wms-audit-trail/research.md`
- [[sdd-wms-audit-quickstart]] (silver) — `poc/specs/001-wms-audit-trail/quickstart.md`
