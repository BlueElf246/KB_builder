# Research: Audit trail giao dịch Kho Tổng Vaccine

Phase 0 của [plan.md](plan.md). Mỗi mục ghi ba phần: quyết định, lý do, phương án đã loại.

Mục "Câu hỏi còn mở" ở cuối file ghi cách plan xử lý từng `[NEEDS CLARIFICATION]` còn lại trong spec. Các câu hỏi này không chặn thiết kế, nhưng phải trả lời trước khi nghiệm thu.

## R1. Bảng nguồn theo môi trường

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

## R2. Vị trí code, domain và config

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

## R3. Đổi múi giờ

- **Quyết định:**
  - `occurred_at = from_utc_timestamp(occurredAt, 'Asia/Ho_Chi_Minh')`.
  - `occurred_date_vn = to_date(occurred_at)`.
  - Không đổi `ingestedAt`, vì cột này chỉ dùng để lọc cửa sổ.
- **Lý do:** Q8 đã chốt stg lưu UTC; constitution C8 yêu cầu ghi múi giờ tường minh.
- **Hệ quả lọc cửa sổ:**
  - `fromDate`, `toDate` so trực tiếp với `ingestedAt` (UTC), đúng như DRD.
  - Cửa sổ ngày theo UTC lệch 7 tiếng so với ngày VN. Lệch này không làm mất dòng: cửa sổ liền nhau, và upsert theo `_id`.
- **Đã loại:** đổi `ingestedAt` sang giờ VN trước khi lọc. DRD không ghi cách này, và đổi múi giờ làm lệch cửa sổ.

## R4. Seed dim (60 dòng)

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

## R5. Kiểm khóa trùng trước khi ghi (C9)

- **Quyết định:** trước khi ghi, so `df.count()` với `df.select(pk).distinct().count()`. Lệch thì `raise ValueError` kèm 10 khóa trùng đầu tiên.
- **Áp dụng:**
  - Fact: PK `audit_id`.
  - Dim: PK (`flow_code`, `action_code`).
- **Lý do:** constitution C9. Repo chỉ có một tiền lệ kiểm bằng `assert`; `raise` cho thông báo rõ hơn, và `load_table` ghi log rồi ném lại lỗi (C2).
- **Đã loại:**
  - `dropDuplicates` trên fact: che lỗi tầng trước. Stg đã có grain 1 dòng / `_id`.

## R6. DDL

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

## R7. Job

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

## R8. View: tạo bằng notebook

- **Quyết định:**
  - `transform/platinum/wms_audit/view_wms_audit_trail_report.py` chạy `CREATE OR REPLACE VIEW vac_serving.{table_name}`, theo mẫu `transform/platinum/core/view_dim_employee.py`.
  - Dòng config với `type: view`, `load_type: full_load`, `primary_key: audit_id`.
  - Không có checksum và cột `etl_*`: view không ghi bảng Delta, nên C4 không áp dụng.
- **Lý do:** đúng mẫu view hiện có trong repo.
- **Đã loại:** materialize thành bảng `serv_`. DRD chọn VIEW, và dữ liệu nhỏ.

## R9. Phân quyền theo kho và họ tên nhân viên (Q3)

- **Quyết định:** feature này **không** làm phân quyền theo kho trong view. FR-019 hoãn sang việc riêng khi chốt Q3.
  - View vẫn có `warehouse_code`, để sau này dùng được row filter của Unity Catalog hoặc lọc trên dashboard.
  - Quyền đọc view mặc định theo quyền schema `vac_serving` hiện có.
- **Lý do:** Q3 chưa chốt nơi làm (view, dashboard hay Unity Catalog). Chọn sai sẽ phải làm lại.
- **Cần người duyệt:** việc hoãn FR-019 phải được datlm11 hoặc QA đồng ý trước `/speckit-tasks`.

## R10. Cảnh báo `schemaVersion` mới (Q9)

- **Quyết định:**
  - Notebook fact đếm số dòng trong cửa sổ có `schemaVersion != 1`.
  - Nếu > 0: `print` cảnh báo kèm số dòng; fact vẫn nạp (DRD §Schema evolution).
  - Kênh báo (email, chat) chờ Q9.
- **Đã loại:** `raise` lỗi. Như vậy dừng cả báo cáo, trái DRD.

## R11. Kiểm tra (không có test tự động trong CI)

- **Quyết định:**
  - Thêm notebook `unit_test/gold/reconcile_wms_audit_log.py` chạy các check trong [contracts/](contracts/) và in kết quả.
  - Chạy tay trên workspace UAT sau mỗi lần sửa notebook. Kết quả (số dòng, trùng khóa, so trước / sau) nộp kèm merge request (CLAUDE.md).
  - So số dòng với Mongo (SC-001) làm tay cho tới khi có kết nối Mongo (Q5).
- **Đã loại:** thêm bước test vào Jenkinsfile. Ngoài phạm vi; thuộc constitution và quy trình CI.

## Câu hỏi còn mở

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
