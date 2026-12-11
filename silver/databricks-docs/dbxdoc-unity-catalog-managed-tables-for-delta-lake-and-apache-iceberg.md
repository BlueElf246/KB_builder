---
doc_id: dbxdoc-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg
title: "Unity Catalog managed tables for Delta Lake and Apache Iceberg"
bronze: "bronze/databricks-docs-de-associate/Unity Catalog managed tables for Delta Lake and Apache Iceberg.md"
bronze_sha1: ccc312515fd1
source_url: https://docs.databricks.com/aws/en/tables/managed
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Unity Catalog managed tables for Delta Lake and Apache Iceberg

Trang tài liệu chính thức Databricks (AWS). Unity Catalog managed tables are the default table type in Databricks, with automatic storage optimization, maintenance, and governed access for Delta Lake and Apache Iceberg clients. Thuộc phần *Governance and Security* (15%), mục tiêu "Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-23 | prose, callout | Unity Catalog managed tables are the default and recommended table type in Databricks for Delta Lake and Apache Iceberg. | [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#Giới thiệu]] |
| s1 | Benefits of Unity Catalog managed tables | L24-41 | prose, table | Unity Catalog managed tables optimize storage costs and query speeds, and allow interoperability with third-party tools for Delta Lake and Apache Iceberg. Contains table columns Feature, Benefits, Configuration. | [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#Benefits of Unity Catalog managed tables]] |
| s2 | Access Databricks data using external systems | L42-65 | prose, list, callout | Managed tables support interoperability by allowing access from Delta Lake and Apache Iceberg clients. | [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#Access Databricks data using external systems]] |
| s3 | Create a managed table | L66-147 | prose, list, callout, code:sql, code:python×3 | To create a managed table, you must have: USE SCHEMA on the table's parent schema. Contains code sql, python×3. | [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#Create a managed table]] |
| s4 | Drop a managed table | L148-177 | prose, list, code:sql, code:python×2 | To drop a managed table, you must have: MANAGE on the table or you must be the table owner. Contains code sql, python×2. | [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#Drop a managed table]] |
| s5 | › Configure the recovery period | L178-239 | prose, callout, code:sql×3, code:python×3 | Configurable recovery period is in Public Preview. Contains code sql×3, python×3. | [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg#Configure the recovery period]] |
