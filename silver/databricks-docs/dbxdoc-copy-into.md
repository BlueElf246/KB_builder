---
doc_id: dbxdoc-copy-into
title: "COPY INTO"
bronze: "bronze/databricks-docs-de-associate/COPY INTO.md"
bronze_sha1: 262996697387
source_url: https://docs.databricks.com/aws/en/sql/language-manual/delta-copy-into
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# COPY INTO

Trang tài liệu chính thức Databricks (AWS). Load data from a file location into a Delta table with COPY INTO, a retryable, idempotent command in Databricks SQL and Databricks Runtime. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | *Applies to: check marked yes Databricks SQL check marked yes Databricks Runtime Loads data from a file location into a Delta table. | [[dbx-copy-into#Giới thiệu]] |
| s1 | Syntax | L17-34 | code:sql | Contains code sql. | [[dbx-copy-into#Syntax]] |
| s2 | Parameters | L35-107 | prose, list, table, callout | target_table; Identifies an existing Delta table. Contains table columns Pattern, Description. | [[dbx-copy-into#Parameters]] |
| s3 | Invoke COPY INTO concurrently | L108-114 | prose, list | COPY INTO supports concurrent invocations against the same table. | [[dbx-copy-into#Invoke COPY INTO concurrently]] |
| s4 | Access file metadata | L115-118 | prose | To learn how to access metadata for file-based data sources, see File metadata column. | [[dbx-copy-into#Access file metadata]] |
| s5 | Format options | L119-122 | prose | For options specific to each file format (JSON, CSV, XML, Parquet, Avro, text, ORC, and binary), see DataFrameReader options. | [[dbx-copy-into#Format options]] |
| s6 | Related articles | L123-133 | list | Credentials; DELETE; INSERT; MERGE; PARTITION; query; UPDATE; Get started using COPY INTO to load data | [[dbx-copy-into#Related articles]] |
