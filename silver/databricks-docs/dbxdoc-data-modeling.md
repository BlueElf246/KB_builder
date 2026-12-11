---
doc_id: dbxdoc-data-modeling
title: "Data modeling"
bronze: "bronze/databricks-docs-de-associate/Data modeling.md"
bronze_sha1: a474a9297857
source_url: https://docs.databricks.com/aws/en/transform/data-modeling
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Data modeling

Trang tài liệu chính thức Databricks (AWS). Data modeling on Databricks: how transactions, keys, joins, and normalization affect query performance, compute, and storage costs for Delta tables. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | Data modeling decisions depend on how your organization and workloads use tables, and the model you choose affects query performance, compute costs, and storage costs. | [[dbx-data-modeling#Giới thiệu]] |
| s1 | Database management concepts | L20-23 | prose | A lakehouse built with Databricks shares many components and concepts with other enterprise data warehousing systems. | [[dbx-data-modeling#Database management concepts]] |
| s2 | › Transactions on Databricks | L24-29 | prose | By default, Databricks scopes transactions to individual tables. | [[dbx-data-modeling#Transactions on Databricks]] |
| s3 | › Primary and foreign keys on Databricks | L30-33 | prose | Primary and foreign keys are informational and not enforced. | [[dbx-data-modeling#Primary and foreign keys on Databricks]] |
| s4 | › Joins on Databricks | L34-42 | prose, callout | Joins can introduce processing bottlenecks in any database design. | [[dbx-data-modeling#Joins on Databricks]] |
| s5 | › Working with nested and complex data types | L43-46 | prose | Databricks supports working with semi-structured data sources including JSON, Avro, and Protobuf, and storing complex data as structs, JSON strings, and maps and arrays. | [[dbx-data-modeling#Working with nested and complex data types]] |
| s6 | › Normalized data models | L47-54 | prose | Databricks can work well with any data model. | [[dbx-data-modeling#Normalized data models]] |
