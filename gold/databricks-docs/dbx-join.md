---
topic: databricks-docs
sources: [dbxdoc-join#s0-s4]
updated: 2026-11-30
---

# join

Trang tài liệu chính thức Databricks (AWS): DataFrame.join method in PySpark: Joins with another DataFrame, using the given join expression. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-join#s0]

Joins with another DataFrame, using the given join expression.

## Syntax   ^[dbxdoc-join#s1]

```
join(other: "DataFrame", on: Optional[Union[str, List[str], Column, List[Column]]] = None, how: Optional[str] = None)
```

## Parameters   ^[dbxdoc-join#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `other` | DataFrame | Right side of the join. |
| `on` | str, list or Column, optional | a string for the join column name, a list of column names, a join expression (Column), or a list of Columns. If `on` is a string or a list of strings indicating the name of the join column(s), the column(s) must exist on both sides, and this performs an equi-join. |
| `how` | str, optional | default `inner`. Must be one of: `inner`, `cross`, `outer`, `full`, `fullouter`, `full_outer`, `left`, `leftouter`, `left_outer`, `right`, `rightouter`, `right_outer`, `semi`, `leftsemi`, `left_semi`, `anti`, `leftanti` and `left_anti`. |

## Returns   ^[dbxdoc-join#s3]

`DataFrame`: Joined DataFrame.

## Examples   ^[dbxdoc-join#s4]

```python
import pyspark.sql.functions as sf
from pyspark.sql import Row
df = spark.createDataFrame([Row(name="Alice", age=2), Row(name="Bob", age=5)])
df2 = spark.createDataFrame([Row(name="Tom", height=80), Row(name="Bob", height=85)])

df.join(df2, "name").show()
# +----+---+------+
# |name|age|height|
# +----+---+------+
# | Bob|  5|    85|
# +----+---+------+

joined = df.join(df2, df.name == df2.name, "outer").sort(sf.desc(df.name))
joined.show()
# +-----+----+----+------+
# | name| age|name|height|
# +-----+----+----+------+
# |  Bob|   5| Bob|    85|
# |Alice|   2|NULL|  NULL|
# | NULL|NULL| Tom|    80|
# +-----+----+----+------+

df.alias("a").join(
    df.alias("b"), sf.col("a.name") == sf.col("b.name"), "outer"
).sort(sf.desc("a.name")).select("a.name", "b.age").show()
# +-----+---+
# | name|age|
# +-----+---+
# |  Bob|  5|
# |Alice|  2|
# +-----+---+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-join]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/join
