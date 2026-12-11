---
topic: databricks-docs
sources: [dbxdoc-ingest-data-as-semi-structured-variant-type#s0-s8]
updated: 2026-11-30
---

# Ingest data as semi-structured variant type

Trang tài liệu chính thức Databricks (AWS): Learn about using the VARIANT type for ingesting semi-structured data. Bài giữ nguyên nội dung gốc (tiếng Anh) của 9 mục, gồm 12 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s0]

In Databricks Runtime 15.3 and above, you can use the `VARIANT` type to ingest semi-structured data. This article describes behavior and provides example patterns for ingesting data from cloud object storage using Auto Loader and `COPY INTO`, streaming records from Kafka, and SQL commands for creating new tables with variant data or inserting new records using the variant type. The following table summarizes the supported file formats and Databricks Runtime version support:

| File format | Supported Databricks Runtime version |
| --- | --- |
| JSON | 15.3 and above |
| XML | 16.4 and above |
| CSV | 16.4 and above |

See [Query variant data](https://docs.databricks.com/aws/en/semi-structured/variant).

## Create a table with a variant column   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s1]

`VARIANT` is a standard SQL type in Databricks Runtime 15.3 and above and is supported by tables backed by Delta Lake. Managed tables on Databricks use Delta Lake by default, so you can create an empty table with a single `VARIANT` column using the following syntax.

```sql
CREATE TABLE table_name (variant_column VARIANT)
```

Alternately, you can use a CTAS statement to create a table with a variant column. Use the `PARSE_JSON` function to parse JSON strings or the `FROM_XML` function to parse XML strings. The following example creates a table with two columns.

- The `id` column is extracted from the JSON string as a `STRING` type.
- `variant_column` contains the entire JSON string encoded as a `VARIANT` type.
```sql
CREATE TABLE table_name AS
  SELECT json_string:id AS id,
    PARSE_JSON(json_string) variant_column
  FROM source_data
```

> [!note]
> Databricks recommends extracting frequently queried fields and storing them as non-variant columns to accelerate queries and optimize storage layout.
> 
> `VARIANT` columns cannot be used for clustering keys, partitions, or Z-order keys. The `VARIANT` data type cannot be used for comparisons, grouping, ordering, and set operations. For more information, see [Limitations](https://docs.databricks.com/aws/en/tables/features/variant#limitations).

## Insert data using parse_json   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s2]

If the target table already contains a column encoded as `VARIANT`, you can use `parse_json` to insert JSON string records as `VARIANT`. For example, parse JSON strings from the `json_string` column and insert them into `table_name`.

**SQL**

```sql
INSERT INTO table_name (variant_column)
  SELECT PARSE_JSON(json_string)
  FROM source_data
```

**Python**

```python
from pyspark.sql.functions import col, parse_json

(spark.read
  .table("source_data")
  .select(parse_json(col("json_string")))
  .write
  .mode("append")
  .saveAsTable("table_name")
)
```

## Insert data using from_xml   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s3]

If the target table already contains a column encoded as `VARIANT`, you can use `from_xml` to insert XML string records as `VARIANT`. For example, parse XML strings from the `xml_string` column and insert them into `table_name`.

**SQL**

```sql
INSERT INTO table_name (variant_column)
  SELECT FROM_XML(xml_string, 'variant')
  FROM source_data
```

**Python**

```python
from pyspark.sql.functions import col, from_xml

(spark.read
  .table("source_data")
  .select(from_xml(col("xml_string"), "variant"))
  .write
  .mode("append")
  .saveAsTable("table_name")
)
```

## Insert data using from_csv   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s4]

If the target table already contains a column encoded as `VARIANT`, you can use `from_csv` to insert CSV string records as `VARIANT`. Set the `singleVariantColumn` option to the name of the `VARIANT` field in the schema so that each row becomes one `VARIANT` object. Without the option, `from_csv` reads only the first field of each row. For option details, see [`from_csv` function](https://docs.databricks.com/aws/en/sql/language-manual/functions/from_csv).

For example, parse CSV records from the `csv_string` column and insert them into `table_name`.

**SQL**

```sql
INSERT INTO table_name (variant_column)
  SELECT FROM_CSV(csv_string, 'v variant', map('singleVariantColumn', 'v')).v
  FROM source_data
```

**Python**

```python
from pyspark.sql.functions import col, from_csv

(spark.read
  .table("source_data")
  .select(from_csv(col("csv_string"), "v variant", {"singleVariantColumn": "v"}).v)
  .write
  .mode("append")
  .saveAsTable("table_name")
)
```

## Ingest data from cloud object storage as variant   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s5]

Auto Loader can be used to load all data from the supported file sources as a single `VARIANT` column in a target table. Because `VARIANT` is flexible to schema and type changes and maintains case sensitivity and `NULL` values present in the data source, this pattern is robust to most ingestion scenarios with the following caveats:

- Malformed records cannot be encoded using `VARIANT` type.
- `VARIANT` type can only hold records up to 16 MB in size.

> [!note]
> Variant treats overly large records similar to corrupt records. In the default `PERMISSIVE` processing mode, overly large records are captured in the `corruptRecordColumn`.

Because the entire record is recorded as a single `VARIANT` column, no schema evolution occurs during ingestion and `rescuedDataColumn` is not supported. The following example assumes that the target table already exists with a single `VARIANT` column.

```python
(spark.readStream
  .format("cloudFiles")
  .option("cloudFiles.format", "json")
  .option("singleVariantColumn", "variant_column")
  .load("/Volumes/catalog_name/schema_name/volume_name/path")
  .writeStream
  .option("checkpointLocation", checkpoint_path)
  .toTable("table_name")
)
```

You can also specify `VARIANT` when defining a schema or passing `schemaHints`. The data in the referenced source field must contain a valid record. The following examples demonstrate this syntax.

```python
# Define the schema.
# Writes the columns `name` as a string and `address` as variant.
(spark.readStream.format("cloudFiles")
  .option("cloudFiles.format", "json")
  .schema("name STRING, address VARIANT")
  .load("/Volumes/catalog_name/schema_name/volume_name/path")
  .writeStream
  .option("checkpointLocation", checkpoint_path)
  .toTable("table_name")
)

# Define the schema.
# A single field `payload` containing JSON data is written as variant.
(spark.readStream.format("cloudFiles")
  .option("cloudFiles.format", "json")
  .schema("payload VARIANT")
  .load("/Volumes/catalog_name/schema_name/volume_name/path")
  .writeStream
  .option("checkpointLocation", checkpoint_path)
  .toTable("table_name")
)

# Supply schema hints.
# Writes the `address` column as variant.
# Infers the schema for other fields using standard rules.
(spark.readStream.format("cloudFiles")
  .option("cloudFiles.format", "json")
  .option("cloudFiles.schemaHints", "address VARIANT")
  .load("/Volumes/catalog_name/schema_name/volume_name/path")
  .writeStream
  .option("checkpointLocation", checkpoint_path)
  .toTable("table_name")
)
```

## Use COPY INTO with variant   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s6]

Databricks recommends using Auto Loader over `COPY INTO` when available.

`COPY INTO` supports ingesting the entire contents of a supported data source as a single column. The following example creates a new table with a single `VARIANT` column and then uses `COPY INTO` to ingest records from a JSON file source.

```sql
CREATE TABLE table_name (variant_column VARIANT);
COPY INTO table_name
  FROM '/Volumes/catalog_name/schema_name/volume_name/path'
  FILEFORMAT = JSON
  FILES = ('file-name')
  FORMAT_OPTIONS ('singleVariantColumn' = 'variant_column')
```

## Stream Kafka data as variant   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s7]

Many Kafka streams encode their payloads using JSON. Ingesting Kafka streams using `VARIANT` makes these workloads robust to schema changes.

The following example demonstrates reading a Kafka streaming source, casting the `key` as a `STRING` and the `value` as `VARIANT`, and writing out to a target table.

```python
from pyspark.sql.functions import col, parse_json

(spark
  .readStream
  .format("kafka")
  .option("kafka.bootstrap.servers", "host1:port1,host2:port2")
  .option("subscribe", "topic1")
  .option("startingOffsets", "earliest")
  .load()
  .select(
    col("key").cast("string"),
    parse_json(col("value").cast("string"))
  ).writeStream
  .option("checkpointLocation", checkpoint_path)
  .toTable("table_name")
)
```

## Next steps   ^[dbxdoc-ingest-data-as-semi-structured-variant-type#s8]

- [Query variant data](https://docs.databricks.com/aws/en/semi-structured/variant).
- Configure [Variant type support for Apache Iceberg and Delta Lake](https://docs.databricks.com/aws/en/tables/features/variant).
- Learn more about Auto Loader. See [What is Auto Loader?](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-query-variant-data]] — trang gốc có link tới trang *Query variant data*
- [[dbx-what-is-auto-loader]] — trang gốc có link tới trang *What is Auto Loader?*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-ingest-data-as-semi-structured-variant-type]] (silver) — https://docs.databricks.com/aws/en/ingestion/variant
