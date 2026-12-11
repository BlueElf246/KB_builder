---
doc_id: dbxdoc-create-a-dynamic-view
title: "Create a dynamic view"
bronze: "bronze/databricks-docs-de-associate/Create a dynamic view.md"
bronze_sha1: 554f9cda522f
source_url: https://docs.databricks.com/aws/en/views/dynamic
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Create a dynamic view

Trang tài liệu chính thức Databricks (AWS). Learn what a dynamic view is on Databricks. Thuộc phần *Governance and Security* (15%), mục tiêu "Column masking và row-level security" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-27 | prose, list | In Unity Catalog, you can use dynamic views to configure fine-grained access control, including: Security at the level of columns or rows. | [[dbx-create-a-dynamic-view#Giới thiệu]] |
| s1 | Requirements | L28-39 | prose, list | To create or read dynamic views, requirements are the same as those for standard views, except for compute requirements. | [[dbx-create-a-dynamic-view#Requirements]] |
| s2 | Column-level permissions | L40-59 | prose, code:sql | With a dynamic view, you can limit the columns a specific user or group can access. Contains code sql. | [[dbx-create-a-dynamic-view#Column-level permissions]] |
| s3 | Row-level permissions | L60-78 | prose, code:sql | With a dynamic view, you can specify permissions down to the row or field level. Contains code sql. | [[dbx-create-a-dynamic-view#Row-level permissions]] |
| s4 | Data masking | L79-98 | prose, code:sql | Because views in Unity Catalog use Spark SQL, you can implement advanced data masking by using more complex SQL expressions and regular expressions. Contains code sql. | [[dbx-create-a-dynamic-view#Data masking]] |
