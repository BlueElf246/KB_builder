---
doc_id: dbxdoc-schema-enforcement
title: "Schema enforcement"
bronze: "bronze/databricks-docs-de-associate/Schema enforcement.md"
bronze_sha1: 9ed0edc966af
source_url: https://docs.databricks.com/aws/en/tables/schema-enforcement
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Schema enforcement

Trang tài liệu chính thức Databricks (AWS). Databricks tables enforce schema on write, rejecting inserts that don't match the table schema and attempting safe type casting for compatible types. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Databricks validates data quality by enforcing schema on write for Delta Lake tables. | [[dbx-schema-enforcement#Giới thiệu]] |
| s1 | Schema enforcement for INSERT operations | L15-24 | prose, list, callout | Databricks enforces the following rules when inserting data into a table: All inserted columns must exist in the target table. | [[dbx-schema-enforcement#Schema enforcement for INSERT operations]] |
| s2 | › INSERT examples | L25-44 | prose, code:sql×3 | The following examples write to a managed Delta Lake table named enforce_demo. Contains code sql×3. | [[dbx-schema-enforcement#INSERT examples]] |
| s3 | Schema enforcement for MERGE operations | L45-54 | prose, list | Databricks enforces the following rules when inserting or updating data as part of a MERGE operation: If the data type in the source statement does not match the target column, MERGE tries to safely cast column data… | [[dbx-schema-enforcement#Schema enforcement for MERGE operations]] |
| s4 | › MERGE examples | L55-83 | prose, code:sql×3 | The following examples reuse the enforce_demo table from the previous section, along with a source table named enforce_source that has an extra column. Contains code sql×3. | [[dbx-schema-enforcement#MERGE examples]] |
| s5 | Modify a table schema | L84-110 | prose, code:sql×2, code:python | You can update the schema of a table using explicit ALTER TABLE statements or automatic schema evolution. Contains code sql×2, python. | [[dbx-schema-enforcement#Modify a table schema]] |
| s6 | External tables | L111-116 | prose | If you modify an external table's metadata directly with external clients outside Databricks or by using path-based access, Unity Catalog doesn't automatically sync updates to the schema. | [[dbx-schema-enforcement#External tables]] |
