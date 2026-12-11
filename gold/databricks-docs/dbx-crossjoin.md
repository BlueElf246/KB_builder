---
topic: databricks-docs
sources: [dbxdoc-crossjoin#s0-s4]
updated: 2026-11-30
---

# crossJoin

Trang tài liệu chính thức Databricks (AWS): DataFrame.crossJoin method in PySpark: Returns the cartesian product with another DataFrame. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-crossjoin#s0]

Returns the cartesian product with another DataFrame.

## Syntax   ^[dbxdoc-crossjoin#s1]

```
crossJoin(other: "DataFrame")
```

## Parameters   ^[dbxdoc-crossjoin#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `other` | DataFrame | Right side of the cartesian product. |

## Returns   ^[dbxdoc-crossjoin#s3]

`DataFrame`: Joined DataFrame.

## Examples   ^[dbxdoc-crossjoin#s4]

```python
from pyspark.sql import Row
df = spark.createDataFrame(
    [(14, "Tom"), (23, "Alice"), (16, "Bob")], ["age", "name"])
df2 = spark.createDataFrame(
    [Row(height=80, name="Tom"), Row(height=85, name="Bob")])
df.crossJoin(df2.select("height")).select("age", "name", "height"
    ).orderBy("age", "name", "height").show()
# +---+-----+------+
# |age| name|height|
# +---+-----+------+
# | 14|  Tom|    80|
# | 14|  Tom|    85|
# | 16|  Bob|    80|
# | 16|  Bob|    85|
# | 23|Alice|    80|
# | 23|Alice|    85|
# +---+-----+------+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-crossjoin]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/crossJoin
