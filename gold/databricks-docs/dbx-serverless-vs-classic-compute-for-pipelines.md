---
topic: databricks-docs
sources: [dbxdoc-serverless-vs-classic-compute-for-pipelines#s0-s5]
updated: 2026-11-30
---

# Serverless vs. classic compute for pipelines

Trang tài liệu chính thức Databricks (AWS): Compare serverless and classic compute for Lakeflow pipelines: incremental refresh, autoscaling, setup, permissions, and when to choose each. Bài giữ nguyên nội dung gốc (tiếng Anh) của 6 mục, gồm 0 khối code. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-serverless-vs-classic-compute-for-pipelines#s0]

Every Lakeflow pipeline runs its updates on either serverless or classic compute. The compute type is a per-pipeline setting that you choose in the pipeline's settings. It is not automatic: a pipeline runs on serverless compute only when you enable the **Serverless** setting, and runs on classic compute otherwise. Compare the two options to choose the right one for each pipeline.

Databricks recommends serverless compute for almost all pipelines. With serverless, Databricks manages the infrastructure for you. There are no clusters to size, configure, secure, or grant permissions for, and you get capabilities that classic compute cannot offer, such as incremental refresh and vertical autoscaling. With classic compute, that infrastructure is your responsibility to configure and maintain. Serverless supports nearly everything classic compute does. The exceptions are the legacy Hive metastore and some network configurations. For most pipelines, choosing classic compute means taking on manual work that serverless would otherwise handle.

> [!important]
> Incremental refresh for materialized views is available only on serverless pipelines. Materialized views that run on classic compute are always fully recomputed. If incremental refresh is a requirement for your workload, use serverless compute. See [Incremental refresh for materialized views](https://docs.databricks.com/aws/en/ldp/incremental-refresh).

## Compare compute options   ^[dbxdoc-serverless-vs-classic-compute-for-pipelines#s1]

The following table compares serverless and classic compute across the capabilities that most often drive the choice:

| Capability | Serverless | Classic |
| --- | --- | --- |
| Infrastructure management | Databricks manages all infrastructure. There is no cluster configuration. | You must configure clusters, including autoscaling, instance types, and cluster policies. |
| Incremental refresh for materialized views | Supported. Materialized views are refreshed incrementally whenever it is cost efficient, to lower compute costs. See [Incremental refresh for materialized views](https://docs.databricks.com/aws/en/ldp/incremental-refresh). | Not supported. Materialized views are always fully recomputed. |
| Autoscaling | Enhanced autoscaling that scales horizontally (more executors) and vertically (larger executors). See [Optimize Lakeflow pipeline cluster utilization with autoscaling](https://docs.databricks.com/aws/en/ldp/auto-scaling). | Enhanced autoscaling that scales horizontally. You select the instance types. |
| Stream pipelining | Enabled by default. Microbatches run concurrently to improve throughput and latency. See [Configure a serverless pipeline](https://docs.databricks.com/aws/en/ldp/serverless). | Not available. |
| Compute creation permission | Not required. All workspace users can run serverless pipelines by default. | Required. Users need unrestricted cluster creation permission or access to a compute policy. |
| Compute policies and instance types | Managed by Databricks. You do not set instance types or a compute policy. | You manually apply a compute policy and select worker and driver instance types. |
| Unity Catalog | Always uses Unity Catalog. | Can use Unity Catalog or the legacy Hive metastore. |
| Cost attribution | Apply custom tags with a serverless usage policy. | Apply custom tags to the pipeline. You must manually join tag data to billing data. |
| Update and maintenance clusters | Managed by Databricks. | You configure the update and maintenance clusters separately. |
| Single-node compute | Not needed. Databricks sizes compute for the workload automatically. | You configure single-node compute for small or non-distributed workloads. |

## When to use serverless compute   ^[dbxdoc-serverless-vs-classic-compute-for-pipelines#s2]

Use serverless compute for any pipeline that does not hit one of the classic-only limitations below. In particular, serverless is the right choice when:

- You want Databricks to manage infrastructure for you, including vertical autoscaling and instance selection, instead of configuring and maintaining clusters yourself.
- You want incremental refresh for materialized views to reduce refresh costs.
- You want workspace users to run pipelines without cluster creation permissions.

Serverless pipelines require a workspace with Unity Catalog enabled and a serverless-enabled region. For requirements and setup, see [Configure a serverless pipeline](https://docs.databricks.com/aws/en/ldp/serverless).

## When to use classic compute   ^[dbxdoc-serverless-vs-classic-compute-for-pipelines#s3]

Serverless supports nearly every pipeline workload, so use classic compute only when serverless cannot run your pipeline at all:

- Your tables use the legacy Hive metastore instead of Unity Catalog. To migrate Hive metastore tables to Unity Catalog and enable serverless, see [Upgrade Hive tables and views to Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/migrate).
- Your pipeline requires private networking that serverless does not support.
- Your pipeline runs in a region where serverless is not available.

With classic compute, compute policies, instance types, single-node compute, and separate update and maintenance clusters are yours to configure and maintain, work that serverless does for you.

For setup and configuration options, see [Configure classic compute for pipelines](https://docs.databricks.com/aws/en/ldp/configure-compute).

## Set the compute type   ^[dbxdoc-serverless-vs-classic-compute-for-pipelines#s4]

You choose the compute type in the pipeline's **Compute** settings by enabling or disabling the **Serverless** setting. New pipelines use serverless by default. You can also convert an existing pipeline configured with Unity Catalog to serverless.

- To configure and convert serverless pipelines, see [Configure a serverless pipeline](https://docs.databricks.com/aws/en/ldp/serverless).
- To configure classic compute, see [Configure classic compute for pipelines](https://docs.databricks.com/aws/en/ldp/configure-compute).

## Additional resources   ^[dbxdoc-serverless-vs-classic-compute-for-pipelines#s5]

- [What are pipelines?](https://docs.databricks.com/aws/en/ldp/concepts/pipelines)
- [How do pipelines refresh?](https://docs.databricks.com/aws/en/ldp/concepts/refresh)
- [Best practices for Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/best-practices/)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-what-are-pipelines]] — trang gốc có link tới trang *What are pipelines?*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-serverless-vs-classic-compute-for-pipelines]] (silver) — https://docs.databricks.com/aws/en/ldp/concepts/serverless-vs-classic-compute
