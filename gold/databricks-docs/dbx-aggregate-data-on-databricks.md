---
topic: databricks-docs
sources: [dbxdoc-aggregate-data-on-databricks#s0-s5]
updated: 2026-11-30
---

# Aggregate data on Databricks

Trang tài liệu chính thức Databricks (AWS): Learn the basics of data aggregation on Databricks. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 0 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-aggregate-data-on-databricks#s0]

This article introduces the general semantics for aggregation and discusses the differences between results computed using batch queries, materialized views, and streaming.

## Batch aggregates   ^[dbxdoc-aggregate-data-on-databricks#s1]

Batch aggregation is the default behavior observed when running an ad hoc query in SQL or processing data with Apache Spark DataFrames.

An aggregate query written against a table or data source computes the aggregate statistics for all records in the data source. Databricks leverages optimizations and metadata whenever possible to optimize these queries, and can compute many aggregates efficiently for large datasets.

Batch aggregation latency and compute costs can increase as data size increases, and pre-computed frequently referenced aggregate values can save users substantial time and money. Databricks recommends using materialized views to incrementally update aggregate values. See [Incremental aggregates](#incremental).

## Stateful aggregates   ^[dbxdoc-aggregate-data-on-databricks#s2]

Aggregates defined in streaming workloads are stateful. Stateful aggregates track observed records over time and recompute results when processing new data.

You must use watermarks when computing stateful aggregates. Omitting a watermark from a stateful aggregate query results in state information building up infinitely over time. This results in processing slowdowns and can lead to out-of-memory errors.

You should not use a stateful aggregate to calculate statistics over an entire dataset. Databricks recommends using materialized views for incremental aggregate calculation on an entire dataset. See [Incremental aggregates](#incremental).

Configuring workloads that compute stateful aggregates efficiently and correctly requires understanding how data arrives from source systems and how Databricks uses watermarks, output modes, and trigger intervals to control query state and results computation.

## Incremental aggregates   ^[dbxdoc-aggregate-data-on-databricks#s3]

You can use materialized views to compute many aggregate values incrementally. Materialized views automatically track changes in the data source and apply appropriate updates to aggregate values on refresh. The results returned by a materialized view are equivalent to those returned by recomputing aggregate results on source data with a batch job or ad hoc query.

## Approximate aggregates   ^[dbxdoc-aggregate-data-on-databricks#s4]

While Databricks excels at computing on extremely large datasets, using approximation for aggregates can accelerate query processing and reduce costs when you don't require precise results.

Using `LIMIT` statements is sometimes good enough for getting a quick snapshot of data, but does not introduce randomness, or guarantee that sampling is distributed across the dataset.

Spark SQL has the following native methods for approximating aggregations on numeric or categorical data:

- [`approx_count_distinct` aggregate function](https://docs.databricks.com/aws/en/sql/language-manual/functions/approx_count_distinct)
- [`approx_percentile` aggregate function](https://docs.databricks.com/aws/en/sql/language-manual/functions/approx_percentile)
- [`approx_top_k` aggregate function](https://docs.databricks.com/aws/en/sql/language-manual/functions/approx_top_k)

You can also specify a sample percent with `TABLESAMPLE` to generate a random sample from a dataset and calculate approximate aggregates. See [TABLESAMPLE clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-sampling).

## Monitor datasets using aggregate statistics   ^[dbxdoc-aggregate-data-on-databricks#s5]

Data profiling uses aggregate statistics and data distributions to track data quality over time. You can generate reports to visualize trends and schedule alerts to flag unexpected changes in data. See [Data profiling](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/data-profiling/).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-aggregate-data-on-databricks]] (silver) — https://docs.databricks.com/aws/en/transform/aggregation
