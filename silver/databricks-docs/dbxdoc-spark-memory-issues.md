---
doc_id: dbxdoc-spark-memory-issues
title: "Spark memory issues"
bronze: "bronze/databricks-docs-de-associate/Spark memory issues.md"
bronze_sha1: 3441d298888f
source_url: https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/spark-memory-issues
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Spark memory issues

Trang tài liệu chính thức Databricks (AWS). Verify Spark executor out-of-memory errors in the Spark UI, then fix common causes such as too few shuffle partitions, large broadcasts, skew, and UDFs. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | When executors run out of memory, Spark removes them and retries their tasks. | [[dbx-spark-memory-issues#Giới thiệu]] |
| s1 | Verifying a memory issue | L17-30 | prose, code:output | Memory issues often cause errors such as: These errors are often generic, and other issues might cause them. Contains code output. | [[dbx-spark-memory-issues#Verifying a memory issue]] |
| s2 | Possible causes | L31-41 | prose, list | Memory problems have many possible causes. | [[dbx-spark-memory-issues#Possible causes]] |
