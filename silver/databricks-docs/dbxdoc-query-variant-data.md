---
doc_id: dbxdoc-query-variant-data
title: "Query variant data"
bronze: "bronze/databricks-docs-de-associate/Query variant data.md"
bronze_sha1: bb1124e4a4d0
source_url: https://docs.databricks.com/aws/en/semi-structured/variant
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Query variant data

Trang tài liệu chính thức Databricks (AWS). Learn how to query semi-structured data stored as VARIANT with Databricks. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, callout | This article describes how you can query and transform semi-structured data stored as VARIANT. | [[dbx-query-variant-data#Giới thiệu]] |
| s1 | Create a table with a variant column | L22-152 | prose, code:python, code:sql | To create a variant column, use the parse_json function (SQL or Python). Contains code python, sql. | [[dbx-query-variant-data#Create a table with a variant column]] |
| s2 | Query fields in a variant column | L153-172 | prose, code:python, code:sql | To extract fields from a variant column, use the variant_get function (SQL or Python) specifying the name of the JSON field in your extraction path. Contains code python, sql. | [[dbx-query-variant-data#Query fields in a variant column]] |
| s3 | › SQL shorthand for variant_get | L173-213 | prose, list, code:sql×2, code:text×2, code:python | The SQL syntax for querying JSON strings and other complex data types on Databricks applies to VARIANT data, including the following: Use : to select top level fields. Contains code sql×2, text×2, python. | [[dbx-query-variant-data#SQL shorthand for variant_get]] |
| s4 | › Extract variant nested fields | L214-254 | prose, code:python×2, code:sql×2, code:text | To extract nested fields from a variant column, specify them using dot notation or brackets. Contains code python×2, sql×2, text. | [[dbx-query-variant-data#Extract variant nested fields]] |
| s5 | › Extract values from variant arrays | L255-285 | prose, code:python, code:sql, code:text | To extract elements from arrays, index with brackets. Contains code python, sql, text. | [[dbx-query-variant-data#Extract values from variant arrays]] |
| s6 | › Working with variants in Python | L286-363 | prose, code:python×8, code:text×6 | You can extract variants from Spark DataFrames into Python as VariantVal and work with them individually using the toPython and toJson methods. Contains code python×8, text×6. | [[dbx-query-variant-data#Working with variants in Python]] |
| s7 | Return the schema of a variant | L364-444 | prose, code:python×3, code:sql×3, code:text×2 | To return the schema of a variant, use the schema_of_variant function (SQL or Python). Contains code python×3, sql×3, text×2. | [[dbx-query-variant-data#Return the schema of a variant]] |
| s8 | Flatten variant objects and arrays | L445-480 | prose, code:python×2, code:sql×2 | The variant_explode table-valued generator function (SQL or Python) can be used to flatten variant arrays and objects. Contains code python×2, sql×2. | [[dbx-query-variant-data#Flatten variant objects and arrays]] |
| s9 | Variant type casting rules | L481-563 | prose, table, callout, code:python×2, code:text×3, code:sql×3 | You can store arrays and scalars using VARIANT type. Contains table columns Source type, Behavior; code python×2, text×3, sql×3. | [[dbx-query-variant-data#Variant type casting rules]] |
| s10 | Variant null rules | L564-612 | prose, list, code:python, code:text×2, code:sql | Use the is_variant_null function (SQL or Python) to determine if the variant value is a variant null. Contains code python, text×2, sql. | [[dbx-query-variant-data#Variant null rules]] |
| s11 | Additional resources | L613-617 | list | How is variant different than JSON strings?: For a comparison of VARIANT and JSON strings, including migration guidance for users moving from JSON string storage. | [[dbx-query-variant-data#Additional resources]] |
