---
doc_id: dbxdoc-transform-complex-data-types
title: "Transform complex data types"
bronze: "bronze/databricks-docs-de-associate/Transform complex data types.md"
bronze_sha1: f9bea36f6e2c
source_url: https://docs.databricks.com/aws/en/semi-structured/complex-types
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Transform complex data types

Trang tài liệu chính thức Databricks (AWS). Transform nested and complex data types in Databricks using dot notation, explode, arrays, maps, and JSON conversion in SQL and PySpark. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | While working with nested data types, Databricks optimizes certain transformations out-of-the-box. | [[dbx-transform-complex-data-types#Giới thiệu]] |
| s1 | Dot notation for accessing nested data | L15-30 | prose, code:python, code:sql | You can use dot notation (.) to access a nested field. Contains code python, sql. | [[dbx-transform-complex-data-types#Dot notation for accessing nested data]] |
| s2 | Select all nested fields | L31-49 | prose, callout, code:python, code:sql | Use the star operator (*) to select all fields within a given field. Contains code python, sql. | [[dbx-transform-complex-data-types#Select all nested fields]] |
| s3 | Create a new nested field | L50-67 | prose, code:python, code:sql | Use the struct() function to create a new nested field. Contains code python, sql. | [[dbx-transform-complex-data-types#Create a new nested field]] |
| s4 | Nest all fields into a column | L68-85 | prose, code:python, code:sql | Use the star operator (*) to nest all fields from a data source as a single column. Contains code python, sql. | [[dbx-transform-complex-data-types#Nest all fields into a column]] |
| s5 | Select a named field from a nested column | L86-103 | prose, code:python, code:sql | Use square brackets [] to select nested fields from a column. Contains code python, sql. | [[dbx-transform-complex-data-types#Select a named field from a nested column]] |
| s6 | Explode nested elements from a map or array | L104-139 | prose, code:python×2, code:sql×2 | Use the explode() function to unpack values from ARRAY and MAP type columns. Contains code python×2, sql×2. | [[dbx-transform-complex-data-types#Explode nested elements from a map or array]] |
| s7 | Create an array from a list or set | L140-162 | prose, callout, code:python, code:sql | Use the functions collect_list() or collect_set() to transform the values of a column into an array. Contains code python, sql. | [[dbx-transform-complex-data-types#Create an array from a list or set]] |
| s8 | Select a column from a map in an array | L163-191 | prose, code:json, code:python, code:sql | You can also use dot notation (.) to access fields in maps that are contained within an array. Contains code json, python, sql. | [[dbx-transform-complex-data-types#Select a column from a map in an array]] |
| s9 | Transform nested data to JSON | L192-228 | prose, callout, code:python×2, code:sql×2 | Use the to_json function to convert a complex data type to JSON. Contains code python×2, sql×2. | [[dbx-transform-complex-data-types#Transform nested data to JSON]] |
| s10 | Transform JSON data to complex data | L229-251 | prose, callout, code:python, code:sql | Use the from_json function to convert JSON data to native complex data types. Contains code python, sql. | [[dbx-transform-complex-data-types#Transform JSON data to complex data]] |
