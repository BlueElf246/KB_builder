---
title: "cast"
source: "https://docs.databricks.com/aws/en/pyspark/reference/classes/column/cast"
author:
published: 2026-09-11
created: 2026-11-30
description: "Column.cast method in PySpark: Convert the column to a different data type."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
Convert the column to a different data type.

## Syntax

```python
cast(dataType)
```

## Parameters

| Parameter | Type | Description |
| --- | --- | --- |
| `dataType` | DataType or str | Target data type |

## Returns

Column

## Examples

Cast with a string type name:

```python
from pyspark.sql.types import StringType
df = spark.createDataFrame(
     [(2, "Alice"), (5, "Bob")], ["age", "name"])
df.select(df.age.cast("string").alias('ages')).collect()
```
```output
# [Row(ages='2'), Row(ages='5')]
```

Cast with a DataType instance:

```python
from pyspark.sql.types import StringType
df = spark.createDataFrame(
     [(2, "Alice"), (5, "Bob")], ["age", "name"])
df.select(df.age.cast(StringType()).alias('ages')).collect()
```
```output
# [Row(ages='2'), Row(ages='5')]
```
