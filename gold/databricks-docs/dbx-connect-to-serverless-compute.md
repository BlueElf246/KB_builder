---
topic: databricks-docs
sources: [dbxdoc-connect-to-serverless-compute#s0-s18]
updated: 2026-11-30
---

# Connect to serverless compute

Trang tài liệu chính thức Databricks (AWS): Run notebooks, jobs, and Lakeflow pipelines on Databricks-managed serverless compute. Check requirements and choose a performance mode for scheduled workloads. Bài giữ nguyên nội dung gốc (tiếng Anh) của 19 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-connect-to-serverless-compute#s0]

Connect notebooks, jobs, and Lakeflow pipelines to serverless compute in Databricks. Check the requirements, choose a performance mode for scheduled workloads, and measure usage costs.

## What is serverless compute?   ^[dbxdoc-connect-to-serverless-compute#s1]

Serverless compute is a Databricks-managed service that allows users to quickly connect to on-demand computing resources for notebooks, workflows, and Lakeflow pipelines.

When you choose to use serverless compute, you can run workloads without provisioning any compute resources in your cloud account. Instead, Databricks automatically allocates and manages the necessary compute resources. This speeds up start-up and scaling times, minimizes idle time, and reduces the need to manage compute resources.

Serverless workloads are protected by multiple layers of security and are designed to be enterprise-ready. For more information, see [Databricks serverless security](https://www.databricks.com/trust/security-features/serverless-security).

> [!note]
> Serverless compute is available by default in most workspaces and does not require enablement. Workspaces that have Unity Catalog enabled automatically have access to serverless compute.
> 
> Other Databricks features, such as serverless SQL warehouses, model serving, and AI features, use serverless infrastructure independently and have their own configuration paths. This page covers serverless compute for notebooks, workflows, and Lakeflow pipelines only.

## Use serverless compute for your workloads   ^[dbxdoc-connect-to-serverless-compute#s2]

Use the following pages to learn how to configure workloads to use serverless compute:

- [Serverless notebooks](https://docs.databricks.com/aws/en/compute/serverless/notebooks)
- [Shared Serverless for Git folders and bundles](https://docs.databricks.com/aws/en/compute/serverless/notebooks/shared-serverless) (Beta)
- [Serverless jobs](https://docs.databricks.com/aws/en/jobs/run-serverless-jobs)
- [Serverless Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/serverless)
- [Performance modes for serverless jobs and pipelines](https://docs.databricks.com/aws/en/compute/serverless/performance-modes)
- [Streaming on serverless compute](https://docs.databricks.com/aws/en/compute/serverless/streaming)
- [AI Runtime](https://docs.databricks.com/aws/en/machine-learning/ai-runtime/)
- [Guides for AI Runtime](https://docs.databricks.com/aws/en/machine-learning/ai-runtime/guides/)

## Other features that use serverless infrastructure   ^[dbxdoc-connect-to-serverless-compute#s3]

Many Databricks features run on serverless infrastructure but are configured and managed separately from serverless compute for notebooks, jobs, and Lakeflow pipelines. For example:

- [Serverless SQL warehouses](https://docs.databricks.com/aws/en/compute/sql-warehouse/#what-is-serverless-sql)
- [Databricks Model Training - forecasting](https://docs.databricks.com/aws/en/machine-learning/train-model/serverless-forecasting)
- [Data quality monitoring](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/)
- [Predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization)

## Serverless compute requirements   ^[dbxdoc-connect-to-serverless-compute#s4]

Serverless compute is available by default in most workspaces. No manual enablement steps are required.

Legacy workspaces that are not enabled for Unity Catalog do not have access to serverless compute. To access serverless compute, you must upgrade to Unity Catalog. See [Upgrade a Databricks workspace to Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/upgrade/).

## Serverless compute limitations   ^[dbxdoc-connect-to-serverless-compute#s5]

For a list of limitations, see [Serverless compute limitations](https://docs.databricks.com/aws/en/compute/serverless/limitations).

## Frequently asked questions (FAQ)   ^[dbxdoc-connect-to-serverless-compute#s6]

- [How are releases rolled out?](#how-are-releases-rolled-out)
- [How do I determine which serverless version I am running?](#how-do-i-determine-which-serverless-version-i-am-running)
- [How do I estimate costs for serverless?](#how-do-i-estimate-costs-for-serverless)
- [How do I analyze DBU usage for a specific workload?](#how-do-i-analyze-dbu-usage-for-a-specific-workload)
- [Is there a delay between when you run a job or query and the appearance of charges on the billable usage system table?](#is-there-a-delay-between-when-you-run-a-job-or-query-and-the-appearance-of-charges-on-the-billable-usage-system-table)
- [Why do I see billing records for serverless jobs even though I haven't run serverless workloads?](#why-do-i-see-billing-records-for-serverless-jobs-even-though-i-havent-run-serverless-workloads)
- [Does serverless compute support private repos?](#does-serverless-compute-support-private-repos)
- [How do I install libraries for my job tasks?](#how-do-i-install-libraries-for-my-job-tasks)
- [Can I connect to custom data sources?](#can-i-connect-to-custom-data-sources)
- [How does the serverless compute plane networking work?](#how-does-the-serverless-compute-plane-networking-work)
- [Can I configure serverless compute for jobs with Declarative Automation Bundles?](#can-i-configure-serverless-compute-for-jobs-with-declarative-automation-bundles)
- [How do I run my serverless workload from my local development machine or from my data application?](#how-do-i-run-my-serverless-workload-from-my-local-development-machine-or-from-my-data-application)

### How are releases rolled out?   ^[dbxdoc-connect-to-serverless-compute#s7]

Serverless compute is a *versionless* product, which means that Databricks automatically upgrades the serverless compute runtime to support enhancements and upgrades to the platform. All users get the same updates, rolled out over a short period of time.

### How do I determine which serverless version I am running?   ^[dbxdoc-connect-to-serverless-compute#s8]

Serverless workloads always run on the latest runtime version. See [Release notes](https://docs.databricks.com/aws/en/release-notes/serverless/#release-notes) for the most recent version.

### How do I estimate costs for serverless?   ^[dbxdoc-connect-to-serverless-compute#s9]

Databricks recommends running and benchmarking a representative or specific workload and then analyzing the billing system table. See [Billable usage system table reference](https://docs.databricks.com/aws/en/admin/system-tables/billing).

To compare the cost of standard and performance-optimized modes for a job or pipeline, see [Measure the cost of each mode](https://docs.databricks.com/aws/en/compute/serverless/performance-modes#cost).

### How do I analyze DBU usage for a specific workload?   ^[dbxdoc-connect-to-serverless-compute#s10]

To see the cost for a specific workload, query the `system.billing.usage` system table. See [Monitor the cost of serverless compute](https://docs.databricks.com/aws/en/admin/system-tables/serverless-billing) for sample queries and to download our cost observability dashboard.

### Is there a delay between when you run a job or query and the appearance of charges on the billable usage system table?   ^[dbxdoc-connect-to-serverless-compute#s11]

Yes, there could be up to a 24-hour delay between when you run a workload and its usage being reflected in the billable usage system table.

### Why do I see billing records for serverless jobs even though I haven't run serverless workloads?   ^[dbxdoc-connect-to-serverless-compute#s12]

[Data quality monitoring](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/) and [predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization) run on serverless infrastructure and are billed under the serverless jobs SKU. These features are managed separately from serverless compute for notebooks, workflows, and Lakeflow pipelines.

### Does serverless compute support private repos?   ^[dbxdoc-connect-to-serverless-compute#s13]

Repositories can be private or require authentication. For security reasons, a pre-signed URL is required when accessing authenticated repositories.

### How do I install libraries for my job tasks?   ^[dbxdoc-connect-to-serverless-compute#s14]

Databricks recommends using environments to install and manage libraries for your jobs. See [Configure environment for job tasks](https://docs.databricks.com/aws/en/compute/serverless/dependencies#libraries).

### Can I connect to custom data sources?   ^[dbxdoc-connect-to-serverless-compute#s15]

No, only sources that use Lakehouse Federation are supported. See [Supported data sources](https://docs.databricks.com/aws/en/query-federation/database-federation#connection-types).

### How does the serverless compute plane networking work?   ^[dbxdoc-connect-to-serverless-compute#s16]

Serverless compute resources run in the serverless compute plane, which is managed by Databricks. For more details on the network and architecture, see [Serverless compute plane networking](https://docs.databricks.com/aws/en/security/network/serverless-network-security/).

### Can I configure serverless compute for jobs with Declarative Automation Bundles?   ^[dbxdoc-connect-to-serverless-compute#s17]

Yes, Declarative Automation Bundles can be used to configure jobs that use serverless compute. See [Job that uses serverless compute](https://docs.databricks.com/aws/en/dev-tools/bundles/examples#job-serverless).

### How do I run my serverless workload from my local development machine or from my data application?   ^[dbxdoc-connect-to-serverless-compute#s18]

Databricks Connect allows you to connect to Databricks from your local machine and run workloads on serverless. See [Databricks Connect](https://docs.databricks.com/aws/en/dev-tools/databricks-connect/).

## Liên kết
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#How are releases rolled out?]] — mục con *How are releases rolled out?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#How do I determine which serverless version I am running?]] — mục con *How do I determine which serverless version I am running?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#How do I estimate costs for serverless?]] — mục con *How do I estimate costs for serverless?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#How do I analyze DBU usage for a specific workload?]] — mục con *How do I analyze DBU usage for a specific workload?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Is there a delay between when you run a job or query and the appearance of charges on the billable usage system table?]] — mục con *Is there a delay between when you run a job or query and the appearance of charges on the billable usage system table?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Why do I see billing records for serverless jobs even though I haven't run serverless workloads?]] — mục con *Why do I see billing records for serverless jobs even though I haven't run serverless workloads?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Does serverless compute support private repos?]] — mục con *Does serverless compute support private repos?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#How do I install libraries for my job tasks?]] — mục con *How do I install libraries for my job tasks?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Can I connect to custom data sources?]] — mục con *Can I connect to custom data sources?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#How does the serverless compute plane networking work?]] — mục con *How does the serverless compute plane networking work?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#Can I configure serverless compute for jobs with Declarative Automation Bundles?]] — mục con *Can I configure serverless compute for jobs with Declarative Automation Bundles?*
- [[#Frequently asked questions (FAQ)]] **DETAILS** → [[#How do I run my serverless workload from my local development machine or from my data application?]] — mục con *How do I run my serverless workload from my local development machine or from my data application?*

## Liên quan
- [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines]] — trang gốc có link tới trang *Choose a performance mode for serverless jobs and pipelines*
- [[dbx-predictive-optimization-for-unity-catalog-managed-tables]] — trang gốc có link tới trang *Predictive optimization for Unity Catalog managed tables*
- [[dbx-serverless-compute-limitations]] — trang gốc có link tới trang *Serverless compute limitations*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-connect-to-serverless-compute]] (silver) — https://docs.databricks.com/aws/en/compute/serverless
