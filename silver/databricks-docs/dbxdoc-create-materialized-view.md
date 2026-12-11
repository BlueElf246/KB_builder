---
doc_id: dbxdoc-create-materialized-view
title: "CREATE MATERIALIZED VIEW"
bronze: "bronze/databricks-docs-de-associate/CREATE MATERIALIZED VIEW.md"
bronze_sha1: 9332fe1aeb09
source_url: https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-materialized-view
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# CREATE MATERIALIZED VIEW

Trang tài liệu chính thức Databricks (AWS). Create a materialized view with precomputed, refreshable query results with CREATE MATERIALIZED VIEW in Databricks SQL. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-25 | prose, callout | *Applies to: check marked yes Databricks SQL A *materialized view* is a view where precomputed results are available for query and can be updated to reflect changes in the input. | [[dbx-create-materialized-view#Giới thiệu]] |
| s1 | Syntax | L26-64 | code:text | Contains code text. | [[dbx-create-materialized-view#Syntax]] |
| s2 | Parameters | L65-154 | prose, list, table, callout | REPLACE; If specified, replaces the view and its content if it already exists. Contains table columns Time unit, Integer value. | [[dbx-create-materialized-view#Parameters]] |
| s3 | Required permissions | L155-174 | prose, list | The user who creates a materialized view (MV) is the MV owner and needs to have the following permissions: SELECT privilege over the base tables referenced by the MV. | [[dbx-create-materialized-view#Required permissions]] |
| s4 | Row filters and column masks | L175-182 | prose | Row filters let you specify a function that applies as a filter whenever a table scan fetches rows. | [[dbx-create-materialized-view#Row filters and column masks]] |
| s5 | › Managing Row Filters and Column Masks | L183-186 | prose | Row filters and column masks on materialized views should be added through the CREATE statement. | [[dbx-create-materialized-view#Managing Row Filters and Column Masks]] |
| s6 | › Behavior | L187-191 | list | Refresh as Definer: When the REFRESH MATERIALIZED VIEW statement refreshes a materialized view, row filter functions run with the definer's rights (as the table owner). | [[dbx-create-materialized-view#Behavior]] |
| s7 | › Observability | L192-195 | prose | Use DESCRIBE EXTENDED, INFORMATION_SCHEMA, or the Catalog Explorer to examine the existing row filters and column masks that apply to a given materialized view. | [[dbx-create-materialized-view#Observability]] |
| s8 | Limitations | L196-206 | list | When a materialized view with a sum aggregate over a NULL-able column has the last non-NULL value removed from that column - and thus only NULL values remain in that column - the materialized view's resultant… | [[dbx-create-materialized-view#Limitations]] |
| s9 | Examples | L207-269 | code:sql | Contains code sql. | [[dbx-create-materialized-view#Examples]] |
| s10 | Related articles | L270-279 | list | ALTER MATERIALIZED VIEW; constraint clause; DROP VIEW; SHOW CREATE TABLE; Filtering sensitive table data with row filters and column masks; DESCRIBE TABLE; REFRESH | [[dbx-create-materialized-view#Related articles]] |
