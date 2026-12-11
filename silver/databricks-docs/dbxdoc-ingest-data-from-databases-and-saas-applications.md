---
doc_id: dbxdoc-ingest-data-from-databases-and-saas-applications
title: "Ingest data from databases and SaaS applications"
bronze: "bronze/databricks-docs-de-associate/Ingest data from databases and SaaS applications.md"
bronze_sha1: d2e7def0714a
source_url: https://docs.databricks.com/aws/en/getting-started/starter-journey/access-your-data/managed-connectors
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Ingest data from databases and SaaS applications

Trang tài liệu chính thức Databricks (AWS). Ingest data from databases and SaaS applications into Unity Catalog tables with Lakeflow Connect managed connectors, and learn how each connector type runs. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Bring data from your operational databases and software as a service (SaaS) applications into Unity Catalog tables with Lakeflow Connect managed connectors. | [[dbx-ingest-data-from-databases-and-saas-applications#Giới thiệu]] |
| s1 | How managed connectors work | L17-20 | prose | The components of a managed connector depend on the connector type. | [[dbx-ingest-data-from-databases-and-saas-applications#How managed connectors work]] |
| s2 | › SaaS, file, query-based, and streaming connectors | L21-24 | prose | These connectors use a connection, an ingestion pipeline, and destination tables. | [[dbx-ingest-data-from-databases-and-saas-applications#SaaS, file, query-based, and streaming connectors]] |
| s3 | › CDC database connectors | L25-37 | prose, list | In the standard architecture, database connectors use CDC to ingest changes from relational databases such as SQL Server, MySQL, and PostgreSQL, and include two additional components: Ingestion gateway: Extracts… | [[dbx-ingest-data-from-databases-and-saas-applications#CDC database connectors]] |
| s4 | Choose CDC or query-based ingestion | L38-54 | prose, table | For a database source, choose CDC when the source supports it and you need fresh data. Contains table columns Feature, Query-based connectors, CDC database connectors. | [[dbx-ingest-data-from-databases-and-saas-applications#Choose CDC or query-based ingestion]] |
| s5 | Video walkthroughs | L55-64 | prose | The following video demonstrates ingestion from databases with Lakeflow Connect: The following video demonstrates ingestion from Salesforce with Lakeflow Connect: | [[dbx-ingest-data-from-databases-and-saas-applications#Video walkthroughs]] |
| s6 | Deploy pipelines as code | L65-68 | prose | You can create managed ingestion pipelines in the UI, or define them in Declarative Automation Bundles so that you version control each pipeline and deploy it the same way to development, staging, and production. | [[dbx-ingest-data-from-databases-and-saas-applications#Deploy pipelines as code]] |
| s7 | Next steps | L69-75 | list | - Ingest database changes with change data capture; Create a gateway and an ingestion pipeline for a database with change data capture; - Ingest database rows with a query-based connector; Ingest database rows on a… | [[dbx-ingest-data-from-databases-and-saas-applications#Next steps]] |
