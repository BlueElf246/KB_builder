---
doc_id: dbxdoc-streaming-tables
title: "Streaming tables"
bronze: "bronze/databricks-docs-de-associate/Streaming tables.md"
bronze_sha1: 7d11a64a8b27
source_url: https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Streaming tables

Trang tài liệu chính thức Databricks (AWS). A streaming table is a Delta table with built-in streaming and incremental processing, for append-only ingestion and low-latency streaming in pipelines. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-39 | prose, list, callout, image | A streaming table is a Delta table with additional support for streaming or incremental data processing. | [[dbx-streaming-tables#Giới thiệu]] |
| s1 | Streaming tables for ingestion | L40-53 | prose, callout, image | Streaming tables are designed for append-only data sources and process inputs only once. | [[dbx-streaming-tables#Streaming tables for ingestion]] |
| s2 | Streaming tables and low-latency streaming | L54-68 | prose, list | Streaming tables are designed for low-latency streaming over bounded state. | [[dbx-streaming-tables#Streaming tables and low-latency streaming]] |
| s3 | Streaming table limitations | L69-78 | prose, list | Streaming tables have the following limitations: Limited evolution: You can change the query without recomputing the entire dataset. | [[dbx-streaming-tables#Streaming table limitations]] |
| s4 | Additional resources | L79-83 | list | Load data in pipelines; Full refresh for streaming tables | [[dbx-streaming-tables#Additional resources]] |
