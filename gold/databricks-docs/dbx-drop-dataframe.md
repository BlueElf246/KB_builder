---
topic: databricks-docs
sources: [dbxdoc-drop-dataframe#s0-s5]
updated: 2026-11-30
---

# drop (DataFrame)

Trang tài liệu chính thức Databricks (AWS): DataFrame.drop method in PySpark: Returns a new DataFrame without specified columns. This is a no-op if the schema doesn't contain the given column name(s). Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Thao tác cột/dòng: thêm, xoá, tách, đổi tên, filter, explode" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-drop-dataframe#s0]

Returns a new DataFrame without specified columns. This is a no-op if the schema doesn't contain the given column name(s).

## Syntax   ^[dbxdoc-drop-dataframe#s1]

```
drop(*cols: "ColumnOrName")
```

## Parameters   ^[dbxdoc-drop-dataframe#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `cols` | str or Column | A name of the column, or the Column to be dropped. |

## Returns   ^[dbxdoc-drop-dataframe#s3]

`DataFrame`: A new DataFrame without the specified columns.

## Notes   ^[dbxdoc-drop-dataframe#s4]

When an input is a column name, it is treated literally without further interpretation. Otherwise, it will try to match the equivalent expression. So dropping a column by its name `drop(colName)` has a different semantic with directly dropping the column `drop(col(colName))`.

## Examples   ^[dbxdoc-drop-dataframe#s5]

```python
df = spark.createDataFrame(
    [(14, "Tom"), (23, "Alice"), (16, "Bob")], ["age", "name"])
df.drop('age').show()
# +-----+
# | name|
# +-----+
# |  Tom|
# |Alice|
# |  Bob|
# +-----+

df.drop(df.age).show()
# +-----+
# | name|
# +-----+
# |  Tom|
# |Alice|
# |  Bob|
# +-----+

df2 = spark.createDataFrame([(80, "Tom"), (85, "Bob")], ["height", "name"])
df.join(df2, df.name == df2.name).drop('name').sort('age').show()
# +---+------+
# |age|height|
# +---+------+
# | 14|    80|
# | 16|    85|
# +---+------+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-drop-dataframe]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/drop
