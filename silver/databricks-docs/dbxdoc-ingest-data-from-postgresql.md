---
doc_id: dbxdoc-ingest-data-from-postgresql
title: "Ingest data from PostgreSQL"
bronze: "bronze/databricks-docs-de-associate/Ingest data from PostgreSQL.md"
bronze_sha1: 05f102089655
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-pipeline
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-03
---

# Ingest data from PostgreSQL

Trang tài liệu chính thức Databricks (AWS). Learn how to ingest data from PostgreSQL and load it into Databricks using Lakeflow Connect.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | The PostgreSQL connector for Lakeflow Connect is in Public Preview. | [[dbx-ingest-data-from-postgresql#Giới thiệu]] |
| s1 | Requirements | L18-65 | prose, list, code:text, code:json | To create an ingestion gateway and an ingestion pipeline, you must meet the following requirements: Your workspace is enabled for Unity Catalog. Contains code text, json. | [[dbx-ingest-data-from-postgresql#Requirements]] |
| s2 | Create a gateway and an ingestion pipeline | L66-91 | prose, list | Databricks UI In the sidebar of the Databricks workspace, click Data Ingestion. | [[dbx-ingest-data-from-postgresql#Create a gateway and an ingestion pipeline]] |
| s3 | › Create the staging catalog and schema | L92-220 | prose, list, code:bash×3, code:yaml×2 | The staging catalog and schema can be the same as the destination catalog and schema. Contains code bash×3, yaml×2. | [[dbx-ingest-data-from-postgresql#Create the staging catalog and schema]] |
| s4 | › › Create gateway and ingestion pipeline | L221-305 | prose, code:bash×2 | Databricks CLI To create the gateway: To create the ingestion pipeline: Requires Databricks CLI v0.276.0 or later. Contains code bash×2. | [[dbx-ingest-data-from-postgresql#Create gateway and ingestion pipeline]] |
| s5 | Start, schedule, and set alerts on your pipeline | L306-309 | prose | For information about starting, scheduling, and setting alerts on your pipeline, see Common pipeline maintenance tasks. | [[dbx-ingest-data-from-postgresql#Start, schedule, and set alerts on your pipeline]] |
| s6 | Verify successful data ingestion | L310-318 | prose, image | The list view on the pipeline details page shows the number of records processed as data is ingested. | [[dbx-ingest-data-from-postgresql#Verify successful data ingestion]] |
| s7 | Additional resources | L319-327 | list | PostgreSQL connector FAQs; PostgreSQL connector limitations; Maintain PostgreSQL ingestion pipelines; PostgreSQL connector reference; Troubleshoot PostgreSQL ingestion; Common patterns for managed ingestion pipelines | [[dbx-ingest-data-from-postgresql#Additional resources]] |
