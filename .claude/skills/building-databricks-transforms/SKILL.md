---
name: building-databricks-transforms
description: Phát triển hoặc sửa notebook transform Databricks trong repo poc (C:\Users\DatLM11\Documents\poc), thường ở transform/gold/<domain> hoặc transform/silver, transform/platinum — viết notebook theo convention load_table + config_table + shared_udf, đăng ký dòng config YAML, gắn task job, thêm unit test. Dùng khi người dùng nói DE, dev bảng, thêm bảng mới, sửa transform, viết notebook transform, implement DRD thành bảng, hoặc nhắc tới repo poc.
---

# Building Databricks transforms (repo poc)

Repo: `C:\Users\DatLM11\Documents\poc` — Databricks notebooks (`.py`, `# Databricks notebook source`),
dev chủ yếu trong `transform/`.

```
transform/
  silver/     full_load.py, incremental_load.py, silver_processing.py, ...
  gold/<domain>/    base, sale, customer, vaccine, wms_audit, ...
  platinum/<domain>/ core, dataset, wms_audit, ...
  gold/load_table.py        # orchestrator cho layer gold
  platinum/load_table.py    # orchestrator cho layer platinum
```

## Checklist

```
Dev Progress:
- [ ] 1. Chốt input (bảng, layer, domain, type, load_type, PK, nguồn, rule, cửa sổ)
- [ ] 2. Đọc chuẩn trong repo (notebook cùng domain, config yaml, common/, shared_udf)
- [ ] 3. Viết/sửa notebook transform/<layer>/<domain>/<table>.py
- [ ] 4. Đăng ký dòng config YAML (+ insert script tương ứng)
- [ ] 5. Gắn task job trong resources/jobs/<JOB>.yml (hỏi user job nào)
- [ ] 6. Unit test trong unit_test/<layer>/ nếu logic nhiều bước
- [ ] 7. Verify tĩnh và báo cáo (đã kiểm gì, chưa kiểm gì)
```

Skeleton notebook, schema catalog, template config và job: [poc-conventions.md](poc-conventions.md).

## 1. Chốt input

| Cần | Ví dụ |
| --- | --- |
| table_name | `fact_wms_audit_log`, `dim_wms_audit_action` (không kèm schema) |
| layer + domain | `gold` + `wms_audit` |
| type / dim_type | `fact` / `dim` + `SCD0/1/2` (nếu là dim) |
| load_type | `full_load` hoặc `incremental_load` |
| primary_key | danh sách cột, ghi trong config là chuỗi `a,b,c` |
| nguồn | bảng `lc_dw.*`, `vac_dw.*`, seed, ... |
| rule | DRD/spec, hoặc ticket Jira |
| cửa sổ | `fromDate`/`toDate` lấy từ widget; hoặc D-1 |

Không rõ PK, load_type hay nguồn thì **hỏi user** — PK sai làm `upsert` ghi trùng.

## 2. Đọc chuẩn trong repo

Đọc theo thứ tự, đừng viết từ trí nhớ:

1. Notebook cùng domain gần nhất (ví dụ `transform/gold/wms_audit/fact_wms_audit_log.py`).
2. Dòng config của bảng (nếu đã có) trong `config/gold_config_table_data.yaml` hoặc
   `platinum_config_table_data.yaml`.
3. Hàm dùng chung đang có: `common/` (`upsert.py`, `full_refresh.py`, `scd_type_2.py`,
   `hash_utils.py`, `WriteDelta.py`, …) và `shared_udf` (workspace file, **không có trong repo**:
   `setup_catalog`, `upsert`, `add_checksums`, `get_current_timestamp`, `insert_into_logging_table`,
   `TABLE_TYPE`, `DIM_TYPE`, `LOAD_TYPE`).
4. DRD/spec nếu task bắt đầu từ tài liệu (`docs/`, vault `kb_retrieve`).

## 3. Viết/sửa notebook

