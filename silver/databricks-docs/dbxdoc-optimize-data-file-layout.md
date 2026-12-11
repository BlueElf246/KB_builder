---
doc_id: dbxdoc-optimize-data-file-layout
title: "Optimize data file layout"
bronze: "bronze/databricks-docs-de-associate/Optimize data file layout.md"
bronze_sha1: dd98c051c210
source_url: https://docs.databricks.com/aws/en/tables/operations/optimize
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Optimize data file layout

Trang tài liệu chính thức Databricks (AWS). `OPTIMIZE` compacts small files and improves data layout for Delta Lake and Apache Iceberg tables. For Unity Catalog managed tables, predictive optimization runs `OPTIMIZE` automatically. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Liquid Clustering và predictive optimization" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-23 | prose, callout | The OPTIMIZE command rewrites data files to improve data layout for both Delta Lake and Apache Iceberg tables. | [[dbx-optimize-data-file-layout#Giới thiệu]] |
| s1 | Syntax examples | L24-92 | prose, list, code:sql×2, code:python×2, code:scala×2 | Trigger compaction by running the OPTIMIZE command: *SQL *Python The Python DeltaTable API is Delta Lake-specific. Contains code sql×2, python×2, scala×2. | [[dbx-optimize-data-file-layout#Syntax examples]] |
| s2 | Recommended frequency to run OPTIMIZE | L93-100 | prose | Enable predictive optimization for Unity Catalog managed tables to ensure that OPTIMIZE runs automatically when it is cost effective. | [[dbx-optimize-data-file-layout#Recommended frequency to run OPTIMIZE]] |
| s3 | Recommended instance types for OPTIMIZE | L101-106 | prose | Both operations are CPU intensive operations doing large amounts of Parquet decoding and encoding. | [[dbx-optimize-data-file-layout#Recommended instance types for OPTIMIZE]] |
