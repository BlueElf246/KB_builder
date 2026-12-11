---
topic: databricks-docs
sources: [dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s0-s12]
updated: 2026-11-30
---

# Predictive optimization for Unity Catalog managed tables

Trang tài liệu chính thức Databricks (AWS): Predictive optimization automatically runs `OPTIMIZE`, `VACUUM`, and `ANALYZE` on Unity Catalog managed Delta Lake and Apache Iceberg tables on Databricks and refreshes their full-text search indexes, eliminating manual maintenance and reducing storage costs. Bài giữ nguyên nội dung gốc (tiếng Anh) của 13 mục, gồm 4 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Liquid Clustering và predictive optimization" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s0]

Predictive optimization automatically runs `OPTIMIZE`, `VACUUM`, and `ANALYZE` on Unity Catalog managed tables (Delta Lake and Iceberg) on Databricks and refreshes their full-text search indexes, eliminating manual maintenance and time spent tracking performance issues.

> [!note]
> Predictive optimization is enabled by default. To check whether predictive optimization is enabled for your account, see [Verify whether predictive optimization is enabled](#check-po-enabled).

With predictive optimization enabled, Databricks automatically does the following:

- Identifies tables that would benefit from maintenance operations and queues those operations to run.
- Collects statistics when data is written to a managed table.

This eliminates unnecessary maintenance runs and the burden of tracking and troubleshooting performance manually.

Databricks recommends predictive optimization for all Unity Catalog managed tables. For example, automatic liquid clustering uses intelligent optimization of data layout based on your data usage patterns. See [Use liquid clustering for tables](https://docs.databricks.com/aws/en/tables/clustering).

## What operations does predictive optimization run?   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s1]

Predictive optimization runs the following operations on Unity Catalog managed tables:

| Operation | Description |
| --- | --- |
| `OPTIMIZE` | Triggers incremental clustering for enabled tables. See [Use liquid clustering for tables](https://docs.databricks.com/aws/en/tables/clustering). Improves query performance by optimizing file sizes. See [Optimize data file layout](https://docs.databricks.com/aws/en/tables/operations/optimize). |
| `VACUUM` | Reduces storage costs by deleting data files no longer referenced by the table. On tables with Iceberg reads enabled, also cleans up Iceberg metadata for older table versions. See [Remove unused data files with vacuum](https://docs.databricks.com/aws/en/tables/operations/vacuum) and [VACUUM and Iceberg metadata cleanup](https://docs.databricks.com/aws/en/delta/iceberg-reads#vacuum-iceberg-metadata-cleanup). |
| `ANALYZE` | Scans the table and collects statistics to improve query performance. See [ANALYZE TABLE … COMPUTE STATISTICS](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-analyze-compute-statistics). To remove statistics collected by predictive optimization, see [ANALYZE TABLE … DROP STATISTICS](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-analyze-drop-statistics). |
| `REFRESH INDEX` | Keeps full-text search indexes up to date with their base table. See [Full-text search indexes on Unity Catalog managed tables](https://docs.databricks.com/aws/en/optimizations/full-text-search-indexes). |

> [!note]
> `OPTIMIZE` does not run `ZORDER` when executed by predictive optimization. On tables that use Z-order, predictive optimization ignores Z-ordered files.

If automatic liquid clustering is enabled, predictive optimization might select new clustering keys before clustering data. See [Automatic liquid clustering](https://docs.databricks.com/aws/en/tables/clustering#auto-liquid).

> [!warning]
> The retention window for `VACUUM` is determined by the `delta.deletedFileRetentionDuration` table property, which defaults to 7 days. `VACUUM` removes data files no longer referenced by a Delta table version within that window. To change the retention window (for example, to retain data longer for extended time travel), set this property before you enable predictive optimization:
> 
> ```sql
> ALTER TABLE table_name SET TBLPROPERTIES ('delta.deletedFileRetentionDuration' = '30 days');
> ```
> 
> Predictive optimization supports `delta.deletedFileRetentionDuration` values of less than 7 days.

## Compute and billing   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s2]

Predictive optimization runs `ANALYZE`, `OPTIMIZE`, `VACUUM`, and `REFRESH INDEX` operations using serverless compute for jobs. Your account is billed for this compute using a serverless jobs SKU.

See pricing for [Databricks managed services](https://www.databricks.com/product/pricing/managed-services). See [Track predictive optimization with system tables](#observability).

## Prerequisites   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s3]

The following requirements must be met to use predictive optimization:

- Your Databricks workspace must be on the [Premium plan or above](https://databricks.com/product/pricing/platform-addons) in a [supported region](https://docs.databricks.com/aws/en/resources/feature-region-support).
- You must use SQL warehouses or Databricks Runtime 12.2 LTS or above.
- Only Unity Catalog managed tables are supported.

## Enable predictive optimization   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s4]

You can enable predictive optimization for an account, a catalog, a schema, or a table. All Unity Catalog managed tables inherit the account value by default. You can override the account default at the catalog, schema, or table level.

You must have the following privileges to enable or disable predictive optimization:

| Unity Catalog object | Privilege |
| --- | --- |
| Account | Account admin |
| Catalog | Catalog owner, or a user with `MANAGE` privilege on the catalog |
| Schema | Schema owner, or a user with `MANAGE` privilege on the schema |
| Table | Table owner, or a user with `MANAGE` privilege on the table |

### Enable or disable predictive optimization for your account   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s5]

An account admin can enable predictive optimization for all metastores in an account. Catalogs and schemas inherit this setting by default, but you can override it at either level.

1. Go to the accounts console.
2. Navigate to **Settings**, then **Feature enablement**.
3. Select the option you want (for example, **Enabled**) next to **Predictive optimization**.

> [!note]
> - Metastores in regions that don't support predictive optimization aren't enabled.
> - Disabling predictive optimization at the account level does not disable it for catalogs or schemas that have specifically enabled it.

### Enable or disable predictive optimization for a catalog, schema, or table   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s6]

Predictive optimization uses an inheritance model. When enabled for a catalog, schemas in that catalog inherit the setting, and tables within an enabled schema inherit it as well. You can explicitly enable or disable predictive optimization for a catalog, schema, or table to override this behavior.

> [!note]
> You can disable predictive optimization at the catalog, schema, or table level before enabling it at the account level. If predictive optimization is later enabled at the account level, it remains blocked for objects that have specifically disabled it.

Use the following syntax to enable, disable, or reset predictive optimization to inherit from the parent object:

```sql
ALTER CATALOG [catalog_name] { ENABLE | DISABLE | INHERIT } PREDICTIVE OPTIMIZATION;
ALTER { SCHEMA | DATABASE } schema_name { ENABLE | DISABLE | INHERIT } PREDICTIVE OPTIMIZATION;
ALTER TABLE table_name { ENABLE | DISABLE | INHERIT } PREDICTIVE OPTIMIZATION;
```

See [ALTER TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-alter-table).

## Verify whether predictive optimization is enabled   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s7]

The `Predictive Optimization` field is a Unity Catalog property that shows whether predictive optimization is enabled. If the setting is inherited from a parent object, the field value indicates this.

Use the following syntax to check the status:

```sql
DESCRIBE (CATALOG | SCHEMA | TABLE) EXTENDED name
```

## Check why predictive optimization skipped a table   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s8]

On Databricks Runtime 18 LTS and above, after predictive optimization evaluates a managed table, you can check why an operation was skipped in two ways:

- Query the table with `DESCRIBE TABLE EXTENDED ... AS JSON`.
- Use the **History** tab in Catalog Explorer.

Results might take up to 24 hours to appear.

### Use DESCRIBE TABLE EXTENDED... AS JSON   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s9]

`DESCRIBE TABLE EXTENDED ... AS JSON` returns a `predictive_optimization_evaluations` field in the output. This field lists each operation type and the most recent evaluation result for it.

To check evaluation results for a table, run the following:

```sql
DESCRIBE TABLE EXTENDED catalog_name.schema_name.table_name AS JSON
```

The `predictive_optimization_evaluations` field shows the most recent result for each operation type. Only the latest evaluation is shown with no history. Operation types include:

- `COMPACTION`
- `CLUSTERING`
- `AUTO_CLUSTERING_COLUMN_SELECTION`
- `VACUUM`

The evaluation output does not show skip reasons for `ANALYZE` operations.

### Use the history tab in Catalog Explorer   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s10]

You can view skip reasons in the **History** tab for a table in Catalog Explorer. In the **Operation** column, the *Auto* label indicates the operation ran, and the *Not applied* label indicates the operation was skipped. The *Auto* label includes predictive optimization and other automatic operations, such as streaming auto-compaction.

To filter which operations appear, use the dropdown in the **History** tab. Select **All runs** to show every operation, **Automatic runs** to show only automatic operations such as predictive optimization, or **Manual runs** to show only operations that were triggered manually. To find skipped predictive optimization operations, select **Automatic runs**, then look for rows with the *Not applied* label.

![[bronze/attachments/76ee1cdb9a6068d80530e7f48cc9fc4a_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/po-skip-reasons-run-type-dropdown-690fd44f570ac1a502d866351e6d611f.png)

To view the skip reason, click a row with the *Not applied* label in the **Operation** column.

![[bronze/attachments/875efc137a76e861e512dcaec5e91b6c_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/po-skip-reasons-catalog-explorer-23718dc2b98d310b2e0bc12f210ef318.png)

The following table shows how the operation types in the `DESCRIBE TABLE EXTENDED` output map to operations shown in Catalog Explorer:

| `DESCRIBE TABLE EXTENDED` operation type | Catalog Explorer operation | Description |
| --- | --- | --- |
| `COMPACTION` | `OPTIMIZE` | File compaction to improve query performance |
| `CLUSTERING` | `OPTIMIZE` | Incremental liquid clustering |
| `AUTO_CLUSTERING_COLUMN_SELECTION` | `AUTO LIQUID` | Evaluation or evolution of liquid clustering keys |
| `VACUUM` | `VACUUM` | Removal of data files no longer referenced by the table |

## Track predictive optimization with system tables   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s11]

Databricks provides the system table `system.storage.predictive_optimization_operations_history` for observability into predictive optimization operations, costs, and impact. See [Predictive optimization system table reference](https://docs.databricks.com/aws/en/admin/system-tables/predictive-optimization).

## Limitations   ^[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables#s12]

Predictive optimization does not run on the following table types:

- Tables loaded to a workspace as OpenSharing recipients
- External tables

## Liên kết
- [[#Enable predictive optimization]] **DETAILS** → [[#Enable or disable predictive optimization for your account]] — mục con *Enable or disable predictive optimization for your account*
- [[#Enable predictive optimization]] **DETAILS** → [[#Enable or disable predictive optimization for a catalog, schema, or table]] — mục con *Enable or disable predictive optimization for a catalog, schema, or table*
- [[#Check why predictive optimization skipped a table]] **DETAILS** → [[#Use DESCRIBE TABLE EXTENDED... AS JSON]] — mục con *Use DESCRIBE TABLE EXTENDED... AS JSON*
- [[#Check why predictive optimization skipped a table]] **DETAILS** → [[#Use the history tab in Catalog Explorer]] — mục con *Use the history tab in Catalog Explorer*

## Liên quan
- [[dbx-use-liquid-clustering-for-tables]] — trang gốc có link tới trang *Use liquid clustering for tables*
- [[dbx-optimize-data-file-layout]] — trang gốc có link tới trang *Optimize data file layout*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-predictive-optimization-for-unity-catalog-managed-tables]] (silver) — https://docs.databricks.com/aws/en/optimizations/predictive-optimization
