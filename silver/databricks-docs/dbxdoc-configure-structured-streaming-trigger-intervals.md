---
doc_id: dbxdoc-configure-structured-streaming-trigger-intervals
title: "Configure Structured Streaming trigger intervals"
bronze: "bronze/databricks-docs-de-associate/Configure Structured Streaming trigger intervals.md"
bronze_sha1: 2ca03b0c7fdc
source_url: https://docs.databricks.com/aws/en/structured-streaming/triggers
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Configure Structured Streaming trigger intervals

Trang tài liệu chính thức Databricks (AWS). Learn how to configure Structured Streaming trigger intervals, including processingTime, AvailableNow, and real-time mode, to balance cost and latency on Databricks. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | Apache Spark Structured Streaming processes data incrementally. | [[dbx-configure-structured-streaming-trigger-intervals#Giới thiệu]] |
| s1 | Trigger modes overview | L20-38 | prose, table, callout | The following table summarizes the trigger modes available in Structured Streaming: In serverless notebooks and jobs, only Trigger.AvailableNow() and Trigger.Once() are supported. Contains table columns Trigger Mode, Syntax Example (Python), Best For. | [[dbx-configure-structured-streaming-trigger-intervals#Trigger modes overview]] |
| s2 | processingTime: Time-based trigger intervals | L39-44 | prose | Structured Streaming refers to time-based trigger intervals as "fixed interval micro-batches". | [[dbx-configure-structured-streaming-trigger-intervals#processingTime: Time-based trigger intervals]] |
| s3 | AvailableNow: Incremental batch processing | L45-51 | prose, callout | In Databricks Runtime 11.3 LTS and above, Trigger.Once is deprecated. | [[dbx-configure-structured-streaming-trigger-intervals#AvailableNow: Incremental batch processing]] |
| s4 | › Supported data sources | L52-64 | prose, table | Databricks supports using Trigger.AvailableNow for incremental batch processing from many Structured Streaming sources. Contains table columns Source, Minimum Databricks Runtime version. | [[dbx-configure-structured-streaming-trigger-intervals#Supported data sources]] |
| s5 | realTime: Ultra-low-latency operational workloads | L65-73 | prose, callout | Real-time mode for Structured Streaming targets sub-second end-to-end latency, as low as five milliseconds. | [[dbx-configure-structured-streaming-trigger-intervals#realTime: Ultra-low-latency operational workloads]] |
| s6 | Control cloud storage cost | L74-79 | prose | By default, if you don't set a trigger mode, Structured Streaming sets the trigger mode to processingTime and the interval to 0. | [[dbx-configure-structured-streaming-trigger-intervals#Control cloud storage cost]] |
| s7 | Change trigger intervals between runs | L80-83 | prose | You can change the trigger interval between runs while using the same checkpoint. | [[dbx-configure-structured-streaming-trigger-intervals#Change trigger intervals between runs]] |
| s8 | › Behavior when changing intervals | L84-90 | prose, list | If a Structured Streaming query stops while a micro-batch is currently processing, that micro-batch must complete before the new trigger interval applies. | [[dbx-configure-structured-streaming-trigger-intervals#Behavior when changing intervals]] |
| s9 | › Recover from query failures | L91-96 | prose | If you try to recover from a query failure with an incremental batch, a trigger interval change doesn't solve the problem. | [[dbx-configure-structured-streaming-trigger-intervals#Recover from query failures]] |
