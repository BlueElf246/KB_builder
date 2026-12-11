---
doc_id: dbxdoc-skew-and-spill
title: "Skew and spill"
bronze: "bronze/databricks-docs-de-associate/Skew and spill.md"
bronze_sha1: 2d5aa3064cc7
source_url: https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-page
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Skew and spill

Trang tài liệu chính thức Databricks (AWS). Find skew and spill in a long Spark stage on the Spark UI stage page, then fix them with AQE skew handling, shuffle partition tuning, or more memory. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Skew and spill are two of the most common reasons a single stage runs much longer than expected. | [[dbx-skew-and-spill#Giới thiệu]] |
| s1 | Spill | L17-34 | prose, list, image | Spill happens when Spark runs low on execution memory, which Spark uses for shuffles, joins, sorts, and aggregations. | [[dbx-skew-and-spill#Spill]] |
| s2 | Skew | L35-51 | prose, list, image | Skew happens when one or a few tasks take much longer than the rest. | [[dbx-skew-and-spill#Skew]] |
| s3 | No skew or spill | L52-60 | prose, image | If the stage has no skew or spill, check whether it's I/O bound. | [[dbx-skew-and-spill#No skew or spill]] |
