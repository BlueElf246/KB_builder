---
doc_id: dbxdoc-create-or-modify-a-table-using-file-upload
title: "Create or modify a table using file upload"
bronze: "bronze/databricks-docs-de-associate/Create or modify a table using file upload.md"
bronze_sha1: 6916a8b856b3
source_url: https://docs.databricks.com/aws/en/ingestion/create-or-modify-table
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Create or modify a table using file upload

Trang tài liệu chính thức Databricks (AWS). Learn about uploading data and creating tables using the Create or modify a table using file upload page. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-31 | prose, list, callout | The Create or modify a table using file upload page allows you to upload CSV, TSV, JSON, Avro, Parquet, Excel, or text files to create or overwrite a managed Delta Lake table. | [[dbx-create-or-modify-a-table-using-file-upload#Giới thiệu]] |
| s1 | Upload the file | L32-40 | prose, list, callout | Click New Icon New > Add or upload data. | [[dbx-create-or-modify-a-table-using-file-upload#Upload the file]] |
| s2 | Preview, configure, and create a table | L41-61 | prose, list, callout | You can upload data to the staging area without connecting to compute resources, but you must select an active compute resource to preview and configure your table. | [[dbx-create-or-modify-a-table-using-file-upload#Preview, configure, and create a table]] |
| s3 | Format options | L62-90 | prose, list, callout | Format options depend on the file format you upload. | [[dbx-create-or-modify-a-table-using-file-upload#Format options]] |
| s4 | Column names and types | L91-107 | prose, list, callout | You can edit column names and types. | [[dbx-create-or-modify-a-table-using-file-upload#Column names and types]] |
| s5 | › Supported data types | L108-123 | prose, table | The Create or modify a table using file upload page supports the following data types. Contains table columns Data Type, Description. | [[dbx-create-or-modify-a-table-using-file-upload#Supported data types]] |
| s6 | Known issues | L124-127 | prose | Casting BIGINT to non-castable types like DATE, such as dates in the format of 'yyyy', may trigger errors. | [[dbx-create-or-modify-a-table-using-file-upload#Known issues]] |
