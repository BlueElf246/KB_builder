---
doc_id: dbxdoc-row-filters-and-column-masks
title: "Row filters and column masks"
bronze: "bronze/databricks-docs-de-associate/Row filters and column masks.md"
bronze_sha1: 787998e37c21
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Row filters and column masks

Trang tài liệu chính thức Databricks (AWS). Learn how to govern your data at the row and column level using row filters and column masks. Thuộc phần *Governance and Security* (15%), mục tiêu "Column masking và row-level security" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | Row filters and column masks are Unity Catalog access controls that restrict the rows and column values a user can see at query time. | [[dbx-row-filters-and-column-masks#Giới thiệu]] |
| s1 | What are row filters? | L18-23 | prose | Row filters restrict which rows a user can see in a table. | [[dbx-row-filters-and-column-masks#What are row filters?]] |
| s2 | What are column masks? | L24-29 | prose | Column masks control what values a user sees for specific columns. | [[dbx-row-filters-and-column-masks#What are column masks?]] |
| s3 | When to use ABAC policies or dynamic views instead | L30-44 | prose, list, table | Unity Catalog provides two related mechanisms for row-level and column-level access control: ABAC policies attach at the catalog or schema level and apply automatically to tables and columns based on governed tags. Contains table columns Approach, Applies to, Managed using, Best used for. | [[dbx-row-filters-and-column-masks#When to use ABAC policies or dynamic views instead]] |
| s4 | How to apply row filters and column masks | L45-51 | prose, list | Apply row filters and column masks in one of the following ways: Using ABAC policies (recommended): Apply filters and masks centrally using governed tags and reusable policies. | [[dbx-row-filters-and-column-masks#How to apply row filters and column masks]] |
| s5 | Performance recommendations | L52-64 | prose, list | Row filters and column masks control data visibility by ensuring that users cannot view base table values before filtering or masking is applied. | [[dbx-row-filters-and-column-masks#Performance recommendations]] |
| s6 | Data type mismatch behavior | L65-70 | prose | When you create a row filter or column mask, the data type of each table column passed to the function must match the corresponding parameter type in the UDF. | [[dbx-row-filters-and-column-masks#Data type mismatch behavior]] |
| s7 | › Example: Row filter with a type mismatch | L71-118 | prose, table, code:sql×3 | Consider a table with a STRING column and a row filter whose parameter is accidentally declared as INT instead of STRING: When queried, the department values 'exec' and 'engineering' can't be cast to INT, so they are… Contains table columns ID, salary, department; code sql×3. | [[dbx-row-filters-and-column-masks#Example: Row filter with a type mismatch]] |
| s8 | Limitations | L119-136 | list | Databricks Runtime versions below 12.2 LTS do not support row filters or column masks. | [[dbx-row-filters-and-column-masks#Limitations]] |
| s9 | › Dedicated access mode limitation | L137-144 | prose | You cannot access a table with row filters or column masks from a dedicated access compute resource on Databricks Runtime 15.3 or below. | [[dbx-row-filters-and-column-masks#Dedicated access mode limitation]] |
