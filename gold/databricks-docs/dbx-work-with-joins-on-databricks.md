---
topic: databricks-docs
sources: [dbxdoc-work-with-joins-on-databricks#s0-s5]
updated: 2026-11-30
---

# Work with joins on Databricks

Trang tài liệu chính thức Databricks (AWS): Learn common patterns for joining datasets on Databricks with batch or stream processing. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 1 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-work-with-joins-on-databricks#s0]

Databricks supports ANSI standard join syntax. This page describes differences between joins with batch and stream processing.

> [!note]
> Databricks also supports standard syntax for the set operators `UNION`, `INTERSECT`, and `EXCEPT`. See [Set operators](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-setops).

## Differences between streaming and batch joins   ^[dbxdoc-work-with-joins-on-databricks#s1]

Joins on Databricks are either stateful or stateless.

All batch joins are stateless joins. Results process immediately and reflect data at the time the query runs. Each time the query executes, new results are calculated based on the specified source data. See [Batch joins](#batch).

Joins between two streaming data sources are stateful. In stateful joins, Databricks tracks information about the data sources and the results and iteratively updates the results. Stateful joins can provide powerful solutions for online data processing, but can be difficult to implement effectively. They have complex operational semantics depending on the output mode, trigger interval, and watermark. See [Stream-stream joins](#stream-stream).

Stream-static joins are stateless, but provide a good option for joining an incremental data source (such as a facts table) with a static data source (such as a slowly-changing dimensional table). Rather than joining all records from both sides each time a query executes, only newly received records from the streaming source are joined with the current version of the static table. See [Stream-static joins](#stream-static).

## Batch joins   ^[dbxdoc-work-with-joins-on-databricks#s2]

Databricks supports standard SQL join syntax, including inner, outer, semi, anti, and cross joins. See [JOIN](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-join).

> [!note]
> Databricks recommends using a materialized view to optimize incremental computation of the results of an inner join. See [Materialized views](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views).

## Stream-stream joins   ^[dbxdoc-work-with-joins-on-databricks#s3]

Joining two streaming data sources can present significant challenges in managing state information and reasoning about results computation and output. Before implementing a stream-stream join, Databricks recommends developing a strong understanding of the operational semantics for stateful streaming, including how watermarks impact state management. See the following pages:

- [What is stateful streaming?](https://docs.databricks.com/aws/en/structured-streaming/stateful-streaming)
- [Apply watermarks to control data processing thresholds](https://docs.databricks.com/aws/en/structured-streaming/watermarks)
- [Stream-Stream joins](https://docs.databricks.com/aws/en/structured-streaming/examples#stream-stream-joins)

Databricks recommends specifying watermarks for both sides of all stream-stream joins. The following join types are supported:

- Inner joins
- Left outer joins
- Right outer joins
- Full outer joins
- Left semi joins

See the Apache Spark Structured Streaming documentation on [stream-stream joins](https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html#stream-stream-joins).

## Stream-static joins   ^[dbxdoc-work-with-joins-on-databricks#s4]

> [!note]
> The described behavior for stream-static joins assumes that the static data is stored using Delta Lake.

A stream-static join joins the latest valid version of a Delta table (the static data) to a data stream using a stateless join.

When Databricks processes a micro-batch of data in a stream-static join, the latest valid version of data from the static Delta table joins with the records present in the current micro-batch. Because the join is stateless, you don't need to configure watermarking and can process results with low latency. The data in the static Delta table used in the join should be slowly-changing.

> [!note]
> If you update the static table between runs, re-processing the same streaming data can produce different results. The output of a stream-static join is not deterministic if the static side of the join is changing because each micro-batch joins against the latest version of the static table at the time of processing

The following example joins the streaming `bookings` table to the static `users` table. It uses the `availableNow` trigger, which is compatible with serverless. See [Configure Structured Streaming trigger intervals](https://docs.databricks.com/aws/en/structured-streaming/triggers).

The example writes the output table and the stream's checkpoint to `main.example_output`, creating the schema and volume if they don't exist. To write somewhere else, change the `catalog` and `schema` values at the top of the example.

```python
catalog = "main"
schema = "example_output"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{schema}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{schema}.checkpoints")

checkpoint_path = f"/Volumes/{catalog}/{schema}/checkpoints/bookings_with_user_info"

streamingDF = spark.readStream.table("samples.wanderbricks.bookings")
staticDF = spark.read.table("samples.wanderbricks.users").select("user_id", "name", "country")

query = (streamingDF
  .join(staticDF, "user_id", "inner")
  .writeStream
  .option("checkpointLocation", checkpoint_path)
  .trigger(availableNow=True)
  .table(f"{catalog}.{schema}.bookings_with_user_info")
)
```

## Join hints on Databricks   ^[dbxdoc-work-with-joins-on-databricks#s5]

Apache Spark supports specifying join hints for range joins and skew joins. Hints for skew joins aren't necessary because Databricks automatically optimizes these joins. See [Hints](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-hints).

Hints for range joins can be useful if join performance is poor and you are performing inequality joins. Examples include joining on timestamp ranges or a range of clustering IDs. See [Range join optimization](https://docs.databricks.com/aws/en/optimizations/range-join) and [Optimize join performance in Databricks](https://docs.databricks.com/aws/en/transform/optimize-joins).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-set-operators]] — trang gốc có link tới trang *Set operators*
- [[dbx-materialized-views]] — trang gốc có link tới trang *Materialized views*
- [[dbx-configure-structured-streaming-trigger-intervals]] — trang gốc có link tới trang *Configure Structured Streaming trigger intervals*
- [[dbx-optimize-join-performance-in-databricks]] — trang gốc có link tới trang *Optimize join performance in Databricks*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-work-with-joins-on-databricks]] (silver) — https://docs.databricks.com/aws/en/transform/join
