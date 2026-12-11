---
topic: databricks-docs
sources: [dbxdoc-dropna#s0-s4]
updated: 2026-11-30
---

# dropna

Trang tài liệu chính thức Databricks (AWS): DataFrame.dropna method in PySpark: Returns a new DataFrame omitting rows with null or NaN values. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 2 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-dropna#s0]

Returns a new DataFrame omitting rows with null or NaN values. `DataFrame.dropna` and `DataFrameNaFunctions.drop` are aliases of each other.

## Syntax   ^[dbxdoc-dropna#s1]

```
dropna(how: str = "any", thresh: Optional[int] = None, subset: Optional[Union[str, Tuple[str, ...], List[str]]] = None)
```

## Parameters   ^[dbxdoc-dropna#s2]

| Parameter | Type | Description |
| --- | --- | --- |
| `how` | str, optional, default 'any' | the values that can be 'any' or 'all'. If 'any', drop a row if it contains any nulls. If 'all', drop a row only if all its values are null. |
| `thresh` | int, optional, default None | If specified, drop rows that have less than `thresh` non-null values. This overwrites the `how` parameter. |
| `subset` | str, tuple or list, optional | optional list of column names to consider. |

## Returns   ^[dbxdoc-dropna#s3]

`DataFrame`: DataFrame with null only rows excluded.

## Examples   ^[dbxdoc-dropna#s4]

```python
from pyspark.sql import Row
df = spark.createDataFrame([
    Row(age=10, height=80.0, name="Alice"),
    Row(age=5, height=float("nan"), name="Bob"),
    Row(age=None, height=None, name="Tom"),
    Row(age=None, height=float("nan"), name=None),
])

df.na.drop().show()
# +---+------+-----+
# |age|height| name|
# +---+------+-----+
# | 10|  80.0|Alice|
# +---+------+-----+

df.na.drop(how='all').show()
# +----+------+-----+
# | age|height| name|
# +----+------+-----+
# |  10|  80.0|Alice|
# |   5|   NaN|  Bob|
# |NULL|  NULL|  Tom|
# +----+------+-----+

df.na.drop(thresh=2).show()
# +---+------+-----+
# |age|height| name|
# +---+------+-----+
# | 10|  80.0|Alice|
# |  5|   NaN|  Bob|
# +---+------+-----+
```

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-dropna]] (silver) — https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/dropna
