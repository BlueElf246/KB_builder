---
doc_id: dbxdoc-create-a-query-based-ingestion-pipeline
title: "Create a query-based ingestion pipeline"
bronze: "bronze/databricks-docs-de-associate/Create a query-based ingestion pipeline.md"
bronze_sha1: 3021bea9892e
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/query-based-pipeline
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-03
---

# Create a query-based ingestion pipeline

Trang tài liệu chính thức Databricks (AWS). Learn how to create a query-based ingestion pipeline in Lakeflow Connect using the Databricks UI or Declarative Automation Bundles.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This page shows how to create a query-based ingestion pipeline in Lakeflow Connect. | [[dbx-create-a-query-based-ingestion-pipeline#Giới thiệu]] |
| s1 | Requirements | L15-24 | prose, list | Before you create a query-based ingestion pipeline, you must meet the following requirements: Unity Catalog is enabled for your Databricks workspace. | [[dbx-create-a-query-based-ingestion-pipeline#Requirements]] |
| s2 | Option 1: Foreign connection ingestion | L25-191 | prose, list, callout, code:bash×4, code:yaml×6 | Use this approach when you have a connection that stores authentication credentials for the source database. Contains code bash×4, yaml×6. | [[dbx-create-a-query-based-ingestion-pipeline#Option 1: Foreign connection ingestion]] |
| s3 | Option 2: Foreign catalog ingestion | L192-363 | prose, list, callout, code:bash×4, code:yaml×6 | Use this approach when you want to ingest from a foreign catalog registered in Lakehouse Federation. Contains code bash×4, yaml×6. | [[dbx-create-a-query-based-ingestion-pipeline#Option 2: Foreign catalog ingestion]] |
| s4 | Configure incremental tracking | L364-376 | prose, list | Query-based connectors use a cursor column to determine which rows are new or updated after the last pipeline run. | [[dbx-create-a-query-based-ingestion-pipeline#Configure incremental tracking]] |
| s5 | Configure history tracking (SCD) | L377-380 | prose | Query-based pipelines support three history tracking modes: Off (SCD_TYPE_1, default), On (SCD_TYPE_2), and Append only (APPEND_ONLY). | [[dbx-create-a-query-based-ingestion-pipeline#Configure history tracking (SCD)]] |
| s6 | Common patterns | L381-384 | prose | For advanced pipeline configurations, see Common patterns for managed ingestion pipelines. | [[dbx-create-a-query-based-ingestion-pipeline#Common patterns]] |
| s7 | Additional resources | L385-390 | list | Query-based connector limitations; Query-based connector reference; Troubleshoot query-based connectors | [[dbx-create-a-query-based-ingestion-pipeline#Additional resources]] |
