---
topic: databricks-docs
sources: [dbxdoc-skew-and-spill#s0-s3]
updated: 2026-11-30
---

# Skew and spill

Trang tài liệu chính thức Databricks (AWS): Find skew and spill in a long Spark stage on the Spark UI stage page, then fix them with AQE skew handling, shuffle partition tuning, or more memory. Bài giữ nguyên nội dung gốc (tiếng Anh) của 4 mục, gồm 0 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-skew-and-spill#s0]

Skew and spill are two of the most common reasons a single stage runs much longer than expected. Both appear on the stage page, along with the fixes to try for each.

Use this page after you open the stage page for the longest stage in a job. To find that stage, see [Diagnosing a long job in Spark](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage). If the stage has only one task, see [Long Spark stage with one task](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/one-spark-task) instead.

## Spill   ^[dbxdoc-skew-and-spill#s1]

Spill happens when Spark runs low on execution memory, which Spark uses for shuffles, joins, sorts, and aggregations. Spark then writes data from memory to disk, which might be expensive. Spill is most common during data shuffling.

Check the stage for spill first. The stage details at the top of the stage page show spill statistics when the stage has spill:

![[bronze/attachments/87f21db3562cc57c405c3760e16449c0_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/spill-stats-27f362b259d25820050f6425429dbded.png)

The stage details also include other metrics, such as Peak Execution Memory. For details about these and other stage metrics, see [Stage detail](https://spark.apache.org/docs/latest/web-ui.html#stage-detail) in the Apache Spark documentation.

If no spill statistics appear, the stage has no spill. If the stage has some spill, try these approaches:

- **Use auto-optimized shuffle.** Set `spark.sql.shuffle.partitions=auto` so that Spark picks the number of shuffle partitions based on the query plan and input data size. See [AQE configuration](https://docs.databricks.com/aws/en/optimizations/aqe#configuration).
- **Reduce the data held in memory.** Reduce the number of rows or columns the query processes, or the size of large columns such as strings, arrays, maps, and structs. See [DATA\_SPILL](https://docs.databricks.com/aws/en/sql/user/queries/performance-insights#data-spill).
- **Increase executor memory.** Total executor memory determines how much data fits in memory before Spark spills it to disk. Use instances with more memory. For complex batch ETL with joins across multiple tables, use fewer, larger workers to reduce the amount of data shuffled. See [Complex batch ETL](https://docs.databricks.com/aws/en/compute/cluster-config-best-practices#complex-etl-sizing-example).
- **Limit the streaming batch size.** If the stage is part of a Structured Streaming query, limit the input rate so that large micro-batches don't cause spill. See [Configure Structured Streaming batch size on Databricks](https://docs.databricks.com/aws/en/structured-streaming/batch-size).

## Skew   ^[dbxdoc-skew-and-spill#s2]

Skew happens when one or a few tasks take much longer than the rest. The other cores sit idle while those tasks finish, which results in poor cluster utilization and longer jobs.

To check for skew, scroll down to **Summary Metrics**. Compare the **Max** duration to the 75th percentile duration. The following screenshot shows a healthy stage, where the 75th percentile and **Max** are the same:

![[bronze/attachments/abe3dbfb81781cd1e004bffbfde1ba85_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/skew-stats-867429c20fe7c3437fc0cac74b101691.png)

If the Max duration exceeds the 75th percentile by 50% or more, the stage might have skew. To fix skew, try these approaches:

- **Check whether AQE handles the skew.** If the skewed stage is part of a *sort merge join* or shuffle hash join, adaptive query execution (AQE) splits skewed partitions automatically, but only when a partition exceeds both of its size thresholds. Broadcast joins are never skew-optimized, and the join type determines which side AQE can optimize. See [Why didn't AQE detect my data skew?](https://docs.databricks.com/aws/en/optimizations/aqe#why-didnt-aqe-detect-my-data-skew).
- **Adjust the AQE skew thresholds.** If the skewed partitions are smaller than the thresholds, adjust `spark.sql.adaptive.skewJoin.skewedPartitionFactor` and `spark.sql.adaptive.skewJoin.skewedPartitionThresholdInBytes`. See [Dynamically handle skew join](https://docs.databricks.com/aws/en/optimizations/aqe#dynamically-handle-skew-join).
- **Salt skewed keys or pre-aggregate.** If a few key values hold most of the data in a join or aggregation, append a random bucket suffix to the skewed keys, and then group and aggregate in two stages. See [Handle data skew](https://docs.databricks.com/aws/en/ldp/best-practices/#skew).
- **Cluster the source table.** If the skew comes from how a stored table is laid out, use liquid clustering, which is suited to tables with heavy data skew. See [Use liquid clustering for tables](https://docs.databricks.com/aws/en/tables/clustering).
- **Rebalance output partitions.** If the skewed stage writes a table, use the `REBALANCE` hint. Spark splits skewed output partitions so that no partition is too large. Spark ignores the hint if AQE isn't enabled. See [Partitioning hints](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-hints#partitioning-hints).

## No skew or spill   ^[dbxdoc-skew-and-spill#s3]

If the stage has no skew or spill, check whether it's I/O bound. To return to the job page, scroll to the top of the stage page and click **Associated Job Ids**:

![[bronze/attachments/5b58f2a5c6489a0dfc51800521e73e42_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/stage-to-job-c28c26c60dcf241a35513de692a80306.png)

Then see [Spark stage high I/O](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-io).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-long-spark-stage-with-one-task]] — trang gốc có link tới trang *Long Spark stage with one task*
- [[dbx-adaptive-query-execution]] — trang gốc có link tới trang *Adaptive query execution*
- [[dbx-use-liquid-clustering-for-tables]] — trang gốc có link tới trang *Use liquid clustering for tables*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-skew-and-spill]] (silver) — https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-page
