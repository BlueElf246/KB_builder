---
topic: databricks-docs
sources: [dbxdoc-broadcast#s0-s4]
updated: 2026-11-30
---

# broadcast

Trang tài liệu chính thức Databricks (AWS): broadcast function in PySpark: Marks a DataFrame as small enough for use in broadcast joins. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 3 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-broadcast#s0]

Marks a DataFrame as small enough for use in broadcast joins. Supports Spark Connect.

## Syntax   ^[dbxdoc-broadcast#s1]

```python
from pyspark.sql import functions as dbf

dbf.broadcast(df=<df>)
```

## Parameters   ^[dbxdoc-broadcast#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `df` | `pyspark.sql.DataFrame` | DataFrame to mark as ready for broadcast join. |

## Returns   ^[dbxdoc-broadcast#s3]

`pyspark.sql.DataFrame`: DataFrame marked as ready for broadcast join.

## Examples   ^[dbxdoc-broadcast#s4]

```python
from pyspark.sql import functions as dbf
df = spark.createDataFrame([1, 2, 3, 3, 4], "int")
df_small = spark.range(3)
df_b = dbf.broadcast(df_small)
df.join(df_b, df.value == df_small.id).show()
```
```output
+-----+---+
|value| id|
+-----+---+
|    1|  1|
|    2|  2|
+-----+---+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-broadcast]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/functions/broadcast
