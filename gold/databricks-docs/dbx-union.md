---
topic: databricks-docs
sources: [dbxdoc-union#s0-s5]
updated: 2026-11-30
---

# union

Trang tài liệu chính thức Databricks (AWS): DataFrame.union method in PySpark: Return a new DataFrame containing the union of rows in this and another DataFrame. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-union#s0]

Return a new DataFrame containing the union of rows in this and another DataFrame.

## Syntax   ^[dbxdoc-union#s1]

```
union(other: "DataFrame")
```

## Parameters   ^[dbxdoc-union#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `other` | DataFrame | Another DataFrame that needs to be unioned. |

## Returns   ^[dbxdoc-union#s3]

`DataFrame`: A new DataFrame containing the combined rows with corresponding columns.

## Notes   ^[dbxdoc-union#s4]

This method performs a SQL-style set union of the rows from both `DataFrame` objects, with no automatic deduplication of elements.

Use the `distinct()` method to perform deduplication of rows.

The method resolves columns by position (not by name), following the standard behavior in SQL.

## Examples   ^[dbxdoc-union#s5]

```python
df1 = spark.createDataFrame([(1, 'A'), (2, 'B')], ['id', 'value'])
df2 = spark.createDataFrame([(3, 'C'), (4, 'D')], ['id', 'value'])
df3 = df1.union(df2)
df3.show()
# +---+-----+
# | id|value|
# +---+-----+
# |  1|    A|
# |  2|    B|
# |  3|    C|
# |  4|    D|
# +---+-----+

df1 = spark.createDataFrame([(1, 'A'), (2, 'B'), (3, 'C')], ['id', 'value'])
df2 = spark.createDataFrame([(3, 'C'), (4, 'D')], ['id', 'value'])
df3 = df1.union(df2).distinct().sort("id")
df3.show()
# +---+-----+
# | id|value|
# +---+-----+
# |  1|    A|
# |  2|    B|
# |  3|    C|
# |  4|    D|
# +---+-----+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-union]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/union
