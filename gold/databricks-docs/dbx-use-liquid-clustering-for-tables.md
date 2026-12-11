---
topic: databricks-docs
sources: [dbxdoc-use-liquid-clustering-for-tables#s0-s43]
updated: 2026-11-30
---

# Use liquid clustering for tables

Trang tài liệu chính thức Databricks (AWS): Liquid clustering replaces partitioning and Z-order for Delta Lake and managed Apache Iceberg tables, simplifying data layout and optimizing query performance. You can redefine clustering keys without rewriting existing data. Bài giữ nguyên nội dung gốc (tiếng Anh) của 44 mục, gồm 53 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Liquid Clustering và predictive optimization" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-use-liquid-clustering-for-tables#s0]

Liquid clustering is a data layout optimization technique that replaces table partitioning and `ZORDER`. It simplifies table management and optimizes query performance by automatically organizing data based on clustering keys.

Unlike traditional partitioning, you can redefine clustering keys without rewriting existing data. This allows your data layout to evolve alongside changing analytic needs. Liquid clustering applies to both streaming tables and materialized views.

> [!important]
> Liquid clustering is generally available for Delta Lake tables with Databricks Runtime 15.4 LTS and above, and for managed Apache Iceberg tables in Databricks Runtime 16.4 LTS and above. Databricks recommends using the latest Databricks Runtime for the best performance.
> 
> Managed Apache Iceberg v3 tables also support deletion vectors, row tracking, row-level concurrency, and automatic liquid clustering. These capabilities require Databricks Runtime 18.0 and above. See [Use Apache Iceberg v3 features](https://docs.databricks.com/aws/en/iceberg/iceberg-v3).

## When to use liquid clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s1]

Databricks recommends liquid clustering for all new tables, including streaming tables and materialized views. The following scenarios particularly benefit from clustering:

- Queries that filter on high cardinality columns.
- Tables with heavy data skew.
- Fast growing tables that require maintenance and tuning effort.
- Tables with concurrent write requirements.
- Tables with varied or changing access patterns.
- Tables where a typical partition key might return results from too many or too few partitions.

> [!tip]
> If your queries frequently group or filter on one column, such as finding the latest date for each category, prioritize that column using [Prioritize clustering keys with hierarchical clustering](#hierarchical-clustering). Prioritizing a high-cardinality column can reduce clustering effectiveness for your other clustering keys, so review the tradeoffs before applying it.

## Enable liquid clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s2]

You can enable liquid clustering on an existing unpartitioned table or during table creation. Clustering is not compatible with partitioning or `ZORDER`. Databricks recommends allowing the platform to manage all layout and optimization operations for data in your table. After enabling liquid clustering, run `OPTIMIZE` jobs to incrementally cluster data. See [How to trigger clustering](#optimize).

### Create tables with clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s3]

To enable liquid clustering, add the `CLUSTER BY` phrase to a table creation statement, as in the examples below. In Databricks Runtime 14.3 LTS and above, you can use DataFrame APIs and DeltaTable API in Python or Scala to enable liquid clustering for Delta Lake tables.

**SQL**

To create an empty table with clustering:

```sql
CREATE TABLE table1 (col0 INT, col1 STRING) CLUSTER BY (col0);
```

To create a table from existing data with clustering, `CLUSTER BY` must appear after the table name, not in the `SELECT` clause:

```sql
CREATE TABLE table2 CLUSTER BY (col0)
AS SELECT * FROM table1;
```

To copy a table structure including its clustering configuration:

```sql
CREATE TABLE table3 LIKE table1;
```

**Python**

To create an empty table with clustering using the `DeltaTable` API:

```python
(DeltaTable.create()
  .tableName("table1")
  .addColumn("col0", dataType = "INT")
  .addColumn("col1", dataType = "STRING")
  .clusterBy("col0")
  .execute())
```

To create a table from an existing DataFrame:

```python
df = spark.read.table("table1")
df.write.clusterBy("col0").saveAsTable("table2")
```

To create a table using the `DataFrameWriterV2` API (available in Databricks Runtime 14.2 and above):

```python
df = spark.read.table("table1")
df.writeTo("table1").using("delta").clusterBy("col0").create()
```

**Scala**

To create an empty table with clustering using the `DeltaTable` API:

```scala
DeltaTable.create()
  .tableName("table1")
  .addColumn("col0", dataType = "INT")
  .addColumn("col1", dataType = "STRING")
  .clusterBy("col0")
  .execute()
```

To create a table from an existing DataFrame:

```scala
val df = spark.read.table("table1")
df.write.clusterBy("col0").saveAsTable("table2")
```

To create a table using the `DataFrameWriterV2` API (available in Databricks Runtime 14.2 and above):

```scala
val df = spark.read.table("table1")
df.writeTo("table1").using("delta").clusterBy("col0").create()
```

> [!important]
> You can specify clustering keys when creating a Delta Lake table, but not change them when appending data. To change the keys with `DataFrameWriter`, overwrite the entire table using `saveAsTable()` with `overwriteSchema` set to `true`. With `DataFrameWriterV2`, use `replace()` or `createOrReplace()` without setting `overwriteSchema`.
> 
> When overwriting with `saveAsTable()` without schema replacement, the table keeps its existing clustering if you omit clustering options. On a manually clustered table, passing different clustering keys without schema replacement fails with `DELTA_CLUSTERING_COLUMNS_MISMATCH`.
> 
> To change clustering keys on an existing table while appending data, use SQL `ALTER TABLE` commands to modify the clustering configuration separately from your data write operations. See [Change clustering keys](#change-clustering-keys).

In Databricks Runtime 16.4 LTS and above, you can create tables with liquid clustering enabled using Structured Streaming writes, as in the following examples:

**SQL**

```sql
CREATE TABLE table1 (
  col0 STRING,
  col1 DATE,
  col2 BIGINT
)
CLUSTER BY (col0, col1);
```

**Python**

```python
(spark.readStream.table("source_table")
  .writeStream
  .clusterBy("column_name")
  .option("checkpointLocation", checkpointPath)
  .toTable("target_table")
)
```

**Scala**

```scala
spark.readStream.table("source_table")
  .writeStream
  .clusterBy("column_name")
  .option("checkpointLocation", checkpointPath)
  .toTable("target_table")
```

> [!warning]
> Delta Lake tables with liquid clustering enabled use Delta writer version 7 and reader version 3. Delta clients that don't support these protocols cannot read these tables. You can't downgrade table protocol versions. See [Delta Lake feature compatibility and protocols](https://docs.databricks.com/aws/en/tables/features/feature-compatibility).
> 
> To override default feature enablement, such as deletion vectors, see [Override default feature enablement (optional)](#override).

### Enable on existing tables   ^[dbxdoc-use-liquid-clustering-for-tables#s4]

To enable liquid clustering on an existing unpartitioned Delta Lake table, do the following:

```sql
ALTER TABLE <table_name>
CLUSTER BY (<clustering_columns>)
```

For managed Apache Iceberg tables, consider the following:

- For tables with the v2 spec, you must explicitly turn off deletion vectors and row tracking when enabling liquid clustering on an existing table.
- For tables with the v3 spec, turning off these features is not required because deletion vectors and row tracking are supported. See [Use Apache Iceberg v3 features](https://docs.databricks.com/aws/en/iceberg/iceberg-v3).

> [!note]
> The default behavior does not apply clustering to previously written data. To force reclustering, use `OPTIMIZE <table_name> FULL` or `OPTIMIZE <table_name> FULL WHERE <predicate>`. See [Force reclustering](#optimize-full).

### Convert a partitioned table to liquid clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s5]

In Databricks Runtime 18.1 and above, to convert an existing partitioned Delta Lake table to liquid clustering, use `REPLACE PARTITIONED BY WITH CLUSTER BY` in an `ALTER TABLE` statement. Conversion minimizes reader and writer downtime and supports both external and managed tables. After conversion, the table supports reads with Databricks Runtime 13.3 LTS and above.

> [!note]
> For managed Iceberg tables, conversion is not necessary because these tables use partition definitions as liquid clustering keys. Running the conversion command raises an error.

The benefits of converting partitioned tables to liquid clustering include:

- Performance improvements for tables that suffer from poor data-skipping or over-partitioning.
- Automatic performance improvements, using `CLUSTER BY AUTO`, for tables with frequently changing query patterns.
- Clustering columns are flexible and simple to alter, whereas partitioning is rigid and difficult to alter.
- Reduced write conflicts because tables with liquid clustering allow for row-level concurrency. See [Row-level concurrency](https://docs.databricks.com/aws/en/optimizations/isolation/row-level-concurrency).

#### Syntax   ^[dbxdoc-use-liquid-clustering-for-tables#s6]

```sql
ALTER TABLE <table_name>
REPLACE PARTITIONED BY WITH CLUSTER BY [( <clustering_columns> ) | AUTO]
```

The `CLUSTER BY` clause supports the following options:

- **`( <clustering_columns> )`**: Specifies new clustering columns. Databricks recommends keeping the new clustering columns similar to the original partition columns. Using very different columns triggers a large reclustering operation on the first `OPTIMIZE` run.
- **`AUTO`**: Uses the current partition columns as the initial clustering columns and lets predictive optimization adapt over time. Only available for Unity Catalog managed tables. See [Automatic liquid clustering](#auto-liquid).
- **No options specified**: Uses the current partition columns as the new clustering columns.

For guidance on choosing clustering keys when migrating from partitioned tables, see [Migrating from partitioning or Z-order](#migrating-from-partitioning-or-z-order).

#### Examples   ^[dbxdoc-use-liquid-clustering-for-tables#s7]

To cluster on different columns than the original partitions, such as for a table partitioned on `(year, month, day)`, do the following:

```sql
ALTER TABLE t1 REPLACE PARTITIONED BY WITH CLUSTER BY (day, id);
OPTIMIZE t1;
```

> [!note]
> To benefit from altering clustering columns, you must run `OPTIMIZE`.

To use automatic liquid clustering and start with the current partition columns, do the following:

```sql
ALTER TABLE t2 REPLACE PARTITIONED BY WITH CLUSTER BY AUTO;
```

To keep the current partition columns as clustering columns, do the following:

```sql
ALTER TABLE t3 REPLACE PARTITIONED BY WITH CLUSTER BY;
```

#### Handle concurrent reads and writes during conversion   ^[dbxdoc-use-liquid-clustering-for-tables#s8]

After conversion, Databricks Runtime 13.3 LTS and above is supported for reads and writes. Databricks recommends Databricks Runtime 15.4 LTS and above for workloads that read or write to the table during conversion.

See the following table for how to handle concurrent read and write workloads during conversion:

| Workload type | Reads during conversion | Writes during conversion |
| --- | --- | --- |
| Batch | No downtime. All Databricks Runtime versions can read the table during conversion. | No downtime on Databricks Runtime 15.4 and above. For Databricks Runtime 15.3 and below, Databricks recommends that you pause workloads before converting and then restart workloads after the conversion completes. |
| Streaming | **With schema tracking**: Restart the stream to resume without losing any commits. The stream might need a couple of restarts. **Without schema tracking**: The stream raises an exception. Restart with a new checkpoint location and start version. Commits aren't lost. If the table had column mapping enabled before conversion, the stream treats the conversion as a schema change. | Restart the stream without losing any commits. |

#### Verify or revert a conversion   ^[dbxdoc-use-liquid-clustering-for-tables#s9]

To verify that a conversion was successful, run `DESCRIBE EXTENDED` to see the new clustering columns. Run `DESCRIBE HISTORY` to see a series of `REORG` operations, an `UPGRADE PROTOCOL` operation, and a `REPLACE PARTITIONED BY WITH CLUSTER BY` operation.

To revert changes, either recreate the table with CTAS, or restore the table using table versions.

**Recreate the table with CTAS**

Recreate the table with CTAS to preserve data changes made after conversion. This approach rewrites the entire table and doesn't preserve all table metadata. To recreate the table, use a `CREATE TABLE AS SELECT` (CTAS) statement:

```sql
ALTER TABLE my_table UNSET TBLPROPERTIES ('delta.liquid.hierarchicalClusteringColumns');
ALTER TABLE my_table CLUSTER BY NONE;
CREATE OR REPLACE TABLE my_table PARTITIONED BY (<partition_columns>) AS SELECT * FROM my_table;
```

**Restore the table**

Restore the table to preserve its state before the conversion to liquid clustering and avoid a full rewrite. This approach discards all data and metadata changes made after the version you restore. To restore, follow these steps:

1. Use `DESCRIBE HISTORY` to identify the version to restore to.
	```sql
	DESCRIBE HISTORY my_table
	```
2. Verify that the version is readable and its data files have not been removed by `VACUUM`:
	```sql
	SELECT * FROM my_table VERSION AS OF <version_before_conversion> LIMIT 10;
	```
3. To revert the conversion, run the following:
	```sql
	ALTER TABLE my_table UNSET TBLPROPERTIES ('delta.liquid.hierarchicalClusteringColumns');
	ALTER TABLE my_table CLUSTER BY NONE;
	TRUNCATE TABLE my_table;
	RESTORE TABLE my_table TO VERSION AS OF <version_before_conversion>;
	```
	> [!warning]
	> This approach restores the full table state and discards all later changes, including writes, schema changes, table properties, and protocol changes. Preserve writes and plan to reapply metadata changes. Stop writes before rollback and keep them stopped until the restore finishes. Run `RESTORE` immediately after `TRUNCATE` so that the truncated files are not removed by `VACUUM`. Downstream streaming workloads might experience poor performance after the restore.

#### Convert a table partitioned by a timestamp column   ^[dbxdoc-use-liquid-clustering-for-tables#s10]

To convert a table (`t1`) that is partitioned by a timestamp column (`timestamp_col`) and use the timestamp column as a clustering key, you must set additional configurations:

```sql
SET spark.databricks.delta.liquidConversion.statsGeneration.enabled = false;
ALTER TABLE t1 REPLACE PARTITIONED BY WITH CLUSTER BY (timestamp_col, id);
ANALYZE TABLE t1 COMPUTE DELTA STATISTICS;
```

If you try to convert a timestamp partition column to a clustering column without these configurations, the command raises an error:

```
ALTER TABLE REPLACE PARTITIONED BY WITH CLUSTER BY cannot auto-generate stats on table with column event_ts due to unsupported type: timestamp. Disable stats auto-generation by setting 'spark.databricks.delta.liquidConversion.statsGeneration.enabled' to 'false' and retry the command again. SQLSTATE: 42000
```

#### Conversion limitations   ^[dbxdoc-use-liquid-clustering-for-tables#s11]

The following limitations apply to the `REPLACE PARTITIONED BY WITH CLUSTER BY` conversion command:

- Streaming tables and materialized views created in Lakeflow pipelines are not supported. To use liquid clustering, you must update the pipeline definition to use `CLUSTER BY` instead of `PARTITIONED BY`.
- Tables that use Delta Sharing with partition filtering are not supported. For information on partition filtering for Delta Sharing, see [Specify table partitions to share](https://docs.databricks.com/aws/en/opensharing/create-share#partitions).

### Remove clustering keys   ^[dbxdoc-use-liquid-clustering-for-tables#s12]

To remove clustering keys, use the following syntax:

```sql
ALTER TABLE table_name CLUSTER BY NONE;
```

## Choose clustering keys   ^[dbxdoc-use-liquid-clustering-for-tables#s13]

Choose clustering keys based on the columns most commonly used in query filters. The right keys significantly improve data skipping and query performance.

> [!tip]
> Databricks recommends using automatic liquid clustering to intelligently select clustering keys based on your query patterns. See [Automatic liquid clustering](#auto-liquid).

### Key selection guidelines   ^[dbxdoc-use-liquid-clustering-for-tables#s14]

When you manually specify clustering keys, choose columns based on the columns most frequently used in query filters. You can define clustering keys in any order. If two columns are highly correlated, you only need to include one of them as a clustering key.

To prioritize clustering on some columns before others, use [hierarchical clustering](#hierarchical-clustering).

You can specify **up to four clustering keys**. For smaller tables (less than 10 TB), using more clustering keys can degrade performance when filtering on a single column. For example, filtering with four keys performs worse than filtering with two keys. However, as table size increases, this performance difference becomes negligible for single-column queries.

Clustering keys must be columns that have statistics collected. By default, Delta Lake tables collect statistics for the first 32 columns. See [Specify statistics columns](https://docs.databricks.com/aws/en/tables/data-skipping#stats-cols).

### Supported data types   ^[dbxdoc-use-liquid-clustering-for-tables#s15]

Clustering supports these data types for clustering keys:

- Date
- Timestamp
- TimestampNTZ (Databricks Runtime 14.3 LTS and above)
- String
- Integer, Long, Short, Byte
- Float, Double, Decimal

You can cluster by a `StructField` using dot notation, such as `CLUSTER BY (struct_col.field)`. Nested struct fields are supported to any depth, such as `CLUSTER BY (struct_col.nested.field)`. The field's data type must be one of the supported types in the preceding list.

You can't cluster by any of the following:

- Complex types, such as `StructType`, `MapType`, or `ArrayType`
- `MapType` and `ArrayType` elements, such as `map_col['key']`, `array_col[0]`, or `map_col.key`.

### Migrating from partitioning or Z-order   ^[dbxdoc-use-liquid-clustering-for-tables#s16]

> [!important]
> Databricks recommends that you use the automatic conversion with `REPLACE PARTITIONED BY WITH CLUSTER BY` command. See [Convert a partitioned table to liquid clustering](#convert-partitioned).

If you're converting an existing table, consider the following recommendations:

| Current data optimization technique | Recommendation for clustering keys |
| --- | --- |
| Hive-style partitioning | Use partition columns as clustering keys. |
| Z-order indexing | Use the `ZORDER BY` columns as clustering keys. |
| Hive-style partitioning and Z-order | Use both partition columns and `ZORDER BY` columns as clustering keys. |
| Generated columns to reduce cardinality (for example, date for a timestamp) | Use the original column as a clustering key, and don't create a generated column. |

## Prioritize clustering keys with hierarchical clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s17]

Available in Databricks Runtime 17.1 and above, use hierarchical clustering with `OPTIMIZE` to improve data skipping by prioritizing some clustering keys over others. For example, if you previously partitioned a table by `event_date` and used `ZORDER` on `customer_id`, prioritize `event_date` and set `customer_id` as a standard clustering key.

### How hierarchical clustering works   ^[dbxdoc-use-liquid-clustering-for-tables#s18]

Hierarchical clustering organizes data by the highest-priority column first, then by each subsequent column in the order you specify. Any remaining clustering keys are standard clustering keys. When you set hierarchical clustering manually, predictive optimization respects the configuration and does not override it.

To configure hierarchical clustering, set the `delta.liquid.hierarchicalClusteringColumns` table property. Every column in the property must also be a clustering key. **The order of columns in the property matters:** the first column has the highest priority.

Hierarchical clustering might improve data skipping for queries that frequently filter on the prioritized columns. Specify columns with low cardinality to maximize data skipping. For multiple hierarchical clustering keys, order them from lower cardinality to higher cardinality.

> [!warning]
> Databricks recommends keeping high-cardinality columns as standard clustering keys rather than hierarchical clustering keys. High-cardinality hierarchical clustering keys can reduce clustering effectiveness for lower-priority clustering keys and reduce query performance.

### Create a table   ^[dbxdoc-use-liquid-clustering-for-tables#s19]

The following example creates a table with four clustering keys. Hierarchical clustering first organizes data by `event_date`, and then by `store_id`. The `customer_id` and `product_id` columns are standard clustering keys.

```sql
CREATE TABLE events (
  event_date DATE,
  store_id BIGINT,
  customer_id BIGINT,
  product_id BIGINT
)
CLUSTER BY (event_date, store_id, customer_id, product_id)
TBLPROPERTIES (
  'delta.liquid.hierarchicalClusteringColumns' = 'event_date,store_id'
);
```

After you write data to the table, `OPTIMIZE` clusters the new data using the specified hierarchy. See [How to trigger clustering](#optimize).

### Configure an existing table   ^[dbxdoc-use-liquid-clustering-for-tables#s20]

On an existing clustered table, use `ALTER TABLE`, and then run `OPTIMIZE FULL` to recluster all existing data using the specified hierarchy:

```sql
ALTER TABLE events SET TBLPROPERTIES (
  'delta.liquid.hierarchicalClusteringColumns' = 'event_date,store_id'
);

OPTIMIZE events FULL;
```

### Convert a partitioned table   ^[dbxdoc-use-liquid-clustering-for-tables#s21]

When you [convert a partitioned table to liquid clustering](#convert-partitioned), the partition columns are set as the new hierarchical clustering keys. For example, if a table is partitioned by `(p1, p2)`, the following command converts the table to liquid clustering and uses `p1` and `p2` as hierarchical clustering keys and `c1` and `c2` as standard clustering keys:

```sql
ALTER TABLE table_name
REPLACE PARTITIONED BY WITH CLUSTER BY (p1, p2, c1, c2);
```

You don't need to set the `delta.liquid.hierarchicalClusteringColumns` table property after conversion.

### Revert to standard clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s22]

To revert to standard clustering, unset the table property:

```sql
ALTER TABLE events UNSET TBLPROPERTIES (
  'delta.liquid.hierarchicalClusteringColumns'
);
```

## Automatic liquid clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s23]

In Databricks Runtime 15.4 LTS and above, you can enable automatic liquid clustering for Unity Catalog managed Delta Lake tables. For Unity Catalog managed Apache Iceberg v3 tables, automatic liquid clustering requires Databricks Runtime 18.0 and above. Automatic liquid clustering allows Databricks to intelligently choose clustering keys to optimize query performance, using the `CLUSTER BY AUTO` clause.

> [!note]
> Automatic liquid clustering is also supported for materialized views and streaming tables, including Lakeflow pipelines and standalone pipelines. Specify `CLUSTER BY AUTO` in your pipeline or SQL definition.

### How automatic liquid clustering works   ^[dbxdoc-use-liquid-clustering-for-tables#s24]

Automatic liquid clustering requires predictive optimization for automatic key selection and clustering operations, and runs asynchronously. See [Predictive optimization for Unity Catalog managed tables](https://docs.databricks.com/aws/en/optimizations/predictive-optimization).

Automatic liquid clustering applies intelligent optimizations based on your usage patterns:

- **Analyzes query workload**: Databricks analyzes the table's historical query workload and identifies the best candidate columns for clustering.
- **Adapts to changes**: If your query patterns or data distributions change over time, automatic liquid clustering selects new keys to optimize performance.
- **Cost-aware selection**: Databricks changes clustering keys only when the predicted cost savings from data skipping improvements outweigh the data clustering cost.

Automatic liquid clustering might not select keys for the following reasons:

- The table is too small to benefit from liquid clustering.
- The table already has an effective clustering scheme, either from previous manual keys or natural insertion order that matches query patterns.
- The table doesn't have frequent queries.
- You aren't using Databricks Runtime 15.4 LTS or above.

> [!tip]
> To see why predictive optimization skipped clustering key selection for a specific table, check the **History** tab in Catalog Explorer. To view the skip reason, click the `AUTO LIQUID` row with the *Not applied* label in the **Operation** column. See [Use the history tab in Catalog Explorer](https://docs.databricks.com/aws/en/optimizations/predictive-optimization#use-the-history-tab-in-catalog-explorer).

You can apply automatic liquid clustering for all Unity Catalog managed tables, regardless of data and query characteristics. The heuristics decide whether it's cost-beneficial to select clustering keys.

### Databricks Runtime version compatibility   ^[dbxdoc-use-liquid-clustering-for-tables#s25]

You can read or write tables with automatic clustering enabled from all Databricks Runtime versions that support liquid clustering. However, intelligent key selection relies on metadata introduced in Databricks Runtime 15.4 LTS.

Use Databricks Runtime 15.4 LTS or above to ensure that automatically selected keys benefit all of your workloads and that these workloads are considered when selecting new keys.

### Enable or turn off automatic liquid clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s26]

**SQL**

To create a table with automatic liquid clustering:

```sql
CREATE OR REPLACE TABLE table1 (column01 int, column02 string) CLUSTER BY AUTO;
```

To enable automatic liquid clustering on an existing table, including tables with manually specified keys:

```sql
ALTER TABLE table1 CLUSTER BY AUTO;
```

To set initial clustering column hints for key selection, set the clustering keys and then turn on automatic clustering:

```sql
ALTER TABLE table1 CLUSTER BY (c1, c2);
ALTER TABLE table1 CLUSTER BY AUTO;
```

Alternatively, use the Python API to set hints in a single operation.

To turn off automatic liquid clustering:

```sql
ALTER TABLE table1 CLUSTER BY NONE;
```

To turn off automatic liquid clustering and specify clustering columns:

```sql
ALTER TABLE table1 CLUSTER BY (column01, column02);
```

If an existing table has automatic liquid clustering enabled, running `CREATE OR REPLACE table_name` without `CLUSTER BY AUTO` turns off automatic clustering and does not preserve clustering columns. To preserve automatic liquid clustering and any previously selected columns, include `CLUSTER BY AUTO` in the replace statement. With `CLUSTER BY AUTO`, predictive optimization uses the historical query workload for the table to identify the best clustering keys.

**Python**

The Python API is available in Databricks Runtime 16.4 LTS and above. To change automatic clustering without rewriting the table's data, use SQL.

To create a table with automatic liquid clustering using `DataFrameWriter`:

```python
df = spark.read.table("table1")
df.write
  .format("delta")
  .option("clusterByAuto", "true")
  .saveAsTable(...)
```

To set initial clustering column hints for key selection using `DataFrameWriter`:

```python
df.write
  .format("delta")
  .clusterBy("clusteringColumn1", "clusteringColumn2")
  .option("clusterByAuto", "true")
  .saveAsTable(...)
```

To create a table with automatic liquid clustering using `DataFrameWriterV2`:

```python
df.writeTo(...).using("delta")
  .option("clusterByAuto", "true")
  .create()
```

To set initial clustering column hints for key selection using `DataFrameWriterV2`:

```python
df.writeTo(...).using("delta")
  .clusterBy("clusteringColumn1", "clusteringColumn2")
  .option("clusterByAuto", "true")
  .create()
```

To enable automatic liquid clustering on an existing Delta Lake table with `DataFrameWriter`, or to keep it when you overwrite a table that already uses it, overwrite the entire table using `saveAsTable()` with `overwriteSchema` and `clusterByAuto` set to `true`:

```python
df = spark.read.table("source_table")
(df.write
  .format("delta")
  .mode("overwrite")
  .option("overwriteSchema", "true")
  .option("clusterByAuto", "true")
  .saveAsTable("table1"))
```

With `saveAsTable()`, a full-table overwrite with `overwriteSchema` set to `true` turns off automatic clustering and clears the keys if you omit both `clusterByAuto` and `.clusterBy()`.

With `DataFrameWriterV2`, to enable automatic clustering on an existing Delta Lake table, set `clusterByAuto` to `true` and call `replace()` or `createOrReplace()`.

To create a streaming table with automatic liquid clustering:

```python
spark.readStream.table("source_table")
  .writeStream
  .option("clusterByAuto", "true")
  .option("checkpointLocation", checkpointPath)
  .toTable("target_table")
```

To set initial clustering column hints for key selection in a streaming table:

```python
spark.readStream.table("source_table")
  .writeStream
  .clusterBy("column1", "column2")
  .option("clusterByAuto", "true")
  .option("checkpointLocation", checkpointPath)
  .toTable("target_table")
```

When you use `.clusterBy` for cluster key selection hints together with `.option('clusterByAuto', 'true')`, the behavior is as follows:

- If this sets automatic liquid clustering for the first time, the clustering columns are set to the specified columns in `.clusterBy`.
- If this is an existing table with automatic liquid clustering enabled, a `.clusterBy` hint is accepted only once. For example, the columns specified by `.clusterBy` are only set if the table doesn't have clustering columns set.

> [!important]
> For Delta Lake tables, append mode doesn't change the automatic clustering setting. With `saveAsTable()`, setting `clusterByAuto` to `true` on a table that doesn't have automatic clustering fails with `DELTA_CLUSTER_BY_AUTO_MISMATCH` in append mode or when overwriting without schema replacement. For overwrites without schema replacement or clustering options, see [Create tables with clustering](#create-clustered-table).
> 
> To change automatic clustering separately from an append, use SQL `ALTER TABLE`.

### Check if automatic clustering is enabled   ^[dbxdoc-use-liquid-clustering-for-tables#s27]

To check if a table has automatic liquid clustering enabled, use [`DESCRIBE TABLE`](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-describe-table) or [`SHOW TBLPROPERTIES`](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-show-tblproperties).

If automatic liquid clustering is enabled, the `clusterByAuto` property is set to `true`. The `clusteringColumns` property shows the current clustering columns that were automatically or manually selected.

### Limitations   ^[dbxdoc-use-liquid-clustering-for-tables#s28]

Automatic liquid clustering isn't available for managed Apache Iceberg v2 tables. It is supported for managed Apache Iceberg v3 tables in Databricks Runtime 18.0 and above.

## Write data to a clustered table   ^[dbxdoc-use-liquid-clustering-for-tables#s29]

To write to a clustered Delta Lake table, you must use a Delta writer client that supports all Delta write protocol table features used by liquid clustering. To write to a clustered Iceberg table, you can use Unity Catalog's Iceberg REST Catalog API. On Databricks, you must use Databricks Runtime 13.3 LTS and above.

### Operations that support clustering on write   ^[dbxdoc-use-liquid-clustering-for-tables#s30]

Operations that cluster on write include the following:

- `INSERT INTO` operations
- `CTAS` and `RTAS` statements
- `COPY INTO` from Parquet format
- `spark.write.mode("append")`

### Size thresholds for clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s31]

Clustering on write only triggers when data in the transaction meets a size threshold. These thresholds vary by the number of clustering columns and are lower for Unity Catalog managed tables than other Delta Lake tables.

| Number of clustering columns | Threshold size for Unity Catalog managed tables | Threshold size for other Delta Lake tables |
| --- | --- | --- |
| 1 | 64 MB | 256 MB |
| 2 | 256 MB | 1 GB |
| 3 | 512 MB | 2 GB |
| 4 | 1 GB | 4 GB |

Because not all operations apply liquid clustering, Databricks recommends frequently running `OPTIMIZE` to ensure that all data is efficiently clustered.

### Streaming workloads   ^[dbxdoc-use-liquid-clustering-for-tables#s32]

Structured Streaming workloads support clustering on write when you set the Spark config `spark.databricks.delta.liquid.eagerClustering.streaming.enabled` to `true`. Clustering for these workloads only triggers if at least one of the last five streaming updates exceeds a size threshold from the table above.

## How to trigger clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s33]

Predictive optimization automatically runs OPTIMIZE commands for enabled tables. See [Predictive optimization for Unity Catalog managed tables](https://docs.databricks.com/aws/en/optimizations/predictive-optimization). When using Predictive optimization, Databricks recommends disabling any scheduled OPTIMIZE jobs.

To trigger clustering, you must use Databricks Runtime 13.3 LTS or above. Databricks recommends Databricks Runtime 17.3 LTS and above for faster OPTIMIZE performance on large tables. Use the `OPTIMIZE` command on your table:

```sql
OPTIMIZE table_name;
```

Liquid clustering is **incremental**, meaning that `OPTIMIZE` only rewrites data as necessary to accommodate data that needs clustering. `OPTIMIZE` does not rewrite data files with clustering keys that don't match the data being clustered. See [Force reclustering](#optimize-full).

If you aren't using predictive optimization, Databricks recommends scheduling regular `OPTIMIZE` jobs to cluster data. For tables experiencing many updates or inserts, Databricks recommends scheduling an `OPTIMIZE` job every one or two hours. Because liquid clustering is incremental, most `OPTIMIZE` jobs for clustered tables run quickly.

## Force reclustering   ^[dbxdoc-use-liquid-clustering-for-tables#s34]

In Databricks Runtime 16.0 and above, you can force reclustering of existing records in a table with the following syntax:

```sql
OPTIMIZE table_name FULL;
```

> [!important]
> Running `OPTIMIZE <table_name> FULL` reclusters all existing data as necessary. For large tables that have not previously been clustered on the specified keys, this operation might take hours.

Run **`OPTIMIZE <table_name> FULL`** when you enable clustering for the first time or change clustering keys. `OPTIMIZE <table_name> FULL` may rewrite files that are not clustered or that were clustered with different clustering keys. It does not rewrite files that are already clustered with the current clustering keys, no matter which operation clustered them. For example, files clustered by an earlier `OPTIMIZE` run or by [predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization) are not rewritten.

If the clustering keys have not changed since the data was clustered, `OPTIMIZE <table_name> FULL` runs the same as `OPTIMIZE`. In this scenario, `OPTIMIZE` uses an incremental approach and only rewrites files that are not clustered.

### Partial recluster   ^[dbxdoc-use-liquid-clustering-for-tables#s35]

In Databricks Runtime 18.1 and above, you can force reclustering for a subset of records using `OPTIMIZE <table_name> FULL WHERE <predicate>`. A file is included if any part of its range overlaps with the predicate. As with `OPTIMIZE <table_name> FULL`, included files that are already clustered with the current clustering keys are not rewritten. See [Parameters](https://docs.databricks.com/aws/en/sql/language-manual/delta-optimize#params).

```sql
OPTIMIZE events FULL WHERE event_date >= '2025-01-01';
```

Managed Apache Iceberg tables that use liquid clustering also support `OPTIMIZE <table_name> FULL` and `OPTIMIZE <table_name> FULL WHERE <predicate>`. See [Optimize managed Iceberg tables](https://docs.databricks.com/aws/en/iceberg/#optimize).

## Read data from a clustered table   ^[dbxdoc-use-liquid-clustering-for-tables#s36]

You can read data in a clustered Delta Lake table using any Delta Lake client that supports reading deletion vectors. Using the Iceberg REST Catalog API, you can read data in a clustered Iceberg table. Liquid clustering improves query performance through automatic data skipping when filtering on clustering keys.

```sql
SELECT * FROM table_name WHERE cluster_key_column_name = "some_value";
```

## Manage clustering keys   ^[dbxdoc-use-liquid-clustering-for-tables#s37]

### See how a table is clustered   ^[dbxdoc-use-liquid-clustering-for-tables#s38]

You can use `DESCRIBE` commands to see the clustering keys for a table, as in the following examples:

```sql
DESCRIBE TABLE table_name;

DESCRIBE DETAIL table_name;
```

### Change clustering keys   ^[dbxdoc-use-liquid-clustering-for-tables#s39]

You can change clustering keys for a table at any time by running an `ALTER TABLE` command, as in the following example:

```sql
ALTER TABLE table_name CLUSTER BY (new_column1, new_column2);
```

When you change clustering keys, subsequent `OPTIMIZE` and write operations use the new clustering approach, but existing data is not rewritten. To rewrite existing data with the updated clustering keys, see [Force reclustering](#optimize-full).

You can also turn off clustering by setting the keys to `NONE`, as in the following example:

```sql
ALTER TABLE table_name CLUSTER BY NONE;
```

Setting cluster keys to `NONE` does not rewrite clustered data, but prevents future `OPTIMIZE` operations from using clustering keys.

## Use liquid clustering from an external engine   ^[dbxdoc-use-liquid-clustering-for-tables#s40]

You can enable liquid clustering on managed Iceberg tables from external Iceberg engines. To enable liquid clustering, specify partition columns when creating a table. Unity Catalog interprets the partitions as clustering keys. For example, run the command below in OSS Spark:

```sql
CREATE OR REPLACE TABLE main.schema.icebergTable
PARTITIONED BY c1;
```

To turn off liquid clustering:

```sql
ALTER TABLE main.schema.icebergTable DROP PARTITION FIELD c2;
```

To change clustering keys using Iceberg partition evolution:

```sql
ALTER TABLE main.schema.icebergTable ADD PARTITION FIELD c2;
```

If you specify a partition using a bucket transform, Unity Catalog drops the expression and uses the column as a clustering key:

```sql
CREATE OR REPLACE TABLE main.schema.icebergTable
PARTITIONED BY (bucket(c1, 10));
```

## Compatibility for tables with liquid clustering   ^[dbxdoc-use-liquid-clustering-for-tables#s41]

Liquid clustering uses Delta Lake table features that require specific Databricks Runtime versions for reading and writing. Tables created with liquid clustering in Databricks Runtime 14.3 LTS and above use checkpoint V2 by default. You can read and write tables with checkpoint V2 in Databricks Runtime 13.3 LTS and above. See [Checkpoint V2](https://docs.databricks.com/aws/en/tables/features/checkpoint-v2).

To support readers using Databricks Runtime 12.2 LTS to 13.2, disable checkpoint V2 and downgrade the table protocol. See [Downgrade to classic](https://docs.databricks.com/aws/en/tables/features/checkpoint-v2#downgrade).

## Override default feature enablement (optional)   ^[dbxdoc-use-liquid-clustering-for-tables#s42]

You can override default Delta Lake table feature enablement during liquid clustering enablement. This prevents upgrades of the reader and writer protocols associated with those table features. You must have an existing table to complete the following steps:

1. Use `ALTER TABLE` to set the table property that turns off one or more features. For example, to turn off deletion vectors run the following:
	```sql
	ALTER TABLE table_name SET TBLPROPERTIES ('delta.enableDeletionVectors' = false);
	```
2. Enable liquid clustering on the table by running the following:
	```sql
	ALTER TABLE <table_name>
	CLUSTER BY (<clustering_columns>)
	```

The following table has information on the Delta features you can override and how enablement affects compatibility with Databricks Runtime versions:

| Delta feature | Runtime compatibility | Property to override enablement | Effects on liquid clustering if turned off |
| --- | --- | --- | --- |
| Deletion vectors | Reads and writes require Databricks Runtime 12.2 LTS and above. | `'delta.enableDeletionVectors' = false` | Turning off deletion vectors also turns off row-level concurrency, making transactions and clustering operations more likely to conflict. See [Row-level concurrency](https://docs.databricks.com/aws/en/optimizations/isolation/row-level-concurrency).  `DELETE`, `MERGE`, and `UPDATE` commands might run slower. |
| Row tracking | Writes require Databricks Runtime 13.3 LTS and above. Can be read from any Databricks Runtime version. | `'delta.enableRowTracking' = false` | Turning off row tracking also turns off row-level concurrency, making transactions and clustering operations more likely to conflict. See [Row-level concurrency](https://docs.databricks.com/aws/en/optimizations/isolation/row-level-concurrency). |
| Checkpoint V2 | Reads and writes require Databricks Runtime 13.3 LTS and above. | `'delta.checkpointPolicy' = 'classic'` | No effect on liquid clustering behavior. See [Checkpoint V2](https://docs.databricks.com/aws/en/tables/features/checkpoint-v2). |

## Limitations (2)   ^[dbxdoc-use-liquid-clustering-for-tables#s43]

- **Databricks Runtime 15.1 and below**: Clustering on write does not support source queries that include filters, joins, or aggregations.
- **Databricks Runtime 15.4 LTS and below**: You cannot create a table with liquid clustering enabled using a Structured Streaming write. You can use Structured Streaming to write data to an existing table with liquid clustering enabled.
- **Apache Iceberg v2**: Row-level concurrency isn't supported on managed Apache Iceberg v2 tables because deletion vectors and row tracking aren't supported.
	- Row-level concurrency is supported on managed Apache Iceberg v3 tables because the v3 spec supports deletion vectors and row tracking. See [Use Apache Iceberg v3 features](https://docs.databricks.com/aws/en/iceberg/iceberg-v3).

## Liên kết
- [[#Enable liquid clustering]] **DETAILS** → [[#Create tables with clustering]] — mục con *Create tables with clustering*
- [[#Enable liquid clustering]] **DETAILS** → [[#Enable on existing tables]] — mục con *Enable on existing tables*
- [[#Enable liquid clustering]] **DETAILS** → [[#Convert a partitioned table to liquid clustering]] — mục con *Convert a partitioned table to liquid clustering*
- [[#Enable liquid clustering]] **DETAILS** → [[#Remove clustering keys]] — mục con *Remove clustering keys*
- [[#Convert a partitioned table to liquid clustering]] **DETAILS** → [[#Syntax]] — mục con *Syntax*
- [[#Convert a partitioned table to liquid clustering]] **DETAILS** → [[#Examples]] — mục con *Examples*
- [[#Convert a partitioned table to liquid clustering]] **DETAILS** → [[#Handle concurrent reads and writes during conversion]] — mục con *Handle concurrent reads and writes during conversion*
- [[#Convert a partitioned table to liquid clustering]] **DETAILS** → [[#Verify or revert a conversion]] — mục con *Verify or revert a conversion*
- [[#Convert a partitioned table to liquid clustering]] **DETAILS** → [[#Convert a table partitioned by a timestamp column]] — mục con *Convert a table partitioned by a timestamp column*
- [[#Convert a partitioned table to liquid clustering]] **DETAILS** → [[#Conversion limitations]] — mục con *Conversion limitations*
- [[#Choose clustering keys]] **DETAILS** → [[#Key selection guidelines]] — mục con *Key selection guidelines*
- [[#Choose clustering keys]] **DETAILS** → [[#Supported data types]] — mục con *Supported data types*
- [[#Choose clustering keys]] **DETAILS** → [[#Migrating from partitioning or Z-order]] — mục con *Migrating from partitioning or Z-order*
- [[#Prioritize clustering keys with hierarchical clustering]] **DETAILS** → [[#How hierarchical clustering works]] — mục con *How hierarchical clustering works*
- [[#Prioritize clustering keys with hierarchical clustering]] **DETAILS** → [[#Create a table]] — mục con *Create a table*
- [[#Prioritize clustering keys with hierarchical clustering]] **DETAILS** → [[#Configure an existing table]] — mục con *Configure an existing table*
- [[#Prioritize clustering keys with hierarchical clustering]] **DETAILS** → [[#Convert a partitioned table]] — mục con *Convert a partitioned table*
- [[#Prioritize clustering keys with hierarchical clustering]] **DETAILS** → [[#Revert to standard clustering]] — mục con *Revert to standard clustering*
- [[#Automatic liquid clustering]] **DETAILS** → [[#How automatic liquid clustering works]] — mục con *How automatic liquid clustering works*
- [[#Automatic liquid clustering]] **DETAILS** → [[#Databricks Runtime version compatibility]] — mục con *Databricks Runtime version compatibility*
- [[#Automatic liquid clustering]] **DETAILS** → [[#Enable or turn off automatic liquid clustering]] — mục con *Enable or turn off automatic liquid clustering*
- [[#Automatic liquid clustering]] **DETAILS** → [[#Check if automatic clustering is enabled]] — mục con *Check if automatic clustering is enabled*
- [[#Automatic liquid clustering]] **DETAILS** → [[#Limitations]] — mục con *Limitations*
- [[#Write data to a clustered table]] **DETAILS** → [[#Operations that support clustering on write]] — mục con *Operations that support clustering on write*
- [[#Write data to a clustered table]] **DETAILS** → [[#Size thresholds for clustering]] — mục con *Size thresholds for clustering*
- [[#Write data to a clustered table]] **DETAILS** → [[#Streaming workloads]] — mục con *Streaming workloads*
- [[#Force reclustering]] **DETAILS** → [[#Partial recluster]] — mục con *Partial recluster*
- [[#Manage clustering keys]] **DETAILS** → [[#See how a table is clustered]] — mục con *See how a table is clustered*
- [[#Manage clustering keys]] **DETAILS** → [[#Change clustering keys]] — mục con *Change clustering keys*

## Liên quan
- [[dbx-predictive-optimization-for-unity-catalog-managed-tables]] — trang gốc có link tới trang *Predictive optimization for Unity Catalog managed tables*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-use-liquid-clustering-for-tables]] (silver) — https://docs.databricks.com/aws/en/tables/clustering
