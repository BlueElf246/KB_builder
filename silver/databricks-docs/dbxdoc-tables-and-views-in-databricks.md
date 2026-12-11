---
doc_id: dbxdoc-tables-and-views-in-databricks
title: "Tables and views in Databricks"
bronze: "bronze/databricks-docs-de-associate/Tables and views in Databricks.md"
bronze_sha1: 3a342756ff73
source_url: https://docs.databricks.com/aws/en/data-engineering/tables-views
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Tables and views in Databricks

Trang tài liệu chính thức Databricks (AWS). Compare tables, views, materialized views, and streaming tables in Databricks: how each stores and serves data, and when to use each one. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Tables, views, materialized views, and streaming tables are the core data objects for data engineering in Databricks, each with different storage and refresh behavior. | [[dbx-tables-and-views-in-databricks#Giới thiệu]] |
| s1 | Table | L15-18 | prose | A table is a structured dataset stored in a specific location. | [[dbx-tables-and-views-in-databricks#Table]] |
| s2 | View | L19-22 | prose | A view is a virtual table defined by a query that does not store data and can present data from one or more tables in a specific format or abstraction. | [[dbx-tables-and-views-in-databricks#View]] |
| s3 | Materialized view | L23-26 | prose | Similar to a view, a materialized view is defined by a query. | [[dbx-tables-and-views-in-databricks#Materialized view]] |
| s4 | Streaming table | L27-30 | prose | A streaming table is a type of Unity Catalog managed table that includes the processing logic using flows to define it. | [[dbx-tables-and-views-in-databricks#Streaming table]] |
| s5 | Materialized view vs. streaming table | L31-34 | prose | Materialized views and streaming tables are two common data objects used for data engineering. | [[dbx-tables-and-views-in-databricks#Materialized view vs. streaming table]] |
