# Dẫn chứng cho constitution vaccine_dataplatform

Đi kèm `.specify/memory/constitution.md` phiên bản **1.1.0**; mã luật C1–C11 theo file đó.

**Sửa cho 1.1.0 (2026-11-26):** C2 không còn bắt buộc khai báo trong YAML `config/`; C4 không còn bắt buộc DDL trong `schema_manager/`. Bảng production `vac_serving.stream_agg_vac_shop_daily` (commit `858ffcd5`) là ví dụ: không có trong YAML, không có DDL trong `schema_manager/`, tự tạo bảng ở lần chạy đầu. Số đo dưới đây vẫn đo ở commit `e75b6628`.

Đọc chỉ đọc repo này ở commit `e75b6628`. Không chạy code trong repo, không truy vấn Databricks.
Số đo dùng tìm mẫu chữ trên code (bỏ dòng comment `#`), nên là gần đúng. "Notebook bảng" = file `dim_ / fact_ / agg_ / view_ / serv_`: **112 gold, 129 platinum**.

## Từng luật

| # | Số đo | Nguồn | Ngoại lệ |
| --- | --- | --- | --- |
| C1 | 112/112 gold, 129/129 platinum gọi `setup_catalog` | `common/setup_catalog.py:6-12`; commit `253d906e`, `9231c169`, `74eb953d`, `5ebba139`, `0cc83a7f` (bỏ hardcode) | `transform/platinum/stream/stream_agg_lab_shop_daily.py:189,192-194` (cứng prod); `notification/monitor_powerbi.py:75,235` (cứng UAT); `unit_test/` (5 file) |
| C2 | Bảng job gọi qua `load_table` nhưng không có trong YAML: **62/123 gold, 38/73 platinum**. Từ 1.1.0 đây không còn là vi phạm; luật chỉ cần dòng trong `config_table` | `transform/gold/load_table.py:57-62,98-100,116-132`; `transform/platinum/load_table.py` cùng dòng | Bảng thật có thể được insert tay vào `config_table`; chưa kiểm tra trên Databricks |
| C3 | Gold đọc `vac_lnd`: 1/139 file. Serving đọc `vac_stg`: 4/140, `vac_lnd`: 0/140 | `docs/DRD-GORIC-1240-sla-ecom-d1.md:51` | gold: `dim_health_monitoring_injection_site_reaction`; serving: `fact_forecast_ecom_workload`, `view_satellite_mrsavc_deposit_metrics`, `fact_incentive_lab_home_sampling_employee_daily_bonus`, `agg_nutrition_test_by_shop` |
| C4 | Notebook có gọi hàm ghi: `add_checksums` 99/103 gold, 100/105 platinum; `etl_by` 94/103 và 91/105; `etl_date` 94/103 và 95/105 | `common/upsert.py:19-21`; `common/hash_utils.py:57-81`; ví dụ `transform/gold/wms_audit/fact_wms_audit_log.py` (feature 001) | DRD GORIC-1240 dùng `DELETE` + `INSERT` thay `full_refresh`, có ghi lý do (giữ COMMENT, PK, CLUSTER BY). Từ 1.1.0, DDL đặt trong notebook (`CREATE TABLE IF NOT EXISTS`) cũng hợp lệ |
| C5 | File có `< to_date`: 54 gold, 44 platinum. File có `<= to_date`: 2 gold, 13 platinum | DRD dòng 612; `fact_wms_audit_log.py:59-62` | 15 file dùng `<=` |
| C6 | Đặt ở `kafka_to_stg` và `kafka_to_landing` | `ingest/streaming/kafka_to_stg.py:47-54,469-472`; phần MIGRATION trong `resources/pipelines/vac_oms_streaming.yml` | Chưa rà hết các luồng streaming cũ |
| C7 | `run_as` có ở 21/26 file job; 8/8 file có lịch dùng `${var.is_paused}`; quét một số mẫu secret phổ biến: không thấy secret thật | `connector/connection.py:8,26`; `resources/jobs/VAC_WAREHOUSE_CORE_FACT.yml:268` | Không có `run_as` trong file: `lab_realtime_mrsa`, `vac_incentive_satellite_shop_sales`, `vac_realtime`, `vac_realtime_satellite_shop`, `vac_reward_point_streaming`. Bundle `ci` và `prod` có `run_as` cấp target, `uat` không có. **Secret ghi cứng:** `transform/gold/promotion/dim_voucher_code_series_map.py:51` có token API trong `API_HEADERS` (phát hiện 2026-11-26; bản đo trước ghi "không thấy secret thật" là sai). Cần chuyển sang secret scope và thu hồi token |
| C8 | `get_current_timestamp` (mặc định `Asia/Bangkok`, cùng +7) ở 89/112 gold, 96/129 platinum | `common/handle_datetime.py:73`; lỗi thật: `4f4e1363` (`+00:00` sửa thành `+07:00`), `12d56553` và `64300945` (`datetime.now()` sai ngày) | 9 file dùng hàm `current_date(`; `datetime.now()` còn lại chủ yếu để đo thời gian chạy |
| C9, C10 | Chỉ 1 notebook transform so khóa trùng bằng assert (feature 001 thêm kiểm trùng bằng `raise` ở `transform/gold/wms_audit/`) | bản nháp `dim_wms_audit_action.py:143` ở nhánh `features/DCR-743`; lỗi thật: `115cd0d4` (dim trùng `sku`), `c92ad72c`, `77bb4b47`, `0cbd4d21` (so cột với chính nó); DRD T2 dòng 793 | Notebook bảng platinum không có assert hay raise. `lc_dw.dim_warehouse` trên UAT có 15 dòng `warehouse_code` rỗng (đo 2026-11-26), join phải bỏ mã rỗng |
| C11 | Không thấy test tự động trong CI | DRD T6, T7 dòng 797-798 | DRD dòng 622 tự nêu: xóa và ghi là 2 lệnh riêng, lỗi giữa chừng thì khoảng đó tạm trống |

