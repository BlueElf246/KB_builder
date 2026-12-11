---
doc_id: dbxdoc-clean-and-validate-data-with-batch-or-stream-processing
title: "Clean and validate data with batch or stream processing"
bronze: "bronze/databricks-docs-de-associate/Clean and validate data with batch or stream processing.md"
bronze_sha1: 4e4dac2e7492
source_url: https://docs.databricks.com/aws/en/transform/validate
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Clean and validate data with batch or stream processing

Trang tài liệu chính thức Databricks (AWS). Clean and validate data on Databricks using schema enforcement, table constraints, Lakeflow pipelines expectations, data monitoring, and custom business logic. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Cleaning and validating data is essential for ensuring the quality of data assets in a lakehouse. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Giới thiệu]] |
| s1 | Schema enforcement on Databricks | L15-22 | prose | Delta Lake provides semantics to enforce schema and constraint checks on write, which provides guarantees around data quality for tables in a lakehouse. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Schema enforcement on Databricks]] |
| s2 | Table constraints | L23-34 | prose | Constraints can take the form of informational primary key and foreign key constraints, or enforced constraints. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Table constraints]] |
| s3 | › Deal with null or missing values | L35-38 | prose | *NOT NULL can be enforced on Delta tables. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Deal with null or missing values]] |
| s4 | › Pattern enforcement | L39-52 | prose, code:sql | Regular expressions (regex) can be used to enforce expected patterns in a data field. Contains code sql. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Pattern enforcement]] |
| s5 | › Value enforcement | L53-66 | prose, code:sql | Constraints can be used to enforce value ranges on columns in a table. Contains code sql. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Value enforcement]] |
| s6 | Define and configure expectations using Lakeflow pipelines | L67-70 | prose | Lakeflow pipelines allow you to define expectations when declaring materialized views or streaming tables. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Define and configure expectations using Lakeflow pipelines]] |
| s7 | Data monitoring | L71-74 | prose | Databricks provides data quality monitoring services, which let you monitor the statistical properties and quality of the data in all of the tables in your account. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Data monitoring]] |
| s8 | Cast data types | L75-84 | prose, list | When inserting or updating data in a table, Databricks casts data types when it can do so safely without losing information. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Cast data types]] |
| s9 | Custom business logic | L85-118 | prose, callout, code:sql×2 | You can use filters and WHERE clauses to define custom logic that quarantines bad records and prevents them from propagating to downstream tables. Contains code sql×2. | [[dbx-clean-and-validate-data-with-batch-or-stream-processing#Custom business logic]] |
