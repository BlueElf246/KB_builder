---
doc_id: dbxdoc-ingest-with-sql-and-spark-apis
title: "Ingest with SQL and Spark APIs"
bronze: "bronze/databricks-docs-de-associate/Ingest with SQL and Spark APIs.md"
bronze_sha1: 3a2a243e2de7
source_url: https://docs.databricks.com/aws/en/ingestion
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Ingest with SQL and Spark APIs

Trang tài liệu chính thức Databricks (AWS). Learn how to ingest data into Databricks Lakeflow Connect using SQL and Spark APIs for more customizable ingestion pipelines than managed connectors. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This page describes how to ingest data into Databricks Lakeflow Connect using SQL and Spark APIs, which offer higher levels of ingestion pipeline customization compared to the managed connectors. | [[dbx-ingest-with-sql-and-spark-apis#Giới thiệu]] |
| s1 | Layers of the ETL stack | L15-31 | prose, table, image | Some connectors operate at one level of the ETL stack. Contains table columns Layer, Description. | [[dbx-ingest-with-sql-and-spark-apis#Layers of the ETL stack]] |
| s2 | Choose an option | L32-46 | prose, table | The following table lists SQL and Spark ingestion options by data source and level of pipeline customization. Contains table columns Source, More customization, Some customization, More automation. | [[dbx-ingest-with-sql-and-spark-apis#Choose an option]] |
| s3 | Ingestion schedules | L47-55 | prose, table | You can configure ingestion pipelines to run on a recurring schedule or continuously. Contains table columns Use case, Pipeline mode. | [[dbx-ingest-with-sql-and-spark-apis#Ingestion schedules]] |
