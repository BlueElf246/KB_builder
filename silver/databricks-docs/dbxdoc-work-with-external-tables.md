---
doc_id: dbxdoc-work-with-external-tables
title: "Work with external tables"
bronze: "bronze/databricks-docs-de-associate/Work with external tables.md"
bronze_sha1: f3dd7da96d9a
source_url: https://docs.databricks.com/aws/en/tables/external
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Work with external tables

Trang tài liệu chính thức Databricks (AWS). Unity Catalog external tables store data in cloud object storage you manage, with Unity Catalog governing access but not the data lifecycle. Use for existing data or formats incompatible with managed tables. Thuộc phần *Governance and Security* (15%), mục tiêu "Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | In Unity Catalog, an external table stores its data files in cloud object storage within your cloud tenant. | [[dbx-work-with-external-tables#Giới thiệu]] |
| s1 | When to use external tables | L19-30 | prose, list, callout | Databricks recommends using external tables for the following use cases: You need to register a table backed by existing data that isn't compatible with Unity Catalog managed tables, such as JSON or Avro. | [[dbx-work-with-external-tables#When to use external tables]] |
| s2 | File formats for external tables | L31-42 | prose, list | External tables can use the following file formats: DELTA; CSV; JSON; AVRO; PARQUET; ORC; TEXT | [[dbx-work-with-external-tables#File formats for external tables]] |
| s3 | Create an external table | L43-46 | prose | You can create external tables using SQL commands or DataFrame write operations. | [[dbx-work-with-external-tables#Create an external table]] |
| s4 | › Prerequisites | L47-62 | prose, list, callout | Before you create an external table, you must first configure an external location that grants access to your cloud storage. | [[dbx-work-with-external-tables#Prerequisites]] |
| s5 | › Examples | L63-127 | prose, list, code:sql×2, code:python×2 | Use one of the following examples in a notebook or the SQL query editor to create an external table. Contains code sql×2, python×2. | [[dbx-work-with-external-tables#Examples]] |
| s6 | Drop an external table | L128-151 | prose, code:sql, code:python×2 | To drop a table you must be its owner or have the MANAGE privilege on the table. Contains code sql, python×2. | [[dbx-work-with-external-tables#Drop an external table]] |
| s7 | Example notebook: Create external tables | L152-157 | prose | You can use the following example notebook to create a catalog, schema, and external table, and to manage permissions on them. | [[dbx-work-with-external-tables#Example notebook: Create external tables]] |
