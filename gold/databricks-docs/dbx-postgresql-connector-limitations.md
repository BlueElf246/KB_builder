---
topic: databricks-docs
sources: [dbxdoc-postgresql-connector-limitations#s0-s15]
updated: 2026-12-03
---

# PostgreSQL connector limitations

Trang tài liệu chính thức Databricks (AWS): Learn about the limitations and considerations for PostgreSQL ingestion using Databricks Lakeflow Connect. Bài giữ nguyên nội dung gốc (tiếng Anh) của 16 mục, gồm 0 khối code.

## Giới thiệu   ^[dbxdoc-postgresql-connector-limitations#s0]

> [!preview]
> The PostgreSQL connector for Lakeflow Connect is in Public Preview. Reach out to your Databricks account team to enroll in the Public Preview.

This page lists the limitations and considerations for PostgreSQL ingestion using Databricks Lakeflow Connect.

## General database connector limitations   ^[dbxdoc-postgresql-connector-limitations#s1]

The limitations in this section apply to all database connectors in Lakeflow Connect. Keep reading for connector-specific limitations.

- When you run a scheduled pipeline, alerts don't trigger immediately. Instead, they trigger when the next update runs.
- When a source table is deleted, the destination table is not automatically deleted. You must delete the destination table manually. This behavior is not consistent with Spark Declarative Pipelines on Lakeflow behavior.
- The staging catalog can't be a foreign catalog.
- During source maintenance periods, Databricks might not be able to access your data.
- If a source table name conflicts with an existing destination table name, the pipeline update fails.
- Multi-destination pipeline support is API-only.
- You can optionally rename a table that you ingest. If you rename a table in your pipeline, it becomes an API-only pipeline, and you can no longer edit the pipeline in the UI.
- If you select a column after a pipeline has already started, the connector does not automatically backfill data for the new column. To ingest historical data, manually run a full refresh on the table.
- Databricks can't ingest two or more tables with the same name in the same pipeline, even if they come from different source schemas.
- The source system assumes that the cursor columns are monotonically increasing.
- Any single large-object value whose length exceeds 10,485,760 is ingested as an empty value. Length is counted in bytes for binary values, PostgreSQL `text` and `jsonb`, and SQL Server `varchar(max)` and `text`. It's counted in characters for Oracle `CLOB` and `NCLOB`, and in UTF-16 code units for SQL Server `nvarchar(max)`, `ntext`, and `xml`. Oversized text values become an empty string (`''`), and oversized binary values become an empty binary value. This applies to the initial snapshot, full refreshes, and change data capture. Other columns in the same row are ingested normally. The pipeline update doesn't fail or report an error, and you can't change this limit.
- The connector ingests raw data without transformations. Use downstream Spark Declarative Pipelines on Lakeflow pipelines for transformations.
- The connector only supports replication from primary PostgreSQL instances.

## Authentication   ^[dbxdoc-postgresql-connector-limitations#s2]

- The connector only supports username and password authentication.

## Database variations   ^[dbxdoc-postgresql-connector-limitations#s3]

- The connector supports PostgreSQL 13 or above.
- The connector supports AWS RDS PostgreSQL, Aurora PostgreSQL, Amazon EC2, Azure Database for PostgreSQL, Azure virtual machines, and GCP Cloud SQL for PostgreSQL. The connector also supports on-premises PostgreSQL using Azure ExpressRoute, AWS Direct Connect, and VPN networking. For details about cross-cloud connectivity, see [Network connectivity](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview#network-connectivity).

## Pipelines   ^[dbxdoc-postgresql-connector-limitations#s4]

- Each ingestion pipeline must be associated with exactly one ingestion gateway. Gateways cannot be shared across pipelines.
- Although the ingestion pipeline runs on serverless compute, the ingestion gateway must run on classic compute.
- The ingestion gateway must run in continuous mode to prevent Write-Ahead Log (WAL) bloat and replication slot accumulation.

## Replication   ^[dbxdoc-postgresql-connector-limitations#s5]

- For AWS RDS and Aurora, set the `rds.logical_replication` parameter to `1`.
- Each table that you replicate must have its replica identity set to `FULL` or `DEFAULT`. Databricks recommends using `FULL` replica identity for tables without primary keys or with TOASTable columns.
- Replication slots are not automatically removed when you delete pipelines. You must manually clean up replication slots to prevent WAL accumulation. See [Clean up replication slots](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-maintenance#cleanup-replication-slots).
- The connector uses the replication slot position for checkpointing. If the primary PostgreSQL node is demoted or replaced (for example, during a failover), the new primary might not have the replication slot. In that case, the pipeline fails with a slot not found error that requires a full refresh of all tables in the pipeline. If the new primary has a slot with the same name, the pipeline continues without an error, but changes can be missed, so run a full refresh in that case too. Connecting to a different source node is not supported.
- While a pipeline uses a replication slot, don't drop and recreate the slot, and don't change the connection to point at a different server, such as a promoted replica or an instance restored from a backup. The pipeline continues from the position of the slot that it finds, so changes made between the old and the new slot position can be missed without an error. If you must do either, run a full refresh of every table that the pipeline ingests from that database.

## Schema evolution   ^[dbxdoc-postgresql-connector-limitations#s6]

The behaviors described in this section only apply if you enable inline DDL. When inline DDL is off, the connector still detects column changes, but affected tables require a full refresh. To enable inline DDL, see [Optional: Configure inline DDL tracking](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-source-setup#optional-configure-inline-ddl-tracking).

When inline DDL is enabled, the connector automatically handles new and deleted columns.

- When a new column appears in the source, the connector automatically ingests it on the next pipeline run.
- When you delete a column from the source, the connector does not delete it automatically. Instead, the connector uses a table property to set the deleted column to `inactive` in the target. If another column later appears with a name that conflicts with the `inactive` column, the pipeline fails. In this case, run a full refresh of the table or manually drop the inactive column.

The connector can handle the following DDLs but requires a full refresh of the target tables.

#### DDLs requiring full refresh   ^[dbxdoc-postgresql-connector-limitations#s7]

- Changing the data type of a column
- Renaming a column
- Changing the primary key of a table
- Converting a table from unlogged to logged or vice versa
- Attaching or detaching a partition of a partitioned table

## Staging   ^[dbxdoc-postgresql-connector-limitations#s8]

The staging catalog cannot be a foreign catalog.

## Tables   ^[dbxdoc-postgresql-connector-limitations#s9]

- Databricks recommends ingesting 250 or fewer tables per pipeline. However, there is no limit on the number of rows or columns that are supported within these tables.
- Databricks cannot ingest two tables whose names differ only in case (for example, `mytable` and `MyTable`) using one pipeline. To support such cases, create two gateway-ingestion pipeline pairs that publish to different target schemas.
- The `source_catalog`, `source_schema`, and `source_table` names are case-sensitive for the database name but case-insensitive for the schema and table names (following PostgreSQL default behavior). For example, if the source database is named `MyDatabase`, you must specify it as `MyDatabase` in the `ingestion_definition`.
- Although you can ingest from multiple source databases or schemas in one pipeline, you cannot ingest two tables of the same name. For example, you cannot ingest both `schema1.orders` and `schema2.orders` in the same pipeline.
- You can include multiple table or schema specifications in the `objects` field of the `ingestion_definition`. However, the source table names in different source schemas cannot overlap. Overlapping names result in ingestion pipeline failure.

## Data types   ^[dbxdoc-postgresql-connector-limitations#s10]

- User-defined types and third-party extension types are ingested as strings.
- The `TIME` and `TIMETZ` data types are ingested as strings.
- For `NUMERIC` and `DECIMAL` data types:
	- If precision is 38 or less, `NaN` is mapped to `null`.
	- If precision is greater than 38, the value is stored as a string and `NaN` is preserved as a string.
	- `Inf` and `-Inf` are supported only for unbounded numeric types. For precision greater than 38, the value is stored as a string and the infinity value is preserved.
- For `DATE` data type: The full PostgreSQL date range is supported. `Inf` and `-Inf` are converted to `null`. BC dates are stored using astronomical year numbering. For example, 1 BC maps to year 0 and 2 BC maps to -1.
- For `TIMESTAMP` (without time zone) data type: Values are ingested as strings. `Inf` and `-Inf` are preserved as strings.
- For `TIMESTAMP WITH TIME ZONE` data type: The supported PostgreSQL range is `4713-01-01 00:00:00.000000 BC` to `294276-12-31 23:59:59.999999 AD`, whereas the Databricks-supported range is `-290308-12-21 BCE 19:59:06 GMT` to `+294247-01-10 CE 04:00:54 GMT`. Timestamps above the Databricks maximum supported timestamp are converted to `null`. BC dates are stored using astronomical year numbering. For example, 1 BC maps to year 0 and 2 BC maps to -1. `Inf` and `-Inf` are converted to `null`.
- For `INTERVAL` data type: Infinity values are mapped to `0 years 0 mins 0 days 0 hours 0 mins 0.0 secs`.
- `MONEY` values are ingested as strings.
- Binary columns (for example, `BYTEA`) cannot be used as clustering keys.
- Any PostgreSQL built-in data type not listed in the [Automatic data transformations](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-reference#automatic-data-transformations) table is ingested as string.

## Partitioned tables   ^[dbxdoc-postgresql-connector-limitations#s11]

- PostgreSQL partitioned tables are supported. Select the partitioned parent table, not its individual partitions. Databricks recommends selecting the parent table instead of the whole schema that contains it.
- The publication must be created with `publish_via_partition_root = true`, for example `CREATE PUBLICATION databricks_publication FOR TABLE schema_name.parent_table WITH (publish_via_partition_root = true);`. This option requires PostgreSQL 13 or above.
- The connector ingests the rows of all partitions into one destination table that's named after the parent table. The parent table counts as one table toward the recommended number of tables per pipeline.
- Creating a partition with `CREATE TABLE ... PARTITION OF` doesn't require a full refresh. Rows that you insert into the new partition are ingested.
- If inline DDL is enabled, attaching or detaching a partition stops ingestion of the parent table until the table is fully refreshed. If you configure an auto full refresh policy for the table, the full refresh runs automatically. The full refresh also ingests the rows that an attached table already contained. See [Schema evolution](#schema-evolution) and [Auto full refresh policy](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/full-refresh#auto-full-refresh).
- If inline DDL is off, the connector doesn't detect attaching or detaching a partition, and the pipeline continues without a full refresh. When you attach a table that already contains rows, those rows aren't ingested, because PostgreSQL doesn't replicate them. Run a full refresh of the table to ingest them.
- When you drop a partition, or detach one while inline DDL is off, its rows remain in the destination table, because PostgreSQL doesn't replicate row deletes for them. To remove these rows, run a full refresh of the table or apply your own retention on the destination table.

## Limitations for specific PostgreSQL variations   ^[dbxdoc-postgresql-connector-limitations#s12]

### Amazon RDS and Aurora   ^[dbxdoc-postgresql-connector-limitations#s13]

- The `rds.logical_replication` parameter must be set to `1`.

### Azure Database for PostgreSQL   ^[dbxdoc-postgresql-connector-limitations#s14]

- Logical replication must be enabled in the server parameters.
- For Single Server deployments, logical replication is only available in the General Purpose and Memory Optimized tiers.
- For Flexible Server deployments, logical replication is supported on all tiers.
- The `max_slot_wal_keep_size` parameter is read-only, fixed at -1 (infinite), and cannot be configured.

### Google Cloud SQL for PostgreSQL   ^[dbxdoc-postgresql-connector-limitations#s15]

- The `cloudsql.logical_decoding` flag must be enabled.
- Cloud SQL does not allow configuring `max_slot_wal_keep_size`; it is fixed at -1 (infinite) by default.

## Liên kết
- [[#Schema evolution]] **DETAILS** → [[#DDLs requiring full refresh]] — mục con *DDLs requiring full refresh*
- [[#Limitations for specific PostgreSQL variations]] **DETAILS** → [[#Amazon RDS and Aurora]] — mục con *Amazon RDS and Aurora*
- [[#Limitations for specific PostgreSQL variations]] **DETAILS** → [[#Azure Database for PostgreSQL]] — mục con *Azure Database for PostgreSQL*
- [[#Limitations for specific PostgreSQL variations]] **DETAILS** → [[#Google Cloud SQL for PostgreSQL]] — mục con *Google Cloud SQL for PostgreSQL*

## Liên quan
- [[dbx-managed-database-connectors]] — trang gốc có link tới trang *Managed database connectors*
- [[dbx-configure-postgresql-for-ingestion-into-databricks]] — trang gốc có link tới trang *Configure PostgreSQL for ingestion into Databricks*
- [[dbx-fully-refresh-target-tables]] — trang gốc có link tới trang *Fully refresh target tables*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-postgresql-connector-limitations]] (silver) — https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-limits
