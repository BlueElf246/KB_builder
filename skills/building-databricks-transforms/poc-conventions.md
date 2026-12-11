# Repo poc — convention cần theo

## Repo map

| Đường dẫn | Nội dung |
| --- | --- |
| `transform/silver/` | `full_load.py`, `incremental_load.py`, `silver_processing.py`, `process_bronze.py` |
| `transform/gold/<domain>/` | notebook fact/dim/view của layer gold (`base`, `sale`, `customer`, `vaccine`, `wms_audit`, …) |
| `transform/platinum/<domain>/` | notebook serving/agg của layer platinum |
| `transform/gold/load_table.py` | orchestrator: đọc `{catalog}.vac_dw.config_table` → `dbutils.notebook.run("./{domain}/{table}")` |
| `transform/platinum/load_table.py` | như trên nhưng `{catalog}.vac_serving.config_table` |
| `config/*_config_table_data.yaml` | danh sách bảng theo layer; `insert_*.py` nạp vào bảng config runtime |
| `common/` | hàm dùng chung: `upsert.py`, `full_refresh.py`, `scd_type_1.py`, `scd_type_2.py`, `hash_utils.py`, `WriteDelta.py`, `setup_env.py`, … |
| `schema_manager/` | `gold_sql.py`, `platinum_sql.py`, `silver_sql.py` — script SQL theo layer |
| `resources/jobs/*.yml` | Databricks job, mỗi task chạy `load_table` với `tableName` |
| `resources/pipelines/*.yml` | pipeline streaming |
| `unit_test/<layer>/` | unit test notebook (DataFrame mẫu → so kết quả) |
| `automation_tests/` | so UAT/prod, SCD2, report |
| `docs/` | DRD (ví dụ `DRD-GORIC-1240-sla-ecom-d1.md`) |
| `serving/`, `ingest/`, `migration/`, `notification/` | serving đẩy DB/ES/Kafka/Redis, ingest, migration, monitor |

`shared_udf` là file trên workspace, **không có trong repo**: `setup_catalog`, `upsert`,
`add_checksums`, `get_current_timestamp`, `is_test`, `insert_into_logging_table`,
`TABLE_TYPE`, `DIM_TYPE`, `LOAD_TYPE`.

## Catalog và schema theo layer

| Layer | Schema bảng đích | Bảng config runtime |
| --- | --- | --- |
| gold | `{catalog}.vac_dw.<table>` | `{catalog}.vac_dw.config_table` |
| platinum | `{catalog}.vac_serving.<table>` | `{catalog}.vac_serving.config_table` |

`catalog` luôn lấy từ `setup_catalog()` (không hardcode `frt_uat_...` / `frt_prod_...`).
`add_checksums` sinh `primary_checksum` / `record_checksum`; `upsert` merge theo `primary_checksum`
và chỉ update khi `record_checksum` khác.

## Skeleton notebook

```python
# Databricks notebook source
# MAGIC %md
# MAGIC # <table> (<TICKET>)
# MAGIC
# MAGIC <1-2 câu mô tả nghiệp vụ>
# MAGIC
# MAGIC - **Grain:** 1 dòng / <...>. **Khóa:** <...>. **Partition:** <...>
# MAGIC - **Nguồn:** <bảng nguồn + join>
# MAGIC - **Cửa sổ:** <fromDate/toDate | D-1 | tháng hiện tại>
# MAGIC - **Ghi:** `add_checksums` → `upsert` (hoặc `full_refresh`)
# MAGIC - **Lưu ý:** <giả định, điểm chờ BA, thứ tự chạy>
# MAGIC - **Spec:** <đường dẫn spec/DRD>

# COMMAND ----------
# MAGIC %md
# MAGIC # Import library and function

# COMMAND ----------
from pyspark.sql.functions import col, lit
from shared_udf import add_checksums, get_current_timestamp, setup_catalog, upsert

# COMMAND ----------
# MAGIC %md
# MAGIC # Set up environment and variable

# COMMAND ----------
# Widget mặc định để chạy tay; load_table ghi đè khi chạy qua job
dbutils.widgets.text("tableName", "<table>")
dbutils.widgets.text("primaryKey", "<pk1>,<pk2>")
dbutils.widgets.text("fromDate", "")
dbutils.widgets.text("toDate", "")

table_name = dbutils.widgets.get("tableName")
primary_key = [k.strip() for k in dbutils.widgets.get("primaryKey").split(",")]
window_from = dbutils.widgets.get("fromDate").strip()
window_to = dbutils.widgets.get("toDate").strip()

catalog_name = setup_catalog()
path = f"{catalog_name}.vac_dw.{table_name}"
insert_date = get_current_timestamp()
etl_by = dbutils.notebook.entry_point.getDbutils().notebook().getContext().userName().get()

# COMMAND ----------
# MAGIC %md
# MAGIC # Load source

# COMMAND ----------
df = spark.sql(f"""
SELECT ...
FROM {catalog_name}.lc_dw.<source_table>
WHERE <cửa sổ>
""")

# COMMAND ----------
# MAGIC %md
# MAGIC # Transform

# COMMAND ----------
df_final = (df
    .withColumn("etl_date", lit(insert_date))
    .withColumn("etl_by", lit(etl_by))
)

# COMMAND ----------
# MAGIC %md
# MAGIC # Write

# COMMAND ----------
df_final = add_checksums(df_final, primary_key)
upsert(df_final, path, primary_key)
# full load: full_refresh(df_final, path)
# dim SCD2: scd_type_2(source_df, path, primary_keys, surrogate_keys=[...])
```

