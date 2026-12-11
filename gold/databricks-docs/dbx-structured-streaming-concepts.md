---
topic: databricks-docs
sources: [dbxdoc-structured-streaming-concepts#s0-s4]
updated: 2026-11-30
---

# Structured Streaming concepts

Trang tài liệu chính thức Databricks (AWS): Learn how Structured Streaming supports real-time operational workloads and micro-batch analytical pipelines with familiar Spark APIs. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-structured-streaming-concepts#s0]

Apache Spark Structured Streaming lets you build streaming applications and pipelines with the same Spark APIs you use for batch processing. On Databricks, it supports two processing modes:

- **Real-time mode (RTM)**: Designed for sub-second operational workloads, such as fraud detection and real-time personalization. RTM processes records as they arrive, with end-to-end latency as low as five milliseconds. See [Real-time mode concepts](https://docs.databricks.com/aws/en/structured-streaming/real-time/concepts).
- **Micro-batch mode**: Designed for analytical pipelines and extract, transform, and load (ETL) workloads. Micro-batch mode processes streams in small batches, balancing compute cost with latency requirements measured in seconds or minutes. Micro-batch processing is the default mode.

Both modes use the same Structured Streaming APIs. For queries supported by both modes, you can switch modes through the trigger and compute configuration. See [Set up real-time mode](https://docs.databricks.com/aws/en/structured-streaming/real-time/setup).

Structured Streaming also powers streaming in [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/), built on Apache Spark™ Declarative Pipelines. Pipelines manage orchestration, checkpoints, and recovery, and you define transformations in SQL or Python.

For a step-by-step tutorial, see [Run your first Structured Streaming workload](https://docs.databricks.com/aws/en/structured-streaming/tutorial).

## Read from a data stream   ^[dbxdoc-structured-streaming-concepts#s1]

Use Structured Streaming to incrementally ingest data from supported data sources.

- - [Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/)
	- Incrementally and efficiently process new data files as they arrive in cloud storage.
- - [Delta Lake table streaming reads and writes](https://docs.databricks.com/aws/en/structured-streaming/delta-lake)
	- Use Delta Lake tables as streaming sources and sinks with exactly-once processing guarantees.
- - [SQL and Spark APIs](https://docs.databricks.com/aws/en/ingestion/)
	- Connect to message buses, queues, and enterprise applications using SQL and Spark APIs.
- - [Micro-batch size](https://docs.databricks.com/aws/en/structured-streaming/batch-size)
	- Limit input rates to maintain consistent batch sizes and prevent processing delays.

## Write to a data sink   ^[dbxdoc-structured-streaming-concepts#s2]

Configure how Structured Streaming delivers data to target systems.

- - [Checkpoints](https://docs.databricks.com/aws/en/structured-streaming/checkpoints)
	- Store processing state to enable fault tolerance and exactly-once delivery semantics.
- - [Output mode](https://docs.databricks.com/aws/en/structured-streaming/output-mode)
	- Choose between append, update, and complete modes for stateful streaming queries.
- - [Trigger intervals](https://docs.databricks.com/aws/en/structured-streaming/triggers)
	- Set trigger intervals to balance latency and cost for your processing requirements.
- - [Real-time mode in Structured Streaming](https://docs.databricks.com/aws/en/structured-streaming/real-time/)
	- Process data for real-time workloads with end-to-end latency as low as five milliseconds.

## Stateful and stateless processing   ^[dbxdoc-structured-streaming-concepts#s3]

Stateless queries process rows without retaining state. Stateful queries maintain intermediate state for aggregations, joins, and deduplication.

- - [Stateless streaming queries](https://docs.databricks.com/aws/en/structured-streaming/stateless-streaming)
	- Optimize queries that process data without maintaining intermediate state.
- - [Watermarks](https://docs.databricks.com/aws/en/structured-streaming/watermarks)
	- Control how long Structured Streaming waits for late-arriving data in stateful operations.
- - [Deduplication](https://docs.databricks.com/aws/en/structured-streaming/deduplication)
	- Remove duplicate records from a stream with watermarks, deduplication keys, or the target table.
- - [Stateful streaming](https://docs.databricks.com/aws/en/structured-streaming/stateful-streaming)
	- Manage aggregations, stream-stream joins, and deduplication using stateful operators.

## Monitor and manage   ^[dbxdoc-structured-streaming-concepts#s4]

Track query performance, apply optimizations, and govern data access for production Structured Streaming workloads.

- - [Monitor with StreamingQueryListener](https://docs.databricks.com/aws/en/structured-streaming/stream-monitoring)
	- Track query progress and performance metrics using the Spark UI and listener API.
- - [Tutorial: Monitor a query with StreamingQueryListener](https://docs.databricks.com/aws/en/structured-streaming/stream-monitoring-tutorial)
	- Attach a listener and log query progress metrics to a Unity Catalog table.
- - [Govern with Unity Catalog](https://docs.databricks.com/aws/en/structured-streaming/unity-catalog)
	- Configure Unity Catalog for streaming workloads with governance and access control.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-what-is-auto-loader]] — trang gốc có link tới trang *What is Auto Loader?*
- [[dbx-ingest-with-sql-and-spark-apis]] — trang gốc có link tới trang *Ingest with SQL and Spark APIs*
- [[dbx-configure-structured-streaming-trigger-intervals]] — trang gốc có link tới trang *Configure Structured Streaming trigger intervals*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-structured-streaming-concepts]] (silver) — https://docs.databricks.com/aws/en/structured-streaming/concepts
