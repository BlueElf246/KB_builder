---
topic: databricks-docs
sources: [dbxdoc-query-json-strings#s0-s7]
updated: 2026-11-30
---

# Query JSON strings

Trang tài liệu chính thức Databricks (AWS): Learn how to easily query semi-structured JSON string data with Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 8 mục, gồm 26 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-query-json-strings#s0]

This article describes the Databricks SQL operators you can use to query and transform semi-structured data stored as JSON strings.

> [!note]
> This feature lets you read semi-structured data without flattening the files. However, for optimal read query performance Databricks recommends that you extract nested columns with the correct data types.

You extract a column from fields containing JSON strings using the syntax `<column-name>:<extraction-path>`, where `<column-name>` is the string column name and `<extraction-path>` is the path to the field to extract. The returned results are strings.

## Create a table with highly nested data   ^[dbxdoc-query-json-strings#s1]

Run the following query to create a table with highly nested data. The examples in this article all reference this table.

```sql
CREATE TABLE store_data AS SELECT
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
 }' as raw
```

## Extract a top-level column   ^[dbxdoc-query-json-strings#s2]

To extract a column, specify the name of the JSON field in your extraction path.

You can provide column names within brackets. Columns referenced inside brackets are matched case *sensitively*. The column name is also referenced case insensitively.

```sql
SELECT raw:owner, RAW:owner FROM store_data
```
```
+-------+-------+
| owner | owner |
+-------+-------+
| amy   | amy   |
+-------+-------+
```
```sql
-- References are case sensitive when you use brackets
SELECT raw:OWNER case_insensitive, raw:['OWNER'] case_sensitive FROM store_data
```
```
+------------------+----------------+
| case_insensitive | case_sensitive |
+------------------+----------------+
| amy              | null           |
+------------------+----------------+
```

Use backticks to escape spaces and special characters. The field names are matched case *insensitively*.

```sql
-- Use backticks to escape special characters. References are case insensitive when you use backticks.
-- Use brackets to make them case sensitive.
SELECT raw:`zip code`, raw:`Zip Code`, raw:['fb:testid'] FROM store_data
```
```
+----------+----------+-----------+
| zip code | Zip Code | fb:testid |
+----------+----------+-----------+
| 94025    | 94025    | 1234      |
+----------+----------+-----------+
```

> [!note]
> If a JSON record contains multiple columns that can match your extraction path due to case insensitive matching, you will receive an error asking you to use brackets. If you have matches of columns across rows, you will not receive any errors. The following will throw an error: `{"foo":"bar", "Foo":"bar"}`, and the following won't throw an error:
> 
> ```
> {"foo":"bar"}
> {"Foo":"bar"}
> ```

## Extract nested fields   ^[dbxdoc-query-json-strings#s3]

You specify nested fields through dot notation or using brackets. When you use brackets, columns are matched case sensitively.

```sql
-- Use dot notation
SELECT raw:store.bicycle FROM store_data
-- the column returned is a string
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
```sql
-- Use brackets
SELECT raw:store['bicycle'], raw:store['BICYCLE'] FROM store_data
```
```
+------------------+---------+
| bicycle          | BICYCLE |
+------------------+---------+
| {                | null    |
|   "price":19.95, |         |
|   "color":"red"  |         |
| }                |         |
+------------------+---------+
```

## Extract values from arrays   ^[dbxdoc-query-json-strings#s4]

You index elements in arrays with brackets. Indices are 0-based. You can use an asterisk (`*`) followed by dot or bracket notation to extract subfields from all elements in an array.

> [!note]
> The `[*]` syntax is only valid inside a [JSON path expression](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-json-path-expression), following the [`:` operator](https://docs.databricks.com/aws/en/sql/language-manual/functions/colonsign) on a JSON string column. It is not supported for:
> 
> - Native `ARRAY` columns. Applying `[*]` to an array column returns the error `[INVALID_USAGE_OF_STAR_OR_REGEX]`. To extract a field from every element of an array of structs, use `array_column.field_name`, [transform](https://docs.databricks.com/aws/en/sql/language-manual/functions/transform), or [explode](https://docs.databricks.com/aws/en/sql/language-manual/functions/explode) instead.
> - `VARIANT` columns. See [How do you query variant data?](https://docs.databricks.com/aws/en/semi-structured/variant-json-diff#query).

```sql
-- Index elements
SELECT raw:store.fruit[0], raw:store.fruit[1] FROM store_data
```
```
+------------------+-----------------+
| fruit            | fruit           |
+------------------+-----------------+
| {                | {               |
|   "weight":8,    |   "weight":9,   |
|   "type":"apple" |   "type":"pear" |
| }                | }               |
+------------------+-----------------+
```
```sql
-- Extract subfields from arrays
SELECT raw:store.book[*].isbn FROM store_data
```
```
+--------------------+
| isbn               |
+--------------------+
| [                  |
|   null,            |
|   "0-553-21311-3", |
|   "0-395-19395-8"  |
| ]                  |
+--------------------+
```
```sql
-- Access arrays within arrays or structs within arrays
SELECT
    raw:store.basket[*],
    raw:store.basket[*][0] first_of_baskets,
    raw:store.basket[0][*] first_basket,
    raw:store.basket[*][*] all_elements_flattened,
    raw:store.basket[0][2].b subfield
FROM store_data
```
```
+----------------------------+------------------+---------------------+---------------------------------+----------+
| basket                     | first_of_baskets | first_basket        | all_elements_flattened          | subfield |
+----------------------------+------------------+---------------------+---------------------------------+----------+
| [                          | [                | [                   | [1,2,{"b":"y","a":"x"},3,4,5,6] | y        |
|   [1,2,{"b":"y","a":"x"}], |   1,             |   1,                |                                 |          |
|   [3,4],                   |   3,             |   2,                |                                 |          |
|   [5,6]                    |   5              |   {"b":"y","a":"x"} |                                 |          |
| ]                          | ]                | ]                   |                                 |          |
+----------------------------+------------------+---------------------+---------------------------------+----------+
```

## Cast values   ^[dbxdoc-query-json-strings#s5]

You can use `::` to cast values to basic data types. Use the [from\_json](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-functions-builtin#json-functions) method to cast nested results into more complex data types, such as arrays or structs.

```sql
-- price is returned as a double, not a string
SELECT raw:store.bicycle.price::double FROM store_data
```
```
+------------------+
| price            |
+------------------+
| 19.95            |
+------------------+
```
```sql
-- use from_json to cast into more complex types
SELECT from_json(raw:store.bicycle, 'price double, color string') bicycle FROM store_data
-- the column returned is a struct containing the columns price and color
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
```sql
SELECT from_json(raw:store.basket[*], 'array<array<string>>') baskets FROM store_data
-- the column returned is an array of string arrays
```
```
+------------------------------------------+
| basket                                   |
+------------------------------------------+
| [                                        |
|   ["1","2","{\"b\":\"y\",\"a\":\"x\"}]", |
|   ["3","4"],                             |
|   ["5","6"]                              |
| ]                                        |
+------------------------------------------+
```

## NULL behavior   ^[dbxdoc-query-json-strings#s6]

When a JSON field exists with a `null` value, you will receive a SQL `null` value for that column, not a `null` text value.

```sql
select '{"key":null}':key is null sql_null, '{"key":null}':key == 'null' text_null
```
```
+-------------+-----------+
| sql_null    | text_null |
+-------------+-----------+
| true        | null      |
+-------------+-----------+
```

## Transform nested data using Spark SQL operators   ^[dbxdoc-query-json-strings#s7]

Apache Spark has a number of built-in functions for working with complex and nested data. The following notebook contains examples.

Additionally, [higher order functions](https://docs.databricks.com/aws/en/semi-structured/higher-order-functions) provide many additional options when built-in Spark operators aren't available for transforming data the way you want.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-query-json-strings]] (silver) — https://docs.databricks.com/aws/en/semi-structured/json
