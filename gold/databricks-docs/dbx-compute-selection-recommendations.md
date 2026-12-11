---
topic: databricks-docs
sources: [dbxdoc-compute-selection-recommendations#s0-s4]
updated: 2026-11-30
---

# Compute selection recommendations

Trang tài liệu chính thức Databricks (AWS): Choose Databricks compute for notebooks, jobs, pipelines, and SQL workloads, and evaluate serverless performance modes for scheduled batch jobs. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-compute-selection-recommendations#s0]

Choose a compute type for your notebooks, jobs, pipelines, or SQL workloads in Databricks. The compute resources you can choose or create depend on your permissions.

For guidance on configuring classic compute resources, see [Classic compute configuration best practices](https://docs.databricks.com/aws/en/compute/cluster-config-best-practices).

## Choose compute for your interactive notebooks   ^[dbxdoc-compute-selection-recommendations#s1]

| Compute type | When to use |
| --- | --- |
| Serverless compute | Generally recommended. Offers faster start-up, automatic scaling, and lower cost. |
| Serverless SQL warehouse | For SQL-based analytics and reporting. Optimized for SQL query performance. |
| Classic all-purpose compute | When you need RDD APIs or R language support. |

For more on notebook compute, see [Notebook compute resources](https://docs.databricks.com/aws/en/notebooks/notebook-compute).

## Choose compute for your jobs   ^[dbxdoc-compute-selection-recommendations#s2]

When configuring a job, select a compute resource for each task.

| Compute type | When to use |
| --- | --- |
| Serverless compute | Recommended for most automated workloads. Databricks manages the infrastructure and scaling. Choose a [performance mode](https://docs.databricks.com/aws/en/compute/serverless/performance-modes#choose) based on the workload's completion and data freshness requirements. |
| SQL warehouse | For SQL tasks. Use a warehouse type that fits your latency and cost needs. |
| Classic jobs compute | For non-SQL jobs that require custom cluster settings not available in serverless. |
| Classic all-purpose compute | Generally avoid. Not optimized for automated workloads. |

To view a table of recommended compute types for each task type, see [Recommended compute for each task](https://docs.databricks.com/aws/en/jobs/compute#compute-recommendations).

For scheduled batch jobs on serverless compute, Databricks recommends evaluating standard mode for lower cost when representative runs meet your completion and data freshness requirements. Use performance-optimized mode for fast feedback during development or when standard mode cannot meet your timing requirements. New serverless jobs default to performance-optimized mode, so select standard mode explicitly. See [Switch a job to standard mode](https://docs.databricks.com/aws/en/compute/serverless/performance-modes#job).

For automated work on classic all-purpose compute, [review serverless compatibility](https://docs.databricks.com/aws/en/compute/serverless/migration) and [create a job](https://docs.databricks.com/aws/en/jobs/configure-job) that uses serverless compute.

### Choose compute for pipelines   ^[dbxdoc-compute-selection-recommendations#s3]

When configuring a pipeline, either use serverless compute or a classic pipeline.

| Compute type | When to use |
| --- | --- |
| Serverless compute | Recommended for most automated workloads. Databricks manages the infrastructure and scaling. Choose a [performance mode](https://docs.databricks.com/aws/en/compute/serverless/performance-modes#choose) based on the workload's completion and data freshness requirements. |
| Classic pipeline compute | When you need a feature not supported in serverless or when you are working with the legacy Hive metastore. |

## Choose a SQL warehouse type for your SQL workloads   ^[dbxdoc-compute-selection-recommendations#s4]

There are three SQL warehouse types you can choose from:

| Warehouse type | When to use |
| --- | --- |
| Serverless SQL warehouse | Recommended for BI, ETL, and exploratory analysis. Startup typically 2–6 seconds and scales rapidly. |
| Pro SQL warehouse | Use when serverless is not available or you require custom networking (for example, federation or hybrid). |
| Classic SQL warehouse | Entry-level performance. Use for basic interactive exploration when serverless or pro are not options. |

For more considerations on choosing a SQL warehouse type, see [SQL warehouse types](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-types).

## Liên kết
- [[#Choose compute for your jobs]] **DETAILS** → [[#Choose compute for pipelines]] — mục con *Choose compute for pipelines*

## Liên quan
- [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines]] — trang gốc có link tới trang *Choose a performance mode for serverless jobs and pipelines*
- [[dbx-configure-compute-for-jobs]] — trang gốc có link tới trang *Configure compute for jobs*
- [[dbx-configure-and-edit-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit Lakeflow Jobs*
- [[dbx-sql-warehouse-types]] — trang gốc có link tới trang *SQL warehouse types*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-compute-selection-recommendations]] (silver) — https://docs.databricks.com/aws/en/compute/choose-compute
