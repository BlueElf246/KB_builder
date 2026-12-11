---
doc_id: dbxdoc-drop-or-replace-a-table
title: "Drop or replace a table"
bronze: "bronze/databricks-docs-de-associate/Drop or replace a table.md"
bronze_sha1: 36879df8a563
source_url: https://docs.databricks.com/aws/en/tables/operations/drop-table
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Drop or replace a table

Trang tài liệu chính thức Databricks (AWS). Use `DROP TABLE` to permanently remove a table or `CREATE OR REPLACE TABLE` to atomically overwrite one. Drop behavior differs between Unity Catalog managed, external, and Hive-managed tables. Thuộc phần *Governance and Security* (15%), mục tiêu "Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Databricks supports SQL standard DDL commands for dropping and replacing tables registered with either Unity Catalog or the Hive metastore. | [[dbx-drop-or-replace-a-table#Giới thiệu]] |
| s1 | When to drop a table | L15-38 | prose, table, callout, code:sql | Databricks recommends that you use DROP TABLE to remove a table from the metastore when you want to permanently delete the table and have no intention of creating a new table in the same location. Contains table columns Table type, Metastore, Behavior; code sql. | [[dbx-drop-or-replace-a-table#When to drop a table]] |
| s2 | When to replace a table | L39-57 | prose, list, code:sql | Databricks recommends using CREATE OR REPLACE TABLE statements for use cases where you want to fully overwrite the target table with new data. Contains code sql. | [[dbx-drop-or-replace-a-table#When to replace a table]] |
| s3 | Replace data with concurrent operations | L58-81 | prose, code:sql×2 | When you want to perform a full replacement of data in a table that might be used in concurrent operations, you must use CREATE OR REPLACE TABLE. Contains code sql×2. | [[dbx-drop-or-replace-a-table#Replace data with concurrent operations]] |
