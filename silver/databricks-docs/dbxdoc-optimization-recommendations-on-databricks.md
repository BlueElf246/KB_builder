---
doc_id: dbxdoc-optimization-recommendations-on-databricks
title: "Optimization recommendations on Databricks"
bronze: "bronze/databricks-docs-de-associate/Optimization recommendations on Databricks.md"
bronze_sha1: 28c40a9ceeea
source_url: https://docs.databricks.com/aws/en/optimizations
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Optimization recommendations on Databricks

Trang tài liệu chính thức Databricks (AWS). Speed up Databricks workloads with automatic optimizations, such as disk caching and AQE, and ones you configure, such as range joins and isolation levels. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Slow queries and high compute costs usually come from a few root causes: reading more data than a query needs, shuffling data between nodes, choosing a poor query plan, or rewriting files that didn't change. | [[dbx-optimization-recommendations-on-databricks#Giới thiệu]] |
| s1 | Start with these recommendations | L17-26 | prose, list | These choices deliver the biggest performance gains for most workloads. | [[dbx-optimization-recommendations-on-databricks#Start with these recommendations]] |
| s2 | Automatic optimizations | L27-38 | prose, list | These optimizations are on by default. | [[dbx-optimization-recommendations-on-databricks#Automatic optimizations]] |
| s3 | Optimizations you configure | L39-50 | prose, list, callout | These optimizations require you to turn them on, tune them, or change table configuration. | [[dbx-optimization-recommendations-on-databricks#Optimizations you configure]] |
| s4 | Other performance features | L51-58 | list | Higher order functions have built-in, optimized performance for many operations that don't have common Spark operators. | [[dbx-optimization-recommendations-on-databricks#Other performance features]] |
| s5 | Diagnose slow or expensive workloads | L59-62 | prose | If a workload is slower or more expensive than expected and you don't know why, use the Spark UI to find the bottleneck before you change configuration. | [[dbx-optimization-recommendations-on-databricks#Diagnose slow or expensive workloads]] |
