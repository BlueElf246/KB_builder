---
doc_id: dbxdoc-ingest-database-changes-with-change-data-capture
title: "Ingest database changes with change data capture"
bronze: "bronze/databricks-docs-de-associate/Ingest database changes with change data capture.md"
bronze_sha1: 7d0cc98ebc53
source_url: https://docs.databricks.com/aws/en/getting-started/starter-journey/access-your-data/managed-connectors/cdc
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Ingest database changes with change data capture

Trang tài liệu chính thức Databricks (AWS). Ingest database changes into Unity Catalog with a Lakeflow Connect gateway on classic compute and a scheduled ingestion pipeline. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Use a change data capture (CDC) connector to ingest the changes from a relational database into Unity Catalog tables. | [[dbx-ingest-database-changes-with-change-data-capture#Giới thiệu]] |
| s1 | How the pipeline works | L15-24 | prose, list | A CDC pipeline has three parts: Ingestion gateway: Runs continuously on classic compute in your workspace network. | [[dbx-ingest-database-changes-with-change-data-capture#How the pipeline works]] |
| s2 | Requirements | L25-38 | prose, list | You need the following: Serverless compute enabled for your workspace. | [[dbx-ingest-database-changes-with-change-data-capture#Requirements]] |
| s3 | Create the CDC pipeline | L39-42 | prose | Each step after Open Data Ingestion matches a page in the ingestion wizard. | [[dbx-ingest-database-changes-with-change-data-capture#Create the CDC pipeline]] |
| s4 | › Open Data Ingestion | L43-46 | prose | In the sidebar of the Databricks workspace, click Data Ingestion. | [[dbx-ingest-database-changes-with-change-data-capture#Open Data Ingestion]] |
| s5 | › Select a connection | L47-50 | prose | On the Connection page of the ingestion wizard, select the connection that stores your source credentials. | [[dbx-ingest-database-changes-with-change-data-capture#Select a connection]] |
| s6 | › Configure the pipeline and gateway | L51-62 | prose, list | On the Ingestion setup page, configure the pipeline and gateway: Enter a unique name for the ingestion pipeline. | [[dbx-ingest-database-changes-with-change-data-capture#Configure the pipeline and gateway]] |
| s7 | › Select the source tables | L63-66 | prose | On the Source page, expand the source database and schema, and then select the tables to ingest. | [[dbx-ingest-database-changes-with-change-data-capture#Select the source tables]] |
| s8 | › Select the destination | L67-70 | prose | On the Destination page, select a catalog and a schema to load the data into, and then click Save and continue. | [[dbx-ingest-database-changes-with-change-data-capture#Select the destination]] |
| s9 | › Validate the source database | L71-74 | prose | On the Database setup page, click Validate. | [[dbx-ingest-database-changes-with-change-data-capture#Validate the source database]] |
| s10 | › Set a schedule and run the pipeline | L75-81 | prose, callout | On the Schedules and notifications page, optionally click Create schedule and set how often to refresh the destination tables. | [[dbx-ingest-database-changes-with-change-data-capture#Set a schedule and run the pipeline]] |
| s11 | Verify the pipeline | L82-89 | prose, list | Confirm that the pipeline ingests data and that the gateway keeps running: In Jobs & Pipelines, open the ingestion pipeline. | [[dbx-ingest-database-changes-with-change-data-capture#Verify the pipeline]] |
| s12 | Troubleshooting | L90-105 | prose | Use these entries when validation fails, when the gateway can't reach the source, or when changes are missing after the gateway stops. | [[dbx-ingest-database-changes-with-change-data-capture#Troubleshooting]] |
| s13 | Next steps | L106-112 | list | - Build your first ETL pipeline; Transform the data that you ingested with Lakeflow pipelines; - Managed database connectors; Learn about managed database connectors, their components, and their network connectivity… | [[dbx-ingest-database-changes-with-change-data-capture#Next steps]] |
