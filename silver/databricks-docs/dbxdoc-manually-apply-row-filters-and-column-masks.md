---
doc_id: dbxdoc-manually-apply-row-filters-and-column-masks
title: "Manually apply row filters and column masks"
bronze: "bronze/databricks-docs-de-associate/Manually apply row filters and column masks.md"
bronze_sha1: 4a6ff656d762
source_url: https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/manually-apply
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Manually apply row filters and column masks

Trang tài liệu chính thức Databricks (AWS). Apply row filters and column masks using mapping tables. Thuộc phần *Governance and Security* (15%), mục tiêu "Column masking và row-level security" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | This page provides guidance and examples for using row filters, column masks, and mapping tables to filter sensitive data in your tables. | [[dbx-manually-apply-row-filters-and-column-masks#Giới thiệu]] |
| s1 | Requirements | L17-47 | prose, list, callout | To add row filters and column masks to tables, you must have: A workspace that is enabled for Unity Catalog. | [[dbx-manually-apply-row-filters-and-column-masks#Requirements]] |
| s2 | Apply a row filter | L48-111 | prose, list, callout, code:sql×6 | To create a row filter, you write a function (UDF) to define the filter policy and then apply it to a table. Contains code sql×6. | [[dbx-manually-apply-row-filters-and-column-masks#Apply a row filter]] |
| s3 | Row filter examples | L112-142 | prose, code:sql×4 | This example creates a SQL user-defined function that applies to members of the group admin in the region US. Contains code sql×4. | [[dbx-manually-apply-row-filters-and-column-masks#Row filter examples]] |
| s4 | Apply a column mask | L143-206 | prose, list, callout, code:sql×6 | To apply a column mask, create a function (UDF) and apply it to a table column. Contains code sql×6. | [[dbx-manually-apply-row-filters-and-column-masks#Apply a column mask]] |
| s5 | Column mask examples | L207-251 | prose, code:sql×5, code:output | In this example, you create a user-defined function that masks the ssn column so that only users who are members of the HumanResourceDept group can view values in that column. Contains code sql×5, output. | [[dbx-manually-apply-row-filters-and-column-masks#Column mask examples]] |
| s6 | › Column mask with Python UDF | L252-287 | prose, callout, code:sql×2 | To use Python or Scala logic in a column mask, you must create a Python or Scala UDF, and then wrap it in a SQL UDF. Contains code sql×2. | [[dbx-manually-apply-row-filters-and-column-masks#Column mask with Python UDF]] |
| s7 | › Column mask with additional columns (USING COLUMNS) | L288-348 | prose, list, code:sql×3, code:output | Use the USING COLUMNS clause when a masking function must reference static parameters or other columns in the table. Contains code sql×3, output. | [[dbx-manually-apply-row-filters-and-column-masks#Column mask with additional columns (USING COLUMNS)]] |
| s8 | › Column mask for nested STRUCT fields | L349-408 | prose, callout, code:sql×4, code:output | You can apply column masks to nested STRUCT columns to selectively mask specific fields within the structure while preserving other fields. Contains code sql×4, output. | [[dbx-manually-apply-row-filters-and-column-masks#Column mask for nested STRUCT fields]] |
| s9 | Use mapping tables to create an access-control list | L409-420 | prose, list | To achieve row-level security, consider defining a mapping table (or access-control list). | [[dbx-manually-apply-row-filters-and-column-masks#Use mapping tables to create an access-control list]] |
| s10 | Mapping table examples | L421-504 | prose, callout, code:sql×8 | Use a mapping table to check if the current user is in a list: Create a new mapping table: Create a new filter: All filters run with definer's rights except for functions that check user context (for example, the… Contains code sql×8. | [[dbx-manually-apply-row-filters-and-column-masks#Mapping table examples]] |
