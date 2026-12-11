---
doc_id: dbxdoc-long-spark-stage-with-one-task
title: "Long Spark stage with one task"
bronze: "bronze/databricks-docs-de-associate/Long Spark stage with one task.md"
bronze_sha1: 892494b59e22
source_url: https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/one-spark-task
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Long Spark stage with one task

Trang tài liệu chính thức Databricks (AWS). A long Spark stage with only one task leaves the cluster idle. Fix common causes such as a window without PARTITION BY, gzip files, or coalesce(1). Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | A long-running stage with only one task has no parallelism. | [[dbx-long-spark-stage-with-one-task#Giới thiệu]] |
| s1 | Common causes and fixes | L17-27 | prose, list | A single-task stage most often has one of these causes. | [[dbx-long-spark-stage-with-one-task#Common causes and fixes]] |
