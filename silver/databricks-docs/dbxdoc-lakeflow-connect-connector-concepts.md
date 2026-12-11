---
doc_id: dbxdoc-lakeflow-connect-connector-concepts
title: "Lakeflow Connect connector concepts"
bronze: "bronze/databricks-docs-de-associate/Lakeflow Connect connector concepts.md"
bronze_sha1: 46828e513e01
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Lakeflow Connect connector concepts

Trang tài liệu chính thức Databricks (AWS). Learn the core concepts behind Databricks Lakeflow Connect connectors, including connector types, architecture, orchestration, and incremental ingestion. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | Lakeflow Connect connectors are in various release states. | [[dbx-lakeflow-connect-connector-concepts#Giới thiệu]] |
| s1 | Connector types | L20-34 | list | - Community connectors; Ingest data using open-source, community-built connectors. | [[dbx-lakeflow-connect-connector-concepts#Connector types]] |
| s2 | Architecture | L35-38 | prose | Each connector type has a distinct set of components. | [[dbx-lakeflow-connect-connector-concepts#Architecture]] |
| s3 | Query-based connector components | L39-48 | prose, table | A query-based connector queries the source database directly on a schedule, without a gateway or staging storage. Contains table columns Component, Description. | [[dbx-lakeflow-connect-connector-concepts#Query-based connector components]] |
| s4 | Streaming connector components | L49-58 | prose, table | A streaming connector continuously reads messages from a message bus or event streaming source and writes them to streaming tables. Contains table columns Component, Description. | [[dbx-lakeflow-connect-connector-concepts#Streaming connector components]] |
| s5 | Orchestration | L59-70 | prose, image | You can run your ingestion pipeline on one or more custom schedules. | [[dbx-lakeflow-connect-connector-concepts#Orchestration]] |
| s6 | Incremental ingestion | L71-78 | prose | Lakeflow Connect uses incremental ingestion to improve pipeline efficiency. | [[dbx-lakeflow-connect-connector-concepts#Incremental ingestion]] |
| s7 | Networking | L79-86 | prose, list | There are several options for connecting to a SaaS application or database. | [[dbx-lakeflow-connect-connector-concepts#Networking]] |
| s8 | Deployment | L87-90 | prose | You can deploy ingestion pipelines using Declarative Automation Bundles, which enable best practices like source control, code review, testing, and continuous integration and delivery (CI/CD). | [[dbx-lakeflow-connect-connector-concepts#Deployment]] |
| s9 | › Create connections programmatically | L91-103 | prose, list, callout | For connectors that use API-only authentication (all database connectors and most SaaS connectors), you can create connections programmatically using notebooks, the Databricks CLI, or Declarative Automation Bundles… | [[dbx-lakeflow-connect-connector-concepts#Create connections programmatically]] |
| s10 | Failure recovery | L104-109 | prose | As a fully-managed service, Lakeflow Connect aims to automatically recover from issues when possible. | [[dbx-lakeflow-connect-connector-concepts#Failure recovery]] |
| s11 | Monitoring | L110-115 | prose | Lakeflow Connect provides alerting and monitoring to help you maintain your pipelines. | [[dbx-lakeflow-connect-connector-concepts#Monitoring]] |
| s12 | Community connectors | L116-119 | prose | Community connectors extend Lakeflow Connect to sources without managed connector support. | [[dbx-lakeflow-connect-connector-concepts#Community connectors]] |
| s13 | Custom connectors | L120-123 | prose | If no managed or community connector supports your source, you can build your own custom connector and run it in your workspace. | [[dbx-lakeflow-connect-connector-concepts#Custom connectors]] |
| s14 | Dependence on external services | L124-129 | prose | Databricks SaaS, database, and other fully-managed connectors depend on the accessibility, compatibility, and stability of the application, database, or external service they connect to. | [[dbx-lakeflow-connect-connector-concepts#Dependence on external services]] |
