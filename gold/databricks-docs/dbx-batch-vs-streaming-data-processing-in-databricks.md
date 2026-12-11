---
topic: databricks-docs
sources: [dbxdoc-batch-vs-streaming-data-processing-in-databricks#s0-s5]
updated: 2026-11-30
---

# Batch vs. streaming data processing in Databricks

Trang tài liệu chính thức Databricks (AWS): Batch processing reprocesses all available source data, while streaming processes only new data. Compare the two and when to use each in Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-batch-vs-streaming-data-processing-in-databricks#s0]

Batch and streaming are two data processing semantics used for data engineering workloads, including ingestion, transformation, and real-time processing.

Streaming is commonly associated with low-latency and continuous processing from message buses, such as Apache Kafka.

However, in Databricks it has a more expansive definition. The underlying engine of Lakeflow pipelines (Apache Spark and Structured Streaming) has a unified architecture for batch and streaming processing:

- The engine can treat sources like [cloud object storage](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/) and [Delta Lake](https://docs.databricks.com/aws/en/structured-streaming/delta-lake) as streaming sources for efficient incremental processing.
- Streaming processing can be run in both triggered and continuous manners, giving you the flexibility to control cost and performance tradeoffs for your streaming workloads.

Below are the fundamental semantic differences that distinguish batch and streaming, including their advantages and disadvantages, and considerations for choosing them for your workloads.

## Batch semantics   ^[dbxdoc-batch-vs-streaming-data-processing-in-databricks#s1]

With batch processing, the engine does not keep track of what data is already being processed in the source. All of the data currently available in the source is processed at the time of processing. In practice, a batch data source is typically partitioned logically, for example, by day or region, to limit data reprocessing.

For example, calculating the average item sales price, aggregated at an hourly granularity, for a sales event run by an e-commerce company can be scheduled as batch processing to calculate the average sales price every hour. With batch, data from previous hours is reprocessed each hour, and the previously calculated results are overwritten to reflect the latest results.

![[bronze/attachments/d72f5e48c519faaf49741b4a25fef19b_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/batch_processing-1ee3514f897e41fc427fb82ec53ec27c.png)

## Streaming semantics   ^[dbxdoc-batch-vs-streaming-data-processing-in-databricks#s2]

With streaming processing, the engine keeps track of what data is being processed and only processes new data in subsequent runs. In the example above, you can schedule streaming processing instead of batch processing to calculate the average sales price every hour. With streaming, only new data added to the source since the last run is processed. The newly calculated results must be appended to the previously calculated results to check the complete results.

![[bronze/attachments/7fbe781baf8b9c6db624de1e292560f5_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/streaming_processing-89808077298d199bf802922a5a5940ee.png)

### Micro-batch and real-time processing   ^[dbxdoc-batch-vs-streaming-data-processing-in-databricks#s3]

Choose a Structured Streaming execution mode based on your workload's latency requirements:

- **Micro-batch mode**: Process new data in small batches for analytical pipelines and ETL workloads with latency requirements measured in seconds or minutes.
- **Real-time mode (RTM)**: Process records as they arrive for sub-second operational workloads, such as fraud detection and real-time personalization.

See [Real-time mode concepts](https://docs.databricks.com/aws/en/structured-streaming/real-time/concepts).

## Batch vs. streaming   ^[dbxdoc-batch-vs-streaming-data-processing-in-databricks#s4]

In the example above, streaming is more efficient than batch processing because it processes data incrementally, meaning each run processes only the data added since the previous run. Batch processing can also be incremental, for example, by processing only new partitions, but you must track which data was already processed. Streaming tracks this for you with [checkpoints](https://docs.databricks.com/aws/en/structured-streaming/checkpoints). However, streaming processing gets more complex with scenarios like out-of-order and late arrival data in the source.

An example of late arrival data is if some sales data from the first hour does not arrive at the source until the second hour:

- In batch processing, the late arrival data from the first hour is processed with data from the second hour and existing data from the first hour. The previous results from the first hour are overwritten and corrected with the late arrival data.
- In streaming processing, the late-arriving data from the first hour is processed without any of the other first-hour data that has been processed. The processing logic must store the sum and count information from the first hour's average calculations to correctly update the previous results.

These streaming complexities are typically introduced when the processing is stateful, such as [joins](https://docs.databricks.com/aws/en/transform/join), [aggregations](https://docs.databricks.com/aws/en/transform/aggregation), and [deduplications](https://docs.databricks.com/aws/en/structured-streaming/deduplication).

For stateless streaming processing, such as appending new data from the source, handling out-of-order and late arrival data is less complex, as the late arriving data can be appended to the previous results as the data arrives in the source.

The table below outlines the pros and cons of batch and streaming processing and the different product features that support these two processing semantics in Databricks Lakeflow.

| Processing semantic | Pros | Cons | Data engineering products |
| --- | --- | --- | --- |
| Batch | - Processing logic is simple. - Results are always accurate and reflect all the available data in the source. | - It is not as efficient; data is reprocessed in a particular batch partition. - Slower, could handle latency requirements from hours to minutes, but not seconds or milliseconds. | - Lakeflow pipelines [Materialized view flow](https://docs.databricks.com/aws/en/ldp/concepts/flows) and [materialized view](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views). - Databricks Runtime - [Apache Spark](https://docs.databricks.com/aws/en/spark/) (`spark.read.load()` and `spark.write.save()`). |
| Streaming | - Efficient, only new data is processed. - Faster, could handle latency requirements from hours to minutes, seconds, and milliseconds. | - Processing logic could be complex, especially for stateful processing such as joins, aggregations, deduplications, etc. - Results cannot always be accurate, considering out-of-order and late-arrival data. | - [Lakeflow Connect](https://docs.databricks.com/aws/en/ingestion/overview). - Lakeflow pipelines [Append flow, apply change flow](https://docs.databricks.com/aws/en/ldp/concepts/flows#flow-types), [streaming table](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables), and [sink](https://docs.databricks.com/aws/en/ldp/concepts/sinks). - Databricks Runtime - [Spark Structured Streaming](https://docs.databricks.com/aws/en/structured-streaming/concepts) (`spark.readStream.load()` and `spark.writeStream.start()`). |

## Recommendations   ^[dbxdoc-batch-vs-streaming-data-processing-in-databricks#s5]

The table below outlines the recommended processing semantics based on the characteristics of the data processing workloads at each layer of the [medallion architecture](https://docs.databricks.com/aws/en/lakehouse/medallion).

| Medallion layer | Workload characteristics | Recommendation |
| --- | --- | --- |
| Bronze | - Ingestion workloads. - Typically involves no or stateless processing for incremental append from data sources. - The size of data is typically larger. | - Streaming processing is generally a better choice, given users can benefit from the advantages of streaming but not get exposed to the complexities of stateful streaming processing. |
| Silver | - Transformation workloads. - Typically involves both stateless processing such as filtering and stateful processing such as joins, aggregations, and deduplications. | - Use batch processing (with [incremental refresh](https://docs.databricks.com/aws/en/ldp/incremental-refresh) in materialized views). - Use streaming processing as an option for use cases where efficiency and latency is much more important than results accuracy. Be mindful of the complexities introduced by stateful streaming processing. |
| Gold | - Last-mile aggregation workloads. - Typically involves stateful processing such as joins and aggregations. - The size of data is generally smaller. | - Use batch processing (with [incremental refresh](https://docs.databricks.com/aws/en/ldp/incremental-refresh) in materialized views). |

## Liên kết
- [[#Streaming semantics]] **DETAILS** → [[#Micro-batch and real-time processing]] — mục con *Micro-batch and real-time processing*

## Liên quan
- [[dbx-ingest-data-from-cloud-object-storage]] — trang gốc có link tới trang *Ingest data from cloud object storage*
- [[dbx-work-with-joins-on-databricks]] — trang gốc có link tới trang *Work with joins on Databricks*
- [[dbx-aggregate-data-on-databricks]] — trang gốc có link tới trang *Aggregate data on Databricks*
- [[dbx-materialized-views]] — trang gốc có link tới trang *Materialized views*
- [[dbx-what-is-lakeflow-connect]] — trang gốc có link tới trang *What is Lakeflow Connect?*
- [[dbx-streaming-tables]] — trang gốc có link tới trang *Streaming tables*
- [[dbx-structured-streaming-concepts]] — trang gốc có link tới trang *Structured Streaming concepts*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-batch-vs-streaming-data-processing-in-databricks]] (silver) — https://docs.databricks.com/aws/en/data-engineering/batch-vs-streaming
