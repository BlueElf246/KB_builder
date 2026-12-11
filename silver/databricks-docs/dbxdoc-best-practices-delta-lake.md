---
doc_id: dbxdoc-best-practices-delta-lake
title: "Best practices: Delta Lake"
bronze: "bronze/databricks-docs-de-associate/Best practices Delta Lake.md"
bronze_sha1: c31a6bdf9675
source_url: https://docs.databricks.com/aws/en/delta/best-practices
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Best practices: Delta Lake

Trang tài liệu chính thức Databricks (AWS). Best practices and recommendations for using Delta Lake on Databricks. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This article describes best practices when using Delta Lake. | [[dbx-best-practices-delta-lake#Giới thiệu]] |
| s1 | Best practices overview | L15-23 | prose, list | The following are general recommendations that apply to most Delta Lake workloads: Use Unity Catalog managed tables. | [[dbx-best-practices-delta-lake#Best practices overview]] |
| s2 | Remove legacy Delta configurations | L24-27 | prose | Databricks recommends removing most explicit legacy Delta configurations from Spark configurations and table properties when upgrading to a new Databricks Runtime version. | [[dbx-best-practices-delta-lake#Remove legacy Delta configurations]] |
| s3 | Compact files | L28-36 | prose, callout | Predictive optimization automatically runs OPTIMIZE and VACUUM commands on Unity Catalog managed tables. | [[dbx-best-practices-delta-lake#Compact files]] |
| s4 | Do not use Spark caching with Delta Lake | L37-43 | prose, list | Databricks does not recommend that you use Spark caching for the following reasons: You lose any data skipping that can come from additional filters added on top of the cached DataFrame. | [[dbx-best-practices-delta-lake#Do not use Spark caching with Delta Lake]] |
| s5 | Differences between Delta Lake and Parquet on Apache Spark | L44-52 | prose, list | Delta Lake handles the following operations automatically. | [[dbx-best-practices-delta-lake#Differences between Delta Lake and Parquet on Apache Spark]] |
| s6 | Improve performance for Delta Lake merge | L53-67 | prose, list, code:sql | You can reduce the time it takes to merge by using the following approaches: Reduce the search space for matches: By default, the merge operation searches the entire Delta Lake table to find matches in the source table. Contains code sql. | [[dbx-best-practices-delta-lake#Improve performance for Delta Lake merge]] |
