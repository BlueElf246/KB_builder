# Test notebook format (theo mẫu GORIC-2279)

## Cấu trúc folder

```
notebooks/datlm11/<TICKET>/
  <layer>/                       # gold_layer | serving_layer | silver_layer
    <schema>.<table>/
      PARAM.py
      params_config.json
      IMPORT_+_FUNCTIONS.py
      transform.py
      test_results.md            # sau khi chạy
```

Mỗi bảng một folder. Nhiều bảng của cùng ticket nằm cạnh nhau, đúng layer của chúng.

## params_config.json

```json
{
  "primary_keys": ["effective_month", "warehouse_id", "supplier_code", "sku_code"],
  "logic_columns": [
    "effective_month", "warehouse_id", "warehouse_name", "supplier_code",
    "supplier_name", "sku_code", "sku_name", "industry_code",
    "leadtime_sku", "po_count_sku", "leadtime_category", "po_count_category",
    "leadtime_vendor", "po_count_vendor"
  ],
  "match_cols": ["effective_month", "warehouse_id", "supplier_code", "sku_code"],
  "table_full_name": "frt_uat_dataplatform_catalog.lc_dw.fact_supplier_leadtime_level",
  "from_date": "",
  "to_date": "",
  "run_date": ""
}
```

`logic_columns` = cột nghiệp vụ (thường chứa luôn PK). `match_cols` = cột dùng cho cell debug,
mặc định trùng PK. Không đưa `etl_date`, `etl_by`, checksum vào `logic_columns`.

## PARAM.py

```python
# Databricks notebook source
# PARAM for <schema>.<table> — <Layer>

import json
import re
from functools import reduce

from pyspark.sql import functions as F

# Đường dẫn WORKSPACE — phải khớp nơi upload notebook
config_path = "/Workspace/Users/datlm11@fpt.com/data-testing-datlm11/notebooks/datlm11/<TICKET>/<layer>/<schema.table>/params_config.json"

_DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def reload_params():
    global logic_columns, primary_keys, match_cols, from_date, to_date, run_date
    global table_full_name, match_condition

    with open(config_path, "r") as f:
        params = json.load(f)

    logic_columns = params.get("logic_columns", [])
    primary_keys = params.get("primary_keys", [])
    match_cols = params.get("match_cols", [])
    from_date = params.get("from_date", "")
    to_date = params.get("to_date", "")
    run_date = params.get("run_date", "")
    table_full_name = params.get("table_full_name", "")

    for c in match_cols:
        globals()[c] = params.get(c, "")

    conditions = []
    for c in match_cols:
        val = globals().get(c, "")
        if val == "":
            continue
        if _DATE_PATTERN.match(str(val)):
            conditions.append(F.to_date(F.col(c)).eqNullSafe(F.to_date(F.lit(val))))
        else:
            conditions.append(F.col(c).eqNullSafe(F.lit(val)))

    match_condition = reduce(lambda a, b: a & b, conditions) if conditions else F.lit(True)


def save_params():
    with open(config_path, "r") as f:
        params = json.load(f)
    params["from_date"] = from_date
    params["to_date"] = to_date
    for c in match_cols:
        params[c] = globals().get(c, "")
    with open(config_path, "w") as f:
        json.dump(params, f, indent=2)


reload_params()
```

## IMPORT_+_FUNCTIONS.py

```python
# Databricks notebook source
# IMPORT + FUNCTIONS for <schema>.<table> — <Layer>

from pyspark.sql import functions as F
from pyspark.sql.window import Window
from pyspark.sql.types import *
from datetime import datetime, timedelta

# Chỉ thêm helper thật sự dùng; không chép hàm có sẵn trong logic gốc.
```

## transform.py