Đường dẫn: `transform/<layer>/<domain>/<table>.py`.

- Mở đầu bằng block `# MAGIC %md` theo mẫu trong [poc-conventions.md](poc-conventions.md):
  tên bảng + ticket, Grain/Key/Partition, Nguồn, Cửa sổ, Cột, Ghi, Lưu ý, Spec.
- Widget: `tableName` (default = tên bảng), `primaryKey` (comma-separated); `fromDate`/`toDate`
  do `load_table` truyền.
- `catalog_name = setup_catalog()`; path theo layer: gold `f"{catalog_name}.vac_dw.{table_name}"`,
  platinum `f"{catalog_name}.vac_serving.{table_name}"`.
- Ghi: `add_checksums(df, primary_key)` rồi `upsert(df, path, primary_key)`; full load dùng
  `full_refresh`; dim SCD2 dùng `scd_type_2`.
- Giữ tên cột đầu ra khớp DRD/spec và khớp config.

## Hard rules

- **Sửa đúng phạm vi**: 1 notebook + dòng config + task job + unit test của bảng đó. Không
  refactor, không format lại notebook khác.
- **Không đặt DDL trong notebook**: bảng phải có sẵn, DDL do người quản lý schema tạo (ghi chú
  C13 trong notebook `wms_audit` nói DDL không nằm trong notebook hay `schema_manager/`). Notebook
  cũng không chứa cell kiểm luật test (C12) — test nằm ở repo test.
- **Không commit**, không push; chỉ `git add` nếu user yêu cầu.
- **Không chạy job/ghi bảng prod** khi chưa được phép; nếu chạy UAT thì nói rõ môi trường.
- Không hardcode catalog: luôn qua `setup_catalog()`.

## 4. Đăng ký config

Thêm dòng vào YAML của layer:

```yaml
- table_name: <table>
  primary_key: <pk1>,<pk2>
  load_type: incremental_load   # hoặc full_load
  type: fact                    # fact | dim | agg | view
  dim_type: SCD1                # chỉ với dim; bỏ với fact
  domain: <domain>
  note:
```

`load_table.py` đọc bảng config runtime `{catalog}.vac_dw.config_table` (gold) hoặc
`{catalog}.vac_serving.config_table` (platinum), nên sau khi sửa YAML phải chạy script nạp tương ứng:
`config/insert_gold_config_table.py` / `config/insert_platinum_config_table.py`
(các layer khác có script riêng trong `config/`).

## 5. Gắn job

Thêm task vào `resources/jobs/<JOB>.yml`, theo mẫu task có sẵn: `notebook_path` trỏ
`.../transform/<layer>/load_table`, `base_parameters` gồm `jobName`, `jobGroup`, `jobRunID`,
`parentJobRunID`, `tableName`, `fromDate`, `toDate`.

Hỏi user task thuộc job nào trước khi sửa file job.

## 6. Unit test

Nếu logic nhiều bước (SCD, dedupe, checksum), thêm `unit_test/<layer>/unit_test_<table>.py` theo mẫu
`unit_test/gold/unit_test_scd_type2.py`: DataFrame mẫu → ghi bảng test → chạy logic → so kết quả
mong đợi. Không đụng bảng thật.

## 7. Verify và báo cáo

Kiểm tĩnh được ngay trong session:

- Danh sách cột đầu ra khớp DRD/spec và `logic_columns` mà repo test sẽ so.
- PK trong notebook = PK trong config YAML = PK trong spec.
- Mọi join có điều kiện, filter cửa sổ đúng `fromDate`/`toDate`, không quên `add_checksums`.
- Không còn TODO/placeholder, không DDL, không hardcode catalog.

Báo cáo rõ: file đã sửa, đã kiểm gì, **chưa chạy gì** (nếu không có cluster), và bước tiếp theo
(chạy UAT, rồi bàn giao cho skill `writing-data-test-cases` để test so sánh).
