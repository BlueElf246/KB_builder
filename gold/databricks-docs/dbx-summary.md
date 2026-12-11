---
topic: databricks-docs
sources: [dbxdoc-summary#s0-s5]
updated: 2026-11-30
---

# summary

Trang tài liệu chính thức Databricks (AWS): DataFrame.summary method in PySpark: Computes specified statistics for numeric and string columns. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-summary#s0]

Computes specified statistics for numeric and string columns. Available statistics are: count, mean, stddev, min, max, arbitrary approximate percentiles specified as a percentage (e.g., 75%).

## Syntax   ^[dbxdoc-summary#s1]

```
summary(*statistics: str)
```

## Parameters   ^[dbxdoc-summary#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `statistics` | str, optional | Column names to calculate statistics by (default All columns). |

## Returns   ^[dbxdoc-summary#s3]

`DataFrame`: A new DataFrame that provides statistics for the given DataFrame.

## Notes   ^[dbxdoc-summary#s4]

This function is meant for exploratory data analysis, as we make no guarantee about the backward compatibility of the schema of the resulting DataFrame.

## Examples   ^[dbxdoc-summary#s5]

```python
df = spark.createDataFrame(
    [("Bob", 13, 40.3, 150.5), ("Alice", 12, 37.8, 142.3), ("Tom", 11, 44.1, 142.2)],
    ["name", "age", "weight", "height"],
)
df.select("age", "weight", "height").summary().show()
# +-------+----+------------------+-----------------+
# |summary| age|            weight|           height|
# +-------+----+------------------+-----------------+
# |  count|   3|                 3|                3|
# |   mean|12.0| 40.73333333333333|            145.0|
# | stddev| 1.0|3.1722757341273704|4.763402145525822|
# |    min|  11|              37.8|            142.2|
# |    25%|  11|              37.8|            142.2|
# |    50%|  12|              40.3|            142.3|
# |    75%|  13|              44.1|            150.5|
# |    max|  13|              44.1|            150.5|
# +-------+----+------------------+-----------------+

df.select("age", "weight", "height").summary("count", "min", "25%", "75%", "max").show()
# +-------+---+------+------+
# |summary|age|weight|height|
# +-------+---+------+------+
# |  count|  3|     3|     3|
# |    min| 11|  37.8| 142.2|
# |    25%| 11|  37.8| 142.2|
# |    75%| 13|  44.1| 150.5|
# |    max| 13|  44.1| 150.5|
# +-------+---+------+------+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-summary]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/summary
