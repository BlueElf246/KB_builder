---
doc_id: dbxdoc-approx-count-distinct
title: "approx_count_distinct"
bronze: "bronze/databricks-docs-de-associate/approx_count_distinct.md"
bronze_sha1: 6975c2053920
source_url: https://docs.databricks.com/aws/en/pyspark/reference/functions/approx_count_distinct
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# approx_count_distinct

Trang tài liệu chính thức Databricks (AWS). approx\\_count\\_distinct function in PySpark: Returns a new Column, which estimates the approximate distinct count of elements in a specified column or a group of columns. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Returns a new Column, which estimates the approximate distinct count of elements in a specified column or a group of columns. | [[dbx-approx-count-distinct#Giới thiệu]] |
| s1 | Syntax | L15-22 | code:python | Contains code python. | [[dbx-approx-count-distinct#Syntax]] |
| s2 | Parameters | L23-29 | table | Contains table columns Parameter, Type, Description. | [[dbx-approx-count-distinct#Parameters]] |
| s3 | Returns | L30-33 | prose | pyspark.sql.Column: A new Column object representing the approximate unique count. | [[dbx-approx-count-distinct#Returns]] |
| s4 | Examples | L34-99 | prose, code:python×4, code:output×4 | *Example 1: Counting distinct values in a single column DataFrame representing integers *Example 2: Counting distinct values in a single column DataFrame representing strings *Example 3: Counting distinct values in a… Contains code python×4, output×4. | [[dbx-approx-count-distinct#Examples]] |
