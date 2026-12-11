---
topic: databricks-docs
sources: [dbxdoc-cast#s0-s4]
updated: 2026-11-30
---

# cast

Trang tài liệu chính thức Databricks (AWS): Column.cast method in PySpark: Convert the column to a different data type. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 5 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-cast#s0]

Convert the column to a different data type.

## Syntax   ^[dbxdoc-cast#s1]

```python
cast(dataType)
```

## Parameters   ^[dbxdoc-cast#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `dataType` | DataType or str | Target data type |

## Returns   ^[dbxdoc-cast#s3]

Column

## Examples   ^[dbxdoc-cast#s4]

Cast with a string type name:

```python
from pyspark.sql.types import StringType
df = spark.createDataFrame(
     [(2, "Alice"), (5, "Bob")], ["age", "name"])
df.select(df.age.cast("string").alias('ages')).collect()
```
```output
# [Row(ages='2'), Row(ages='5')]
```

Cast with a DataType instance:

```python
from pyspark.sql.types import StringType
df = spark.createDataFrame(
     [(2, "Alice"), (5, "Bob")], ["age", "name"])
df.select(df.age.cast(StringType()).alias('ages')).collect()
```
```output
# [Row(ages='2'), Row(ages='5')]
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-cast]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/column/cast
