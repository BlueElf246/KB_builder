---
topic: databricks-docs
sources: [dbxdoc-work-with-table-history#s0-s16]
updated: 2026-11-30
---

# Work with table history

Trang tài liệu chính thức Databricks (AWS): Audit every write to a Delta Lake or Apache Iceberg table with DESCRIBE HISTORY, query earlier versions with time travel, and restore a table to a past state. Bài giữ nguyên nội dung gốc (tiếng Anh) của 17 mục, gồm 17 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-work-with-table-history#s0]

For Apache Iceberg and Delta Lake tables, each operation that modifies a table creates a new table version. Use history information to audit operations, roll back a table, or query a table at a specific point in time using time travel.

> [!note]
> Don't use table history as a long-term backup solution for data archival. Use only the past 7 days for time travel operations unless you have set both data and log retention configurations to a larger value.

## Retrieve table history   ^[dbxdoc-work-with-table-history#s1]

Run the `DESCRIBE HISTORY` command to retrieve information including the operations, user, and timestamp for each write to a table. The operations are returned in reverse chronological order.

For the columns that `DESCRIBE HISTORY` returns, the values in the `operationParameters` column, and the per-operation metrics in the `operationMetrics` column, see [Table history schema and operation metrics](https://docs.databricks.com/aws/en/tables/history-schema).

Table history retention is determined by the table setting `logRetentionDuration`, which is 30 days by default.

> [!note]
> Time travel and table history are controlled by different retention thresholds. See [Time travel](#time-travel).

```sql
DESCRIBE HISTORY table_name       -- get the full history of the table

DESCRIBE HISTORY table_name LIMIT 1  -- get the last operation only
```

For Spark SQL syntax details, see [DESCRIBE HISTORY](https://docs.databricks.com/aws/en/sql/language-manual/delta-describe-history).

For Scala, Java, and Python syntax details, see the [Delta Lake API documentation](https://docs.databricks.com/aws/en/delta/#delta-api).

[Catalog Explorer](https://docs.databricks.com/aws/en/catalog-explorer/) shows table history visually on the **History** tab.

## Identify the type of OPTIMIZE operation   ^[dbxdoc-work-with-table-history#s2]

Auto compaction, liquid clustering, and Z-ordering all appear in table history as `OPTIMIZE` operations. To determine which one ran, inspect the `operationParameters` column.

To classify every `OPTIMIZE` operation in a table's history, run the following:

```sql
SELECT
  version,
  timestamp,
  CASE
    WHEN operationParameters.clusterBy IS NOT NULL AND operationParameters.clusterBy <> '[]' THEN 'Liquid clustering'
    WHEN operationParameters.zOrderBy IS NOT NULL AND operationParameters.zOrderBy <> '[]' THEN 'Z-ordering'
    WHEN operationParameters.auto = 'true' THEN 'Auto compaction'
    ELSE 'Manual OPTIMIZE'
  END AS optimize_type,
  operationParameters.auto AS is_auto_compaction,
  operationParameters.clusterBy AS cluster_by,
  operationParameters.zOrderBy AS z_order_by,
  operationMetrics.numRemovedFiles AS files_compacted,
  operationMetrics.numAddedFiles AS files_added,
  operationMetrics.numRemovedBytes AS bytes_removed,
  operationMetrics.numAddedBytes AS bytes_added
FROM (DESCRIBE HISTORY table_name)
WHERE operation = 'OPTIMIZE'
ORDER BY version DESC;
```

The following sections describe each `operationParameters` value in detail. For definitions of the `operationMetrics` keys that the preceding query selects, see [Operation metrics](https://docs.databricks.com/aws/en/tables/history-schema#delta-history-metrics).

### Auto compaction   ^[dbxdoc-work-with-table-history#s3]

Auto compaction sets the `auto` parameter to `true`. Databricks triggers auto compaction automatically after a write. When `auto` is `false`, a user or scheduled job ran the `OPTIMIZE` command.

For example, an auto compaction operation shows the following:

```
operationParameters: {
  "auto": "true"
}
```

For more information about auto compaction, see [Auto compaction](https://docs.databricks.com/aws/en/tables/tune-file-size#auto-compact).

### Liquid clustering   ^[dbxdoc-work-with-table-history#s4]

Liquid clustering populates the `clusterBy` parameter with the clustering column names. An empty `clusterBy` array (`[]`) indicates file compaction only.

For example, an operation that clustered data by the `date` and `region` columns shows the following:

```
operationParameters: {
  "clusterBy": "[\"date\",\"region\"]"
}
```

For more information about liquid clustering, see [Use liquid clustering for tables](https://docs.databricks.com/aws/en/tables/clustering).

### Z-ordering   ^[dbxdoc-work-with-table-history#s5]

Z-ordering populates the `zOrderBy` parameter with the Z-order column names. An empty `zOrderBy` array (`[]`) indicates that the operation didn't apply Z-ordering.

For example, an operation that applied Z-ordering on the `date` column shows the following:

```
operationParameters: {
  "zOrderBy": "[\"date\"]"
}
```

### Operation scope   ^[dbxdoc-work-with-table-history#s6]

The `predicate` parameter indicates whether the operation ran on the full table or only part of it:

- An empty `predicate` array (`[]`) means the operation ran on the entire table.
- A populated `predicate` array means a targeted `OPTIMIZE table_name WHERE <partition_predicate>` command ran on only the partitions that match the predicate.

For example, an operation targeted at the partitions matching `year = 2024` shows the following:

```
operationParameters: {
  "predicate": "[\"'year = 2024\"]"
}
```

## Time travel   ^[dbxdoc-work-with-table-history#s7]

Time travel supports querying previous table versions based on [timestamp](#in-commit-timestamps) or table version (as recorded in the transaction log). You can use time travel for applications such as the following:

- Re-creating analyses, reports, or outputs, such as the output of a machine learning model. This might be useful for debugging or auditing, especially in regulated industries.
- Writing complex temporal queries.
- Fixing mistakes in your data.
- Providing snapshot isolation for a set of queries for fast changing tables.

> [!note]
> In Databricks Runtime 18.0 and above, time travel queries are blocked if they request a version older than the `deletedFileRetentionDuration` table property (default 7 days). For Unity Catalog managed tables, this applies to Databricks Runtime 12.2 LTS and above.

### Time travel syntax   ^[dbxdoc-work-with-table-history#s8]

You query a table with time travel by adding a clause after the table name specification.

- `timestamp_expression` can be any one of:
	- `'2018-10-18T22:15:12.013Z'`, that is, a string that can be cast to a timestamp
	- `cast('2018-10-18 13:36:32 CEST' as timestamp)`
	- `'2018-10-18'`, that is, a date string
	- `current_timestamp() - interval 12 hours`
	- `date_sub(current_date(), 1)`
	- Any other expression that is or can be cast to a timestamp
- `version` is a long value that can be obtained from the output of `DESCRIBE HISTORY table_spec`.

Neither `timestamp_expression` nor `version` can be subqueries.

Only date or timestamp strings are accepted. For example, `"2019-01-01"` and `"2019-01-01T00:00:00.000Z"`. See the following code for example syntax:

**SQL**

```sql
SELECT * FROM people10m TIMESTAMP AS OF '2018-10-18T22:15:12.013Z';
SELECT * FROM people10m VERSION AS OF 123;
```

**Python**

```python
df1 = spark.read.option("timestampAsOf", "2019-01-01").table("people10m")
df2 = spark.read.option("versionAsOf", 123).table("people10m")
```

You can also use the `@` syntax to specify the timestamp or version as part of the table name. The timestamp must be in `yyyyMMddHHmmssSSS` format. You can specify a version with `@v`. See the following code for example syntax:

**SQL**

```sql
-- Timestamp version
SELECT * FROM people10m@20190101000000000
-- Version number
SELECT * FROM people10m@v123
```

**Python**

```python
# Timestamp version
spark.read.table("people10m@20190101000000000")
# Version number
spark.read.table("people10m@v123")
```

### In-commit timestamps   ^[dbxdoc-work-with-table-history#s9]

In-commit timestamps record commit timestamps in the Delta Lake transaction log. After the feature turns on, the transaction log preserves the original time of each new commit when you copy or replicate commit files, so timestamp-based time travel queries resolve to the correct table version.

Without this feature, timestamp-based time travel uses each commit file's modification time, which can change when you copy or replicate the file.

Automatic upgrades enable in-commit timestamps on eligible Unity Catalog managed tables after verifying workload compatibility. See [Supported features](https://docs.databricks.com/aws/en/tables/automatic-upgrades#supported-features).

In Databricks Runtime 15.4 LTS and above, you can enable in-commit timestamps manually by setting the `delta.enableInCommitTimestamps` table property to `true`.

To remove the `inCommitTimestamp` table feature so that clients on Databricks Runtime 15.3 or below can write to the table, see [Supported table features](https://docs.databricks.com/aws/en/tables/features/drop-feature#features). If [catalog commits](https://docs.databricks.com/aws/en/tables/features/catalog-commits#disable) is enabled, drop `catalogManaged` first.

### Configure data retention for time travel queries   ^[dbxdoc-work-with-table-history#s10]

To query a previous table version, you must retain *both* the log and the data files for that version:

- Data files are deleted when `VACUUM` runs against a table.
- Log files are removed automatically after checkpointing table versions.

To increase the data retention threshold for tables, you must configure the following table properties, replacing `<format>` with either `delta` or `iceberg`:

- `<format>.logRetentionDuration = "interval <interval>"`: controls how long the history for a table is kept. The default is `interval 30 days`.
	- In Databricks Runtime 18.0 and above, `logRetentionDuration` must be greater than or equal to `deletedFileRetentionDuration`.
- `<format>.deletedFileRetentionDuration = "interval <interval>"`: determines the threshold `VACUUM` uses to remove data files no longer referenced in the current table version. The default is `interval 7 days`.

For example, to access 30 days of historical data, set `delta.deletedFileRetentionDuration = "interval 30 days"`, which matches the default setting for `delta.logRetentionDuration`.

> [!important]
> Increasing data retention threshold can cause your storage costs to go up, as more data files are maintained.

You can specify table properties during table creation or set them with an `ALTER TABLE` statement. See [Table properties reference](https://docs.databricks.com/aws/en/tables/table-properties).

### Time travel examples   ^[dbxdoc-work-with-table-history#s11]

To fix accidental deletes to a table for the user `111`:

```sql
INSERT INTO my_table
  SELECT * FROM my_table TIMESTAMP AS OF date_sub(current_date(), 1)
  WHERE userId = 111
```

To fix accidental incorrect updates to a table:

```sql
MERGE INTO my_table target
  USING my_table TIMESTAMP AS OF date_sub(current_date(), 1) source
  ON source.userId = target.userId
  WHEN MATCHED THEN UPDATE SET *
```

To query the number of new customers added over the last week:

```sql
SELECT
(
  SELECT count(distinct userId)
  FROM my_table
)
-
(
  SELECT count(distinct userId)
  FROM my_table TIMESTAMP AS OF date_sub(current_date(), 7)
) AS new_customers
```

## Transaction log checkpoints   ^[dbxdoc-work-with-table-history#s12]

The transaction log records table versions as JSON files within the transaction log directory alongside table data.

To optimize checkpoint querying, table versions are aggregated to Parquet checkpoint files, which improves performance by preventing the need to read all JSON versions of table history. Users don't need to interact with checkpoints directly.

Databricks optimizes checkpointing frequency for data size and workload. The checkpoint frequency is subject to change without notice.

## Restore a table to an earlier state   ^[dbxdoc-work-with-table-history#s13]

Use the `RESTORE` command to restore a table to a previous version or timestamp, including for these scenarios:

- You can restore an already restored table.
- You can restore a [cloned](https://docs.databricks.com/aws/en/tables/operations/clone) table.

Consider the following requirements:

- To restore a table, you must have `MODIFY` permission for the table.
- After data files are deleted, manually or by `VACUUM`, you can't restore a table to an older version that references those files. Restoring to this version partially is still possible if `spark.sql.files.ignoreMissingFiles` is set to `true`.
- To restore by timestamp, use the formats `yyyy-MM-dd HH:mm:ss` or `yyyy-MM-dd`.
```sql
RESTORE TABLE target_table TO VERSION AS OF <version>;
RESTORE TABLE target_table TO TIMESTAMP AS OF <timestamp>;
```

For syntax details, see [RESTORE](https://docs.databricks.com/aws/en/sql/language-manual/delta-restore).

### Streaming behavior   ^[dbxdoc-work-with-table-history#s14]

Restore is a data-changing operation and might result in duplicate data for downstream workloads. Log entries added by the `RESTORE` command contain [dataChange](https://github.com/delta-io/delta/blob/master/PROTOCOL.md#add-file-and-remove-file) set to true.

For downstream workloads, such as a [Structured streaming](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html) job that processes the updates to a table, the data change log entries added by the restore operation are considered new data updates, and processing them may result in duplicate data.

For example:

| Table version | Operation | Log updates | Records in data change log updates |
| --- | --- | --- | --- |
| 0 | `INSERT` | `AddFile(/path/to/file-1, dataChange = true)` | (name = Viktor, age = 29), (name = George, age = 55) |
| 1 | `INSERT` | `AddFile(/path/to/file-2, dataChange = true)` | (name = George, age = 39) |
| 2 | `OPTIMIZE` | `AddFile(/path/to/file-3, dataChange = false), RemoveFile(/path/to/file-1), RemoveFile(/path/to/file-2)` | No records. `OPTIMIZE` compaction does not change the data in the table. |
| 3 | `RESTORE(version=1)` | `RemoveFile(/path/to/file-3), AddFile(/path/to/file-1, dataChange = true), AddFile(/path/to/file-2, dataChange = true)` | (name = Viktor, age = 29), (name = George, age = 55), (name = George, age = 39) |

In the preceding example, the `RESTORE` command results in updates that were previously seen when reading the table version 0 and 1. If a streaming query reads this table again, then these files are considered as newly added data and are processed again.

### Restore metrics   ^[dbxdoc-work-with-table-history#s15]

After completing, `RESTORE` reports the following metrics as a single row DataFrame:

- `table_size_after_restore`: The size of the table after restoring.
- `num_of_files_after_restore`: The number of files in the table after restoring.
- `num_removed_files`: Number of files removed (logically deleted) from the table.
- `num_restored_files`: Number of files restored due to rolling back.
- `removed_files_size`: Total size in bytes of the files that are removed from the table.
- `restored_files_size`: Total size in bytes of the files that are restored.
	![[bronze/attachments/8eb044f8bb03f0829e9442b9e7c5b6c6_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/restore-metrics-9e4db0d85102a172c50c84a2cc605d87.png)

## Find the last commit version   ^[dbxdoc-work-with-table-history#s16]

To get the version number of the last commit written by the current `SparkSession` across all threads and all tables, query the SQL configuration `spark.databricks.<format>.lastCommitVersionInSession`. Replace `<format>` with either `delta` or `iceberg`, depending on your table's format.

For example:

**SQL**

```sql
SET spark.databricks.delta.lastCommitVersionInSession
```

**Python**

```python
spark.conf.get("spark.databricks.delta.lastCommitVersionInSession")
```

**Scala**

```scala
spark.conf.get("spark.databricks.delta.lastCommitVersionInSession")
```

If no commits have been made by the `SparkSession`, querying the key returns an empty value.

> [!note]
> If you share the same `SparkSession` across multiple threads, it's similar to sharing a variable across multiple threads. You might encounter race conditions for concurrent updates to the configuration value.

## Liên kết
- [[#Identify the type of OPTIMIZE operation]] **DETAILS** → [[#Auto compaction]] — mục con *Auto compaction*
- [[#Identify the type of OPTIMIZE operation]] **DETAILS** → [[#Liquid clustering]] — mục con *Liquid clustering*
- [[#Identify the type of OPTIMIZE operation]] **DETAILS** → [[#Z-ordering]] — mục con *Z-ordering*
- [[#Identify the type of OPTIMIZE operation]] **DETAILS** → [[#Operation scope]] — mục con *Operation scope*
- [[#Time travel]] **DETAILS** → [[#Time travel syntax]] — mục con *Time travel syntax*
- [[#Time travel]] **DETAILS** → [[#In-commit timestamps]] — mục con *In-commit timestamps*
- [[#Time travel]] **DETAILS** → [[#Configure data retention for time travel queries]] — mục con *Configure data retention for time travel queries*
- [[#Time travel]] **DETAILS** → [[#Time travel examples]] — mục con *Time travel examples*
- [[#Restore a table to an earlier state]] **DETAILS** → [[#Streaming behavior]] — mục con *Streaming behavior*
- [[#Restore a table to an earlier state]] **DETAILS** → [[#Restore metrics]] — mục con *Restore metrics*

## Liên quan
- [[dbx-what-is-delta-lake-in-databricks]] — trang gốc có link tới trang *What is Delta Lake in Databricks?*
- [[dbx-use-liquid-clustering-for-tables]] — trang gốc có link tới trang *Use liquid clustering for tables*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-work-with-table-history]] (silver) — https://docs.databricks.com/aws/en/tables/history
