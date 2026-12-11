---
topic: databricks-docs
sources: [dbxdoc-ingest-with-sql-and-spark-apis#s0-s3]
updated: 2026-11-30
---

# Ingest with SQL and Spark APIs

Trang tài liệu chính thức Databricks (AWS): Learn how to ingest data into Databricks Lakeflow Connect using SQL and Spark APIs for more customizable ingestion pipelines than managed connectors. Bài giữ nguyên nội dung gốc (tiếng Anh) của 4 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-ingest-with-sql-and-spark-apis#s0]

This page describes how to ingest data into Databricks Lakeflow Connect using SQL and Spark APIs, which offer higher levels of ingestion pipeline customization compared to the managed connectors. Use it to choose an ingestion approach by data source and level of pipeline customization.

## Layers of the ETL stack   ^[dbxdoc-ingest-with-sql-and-spark-apis#s1]

Some connectors operate at one level of the ETL stack. For example, Databricks offers fully-managed connectors for enterprise applications like Salesforce and databases like SQL Server. Other connectors operate at multiple layers of the ETL stack. For example, you can use SQL and Spark APIs in either Structured Streaming for full customization or Lakeflow pipelines for a more managed experience.

![[bronze/attachments/3c4a1e6c147cb9e5f7e5cba00280df78_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/etl-stack-2654dc0593041b5291eb7434683080c6.png)

Databricks recommends starting with the most managed layer. If it doesn't satisfy your requirements (for example, if it doesn't support your data source), drop down to the next layer.

The following table describes the three layers of ingestion products, ordered from most customizable to most managed:

| Layer | Description |
| --- | --- |
| [Structured Streaming](https://docs.databricks.com/aws/en/structured-streaming/concepts) | Apache Spark Structured Streaming is a streaming engine that offers end-to-end fault tolerance with exactly-once processing guarantees using Spark APIs. |
| [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/concepts/) | Lakeflow pipelines extend Structured Streaming, offering a declarative framework for creating data pipelines. You can define the transformations to perform on your data, and Lakeflow pipelines manage orchestration, monitoring, data quality, errors, and more. They offer more automation and less overhead than Structured Streaming. |
| [Managed connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/) | Fully-managed connectors build on Lakeflow pipelines, offering even more automation for the most popular data sources. They extend Lakeflow pipelines functionality to also include source-specific authentication, CDC, edge case handling, long-term API maintenance, automated retries, automated schema evolution, and so on. Therefore, they offer even more automation for any supported data sources. |

## Choose an option   ^[dbxdoc-ingest-with-sql-and-spark-apis#s2]

The following table lists SQL and Spark ingestion options by data source and level of pipeline customization. For a fully automated ingestion experience, use [managed connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/) instead.

SQL examples for incremental ingestion from cloud object storage use `CREATE STREAMING TABLE` syntax. It offers SQL users a scalable ingestion experience, therefore it's the recommended alternative to `COPY INTO`.

| Source | More customization | Some customization | More automation |
| --- | --- | --- | --- |
| Cloud object storage | [Auto Loader with Structured Streaming](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/unity-catalog)  **check mark yes** Python  **check mark yes** Scala | [Auto Loader with Lakeflow pipelines](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/patterns#pipeline-syntax)  **check mark yes** Python  **check mark yes** SQL | [Auto Loader with Databricks SQL](https://docs.databricks.com/aws/en/sql/mv-st/streaming#load-files-with-auto-loader)  **check mark yes** SQL |
| SFTP servers | [Ingest files from SFTP servers](https://docs.databricks.com/aws/en/ingestion/sftp)  (Python, SQL) | N/A | N/A |
| Apache Kafka | [Structured Streaming with Kafka source](https://docs.databricks.com/aws/en/connect/streaming/kafka/)  **check mark yes** Python  **check mark yes** Scala | [Lakeflow pipelines with Kafka source](https://docs.databricks.com/aws/en/ldp/load#load-data-from-a-message-bus)  **check mark yes** Python  **check mark yes** SQL | [Databricks SQL with Kafka source](https://docs.databricks.com/aws/en/sql/mv-st/streaming#streaming-ingestion-from-other-sources)  **check mark yes** SQL |
| Amazon Kinesis | [Structured Streaming with Kinesis source](https://docs.databricks.com/aws/en/connect/streaming/kinesis/)  **check mark yes** Python  **check mark yes** Scala | [Lakeflow pipelines with Kinesis source](https://docs.databricks.com/aws/en/ldp/load#load-data-from-a-message-bus)  **check mark yes** Python  **check mark yes** SQL | [Databricks SQL with Kinesis source](https://docs.databricks.com/aws/en/sql/mv-st/streaming#streaming-ingestion-from-other-sources)  **check mark yes** SQL |
| Google Pub/Sub | [Structured Streaming with Pub/Sub source](https://docs.databricks.com/aws/en/connect/streaming/pub-sub)  **check mark yes** Python  **check mark yes** Scala | [Lakeflow pipelines with Pub/Sub source](https://docs.databricks.com/aws/en/ldp/load#load-data-from-a-message-bus)  **check mark yes** Python  **check mark yes** SQL | [Databricks SQL with Pub/Sub source](https://docs.databricks.com/aws/en/sql/mv-st/streaming#streaming-ingestion-from-other-sources)  **check mark yes** SQL |
| Apache Pulsar | [Structured Streaming with Pulsar source](https://docs.databricks.com/aws/en/connect/streaming/pulsar)  **check mark yes** Python  **check mark yes** Scala | [Lakeflow pipelines with Pulsar source](https://docs.databricks.com/aws/en/ldp/load#load-data-from-a-message-bus)  **check mark yes** Python  **check mark yes** SQL | [Databricks SQL with Pulsar source](https://docs.databricks.com/aws/en/sql/mv-st/streaming#streaming-ingestion-from-other-sources)  **check mark yes** SQL |

## Ingestion schedules   ^[dbxdoc-ingest-with-sql-and-spark-apis#s3]

You can configure ingestion pipelines to run on a recurring schedule or continuously.

| Use case | Pipeline mode |
| --- | --- |
| Batch ingestion | [Triggered](https://docs.databricks.com/aws/en/ldp/concepts/pipeline-mode#triggered): Processes new data on a schedule or when manually triggered. |
| Streaming ingestion | [Continuous](https://docs.databricks.com/aws/en/ldp/concepts/pipeline-mode#continuous): Processes new data as it arrives in the source. |

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-structured-streaming-concepts]] — trang gốc có link tới trang *Structured Streaming concepts*
- [[dbx-lakeflow-connect-connector-concepts]] — trang gốc có link tới trang *Lakeflow Connect connector concepts*
- [[dbx-using-auto-loader-with-unity-catalog]] — trang gốc có link tới trang *Using Auto Loader with Unity Catalog*
- [[dbx-common-data-loading-patterns]] — trang gốc có link tới trang *Common data loading patterns*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-ingest-with-sql-and-spark-apis]] (silver) — https://docs.databricks.com/aws/en/ingestion
