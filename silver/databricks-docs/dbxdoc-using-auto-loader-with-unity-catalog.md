---
doc_id: dbxdoc-using-auto-loader-with-unity-catalog
title: "Using Auto Loader with Unity Catalog"
bronze: "bronze/databricks-docs-de-associate/Using Auto Loader with Unity Catalog.md"
bronze_sha1: 274cf233617a
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/unity-catalog
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Using Auto Loader with Unity Catalog

Trang tài liệu chính thức Databricks (AWS). Use Auto Loader for incremental data ingestion from external locations or to tables managed by Unity Catalog. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | Auto Loader can securely ingest data from external locations configured with Unity Catalog. | [[dbx-using-auto-loader-with-unity-catalog#Giới thiệu]] |
| s1 | Specify locations for Auto Loader resources for Unity Catalog | L20-23 | prose | The Unity Catalog security model assumes that all storage locations referenced in a workload will be managed by Unity Catalog. | [[dbx-using-auto-loader-with-unity-catalog#Specify locations for Auto Loader resources for Unity Catalog]] |
| s2 | Ingest data from cloud storage using Unity Catalog | L24-32 | prose, table | The following examples assume the executing user has READ FILES permissions on the external location, owner privileges on the target tables, and the following configurations and grants. Contains table columns Storage location, Grant. | [[dbx-using-auto-loader-with-unity-catalog#Ingest data from cloud storage using Unity Catalog]] |
| s3 | Use Auto Loader to load to a Unity Catalog managed table | L33-64 | prose, code:python, code:sql | The following examples demonstrate how to use Auto Loader to ingest data to a Unity Catalog managed table. Contains code python, sql. | [[dbx-using-auto-loader-with-unity-catalog#Use Auto Loader to load to a Unity Catalog managed table]] |
| s4 | Use Auto Loader to load to a Unity Catalog external table | L65-92 | prose, code:python | To keep data in a specific storage location, use a Unity Catalog external table instead of a managed table. Contains code python. | [[dbx-using-auto-loader-with-unity-catalog#Use Auto Loader to load to a Unity Catalog external table]] |
