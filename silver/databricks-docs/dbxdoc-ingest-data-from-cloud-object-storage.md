---
doc_id: dbxdoc-ingest-data-from-cloud-object-storage
title: "Ingest data from cloud object storage"
bronze: "bronze/databricks-docs-de-associate/Ingest data from cloud object storage.md"
bronze_sha1: fe2d97413f5d
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Ingest data from cloud object storage

Trang tài liệu chính thức Databricks (AWS). Learn about options for data ingestion from cloud object storage. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | This article lists the ways you can configure incremental ingestion from cloud object storage. | [[dbx-ingest-data-from-cloud-object-storage#Giới thiệu]] |
| s1 | Add data UI | L17-20 | prose | To learn how to use the add data UI to create a managed table from data in cloud object storage, see Load data using a Unity Catalog external location. | [[dbx-ingest-data-from-cloud-object-storage#Add data UI]] |
| s2 | Notebook or SQL editor | L21-24 | prose | This section describes options for configuring incremental ingestion from cloud object storage using a notebook or the Databricks SQL editor. | [[dbx-ingest-data-from-cloud-object-storage#Notebook or SQL editor]] |
| s3 | › Auto Loader | L25-28 | prose | Auto Loader incrementally and efficiently processes new data files as they arrive in cloud storage without additional setup. | [[dbx-ingest-data-from-cloud-object-storage#Auto Loader]] |
| s4 | › COPY INTO | L29-32 | prose | With COPY INTO, SQL users can idempotently and incrementally ingest data from cloud object storage into Delta tables. | [[dbx-ingest-data-from-cloud-object-storage#COPY INTO]] |
| s5 | › When to use COPY INTO and when to use Auto Loader | L33-45 | prose, list | Here are a few things to consider when choosing between Auto Loader and COPY INTO: If you're going to ingest files in the order of thousands over time, you can use COPY INTO. | [[dbx-ingest-data-from-cloud-object-storage#When to use COPY INTO and when to use Auto Loader]] |
| s6 | › Automate ETL with Lakeflow pipelines and Auto Loader | L46-53 | prose, list | You can simplify deployment of scalable, incremental ingestion infrastructure with Auto Loader and Lakeflow pipelines. | [[dbx-ingest-data-from-cloud-object-storage#Automate ETL with Lakeflow pipelines and Auto Loader]] |
| s7 | Third-party ingestion tools | L54-57 | prose | Databricks validates technology partner integrations that enable you to ingest from various sources, including cloud object storage. | [[dbx-ingest-data-from-cloud-object-storage#Third-party ingestion tools]] |
