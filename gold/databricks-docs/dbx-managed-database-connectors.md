---
topic: databricks-docs
sources: [dbxdoc-managed-database-connectors#s0-s3]
updated: 2026-12-03
---

# Managed database connectors

Trang tài liệu chính thức Databricks (AWS): Learn about the managed database connectors in Databricks Lakeflow Connect for ingesting data from relational databases using change data capture (CDC). Bài giữ nguyên nội dung gốc (tiếng Anh) của 4 mục, gồm 0 khối code.

## Giới thiệu   ^[dbxdoc-managed-database-connectors#s0]

Databricks Lakeflow Connect provides fully-managed connectors for ingesting data from relational databases using change data capture (CDC). Each connector efficiently tracks changes in the source database and applies them incrementally to Delta tables.

## Supported connectors   ^[dbxdoc-managed-database-connectors#s1]

- - [MySQL](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/mysql-source-setup)
	- Ingest data from MySQL databases using change data capture (CDC) for efficient incremental loads.
- - [PostgreSQL](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-source-setup)
	- Ingest data from PostgreSQL databases using change data capture (CDC).
- - [Microsoft SQL Server](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sql-server-overview)
	- Ingest data from Microsoft SQL Server using change data capture (CDC) or full snapshot.
- - [Oracle](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/oracle-integrated-overview)
	- Ingest data from Oracle databases using LogMiner for change data capture (CDC).

## Connector components   ^[dbxdoc-managed-database-connectors#s2]

A database connector has the following components:

| Component | Description |
| --- | --- |
| Connection | A Unity Catalog securable object that stores authentication details for the database. |
| Ingestion gateway | A pipeline that extracts snapshots, change logs, and metadata from the source database. The gateway runs on classic compute, and it runs continuously to capture changes before change logs can be truncated in the source. |
| Staging storage | A Unity Catalog volume that temporarily stores extracted data before it's applied to the destination table. This allows you to run your ingestion pipeline at whatever schedule you'd like, even as the gateway continuously captures changes. It also helps with failure recovery. You automatically create a staging storage volume when you deploy the gateway, and you can customize the catalog and schema where it lives. Data is automatically purged from staging after 30 days. |
| Ingestion pipeline | A pipeline that moves the data from staging storage into the destination tables. The pipeline runs on serverless compute. Because the ingestion gateway runs continuously, you provision and pay for its classic compute even when your ingestion pipeline is idle. Size this compute for your workload, because the initial snapshot can fail on undersized compute. For minimum requirements and sizing recommendations, see the pipeline page for your connector. |
| Destination tables | The tables where the ingestion pipeline writes the data. These are [streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables), which are Delta tables with extra support for incremental data processing. |

![[bronze/attachments/351746d8e0415621030dea85a2f67257_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/database-connector-components-8a5d628eebf7e373c8cd56b1e1ddbe50.png)

## Network connectivity   ^[dbxdoc-managed-database-connectors#s3]

The ingestion gateway runs on classic compute in your Databricks workspace VPC or VNet, and must be able to reach the source database over the network.

Any network path that allows the gateway to reach the database is supported, including VPN, Azure ExpressRoute, AWS Direct Connect, VPC or VNet peering, and public endpoints.

Cross-cloud connectivity is supported. For example, an Azure Databricks workspace can ingest from an AWS Aurora PostgreSQL database if the appropriate network connectivity exists between the two environments.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-configure-postgresql-for-ingestion-into-databricks]] — trang gốc có link tới trang *Configure PostgreSQL for ingestion into Databricks*
- [[dbx-streaming-tables]] — trang gốc có link tới trang *Streaming tables*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-managed-database-connectors]] (silver) — https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview
