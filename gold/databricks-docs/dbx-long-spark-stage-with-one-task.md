---
topic: databricks-docs
sources: [dbxdoc-long-spark-stage-with-one-task#s0-s1]
updated: 2026-11-30
---

# Long Spark stage with one task

Trang tài liệu chính thức Databricks (AWS): A long Spark stage with only one task leaves the cluster idle. Fix common causes such as a window without PARTITION BY, gzip files, or coalesce(1). Bài giữ nguyên nội dung gốc (tiếng Anh) của 2 mục, gồm 0 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-long-spark-stage-with-one-task#s0]

A long-running stage with only one task has no parallelism. While the task runs, one CPU does the work, and the rest of the cluster might be idle. Adding workers doesn't help, because Spark can't spread the work across them.

Use this page when the [longest stage](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage) has exactly one task. If the stage has many tasks, check it for skew and spill. See [Skew and spill](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-page).

## Common causes and fixes   ^[dbxdoc-long-spark-stage-with-one-task#s1]

A single-task stage most often has one of these causes. Find the one that matches your code, and then apply the fix:

- **An expensive UDF on small data.** Small input might land in a single partition, so one task runs the whole [UDF](https://docs.databricks.com/aws/en/udf/). Rewrite the UDF using native functions if you can. Otherwise, `repartition()` the DataFrame before you apply the UDF. See [Slow UDFs](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/slow-spark-stage-low-io#slow-udfs).
- **A window function without `PARTITION BY`.** Without a `PARTITION BY` clause, the [window](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-window-functions) spans the whole dataset, so one task processes every row. Add a `PARTITION BY` clause if your logic allows it.
- **An unsplittable file type.** Spark can't read files such as gzip files in multiple parts, so one large task reads each file. If you read the same files repeatedly, ingest them one time into a Delta Lake table and query the table instead.
- **The `multiLine` option on JSON or CSV reads.** Set `multiLine` only when records span multiple lines. See [Read multi-line JSON files](https://docs.databricks.com/aws/en/query/formats/json#read-multi-line-json-files).
- **Schema inference on a large file.** Specify the schema instead of inferring it. See [Specify a schema](https://docs.databricks.com/aws/en/query/formats/csv#specify-schema).
- **`repartition(1)` or `coalesce(1)`.** These force all data into one partition. Remove them, or use more partitions, unless you need a single output file.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-skew-and-spill]] — trang gốc có link tới trang *Skew and spill*
- [[dbx-read-and-write-json-files]] — trang gốc có link tới trang *Read and write JSON files*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-long-spark-stage-with-one-task]] (silver) — https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/one-spark-task
