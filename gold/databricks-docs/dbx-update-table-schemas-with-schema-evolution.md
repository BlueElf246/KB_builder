---
topic: databricks-docs
sources: [dbxdoc-update-table-schemas-with-schema-evolution#s0-s23]
updated: 2026-11-30
---

# Update table schemas with schema evolution

Trang tài liệu chính thức Databricks (AWS): Databricks supports explicit DDL and automatic schema evolution to add, rename, reorder, drop, or change columns in Delta Lake and Apache Iceberg tables. Bài giữ nguyên nội dung gốc (tiếng Anh) của 24 mục, gồm 36 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-update-table-schemas-with-schema-evolution#s0]

Tables support schema evolution, allowing modifications to table structure as data requirements change. The following types of changes are supported:

- Adding new columns at arbitrary positions
- Reordering existing columns
- Renaming existing columns
- Type widening existing columns, see [Widen types with automatic schema evolution](https://docs.databricks.com/aws/en/tables/features/type-widening#widen-types-with-automatic-schema-evolution)

Make these changes explicitly using DDL or implicitly using DML.

> [!important]
> Schema updates conflict with all concurrent write operations. Databricks recommends coordinating schema changes to avoid write conflicts.
> 
> Updating a table schema terminates any streams reading from that table. To continue processing, restart the stream using the methods described in [Production considerations for Structured Streaming](https://docs.databricks.com/aws/en/structured-streaming/production).

## Manual schema changes   ^[dbxdoc-update-table-schemas-with-schema-evolution#s1]

Use `ALTER TABLE` statements to explicitly change a table's schema without writing new data.

### Add columns   ^[dbxdoc-update-table-schemas-with-schema-evolution#s2]

Use `ALTER TABLE ... ADD COLUMNS` to add one or more columns to an existing table, optionally specifying position and a comment:

```sql
ALTER TABLE table_name ADD COLUMNS (col_name data_type [COMMENT col_comment] [FIRST|AFTER colA_name], ...)
```

By default, nullability is `true`.

To populate a new column for existing rows without rewriting unchanged columns, use Efficient Column Updates (Beta). See [Efficient column updates in Delta Lake](https://docs.databricks.com/aws/en/tables/features/efficient-column-updates).

#### Example: Add nested fields   ^[dbxdoc-update-table-schemas-with-schema-evolution#s3]

To add a column to a nested field, use:

```sql
ALTER TABLE table_name ADD COLUMNS (col_name.nested_col_name data_type [COMMENT col_comment] [FIRST|AFTER colA_name], ...)
```

For example, if you have a table with this schema:

```
- root
| - colA
| - colB
| +-field1
| +-field2
```

After running `ALTER TABLE boxes ADD COLUMNS (colB.nested STRING AFTER field1)`, the schema changes to:

```
- root
| - colA
| - colB
| +-field1
| +-nested
| +-field2
```

To add a field to a struct nested inside an `ARRAY` or `MAP`, use one of these special properties in the column path:

- `element` for the element of an `ARRAY`
- `key` for the key of a `MAP`
- `value` for the value of a `MAP`

For example, the following statements each add a `z` field to a struct nested inside `points`, depending on its type:

```sql
-- points is ARRAY<STRUCT<x: DOUBLE, y: DOUBLE>>
ALTER TABLE my_table ADD COLUMNS (points.element.z DOUBLE);

-- points is MAP<STRUCT<x: DOUBLE, y: DOUBLE>, BIGINT>
ALTER TABLE my_table ADD COLUMNS (points.key.z DOUBLE);

-- points is MAP<STRING, STRUCT<x: DOUBLE, y: DOUBLE>>
ALTER TABLE my_table ADD COLUMNS (points.value.z DOUBLE);
```

### Change column comments and ordering   ^[dbxdoc-update-table-schemas-with-schema-evolution#s4]

Use `ALTER TABLE ... ALTER COLUMN` to update a column's comment or reorder it relative to other columns:

```sql
ALTER TABLE table_name ALTER [COLUMN] col_name (COMMENT col_comment | FIRST | AFTER colA_name)
```

#### Example: Change nested fields   ^[dbxdoc-update-table-schemas-with-schema-evolution#s5]

To change a column in a nested field, use:

```sql
ALTER TABLE table_name ALTER [COLUMN] col_name.nested_col_name (COMMENT col_comment | FIRST | AFTER colA_name)
```

For example, if you have a table with this schema:

```
- root
| - colA
| - colB
| +-field1
| +-field2
```

After running `ALTER TABLE boxes ALTER COLUMN colB.field2 FIRST`, the schema changes to:

```
- root
| - colA
| - colB
| +-field2
| +-field1
```

### Replace columns   ^[dbxdoc-update-table-schemas-with-schema-evolution#s6]

Use `ALTER TABLE ... REPLACE COLUMNS` to redefine the full column list of a table, including adding, removing, reordering, or renaming columns in a single operation:

```sql
ALTER TABLE table_name REPLACE COLUMNS (col_name1 col_type1 [COMMENT col_comment1], ...)
```

#### Example: Replace nested fields   ^[dbxdoc-update-table-schemas-with-schema-evolution#s7]

For example, when running the following DDL:

```sql
ALTER TABLE boxes REPLACE COLUMNS (colC STRING, colB STRUCT<field2:STRING, nested:STRING, field1:STRING>, colA STRING)
```

If you have a table with this schema:

```
- root
| - colA
| - colB
| +-field1
| +-field2
```

The schema changes to:

```
- root
| - colC
| - colB
| +-field2
| +-nested
| +-field1
| - colA
```

### Rename columns   ^[dbxdoc-update-table-schemas-with-schema-evolution#s8]

To rename columns without rewriting any of the columns' existing data, you must enable column mapping for the table. See [Rename and drop columns with Delta Lake column mapping](https://docs.databricks.com/aws/en/tables/features/column-mapping).

To rename a column:

```sql
ALTER TABLE table_name RENAME COLUMN old_col_name TO new_col_name
```

#### Example: Rename nested fields   ^[dbxdoc-update-table-schemas-with-schema-evolution#s9]

To rename a nested field:

```sql
ALTER TABLE table_name RENAME COLUMN col_name.old_nested_field TO new_nested_field
```

For example, when you run the following command:

```sql
ALTER TABLE boxes RENAME COLUMN colB.field1 TO field001
```

If you have a table with this schema:

```
- root
| - colA
| - colB
| +-field1
| +-field2
```

The schema changes to:

```
- root
| - colA
| - colB
| +-field001
| +-field2
```

See [Rename and drop columns with Delta Lake column mapping](https://docs.databricks.com/aws/en/tables/features/column-mapping).

### Drop columns   ^[dbxdoc-update-table-schemas-with-schema-evolution#s10]

To drop columns as a metadata-only operation without rewriting any data files, you must enable column mapping for the table. See [Rename and drop columns with Delta Lake column mapping](https://docs.databricks.com/aws/en/tables/features/column-mapping).

> [!note]
> Dropping a column from metadata does not delete the underlying data for the column in files. To purge the dropped column data:
> 
> - Use [REORG TABLE](https://docs.databricks.com/aws/en/sql/language-manual/delta-reorg-table) to rewrite files.
> - Then use [VACUUM](https://docs.databricks.com/aws/en/sql/language-manual/delta-vacuum) to physically delete the files that contain the dropped column data.

To drop a column:

```sql
ALTER TABLE table_name DROP COLUMN col_name
```

To drop multiple columns:

```sql
ALTER TABLE table_name DROP COLUMNS (col_name_1, col_name_2)
```

### Change column type or name   ^[dbxdoc-update-table-schemas-with-schema-evolution#s11]

You can change a column's type or name or drop a column by rewriting the table. To do this, use the `overwriteSchema` option.

The following example shows changing a column type:

```python
(spark.read.table(...)
  .withColumn("birthDate", col("birthDate").cast("date"))
  .write
  .mode("overwrite")
  .option("overwriteSchema", "true")
  .saveAsTable(...)
)
```

The following example shows changing a column name:

```python
(spark.read.table(...)
  .withColumnRenamed("dateOfBirth", "birthDate")
  .write
  .mode("overwrite")
  .option("overwriteSchema", "true")
  .saveAsTable(...)
)
```

## Enable schema evolution   ^[dbxdoc-update-table-schemas-with-schema-evolution#s12]

Use `WITH SCHEMA EVOLUTION` or set `mergeSchema` to `true` to make schema changes based on the schema of the data you want to `INSERT` or `MERGE` into an existing table.

Enable schema evolution using one of the following methods:

- **[Use `INSERT WITH SCHEMA EVOLUTION` syntax](#insert-evo)** for `INSERT` statements.
- **[Use `MERGE WITH SCHEMA EVOLUTION` syntax](#merge-evo)** for with `MERGE` statements. Use either `WITH SCHEMA EVOLUTION` in the SQL syntax or `.withSchemaEvolution()` in the Databricks API.
- **[Set the `mergeSchema` option](#insert-option-write-evo)** for batch writes or streaming writes. Set `.option("mergeSchema", "true")` on individual write operations.
- **Set the Spark configuration (legacy):** Sets `spark.databricks.delta.schema.autoMerge.enabled` to `true` for the entire SparkSession.

Databricks recommends enabling schema evolution for each write operation using the `WITH SCHEMA EVOLUTION` syntax or the `mergeSchema` option rather than setting a Spark configuration.

When you use options or syntax to enable schema evolution in a write operation, this takes precedence over the Spark configuration.

### Enable schema evolution for writes to add new columns   ^[dbxdoc-update-table-schemas-with-schema-evolution#s13]

When schema evolution is enabled, columns that are present in the source query but missing from the target table are automatically added as part of a write transaction. See [Enable schema evolution](#enable-schema-evo).

Consider the following:

- Case is preserved when appending a new column.
- New columns are added to the end of the table schema.
- If the additional columns are in a struct, they are appended to the end of the struct in the target table.

#### INSERT with schema evolution using SQL   ^[dbxdoc-update-table-schemas-with-schema-evolution#s14]

In Databricks Runtime 18.1 and above, use the `WITH SCHEMA EVOLUTION` clause in `INSERT` statements to enable schema evolution:

```sql
INSERT WITH SCHEMA EVOLUTION INTO target_table
SELECT * FROM source_table
```

If the query on `source_table` returns columns that don't exist in the target table, those columns are automatically added to the `target_table` schema. Existing rows receive `NULL` values for the new columns.

The `WITH SCHEMA EVOLUTION` clause supports the `INSERT INTO`, `INSERT OVERWRITE`, and `INSERT INTO ... REPLACE` forms. The target must be a Delta Lake or Apache Iceberg table. Inserting into a Hive or other non-Delta table with this clause returns an error.

If you use Databricks Runtime 18.0 or below, enable schema evolution with the `mergeSchema` option instead. See [`INSERT` with schema evolution using DataFrame API](#insert-option-write-evo).

#### INSERT with schema evolution using DataFrame API   ^[dbxdoc-update-table-schemas-with-schema-evolution#s15]

The following example demonstrates using the `mergeSchema` option with a batch write operation:

**Python**

```python
(spark.read
  .table("source_table")
  .write
  .option("mergeSchema", "true")
  .mode("append")
  .saveAsTable("target_table")
)
```

**Scala**

```scala
spark.read
  .table("source_table")
  .write
  .option("mergeSchema", "true")
  .mode("append")
  .saveAsTable("target_table")
```

#### INSERT with schema evolution with Structured Streaming   ^[dbxdoc-update-table-schemas-with-schema-evolution#s16]

The following example demonstrates using the `mergeSchema` option with Auto Loader for Structured Streaming. See [What is Auto Loader?](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/).

```python
(spark.readStream
  .format("cloudFiles")
  .option("cloudFiles.format", "json")
  .option("cloudFiles.schemaLocation", "<path-to-schema-location>")
  .load("<path-to-source-data>")
  .writeStream
  .option("mergeSchema", "true")
  .option("checkpointLocation", "<path-to-checkpoint>")
  .trigger(availableNow=True)
  .toTable("table_name")
)
```

### Automatic schema evolution for merge   ^[dbxdoc-update-table-schemas-with-schema-evolution#s17]

For `MERGE`, schema evolution allows you to resolve schema mismatches between the target and source table. It handles the following two cases:

1. A column exists in the source table but not the target table, and is specified by name in an assignment of insert or update actions. Alternatively, an `UPDATE SET *` or `INSERT *` action is present.
	That column will be added to the target schema, and its values will be populated from the corresponding column in the source.
	- This only applies when the column name and structure in the merge source exactly match the target assignment.
	- The new column must be present in the source schema. Assigning the new column in the action clause doesn't define that column.
	These examples allow schema evolution:
	```sql
	-- The column newcol is present in the source but not in the target. It will be added to the target.
	UPDATE SET target.newcol = source.newcol
	-- The field newfield doesn't exist in struct column somestruct of the target. It will be added to that struct column.
	UPDATE SET target.somestruct.newfield = source.somestruct.newfield
	-- The column newcol is present in the source but not in the target.
	-- It will be added to the target.
	UPDATE SET target.newcol = source.newcol + 1
	-- Any columns and nested fields in the source that don't exist in target will be added to the target.
	UPDATE SET *
	INSERT *
	```
	These examples don't trigger schema evolution if the column `newcol` isn't present in the `source` schema:
	```sql
	UPDATE SET target.newcol = source.someothercol
	UPDATE SET target.newcol = source.x + source.y
	UPDATE SET target.newcol = source.output.newcol
	```
2. A column exists in the target table but not the source table.
	The target schema is not changed. These columns:
	- Are left unchanged for `UPDATE SET *`.
	- Are set to `NULL` for `INSERT *`.
	- Might still be explicitly modified if assigned in the action clause.
	For example:
	```sql
	UPDATE SET *  -- The target columns that are not in the source are left unchanged.
	INSERT *  -- The target columns that are not in the source are set to NULL.
	UPDATE SET target.onlyintarget = 5  -- The target column is explicitly updated.
	UPDATE SET target.onlyintarget = source.someothercol  -- The target column is explicitly updated from some other source column.
	```

You must manually enable automatic schema evolution. See [Enable schema evolution](#enable-schema-evo).

> [!note]
> In Databricks Runtime 11.3 LTS and below, only `INSERT *` or `UPDATE SET *` actions can be used for schema evolution with merge.
> 
> In Databricks Runtime 12.2 LTS and above, columns and struct fields present in the source table can be specified by name in insert or update actions.
> 
> In Databricks Runtime 13.3 LTS and above, you can use schema evolution with structs nested inside maps, such as `map<int, struct<a: int, b: int>>`.

#### MERGE with schema evolution using SQL, Python, and Scala   ^[dbxdoc-update-table-schemas-with-schema-evolution#s18]

In Databricks Runtime 15.4 LTS and above, you can specify schema evolution in a merge statement using SQL or table APIs:

**SQL**

```sql
MERGE WITH SCHEMA EVOLUTION INTO target
USING source
ON source.key = target.key
WHEN MATCHED THEN
  UPDATE SET *
WHEN NOT MATCHED THEN
  INSERT *
WHEN NOT MATCHED BY SOURCE THEN
  DELETE
```

**Python**

```python
from delta.tables import *

(targetTable
  .merge(sourceDF, "source.key = target.key")
  .withSchemaEvolution()
  .whenMatchedUpdateAll()
  .whenNotMatchedInsertAll()
  .whenNotMatchedBySourceDelete()
  .execute()
)
```

**Scala**

```scala
import io.delta.tables._

targetTable
  .merge(sourceDF, "source.key = target.key")
  .withSchemaEvolution()
  .whenMatched()
  .updateAll()
  .whenNotMatched()
  .insertAll()
  .whenNotMatchedBySource()
  .delete()
  .execute()
```

#### Example operations of MERGE with schema evolution   ^[dbxdoc-update-table-schemas-with-schema-evolution#s19]

Here are a few examples of the effects of `MERGE` operation with and without schema evolution.

| Columns | Query (in SQL) | Behavior without schema evolution (default) | Behavior with schema evolution |
| --- | --- | --- | --- |
| Target columns: `key, value`  Source columns: `key, value, new_value` | `MERGE INTO target_table t USING source_table s ON t.key = s.key WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED THEN INSERT *` | The table schema remains unchanged; only columns `key`, `value` are updated/inserted. | The table schema is changed to `(key, value, new_value)`. Existing records with matches are updated with the `value` and `new_value` in the source. New rows are inserted with the schema `(key, value, new_value)`. |
| Target columns: `key, old_value`  Source columns: `key, new_value` | `MERGE INTO target_table t USING source_table s ON t.key = s.key WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED THEN INSERT *` | `UPDATE` and `INSERT` actions throw an error because the target column `old_value` is not in the source. | The table schema is changed to `(key, old_value, new_value)`. Existing records with matches are updated with the `new_value` in the source leaving `old_value` unchanged. New records are inserted with the specified `key`, `new_value`, and `NULL` for the `old_value`. |
| Target columns: `key, old_value`  Source columns: `key, new_value` | `MERGE INTO target_table t USING source_table s ON t.key = s.key WHEN MATCHED THEN UPDATE SET new_value = s.new_value` | `UPDATE` throws an error because column `new_value` does not exist in the target table. | The table schema is changed to `(key, old_value, new_value)`. Existing records with matches are updated with the `new_value` in the source leaving `old_value` unchanged, and unmatched records have `NULL` entered for `new_value`. See note [(1)](#f1). |
| Target columns: `key, old_value`  Source columns: `key, new_value` | `MERGE INTO target_table t USING source_table s ON t.key = s.key WHEN NOT MATCHED THEN INSERT (key, new_value) VALUES (s.key, s.new_value)` | `INSERT` throws an error because column `new_value` does not exist in the target table. | The table schema is changed to `(key, old_value, new_value)`. New records are inserted with the specified `key`, `new_value`, and `NULL` for the `old_value`. Existing records have `NULL` entered for `new_value` leaving `old_value` unchanged. See note [(1)](#f1). |

**(1)** This behavior is available in Databricks Runtime 12.2 LTS and above; Databricks Runtime 11.3 LTS and below error in this condition.

### Exclude columns with merge   ^[dbxdoc-update-table-schemas-with-schema-evolution#s20]

In Databricks Runtime 12.2 LTS and above, you can use `EXCEPT` clauses in merge conditions to explicitly exclude columns. The behavior of the `EXCEPT` keyword varies depending on whether or not schema evolution is enabled.

When schema evolution is turned off, the `EXCEPT` keyword applies to the list of columns in the target table and allows excluding columns from `UPDATE` or `INSERT` actions. Excluded columns are set to `null`.

With schema evolution enabled, the `EXCEPT` keyword applies to the list of columns in the source table and allows excluding columns from schema evolution. A new column in the source, not present in the target table, isn't added to the target schema if it is listed in the `EXCEPT` clause. Excluded columns that are already present in the target are set to `null`.

#### Examples of EXCLUDE with MERGE   ^[dbxdoc-update-table-schemas-with-schema-evolution#s21]

The following examples demonstrate this syntax:

| Columns | Query (in SQL) | Behavior without schema evolution (default) | Behavior with schema evolution |
| --- | --- | --- | --- |
| Target columns: `id, title, last_updated`  Source columns: `id, title, review, last_updated` | `MERGE INTO target t USING source s ON t.id = s.id WHEN MATCHED THEN UPDATE SET last_updated = current_date() WHEN NOT MATCHED THEN INSERT * EXCEPT (last_updated)` | Matched rows are updated by setting the `last_updated` field to the current date. New rows are inserted using values for `id` and `title`. The excluded field `last_updated` is set to `null`. The field `review` is ignored because it is not in the target. | Matched rows are updated by setting the `last_updated` field to the current date. Schema is evolved to add the field `review`. New rows are inserted using all source fields except `last_updated` which is set to `null`. |
| Target columns: `id, title, last_updated`  Source columns: `id, title, review, internal_count` | `MERGE INTO target t USING source s ON t.id = s.id WHEN MATCHED THEN UPDATE SET last_updated = current_date() WHEN NOT MATCHED THEN INSERT * EXCEPT (last_updated, internal_count)` | `INSERT` throws an error because column `internal_count` does not exist in the target table. | Matched rows are updated by setting the `last_updated` field to the current date. The `review` field is added to the target table, but the `internal_count` field is ignored. New rows inserted have `last_updated` set to `null`. |

### Enable schema evolution with Spark configuration (legacy)   ^[dbxdoc-update-table-schemas-with-schema-evolution#s22]

You can set the Spark configuration `spark.databricks.delta.schema.autoMerge.enabled` to `true` to enable schema evolution for all write operations in the current SparkSession:

**Python**

```python
spark.conf.set("spark.databricks.delta.schema.autoMerge.enabled", True)
```

**Scala**

```scala
spark.conf.set("spark.databricks.delta.schema.autoMerge.enabled", true)
```

**SQL**

```sql
SET spark.databricks.delta.schema.autoMerge.enabled=true
```

> [!note]
> Databricks doesn't recommend this approach for production. Setting a session-wide configuration might lead to unintended schema changes across multiple operations and makes it harder to reason about which operations evolve the schema.
> 
> Instead, enable schema evolution for each write operation:
> 
> - For `INSERT` and batch/streaming writes, use [`.option("mergeSchema", "true")`](#insert-evo) or [`INSERT WITH SCHEMA EVOLUTION`](#insert-evo)
> - For `MERGE` statements, use [`MERGE WITH SCHEMA EVOLUTION`](#merge-evo)

When you use options or syntax to enable schema evolution in a write operation, this takes precedence over the Spark configuration.

## Replace table schema   ^[dbxdoc-update-table-schemas-with-schema-evolution#s23]

By default, overwriting the data in a table doesn't overwrite the schema. When overwriting a table using `mode("overwrite")` without `replaceWhere`, you might still want to overwrite the schema of the data being written.

To replace the schema and partitioning of the table, set the `overwriteSchema` option to `true`:

```python
df.write.option("overwriteSchema", "true")
```

> [!note]
> You cannot specify `overwriteSchema` as `true` when using dynamic partition overwrite. See [Dynamic partition overwrites with `partitionOverwriteMode` (legacy)](https://docs.databricks.com/aws/en/delta/selective-overwrite#dpo-mode).

## Liên kết
- [[#Manual schema changes]] **DETAILS** → [[#Add columns]] — mục con *Add columns*
- [[#Manual schema changes]] **DETAILS** → [[#Change column comments and ordering]] — mục con *Change column comments and ordering*
- [[#Manual schema changes]] **DETAILS** → [[#Replace columns]] — mục con *Replace columns*
- [[#Manual schema changes]] **DETAILS** → [[#Rename columns]] — mục con *Rename columns*
- [[#Manual schema changes]] **DETAILS** → [[#Drop columns]] — mục con *Drop columns*
- [[#Manual schema changes]] **DETAILS** → [[#Change column type or name]] — mục con *Change column type or name*
- [[#Add columns]] **DETAILS** → [[#Example: Add nested fields]] — mục con *Example: Add nested fields*
- [[#Change column comments and ordering]] **DETAILS** → [[#Example: Change nested fields]] — mục con *Example: Change nested fields*
- [[#Replace columns]] **DETAILS** → [[#Example: Replace nested fields]] — mục con *Example: Replace nested fields*
- [[#Rename columns]] **DETAILS** → [[#Example: Rename nested fields]] — mục con *Example: Rename nested fields*
- [[#Enable schema evolution]] **DETAILS** → [[#Enable schema evolution for writes to add new columns]] — mục con *Enable schema evolution for writes to add new columns*
- [[#Enable schema evolution]] **DETAILS** → [[#Automatic schema evolution for merge]] — mục con *Automatic schema evolution for merge*
- [[#Enable schema evolution]] **DETAILS** → [[#Exclude columns with merge]] — mục con *Exclude columns with merge*
- [[#Enable schema evolution]] **DETAILS** → [[#Enable schema evolution with Spark configuration (legacy)]] — mục con *Enable schema evolution with Spark configuration (legacy)*
- [[#Enable schema evolution for writes to add new columns]] **DETAILS** → [[#INSERT with schema evolution using SQL]] — mục con *INSERT with schema evolution using SQL*
- [[#Enable schema evolution for writes to add new columns]] **DETAILS** → [[#INSERT with schema evolution using DataFrame API]] — mục con *INSERT with schema evolution using DataFrame API*
- [[#Enable schema evolution for writes to add new columns]] **DETAILS** → [[#INSERT with schema evolution with Structured Streaming]] — mục con *INSERT with schema evolution with Structured Streaming*
- [[#Automatic schema evolution for merge]] **DETAILS** → [[#MERGE with schema evolution using SQL, Python, and Scala]] — mục con *MERGE with schema evolution using SQL, Python, and Scala*
- [[#Automatic schema evolution for merge]] **DETAILS** → [[#Example operations of MERGE with schema evolution]] — mục con *Example operations of MERGE with schema evolution*
- [[#Exclude columns with merge]] **DETAILS** → [[#Examples of EXCLUDE with MERGE]] — mục con *Examples of EXCLUDE with MERGE*

## Liên quan
- [[dbx-what-is-auto-loader]] — trang gốc có link tới trang *What is Auto Loader?*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-update-table-schemas-with-schema-evolution]] (silver) — https://docs.databricks.com/aws/en/tables/update-schema
