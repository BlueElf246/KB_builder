---
topic: databricks-docs
sources: [dbxdoc-groupby#s0-s5]
updated: 2026-11-30
---

# groupBy

Trang tài liệu chính thức Databricks (AWS): DataFrame.groupBy method in PySpark: Groups the DataFrame by the specified columns so that aggregation can be performed on them. See GroupedData for all the available aggregate functions. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-groupby#s0]

Groups the DataFrame by the specified columns so that aggregation can be performed on them. See `GroupedData` for all the available aggregate functions.

## Syntax   ^[dbxdoc-groupby#s1]

```
groupBy(*cols: "ColumnOrNameOrOrdinal")
```

## Parameters   ^[dbxdoc-groupby#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `cols` | list, str, int or Column | The columns to group by. Each element can be a column name (string) or an expression (Column) or a column ordinal (int, 1-based) or list of them. |

## Returns   ^[dbxdoc-groupby#s3]

`GroupedData`: A GroupedData object representing the grouped data by the specified columns.

## Notes   ^[dbxdoc-groupby#s4]

A column ordinal starts from 1, which is different from the 0-based `__getitem__`.

## Examples   ^[dbxdoc-groupby#s5]

```python
df = spark.createDataFrame([
    ("Alice", 2), ("Bob", 2), ("Bob", 2), ("Bob", 5)], schema=["name", "age"])

df.groupBy().avg().show()
# +--------+
# |avg(age)|
# +--------+
# |    2.75|
# +--------+

df.groupBy("name").agg({"age": "sum"}).sort("name").show()
# +-----+--------+
# | name|sum(age)|
# +-----+--------+
# |Alice|       2|
# |  Bob|       9|
# +-----+--------+

df.groupBy(df.name).max().sort("name").show()
# +-----+--------+
# | name|max(age)|
# +-----+--------+
# |Alice|       2|
# |  Bob|       5|
# +-----+--------+

df.groupBy(["name", df.age]).count().sort("name", "age").show()
# +-----+---+-----+
# | name|age|count|
# +-----+---+-----+
# |Alice|  2|    1|
# |  Bob|  2|    2|
# |  Bob|  5|    1|
# +-----+---+-----+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-groupby]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/groupBy
