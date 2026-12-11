---
topic: databricks-docs
sources: [dbxdoc-postgresql-connector-faqs#s0-s18]
updated: 2026-12-03
---

# PostgreSQL connector FAQs

Trang tài liệu chính thức Databricks (AWS): Find answers to frequently asked questions about the PostgreSQL connector in Databricks Lakeflow Connect. Bài giữ nguyên nội dung gốc (tiếng Anh) của 19 mục, gồm 0 khối code.

## Giới thiệu   ^[dbxdoc-postgresql-connector-faqs#s0]

> [!preview]
> The PostgreSQL connector for Lakeflow Connect is in Public Preview. Reach out to your Databricks account team to enroll in the Public Preview.

This page answers frequently asked questions about the PostgreSQL connector in Databricks Lakeflow Connect.

## General managed connector FAQs   ^[dbxdoc-postgresql-connector-faqs#s1]

The answers in [Managed connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/faq) apply to all managed connectors in Lakeflow Connect. Keep reading for connector-specific FAQs.

## How does Databricks connect to PostgreSQL?   ^[dbxdoc-postgresql-connector-faqs#s2]

Databricks connects to PostgreSQL using transport layer security (TLS) and a JDBC connection. Newly created pipelines also validate the server's TLS certificate to verify server identity. For details and configuration options, see [TLS server certificate validation](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/tls-server-certificate-validation). Credentials are stored securely in Unity Catalog and can only be retrieved if the user who runs the ingestion flow has the appropriate permissions. Databricks recommends creating a separate replication user in PostgreSQL for ingesting data. If there are databases or tables you do not want to expose to this user, you can use the built-in PostgreSQL permissions.

## If the pipeline fails, does ingestion resume without data loss?   ^[dbxdoc-postgresql-connector-faqs#s3]

Yes. Databricks keeps track of what the connector has extracted from the source and applied in the destination. If anything happens, Databricks can resume at that point as long as the replication slot and Write-Ahead Log (WAL) data remain on the source database. This can be impacted if the pipeline does not run before the WAL retention period or replication slot limits are reached, which requires a full refresh on the target tables. If the replication slot is dropped and recreated, or the connection is changed to point at a different server, changes can be missed without an error, and you must run a full refresh. See [Replication](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-limits#replication).

## Which PostgreSQL variations does the connector support?   ^[dbxdoc-postgresql-connector-faqs#s4]

The connector supports AWS RDS PostgreSQL, Aurora PostgreSQL, Amazon EC2, Azure Database for PostgreSQL, Azure virtual machines, and GCP Cloud SQL for PostgreSQL. This includes PostgreSQL running on virtual machines. The connector also supports on-premises PostgreSQL using Azure ExpressRoute, AWS Direct Connect, and VPN if sufficient bandwidth is available. For details about cross-cloud connectivity, see [Network connectivity](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview#network-connectivity).

## How does the connector incrementally pull data?   ^[dbxdoc-postgresql-connector-faqs#s5]

The connector uses PostgreSQL logical replication with the `pgoutput` plugin. Logical replication captures all data modification operations (inserts, updates, and deletes) through the Write-Ahead Log without significant performance impact on the source database.

## Does the connector capture time zones for date and time columns?   ^[dbxdoc-postgresql-connector-faqs#s6]

The connector preserves the time zone information for `TIMESTAMP WITH TIME ZONE` columns. `TIMESTAMP WITHOUT TIME ZONE` and `TIME` columns are ingested as strings in their original format without time zone conversion.

## Can I customize the schedule of the ingestion gateway?   ^[dbxdoc-postgresql-connector-faqs#s7]

No, the ingestion gateway must run in continuous mode. This is critical for PostgreSQL to prevent Write-Ahead Log (WAL) bloat and ensure that replication slots do not accumulate unconsumed changes. If the gateway is stopped for an extended period, the replication slot can cause WAL files to accumulate on the source database, potentially filling up the disk space.

## How does the connector handle a table without a primary key?   ^[dbxdoc-postgresql-connector-faqs#s8]

The connector can replicate tables without a primary key if the replica identity is set to `FULL`. If the table has a unique key or unique index whose columns are all `NOT NULL`, the connector uses it as the primary key. Otherwise, the connector treats all columns except large objects as a bundled primary key. If there are duplicate rows in the source table, these rows are ingested as a single row in the destination table unless you enable history tracking.

Large objects include types without a size limit, for example `TEXT`, `BYTEA`, `JSON`, `JSONB`, `XML`, `TSVECTOR`, arrays, and `VARCHAR` without a length. They also include `CHAR(n)` or `VARCHAR(n)` columns whose declared length exceeds the table's `toast_tuple_target` value (2048 by default). The connector excludes these columns based on their declared type, not the size of the values. Rows that differ only in large object columns are treated as duplicate rows. To avoid this, add a primary key or a `NOT NULL` unique key or index on the source table.

The connector ignores the `primary_keys` table configuration option and determines the key from the source table.

## How often can I schedule the ingestion pipeline to run?   ^[dbxdoc-postgresql-connector-faqs#s9]

There is no limit on how often you can schedule the ingestion pipeline to run. However, Databricks recommends at least 5 minutes between intervals because it takes some time for the serverless compute to start up. Databricks does not support running the ingestion pipeline in continuous mode.

## Why am I not seeing all of the rows from my database in the initial pipeline run?   ^[dbxdoc-postgresql-connector-faqs#s10]

The ingestion gateway extracts historical and CDC data as soon as it starts running. The ingestion pipeline might run before all of this data has been extracted, resulting in a partial application of data into target tables. It can take a few runs of the ingestion pipeline to have all of the data extracted and applied to target tables.

## Can I ingest from a read replica or a standby instance?   ^[dbxdoc-postgresql-connector-faqs#s11]

No. Support is limited to primary PostgreSQL instances because logical replication is not supported on read replicas or standby instances.

## What happens to the replication slot when I delete a pipeline?   ^[dbxdoc-postgresql-connector-faqs#s12]

When you delete an ingestion pipeline, the replication slot is not automatically removed from the source PostgreSQL database. You must manually drop the replication slot to prevent Write-Ahead Log (WAL) accumulation. See [Clean up replication slots](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-maintenance#cleanup-replication-slots) for instructions on cleaning up replication slots.

## What PostgreSQL version is required?   ^[dbxdoc-postgresql-connector-faqs#s13]

PostgreSQL 13 or above is required.

## Is wal_level = logical mandatory for CDC ingestion?   ^[dbxdoc-postgresql-connector-faqs#s14]

Yes. For AWS RDS and Aurora, set the `rds.logical_replication` parameter to `1` to enable logical replication.

## Can I replicate tables from multiple PostgreSQL databases in one pipeline?   ^[dbxdoc-postgresql-connector-faqs#s15]

Yes. You can specify multiple source databases in the `source_catalog` field of the `ingestion_definition`. However, each source database requires its own Unity Catalog connection and publication configuration.

## How many tables can I ingest in a single pipeline?   ^[dbxdoc-postgresql-connector-faqs#s16]

Databricks recommends ingesting 250 or fewer tables per pipeline for optimal performance. However, there is no hard limit on the number of rows or columns that are supported within these objects.

## My ingestion gateway takes a long time to start. How do I fix it?   ^[dbxdoc-postgresql-connector-faqs#s17]

Gateways run on classic compute and provision a virtual machine (VM) on each start. If startup takes longer than a few minutes, consider the following:

- Switch to the current pipeline channel. This is the most common fix. Preview channel builds have longer startup times. You can change this in the UI (in the pipeline's advanced settings under **Channel**), bundle resource file, or pipeline specification.
- Don't restart the gateway between ingestion runs. The gateway is designed to run continuously. Stopping and restarting it re-provisions the VM on each restart and risks missing change logs if the source truncates them while the gateway is down.

If the gateway is stuck in a starting state for 15 minutes or more, create a support ticket.

This only applies to gateways. Ingestion pipelines run on Serverless compute and start quickly.

## Does the connector support user-defined types and extensions?   ^[dbxdoc-postgresql-connector-faqs#s18]

The connector supports most PostgreSQL data types, including arrays and JSONB. User-defined types and third-party extension types are ingested as strings. See [PostgreSQL connector reference](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-reference) for a complete list of supported type mappings.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-managed-connector-faqs]] — trang gốc có link tới trang *Managed connector FAQs*
- [[dbx-postgresql-connector-limitations]] — trang gốc có link tới trang *PostgreSQL connector limitations*
- [[dbx-managed-database-connectors]] — trang gốc có link tới trang *Managed database connectors*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-postgresql-connector-faqs]] (silver) — https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-faq