```python
# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %run "./PARAM"

# COMMAND ----------

# MAGIC %run "./IMPORT_+_FUNCTIONS"

# COMMAND ----------

# =============================================================================
# LOAD SOURCE TABLES
# Ticket: <TICKET> / DRD <DRD-ID> (<version>)
# Target: <schema>.<table>  [<Layer>]  (DRD mục ...)
# Grain: ...
# =============================================================================
catalog = "frt_uat_dataplatform_catalog"

# Nguồn — copy đúng danh sách bảng nguồn của logic gốc
spark.sql(f"""
CREATE OR REPLACE TEMPORARY VIEW df_<src> AS
SELECT * FROM {catalog}.<schema>.<source_table>
""")

# Đích — CHỈ ĐỌC, lọc cùng cửa sổ với logic
df_dest = spark.sql(f"""
SELECT * FROM {catalog}.<schema>.<table>
WHERE <cửa sổ giống transform>
""")

# COMMAND ----------

df_dest.createOrReplaceTempView("df_dest")
spark.sql("SELECT count(*) AS row_count FROM df_dest").display()

# COMMAND ----------

# =============================================================================
# ASSUMPTIONS — điểm DRD/nguồn không ghi rõ, đã chọn hướng nào và vì sao
#   C1. ...
#   C2. ...
# =============================================================================

# COMMAND ----------

# =============================================================================
# TRANSFORM STEP 1..n — dựng lại logic gốc, giữ nguyên tên cột đầu ra
# =============================================================================
spark.sql("""CREATE OR REPLACE TEMPORARY VIEW step_1 AS SELECT ... FROM df_<src>""")

# COMMAND ----------

# =============================================================================
# RULE CHECK — đối chiếu với số liệu DRD/ticket nếu có (vd 0 dòng NULL ở cột bắt buộc)
# =============================================================================
for side in ["df_end", "df_dest"]:
    print(side)
    spark.sql(f"""
    SELECT COUNT(*) AS keys, SUM(CASE WHEN <col> IS NULL THEN 1 ELSE 0 END) AS null_<col>
    FROM {side}
    """).display()
```

### Các cell test (giữ đúng thứ tự)

```python
# COMMAND ----------
# TEST 1 — ROW COUNT
reload_params()
print(f"df_end count:  {df_end.count()}")
print(f"df_dest count: {df_dest.count()}")

# COMMAND ----------
# TEST 2 — ACCURACY (primary keys)
reload_params()
missing = df_end.select(primary_keys).subtract(df_dest.select(primary_keys))
extra = df_dest.select(primary_keys).subtract(df_end.select(primary_keys))
print(f"missing accuracy keys: {missing.count()}")
print(f"extra accuracy keys:   {extra.count()}")
missing.display()
extra.display()

# COMMAND ----------
# TEST 3 — LOGIC (toàn bộ logic_columns)
reload_params()
missing_logic = df_end.select(logic_columns).subtract(df_dest.select(logic_columns))
extra_logic = df_dest.select(logic_columns).subtract(df_end.select(logic_columns))
print(f"missing logic rows: {missing_logic.count()}")
print(f"extra logic rows:   {extra_logic.count()}")
missing_logic.display()
extra_logic.display()

# COMMAND ----------
# TEST 4 — LOGIC trên các dòng cùng PK (loại nhiễu do missing/extra)
reload_params()
df_end_same = df_end.join(df_dest.select(primary_keys), primary_keys, "inner")
df_dest_same = df_dest.join(df_end.select(primary_keys), primary_keys, "inner")
missing_same = df_end_same.select(logic_columns).subtract(df_dest_same.select(logic_columns))
extra_same = df_dest_same.select(logic_columns).subtract(df_end_same.select(logic_columns))
print(f"missing rows (same PK): {missing_same.count()}")
print(f"extra rows   (same PK): {extra_same.count()}")
missing_same.display()
extra_same.display()

# COMMAND ----------
# TEST 5 — DUPLICATE / COUNT THEO PK
reload_params()
end_counts = df_end.groupBy(primary_keys).count().withColumnRenamed("count", "end_count")
dest_counts = df_dest.groupBy(primary_keys).count().withColumnRenamed("count", "dest_count")
count_diff = end_counts.join(dest_counts, primary_keys, "outer").filter(
    ~F.col("end_count").eqNullSafe(F.col("dest_count"))
)
print(f"PK lệch số dòng: {count_diff.count()}")
count_diff.orderBy(F.col("end_count").desc()).display()

dup_end = df_end.groupBy(primary_keys).count().filter("count >= 2")
dup_dest = df_dest.groupBy(primary_keys).count().filter("count >= 2")
print(f"duplicate PK df_end:  {dup_end.count()}")
print(f"duplicate PK df_dest: {dup_dest.count()}")

# COMMAND ----------
# TEST 6 — COLUMN-LEVEL DIFF
reload_params()
from pyspark.sql.types import NumericType

IGNORE_SMALL_DIFF = True
compare_cols = [c for c in logic_columns if c not in primary_keys]

df_end_r = df_end.select(*[F.col(pk) for pk in primary_keys],
                          *[F.col(c).alias(f"{c}_end") for c in compare_cols])
df_dest_r = df_dest.select(*[F.col(pk) for pk in primary_keys],
                            *[F.col(c).alias(f"{c}_dest") for c in compare_cols])
joined = df_end_r.join(df_dest_r, primary_keys, "inner")

numeric_cols = {f.name for f in df_end.schema if isinstance(f.dataType, NumericType)}
print(f"joined rows: {joined.count()} (df_end {df_end.count()} / df_dest {df_dest.count()})")

failed, passed = [], []
for col in compare_cols:
    e, d = F.col(f"{col}_end"), F.col(f"{col}_dest")
    if col in numeric_cols and IGNORE_SMALL_DIFF:
        cond = (e.cast("double").isNull() != d.cast("double").isNull()) | (
            ~e.cast("double").eqNullSafe(d.cast("double"))
            & (F.abs(e.cast("double") - d.cast("double")) >= 1)
        )
    else:
        cond = ~e.eqNullSafe(d)
    cnt = joined.filter(cond).count()
    (failed if cnt else passed).append(col)
    print(f"{'FAIL' if cnt else 'PASS'} | {col}" + (f": {cnt} mismatches" if cnt else ""))

print(f"PASSED {len(passed)}/{len(compare_cols)} | FAILED {len(failed)}/{len(compare_cols)}")

# COMMAND ----------
# DEBUG — xem 1 khóa cụ thể (điền filter_cols khi cần)
reload_params()
filter_cols = [
    # ("warehouse_id", "80002"),
]
conditions = [F.col(c).eqNullSafe(F.lit(v)) for c, v in filter_cols if v != ""]
final_condition = F.lit(True)
for cond in conditions:
    final_condition &= cond

print("df_end:")
df_end.select(logic_columns).filter(final_condition).display()
print("df_dest:")
df_dest.select(logic_columns).filter(final_condition).display()
```

