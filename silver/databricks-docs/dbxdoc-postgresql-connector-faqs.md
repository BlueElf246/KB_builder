---
doc_id: dbxdoc-postgresql-connector-faqs
title: "PostgreSQL connector FAQs"
bronze: "bronze/databricks-docs-de-associate/PostgreSQL connector FAQs.md"
bronze_sha1: 7bcb143e2fdd
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-faq
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-03
---

# PostgreSQL connector FAQs

Trang tài liệu chính thức Databricks (AWS). Find answers to frequently asked questions about the PostgreSQL connector in Databricks Lakeflow Connect.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | The PostgreSQL connector for Lakeflow Connect is in Public Preview. | [[dbx-postgresql-connector-faqs#Giới thiệu]] |
| s1 | General managed connector FAQs | L18-21 | prose | The answers in Managed connector FAQs apply to all managed connectors in Lakeflow Connect. | [[dbx-postgresql-connector-faqs#General managed connector FAQs]] |
| s2 | How does Databricks connect to PostgreSQL? | L22-25 | prose | Databricks connects to PostgreSQL using transport layer security (TLS) and a JDBC connection. | [[dbx-postgresql-connector-faqs#How does Databricks connect to PostgreSQL?]] |
| s3 | If the pipeline fails, does ingestion resume without data loss? | L26-29 | prose | Yes. Databricks keeps track of what the connector has extracted from the source and applied in the destination. | [[dbx-postgresql-connector-faqs#If the pipeline fails, does ingestion resume without data loss?]] |
| s4 | Which PostgreSQL variations does the connector support? | L30-33 | prose | The connector supports AWS RDS PostgreSQL, Aurora PostgreSQL, Amazon EC2, Azure Database for PostgreSQL, Azure virtual machines, and GCP Cloud SQL for PostgreSQL. | [[dbx-postgresql-connector-faqs#Which PostgreSQL variations does the connector support?]] |
| s5 | How does the connector incrementally pull data? | L34-37 | prose | The connector uses PostgreSQL logical replication with the pgoutput plugin. | [[dbx-postgresql-connector-faqs#How does the connector incrementally pull data?]] |
| s6 | Does the connector capture time zones for date and time columns? | L38-41 | prose | The connector preserves the time zone information for TIMESTAMP WITH TIME ZONE columns. | [[dbx-postgresql-connector-faqs#Does the connector capture time zones for date and time columns?]] |
| s7 | Can I customize the schedule of the ingestion gateway? | L42-45 | prose | No, the ingestion gateway must run in continuous mode. | [[dbx-postgresql-connector-faqs#Can I customize the schedule of the ingestion gateway?]] |
| s8 | How does the connector handle a table without a primary key? | L46-53 | prose | The connector can replicate tables without a primary key if the replica identity is set to FULL. | [[dbx-postgresql-connector-faqs#How does the connector handle a table without a primary key?]] |
| s9 | How often can I schedule the ingestion pipeline to run? | L54-57 | prose | There is no limit on how often you can schedule the ingestion pipeline to run. | [[dbx-postgresql-connector-faqs#How often can I schedule the ingestion pipeline to run?]] |
| s10 | Why am I not seeing all of the rows from my database in the initial pipeline run? | L58-61 | prose | The ingestion gateway extracts historical and CDC data as soon as it starts running. | [[dbx-postgresql-connector-faqs#Why am I not seeing all of the rows from my database in the initial pipeline run?]] |
| s11 | Can I ingest from a read replica or a standby instance? | L62-65 | prose | No. Support is limited to primary PostgreSQL instances because logical replication is not supported on read replicas or standby instances. | [[dbx-postgresql-connector-faqs#Can I ingest from a read replica or a standby instance?]] |
| s12 | What happens to the replication slot when I delete a pipeline? | L66-69 | prose | When you delete an ingestion pipeline, the replication slot is not automatically removed from the source PostgreSQL database. | [[dbx-postgresql-connector-faqs#What happens to the replication slot when I delete a pipeline?]] |
| s13 | What PostgreSQL version is required? | L70-73 | prose | PostgreSQL 13 or above is required. | [[dbx-postgresql-connector-faqs#What PostgreSQL version is required?]] |
| s14 | Is wal_level = logical mandatory for CDC ingestion? | L74-77 | prose | Yes. For AWS RDS and Aurora, set the rds.logical_replication parameter to 1 to enable logical replication. | [[dbx-postgresql-connector-faqs#Is wal_level = logical mandatory for CDC ingestion?]] |
| s15 | Can I replicate tables from multiple PostgreSQL databases in one pipeline? | L78-81 | prose | Yes. You can specify multiple source databases in the source_catalog field of the ingestion_definition. | [[dbx-postgresql-connector-faqs#Can I replicate tables from multiple PostgreSQL databases in one pipeline?]] |
| s16 | How many tables can I ingest in a single pipeline? | L82-85 | prose | Databricks recommends ingesting 250 or fewer tables per pipeline for optimal performance. | [[dbx-postgresql-connector-faqs#How many tables can I ingest in a single pipeline?]] |
| s17 | My ingestion gateway takes a long time to start. How do I fix it? | L86-96 | prose, list | Gateways run on classic compute and provision a virtual machine (VM) on each start. | [[dbx-postgresql-connector-faqs#My ingestion gateway takes a long time to start. How do I fix it?]] |
| s18 | Does the connector support user-defined types and extensions? | L97-100 | prose | The connector supports most PostgreSQL data types, including arrays and JSONB. | [[dbx-postgresql-connector-faqs#Does the connector support user-defined types and extensions?]] |
