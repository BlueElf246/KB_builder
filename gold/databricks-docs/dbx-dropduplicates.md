---
topic: databricks-docs
sources: [dbxdoc-dropduplicates#s0-s5]
updated: 2026-11-30
---

# dropDuplicates

Trang tài liệu chính thức Databricks (AWS): DataFrame.dropDuplicates method in PySpark: Return a new DataFrame with duplicate rows removed, optionally only considering certain columns. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-dropduplicates#s0]

Return a new DataFrame with duplicate rows removed, optionally only considering certain columns.

## Syntax   ^[dbxdoc-dropduplicates#s1]

```
dropDuplicates(subset: Optional[List[str]] = None)
```

## Parameters   ^[dbxdoc-dropduplicates#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `subset` | list of column names, optional | List of columns to use for duplicate comparison (default All columns). |

## Returns   ^[dbxdoc-dropduplicates#s3]

`DataFrame`: DataFrame without duplicates.

## Notes   ^[dbxdoc-dropduplicates#s4]

For a static batch DataFrame, it just drops duplicate rows. For a streaming DataFrame, it will keep all data across triggers as intermediate state to drop duplicates rows. You can use `withWatermark` to limit how late the duplicate data can be and the system will accordingly limit the state. In addition, data older than watermark will be dropped to avoid any possibility of duplicates.

## Examples   ^[dbxdoc-dropduplicates#s5]

```python
from pyspark.sql import Row
df = spark.createDataFrame([
    Row(name='Alice', age=5, height=80),
    Row(name='Alice', age=5, height=80),
    Row(name='Alice', age=10, height=80)
])

df.dropDuplicates().show()
# +-----+---+------+
# | name|age|height|
# +-----+---+------+
# |Alice|  5|    80|
# |Alice| 10|    80|
# +-----+---+------+

df.dropDuplicates(['name', 'height']).show()
# +-----+---+------+
# | name|age|height|
# +-----+---+------+
# |Alice|  5|    80|
# +-----+---+------+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-dropduplicates]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/dropDuplicates
