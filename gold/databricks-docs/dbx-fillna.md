---
topic: databricks-docs
sources: [dbxdoc-fillna#s0-s4]
updated: 2026-11-30
---

# fillna

Trang tài liệu chính thức Databricks (AWS): DataFrame.fillna method in PySpark: Returns a new DataFrame in which null values are filled with a new value. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-fillna#s0]

Returns a new DataFrame which null values are filled with new value. `DataFrame.fillna` and `DataFrameNaFunctions.fill` are aliases of each other.

## Syntax   ^[dbxdoc-fillna#s1]

```
fillna(value: Union["LiteralType", Dict[str, "LiteralType"]], subset: Optional[Union[str, Tuple[str, ...], List[str]]] = None)
```

## Parameters   ^[dbxdoc-fillna#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `value` | int, float, string, bool or dict | the value to replace null values with. If the value is a dict, then `subset` is ignored and `value` must be a mapping from column name (string) to replacement value. The replacement value must be an int, float, boolean, or string. |
| `subset` | str, tuple or list, optional | optional list of column names to consider. Columns specified in subset that do not have matching data types are ignored. |

## Returns   ^[dbxdoc-fillna#s3]

`DataFrame`: DataFrame with replaced null values.

## Examples   ^[dbxdoc-fillna#s4]

```python
df = spark.createDataFrame([
    (10, 80.5, "Alice", None),
    (5, None, "Bob", None),
    (None, None, "Tom", None),
    (None, None, None, True)],
    schema=["age", "height", "name", "bool"])

df.na.fill(50).show()
# +---+------+-----+----+
# |age|height| name|bool|
# +---+------+-----+----+
# | 10|  80.5|Alice|NULL|
# |  5|  50.0|  Bob|NULL|
# | 50|  50.0|  Tom|NULL|
# | 50|  50.0| NULL|true|
# +---+------+-----+----+

df.na.fill(False).show()
# +----+------+-----+-----+
# | age|height| name| bool|
# +----+------+-----+-----+
# |  10|  80.5|Alice|false|
# |   5|  NULL|  Bob|false|
# |NULL|  NULL|  Tom|false|
# |NULL|  NULL| NULL| true|
# +----+------+-----+-----+

df.na.fill({'age': 50, 'name': 'unknown'}).show()
# +---+------+-------+----+
# |age|height|   name|bool|
# +---+------+-------+----+
# | 10|  80.5|  Alice|NULL|
# |  5|  NULL|    Bob|NULL|
# | 50|  NULL|    Tom|NULL|
# | 50|  NULL|unknown|true|
# +---+------+-------+----+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-fillna]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/fillna
