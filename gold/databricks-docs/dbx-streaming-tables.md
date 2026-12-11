---
topic: databricks-docs
sources: [dbxdoc-streaming-tables#s0-s4]
updated: 2026-11-30
---

# Streaming tables

Trang tài liệu chính thức Databricks (AWS): A streaming table is a Delta table with built-in streaming and incremental processing, for append-only ingestion and low-latency streaming in pipelines. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 0 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-streaming-tables#s0]

A streaming table is a Delta table with additional support for streaming or incremental data processing. A streaming table can be targeted by one or more flows in a pipeline.

For guidance on when to use streaming tables versus materialized views or views, see [When to use views, materialized views, and streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/#when-to-use-views-mvs-and-sts).

Streaming tables are a good choice for data ingestion for the following reasons:

- Each input row is handled only once, which models the vast majority of ingestion workloads (that is, by appending or upserting rows into a table).
- They can handle large volumes of append-only data.

Streaming tables are also a good choice for low-latency streaming transformations because they can reason over rows and windows of time, handle high volumes of data, and provide low-latency processing.

The following diagram shows how flows read from streaming sources and write incrementally to a Streaming table within a pipeline.

![[bronze/attachments/5c6acb9da51dd3bcd06d848b15f935bd_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/streaming-table-ingestion-36268f5d53fcfb68928d79d094eb2826.png)

On each update, the flows associated with a streaming table read the changed information in a streaming source, and append new information to that table.

Streaming tables are owned and updated by a single pipeline. You explicitly define streaming tables in the source code of the pipeline. Tables defined by a pipeline can't be changed or updated by any other pipeline. You can define multiple flows to append to a single streaming table.

Databricks creates internal tables to support streaming table processing. These tables appear in `system.information_schema.tables` but are not visible in Catalog Explorer or other workspace UI pages.

> [!note]
> When you create a standalone streaming table, outside of a Lakeflow pipeline, Databricks creates a pipeline that is used to update the table. You can see the pipeline by selecting **Jobs & Pipelines** from the left navigation in your workspace. You can add the **Pipeline type** column to your view. Streaming tables defined in a pipeline have a type of `ETL`. Standalone streaming tables have a type of `MV/ST`.

For more information about flows, see [Load and process data incrementally with Lakeflow pipeline flows](https://docs.databricks.com/aws/en/ldp/concepts/flows).

## Streaming tables for ingestion   ^[dbxdoc-streaming-tables#s1]

Streaming tables are designed for append-only data sources and process inputs only once. This makes them well-suited for ingestion workloads where data arrives continuously and must be reliably captured without reprocessing existing records. Databricks supports ingesting into streaming tables from cloud object storage (using Auto Loader) and from streaming message buses such as Apache Kafka, Azure Event Hubs, and Google Pub/Sub. For ingestion how-tos and code examples, see [Load data in pipelines](https://docs.databricks.com/aws/en/ldp/load).

> [!note]
> To stream source data that changes over time (for example, records that are updated or deleted at the source), use `AUTO CDC` to apply those changes to a streaming table instead of appending them. See [Change data capture and snapshots](https://docs.databricks.com/aws/en/data-engineering/what-is-cdc).

The following diagram illustrates how append-only streaming tables work.

![[bronze/attachments/1309e2ed84e7908fbe5ebb7e320402f2_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/st-timeline-66e27f41aa9ecd88f7bfca561f7367eb.png)

A row that has already been appended to a streaming table will not be re-queried with later updates to the pipeline. If you modify the query (for example, from `SELECT LOWER (name)` to `SELECT UPPER (name)`), existing rows will not update to be uppercase, but new rows will be uppercase. You can trigger a full refresh to requery all previous data from the source table to update all rows in the streaming table.

## Streaming tables and low-latency streaming   ^[dbxdoc-streaming-tables#s2]

Streaming tables are designed for low-latency streaming over bounded state. Streaming tables use checkpoint management, which makes them well-suited for low-latency streaming. However, they expect streams that are naturally bounded or bounded with a watermark.

A naturally bounded stream is produced by a streaming data source that has a well-defined start and end. An example of a naturally bounded stream is reading data from a directory of files where no new files are being added after an initial batch of files is placed. The stream is considered bounded because the number of files is finite, and the stream ends after all of the files have been processed.

You can also use a watermark to bound a stream. A watermark in Structured Streaming is a mechanism that helps handle late data by specifying how long the system should wait for delayed events before considering the window of time as complete. An unbounded stream that does not have a watermark can cause a pipeline to fail due to memory pressure.

For operational workloads that need the lowest possible latency, you can run the pipeline in real-time mode to process records with sub-second, end-to-end latency.

For more information, see:

- [Use real-time mode in Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/real-time)
- [Optimize stateful processing with watermarks](https://docs.databricks.com/aws/en/ldp/stateful-processing)

## Streaming table limitations   ^[dbxdoc-streaming-tables#s3]

Streaming tables have the following limitations:

- **Limited evolution:** You can change the query without recomputing the entire dataset. Without a full refresh, a streaming table only sees each row once, so different queries will have processed different rows. For example, if you add `UPPER()` to a field in the query, only rows processed after the change will be in uppercase. This means you must be aware of all previous versions of the query that are running on your dataset. To reprocess existing rows that were processed prior to the change, a full refresh is required.
- **State management:** Streaming tables are low-latency and require streams that are naturally bounded or bounded with a watermark. For more information, see [Optimize stateful processing with watermarks](https://docs.databricks.com/aws/en/ldp/stateful-processing).
- **Joins don't recompute:** Joins in streaming tables do not recompute when dimensions change. This characteristic can be good for “fast-but-wrong” scenarios. If you want your view to always be correct, you might want to use a materialized view. Materialized views are always correct because they automatically recompute joins when dimensions change. For more information, see [Materialized views](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views). For an example of joining a stream to a static dimension table, see [Stream-static joins](https://docs.databricks.com/aws/en/ldp/transform#stream-static-join).
- **No `CLONE` support:** Streaming tables cannot be used as the source or target of a deep or shallow clone. For other unsupported commands, see [Limitations](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-streaming-table#st-limitations).
- **`REFRESH` privilege required to view the pipeline:** To view the pipeline that backs a streaming table, a non-admin user needs the `REFRESH` privilege on the streaming table in addition to permissions on the pipeline. See [Who can view a pipeline and its output?](https://docs.databricks.com/aws/en/ldp/privileges#view-pipeline-and-output).

## Additional resources   ^[dbxdoc-streaming-tables#s4]

- [Load data in pipelines](https://docs.databricks.com/aws/en/ldp/load)
- [Full refresh for streaming tables](https://docs.databricks.com/aws/en/ldp/full-refresh-st)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-materialized-views]] — trang gốc có link tới trang *Materialized views*
- [[dbx-create-streaming-table]] — trang gốc có link tới trang *CREATE STREAMING TABLE*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-streaming-tables]] (silver) — https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables
