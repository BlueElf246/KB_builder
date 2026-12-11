---
topic: databricks-docs
sources: [dbxdoc-compute#s0-s5]
updated: 2026-11-30
---

# Compute

Trang tài liệu chính thức Databricks (AWS): Learn about the types of Databricks compute available in your workspace. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-compute#s0]

Databricks compute refers to the selection of computing resources available on Databricks to run your data engineering, data science, and analytics workloads. Choose from serverless compute for on-demand scaling, classic compute for customizable resources, or SQL warehouses for optimized analytics.

For pricing details across compute types, see the [Databricks pricing page](https://databricks.com/product/pricing).

## Serverless compute   ^[dbxdoc-compute#s1]

On-demand, automatically managed compute that scales based on your workload requirements.

- - [Serverless compute for notebooks](https://docs.databricks.com/aws/en/compute/serverless/notebooks)
	- Interactive Python and SQL execution in notebooks with automatic scaling and no infrastructure management.
- - [Serverless compute for jobs](https://docs.databricks.com/aws/en/jobs/run-serverless-jobs)
	- Run Lakeflow Jobs without configuring or deploying infrastructure. Automatically provisions and scales compute resources.
- - [Serverless pipelines](https://docs.databricks.com/aws/en/ldp/serverless)
	- Run Lakeflow pipelines without configuring or deploying infrastructure. Automatically provisions and scales compute resources.
- - [Serverless compute limitations](https://docs.databricks.com/aws/en/compute/serverless/limitations)
	- Understanding limitations and requirements for serverless workloads and supported configurations.

## Classic compute   ^[dbxdoc-compute#s2]

Provisioned compute resources that you create, configure, and manage for your workloads.

- - [Classic compute overview](https://docs.databricks.com/aws/en/compute/use-compute)
	- Overview of who can access and create classic compute resources.
- - [Configure compute](https://docs.databricks.com/aws/en/compute/configure)
	- Create and configure compute for interactive data analysis in notebooks or automated workflows with Lakeflow Jobs.
- - [Standard compute](https://docs.databricks.com/aws/en/compute/standard-overview)
	- Multi-user compute with shared resources for cost-effective collaboration. [Lakeguard](https://docs.databricks.com/aws/en/compute/lakeguard) provides secure user isolation.
- - [Dedicated compute](https://docs.databricks.com/aws/en/compute/dedicated-overview)
	- Compute resource assigned to a single user or group.
- - [Instance pools](https://docs.databricks.com/aws/en/compute/pool-index)
	- Pre-configured instances that reduce compute startup time and provide cost savings for frequent workloads.

## SQL warehouses   ^[dbxdoc-compute#s3]

Optimized compute resources for specific use cases and advanced functionality. SQL warehouses can be configured as serverless or classic.

- - [SQL warehouses](https://docs.databricks.com/aws/en/compute/sql-warehouse/)
	- Optimized compute for **SQL** queries, analytics, and business intelligence workloads with **serverless** or **classic** options.
- - [SQL warehouse types](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-types)
	- Understanding the differences between serverless and classic SQL warehouse options to choose the right type for your workloads.

## Additional topics   ^[dbxdoc-compute#s4]

- - [What is Photon?](https://docs.databricks.com/aws/en/compute/photon)
	- High-performance query engine that accelerates **SQL** workloads and provides faster data processing.
- - [What is Lakeguard?](https://docs.databricks.com/aws/en/compute/lakeguard)
	- Security framework that provides data governance and access control for compute resources.

For information about working with compute using the command line or APIs, see [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/) and the [Databricks REST API reference](https://docs.databricks.com/api/workspace).

## Reserved ports   ^[dbxdoc-compute#s5]

Certain ports on the driver node are reserved for internal Databricks services. To avoid conflicts, do not bind services to the following ports:

- 1023
- 6059
- 6060
- 6061
- 6062: Occupied by ipywidgets by default. You can change the port if needed. See [ipywidgets](https://docs.databricks.com/aws/en/notebooks/ipywidgets#requirements).
- 7071
- 7077
- 10000
- 15001
- 15002
- 36423
- 38841
- 39909
- 40000
- 40001
- 41063

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-serverless-compute-limitations]] — trang gốc có link tới trang *Serverless compute limitations*
- [[dbx-classic-compute-overview]] — trang gốc có link tới trang *Classic compute overview*
- [[dbx-standard-compute-overview]] — trang gốc có link tới trang *Standard compute overview*
- [[dbx-dedicated-compute-overview]] — trang gốc có link tới trang *Dedicated compute overview*
- [[dbx-sql-warehouse-types]] — trang gốc có link tới trang *SQL warehouse types*
- [[dbx-databricks-cli]] — trang gốc có link tới trang *Databricks CLI*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-compute]] (silver) — https://docs.databricks.com/aws/en/compute
