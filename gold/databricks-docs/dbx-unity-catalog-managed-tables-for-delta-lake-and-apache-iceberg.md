---
topic: databricks-docs
sources: [dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#s0-s5]
updated: 2026-11-30
---

# Unity Catalog managed tables for Delta Lake and Apache Iceberg

Trang tài liệu chính thức Databricks (AWS): Unity Catalog managed tables are the default table type in Databricks, with automatic storage optimization, maintenance, and governed access for Delta Lake and Apache Iceberg clients. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 13 khối code. Thuộc phần *Governance and Security* (15%), mục tiêu "Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#s0]

Unity Catalog managed tables are the default and recommended table type in Databricks for Delta Lake and Apache Iceberg. Unity Catalog manages all read, write, storage, and optimization responsibilities. See [Convert external or foreign Delta Lake tables to Unity Catalog managed tables](https://docs.databricks.com/aws/en/tables/convert-to-managed).

Data files for managed tables are stored in the schema or catalog containing them. See [Specify a managed storage location in Unity Catalog](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/managed-storage).

Compared to [external](https://docs.databricks.com/aws/en/tables/external) and [foreign](https://docs.databricks.com/aws/en/tables/foreign) tables, managed tables cost less to store and query, maintain and optimize themselves automatically, and stay accessible to external clients through open APIs.

You can work with managed tables across all languages and products supported in Databricks. You need certain privileges to create, update, delete, or query managed tables. See [Manage privileges in Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/).

> [!note]
> This page only describes Unity Catalog managed tables. For managed tables in the legacy Hive metastore, see [Database objects in the legacy Hive metastore](https://docs.databricks.com/aws/en/database-objects/hive-metastore).

## Benefits of Unity Catalog managed tables   ^[dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#s1]

Unity Catalog managed tables optimize storage costs and query speeds, and allow interoperability with third-party tools for Delta Lake and Apache Iceberg. To simplify data management and performance, these managed tables use AI-powered technologies, such as file size compaction and intelligent statistics collection.

Managed tables support interoperability by allowing access from Delta Lake and Apache Iceberg clients. See [Access Databricks data using external systems](#ext-access).

The following features are unique to Unity Catalog managed tables, and aren't available for external tables and foreign tables:

| Feature | Benefits | Configuration |
| --- | --- | --- |
| [Catalog commits](https://docs.databricks.com/aws/en/tables/features/catalog-commits) | Enables [multi-statement transactions](https://docs.databricks.com/aws/en/transactions/) across tables, faster query planning, enforceable schema and constraint changes, and safe writes from external engines. | Turned off by default, except that [automatic upgrades](https://docs.databricks.com/aws/en/tables/automatic-upgrades) can turn it on for new tables in new schemas. To turn on, set the `delta.feature.catalogManaged` table property. See [Enable catalog commits](https://docs.databricks.com/aws/en/tables/features/catalog-commits#enable-cmc). |
| [Predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization) | Automatically optimizes data layout and compute using AI, without manual maintenance operations. Databricks recommends enabling predictive optimization for all managed tables to reduce storage and compute costs. | Enabled by default. To configure, see [Enable predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization#enable). |
| [Multi-statement transactions](https://docs.databricks.com/aws/en/transactions/) | Run multiple SQL statements across one or more tables as a single atomic commit with ACID guarantees. All changes succeed together or roll back together. Use for [stored procedures](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-procedure) and [SQL scripting](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-scripting). | Turned off by default. To choose a transaction mode, see [Transaction modes](https://docs.databricks.com/aws/en/transactions/transaction-modes). |
| [Automatic liquid clustering](https://docs.databricks.com/aws/en/tables/clustering#auto-liquid) | For tables with [predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization), automatically selects and updates clustering keys as query patterns change to improve performance and lower costs. | Added by default to new tables through [automatic upgrades](https://docs.databricks.com/aws/en/tables/automatic-upgrades#supported-features). To configure, see [Enable liquid clustering](https://docs.databricks.com/aws/en/tables/clustering#enable). |
| Metadata caching | In-memory caching of transaction metadata improves query performance by minimizing requests to the transaction log stored in the cloud. | Enabled by default. Not configurable. |
| [Full-text search indexes](https://docs.databricks.com/aws/en/optimizations/full-text-search-indexes) | Accelerates substring and keyword lookups on text columns using the `search` and `isearch` functions. Databricks skips files that can't contain matching rows, reducing the amount of data scanned. | Turned off by default. Create with `CREATE SEARCH INDEX` on tables with [predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization). Predictive optimization keeps the index up to date.  *In [Beta](https://docs.databricks.com/aws/en/release-notes/release-types). Requires Databricks Runtime 18.3 and above.* |
| [Automatic file deletion after a `DROP TABLE` command](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-drop-table) | When you drop a managed table, Databricks deletes the data files in cloud storage after the recovery period expires (default 7 days), reducing storage costs. For external tables, you must manually delete the files from your storage bucket. | Enabled by default. You can configure the recovery period at the catalog or schema level. See [Drop a managed table](#drop-managed-table). |

## Access Databricks data using external systems   ^[dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#s2]

Managed tables support [interoperability](https://docs.databricks.com/aws/en/external-access/) by allowing access from Delta Lake and Apache Iceberg clients.

Through open APIs and credential vending, Unity Catalog enables external engines such as Trino, DuckDB, Apache Spark, Daft, and Iceberg REST catalog-integrated engines, such as Dremio, to access managed tables. For external clients that don't support open APIs, you can use [Compatibility Mode](https://docs.databricks.com/aws/en/external-access/compatibility-mode) to read managed tables using any Delta Lake or Apache Iceberg client. [OpenSharing](https://docs.databricks.com/aws/en/opensharing/), an open source protocol, enables secure, governed data sharing with external partners and platforms.

See [integrations](https://docs.databricks.com/aws/en/external-access/integrations) for a list of supported external engines, or check your engine's documentation if it's not included in this list.

The following open APIs allow external systems to access Unity Catalog managed tables:

- **Unity REST API**: Read, write, and create access for Delta Lake clients to managed Delta Lake tables. Delta-client writes to managed tables require [catalog commits](https://docs.databricks.com/aws/en/tables/features/catalog-commits).
- **Iceberg REST Catalog (IRC)**: Read, write, and create access for Apache Iceberg clients to managed tables using Apache Iceberg and read-only access to Delta Lake tables with Apache Iceberg reads enabled.

Both APIs support [credential vending](https://docs.databricks.com/aws/en/external-access/credential-vending), which provides temporary, scoped credentials that inherit the privileges of the requesting Databricks principal, maintaining governance and security controls.

[OpenSharing](https://docs.databricks.com/aws/en/opensharing/) is an open source protocol that allows secure and governed data access to external partners and platforms. You can use OpenSharing to grant partners temporary, read-only access.

All reads and writes to managed tables must use table names and catalog and schema names where they exist. For example, `catalog_name.schema_name.table_name`.

> [!warning]
> Path-based access to Unity Catalog managed tables isn't supported because it bypasses Unity Catalog access controls and prevents managed table features from working properly. To give external clients read access by path, use [Compatibility Mode](https://docs.databricks.com/aws/en/external-access/compatibility-mode), which creates a read-only copy of the table.
> 
> Depending on your Databricks Runtime or open source client version, path-based access might also cause data corruption or loss.

## Create a managed table   ^[dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#s3]

To create a managed table, you must have:

- `USE SCHEMA` on the table's parent schema.
- `USE CATALOG` on the table's parent catalog.
- `CREATE TABLE` on the table's parent schema.

Use the following syntax to create an empty managed table. Replace the placeholder values:

- `<catalog-name>`: The name of the catalog that will contain the table.
- `<schema-name>`: The schema's name containing the table.
- `<table-name>`: A name for the table.
- `<column-specification>`: Each column's name and data type.

**SQL**

```sql
-- Create a managed Delta table
CREATE TABLE <catalog-name>.<schema-name>.<table-name>
(
  <column-specification>
);

-- Create a managed table using Iceberg
CREATE TABLE <catalog-name>.<schema-name>.<table-name>
(
  <column-specification>
)
USING iceberg;
```

**Python**

Create a managed Delta Lake table using `saveAsTable()`:

```python
from pyspark.sql.types import StructType, StructField, StringType

schema = StructType([StructField("<column-name>", StringType())])

spark.createDataFrame([], schema).write \
  .saveAsTable("<catalog-name>.<schema-name>.<table-name>")
```

Alternatively, use the [`DeltaTableBuilder`](https://docs.delta.io/latest/api/python/spark/index.html) API for Delta-specific options like generated columns and table properties:

```python
from delta.tables import DeltaTable

DeltaTable.create(spark) \
  .tableName("<catalog-name>.<schema-name>.<table-name>") \
  .addColumn("<column-name>", "<data-type>") \
  .property("<key>", "<value>") \
  .execute()
```

Create a managed table using Apache Iceberg:

```python
from pyspark.sql.types import StructType, StructField, StringType

schema = StructType([StructField("<column-name>", StringType())])

spark.createDataFrame([], schema).write \
  .format("iceberg") \
  .saveAsTable("<catalog-name>.<schema-name>.<table-name>")
```

To maintain performance on reads and writes, Databricks periodically runs operations to optimize the metadata of managed tables using Apache Iceberg. This task is performed using serverless compute, which has `MODIFY` permissions on the table. This operation only writes to the table's metadata, and the compute only maintains permissions to the table for the duration of the job.

> [!note]
> To create an Apache Iceberg table, explicitly specify `USING iceberg`. Otherwise, Databricks creates a Delta Lake table by default.

You can create managed tables from query results or DataFrame write operations. The following articles demonstrate some of the many patterns you can use to create a managed table on Databricks:

- [CREATE TABLE \[USING\]](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-table-using)
- [CREATE TABLE LIKE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-table-like)
- [Create or modify a table using file upload](https://docs.databricks.com/aws/en/ingestion/create-or-modify-table)

To create a copy of an existing managed table, use clone. Managed Delta Lake tables support deep and shallow cloning. Managed tables using Apache Iceberg support only deep cloning. See [Clone a table on Databricks](https://docs.databricks.com/aws/en/tables/operations/clone) and [Clone a managed table that uses Iceberg](https://docs.databricks.com/aws/en/iceberg/clone).

## Drop a managed table   ^[dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#s4]

To drop a managed table, you must have:

- `MANAGE` on the table or you must be the table owner.
- `USE SCHEMA` on the table's parent schema.
- `USE CATALOG` on the table's parent catalog.

To drop a managed table, run the following command:

**SQL**

```sql
DROP TABLE IF EXISTS catalog_name.schema_name.table_name;
```

**Python**

```python
spark.sql("DROP TABLE IF EXISTS catalog_name.schema_name.table_name")
```

Alternatively, in Databricks Runtime 18.2 and above, use `spark.catalog.dropTable()`:

```python
spark.catalog.dropTable("catalog_name.schema_name.table_name", ifExists=True)
```

Unity Catalog supports the [UNDROP TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-undrop-table) command to recover accidentally dropped managed and external tables. By default, tables are recoverable for 7 days after being dropped. After the recovery period ends, an asynchronous purge process deletes the underlying data files of managed tables from your cloud tenant.

### Configure the recovery period   ^[dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#s5]

> [!preview]
> Configurable recovery period is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types).

You can configure how long dropped managed tables remain recoverable at the catalog or schema level. If recovery periods are set at both levels, the schema-level setting takes precedence for tables in that schema.

To configure the recovery period, you must have `MANAGE` privilege or ownership on the catalog or schema. This setting only applies to tables dropped after it is configured. It doesn't affect tables that were already dropped.

The recovery period can be 0 hours, which disables recovery, or 7 to 30 days. A longer period protects against accidental drops of critical data, while a shorter period deletes dropped data faster to save storage costs in ETL pipelines that frequently create and drop tables. When set to 0, dropped tables can't be recovered with `UNDROP`. An asynchronous purge process deletes the data files from cloud storage after the drop.

To set the recovery period, use `ALTER CATALOG` or `ALTER SCHEMA` with the `RETAIN DROPPED TO` clause:

**SQL**

```sql
-- Set a 30-day recovery period on a catalog
ALTER CATALOG my_catalog RETAIN DROPPED TO 30 DAYS;

-- Set a 7-day recovery period on a schema (overrides the catalog setting)
ALTER SCHEMA my_catalog.my_schema RETAIN DROPPED TO 7 DAYS;
```

**Python**

```python
spark.sql("ALTER CATALOG my_catalog RETAIN DROPPED TO 30 DAYS")
spark.sql("ALTER SCHEMA my_catalog.my_schema RETAIN DROPPED TO 7 DAYS")
```

You can also set the recovery period when creating a catalog or schema with the `RETAIN DROPPED FOR` clause:

**SQL**

```sql
CREATE CATALOG my_catalog RETAIN DROPPED FOR 30 DAYS;
CREATE SCHEMA my_catalog.my_schema RETAIN DROPPED FOR 7 DAYS;
```

**Python**

```python
spark.sql("CREATE CATALOG my_catalog RETAIN DROPPED FOR 30 DAYS")
spark.sql("CREATE SCHEMA my_catalog.my_schema RETAIN DROPPED FOR 7 DAYS")
```

To check the current recovery period, run `DESCRIBE EXTENDED`. The output includes a `Recovery Period Hours` row:

**SQL**

```sql
DESCRIBE CATALOG EXTENDED my_catalog;
DESCRIBE SCHEMA EXTENDED my_catalog.my_schema;
```

**Python**

```python
spark.sql("DESCRIBE CATALOG EXTENDED my_catalog").show()
spark.sql("DESCRIBE SCHEMA EXTENDED my_catalog.my_schema").show()
```

## Liên kết
- [[#Drop a managed table]] **DETAILS** → [[#Configure the recovery period]] — mục con *Configure the recovery period*

## Liên quan
- [[dbx-convert-external-or-foreign-delta-lake-tables-to-unity-catalog-managed-tables]] — trang gốc có link tới trang *Convert external or foreign Delta Lake tables to Unity Catalog managed tables*
- [[dbx-work-with-external-tables]] — trang gốc có link tới trang *Work with external tables*
- [[dbx-manage-privileges-in-unity-catalog]] — trang gốc có link tới trang *Manage privileges in Unity Catalog*
- [[dbx-predictive-optimization-for-unity-catalog-managed-tables]] — trang gốc có link tới trang *Predictive optimization for Unity Catalog managed tables*
- [[dbx-use-liquid-clustering-for-tables]] — trang gốc có link tới trang *Use liquid clustering for tables*
- [[dbx-create-or-modify-a-table-using-file-upload]] — trang gốc có link tới trang *Create or modify a table using file upload*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg]] (silver) — https://docs.databricks.com/aws/en/tables/managed
