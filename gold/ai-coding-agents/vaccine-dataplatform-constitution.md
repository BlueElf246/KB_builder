---
topic: ai-coding-agents
sources: [vaccine-dataplatform-constitution#s1-s8, vaccine-dataplatform-constitution-evidence#s1-s6]
updated: 2026-11-26
---

# Constitution vaccine_dataplatform (1.1.0) và dẫn chứng

Constitution của repo vaccine_dataplatform (`poc`), rút từ code ở commit `e75b6628`: 11 luật C1–C11 viết theo EARS, chia QUY ƯỚC (code đang làm theo phần lớn) và MỤC TIÊU (code chưa làm đều), cùng việc cần phán đoán, 8 điểm chưa quy định và cách sửa. Bản 1.1.0 (2026-11-26) nới C2 (không bắt buộc YAML) và C4 (không bắt buộc DDL trong `schema_manager/`). File dẫn chứng ghi số đo, nguồn và ngoại lệ cho từng luật. Đây là bước 1 (constitution) của use-case SDD cho feature audit trail WMS; toàn bộ luật vẫn ở dạng chữ (tầng prose).

## Constitution   ^[vaccine-dataplatform-constitution#s1]

| Mục | Nội dung |
| --- | --- |
| Phiên bản | 1.1.0 |
| Ngày phê duyệt | 2026-11-26 |
| Sửa lần cuối | 2026-11-26 (1.1.0: nới C2, C4) |
| Rút từ | commit `e75b6628` (2026-11-13) |
| Dẫn chứng | [[vaccine-dataplatform-constitution#Dẫn chứng\|docs/constitution-evidence.md]] |

Constitution là luật chung cho mọi spec, plan và thay đổi code trong repo này. Luật của riêng một báo cáo nằm trong spec của báo cáo đó.

Nhãn: **[QUY ƯỚC]** = code đang làm theo phần lớn; mọi thay đổi mới phải theo. **[MỤC TIÊU]** = code chưa làm đều; mọi thay đổi mới phải theo, code cũ sửa dần.

| # | Luật | Nhãn |
| --- | --- | --- |
| C1 | Catalog và môi trường | QUY ƯỚC |
| C2 | Đăng ký bảng, chạy qua `load_table` | QUY ƯỚC |
| C3 | Phân tầng đọc | QUY ƯỚC |
| C4 | Cách ghi và cột kỹ thuật | QUY ƯỚC |
| C5 | Khoảng ngày `[fromDate, toDate)` | QUY ƯỚC |
| C6 | Landing từ Kafka không bị reset | QUY ƯỚC |
| C7 | Secret và danh tính chạy job | QUY ƯỚC |
| C8 | Giờ Việt Nam | MỤC TIÊU |
| C9 | Khóa chính duy nhất trước khi ghi | MỤC TIÊU |
| C10 | Khóa join phía dim duy nhất | MỤC TIÊU |
| C11 | Chạy lại cho cùng kết quả | MỤC TIÊU |

### Constitution: Luật quy ước   ^[vaccine-dataplatform-constitution#s2]

**C1. Catalog và môi trường.** Mọi notebook SHALL lấy catalog bằng `setup_catalog()`. Notebook SHALL NOT ghi cứng catalog theo môi trường. Tham số theo môi trường (tên DB đích, config) SHALL đi qua widget hoặc biến bundle.

**C2. Đăng ký bảng.** WHERE một bảng gold hoặc serving chạy theo lô, bảng đó SHALL chạy qua `transform/<tầng>/load_table` và SHALL có dòng config trong `config_table` mà `load_table` đọc. Không bắt buộc có trong `config/*_config_table_data.yaml`. IF notebook lỗi THEN `load_table` SHALL ghi log lỗi rồi ném lại lỗi.

**C3. Phân tầng.** Gold SHALL NOT đọc `vac_lnd`. Serving SHALL NOT đọc `vac_lnd` hoặc `vac_stg`.

**C4. Cách ghi.** WHEN ghi bảng Delta gold hoặc serving, dữ liệu SHALL có `primary_checksum`, `record_checksum`, `etl_date`, `etl_by`, và notebook SHALL ghi bằng hàm chung (`upsert`, `full_refresh`, `scd_type_*`). IF cần cách ghi khác THEN lý do SHALL được ghi trong DRD. Không bắt buộc DDL nằm trong `schema_manager/`.

**C5. Khoảng ngày.** WHERE bảng nạp incremental theo ngày, điều kiện lọc SHALL là `>= fromDate` và `< toDate`.

**C6. Landing.** Bảng `vac_lnd` nạp từ Kafka SHALL đặt `pipelines.reset.allowed = false`. WHEN thay pipeline sở hữu các bảng này, người thực hiện SHALL backup landing trước.

**C7. Secret và danh tính.** Mật khẩu, token SHALL lấy từ secret scope. Job SHALL chạy bằng service principal (`run_as`). Lịch chạy SHALL dùng `${var.is_paused}`.

### Constitution: Luật mục tiêu   ^[vaccine-dataplatform-constitution#s3]

**C8. Giờ Việt Nam.** WHEN tính ngày nghiệp vụ, code SHALL dùng múi giờ Việt Nam tường minh, và SHALL NOT dùng `datetime.now()` không có múi giờ hoặc offset `+00:00`.

**C9. Khóa chính duy nhất.** IF dữ liệu sắp ghi có khóa chính trùng THEN notebook SHALL báo lỗi và không ghi.

**C10. Khóa join phía dim.** WHEN join với dim để lấy thuộc tính, khóa join phía dim SHALL là duy nhất.

**C11. Chạy lại.** WHEN chạy lại cùng khoảng ngày trên cùng dữ liệu nguồn, bảng đích SHALL có cùng kết quả nghiệp vụ (không tính `etl_date`, `etl_by`).

### Constitution: Việc cần phán đoán   ^[vaccine-dataplatform-constitution#s4]

- Chọn `full_load` hay `incremental_load`. Repo dùng `full_load` như lần nạp đầu rồi tự chuyển sang incremental; bảng luôn ghi đè phải ghi rõ và không gọi `update_load_type`.
- Dedup phải ghi lý do: vì sao nguồn trùng và giữ bản nào.

### Constitution: Chưa quy định   ^[vaccine-dataplatform-constitution#s5]

Các điểm dưới đây chưa thành luật. Gặp các điểm này thì ghi lựa chọn và lý do vào spec, không tự chọn.

1. Gold có được đọc `vac_serving` không.
2. Số tiền dùng `decimal` hay `double`.
3. `PRIMARY KEY`, `CLUSTER BY`, `COMMENT` trong DDL có bắt buộc không.
4. Xóa rồi ghi, hay thay nguyên khoảng trong một giao dịch.
5. Bỏ họ tên, SĐT, mã LCV của khách ở serving là luật chung hay chỉ của GORIC-1240.
6. Retry, timeout, email báo lỗi có bắt buộc cho mọi job không.
7. Agent được ghi schema nào, và ai duyệt lệnh ghi prod.
8. DDL đặt ở đâu: `schema_manager/`, hay notebook tự tạo bảng ở lần chạy đầu (như `stream_agg_vac_shop_daily`).

### Constitution: Thứ tự ưu tiên   ^[vaccine-dataplatform-constitution#s6]

1. Constitution thắng spec, plan và code.
2. IF spec cần làm khác một luật THEN spec SHALL ghi rõ luật bị vượt, lý do, và người duyệt ngoại lệ. Ngoại lệ chỉ áp cho spec đó.
3. Ngoại lệ lặp lại ở nhiều spec là dấu hiệu nên sửa luật.

### Constitution: Sửa constitution   ^[vaccine-dataplatform-constitution#s7]

- Mọi thay đổi đi qua merge request riêng, có tech lead duyệt.
- Thêm luật mới phải kèm dẫn chứng: lỗi đã xảy ra, DRD, hoặc số đo trên code; và ghi cách máy kiểm tra (lint, test, CI, quyền), hoặc ghi rõ là việc cần phán đoán.
- Tăng phiên bản theo mức thay đổi:
  - **MAJOR:** bỏ luật, hoặc đổi nghĩa luật làm code đang đúng thành sai.
  - **MINOR:** thêm luật, hoặc chuyển luật từ MỤC TIÊU sang QUY ƯỚC.
  - **PATCH:** sửa câu chữ, không đổi nghĩa.
- Cập nhật "Sửa lần cuối" và file dẫn chứng cùng lúc.

### Constitution: Lịch sử thay đổi   ^[vaccine-dataplatform-constitution#s8]

| Phiên bản | Ngày | Nội dung |
| --- | --- | --- |
| 1.0.0 | 2026-11-26 | Bản đầu, rút từ commit `e75b6628` |
| 1.1.0 | 2026-11-26 | C2 bỏ yêu cầu có trong YAML `config/`, chỉ cần dòng trong `config_table`. C4 bỏ yêu cầu DDL trong `schema_manager/`. Thêm "Chưa quy định" #8. Theo yêu cầu datlm11; chờ tech lead duyệt qua MR |

## Dẫn chứng   ^[vaccine-dataplatform-constitution-evidence#s1]

Đi kèm `.specify/memory/constitution.md` phiên bản **1.1.0**; mã luật C1–C11 theo file đó.

**Sửa cho 1.1.0 (2026-11-26):** C2 không còn bắt buộc khai báo trong YAML `config/`; C4 không còn bắt buộc DDL trong `schema_manager/`. Bảng production `vac_serving.stream_agg_vac_shop_daily` (commit `858ffcd5`) là ví dụ: không có trong YAML, không có DDL trong `schema_manager/`, tự tạo bảng ở lần chạy đầu. Số đo dưới đây vẫn đo ở commit `e75b6628`.

Đọc chỉ đọc repo này ở commit `e75b6628`. Không chạy code trong repo, không truy vấn Databricks.
Số đo dùng tìm mẫu chữ trên code (bỏ dòng comment `#`), nên là gần đúng. "Notebook bảng" = file `dim_ / fact_ / agg_ / view_ / serv_`: **112 gold, 129 platinum**.

### Dẫn chứng: Từng luật   ^[vaccine-dataplatform-constitution-evidence#s2]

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

### Dẫn chứng: Chỗ nghi là lỗi, cần người xác nhận   ^[vaccine-dataplatform-constitution-evidence#s3]

1. **Log có thể đếm dòng của `config_table` thay vì bảng đích.** `transform/gold/load_table.py:57,112` và bản platinum truyền `path` = `config_table` vào `tableNameFormatted`; `common/insert_into_logging_table.py:43-47` đọc history của đúng bảng đó. `load_table` import từ `shared_udf`, không có trong repo, nên cần đối chiếu bản thật.
2. **`~is_prod` luôn đúng.** `common/read_table.py:3,16`: `~0 = -1`, `~1 = -2`, đều là true, nên cờ không chặn gì.
3. **`is_prod=1` thì không ghi gì và không báo lỗi.** `common/write_table.py:5,22,43,59`.
4. **Nạp lại config từ YAML sẽ ghi đè cả `config_table`.** `config/insert_gold_config_table.py:93` và bản platinum gọi `full_refresh`. Nếu chạy được, bảng chỉ có trong `config_table` (xem C2) sẽ mất config và `load_type` trở về giá trị YAML. Theo YAML hiện tại script dừng trước khi ghi vì thiếu trường bắt buộc: gold `fact_incentive_satellite_shop_injection` thiếu `load_type`; platinum 3 bảng `agg_family_package_*` thiếu `primary_key`. Vì vậy YAML không dựng lại được config.
5. **YAML platinum trùng tên:** `view_dim_shop_vaccine`; `agg_incentive_satellite_shop_inside` (hai `primary_key` khác nhau). `load_table` lấy `collect()[0]`, nên nếu `config_table` cũng trùng thì kết quả phụ thuộc thứ tự dòng.
6. **`update_load_type` được gọi ở 37 notebook platinum.** Bản trong `transform/gold/common/update_load_type.py` chỉ cập nhật `vac_dw.config_table`, trong khi platinum đọc `vac_serving.config_table`. Bản trong `shared_udf` có thể khác.
7. **Dedup silver không xác định** khi không có `dateKeys`: `transform/silver/deduplicate.py:18` sắp theo `lit('dummy')`.
8. **Đẩy ra SQL Server:** `common/delete_and_insert_data_with_time_interval_odbc.py:53-70` xóa, commit, rồi mới insert. Lỗi giữa chừng thì bảng đích mất khoảng dữ liệu đó.
9. **`ci` và `uat` dùng cùng `cluster_id`** ở `databricks.yml:39,57`, trong khi là hai workspace khác nhau.

### Dẫn chứng: Guardrail hiện có   ^[vaccine-dataplatform-constitution-evidence#s4]

| Hạng mục | Hiện trạng |
| --- | --- |
| CI | `Jenkinsfile:26-44`: chỉ `bundle validate` rồi `bundle deploy`, không có bước lint/test |
| Lint, format | Không thấy cấu hình trong file git theo dõi |
| Unit test | 7 file trong `unit_test/`; Jenkinsfile không gọi |
| Code dùng chung | 108/112 gold và 129/129 platinum dùng `shared_udf`; package không nằm trong repo |
| Job | 316 task: 111 không có `max_retries`, 138 không có `timeout_seconds`; email báo lỗi ở 5/26 file job |
| DDL | gold 74 bảng (25 có PK, 1 có CLUSTER BY, 3 có COMMENT); platinum 49 bảng (6 / 2 / 3); đếm gần đúng |
| Lịch sử | 630/2.689 commit không merge có chữ fix hoặc bug (theo tên commit, gần đúng) |

### Dẫn chứng: Không đưa vào constitution   ^[vaccine-dataplatform-constitution-evidence#s5]

| Nội dung | Đưa đi đâu |
| --- | --- |
| Shop `58000`, rule incentive, công thức doanh thu | Spec từng báo cáo |
| `tenant_code = 'VAC'`, `sources IN (1,3,6,7)` | Spec GORIC-1240 |
| Cách tách pipeline Kafka, AUTO CDC | Tài liệu thiết kế streaming |
| `is_test`: tên chứa `test` hoặc `dx` (`common/is_test.py:20`) | Spec, cần BA xác nhận |

### Dẫn chứng: Chưa xem   ^[vaccine-dataplatform-constitution-evidence#s6]

Phần lớn thân của các notebook (đo bằng mẫu chữ, đọc kỹ một số file), `automation_tests/`, `serving/` ngoài phần đẩy SQL Server, Jira, nhận xét merge request, quyền Unity Catalog, bản thật của `shared_udf` và `config_table`.

## Liên kết
- [[#Dẫn chứng: Từng luật]] **VERIFIES** → [[#Constitution: Luật quy ước]] — số đo trên code cho C1–C7 (ví dụ C2 62/123 gold không có YAML, C7 token ghi cứng)
- [[#Dẫn chứng: Từng luật]] **VERIFIES** → [[#Constitution: Luật mục tiêu]] — số đo và lỗi thật cho C8–C11
- [[#Constitution: Lịch sử thay đổi]] **RECORDS_CHANGE_OF** → [[#Constitution: Luật quy ước]] — 1.1.0 nới C2 và C4
- [[#Constitution: Chưa quy định]] **CONTRASTS_WITH** → [[#Constitution: Luật quy ước]] — điểm chưa thành luật thì ghi lựa chọn vào spec, không tự chọn
- [[#Constitution: Sửa constitution]] **DETAILS** → [[#Constitution: Lịch sử thay đổi]] — quy tắc MAJOR/MINOR/PATCH và duyệt qua MR
- [[#Dẫn chứng: Guardrail hiện có]] **EXPLAINS** → [[#Constitution: Luật mục tiêu]] — CI chỉ validate/deploy, không lint/test, nên luật mục tiêu chưa có máy kiểm

## Key Takeaways
- 11 luật: 7 QUY ƯỚC (C1–C7) và 4 MỤC TIÊU (C8–C11); tất cả đang ở dạng chữ, chưa luật nào có kiểm tra tất định trong CI.
- 1.1.0 nới C2 (chỉ cần dòng `config_table`) và C4 (DDL không bắt buộc trong `schema_manager/`), theo cách bảng production `stream_agg_vac_shop_daily` đã làm.
- Dẫn chứng đo bằng mẫu chữ trên code; bổ sung 2026-11-26: token API ghi cứng (C7) và 15 mã kho rỗng trong `dim_warehouse` UAT (C10).
- Mục "Sửa constitution" yêu cầu luật mới ghi cách máy kiểm tra, hoặc ghi rõ là việc cần phán đoán.

## Liên quan
- [[vaccine-tang-1-codebase]] — draft đưa các luật này vào code (tầng 1)
- [[vaccine-tang-2-lint-ci]] — draft lint/CI kiểm các luật này (tầng 2)
- [[vaccine-tang-3-verification]] — draft check K01–K09 kiểm các luật này trên dữ liệu thật (tầng 3)
- [[sdd-wms-audit-spec]] — spec đầu tiên áp constitution này (constitution check, không ngoại lệ)
- [[sdd-wms-audit-plan]] — constitution check sau thiết kế; quyết định R6 thuộc "Chưa quy định" #8
- [[sdd-wms-audit-implementation]] — verification trên UAT phát hiện vi phạm C10 trong dữ liệu có sẵn
- [[spec-driven-development]] — định nghĩa constitution trong SDD
- [[trusted-agent-environment]] — constitution dạng chữ thuộc tầng prose của tháp niềm tin

## Nguồn
- [[vaccine-dataplatform-constitution]] (silver) — `poc/.specify/memory/constitution.md`
- [[vaccine-dataplatform-constitution-evidence]] (silver) — `poc/docs/constitution-evidence.md`
