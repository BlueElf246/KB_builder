---
topic: databricks-docs
sources: [dbxdoc-drop-or-replace-a-table#s0-s3]
updated: 2026-11-30
---

# Drop or replace a table

Trang tài liệu chính thức Databricks (AWS): Use `DROP TABLE` to permanently remove a table or `CREATE OR REPLACE TABLE` to atomically overwrite one. Drop behavior differs between Unity Catalog managed, external, and Hive-managed tables. Bài giữ nguyên nội dung gốc (tiếng Anh) của 4 mục, gồm 4 khối code. Thuộc phần *Governance and Security* (15%), mục tiêu "Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-drop-or-replace-a-table#s0]

Databricks supports SQL standard DDL commands for dropping and replacing tables registered with either Unity Catalog or the Hive metastore. Drop and replace behavior differs by table type and metastore. Choose the right command to avoid data loss or concurrent operation failures.

## When to drop a table   ^[dbxdoc-drop-or-replace-a-table#s1]

Databricks recommends that you use `DROP TABLE` to remove a table from the metastore when you want to permanently delete the table and have no intention of creating a new table in the same location. For example:

```sql
DROP TABLE table_name
```

`DROP TABLE` has different behaviors depending on the type of table and whether the table is registered to Unity Catalog or the legacy Hive metastore.

| Table type | Metastore | Behavior |
| --- | --- | --- |
| Managed | Unity Catalog | The table is removed from the metastore and underlying data is marked for deletion. You can `UNDROP` a managed table within the configured recovery period (default 7 days). See [Drop a managed table](https://docs.databricks.com/aws/en/tables/managed#drop-managed-table). |
| Managed | Hive | The table is removed from the metastore and the underlying data is deleted. |
| External | Unity Catalog | The table is removed from the metastore but the underlying data remains. URI access privileges are now governed by the external location that contains the data. |
| External | Hive | The table is removed from the metastore but the underlying data remains. Any URI access privileges are unchanged. |

Unity Catalog maintains a history of tables using an internal table ID. For all table types, after the drop operation completes, the previously registered table name no longer has an active link to data and table history from the metastore.

See [DROP TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-drop-table).

> [!note]
> Databricks doesn't recommend that you drop and then recreate a table using the same name for production pipelines or systems because this can result in unexpected results for concurrent operations. See [Replace data with concurrent operations](#concurrent).

## When to replace a table   ^[dbxdoc-drop-or-replace-a-table#s2]

Databricks recommends using `CREATE OR REPLACE TABLE` statements for use cases where you want to fully overwrite the target table with new data. For example, to overwrite a table with all data from a Parquet directory, run the following command:

```sql
CREATE OR REPLACE TABLE table_name
AS SELECT * FROM parquet.`/path/to/files`
```

`CREATE OR REPLACE TABLE` has the same semantics regardless of the table type or metastore in use. The following are important advantages of `CREATE OR REPLACE TABLE`:

- Table contents are replaced, but the table identity is maintained.
- The table history is retained, and you can revert the table to an earlier version with the `RESTORE` command.
- The operation is a single transaction, so there is never a time when the table doesn't exist.
- Concurrent queries reading from the table can continue without interruption. Because the version before and after replacement still exists in the table history, concurrent queries can reference either version of the table as necessary.
- If the original table included column masks, those masks are retained for any columns that still exist in the new table. This ensures that data access policies are preserved.

See [CREATE TABLE \[USING\]](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-table-using).

## Replace data with concurrent operations   ^[dbxdoc-drop-or-replace-a-table#s3]

When you want to perform a full replacement of data in a table that might be used in concurrent operations, you must use `CREATE OR REPLACE TABLE`.

You shouldn't use the following anti-pattern:

```sql
DROP TABLE IF EXISTS table_name;

CREATE TABLE table_name
AS SELECT * FROM parquet.`/path/to/files`;
```

For all table types, whether or not you're using Unity Catalog, using this pattern can result in an error, dropped records, or corrupted results.

Instead, Databricks recommends always using `CREATE OR REPLACE TABLE`, as in the following example:

```sql
CREATE OR REPLACE TABLE table_name
AS SELECT * FROM parquet.`/path/to/files`
```

Because atomic replacement preserves table history, concurrent transactions can validate the version of the source table they reference and fail or reconcile concurrent transactions without unexpected behavior.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg]] — trang gốc có link tới trang *Unity Catalog managed tables for Delta Lake and Apache Iceberg*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-drop-or-replace-a-table]] (silver) — https://docs.databricks.com/aws/en/tables/operations/drop-table
