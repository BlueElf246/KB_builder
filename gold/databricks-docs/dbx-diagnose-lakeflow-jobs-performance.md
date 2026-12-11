---
topic: databricks-docs
sources: [dbxdoc-diagnose-lakeflow-jobs-performance#s0-s9]
updated: 2026-11-30
---

# Diagnose Lakeflow Jobs performance

Trang tài liệu chính thức Databricks (AWS): Diagnose and reduce Lakeflow Jobs run time using the run breakdown, streaming task metrics, and serverless query performance metrics. Bài giữ nguyên nội dung gốc (tiếng Anh) của 10 mục, gồm 0 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Run history Lakeflow Jobs, so với baseline" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s0]

When a job or task takes longer than expected, use the Jobs UI to understand where time is spent and what you can do to reduce it. The Jobs UI shows the run breakdown, streaming task metrics, and query performance metrics for serverless jobs. To find and open job runs, see [Monitor Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/monitor).

## View the run breakdown by phase   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s1]

The run breakdown shows where a job or task run spends time. When you view job run details, hover over the run's **Duration** to see the total duration broken down into the following phases:

- **Queued**
- **Waiting for resources**
- **Library installation**
- **Running**

![[bronze/attachments/937e459714509378e5183f1ed2d1cd5e_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-run-breakdown-072175aadac6362ee6c7fea4142957d7.png)

The run breakdown is available for both job runs and task runs. For a job with multiple tasks, the job-level breakdown counts **Waiting for resources** only until the first task starts running. For the full breakdown of each task, view the run breakdown in the task run output.

Use the breakdown to identify which phase takes the most time, then use the following sections to understand the possible causes and what you can do to reduce that time.

> [!note]
> *Pipeline* tasks have different phases than most tasks. They are: created, waiting for resources, initializing, setting up tables, and running. For guidance on reducing high initialization and table setup times, see [Fix high initialization times in pipelines](https://docs.databricks.com/aws/en/ldp/fix-high-init).

### Queued phase   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s2]

Your job or task is waiting to start because of concurrency limits.

**Possible causes:**

- The job reached its maximum concurrent runs limit because a previous run of the same job is still in progress.
- Other jobs running at the same time reached the workspace-level concurrent run limit.

**What you can do:**

- Increase the [maximum concurrent runs setting](https://docs.databricks.com/aws/en/jobs/configure-job#max-concurrent-runs) for the job.
- Review your job schedules to reduce overlap. If jobs consistently compete for resources, consider staggering their start times. For more information, see the [Databricks resource limits](https://docs.databricks.com/aws/en/resources/limits).

### Waiting for resources phase   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s3]

Your job or task is waiting for compute to become available before it can start running. What you can do to reduce the amount of wait time depends on your compute type.

| Compute type | Possible causes | What you can do |
| --- | --- | --- |
| Serverless | The [serverless job](https://docs.databricks.com/aws/en/jobs/run-serverless-jobs) uses standard performance mode, which has a typical startup latency of 4 to 6 minutes, depending on compute availability and whether you use Spark. | Switch to [performance-optimized mode](https://docs.databricks.com/aws/en/compute/serverless/performance-modes) to reduce startup time. |
| Classic | - Slow VM launch time. - Quota exceeded or insufficient capacity delaying cluster launch. | - To optimize startup times without managing cluster or compute configuration, consider [migrating your job to serverless](https://docs.databricks.com/aws/en/compute/serverless/migration). - If you experience slow VM launch times, configure [instance pools](https://docs.databricks.com/aws/en/compute/pools) with idle instance auto-termination to span the gap between your scheduled jobs. See also [pool best practices](https://docs.databricks.com/aws/en/compute/pool-best-practices). - Group successive jobs as tasks within a single [multi-task job](https://docs.databricks.com/aws/en/jobs/compute). Tasks within a job share the same cluster for the duration of the run, which avoids repeated cluster startup. This can provide significant speedups compared to successive job runs or third-party orchestrators, which cannot reuse clusters between job tasks. - To handle quota and capacity issues, enable [flexible node types](https://docs.databricks.com/aws/en/compute/flexible-node-types) so that Databricks automatically falls back to compatible instance types when your preferred type is unavailable. If you consistently hit quota limits, you can also request a quota increase from your cloud provider. |

### Library installation phase   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s4]

Your job is spending time installing libraries before it begins running.

| Compute type | Possible causes | What you can do |
| --- | --- | --- |
| Serverless | - Databricks has not yet cached the environment and must create it. - The job installs many packages. - A custom PyPI repository might be slow to respond, especially when many tasks install packages in parallel. | - Reduce the number of packages needed. - Consider using a workspace base environment. |
| Classic | Library installation time is high because of the size and complexity of the environment defined on the cluster, especially when you use init scripts to install libraries at cluster startup. | Verify that the job uses only the packages needed for the run. |

### Running phase   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s5]

A run can take longer than expected for many reasons. The following list is not exhaustive, but it covers some common causes and possible actions.

**Possible causes:**

- Data volume increased, so a longer runtime might be expected.
- Job or compute configuration changed.
- Code changes introduced slower queries or inefficient operations.

**What you can do:**

- Review recent changes using [Databricks system tables](https://docs.databricks.com/aws/en/admin/system-tables/), such as the [jobs system tables](https://docs.databricks.com/aws/en/admin/system-tables/jobs) and [compute system tables](https://docs.databricks.com/aws/en/admin/system-tables/compute).
- For serverless jobs, use query history to find which queries took the longest, and open their [query profile](https://docs.databricks.com/aws/en/sql/user/queries/query-profile) to identify optimization opportunities. To find the relevant queries, open the job's [Timeline view](https://docs.databricks.com/aws/en/jobs/monitor#timeline-view) by clicking **Timeline** or **Switch to timeline**, which integrates with query profiles, or use the **Query history** link in the **Compute** section of each task.
- For jobs running on classic compute, use the [Spark UI](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/) to diagnose slow stages and tasks. Start with the event timeline to spot long-running jobs, idle gaps, or failures, then drill into individual stages and tasks for details.

For serverless jobs, you can get additional [streaming task metrics](#streaming-observability) (Public Preview) and [query performance metrics](#query-performance-metrics).

## View metrics for streaming tasks   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s6]

> [!preview]
> Streaming observability for Lakeflow Jobs is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types).

The Lakeflow Jobs UI provides streaming observability metrics for streaming workloads on the **Job run details** page. These metrics include backlog seconds, backlog bytes, backlog records, and backlog files for sources supported by Spark Structured Streaming, including Apache Kafka, Amazon Kinesis, Auto Loader, Google Pub/Sub, and Delta tables. When you view the run details for a task, the metrics appear as charts in the right-hand pane. Each chart shows maximum values aggregated by minute, for up to the previous 48 hours.

Each streaming source supports only specific metrics. The UI displays only the metrics that a streaming source supports. The following table shows the metrics available for supported streaming sources:

| source | backlog bytes | backlog records | backlog seconds | backlog files |
| --- | --- | --- | --- | --- |
| Kafka | ✓ | ✓ |  |  |
| Kinesis | ✓ |  | ✓ |  |
| Delta | ✓ |  |  | ✓ |
| Auto Loader | ✓ |  |  | ✓ |
| Google Pub/Sub | ✓ | ✓ |  |  |

You can also specify thresholds for each streaming metric when you configure the [job](https://docs.databricks.com/aws/en/jobs/configure-job#timeout-setting-job) or [task](https://docs.databricks.com/aws/en/jobs/configure-task#timeout-setting-task), and configure notifications if a stream exceeds a threshold during a task run. See [Configure notifications for slow jobs](https://docs.databricks.com/aws/en/jobs/notifications#configure-duration-warning).

To view streaming metrics for a task run that streams data from one of the supported Structured Streaming sources:

1. On the **Job run details** page, click the task for which you want to view metrics.
2. Click the **Metrics** tab in the **Task run** pane.
3. To open the graph for a metric, click **Right Caret** next to the metric name.
4. To view the metrics for a specific stream, enter the stream ID in the **Filter by stream\_id** text box. You can find the stream ID in the [output](https://docs.databricks.com/aws/en/jobs/monitor#job-run-details) for the job run.
5. To change the time period for the metric graphs, use the time drop-down menu.
6. To move through the streams if the run contains more than ten streams, click **Next** or **Previous**.

### Streaming observability limitations   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s7]

- Databricks updates metrics every minute unless a run has more than four streams. If a run has more than four streams, Databricks updates the metrics every five minutes.
- Databricks collects metrics only for the first fifty streams in each run.
- Databricks collects metrics at one-second intervals. The metrics might not be visible if your `triggerInterval` setting is less than one second.
- Most data sources collect streaming metrics by default. However, for others, you must enable this feature. If your data source isn't collecting streaming metrics, set the `spark.sql.streaming.metricsEnabled` flag to `True`.

## View query performance metrics for serverless jobs   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s8]

When you run a serverless job, Databricks surfaces selected [Query Profile](https://docs.databricks.com/aws/en/sql/user/queries/query-profile) metrics and [performance insights](https://docs.databricks.com/aws/en/sql/user/queries/performance-insights) directly in the job run UI, so you can identify performance issues without opening a separate query profile for each query. Use these metrics to investigate why a run is slow, or to compare performance between two runs.

Databricks displays the following query metrics and performance insights for a serverless job run:

- **Rows read** and **rows written** per task run and aggregated across tasks for the job run.
- **Total number of queries** per task run and aggregated across tasks for the job run.
- A **performance insights indicator** (lightbulb) on a task when one or more queries in that task have performance insights.
- **Performance insights** in the job run sidebar that aggregate insights across tasks, suggest next steps, and link to affected queries.

These metrics and insights appear in different places depending on how you're viewing the run:

| Where it appears | What you see |
| --- | --- |
| Job run sidebar | Rows read and written, total query count, and performance insights across task runs. |
| Task run sidebar | Rows read and written, total query count, and an insights indicator for the task run. |
| Graph view | A lightbulb badge on a task node when any of the task's queries have performance insights. |
| Timeline view | A lightbulb next to the task name with a count of queries with insights, plus a lightbulb on each query that has insights. |
| List view | A lightbulb in the **Insights** column when any of the task's queries have performance insights. If you don't see this column, add it from the column picker. |

**Click and hover behavior:**

- In the **Timeline view**, hover over a task to see its aggregated metrics and any performance insights for the task's queries.
- In the **Graph view** or **List view**, click the lightbulb on a task to open the **Timeline view** with that task's queries expanded.
- In the **Timeline view**, click the **query text** of a query that has a lightbulb to open a pane with an overview of the performance insights for that query.

To investigate why a serverless job runs slower than expected:

1. Open the job run.
2. Switch to the **Timeline view**.
3. Identify tasks taking longer than expected based on the duration distribution.
4. Hover over a long-running task to see:
	- **Rows read** and **rows written**: check whether the task processed more data than usual.
	- **Total number of queries**: spot changes in workload shape.
	- The **performance insights indicator**: spot regressions or inefficient code changes.
5. If higher data volume explains the increased duration, the slowdown might be expected. Otherwise, expand the task in the timeline to see its individual queries. Queries with detected insights show a lightbulb next to them.
6. Click the **query text** of a query with a lightbulb to open a pane with the performance insights for that query.
7. Apply the recommended changes and re-run the job to confirm the issue is resolved.

The following timeline view shows an expanded task with a query that has a performance insight.

![[bronze/attachments/ecb52ef6d06bf9052383754918ac0ee8_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-timeline-query-insights-a1d5e4c17e5cba6f6638fcfb7482e353.png)

If **Optimize** appears in the task run's **Query metrics** section, select it to open Genie Code with the job's insights. Review any proposed changes before accepting them. See [Optimize with Genie Code](https://docs.databricks.com/aws/en/sql/user/queries/performance-insights#optimize-genie).

For the full list of insights and what they mean, see [Query performance insights](https://docs.databricks.com/aws/en/sql/user/queries/performance-insights). For deeper query execution details, see [Query profile](https://docs.databricks.com/aws/en/sql/user/queries/query-profile).

> [!tip]
> These same metrics make it simple to spot differences between a slow run and a previous fast run. Open both runs side by side and compare:
> 
> - **Rows read** and **rows written** to identify changes in data volume.
> - **Total number of queries** to identify changes in workload shape.
> - **Performance insights** to identify inefficiencies introduced since the previous run.

### Query performance metrics limitations   ^[dbxdoc-diagnose-lakeflow-jobs-performance#s9]

- These metrics and insights apply to **serverless** Lakeflow Jobs only. Job runs on classic compute don't show this information.
- Task run query metrics include the first 100 queries in each task run. If a task run has more queries, its metrics reflect only the first 100.
- Job run query metrics combine metrics from up to 50 task runs, using the first 100 queries in each task run.

## Liên kết
- [[#View the run breakdown by phase]] **DETAILS** → [[#Queued phase]] — mục con *Queued phase*
- [[#View the run breakdown by phase]] **DETAILS** → [[#Waiting for resources phase]] — mục con *Waiting for resources phase*
- [[#View the run breakdown by phase]] **DETAILS** → [[#Library installation phase]] — mục con *Library installation phase*
- [[#View the run breakdown by phase]] **DETAILS** → [[#Running phase]] — mục con *Running phase*
- [[#View metrics for streaming tasks]] **DETAILS** → [[#Streaming observability limitations]] — mục con *Streaming observability limitations*
- [[#View query performance metrics for serverless jobs]] **DETAILS** → [[#Query performance metrics limitations]] — mục con *Query performance metrics limitations*

## Liên quan
- [[dbx-monitor-lakeflow-jobs]] — trang gốc có link tới trang *Monitor Lakeflow Jobs*
- [[dbx-configure-and-edit-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit Lakeflow Jobs*
- [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines]] — trang gốc có link tới trang *Choose a performance mode for serverless jobs and pipelines*
- [[dbx-configure-compute-for-jobs]] — trang gốc có link tới trang *Configure compute for jobs*
- [[dbx-diagnose-cost-and-performance-issues-using-the-spark-ui]] — trang gốc có link tới trang *Diagnose cost and performance issues using the Spark UI*
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit tasks in Lakeflow Jobs*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-diagnose-lakeflow-jobs-performance]] (silver) — https://docs.databricks.com/aws/en/jobs/diagnose-job-performance
