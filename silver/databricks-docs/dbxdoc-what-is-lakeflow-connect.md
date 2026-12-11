---
doc_id: dbxdoc-what-is-lakeflow-connect
title: "What is Lakeflow Connect?"
bronze: "bronze/databricks-docs-de-associate/What is Lakeflow Connect.md"
bronze_sha1: ad72bb2a83d6
source_url: https://docs.databricks.com/aws/en/ingestion/overview
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# What is Lakeflow Connect?

Trang tài liệu chính thức Databricks (AWS). Learn about Databricks Lakeflow Connect, which offers efficient connectors to ingest data from enterprise applications, databases, cloud storage, local files, and more. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Lakeflow Connect offers connectors to ingest data from local files, popular enterprise applications, databases, cloud storage, message buses, and more. | [[dbx-what-is-lakeflow-connect#Giới thiệu]] |
| s1 | Connectors by type | L15-31 | prose, list | Lakeflow Connect organizes connectors by the type of source you ingest from. | [[dbx-what-is-lakeflow-connect#Connectors by type]] |
| s2 | Flexible service models | L32-40 | prose, table | Lakeflow Connect offers a broad range of connectors for enterprise applications, cloud storage, databases, message buses, and more. Contains table columns Option, Description. | [[dbx-what-is-lakeflow-connect#Flexible service models]] |
| s3 | Unification with core Databricks tools | L41-44 | prose | Lakeflow Connect uses core Databricks features to provide comprehensive data management. | [[dbx-what-is-lakeflow-connect#Unification with core Databricks tools]] |
| s4 | Fast, scalable ingestion | L45-48 | prose | Lakeflow Connect uses incremental reads and writes to enable efficient ingestion. | [[dbx-what-is-lakeflow-connect#Fast, scalable ingestion]] |
| s5 | Common use cases | L49-61 | prose, table | Customers ingest data to solve their organizations' most challenging problems. Contains table columns Use case, Description. | [[dbx-what-is-lakeflow-connect#Common use cases]] |
| s6 | Layers of the ETL stack | L62-74 | prose, table | Some connectors operate at one level of the ETL stack. Contains table columns Layer, Description. | [[dbx-what-is-lakeflow-connect#Layers of the ETL stack]] |
| s7 | Managed connectors | L75-86 | prose, list | You can use fully-managed connectors to ingest from enterprise applications and databases. | [[dbx-what-is-lakeflow-connect#Managed connectors]] |
| s8 | Community connectors | L87-90 | prose | Community connectors extend Lakeflow Connect to sources without managed connector support. | [[dbx-what-is-lakeflow-connect#Community connectors]] |
| s9 | Custom connectors | L91-94 | prose | Custom connectors let you build your own connector for a source that has no managed connector. | [[dbx-what-is-lakeflow-connect#Custom connectors]] |
| s10 | SQL and Spark APIs | L95-98 | prose | In addition to the managed connectors, Databricks offers customizable SQL and Spark APIs for ingesting from cloud object storage and message buses. | [[dbx-what-is-lakeflow-connect#SQL and Spark APIs]] |
| s11 | Create or modify a table from file upload (Add data UI) | L99-102 | prose | You can ingest files that reside on your local network, files uploaded to a volume, or files downloaded from an internet location. | [[dbx-what-is-lakeflow-connect#Create or modify a table from file upload (Add data UI)]] |
| s12 | Ingestion partners | L103-106 | prose | Many third-party tools support batch or streaming ingestion into Databricks. | [[dbx-what-is-lakeflow-connect#Ingestion partners]] |
| s13 | DIY ingestion | L107-110 | prose | Databricks provides a general compute platform. | [[dbx-what-is-lakeflow-connect#DIY ingestion]] |
| s14 | Ingestion alternatives | L111-119 | prose, table | Databricks recommends ingestion for most use cases because it scales to accommodate high data volumes, low-latency querying, and third-party API limits. Contains table columns Tool, Description. | [[dbx-what-is-lakeflow-connect#Ingestion alternatives]] |
