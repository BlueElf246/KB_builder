---
doc_id: dbxdoc-fully-refresh-target-tables
title: "Fully refresh target tables"
bronze: "bronze/databricks-docs-de-associate/Fully refresh target tables.md"
bronze_sha1: 8a7f619e33ab
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/full-refresh
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Fully refresh target tables

Trang tài liệu chính thức Databricks (AWS). Learn how to fully refresh target tables in your managed ingestion pipelines. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-25 | prose, table, callout | *Applies to: Green check icon SaaS connectors Green check icon Database connectors Green check icon Query-based connectors Fully refreshing the ingestion pipeline clears the data and state of the target tables, then… Contains table columns Interface, Instructions. | [[dbx-fully-refresh-target-tables#Giới thiệu]] |
| s1 | Full refresh behavior (SaaS and query-based connectors) | L26-31 | prose | *Applies to: Green check icon SaaS connectors Red X icon Database connectors Green check icon Query-based connectors SaaS and query-based connectors perform a standard full refresh: the pipeline clears the data and… | [[dbx-fully-refresh-target-tables#Full refresh behavior (SaaS and query-based connectors)]] |
| s2 | Full refresh behavior (CDC) | L32-49 | prose, list | *Applies to: Red X icon SaaS connectors Green check icon Database connectors Red X icon Query-based connectors When you trigger a full refresh of a table, Databricks optimizes the process to reduce downtime and… | [[dbx-fully-refresh-target-tables#Full refresh behavior (CDC)]] |
| s3 | Configure full refresh behavior for database connectors | L50-55 | prose | *Applies to: Red X icon SaaS connectors Green check icon Database connectors Red X icon Query-based connectors Learn how to configure full refresh behavior for managed ingestion pipelines with database connectors… | [[dbx-fully-refresh-target-tables#Configure full refresh behavior for database connectors]] |
| s4 | › Full refresh window | L56-65 | prose, table | A full refresh window lets you schedule when snapshot operations for full refresh occur. Contains table columns Request time, Window, Snapshot starts, Notes. | [[dbx-fully-refresh-target-tables#Full refresh window]] |
| s5 | › › Configuration parameters | L66-75 | prose, table | Configure the full refresh window in the ingestion_definition of your pipeline specification: Contains table columns Parameter, Type, Description, Required. | [[dbx-fully-refresh-target-tables#Configuration parameters]] |
| s6 | › › Example: Configure a full refresh window | L76-157 | prose, code:yaml, code:python | The following examples show how to add a full refresh window to your pipeline definition. Contains code yaml, python. | [[dbx-fully-refresh-target-tables#Example: Configure a full refresh window]] |
| s7 | › Auto full refresh policy | L158-170 | prose, list | To help maintain data consistency without manual intervention, an auto full refresh policy lets you automatically trigger a full refresh when the pipeline encounters unsupported DDL operations: Table truncate;… | [[dbx-fully-refresh-target-tables#Auto full refresh policy]] |
| s8 | › › Configuration parameters | L171-186 | prose, list, table | Configure auto full refresh at the pipeline level or table level in your pipeline specification: You can configure auto full refresh at multiple levels: Pipeline level: In… Contains table columns Parameter, Type, Description, Default. | [[dbx-fully-refresh-target-tables#Configuration parameters (2)]] |
| s9 | › › Example: Configure auto full refresh at the pipeline level | L187-267 | prose, code:yaml, code:python | The following examples show how to enable auto full refresh for all tables in a pipeline. Contains code yaml, python. | [[dbx-fully-refresh-target-tables#Example: Configure auto full refresh at the pipeline level]] |
| s10 | › › Example: Configure auto full refresh per table | L268-373 | prose, code:yaml, code:python | The following examples show how to enable auto full refresh at the pipeline level but disable it for specific tables. Contains code yaml, python. | [[dbx-fully-refresh-target-tables#Example: Configure auto full refresh per table]] |
