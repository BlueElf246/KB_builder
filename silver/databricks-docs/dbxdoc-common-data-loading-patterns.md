---
doc_id: dbxdoc-common-data-loading-patterns
title: "Common data loading patterns"
bronze: "bronze/databricks-docs-de-associate/Common data loading patterns.md"
bronze_sha1: 7f185a3a520b
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/patterns
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Common data loading patterns

Trang tài liệu chính thức Databricks (AWS). Learn common data loading patterns leveraging Auto Loader. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Auto Loader simplifies a number of common data ingestion tasks. | [[dbx-common-data-loading-patterns#Giới thiệu]] |
| s1 | Ingest data from cloud object storage as variant | L15-18 | prose | Auto Loader can load all data from the supported file sources as a single VARIANT column in a target table. | [[dbx-common-data-loading-patterns#Ingest data from cloud object storage as variant]] |
| s2 | Filtering directories or files using glob patterns | L19-93 | prose, table, callout, code:python×2, code:scala×2 | Glob patterns can be used for filtering directories and files when provided in the path. Contains table columns Pattern, Description; code python×2, scala×2. | [[dbx-common-data-loading-patterns#Filtering directories or files using glob patterns]] |
| s3 | Enable easy ETL | L94-123 | prose, code:python, code:scala | An easy way to get your data into Delta Lake without losing any data is to use the following pattern and enabling schema inference with Auto Loader. Contains code python, scala. | [[dbx-common-data-loading-patterns#Enable easy ETL]] |
| s4 | Prevent data loss in well-structured data | L124-161 | prose, code:python×2, code:scala | When you know your schema but want to capture unexpected data, Databricks recommends using the rescuedDataColumn. Contains code python×2, scala. | [[dbx-common-data-loading-patterns#Prevent data loss in well-structured data]] |
| s5 | Enable flexible semi-structured data pipelines | L162-195 | prose, code:python, code:scala | When you're receiving data from a vendor that introduces new columns to the information they provide, you may not be aware of exactly when they do it, or you may not have the bandwidth to update your data pipeline. Contains code python, scala. | [[dbx-common-data-loading-patterns#Enable flexible semi-structured data pipelines]] |
| s6 | Transform nested JSON data | L196-231 | prose, code:python, code:scala | Because Auto Loader infers the top level JSON columns as strings, you can be left with nested JSON objects that require further transformations. Contains code python, scala. | [[dbx-common-data-loading-patterns#Transform nested JSON data]] |
| s7 | Infer nested JSON data | L232-257 | prose, code:python, code:scala | When you have nested data, you can use the cloudFiles.inferColumnTypes option to infer the nested structure of your data and other column types. Contains code python, scala. | [[dbx-common-data-loading-patterns#Infer nested JSON data]] |
| s8 | Load CSV files without headers | L258-281 | prose, code:python, code:scala | The following example shows how to load CSV files without headers using Auto Loader. Contains code python, scala. | [[dbx-common-data-loading-patterns#Load CSV files without headers]] |
| s9 | Enforce a schema on CSV files with headers | L282-307 | prose, code:python, code:scala | The following example shows how to enforce a schema on CSV files that include headers. Contains code python, scala. | [[dbx-common-data-loading-patterns#Enforce a schema on CSV files with headers]] |
| s10 | Ingest image or binary data to Delta Lake for ML | L308-333 | prose, code:python, code:scala | Once the data is stored in Delta Lake, you can run distributed inference on the data. Contains code python, scala. | [[dbx-common-data-loading-patterns#Ingest image or binary data to Delta Lake for ML]] |
| s11 | Auto Loader syntax for Lakeflow pipelines | L334-433 | prose, callout, code:python×2, code:sql×4 | Lakeflow pipelines provide slightly modified Python syntax for Auto Loader and add SQL support for Auto Loader. Contains code python×2, sql×4. | [[dbx-common-data-loading-patterns#Auto Loader syntax for Lakeflow pipelines]] |
| s12 | Additional resources | L434-439 | list | What is Auto Loader? Configure schema inference and evolution in Auto Loader; Spark Declarative Pipelines on Lakeflow | [[dbx-common-data-loading-patterns#Additional resources]] |