## Chỗ nghi là lỗi, cần người xác nhận

1. **Log có thể đếm dòng của `config_table` thay vì bảng đích.** `transform/gold/load_table.py:57,112` và bản platinum truyền `path` = `config_table` vào `tableNameFormatted`; `common/insert_into_logging_table.py:43-47` đọc history của đúng bảng đó. `load_table` import từ `shared_udf`, không có trong repo, nên cần đối chiếu bản thật.
2. **`~is_prod` luôn đúng.** `common/read_table.py:3,16`: `~0 = -1`, `~1 = -2`, đều là true, nên cờ không chặn gì.
3. **`is_prod=1` thì không ghi gì và không báo lỗi.** `common/write_table.py:5,22,43,59`.
4. **Nạp lại config từ YAML sẽ ghi đè cả `config_table`.** `config/insert_gold_config_table.py:93` và bản platinum gọi `full_refresh`. Nếu chạy được, bảng chỉ có trong `config_table` (xem C2) sẽ mất config và `load_type` trở về giá trị YAML. Theo YAML hiện tại script dừng trước khi ghi vì thiếu trường bắt buộc: gold `fact_incentive_satellite_shop_injection` thiếu `load_type`; platinum 3 bảng `agg_family_package_*` thiếu `primary_key`. Vì vậy YAML không dựng lại được config.
5. **YAML platinum trùng tên:** `view_dim_shop_vaccine`; `agg_incentive_satellite_shop_inside` (hai `primary_key` khác nhau). `load_table` lấy `collect()[0]`, nên nếu `config_table` cũng trùng thì kết quả phụ thuộc thứ tự dòng.
6. **`update_load_type` được gọi ở 37 notebook platinum.** Bản trong `transform/gold/common/update_load_type.py` chỉ cập nhật `vac_dw.config_table`, trong khi platinum đọc `vac_serving.config_table`. Bản trong `shared_udf` có thể khác.
7. **Dedup silver không xác định** khi không có `dateKeys`: `transform/silver/deduplicate.py:18` sắp theo `lit('dummy')`.
8. **Đẩy ra SQL Server:** `common/delete_and_insert_data_with_time_interval_odbc.py:53-70` xóa, commit, rồi mới insert. Lỗi giữa chừng thì bảng đích mất khoảng dữ liệu đó.
9. **`ci` và `uat` dùng cùng `cluster_id`** ở `databricks.yml:39,57`, trong khi là hai workspace khác nhau.

## Guardrail hiện có

| Hạng mục | Hiện trạng |
| --- | --- |
| CI | `Jenkinsfile:26-44`: chỉ `bundle validate` rồi `bundle deploy`, không có bước lint/test |
| Lint, format | Không thấy cấu hình trong file git theo dõi |
| Unit test | 7 file trong `unit_test/`; Jenkinsfile không gọi |
| Code dùng chung | 108/112 gold và 129/129 platinum dùng `shared_udf`; package không nằm trong repo |
| Job | 316 task: 111 không có `max_retries`, 138 không có `timeout_seconds`; email báo lỗi ở 5/26 file job |
| DDL | gold 74 bảng (25 có PK, 1 có CLUSTER BY, 3 có COMMENT); platinum 49 bảng (6 / 2 / 3); đếm gần đúng |
| Lịch sử | 630/2.689 commit không merge có chữ fix hoặc bug (theo tên commit, gần đúng) |

## Không đưa vào constitution

| Nội dung | Đưa đi đâu |
| --- | --- |
| Shop `58000`, rule incentive, công thức doanh thu | Spec từng báo cáo |
| `tenant_code = 'VAC'`, `sources IN (1,3,6,7)` | Spec GORIC-1240 |
| Cách tách pipeline Kafka, AUTO CDC | Tài liệu thiết kế streaming |
| `is_test`: tên chứa `test` hoặc `dx` (`common/is_test.py:20`) | Spec, cần BA xác nhận |

## Chưa xem

Phần lớn thân của các notebook (đo bằng mẫu chữ, đọc kỹ một số file), `automation_tests/`, `serving/` ngoài phần đẩy SQL Server, Jira, nhận xét merge request, quyền Unity Catalog, bản thật của `shared_udf` và `config_table`.
