---
doc_id: dbxdoc-unity-catalog-connections
title: "Unity Catalog connections"
bronze: "bronze/databricks-docs-de-associate/Unity Catalog connections.md"
bronze_sha1: 7656676e3713
source_url: https://docs.databricks.com/aws/en/connect/uc-connections
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Unity Catalog connections

Trang tài liệu chính thức Databricks (AWS). Learn about Unity Catalog connections, the securable objects that store endpoint and credential information for accessing external systems from Databricks. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, list | A *connection* is a securable object in Unity Catalog that stores the endpoint and credentials needed to access an external system. | [[dbx-unity-catalog-connections#Giới thiệu]] |
| s1 | Connection types | L22-25 | prose | Databricks supports several connection types, each designed for a different integration pattern. | [[dbx-unity-catalog-connections#Connection types]] |
| s2 | › Managed ingestion connections | L26-31 | prose | Managed ingestion connections power Lakeflow Connect pipelines for fully-managed, serverless ingestion from external sources into Delta tables. | [[dbx-unity-catalog-connections#Managed ingestion connections]] |
| s3 | › Query federation connections | L32-37 | prose | Query federation connections enable read-only queries against external databases without moving data. | [[dbx-unity-catalog-connections#Query federation connections]] |
| s4 | › Catalog federation connections | L38-43 | prose | Catalog federation connections connect external catalogs (a Hive Metastore, AWS Glue, or Snowflake Horizon Catalog) to Databricks. | [[dbx-unity-catalog-connections#Catalog federation connections]] |
| s5 | › JDBC connections | L44-49 | prose | JDBC connections provide read and write access to external databases using JDBC driver JARs with the Spark Data Source API or the Remote Query SQL API. | [[dbx-unity-catalog-connections#JDBC connections]] |
| s6 | › HTTP connections | L50-55 | prose | HTTP connections enable communication with external HTTP services through a Databricks-managed proxy. | [[dbx-unity-catalog-connections#HTTP connections]] |
| s7 | Choose a connection type | L56-67 | prose, table | The following table compares connection types to help you choose the right one for your use case. Contains table columns Type, Use case, Read, Write, Governance level. | [[dbx-unity-catalog-connections#Choose a connection type]] |
| s8 | Create a connection | L68-75 | prose | You can create connections using SQL, the Catalog Explorer UI (Catalog > Create > Create a connection), or the REST API and Databricks CLI. | [[dbx-unity-catalog-connections#Create a connection]] |
| s9 | Connections and network policies | L76-82 | prose, list | Security for outbound connectivity operates in the following layers: Unity Catalog connections govern credentials and connection configuration (URL, host, port, options). | [[dbx-unity-catalog-connections#Connections and network policies]] |
