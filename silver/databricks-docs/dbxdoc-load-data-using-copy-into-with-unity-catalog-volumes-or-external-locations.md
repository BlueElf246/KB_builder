---
doc_id: dbxdoc-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations
title: "Load data using COPY INTO with Unity Catalog volumes or external locations"
bronze: "bronze/databricks-docs-de-associate/Load data using COPY INTO with Unity Catalog volumes or external locations.md"
bronze_sha1: d52b605bce1a
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/unity-catalog
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Load data using COPY INTO with Unity Catalog volumes or external locations

Trang tài liệu chính thức Databricks (AWS). Learn how to use COPY INTO to load data into Unity Catalog managed tables from volumes or external locations. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | This article describes how to use the COPY INTO command to load data from an Amazon S3 (S3) bucket in your AWS account into a table in Databricks SQL. | [[dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations#Giới thiệu]] |
| s1 | Requirements | L19-31 | prose, list | Before you use COPY INTO to load data from a Unity Catalog volume or from a cloud object storage path that's defined as a Unity Catalog external location, you must have the following: The READ VOLUME privilege on a… | [[dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations#Requirements]] |
| s2 | Load data from a volume | L32-49 | prose, code:sql | To load data from a Unity Catalog volume, you must have the READ VOLUME privilege. Contains code sql. | [[dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations#Load data from a volume]] |
| s3 | Load data using an external location | L50-62 | prose, callout, code:sql | Databricks recommends using volumes to access files in cloud storage. Contains code sql. | [[dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations#Load data using an external location]] |
| s4 | External location privilege inheritance | L63-90 | prose, code:sql×2 | External location privileges apply to all nested directories under the specified location. Contains code sql×2. | [[dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations#External location privilege inheritance]] |
| s5 | Three-level namespace for target tables | L91-113 | prose, code:sql×2 | You can target a Unity Catalog table using a three-level namespace (<catalog_name>.<schema_name>.<table_name>). Contains code sql×2. | [[dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations#Three-level namespace for target tables]] |
