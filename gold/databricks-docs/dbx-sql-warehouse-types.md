---
topic: databricks-docs
sources: [dbxdoc-sql-warehouse-types#s0-s8]
updated: 2026-11-30
---

# SQL warehouse types

Trang tài liệu chính thức Databricks (AWS): Compare serverless, pro, classic, and Lakehouse Real-Time SQL warehouse types on Databricks by performance features, use cases, and defaults. Bài giữ nguyên nội dung gốc (tiếng Anh) của 9 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-sql-warehouse-types#s0]

Databricks SQL supports serverless, pro, and classic types. The following sections compare the features and performance of each type.

Additionally, [Lakehouse Real-Time](https://docs.databricks.com/aws/en/compute/sql-warehouse/real-time) (Beta) is a specialized serverless warehouse type for sub-second, high-concurrency read queries. See [Lakehouse Real-Time SQL warehouses](#real-time).

## Performance capabilities by type   ^[dbxdoc-sql-warehouse-types#s1]

Each SQL warehouse type has different performance capabilities. The following table shows the performance features supported by each SQL warehouse type.

| Warehouse type | Photon Engine | Predictive IO | Intelligent Workload Management |
| --- | --- | --- | --- |
| Serverless | ✓ | ✓ | ✓ |
| Pro | ✓ | ✓ |  |
| Classic | ✓ |  |  |

The following list describes each performance feature:

- **Photon**: The built-in vectorized query engine on Databricks. It makes your existing SQL and DataFrame API calls faster and reduces your total cost per workload.
- **Predictive IO**: A suite of features for speeding up selective scan operations in SQL queries. Predictive IO can provide a wide range of speedups.
- **Intelligent workload management (IWM)**: A set of features that enhances Databricks SQL Serverless's ability to process large numbers of queries quickly and cost-effectively. Using AI-powered prediction and dynamic management techniques, IWM works to verify that workloads have the right amount of resources quickly. The key difference lies in the AI capabilities in Databricks SQL to respond dynamically to workload demands rather than using static thresholds.
	> [!note]
	> For pricing for each warehouse type and a detailed feature comparison, see [Databricks SQL](https://www.databricks.com/product/pricing/databricks-sql). To learn about the latest Databricks SQL features, see [Databricks SQL release notes](https://docs.databricks.com/aws/en/sql/release-notes/).

## Performance differences between SQL warehouse types   ^[dbxdoc-sql-warehouse-types#s2]

Each SQL warehouse type has different performance characteristics.

### Serverless SQL warehouses   ^[dbxdoc-sql-warehouse-types#s3]

Using the Databricks [serverless architecture](https://docs.databricks.com/aws/en/getting-started/high-level-architecture), a serverless SQL warehouse supports all of the performance features of Databricks SQL. With a serverless SQL warehouse and its performance features, you get:

- Rapid startup time (typically between 2 and 6 seconds).
- Rapid upscaling to acquire more compute when needed for maintaining low latency.
- Query admittance is closer to the hardware's limitation than the virtual machine.
- Quick downscaling to minimize costs when demand is low, providing consistent performance with optimized costs and resources.

Choose a serverless SQL warehouse for the best startup performance, the most efficient IO, smarter handling of query demand that varies greatly over time, and rapid autoscaling when query queuing occurs. See [Intelligent Workload Management and autoscaling](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-behavior#serverless-autoscaling).

A serverless SQL warehouse performs well with these types of workloads:

- ETL
- Business intelligence
- Exploratory analysis

> [!important]
> SQL warehouses do not support [credential passthrough](https://docs.databricks.com/aws/en/archive/credential-passthrough/). Databricks recommends using Unity Catalog for data governance. See [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog/).

### Pro SQL warehouses   ^[dbxdoc-sql-warehouse-types#s4]

A pro SQL warehouse supports Photon and Predictive IO, but does not support Intelligent Workload Management. Unlike a serverless SQL warehouse, its compute layer exists in your AWS account rather than in your Databricks account. Without Intelligent Workload Management, a pro SQL warehouse is less responsive to query demand that varies greatly over time, cannot autoscale as rapidly as a serverless SQL warehouse, and takes several minutes to start up (typically about 4 minutes). See [Queuing and autoscaling logic](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-behavior#scaling).

Use a pro SQL warehouse when:

- Serverless SQL warehouses are not available in a region.
- You have custom-defined networking and want to connect to databases in your network in the cloud or on-premises for federation or a hybrid-type architecture. For example, use a pro SQL warehouse if you want to put other services into your network such as an event bus or databases, or you want to connect your network to your on-premises network.

### Classic SQL warehouses   ^[dbxdoc-sql-warehouse-types#s5]

A classic SQL warehouse supports Photon but does not support Predictive IO or Intelligent Workload Management. Unlike a serverless SQL warehouse, its compute layer exists in your AWS account rather than in your Databricks account. Without those features, a classic SQL warehouse provides only entry-level performance, below a serverless or pro SQL warehouse. It also takes several minutes to start up (typically about 4 minutes) and scales up and down with less responsiveness than a serverless SQL warehouse. See [Queuing and autoscaling logic](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-behavior#scaling).

Use a classic SQL warehouse to run interactive queries for data exploration with entry-level performance and Databricks SQL features.

> [!note]
> For information about sizing your SQL warehouse and how it scales in response to query queuing, see [Queuing and autoscaling logic](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-behavior#scaling).

### Lakehouse Real-Time SQL warehouses   ^[dbxdoc-sql-warehouse-types#s6]

> [!beta]
> [Lakehouse Real-Time](https://docs.databricks.com/aws/en/compute/sql-warehouse/real-time) (Lakehouse//RT) is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types).

Lakehouse Real-Time (Lakehouse//RT) is a serverless warehouse type built for low-latency, high-concurrency workloads. It delivers sub-second SQL read queries against Unity Catalog tables, making it suited to serving analytical data to applications, running operational analytics, and powering BI dashboards with hundreds to thousands of concurrent users.

Lakehouse//RT supports read (`SELECT`) queries and `CREATE TABLE AS SELECT` (CTAS). For details, requirements, and limitations, see [Lakehouse Real-Time](https://docs.databricks.com/aws/en/compute/sql-warehouse/real-time).

## Identify the type of a SQL warehouse   ^[dbxdoc-sql-warehouse-types#s7]

To see the type of an existing SQL warehouse, look at its type label. The label shows **Serverless**, **Pro**, **Classic**, or **Real-Time**, and it appears on the **SQL Warehouses** page and on the warehouse's detail page. **Real-Time** means the warehouse is a [Lakehouse//RT](https://docs.databricks.com/aws/en/compute/sql-warehouse/real-time) warehouse.

## What are the warehouse type defaults?   ^[dbxdoc-sql-warehouse-types#s8]

For workspaces in [regions](https://docs.databricks.com/aws/en/resources/supported-regions) that support serverless SQL warehouses and satisfy the [requirements](https://docs.databricks.com/aws/en/admin/sql/serverless#requirements):

- Using the UI, the default SQL warehouse type is serverless.
	- If your account needs updated [terms of use](https://docs.databricks.com/aws/en/admin/sql/serverless#accept-terms), workspace admins are prompted in the Databricks SQL UI.
- Using the [SQL warehouses API](https://docs.databricks.com/api/workspace/warehouses) with default parameters, the default SQL warehouse type is classic. To use serverless, set the `enable_serverless_compute` parameter to `true` and `warehouse_type` to `pro`. If this workspace used the SQL warehouses API to create a warehouse between September 1, 2022 and April 30, 2023, and fits the requirements for serverless SQL warehouses, the default remains set to `true`. To avoid ambiguity, especially for organizations with many workspaces, Databricks recommends always setting this field.
- If the workspace uses a [legacy external Hive metastore](https://docs.databricks.com/aws/en/archive/external-metastores/external-hive-metastore), serverless SQL warehouses are not supported. The default SQL warehouse type is the same as if serverless compute were disabled, which is pro in the UI and classic using the API. Also, contact your Databricks account team to learn more about Unity Catalog or other options.

For workspaces that do not support serverless SQL warehouses:

- Using the UI, the default SQL warehouse type is pro.
- Using the [SQL warehouses API](https://docs.databricks.com/api/workspace/warehouses) with default parameters, the default SQL warehouse type is classic.

> [!note]
> If your account needs updated [terms of use](https://docs.databricks.com/aws/en/admin/sql/serverless#accept-terms), workspace admins are prompted in the Databricks SQL UI.

## Liên kết
- [[#Performance differences between SQL warehouse types]] **DETAILS** → [[#Serverless SQL warehouses]] — mục con *Serverless SQL warehouses*
- [[#Performance differences between SQL warehouse types]] **DETAILS** → [[#Pro SQL warehouses]] — mục con *Pro SQL warehouses*
- [[#Performance differences between SQL warehouse types]] **DETAILS** → [[#Classic SQL warehouses]] — mục con *Classic SQL warehouses*
- [[#Performance differences between SQL warehouse types]] **DETAILS** → [[#Lakehouse Real-Time SQL warehouses]] — mục con *Lakehouse Real-Time SQL warehouses*

## Liên quan
- [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior]] — trang gốc có link tới trang *SQL warehouse sizing, scaling, and queuing behavior*
- [[dbx-what-is-unity-catalog]] — trang gốc có link tới trang *What is Unity Catalog?*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-sql-warehouse-types]] (silver) — https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-types
