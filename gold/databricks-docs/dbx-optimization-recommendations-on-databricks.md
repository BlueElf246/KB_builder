---
topic: databricks-docs
sources: [dbxdoc-optimization-recommendations-on-databricks#s0-s5]
updated: 2026-11-30
---

# Optimization recommendations on Databricks

Trang tài liệu chính thức Databricks (AWS): Speed up Databricks workloads with automatic optimizations, such as disk caching and AQE, and ones you configure, such as range joins and isolation levels. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 0 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-optimization-recommendations-on-databricks#s0]

Slow queries and high compute costs usually come from a few root causes: reading more data than a query needs, shuffling data between nodes, choosing a poor query plan, or rewriting files that didn't change. Databricks addresses many of these causes automatically on workloads ranging from large-scale ETL processing to ad-hoc, interactive queries. Other optimizations apply only when you turn them on or tune them for a specific workload.

This page starts with recommendations for most workloads, then groups optimizations by whether they run automatically or require you to configure them, and describes the problem each one solves. Most Databricks Runtime optimizations require Delta Lake, the default format for tables in Databricks.

## Start with these recommendations   ^[dbxdoc-optimization-recommendations-on-databricks#s1]

These choices deliver the biggest performance gains for most workloads. They also help many of the automatic optimizations on this page work at full effect.

- **Use liquid clustering for table layout.** [Liquid clustering](https://docs.databricks.com/aws/en/tables/clustering) replaces table partitioning and `ZORDER`. It organizes data by the columns you frequently filter on, which improves [data skipping](https://docs.databricks.com/aws/en/tables/data-skipping) and dynamic file pruning.
- **Use Unity Catalog managed tables.** [Predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization) maintains managed tables automatically. See [Unity Catalog managed tables for Delta Lake and Apache Iceberg](https://docs.databricks.com/aws/en/tables/managed).
- **Use Photon-enabled compute.** Predictive I/O requires Photon, and so does dynamic file pruning in `MERGE`, `UPDATE`, and `DELETE` statements. See [What is Photon?](https://docs.databricks.com/aws/en/compute/photon).
- **Enable deletion vectors.** Predictive I/O uses deletion vectors to avoid rewriting whole files during updates, deletes, and merges, and row-level concurrency requires them. For Delta Lake tables, you must enable deletion vectors explicitly. See [Deletion vectors in Databricks](https://docs.databricks.com/aws/en/tables/features/deletion-vectors).
- **Use the latest Databricks Runtime.** New versions include the newest performance enhancements. Some optimizations require a minimum Databricks Runtime version or Photon-enabled compute. See each page for requirements.

## Automatic optimizations   ^[dbxdoc-optimization-recommendations-on-databricks#s2]

These optimizations are on by default. You don't need to enable them, but some deliver more benefit when your tables and compute meet certain conditions, such as using Photon or keeping table statistics current.

- [Disk caching](https://docs.databricks.com/aws/en/optimizations/disk-cache): Speeds up queries that repeatedly read the same remote Parquet and Delta Lake data files. Databricks caches copies of the files on the local storage of compute nodes so that later reads run locally. Databricks enables it automatically on worker instance types that support it.
- [Dynamic file pruning](https://docs.databricks.com/aws/en/optimizations/dynamic-file-pruning): Skips files that can't contain matching rows in joins on Delta Lake tables. `MERGE`, `UPDATE`, and `DELETE` statements require Photon-enabled compute for dynamic file pruning.
- [Low shuffle merge](https://docs.databricks.com/aws/en/optimizations/low-shuffle-merge): Speeds up `MERGE` operations that update or delete a few rows in each file. Low shuffle merge processes unmodified rows without a shuffle and preserves their existing data layout.
- [Adaptive query execution](https://docs.databricks.com/aws/en/optimizations/aqe): Re-optimizes query plans while queries run, based on the actual size of the data. This fixes slow join strategies, too many small tasks, and skewed tasks that come from inaccurate estimates.
- [Predictive I/O](https://docs.databricks.com/aws/en/optimizations/predictive-io): Speeds up data scans and reduces the data rewritten during updates, deletes, and merges on Photon-enabled compute.
- [Cost-based optimizer](https://docs.databricks.com/aws/en/optimizations/cbo): Uses table and column statistics to choose efficient query plans, especially for queries with multiple joins. The cost-based optimizer depends on statistics, so collect them and keep them up to date.
- [Predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization): Runs `OPTIMIZE`, `VACUUM`, and `ANALYZE` on Unity Catalog managed tables automatically, so you don't need to schedule table maintenance. It also keeps the statistics that the cost-based optimizer uses up to date. To check whether it's enabled for your account, see [Verify whether predictive optimization is enabled](https://docs.databricks.com/aws/en/optimizations/predictive-optimization#check-po-enabled).

## Optimizations you configure   ^[dbxdoc-optimization-recommendations-on-databricks#s3]

These optimizations require you to turn them on, tune them, or change table configuration. Use them when a workload needs behavior that the defaults don't cover.

- [Archival support](https://docs.databricks.com/aws/en/optimizations/archive-delta): Use when cloud lifecycle policies move older table files to archival storage tiers to reduce storage costs. Archival support tells Databricks to ignore files older than a specified period, so the lifecycle policy doesn't break queries that only read recent data. This feature is in Public Preview.
- [Range join](https://docs.databricks.com/aws/en/optimizations/range-join): Use when joins use a point in interval or interval overlap condition. Databricks SQL optimizes range joins automatically. On other compute, tune range joins with join hints or session configuration.
- [Isolation levels and write conflicts](https://docs.databricks.com/aws/en/optimizations/isolation/): Use when concurrent writes to the same table conflict, or when a workload needs stricter guarantees than the default WriteSerializable isolation level. [Serializable isolation](https://docs.databricks.com/aws/en/optimizations/isolation/isolation-levels) reduces throughput for concurrent writes. [Row-level concurrency](https://docs.databricks.com/aws/en/optimizations/isolation/row-level-concurrency) automatically resolves many conflicts between concurrent writes on tables that meet its requirements.
- [Full-text search indexes](https://docs.databricks.com/aws/en/optimizations/full-text-search-indexes): Use when queries search text columns for substrings or words with the `search` or `isearch` functions. The index skips files that can't contain matching rows. This feature is in Beta.

> [!note]
> Bloom filter indexes are a deprecated data skipping feature. They add write overhead and are difficult to tune. If your tables have them, see [Bloom filter indexes (deprecated)](https://docs.databricks.com/aws/en/optimizations/bloom-filters) to replace and remove them.

## Other performance features   ^[dbxdoc-optimization-recommendations-on-databricks#s4]

- [Higher order functions](https://docs.databricks.com/aws/en/semi-structured/higher-order-functions) have built-in, optimized performance for many operations that don't have common Spark operators. Higher order functions perform better than user-defined functions.
- Databricks has built-in operators and special syntax for working with [complex data types](https://docs.databricks.com/aws/en/semi-structured/complex-types), including arrays, structs, and JSON strings.
- Spark SQL queries [JSON strings](https://docs.databricks.com/aws/en/semi-structured/json) without parsing them first.
- To control the size of the data files that writes produce, see [Control data file size](https://docs.databricks.com/aws/en/tables/tune-file-size).
- For table design and maintenance guidance, see [Best practices: Delta Lake](https://docs.databricks.com/aws/en/delta/best-practices).

## Diagnose slow or expensive workloads   ^[dbxdoc-optimization-recommendations-on-databricks#s5]

If a workload is slower or more expensive than expected and you don't know why, use the Spark UI to find the bottleneck before you change configuration. See [Diagnose cost and performance issues using the Spark UI](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-use-liquid-clustering-for-tables]] — trang gốc có link tới trang *Use liquid clustering for tables*
- [[dbx-predictive-optimization-for-unity-catalog-managed-tables]] — trang gốc có link tới trang *Predictive optimization for Unity Catalog managed tables*
- [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg]] — trang gốc có link tới trang *Unity Catalog managed tables for Delta Lake and Apache Iceberg*
- [[dbx-adaptive-query-execution]] — trang gốc có link tới trang *Adaptive query execution*
- [[dbx-transform-complex-data-types]] — trang gốc có link tới trang *Transform complex data types*
- [[dbx-query-json-strings]] — trang gốc có link tới trang *Query JSON strings*
- [[dbx-best-practices-delta-lake]] — trang gốc có link tới trang *Best practices: Delta Lake*
- [[dbx-diagnose-cost-and-performance-issues-using-the-spark-ui]] — trang gốc có link tới trang *Diagnose cost and performance issues using the Spark UI*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-optimization-recommendations-on-databricks]] (silver) — https://docs.databricks.com/aws/en/optimizations