## test_results.md

```markdown
# Test Results — `<schema>.<table>`

**Ticket:** <TICKET>
**Layer:** gold_layer
**Table:** `frt_uat_dataplatform_catalog.<schema>.<table>`
**Run date:** <yyyy-mm-dd>
**Primary keys:** `col1`, `col2`, ...
**Row count:** <n> (df_end) / <n> (df_dest)

## Tóm tắt

| Check | Kết quả | Chi tiết |
| --- | --- | --- |
| Row count | PASS/FAIL | |
| Accuracy (PK missing) | | |
| Accuracy (PK extra) | | |
| Duplicate PK | | |
| Logic (toàn bộ cột) | | |
| Logic trên dòng cùng PK | | |

## Column diff

| # | Column | Result | Mismatches |
| --- | --- | --- | --- |
| 1 | ... | PASS | 0 |

## Ghi chú

- Cột NULL hai bên: ...
- Khác biệt do giả định: ...
```

## Ghi chú khi copy mẫu GORIC-2279

- Trên UAT, mẫu đọc `lc_dw_shared.dim_shop` (DRD ghi `lc_dw.dim_shop`). Kiểm schema thật trên UAT
  rồi giữ đúng nguồn của mẫu, đừng "sửa" theo DRD mà chưa thử.
- `config_path` trong `PARAM.py` là đường dẫn workspace tuyệt đối; đổi theo ticket/layer/bảng.
- Trong mẫu chỉ bảng delivery có `test_results.md`; các bảng còn chạy xong thì tự tạo.
- Bảng theo tháng lọc `effective_month = TRUNC(CURRENT_DATE,'MM')` ở **cả** nguồn và đích — sai chỗ
  này là count lệch ngay.