## Config YAML

File theo layer: `gold_config_table_data.yaml` (→ `vac_dw.config_table`),
`platinum_config_table_data.yaml` (→ `vac_serving.config_table`), `config_table_data.yaml`
(→ `vac_stg.CONFIG_TABLE`), `stream_table_config.yaml` (→ `vac_dw.STREAM_CONFIG_TABLE`).

```yaml
- table_name: fact_example
  primary_key: col_a,col_b
  load_type: incremental_load   # full_load | incremental_load
  type: fact                    # fact | dim | agg | view
  dim_type: SCD1                # chỉ dim: SCD0 | SCD1 | SCD2
  domain: wms_audit
  note:
```

`primary_key` là chuỗi phân tách bằng dấu phẩy (không phải list YAML).
Sau khi sửa YAML, chạy `config/insert_gold_config_table.py` (hoặc `insert_platinum_config_table.py`)
để nạp lại bảng config — `load_table` chỉ đọc bảng config, không đọc YAML.

## Job YAML

`resources/jobs/<JOB>.yml`, task mẫu:

```yaml
- task_key: <table>
  notebook_task:
    notebook_path: /Workspace/Shared/bundle_share/.bundle/vaccine_dataplatform/files/transform/gold/load_table
    base_parameters:
      jobName: <JOB>
      jobGroup: Gold
      jobRunID: "{{job.run_id}}"
      parentJobRunID: "{{job.run_id}}"
      tableName: <table>
      fromDate: "{{job.parameters.fromDate}}"
      toDate: "{{job.parameters.toDate}}"
    source: WORKSPACE
  job_cluster_key: <cluster_key>
  max_retries: 1
  timeout_seconds: 43200
```

Dependency giữa các bảng dùng `depends_on` của task; bảng nguồn phải chạy trước.

## Quy ước đặt tên

`fact_*`, `dim_*`, `agg_*`, `view_*`, `stream_*`, `serv_*`; domain = thư mục cha; tên bảng trong
notebook, config và job phải giống nhau (không có schema trong `table_name`).

## Gotcha

- `dbutils.widgets.text(...)` chỉ **khai báo default**; phải `get()` lại mới có giá trị.
- `load_table` chạy `./{domain}/{table}` → thư mục domain trong config phải khớp thư mục thật.
- `upsert` merge theo `primary_checksum`: quên `add_checksums` là notebook lỗi ngay.
- Thêm cột mới vào bảng đã tồn tại: kiểm `schema_manager/` và quyền ghi bảng trước khi chạy.
- Notebook không chứa DDL và không chứa cell kiểm luật (C12/C13 theo ghi chú trong notebook
  `wms_audit`): bảng phải có sẵn, DDL do người quản lý schema tạo (ghi chú nói DDL **không** nằm
  trong notebook hay `schema_manager/`). Test để ở repo test.
- `fromDate`/`toDate` rỗng khi chạy tay: tự đặt cửa sổ mặc định trong cell SQL (ví dụ D-1) hoặc
  truyền tham số khi chạy.
