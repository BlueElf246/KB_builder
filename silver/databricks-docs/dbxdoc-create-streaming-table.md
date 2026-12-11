---
doc_id: dbxdoc-create-streaming-table
title: "CREATE STREAMING TABLE"
bronze: "bronze/databricks-docs-de-associate/CREATE STREAMING TABLE.md"
bronze_sha1: 62c39ec88c99
source_url: https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-streaming-table
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# CREATE STREAMING TABLE

Trang tài liệu chính thức Databricks (AWS). Create a streaming table for incremental and streaming data processing with CREATE STREAMING TABLE in Databricks SQL. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | *Applies to: check marked yes Databricks SQL Creates a *streaming table*, a Delta table with extra support for streaming or incremental data processing. | [[dbx-create-streaming-table#Giới thiệu]] |
| s1 | Syntax | L19-66 | code:text | Contains code text. | [[dbx-create-streaming-table#Syntax]] |
| s2 | Parameters | L67-206 | prose, list, table, callout, code:sql | REFRESH; If specified, refreshes the table with the latest data available from the sources defined in the query. Contains table columns Time unit, Integer value; code sql. | [[dbx-create-streaming-table#Parameters]] |
| s3 | Required permissions | L207-227 | prose, list | The user who creates a streaming table is the streaming table owner and needs to have the following permissions: SELECT privilege over the base tables referenced by the streaming table. | [[dbx-create-streaming-table#Required permissions]] |
| s4 | Differences between streaming tables and other tables | L228-233 | prose | Streaming tables are stateful tables, designed to handle each row only once as you process a growing dataset. | [[dbx-create-streaming-table#Differences between streaming tables and other tables]] |
| s5 | Row filters and column masks | L234-241 | prose | Row filters let you specify a function that applies as a filter whenever a table scan fetches rows. | [[dbx-create-streaming-table#Row filters and column masks]] |
| s6 | › Managing Row Filters and Column Masks | L242-245 | prose | Row filters and column masks on streaming tables should be added, updated, or dropped through the CREATE OR REFRESH statement. | [[dbx-create-streaming-table#Managing Row Filters and Column Masks]] |
| s7 | › Behavior | L246-250 | list | Refresh as Definer: When the CREATE OR REFRESH or REFRESH statements refresh a streaming table, row filter functions run with the definer's rights (as the table owner). | [[dbx-create-streaming-table#Behavior]] |
| s8 | › Observability | L251-254 | prose | Use DESCRIBE EXTENDED, INFORMATION_SCHEMA, or the Catalog Explorer to examine the existing row filters and column masks that apply to a given streaming table. | [[dbx-create-streaming-table#Observability]] |
| s9 | Limitations | L255-270 | list | ALTER TABLE commands are disallowed on streaming tables. | [[dbx-create-streaming-table#Limitations]] |
| s10 | Examples | L271-397 | code:sql | Contains code sql. | [[dbx-create-streaming-table#Examples]] |
| s11 | Related articles | L398-412 | list | read_files; read_kafka; DROP TABLE; SHOW CREATE TABLE; constraint clause; Filtering sensitive table data with row filters and column masks; ALTER STREAMING TABLE; REFRESH TABLE; AUTO CDC FLOW Clause; CREATE TABLE... | [[dbx-create-streaming-table#Related articles]] |
