---
doc_id: dbxdoc-aggregate-data-on-databricks
title: "Aggregate data on Databricks"
bronze: "bronze/databricks-docs-de-associate/Aggregate data on Databricks.md"
bronze_sha1: df960764fa5a
source_url: https://docs.databricks.com/aws/en/transform/aggregation
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Aggregate data on Databricks

Trang tài liệu chính thức Databricks (AWS). Learn the basics of data aggregation on Databricks. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This article introduces the general semantics for aggregation and discusses the differences between results computed using batch queries, materialized views, and streaming. | [[dbx-aggregate-data-on-databricks#Giới thiệu]] |
| s1 | Batch aggregates | L15-22 | prose | Batch aggregation is the default behavior observed when running an ad hoc query in SQL or processing data with Apache Spark DataFrames. | [[dbx-aggregate-data-on-databricks#Batch aggregates]] |
| s2 | Stateful aggregates | L23-32 | prose | Aggregates defined in streaming workloads are stateful. | [[dbx-aggregate-data-on-databricks#Stateful aggregates]] |
| s3 | Incremental aggregates | L33-36 | prose | You can use materialized views to compute many aggregate values incrementally. | [[dbx-aggregate-data-on-databricks#Incremental aggregates]] |
| s4 | Approximate aggregates | L37-50 | prose, list | While Databricks excels at computing on extremely large datasets, using approximation for aggregates can accelerate query processing and reduce costs when you don't require precise results. | [[dbx-aggregate-data-on-databricks#Approximate aggregates]] |
| s5 | Monitor datasets using aggregate statistics | L51-54 | prose | Data profiling uses aggregate statistics and data distributions to track data quality over time. | [[dbx-aggregate-data-on-databricks#Monitor datasets using aggregate statistics]] |
