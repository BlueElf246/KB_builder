---
topic: databricks-docs
sources: [dbxdoc-filter-dataframe#s0-s4]
updated: 2026-11-30
---

# filter (DataFrame)

Trang tài liệu chính thức Databricks (AWS): DataFrame.filter method in PySpark: Filters rows using the given condition. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Thao tác cột/dòng: thêm, xoá, tách, đổi tên, filter, explode" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-filter-dataframe#s0]

Filters rows using the given condition.

## Syntax   ^[dbxdoc-filter-dataframe#s1]

```
filter(condition: Union[Column, str])
```

## Parameters   ^[dbxdoc-filter-dataframe#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `condition` | Column or str | A Column of BooleanType or a string of SQL expressions. |

## Returns   ^[dbxdoc-filter-dataframe#s3]

`DataFrame`: A new DataFrame with rows that satisfy the condition.

## Examples   ^[dbxdoc-filter-dataframe#s4]

```python
df = spark.createDataFrame([
    (2, "Alice", "Math"), (5, "Bob", "Physics"), (7, "Charlie", "Chemistry")],
    schema=["age", "name", "subject"])

df.filter(df.age > 3).show()
# +---+-------+---------+
# |age|   name|  subject|
# +---+-------+---------+
# |  5|    Bob|  Physics|
# |  7|Charlie|Chemistry|
# +---+-------+---------+

df.where(df.age == 2).show()
# +---+-----+-------+
# |age| name|subject|
# +---+-----+-------+
# |  2|Alice|   Math|
# +---+-----+-------+

df.filter("age > 3").show()
# +---+-------+---------+
# |age|   name|  subject|
# +---+-------+---------+
# |  5|    Bob|  Physics|
# |  7|Charlie|Chemistry|
# +---+-------+---------+

df.filter((df.age > 3) & (df.subject == "Physics")).show()
# +---+----+-------+
# |age|name|subject|
# +---+----+-------+
# |  5| Bob|Physics|
# +---+----+-------+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-filter-dataframe]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/filter
