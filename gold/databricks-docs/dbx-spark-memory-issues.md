---
topic: databricks-docs
sources: [dbxdoc-spark-memory-issues#s0-s2]
updated: 2026-11-30
---

# Spark memory issues

Trang tài liệu chính thức Databricks (AWS): Verify Spark executor out-of-memory errors in the Spark UI, then fix common causes such as too few shuffle partitions, large broadcasts, skew, and UDFs. Bài giữ nguyên nội dung gốc (tiếng Anh) của 3 mục, gồm 1 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-spark-memory-issues#s0]

When executors run out of memory, Spark removes them and retries their tasks. The job slows down, and after repeated failures the stage and job fail.

Use this page when jobs fail or executors are removed and the compute's event log doesn't show spot or preemptible instance losses or autoscaling. To check the event log, see [Failing jobs or executors removed](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/failing-spark-jobs). If the stage completes but is slow and shows spill, see [Skew and spill](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-page).

## Verifying a memory issue   ^[dbxdoc-spark-memory-issues#s1]

Memory issues often cause errors such as:

```output
SparkException: Job aborted due to stage failure: Task 3 in stage 0.0 failed 4 times, most recent failure: Lost task 3.3 in stage 0.0 (TID 30) (10.139.64.114 executor 4): ExecutorLostFailure (executor 4 exited caused by one of the running tasks) Reason: Remote RPC client disassociated. Likely due to containers exceeding thresholds, or network issues. Check driver logs for WARN messages.
```

These errors are often generic, and other issues might cause them. If you suspect a memory issue, verify it by doubling the memory per core to see whether it resolves the problem.

For example, if the worker type has 4 cores and 16 GB of memory, switch to a worker type with 4 cores and 32 GB of memory. That gives you 8 GB per core instead of 4 GB. The ratio of memory to cores matters, not the total memory. If the job takes longer to fail or doesn't fail at all, memory might be the cause.

If more memory fixes the issue, keep the larger worker type. If it doesn't, or if the extra cost is too high, check the possible causes in the next section.

## Possible causes   ^[dbxdoc-spark-memory-issues#s2]

Memory problems have many possible causes. Start with these common causes:

- **Too few shuffle partitions.** Set `spark.sql.shuffle.partitions` to `auto` so that Spark picks the number of shuffle partitions. See [AQE configuration](https://docs.databricks.com/aws/en/optimizations/aqe#configuration).
- **A large broadcast.** Check for broadcast join hints on large tables, and review the runtime broadcast threshold. See [AQE configuration](https://docs.databricks.com/aws/en/optimizations/aqe#configuration).
- **UDFs.** Each task that runs a [UDF](https://docs.databricks.com/aws/en/udf/) might load all the data in its partition into memory. Rewrite the UDF using native functions, or repartition before you apply it. See [Slow UDFs](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/slow-spark-stage-low-io#slow-udfs).
- **A window function without `PARTITION BY`.** Add a `PARTITION BY` clause so that the [window](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-window-functions) doesn't span the whole dataset. See [Long Spark stage with one task](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/one-spark-task).
- **Skew.** Verify skew in the stage's **Summary Metrics**. See [Skew](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-page#skew). For joins, see [Dynamically handle skew join](https://docs.databricks.com/aws/en/optimizations/aqe#dynamically-handle-skew-join).
- **Streaming state.** For queries that keep [streaming state](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html#state-store), use the RocksDB state store and cap its memory usage. See [Cap RocksDB memory usage](https://docs.databricks.com/aws/en/structured-streaming/rocksdb-state-store#bounded-memory).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-skew-and-spill]] — trang gốc có link tới trang *Skew and spill*
- [[dbx-adaptive-query-execution]] — trang gốc có link tới trang *Adaptive query execution*
- [[dbx-long-spark-stage-with-one-task]] — trang gốc có link tới trang *Long Spark stage with one task*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-spark-memory-issues]] (silver) — https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/spark-memory-issues
