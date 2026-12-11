---
doc_id: dbxdoc-work-with-joins-on-databricks
title: "Work with joins on Databricks"
bronze: "bronze/databricks-docs-de-associate/Work with joins on Databricks.md"
bronze_sha1: c22193517d87
source_url: https://docs.databricks.com/aws/en/transform/join
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Work with joins on Databricks

Trang tài liệu chính thức Databricks (AWS). Learn common patterns for joining datasets on Databricks with batch or stream processing. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | Databricks supports ANSI standard join syntax. | [[dbx-work-with-joins-on-databricks#Giới thiệu]] |
| s1 | Differences between streaming and batch joins | L18-27 | prose | Joins on Databricks are either stateful or stateless. | [[dbx-work-with-joins-on-databricks#Differences between streaming and batch joins]] |
| s2 | Batch joins | L28-34 | prose, callout | Databricks supports standard SQL join syntax, including inner, outer, semi, anti, and cross joins. | [[dbx-work-with-joins-on-databricks#Batch joins]] |
| s3 | Stream-stream joins | L35-52 | prose, list | Joining two streaming data sources can present significant challenges in managing state information and reasoning about results computation and output. | [[dbx-work-with-joins-on-databricks#Stream-stream joins]] |
| s4 | Stream-static joins | L53-89 | prose, callout, code:python | The described behavior for stream-static joins assumes that the static data is stored using Delta Lake. Contains code python. | [[dbx-work-with-joins-on-databricks#Stream-static joins]] |
| s5 | Join hints on Databricks | L90-95 | prose | Apache Spark supports specifying join hints for range joins and skew joins. | [[dbx-work-with-joins-on-databricks#Join hints on Databricks]] |
