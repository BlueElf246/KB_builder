---
doc_id: dbxdoc-common-data-loading-patterns-using-copy-into
title: "Common data loading patterns using COPY INTO"
bronze: "bronze/databricks-docs-de-associate/Common data loading patterns using COPY INTO.md"
bronze_sha1: 9cb520754e8b
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/examples
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Common data loading patterns using COPY INTO

Trang tài liệu chính thức Databricks (AWS). Learn common patterns for using COPY INTO to load data to Delta Lake. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | Learn common patterns for using COPY INTO to load data from file sources into Delta Lake. | [[dbx-common-data-loading-patterns-using-copy-into#Giới thiệu]] |
| s1 | Create target tables for COPY INTO | L19-31 | prose, code:sql | COPY INTO must target an existing Delta table. Contains code sql. | [[dbx-common-data-loading-patterns-using-copy-into#Create target tables for COPY INTO]] |
| s2 | Load JSON data using COPY INTO | L32-48 | prose, code:sql | The following example loads JSON data from five files in Amazon S3 (S3) into the Delta table called my_json_data. Contains code sql. | [[dbx-common-data-loading-patterns-using-copy-into#Load JSON data using COPY INTO]] |
| s3 | Load Avro data using COPY INTO | L49-59 | prose, code:sql | The following example loads Avro data in S3 using additional SQL expressions as part of the SELECT statement. Contains code sql. | [[dbx-common-data-loading-patterns-using-copy-into#Load Avro data using COPY INTO]] |
| s4 | Load CSV files using COPY INTO | L60-80 | prose, code:sql | The following example loads CSV files from S3 under s3://bucket/base/path/folder1 into a Delta table. Contains code sql. | [[dbx-common-data-loading-patterns-using-copy-into#Load CSV files using COPY INTO]] |
| s5 | Schema inference and evolution using COPY INTO | L81-84 | prose | This section provides examples for common schema inference and evolution configurations using COPY INTO. | [[dbx-common-data-loading-patterns-using-copy-into#Schema inference and evolution using COPY INTO]] |
| s6 | › Syntax | L85-105 | prose, list, code:sql | The following FORMAT_OPTIONS are available to infer the input schema automatically with COPY INTO: inferSchema: Whether to infer the data types of the parsed records or to assume all columns are of StringType. Contains code sql. | [[dbx-common-data-loading-patterns-using-copy-into#Syntax]] |
| s7 | › Infer and evolve CSV schema | L106-123 | prose, code:sql | The following example creates a schemaless Delta table called my_pipe_data and loads pipe-delimited CSV with a header. Contains code sql. | [[dbx-common-data-loading-patterns-using-copy-into#Infer and evolve CSV schema]] |
| s8 | Ignore corrupt files while loading data | L124-142 | prose, callout, code:sql | If the data you're loading can't be read due to some corruption issue, those files can be skipped by setting ignoreCorruptFiles to true in the FORMAT_OPTIONS. Contains code sql. | [[dbx-common-data-loading-patterns-using-copy-into#Ignore corrupt files while loading data]] |
