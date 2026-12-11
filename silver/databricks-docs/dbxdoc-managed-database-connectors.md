---
doc_id: dbxdoc-managed-database-connectors
title: "Managed database connectors"
bronze: "bronze/databricks-docs-de-associate/Managed database connectors.md"
bronze_sha1: 4f52e356d895
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-03
---

# Managed database connectors

Trang tài liệu chính thức Databricks (AWS). Learn about the managed database connectors in Databricks Lakeflow Connect for ingesting data from relational databases using change data capture (CDC).

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Databricks Lakeflow Connect provides fully-managed connectors for ingesting data from relational databases using change data capture (CDC). | [[dbx-managed-database-connectors#Giới thiệu]] |
| s1 | Supported connectors | L15-25 | list | - MySQL; Ingest data from MySQL databases using change data capture (CDC) for efficient incremental loads. | [[dbx-managed-database-connectors#Supported connectors]] |
| s2 | Connector components | L26-40 | prose, table, image | A database connector has the following components: Contains table columns Component, Description. | [[dbx-managed-database-connectors#Connector components]] |
| s3 | Network connectivity | L41-48 | prose | The ingestion gateway runs on classic compute in your Databricks workspace VPC or VNet, and must be able to reach the source database over the network. | [[dbx-managed-database-connectors#Network connectivity]] |
