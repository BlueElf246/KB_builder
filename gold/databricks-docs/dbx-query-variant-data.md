---
topic: databricks-docs
sources: [dbxdoc-query-variant-data#s0-s11]
updated: 2026-11-30
---

# Query variant data

Trang tài liệu chính thức Databricks (AWS): Learn how to query semi-structured data stored as VARIANT with Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 12 mục, gồm 55 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-query-variant-data#s0]

This article describes how you can query and transform semi-structured data stored as `VARIANT`. The `VARIANT` data type is available in Databricks Runtime 15.4 and above.

Databricks recommends using `VARIANT` over JSON strings for semi-structured data. For users currently using JSON strings looking to migrate, see [How is variant different than JSON strings?](https://docs.databricks.com/aws/en/semi-structured/variant-json-diff).

To query semi-structured data stored as JSON strings, see [Query JSON strings](https://docs.databricks.com/aws/en/semi-structured/json).

> [!note]
> `VARIANT` columns cannot be used for clustering keys, partitions, or Z-order keys. The `VARIANT` data type cannot be used for comparisons, grouping, ordering, and set operations. For a full list of limitations, see [Limitations](https://docs.databricks.com/aws/en/tables/features/variant#limitations).

## Create a table with a variant column   ^[dbxdoc-query-variant-data#s1]

To create a variant column, use the `parse_json` function ([SQL](https://docs.databricks.com/aws/en/sql/language-manual/functions/parse_json) or [Python](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.parse_json.html)).

Run the following to create a table with highly nested data stored as `VARIANT`. (This data is used in other examples on this page.)

**Python**

```python
# Create a table with a variant column
store_data='''
{
  "store":{
    "fruit":[
      {"weight":8,"type":"apple"},
      {"weight":9,"type":"pear"}
    ],
    "basket":[
      [1,2,{"b":"y","a":"x"}],
      [3,4],
      [5,6]
    ],
    "book":[
      {
        "author":"Nigel Rees",
        "title":"Sayings of the Century",
        "category":"reference",
        "price":8.95
      },
      {
        "author":"Herman Melville",
        "title":"Moby Dick",
        "category":"fiction",
        "price":8.99,
        "isbn":"0-553-21311-3"
      },
      {
        "author":"J. R. R. Tolkien",
        "title":"The Lord of the Rings",
        "category":"fiction",
        "reader":[
          {"age":25,"name":"bob"},
          {"age":26,"name":"jack"}
        ],
        "price":22.99,
        "isbn":"0-395-19395-8"
      }
    ],
    "bicycle":{
      "price":19.95,
      "color":"red"
    }
  },
  "owner":"amy",
  "zip code":"94025",
  "fb:testid":"1234"
}
'''

# Create a DataFrame
df = spark.createDataFrame([(store_data,)], ["json"])

# Convert to a variant
df_variant = df.select(parse_json(col("json")).alias("raw"))

# Alternatively, create the DataFrame directly
# df_variant = spark.range(1).select(parse_json(lit(store_data)))

df_variant.display()

# Write out as a table
df_variant.write.saveAsTable("store_data")
```

**SQL**

```sql
-- Create a table with a variant column
CREATE TABLE store_data AS
SELECT parse_json(
  '{
    "store":{
        "fruit": [
          {"weight":8,"type":"apple"},
          {"weight":9,"type":"pear"}
        ],
        "basket":[
          [1,2,{"b":"y","a":"x"}],
          [3,4],
          [5,6]
        ],
        "book":[
          {
            "author":"Nigel Rees",
            "title":"Sayings of the Century",
            "category":"reference",
            "price":8.95
          },
          {
            "author":"Herman Melville",
            "title":"Moby Dick",
            "category":"fiction",
            "price":8.99,
            "isbn":"0-553-21311-3"
          },
          {
            "author":"J. R. R. Tolkien",
            "title":"The Lord of the Rings",
            "category":"fiction",
            "reader":[
              {"age":25,"name":"bob"},
              {"age":26,"name":"jack"}
            ],
            "price":22.99,
            "isbn":"0-395-19395-8"
          }
        ],
        "bicycle":{
          "price":19.95,
          "color":"red"
        }
      },
      "owner":"amy",
      "zip code":"94025",
      "fb:testid":"1234"
  }'
) as raw;

SELECT * FROM store_data
```

## Query fields in a variant column   ^[dbxdoc-query-variant-data#s2]

To extract fields from a variant column, use the `variant_get` function ([SQL](https://docs.databricks.com/aws/en/sql/language-manual/functions/variant_get) or [Python](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.variant_get.html)) specifying the name of the JSON field in your extraction path. Field names are always case sensitive.

**Python**

```python
# Extract a top-level field
df_variant.select(variant_get(col("raw"), "$.owner", "string")).display()
```

**SQL**

```sql
-- Extract a top-level field
SELECT variant_get(store_data.raw, '$.owner') AS owner FROM store_data
```

You can also use SQL syntax to query fields in a variant column. See [SQL shorthand for variant\_get](#sql-syntax).

### SQL shorthand for variant_get   ^[dbxdoc-query-variant-data#s3]

The SQL syntax for querying JSON strings and other complex data types on Databricks applies to `VARIANT` data, including the following:

- Use `:` to select top level fields.
- Use `.` or `[<key>]` to select nested fields with named keys.
- Use `[<index>]` to select values from arrays.
```sql
SELECT raw:owner FROM store_data
```
```
+-------+
| owner |
+-------+
| "amy" |
+-------+
```
```sql
-- Enclose a field name that contains special characters in single quotes inside square brackets.
SELECT raw:['zip code'], raw:['fb:testid'] FROM store_data
```
```
+----------+-----------+
| zip code | fb:testid |
+----------+-----------+
| "94025"  | "1234"    |
+----------+-----------+
```

The `['<field>']` syntax escapes any special character in a field name, including spaces, periods (`.`), colons (`:`), and square brackets (`[ ]`). Databricks recommends this syntax for every field name that contains a special character. For example, use `raw:['zip.code']` to select a field named `zip.code`, or `raw:['A[1]']` to select a field named `A[1]`.

Backticks also escape field names that contain spaces or colons, but they do not escape periods or square brackets. A field name that contains a period or square brackets returns `NULL` when escaped with backticks, so use the `['<field>']` syntax for those names.

To extract fields that contain special characters in PySpark, use the same bracket syntax in the `variant_get` extraction path:

```python
# Escape special characters in the extraction path
df_variant.select(variant_get(col("raw"), "$['zip.code']", "string"))
df_variant.select(variant_get(col("raw"), "$['A[1]']", "string"))
```

### Extract variant nested fields   ^[dbxdoc-query-variant-data#s4]

To extract nested fields from a variant column, specify them using dot notation or brackets. Field names are always case sensitive.

**Python**

```python
# Use dot notation
df_variant.select(variant_get(col("raw"), "$.store.bicycle", "string")).display()
```
```python
# Use brackets
df_variant.select(variant_get(col("raw"), "$.store['bicycle']", "string")).display()
```

If a path cannot be found, the result is `null` of type `VariantVal`.

**SQL**

```sql
-- Use dot notation
SELECT raw:store.bicycle FROM store_data
```
```sql
-- Use brackets
SELECT raw:store['bicycle'] FROM store_data
```

If a path cannot be found, the result is `NULL` of type `VARIANT`.

```
+-----------------+
| bicycle         |
+-----------------+
| {               |
| "color":"red",  |
| "price":19.95   |
| }               |
+-----------------+
```

### Extract values from variant arrays   ^[dbxdoc-query-variant-data#s5]

To extract elements from arrays, index with brackets. Indices are 0-based.

**Python**

```python
# Index elements
df_variant.select((variant_get(col("raw"), "$.store.fruit[0]", "string")),(variant_get(col("raw"), "$.store.fruit[1]", "string"))).display()
```

**SQL**

```sql
-- Index elements
SELECT raw:store.fruit[0], raw:store.fruit[1] FROM store_data
```

```
+-------------------+------------------+
| fruit             | fruit            |
+-------------------+------------------+
| {                 | {                |
|   "type":"apple", |   "type":"pear", |
|   "weight":8      |   "weight":9     |
| }                 | }                |
+-------------------+------------------+
```

If the path cannot be found, or if the array-index is out of bounds, the result is null.

### Working with variants in Python   ^[dbxdoc-query-variant-data#s6]

You can extract variants from Spark DataFrames into Python as `VariantVal` and work with them individually using the `toPython` and `toJson` methods.

```python
# toPython
data = [
    ('{"name": "Alice", "age": 25}',),
    ('["person", "electronic"]',),
    ('1',)
]

df_person = spark.createDataFrame(data, ["json"])

# Collect variants into a VariantVal
variants = df_person.select(parse_json(col("json")).alias("v")).collect()
```

Output the `VariantVal` as a JSON string:

```python
print(variants[0].v.toJson())
```
```
{"age":25,"name":"Alice"}
```

Convert a `VariantVal` to a Python object:

```python
# First element is a dictionary
print(variants[0].v.toPython()["age"])
```
```
25
```
```python
# Second element is a List
print(variants[1].v.toPython()[1])
```
```
electronic
```
```python
# Third element is an Integer
print(variants[2].v.toPython())
```
```
1
```

You can also construct `VariantVal` using the `VariantVal.parseJson` function.

```python
# parseJson to construct VariantVal's in Python
from pyspark.sql.types import VariantVal

variant = VariantVal.parseJson('{"a": 1}')
```

Print the variant as a JSON string:

```python
print(variant.toJson())
```
```
{"a":1}
```

Convert the variant to a Python object and print a value:

```python
print(variant.toPython()["a"])
```
```
1
```

## Return the schema of a variant   ^[dbxdoc-query-variant-data#s7]

To return the schema of a variant, use the `schema_of_variant` function ([SQL](https://docs.databricks.com/aws/en/sql/language-manual/functions/schema_of_variant) or [Python](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.schema_of_variant.html)).

**Python**

```python
# Return the schema of the variant
df_variant.select(schema_of_variant(col("raw"))).display()
```

**SQL**

```sql
-- Return the schema of the variant
SELECT schema_of_variant(raw) FROM store_data;
```

To return the combined schemas of all variants in a group, use the `schema_of_variant_agg` function ([SQL](https://docs.databricks.com/aws/en/sql/language-manual/functions/schema_of_variant_agg) or [Python](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.schema_of_variant_agg.html)).

The following examples return the schema and then the combined schema for the example data `json_data`.

**Python**

```python
json_data = [
    ('{"name": "Alice", "age": 25}',),
    ('{"id": 101, "department": "HR"}',),
    ('{"product": "Laptop", "price": 1200.50, "in_stock": true}',)
]

df_item = spark.createDataFrame(json_data, ["json"])

# Return the schema
df_item.select(parse_json(col("json")).alias("v")).select(schema_of_variant(col("v"))).display()
```

**SQL**

```sql
CREATE OR REPLACE TEMP VIEW json_data AS
SELECT '{"name": "Alice", "age": 25}' AS json UNION ALL
SELECT '{"id": 101, "department": "HR"}' UNION ALL
SELECT '{"product": "Laptop", "price": 1200.50, "in_stock": true}';

-- Return the schema
SELECT schema_of_variant(parse_json(json)) FROM json_data;
```

```
+-----------------------------------------------------------------+
| schema_of_variant(v)                                            |
+-----------------------------------------------------------------+
| OBJECT<age: BIGINT, name: STRING>                               |
| OBJECT<department: STRING, id: BIGINT>                          |
| OBJECT<in_stock: BOOLEAN, price: DECIMAL(5,1), product: STRING> |
+-----------------------------------------------------------------+
```

**Python**

```python
# Return the combined schema
df.select(parse_json(col("json")).alias("v")).select(schema_of_variant_agg(col("v"))).display()
```

**SQL**

```sql
-- Return the combined schema
SELECT schema_of_variant_agg(parse_json(json)) FROM json_data;
```

```
+----------------------------------------------------------------------------------------------------------------------------+
| schema_of_variant(v)                                                                                                       |
+----------------------------------------------------------------------------------------------------------------------------+
| OBJECT<age: BIGINT, department: STRING, id: BIGINT, in_stock: BOOLEAN, name: STRING, price: DECIMAL(5,1), product: STRING> |
+----------------------------------------------------------------------------------------------------------------------------+
```

## Flatten variant objects and arrays   ^[dbxdoc-query-variant-data#s8]

The `variant_explode` table-valued generator function ([SQL](https://docs.databricks.com/aws/en/sql/language-manual/functions/variant_explode) or [Python](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.tvf.TableValuedFunction.variant_explode.html)) can be used to flatten variant arrays and objects.

**Python**

Use the [table-valued function (TVF) DataFrame API](https://www.databricks.com/blog/introducing-dataframe-api-table-valued-functions) to expand a variant into multiple rows:

```python
spark.tvf.variant_explode(parse_json(lit(store_data))).display()
```
```python
# To explode a nested field, first create a DataFrame with just the field
df_store_col = df_variant.select(variant_get(col("raw"), "$.store", "variant").alias("store"))

# Perform the explode with a lateral join and the outer function to return the new exploded DataFrame
df_store_exploded_lj = df_store_col.lateralJoin(spark.tvf.variant_explode(col("store").outer()))
df_store_exploded = df_store_exploded_lj.drop("store")
df_store_exploded.display()
```

**SQL**

Because `variant_explode` is a generator function, you use it as part of the `FROM` clause rather than in the `SELECT` list, as in the following examples:

```sql
SELECT key, value
  FROM store_data,
  LATERAL variant_explode(store_data.raw);
```
```sql
SELECT pos, value
  FROM store_data,
  LATERAL variant_explode(store_data.raw:store.basket[0]);
```

## Variant type casting rules   ^[dbxdoc-query-variant-data#s9]

You can store arrays and scalars using `VARIANT` type. When trying to cast variant types to other types, normal casting rules apply for individual values and fields, with the following additional rules.

> [!note]
> `variant_get` and `try_variant_get` take type arguments and follow these casting rules.

| Source type | Behavior |
| --- | --- |
| `VOID` | The result is a `NULL` of type `VARIANT`. |
| `ARRAY<elementType>` | The `elementType` must be a type that can be cast to `VARIANT`. |

When inferring type with `schema_of_variant` or `schema_of_variant_agg`, functions fall back to `VARIANT` type rather than `STRING` type when conflicting types are present that can't be resolved.

**Python**

Use the `try_variant_get` function ([Python](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.try_variant_get.html)) to cast:

```python
# price is returned as a double, not a string
df_variant.select(try_variant_get(col("raw"), "$.store.bicycle.price", "double").alias("price"))
```
```
+------------------+
| price            |
+------------------+
| 19.95            |
+------------------+
```

**SQL**

Use the `try_variant_get` function ([SQL](https://docs.databricks.com/aws/en/sql/language-manual/functions/try_variant_get)) to cast:

```sql
-- price is returned as a double, not a string
SELECT try_variant_get(raw, '$.store.bicycle.price', 'double') as price FROM store_data
```
```
+------------------+
| price            |
+------------------+
| 19.95            |
+------------------+
```

You can also use `::` or `cast` to cast values to supported data types:

```sql
-- cast into more complex types
SELECT cast(raw:store.bicycle AS STRUCT<price DOUBLE, color STRING>) bicycle FROM store_data;
-- `::` also supported
SELECT raw:store.bicycle::STRUCT<price DOUBLE, color STRING> bicycle FROM store_data;
```
```
+------------------+
| bicycle          |
+------------------+
| {                |
|   "price":19.95, |
|   "color":"red"  |
| }                |
+------------------+
```

Also use the `try_variant_get` function ([SQL](https://docs.databricks.com/aws/en/sql/language-manual/functions/try_variant_get) or [Python](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.try_variant_get.html)) to handle cast failures:

**Python**

```python
spark.range(1).select(parse_json(lit('{"a" : "c", "b" : 2}')).alias("v")).select(try_variant_get(col('v'), '$.a', 'boolean')).display()
```

**SQL**

```sql
SELECT try_variant_get(
  parse_json('{"a" : "c", "b" : 2}'),
  '$.a',
  'boolean'
)
```

## Variant null rules   ^[dbxdoc-query-variant-data#s10]

Use the `is_variant_null` function ([SQL](https://docs.databricks.com/aws/en/sql/language-manual/functions/is_variant_null) or [Python](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.functions.is_variant_null.html)) to determine if the variant value is a variant null.

**Python**

```python
data = [
    ('null',),
    (None,),
    ('{"field_a" : 1, "field_b" : 2}',)
]

df = spark.createDataFrame(data, ["null_data"])
df.select(parse_json(col("null_data")).alias("v")).select(is_variant_null(col("v"))).display()
```
```
+------------------+
|is_variant_null(v)|
+------------------+
|              true|
+------------------+
|             false|
+------------------+
|             false|
+------------------+
```

**SQL**

Variants can contain two kinds of nulls:

- **SQL `NULL`**: SQL `NULL`s indicate that the value is missing. These are the same `NULL`s as when dealing with structured data.
- **Variant `NULL`**: Variant `NULL`s indicate that the variant explicitly contains a `NULL` value. These are not the same as SQL `NULL`s, because the `NULL` value is stored in the data.
```sql
SELECT
  is_variant_null(parse_json(NULL)) AS sql_null,
  is_variant_null(parse_json('null')) AS variant_null,
  is_variant_null(parse_json('{ "field_a": null }'):field_a) AS variant_null_value,
  is_variant_null(parse_json('{ "field_a": null }'):missing) AS missing_sql_value_null
```
```
+--------+------------+------------------+----------------------+
|sql_null|variant_null|variant_null_value|missing_sql_value_null|
+--------+------------+------------------+----------------------+
|   false|        true|              true|                 false|
+--------+------------+------------------+----------------------+
```

## Additional resources   ^[dbxdoc-query-variant-data#s11]

- [How is variant different than JSON strings?](https://docs.databricks.com/aws/en/semi-structured/variant-json-diff): For a comparison of `VARIANT` and JSON strings, including migration guidance for users moving from JSON string storage.
- [Variant type support for Apache Iceberg and Delta Lake](https://docs.databricks.com/aws/en/tables/features/variant): For the full list of `VARIANT` limitations and Delta-specific behaviors.

## Liên kết
- [[#Query fields in a variant column]] **DETAILS** → [[#SQL shorthand for variant_get]] — mục con *SQL shorthand for variant_get*
- [[#Query fields in a variant column]] **DETAILS** → [[#Extract variant nested fields]] — mục con *Extract variant nested fields*
- [[#Query fields in a variant column]] **DETAILS** → [[#Extract values from variant arrays]] — mục con *Extract values from variant arrays*
- [[#Query fields in a variant column]] **DETAILS** → [[#Working with variants in Python]] — mục con *Working with variants in Python*

## Liên quan
- [[dbx-query-json-strings]] — trang gốc có link tới trang *Query JSON strings*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-query-variant-data]] (silver) — https://docs.databricks.com/aws/en/semi-structured/variant
