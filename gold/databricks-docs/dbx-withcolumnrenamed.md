---
topic: databricks-docs
sources: [dbxdoc-withcolumnrenamed#s0-s4]
updated: 2026-11-30
---

# withColumnRenamed

Trang tài liệu chính thức Databricks (AWS): DataFrame.withColumnRenamed method in PySpark: Returns a new DataFrame by renaming an existing column. This is a no-op if the schema doesn't contain the given column name. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Thao tác cột/dòng: thêm, xoá, tách, đổi tên, filter, explode" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-withcolumnrenamed#s0]

Returns a new DataFrame by renaming an existing column. This is a no-op if the schema doesn't contain the given column name.

## Syntax   ^[dbxdoc-withcolumnrenamed#s1]

```
withColumnRenamed(existing: str, new: str)
```

## Parameters   ^[dbxdoc-withcolumnrenamed#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `existing` | str | The name of the existing column to be renamed. |
| `new` | str | The new name to be assigned to the column. |

## Returns   ^[dbxdoc-withcolumnrenamed#s3]

`DataFrame`: A new DataFrame with renamed column.

## Examples   ^[dbxdoc-withcolumnrenamed#s4]

```python
df = spark.createDataFrame([(2, "Alice"), (5, "Bob")], schema=["age", "name"])

df.withColumnRenamed("age", "age2").show()
# +----+-----+
# |age2| name|
# +----+-----+
# |   2|Alice|
# |   5|  Bob|
# +----+-----+

df.withColumnRenamed("non_existing", "new_name").show()
# +---+-----+
# |age| name|
# +---+-----+
# |  2|Alice|
# |  5|  Bob|
# +---+-----+

df.withColumnRenamed("age", "age2").withColumnRenamed("name", "name2").show()
# +----+-----+
# |age2|name2|
# +----+-----+
# |   2|Alice|
# |   5|  Bob|
# +----+-----+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-withcolumnrenamed]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/withColumnRenamed
