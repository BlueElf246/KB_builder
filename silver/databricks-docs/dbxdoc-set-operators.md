---
doc_id: dbxdoc-set-operators
title: "Set operators"
bronze: "bronze/databricks-docs-de-associate/Set operators.md"
bronze_sha1: ae26ae9c86bc
source_url: https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-setops
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Set operators

Trang tài liệu chính thức Databricks (AWS). Combine query results with the UNION, INTERSECT, EXCEPT, and MINUS set operators in Databricks SQL and Databricks Runtime. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose, list | *Applies to: check marked yes Databricks SQL check marked yes Databricks Runtime Combines the preceding subquery1 and subquery2 into a single one. | [[dbx-set-operators#Giới thiệu]] |
| s1 | Syntax | L21-47 | prose, list, code:text | subquery2; Any two subquery clauses as specified in SELECT (subselect). Contains code text. | [[dbx-set-operators#Syntax]] |
| s2 | Common error conditions | L48-53 | list | INCOMPATIBLE_COLUMN_TYPE; NUM_COLUMNS_MISMATCH; UNSUPPORTED_FEATURE.SET_OPERATION_ON_MAP_TYPE | [[dbx-set-operators#Common error conditions]] |
| s3 | Examples | L54-123 | code:sql | Contains code sql. | [[dbx-set-operators#Examples]] |
| s4 | Related articles | L124-127 | list | SELECT | [[dbx-set-operators#Related articles]] |
