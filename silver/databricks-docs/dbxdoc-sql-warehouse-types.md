---
doc_id: dbxdoc-sql-warehouse-types
title: "SQL warehouse types"
bronze: "bronze/databricks-docs-de-associate/SQL warehouse types.md"
bronze_sha1: fb47abc25de0
source_url: https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-types
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# SQL warehouse types

Trang tài liệu chính thức Databricks (AWS). Compare serverless, pro, classic, and Lakehouse Real-Time SQL warehouse types on Databricks by performance features, use cases, and defaults. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Databricks SQL supports serverless, pro, and classic types. | [[dbx-sql-warehouse-types#Giới thiệu]] |
| s1 | Performance capabilities by type | L17-34 | prose, list, table, callout | Each SQL warehouse type has different performance capabilities. Contains table columns Warehouse type, Photon Engine, Predictive IO, Intelligent Workload Management. | [[dbx-sql-warehouse-types#Performance capabilities by type]] |
| s2 | Performance differences between SQL warehouse types | L35-38 | prose | Each SQL warehouse type has different performance characteristics. | [[dbx-sql-warehouse-types#Performance differences between SQL warehouse types]] |
| s3 | › Serverless SQL warehouses | L39-58 | prose, list, callout | Using the Databricks serverless architecture, a serverless SQL warehouse supports all of the performance features of Databricks SQL. | [[dbx-sql-warehouse-types#Serverless SQL warehouses]] |
| s4 | › Pro SQL warehouses | L59-67 | prose, list | A pro SQL warehouse supports Photon and Predictive IO, but does not support Intelligent Workload Management. | [[dbx-sql-warehouse-types#Pro SQL warehouses]] |
| s5 | › Classic SQL warehouses | L68-76 | prose, callout | A classic SQL warehouse supports Photon but does not support Predictive IO or Intelligent Workload Management. | [[dbx-sql-warehouse-types#Classic SQL warehouses]] |
| s6 | › Lakehouse Real-Time SQL warehouses | L77-85 | prose, callout | Lakehouse Real-Time (Lakehouse//RT) is in Beta. | [[dbx-sql-warehouse-types#Lakehouse Real-Time SQL warehouses]] |
| s7 | Identify the type of a SQL warehouse | L86-89 | prose | To see the type of an existing SQL warehouse, look at its type label. | [[dbx-sql-warehouse-types#Identify the type of a SQL warehouse]] |
| s8 | What are the warehouse type defaults? | L90-106 | prose, list, callout | For workspaces in regions that support serverless SQL warehouses and satisfy the requirements: Using the UI, the default SQL warehouse type is serverless. | [[dbx-sql-warehouse-types#What are the warehouse type defaults?]] |
