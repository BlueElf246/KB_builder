---
topic: databricks-docs
sources: [dbxdoc-approx-count-distinct#s0-s4]
updated: 2026-11-30
---

# approx_count_distinct

Trang tài liệu chính thức Databricks (AWS): approx\\_count\\_distinct function in PySpark: Returns a new Column, which estimates the approximate distinct count of elements in a specified column or a group of columns. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 9 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-approx-count-distinct#s0]

Returns a new Column, which estimates the approximate distinct count of elements in a specified column or a group of columns.

## Syntax   ^[dbxdoc-approx-count-distinct#s1]

```python
from pyspark.sql import functions as sf

sf.approx_count_distinct(col, rsd=None)
```

## Parameters   ^[dbxdoc-approx-count-distinct#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `col` | `pyspark.sql.Column` or column name | The label of the column to count distinct values in. |
| `rsd` | float, optional | The maximum allowed relative standard deviation (default = 0.05). If rsd < 0.01, it would be more efficient to use count\_distinct. |

## Returns   ^[dbxdoc-approx-count-distinct#s3]

`pyspark.sql.Column`: A new Column object representing the approximate unique count.

## Examples   ^[dbxdoc-approx-count-distinct#s4]

**Example 1**: Counting distinct values in a single column DataFrame representing integers

```python
from pyspark.sql import functions as sf
df = spark.createDataFrame([1,2,2,3], "int")
df.agg(sf.approx_count_distinct("value")).show()
```
```output
+----------------------------+
|approx_count_distinct(value)|
+----------------------------+
|                           3|
+----------------------------+
```

**Example 2**: Counting distinct values in a single column DataFrame representing strings

```python
from pyspark.sql import functions as sf
df = spark.createDataFrame([("apple",), ("orange",), ("apple",), ("banana",)], ['fruit'])
df.agg(sf.approx_count_distinct("fruit")).show()
```
```output
+----------------------------+
|approx_count_distinct(fruit)|
+----------------------------+
|                           3|
+----------------------------+
```

**Example 3**: Counting distinct values in a DataFrame with multiple columns

```python
from pyspark.sql import functions as sf
df = spark.createDataFrame(
    [("Alice", 1), ("Alice", 2), ("Bob", 3), ("Bob", 3)], ["name", "value"])
df = df.withColumn("combined", sf.struct("name", "value"))
df.agg(sf.approx_count_distinct(df.combined)).show()
```
```output
+-------------------------------+
|approx_count_distinct(combined)|
+-------------------------------+
|                              3|
+-------------------------------+
```

**Example 4**: Counting distinct values with a specified relative standard deviation

```python
from pyspark.sql import functions as sf
spark.range(100000).agg(
    sf.approx_count_distinct("id").alias('with_default_rsd'),
    sf.approx_count_distinct("id", 0.1).alias('with_rsd_0.1')
).show()
```
```output
+----------------+------------+
|with_default_rsd|with_rsd_0.1|
+----------------+------------+
|           95546|      102065|
+----------------+------------+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-approx-count-distinct]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/functions/approx_count_distinct
