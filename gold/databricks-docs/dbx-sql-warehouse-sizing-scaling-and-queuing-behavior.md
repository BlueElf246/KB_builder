---
topic: databricks-docs
sources: [dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s0-s9]
updated: 2026-11-30
---

# SQL warehouse sizing, scaling, and queuing behavior

Trang tài liệu chính thức Databricks (AWS): Learn about SQL warehouse sizing, autoscaling, and queuing behavior. Bài giữ nguyên nội dung gốc (tiếng Anh) của 10 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s0]

This article explains how to size, scale, and manage query queues for Databricks SQL warehouses to optimize performance and cost. Databricks recommends using a serverless SQL warehouse for most workloads. Serverless SQL warehouses deliver the best performance and efficiency by dynamically managing resources for your queries.

## Serverless SQL warehouse management   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s1]

Serverless SQL warehouses use *Intelligent Workload Management* (IWM) to automatically manage query workloads. IWM is a set of AI-powered features that process queries quickly and cost-effectively without requiring you to manage infrastructure.

### Intelligent Workload Management and autoscaling   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s2]

IWM uses machine learning models to dynamically manage compute resources:

- When a new query arrives, IWM predicts its resource requirements and checks available capacity.
	- If capacity exists, the query starts immediately.
	- If not, the query is placed in a queue.
- IWM continuously monitors the queue. If wait times increase, the autoscaler quickly provisions more clusters to process queued queries.
- When demand drops, IWM scales down resources to reduce costs while keeping enough capacity to handle recent peak loads.

This approach provides:

- Rapid upscaling to maintain low query latency.
- High throughput by admitting queries as soon as hardware is available.
- Quick downscaling to save costs during low demand.

### Sizing a serverless SQL warehouse   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s3]

Cluster size (for example, X-Small, Medium, Large) determines the compute resources available for a single cluster. The autoscaler adds or removes clusters of that size as needed.

Use the following guidelines to help choose the right size:

- Start with a single larger warehouse and let serverless features manage concurrency and performance. It is usually more efficient to size down if necessary than to start small and scale up.
- If queries are spilling to disk, increase the cluster size. Check for spills in the query profile.
- For workloads with many concurrent queries, configure a sufficient maximum number of clusters to handle peak loads. Monitor the **Peak Queued Queries** metric on the warehouse monitoring page.

> [!note]
> For serverless SQL warehouses, the cluster sizes may, in some cases, use different instance types than the ones listed in the documentation for pro and classic SQL warehouses for equivalent cluster size. In general, the price/performance ratio of the cluster sizes for serverless SQL warehouses is similar to those for pro and classic SQL warehouses.

## Statement timeout   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s4]

You can set a statement timeout on a single SQL warehouse so that long-running queries on that warehouse are timed out after a duration you specify. Use a warehouse-level timeout when different warehouses run workloads with different expected run times.

Set the timeout with the `statement_timeout` field in the [Create](https://docs.databricks.com/api/workspace/warehouses/create) or [Update](https://docs.databricks.com/api/workspace/warehouses/edit) warehouse APIs. The value is in seconds between 0 and 172800 (2 days). To remove a warehouse-level timeout, set the field to `0`. When you change `statement_timeout` with the Update warehouse API, the warehouse restarts automatically so the new value takes effect. To check the timeout currently in effect, run `SET STATEMENT_TIMEOUT;` on the warehouse.

When the timeout is set at multiple scopes, session takes precedence over warehouse, which takes precedence over workspace. For details, see [Precedence](https://docs.databricks.com/aws/en/sql/language-manual/parameters/statement_timeout#precedence).

## Monitoring warehouse performance   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s5]

You can monitor and right-size any SQL warehouse using these tools. The maximum number of queries in a queue for all warehouse types is 1,000.

- **Monitoring page:** On the SQL warehouse monitoring tab, check **Peak Queued Queries**. A consistent value above 0 indicates that you may need a larger cluster size or more clusters.
- **Query history:** Review historical query performance to identify bottlenecks.
- **Query profile:** Inspect execution plans for metrics such as **Bytes spilled to disk**, which indicates that the warehouse size may be too small.

## Classic and pro SQL warehouses   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s6]

Classic and pro warehouses use a manual scaling model where you configure the number of clusters.

### Sizing and cluster provisioning   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s7]

> [!preview]
> The 5X-Large cluster size is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types) for pro and serverless SQL warehouses in all regions. Workspace admins can control access to this feature from the **Previews** page. See [Manage Databricks previews](https://docs.databricks.com/aws/en/admin/workspace-settings/manage-previews).

When creating a classic or pro warehouse, choose a cluster size and set the minimum and maximum number of clusters. For these SKUs, Databricks recommends one cluster for every 10 concurrent queries.

The following table shows cluster sizes with their corresponding driver and worker counts. All workers use `i3.2xlarge` instances.

| Cluster size | Driver instance type | Worker count |
| --- | --- | --- |
| 2X-Small | i3.2xlarge | 1 |
| X-Small | i3.2xlarge | 2 |
| Small | i3.4xlarge | 4 |
| Medium | i3.8xlarge | 8 |
| Large | i3.8xlarge | 16 |
| X-Large | i3.16xlarge | 32 |
| 2X-Large | i3.16xlarge | 64 |
| 3X-Large | i3.16xlarge | 128 |
| 4X-Large | i3.16xlarge | 256 |
| 5X-Large | i3.16xlarge | 512 |

## Availability zones (AZ) for pro and classic SQL warehouses   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s8]

For SQL warehouses, AWS availability zones are set to **auto** (Auto-AZ), where the AZ is automatically selected based on available IPs in the workspace subnets. Auto-AZ retries in other availability zones if AWS returns insufficient capacity errors. For more information about availability zones, see the [AWS documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html).

> [!note]
> The information in this table can vary based on product or region availability and workspace type.

### Queuing and autoscaling logic   ^[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior#s9]

For classic and pro warehouses, autoscaling adds clusters based on the estimated time to process all running and queued queries:

- 2-6 minutes of query load: Add 1 cluster.
- 6-12 minutes: Add 2 clusters.
- 12-22 minutes: Add 3 clusters.
- Over 22 minutes: Add 3 clusters plus 1 more for every additional 15 minutes of load.

Additional rules:

- If a query waits in the queue for 5 minutes, the warehouse scales up.
- If load remains low for 15 consecutive minutes, the warehouse scales down to the minimum needed to handle the peak load from that period.

## Liên kết
- [[#Serverless SQL warehouse management]] **DETAILS** → [[#Intelligent Workload Management and autoscaling]] — mục con *Intelligent Workload Management and autoscaling*
- [[#Serverless SQL warehouse management]] **DETAILS** → [[#Sizing a serverless SQL warehouse]] — mục con *Sizing a serverless SQL warehouse*
- [[#Classic and pro SQL warehouses]] **DETAILS** → [[#Sizing and cluster provisioning]] — mục con *Sizing and cluster provisioning*
- [[#Availability zones (AZ) for pro and classic SQL warehouses]] **DETAILS** → [[#Queuing and autoscaling logic]] — mục con *Queuing and autoscaling logic*

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-sql-warehouse-sizing-scaling-and-queuing-behavior]] (silver) — https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-behavior
