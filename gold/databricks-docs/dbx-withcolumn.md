---
topic: databricks-docs
sources: [dbxdoc-withcolumn#s0-s5]
updated: 2026-11-30
---

# withColumn

Trang tài liệu chính thức Databricks (AWS): DataFrame.withColumn method in PySpark: Returns a new DataFrame by adding a column or replacing the existing column that has the same name. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Thao tác cột/dòng: thêm, xoá, tách, đổi tên, filter, explode" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-withcolumn#s0]

Returns a new DataFrame by adding a column or replacing the existing column that has the same name.

## Syntax   ^[dbxdoc-withcolumn#s1]

```
withColumn(colName: str, col: Column)
```

## Parameters   ^[dbxdoc-withcolumn#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `colName` | str | string, name of the new column. |
| `col` | Column | a Column expression for the new column. |

## Returns   ^[dbxdoc-withcolumn#s3]

`DataFrame`: DataFrame with new or replaced column.

## Notes   ^[dbxdoc-withcolumn#s4]

This method introduces a projection internally. Therefore, calling it multiple times, for instance, via loops in order to add multiple columns can generate big plans which can cause performance issues and even `StackOverflowException`. To avoid this, use `select` with multiple columns at once.

## Examples   ^[dbxdoc-withcolumn#s5]

```python
df = spark.createDataFrame([(2, "Alice"), (5, "Bob")], schema=["age", "name"])
df.withColumn('age2', df.age + 2).show()
# +---+-----+----+
# |age| name|age2|
# +---+-----+----+
# |  2|Alice|   4|
# |  5|  Bob|   7|
# +---+-----+----+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-withcolumn]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/withColumn
