---
doc_id: dbxdoc-configure-postgresql-for-ingestion-into-databricks
title: "Configure PostgreSQL for ingestion into Databricks"
bronze: "bronze/databricks-docs-de-associate/Configure PostgreSQL for ingestion into Databricks.md"
bronze_sha1: 29a9e68b4691
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-source-setup
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-03
---

# Configure PostgreSQL for ingestion into Databricks

Trang tài liệu chính thức Databricks (AWS). Preview the source setup tasks for ingestion from PostgreSQL into Databricks using Lakeflow Connect.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | The PostgreSQL connector for Lakeflow Connect is in Public Preview. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Giới thiệu]] |
| s1 | Credentials used during setup and ingestion | L18-29 | prose, table, callout | PostgreSQL ingestion uses two different sets of credentials at two different stages. Contains table columns Stage, Credentials to use, Why. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Credentials used during setup and ingestion]] |
| s2 | Logical replication for change data capture | L30-46 | prose, list, callout | The PostgreSQL connector uses logical replication to track changes in the source tables. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Logical replication for change data capture]] |
| s3 | Overview of source setup tasks | L47-62 | prose, list, callout | Complete the following tasks in PostgreSQL before ingesting data into Databricks: Verify PostgreSQL 13 or above; Configure network access (security groups, firewall rules, or VPN); Configure logical replication: For… | [[dbx-configure-postgresql-for-ingestion-into-databricks#Overview of source setup tasks]] |
| s4 | Configure logical replication | L63-66 | prose | To enable logical replication in PostgreSQL, configure the database settings and set up the necessary objects. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Configure logical replication]] |
| s5 | › › Set the WAL level to logical | L67-76 | prose, list, code:sql | The Write-Ahead Log (WAL) must be configured for logical replication. Contains code sql. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Set the WAL level to logical]] |
| s6 | › Create a replication user | L77-90 | prose, code:sql | Create a dedicated PostgreSQL user for Databricks ingestion with replication privileges: For detailed privilege requirements, see PostgreSQL database user requirements. Contains code sql. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Create a replication user]] |
| s7 | › Set replica identity for tables | L91-102 | prose, table | For each table you want to replicate, configure the replica identity. Contains table columns Table structure, Required REPLICA IDENTITY, Command. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Set replica identity for tables]] |
| s8 | › Create a publication | L103-120 | prose, callout, code:sql | Create a publication in each database that includes the tables you want to replicate. Contains code sql. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Create a publication]] |
| s9 | › Configure replication slot parameters | L121-124 | prose | Before creating replication slots, configure the following server parameters: | [[dbx-configure-postgresql-for-ingestion-into-databricks#Configure replication slot parameters]] |
| s10 | › › Limit WAL retention for replication slots | L125-140 | prose, callout | *Parameter: max_slot_wal_keep_size It is recommended not to set max_slot_wal_keep_size to -1 (the default value), as this allows unbounded WAL bloat due to retention by lagging or inactive replication slots. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Limit WAL retention for replication slots]] |
| s11 | › › Configure replication slot capacity | L141-146 | prose | *Parameter: max_replication_slots Each PostgreSQL database being replicated requires one logical replication slot. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Configure replication slot capacity]] |
| s12 | › › Configure WAL senders | L147-154 | prose | *Parameter: max_wal_senders This parameter defines the maximum number of concurrent WAL sender processes that stream WAL data to subscribers. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Configure WAL senders]] |
| s13 | › Create a replication slot | L155-172 | prose, callout, code:sql | Create a replication slot in each database. Contains code sql. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Create a replication slot]] |
| s14 | Optional: Configure inline DDL tracking | L173-181 | prose, callout | Inline DDL tracking is an optional feature that allows the connector to automatically detect and apply schema changes from the source database. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Optional: Configure inline DDL tracking]] |
| s15 | › Set up inline DDL tracking | L182-213 | prose, list, callout, code:sql×3 | You can complete the source-side setup below in advance so that inline DDL tracking is ready to use as soon as the feature is enabled for your workspace. Contains code sql×3. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Set up inline DDL tracking]] |
| s16 | Cloud-specific configuration notes | L214-215 | — | Heading only; sub-sections: AWS RDS and Aurora, Azure Database for PostgreSQL, GCP Cloud SQL for PostgreSQL. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Cloud-specific configuration notes]] |
| s17 | › AWS RDS and Aurora | L216-224 | list, code:sql | Ensure that the rds.logical_replication parameter is set to 1 in the parameter group. Contains code sql. | [[dbx-configure-postgresql-for-ingestion-into-databricks#AWS RDS and Aurora]] |
| s18 | › Azure Database for PostgreSQL | L225-230 | list | Enable logical replication in the server parameters through the Azure portal or CLI. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Azure Database for PostgreSQL]] |
| s19 | › GCP Cloud SQL for PostgreSQL | L231-236 | list | Enable the cloudsql.logical_decoding flag in the instance settings. | [[dbx-configure-postgresql-for-ingestion-into-databricks#GCP Cloud SQL for PostgreSQL]] |
| s20 | Verify the configuration | L237-271 | prose, list, code:sql×6 | After completing the setup tasks, verify that logical replication is properly configured: Check that the wal_level is set to logical: Verify that the replication user has the replication privilege: Verify that the… Contains code sql×6. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Verify the configuration]] |
| s21 | Next steps | L272-275 | prose | After completing the source setup, you can create an ingestion gateway and pipeline to ingest data from PostgreSQL. | [[dbx-configure-postgresql-for-ingestion-into-databricks#Next steps]] |
