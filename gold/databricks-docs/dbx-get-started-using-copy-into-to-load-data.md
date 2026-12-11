---
topic: databricks-docs
sources: [dbxdoc-get-started-using-copy-into-to-load-data#s0-s5]
updated: 2026-11-30
---

# Get started using COPY INTO to load data

Trang tài liệu chính thức Databricks (AWS): Use the COPY INTO SQL command to load data incrementally and idempotently from cloud storage into a Delta table in Databricks SQL. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 12 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-get-started-using-copy-into-to-load-data#s0]

You can use the `COPY INTO` SQL command to load data from a file location into a Delta table. `COPY INTO` is retriable and idempotent — files in the source location that have already been loaded are skipped on subsequent runs.

`COPY INTO` offers these capabilities:

- Easily configurable file or folder filters from cloud storage, including S3, ADLS, ABFS, GCS, and Unity Catalog volumes.
- Support for multiple source file formats: CSV, JSON, XML, [Avro](https://avro.apache.org/docs/), [ORC](https://spark.apache.org/docs/latest/sql-data-sources-orc.html), [Parquet](https://spark.apache.org/docs/latest/sql-data-sources-parquet.html), text, and binary files.
- Exactly-once (idempotent) file processing by default.
- Target table schema inference, mapping, merging, and evolution.

> [!note]
> For a more scalable and robust file ingestion experience, Databricks recommends that SQL users use streaming tables. For more information, see [Streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables).

> [!warning]
> `COPY INTO` respects the workspace setting for deletion vectors. If enabled, deletion vectors are enabled on the target table when `COPY INTO` runs on a SQL warehouse or compute running Databricks Runtime 14.0 or above. After deletion vectors are enabled, they block queries against a table in Databricks Runtime 11.3 LTS and below. See [Deletion vectors in Databricks](https://docs.databricks.com/aws/en/tables/features/deletion-vectors) and [Auto-enable deletion vectors](https://docs.databricks.com/aws/en/admin/workspace-settings/deletion-vectors).

## Prerequisites   ^[dbxdoc-get-started-using-copy-into-to-load-data#s1]

An account administrator must follow the steps in [Configure data access for ingestion](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/configure-data-access) to configure access to data in cloud object storage before users can load data using `COPY INTO`.

## Load data into a schemaless Delta Lake table   ^[dbxdoc-get-started-using-copy-into-to-load-data#s2]

In Databricks Runtime 11.3 LTS and above, you can create empty placeholder Delta tables so that the schema is inferred during a `COPY INTO` command by setting `mergeSchema` to `true` in `COPY_OPTIONS`. The following example uses the [Wanderbricks](https://docs.databricks.com/aws/en/discover/wanderbricks-dataset) data set. Replace `<catalog>`, `<schema>`, and `<volume>` with a catalog, schema, and volume where you have `CREATE TABLE` permissions.

**SQL**

```sql
CREATE TABLE IF NOT EXISTS <catalog>.<schema>.booking_updates_schemaless;

COPY INTO <catalog>.<schema>.booking_updates_schemaless
FROM '/Volumes/<catalog>/<schema>/<volume>/wanderbricks/booking_updates'
FILEFORMAT = JSON
FORMAT_OPTIONS ('mergeSchema' = 'true', 'multiLine' = 'true')
COPY_OPTIONS ('mergeSchema' = 'true');
```

**Python**

```python
table_name = '<catalog>.<schema>.booking_updates_schemaless'
source_data = '/Volumes/<catalog>/<schema>/<volume>/wanderbricks/booking_updates'
source_format = 'JSON'

spark.sql("CREATE TABLE IF NOT EXISTS " + table_name)

spark.sql("COPY INTO " + table_name + \
  " FROM '" + source_data + "'" + \
  " FILEFORMAT = " + source_format + \
  " FORMAT_OPTIONS ('mergeSchema' = 'true', 'multiLine' = 'true')" + \
  " COPY_OPTIONS ('mergeSchema' = 'true')"
)
```

**R**

```r
library(SparkR)
sparkR.session()

table_name = "<catalog>.<schema>.booking_updates_schemaless"
source_data = "/Volumes/<catalog>/<schema>/<volume>/wanderbricks/booking_updates"
source_format = "JSON"

sql(paste("CREATE TABLE IF NOT EXISTS ", table_name, sep = ""))

sql(paste("COPY INTO ", table_name,
  " FROM '", source_data, "'",
  " FILEFORMAT = ", source_format,
  " FORMAT_OPTIONS ('mergeSchema' = 'true', 'multiLine' = 'true')",
  " COPY_OPTIONS ('mergeSchema' = 'true')",
  sep = ""
))
```

**Scala**

```scala
val table_name = "<catalog>.<schema>.booking_updates_schemaless"
val source_data = "/Volumes/<catalog>/<schema>/<volume>/wanderbricks/booking_updates"
val source_format = "JSON"

spark.sql("CREATE TABLE IF NOT EXISTS " + table_name)

spark.sql("COPY INTO " + table_name +
  " FROM '" + source_data + "'" +
  " FILEFORMAT = " + source_format +
  " FORMAT_OPTIONS ('mergeSchema' = 'true', 'multiLine' = 'true')" +
  " COPY_OPTIONS ('mergeSchema' = 'true')"
)
```

This SQL statement is idempotent. This means that you can schedule it to run repeatedly, and it will only load new data into your Delta table.

> [!note]
> The empty Delta table is not usable outside `COPY INTO`. `INSERT INTO` and `MERGE INTO` are not supported to write data into schemaless Delta tables. After data is inserted into the table with `COPY INTO`, the table becomes queryable.

See [Create target tables for `COPY INTO`](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/examples#target-table).

## Set schema and load data into a Delta Lake table   ^[dbxdoc-get-started-using-copy-into-to-load-data#s3]

The following example creates a Delta table and uses the `COPY INTO` SQL command to load sample data from the [Wanderbricks](https://docs.databricks.com/aws/en/discover/wanderbricks-dataset) data set into the table. The source files are JSON files stored in a Unity Catalog volume. You can run the example Python, R, Scala, or SQL code from a notebook attached to a Databricks cluster. You can also run the SQL code from a query associated with a SQL warehouse in Databricks SQL. Replace `<catalog>`, `<schema>`, and `<volume>` with a catalog, schema, and volume where you have `CREATE TABLE` permissions.

**SQL**

```sql
DROP TABLE IF EXISTS <catalog>.<schema>.booking_updates_upload;

CREATE TABLE <catalog>.<schema>.booking_updates_upload (
  booking_id BIGINT,
  user_id BIGINT,
  status STRING,
  total_amount DOUBLE
);

COPY INTO <catalog>.<schema>.booking_updates_upload
FROM '/Volumes/<catalog>/<schema>/<volume>/wanderbricks/booking_updates'
FILEFORMAT = JSON
FORMAT_OPTIONS ('multiLine' = 'true');

SELECT * FROM <catalog>.<schema>.booking_updates_upload;
```

**Python**

```python
table_name = '<catalog>.<schema>.booking_updates_upload'
source_data = '/Volumes/<catalog>/<schema>/<volume>/wanderbricks/booking_updates'
source_format = 'JSON'

spark.sql("DROP TABLE IF EXISTS " + table_name)

spark.sql("CREATE TABLE " + table_name + " (" \
  "booking_id BIGINT, " + \
  "user_id BIGINT, " + \
  "status STRING, " + \
  "total_amount DOUBLE)"
)

spark.sql("COPY INTO " + table_name + \
  " FROM '" + source_data + "'" + \
  " FILEFORMAT = " + source_format + \
  " FORMAT_OPTIONS ('multiLine' = 'true')"
)

booking_updates_upload_data = spark.sql("SELECT * FROM " + table_name)

display(booking_updates_upload_data)
```

**R**

```r
library(SparkR)
sparkR.session()

table_name = "<catalog>.<schema>.booking_updates_upload"
source_data = "/Volumes/<catalog>/<schema>/<volume>/wanderbricks/booking_updates"
source_format = "JSON"

sql(paste("DROP TABLE IF EXISTS ", table_name, sep = ""))

sql(paste("CREATE TABLE ", table_name, " (",
  "booking_id BIGINT, ",
  "user_id BIGINT, ",
  "status STRING, ",
  "total_amount DOUBLE)",
  sep = ""
))

sql(paste("COPY INTO ", table_name,
  " FROM '", source_data, "'",
  " FILEFORMAT = ", source_format,
  " FORMAT_OPTIONS ('multiLine' = 'true')",
  sep = ""
))

booking_updates_upload_data = tableToDF(table_name)

display(booking_updates_upload_data)
```

**Scala**

```scala
val table_name = "<catalog>.<schema>.booking_updates_upload"
val source_data = "/Volumes/<catalog>/<schema>/<volume>/wanderbricks/booking_updates"
val source_format = "JSON"

spark.sql("DROP TABLE IF EXISTS " + table_name)

spark.sql("CREATE TABLE " + table_name + " (" +
  "booking_id BIGINT, " +
  "user_id BIGINT, " +
  "status STRING, " +
  "total_amount DOUBLE)"
)

spark.sql("COPY INTO " + table_name +
  " FROM '" + source_data + "'" +
  " FILEFORMAT = " + source_format +
  " FORMAT_OPTIONS ('multiLine' = 'true')"
)

val booking_updates_upload_data = spark.table(table_name)

display(booking_updates_upload_data)
```

To clean up, run the following code to delete the example table.

**SQL**

```sql
DROP TABLE <catalog>.<schema>.booking_updates_upload
```

**Python**

```python
spark.sql("DROP TABLE " + table_name)
```

**R**

```r
sql(paste("DROP TABLE ", table_name, sep = ""))
```

**Scala**

```scala
spark.sql("DROP TABLE " + table_name)
```

## Clean up metadata files   ^[dbxdoc-get-started-using-copy-into-to-load-data#s4]

You can run [VACUUM](https://docs.databricks.com/aws/en/sql/language-manual/delta-vacuum) to clean up unreferenced metadata files created by `COPY INTO` in Databricks Runtime 15.2 and above.

## Additional resources   ^[dbxdoc-get-started-using-copy-into-to-load-data#s5]

- [Load data using COPY INTO with Unity Catalog volumes or external locations](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/unity-catalog)
- [Common data loading patterns using `COPY INTO`](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/examples).
- Databricks Runtime 7.x and above: [`COPY INTO`](https://docs.databricks.com/aws/en/sql/language-manual/delta-copy-into)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-streaming-tables]] — trang gốc có link tới trang *Streaming tables*
- [[dbx-common-data-loading-patterns-using-copy-into]] — trang gốc có link tới trang *Common data loading patterns using COPY INTO*
- [[dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations]] — trang gốc có link tới trang *Load data using COPY INTO with Unity Catalog volumes or external locations*
- [[dbx-copy-into]] — trang gốc có link tới trang *COPY INTO*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-get-started-using-copy-into-to-load-data]] (silver) — https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into
