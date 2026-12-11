---
topic: databricks-docs
sources: [dbxdoc-unionbyname#s0-s5]
updated: 2026-11-30
---

# unionByName

Trang tài liệu chính thức Databricks (AWS): DataFrame.unionByName method in PySpark: Returns a new DataFrame containing union of rows in this and another DataFrame. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-unionbyname#s0]

Returns a new DataFrame containing union of rows in this and another DataFrame.

## Syntax   ^[dbxdoc-unionbyname#s1]

```
unionByName(other: "DataFrame", allowMissingColumns: bool = False)
```

## Parameters   ^[dbxdoc-unionbyname#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `other` | DataFrame | Another DataFrame that needs to be combined. |
| `allowMissingColumns` | bool, optional, default False | Specify whether to allow missing columns. |

## Returns   ^[dbxdoc-unionbyname#s3]

`DataFrame`: A new DataFrame containing the combined rows with corresponding columns of the two given DataFrames.

## Notes   ^[dbxdoc-unionbyname#s4]

This method performs a union operation on both input DataFrames, resolving columns by name (rather than position). When `allowMissingColumns` is True, missing columns will be filled with null.

## Examples   ^[dbxdoc-unionbyname#s5]

```python
df1 = spark.createDataFrame([[1, 2, 3]], ["col0", "col1", "col2"])
df2 = spark.createDataFrame([[4, 5, 6]], ["col1", "col2", "col0"])
df1.unionByName(df2).show()
# +----+----+----+
# |col0|col1|col2|
# +----+----+----+
# |   1|   2|   3|
# |   6|   4|   5|
# +----+----+----+

df1 = spark.createDataFrame([[1, 2, 3]], ["col0", "col1", "col2"])
df2 = spark.createDataFrame([[4, 5, 6]], ["col1", "col2", "col3"])
df1.unionByName(df2, allowMissingColumns=True).show()
# +----+----+----+----+
# |col0|col1|col2|col3|
# +----+----+----+----+
# |   1|   2|   3|NULL|
# |NULL|   4|   5|   6|
# +----+----+----+----+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-unionbyname]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/unionByName
