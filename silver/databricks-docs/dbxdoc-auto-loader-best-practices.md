---
doc_id: dbxdoc-auto-loader-best-practices
title: "Auto Loader best practices"
bronze: "bronze/databricks-docs-de-associate/Auto Loader best practices.md"
bronze_sha1: e2223cf19d69
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/best-practices
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Auto Loader best practices

Trang tài liệu chính thức Databricks (AWS). Best practices for setting up and running Auto Loader reliably, cost-effectively, and at scale. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | This page describes best practices you can apply to configure Auto Loader to run reliably, cost-effectively, and at scale for your use case. | [[dbx-auto-loader-best-practices#Giới thiệu]] |
| s1 | Choose the right execution framework | L19-24 | prose | The best execution framework for your use case depends on how much control you need over the pipeline and how much operational overhead you want to manage. | [[dbx-auto-loader-best-practices#Choose the right execution framework]] |
| s2 | Choose the right scheduling and trigger type | L25-34 | prose, list | The best scheduling and trigger type for your use case depends on your latency requirements and file arrival patterns. | [[dbx-auto-loader-best-practices#Choose the right scheduling and trigger type]] |
| s3 | Choose the right file discovery mode | L35-46 | prose, table | Auto Loader supports three file discovery modes with different tradeoffs in setup complexity, scalability, and cost. Contains table columns Mode, Setup complexity, Scalability, Cost, When to use. | [[dbx-auto-loader-best-practices#Choose the right file discovery mode]] |
| s4 | › Enable file events | L47-61 | prose, list, code:python | File events require a one-time cloud permissions grant and an external location configured to use the managed file events service. Contains code python. | [[dbx-auto-loader-best-practices#Enable file events]] |
| s5 | › When you cannot use file events | L62-70 | prose, list | You might not be able to use file events when: The external location is not configured with file events. | [[dbx-auto-loader-best-practices#When you cannot use file events]] |
| s6 | Manage schema evolution | L71-84 | prose, table | Auto Loader infers schema automatically, but how you configure schema evolution affects data completeness and pipeline stability. Contains table columns Scenario, Recommendation. | [[dbx-auto-loader-best-practices#Manage schema evolution]] |
| s7 | › Use schema hints for known field types | L85-96 | prose, code:python | Use the cloudFiles.schemaHints option to enforce types for fields you know in advance, while still allowing schema inference for other fields. Contains code python. | [[dbx-auto-loader-best-practices#Use schema hints for known field types]] |
| s8 | › Use type widening for compatible type changes | L97-108 | prose, code:python | The addNewColumnsWithTypeWidening schema evolution mode automatically widens compatible types (for example, int to long) instead of routing data to the _rescued_data column. Contains code python. | [[dbx-auto-loader-best-practices#Use type widening for compatible type changes]] |
| s9 | › Ingest as Variant type for unpredictable schemas | L109-122 | prose, code:python | When your data does not conform to any specific schema, or the schema changes continuously, ingest the data as a Variant type. Contains code python. | [[dbx-auto-loader-best-practices#Ingest as Variant type for unpredictable schemas]] |
| s10 | Handle bad data and data quality | L123-126 | prose | The following practices help you detect, capture, and isolate bad data before it propagates to downstream layers. | [[dbx-auto-loader-best-practices#Handle bad data and data quality]] |
| s11 | › Enable _rescued_data and _corrupt_record | L127-143 | prose, list, code:python | Auto Loader provides two columns for capturing data that fails to parse cleanly. Contains code python. | [[dbx-auto-loader-best-practices#Enable _rescued_data and _corrupt_record]] |
| s12 | › Use Lakeflow pipelines expectations for monitoring | L144-162 | prose, code:python | Set Lakeflow pipelines expectations to verify that _rescued_data and _corrupt_record are NULL under normal conditions. Contains code python. | [[dbx-auto-loader-best-practices#Use Lakeflow pipelines expectations for monitoring]] |
| s13 | › Isolate corrupt data | L163-178 | prose, code:python | Isolate rows containing unparsable data in a dedicated sink for investigation. Contains code python. | [[dbx-auto-loader-best-practices#Isolate corrupt data]] |
| s14 | › Annotate data with source file metadata | L179-192 | prose, code:python | Include the _metadata column in your Auto Loader ingestion queries. Contains code python. | [[dbx-auto-loader-best-practices#Annotate data with source file metadata]] |
| s15 | Optimize cost and performance | L193-212 | prose, list, callout, code:python | The following practices reduce the three main cost drivers for Auto Loader: cloud LIST API calls, idle compute, and long-term storage growth. Contains code python. | [[dbx-auto-loader-best-practices#Optimize cost and performance]] |
| s16 | Checkpoint management | L213-223 | prose, list | The checkpoint stores the stream's progress and file state. | [[dbx-auto-loader-best-practices#Checkpoint management]] |
| s17 | File events best practices | L224-227 | prose | For file events best practices, see Best practices for Auto Loader with file events. | [[dbx-auto-loader-best-practices#File events best practices]] |
