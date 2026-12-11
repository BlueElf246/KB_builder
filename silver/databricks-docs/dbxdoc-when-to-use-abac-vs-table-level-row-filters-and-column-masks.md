---
doc_id: dbxdoc-when-to-use-abac-vs-table-level-row-filters-and-column-masks
title: "When to use ABAC vs table-level row filters and column masks"
bronze: "bronze/databricks-docs-de-associate/When to use ABAC vs table-level row filters and column masks.md"
bronze_sha1: a0ffac4b214a
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/abac-vs-rls-cm
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# When to use ABAC vs table-level row filters and column masks

Trang tài liệu chính thức Databricks (AWS). Compare ABAC policies and table-level row filters and column masks in Unity Catalog: scope, governance model, exemptions, and when to use each approach. Thuộc phần *Governance and Security* (15%), mục tiêu "ABAC policy của Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | Unity Catalog supports two approaches for row-level and column-level security: ABAC policies and table-level row filters and column masks. | [[dbx-when-to-use-abac-vs-table-level-row-filters-and-column-masks#Giới thiệu]] |
| s1 | Detailed comparison summary | L19-46 | prose, list, table | This table summarizes the differences between ABAC policies and table-level row filters and column masks. Contains table columns Consideration, ABAC policies, Table-level row filters and column masks. | [[dbx-when-to-use-abac-vs-table-level-row-filters-and-column-masks#Detailed comparison summary]] |
| s2 | Combining ABAC and table-level row filters and column masks | L47-57 | prose, list | ABAC and table-level row filters and column masks can co-exist on the same table. | [[dbx-when-to-use-abac-vs-table-level-row-filters-and-column-masks#Combining ABAC and table-level row filters and column masks]] |
| s3 | Row-level and column-level security with dynamic views | L58-91 | prose, list, table, code:sql | Dynamic views can also implement row-level and column-level security by embedding identity functions like current_user() and is_account_group_member() directly in the view definition. Contains table columns Feature, Applies to, How it's managed, Best used for; code sql. | [[dbx-when-to-use-abac-vs-table-level-row-filters-and-column-masks#Row-level and column-level security with dynamic views]] |
