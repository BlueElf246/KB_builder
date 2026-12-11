---
doc_id: dbxdoc-postgresql-connector-limitations
title: "PostgreSQL connector limitations"
bronze: "bronze/databricks-docs-de-associate/PostgreSQL connector limitations.md"
bronze_sha1: 25812509cfa0
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-limits
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-03
---

# PostgreSQL connector limitations

Trang tài liệu chính thức Databricks (AWS). Learn about the limitations and considerations for PostgreSQL ingestion using Databricks Lakeflow Connect.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | The PostgreSQL connector for Lakeflow Connect is in Public Preview. | [[dbx-postgresql-connector-limitations#Giới thiệu]] |
| s1 | General database connector limitations | L18-35 | prose, list | The limitations in this section apply to all database connectors in Lakeflow Connect. | [[dbx-postgresql-connector-limitations#General database connector limitations]] |
| s2 | Authentication | L36-39 | list | The connector only supports username and password authentication. | [[dbx-postgresql-connector-limitations#Authentication]] |
| s3 | Database variations | L40-44 | list | The connector supports PostgreSQL 13 or above. | [[dbx-postgresql-connector-limitations#Database variations]] |
| s4 | Pipelines | L45-50 | list | Each ingestion pipeline must be associated with exactly one ingestion gateway. | [[dbx-postgresql-connector-limitations#Pipelines]] |
| s5 | Replication | L51-58 | list | For AWS RDS and Aurora, set the rds.logical_replication parameter to 1. | [[dbx-postgresql-connector-limitations#Replication]] |
| s6 | Schema evolution | L59-69 | prose, list | The behaviors described in this section only apply if you enable inline DDL. | [[dbx-postgresql-connector-limitations#Schema evolution]] |
| s7 | › › DDLs requiring full refresh | L70-77 | list | Changing the data type of a column; Renaming a column; Changing the primary key of a table; Converting a table from unlogged to logged or vice versa; Attaching or detaching a partition of a partitioned table | [[dbx-postgresql-connector-limitations#DDLs requiring full refresh]] |
| s8 | Staging | L78-81 | prose | The staging catalog cannot be a foreign catalog. | [[dbx-postgresql-connector-limitations#Staging]] |
| s9 | Tables | L82-89 | list | Databricks recommends ingesting 250 or fewer tables per pipeline. | [[dbx-postgresql-connector-limitations#Tables]] |
| s10 | Data types | L90-105 | list | User-defined types and third-party extension types are ingested as strings. | [[dbx-postgresql-connector-limitations#Data types]] |
| s11 | Partitioned tables | L106-115 | list | PostgreSQL partitioned tables are supported. | [[dbx-postgresql-connector-limitations#Partitioned tables]] |
| s12 | Limitations for specific PostgreSQL variations | L116-117 | — | Heading only; sub-sections: Amazon RDS and Aurora, Azure Database for PostgreSQL, Google Cloud SQL for PostgreSQL. | [[dbx-postgresql-connector-limitations#Limitations for specific PostgreSQL variations]] |
| s13 | › Amazon RDS and Aurora | L118-121 | list | The rds.logical_replication parameter must be set to 1. | [[dbx-postgresql-connector-limitations#Amazon RDS and Aurora]] |
| s14 | › Azure Database for PostgreSQL | L122-128 | list | Logical replication must be enabled in the server parameters. | [[dbx-postgresql-connector-limitations#Azure Database for PostgreSQL]] |
| s15 | › Google Cloud SQL for PostgreSQL | L129-133 | list | The cloudsql.logical_decoding flag must be enabled. | [[dbx-postgresql-connector-limitations#Google Cloud SQL for PostgreSQL]] |
