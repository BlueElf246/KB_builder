---
doc_id: dbxdoc-query-json-strings
title: "Query JSON strings"
bronze: "bronze/databricks-docs-de-associate/Query JSON strings.md"
bronze_sha1: 1d1a148f230d
source_url: https://docs.databricks.com/aws/en/semi-structured/json
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Query JSON strings

Trang tài liệu chính thức Databricks (AWS). Learn how to easily query semi-structured JSON string data with Databricks. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | This article describes the Databricks SQL operators you can use to query and transform semi-structured data stored as JSON strings. | [[dbx-query-json-strings#Giới thiệu]] |
| s1 | Create a table with highly nested data | L20-73 | prose, code:sql | Run the following query to create a table with highly nested data. Contains code sql. | [[dbx-query-json-strings#Create a table with highly nested data]] |
| s2 | Extract a top-level column | L74-124 | prose, callout, code:sql×3, code:text×4 | To extract a column, specify the name of the JSON field in your extraction path. Contains code sql×3, text×4. | [[dbx-query-json-strings#Extract a top-level column]] |
| s3 | Extract nested fields | L125-158 | prose, code:sql×2, code:text×2 | You specify nested fields through dot notation or using brackets. Contains code sql×2, text×2. | [[dbx-query-json-strings#Extract nested fields]] |
| s4 | Extract values from arrays | L159-219 | prose, callout, code:sql×3, code:text×3 | You index elements in arrays with brackets. Contains code sql×3, text×3. | [[dbx-query-json-strings#Extract values from arrays]] |
| s5 | Cast values | L220-265 | prose, code:sql×3, code:text×3 | You can use :: to cast values to basic data types. Contains code sql×3, text×3. | [[dbx-query-json-strings#Cast values]] |
| s6 | NULL behavior | L266-280 | prose, code:sql, code:text | When a JSON field exists with a null value, you will receive a SQL null value for that column, not a null text value. Contains code sql, text. | [[dbx-query-json-strings#NULL behavior]] |
| s7 | Transform nested data using Spark SQL operators | L281-286 | prose | Apache Spark has a number of built-in functions for working with complex and nested data. | [[dbx-query-json-strings#Transform nested data using Spark SQL operators]] |
