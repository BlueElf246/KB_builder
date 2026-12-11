---
topic: databricks-docs
sources: [dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s0-s9]
updated: 2026-11-30
---

# Configure and edit tasks in Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS): Create, configure, and edit tasks in a Lakeflow Job in the workspace UI, including task types, retries, and run-duration thresholds. Bài giữ nguyên nội dung gốc (tiếng Anh) của 10 mục, gồm 0 khối code. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s0]

Create, configure, and edit tasks in a Lakeflow Job using the **Jobs & Pipelines** workspace UI.

Databricks manages tasks as components of Lakeflow Jobs. A job has one or more tasks. You create a new job in the workspace UI by configuring the first task. To configure a new job, see [Configure and edit Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-job).

Each task has an associated compute resource that runs the task logic. If you are using serverless, Databricks configures your compute resources. If you are not using serverless, see [Configure compute for jobs](https://docs.databricks.com/aws/en/jobs/compute).

Databricks has other entry points and tools for task configuration, including the following:

- [Jobs REST API reference](https://docs.databricks.com/api/workspace/jobs)
- [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/)
- [Create and manage scheduled notebook jobs](https://docs.databricks.com/aws/en/notebooks/schedule-notebook-jobs)

## Create or configure a task   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s1]

To edit an existing task or add a new task with the workspace UI, select an existing job using the following steps:

1. In your Databricks workspace's sidebar, click **Jobs & Pipelines**.
2. Optionally, select the **Jobs** and **Owned by me** filters.
3. Click your job's **Name** link.
4. Click the **Tasks** tab. The task graph appears.
5. To edit a task, click the task name. The task configuration appears below the task graph.
6. To add a task:
	- If the job has no tasks yet, the task graph shows buttons for recent task types. Click the button for your task type, or click **Plus icon.** **Add another task type** to choose a different type.
	- If the job already has one or more tasks, click **Plus icon.** **Add task** in the task graph.

## Types of tasks   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s2]

Configuration options and instructions vary by task. The following task types are available:

- **Notebook icon.** [Notebook](https://docs.databricks.com/aws/en/jobs/tasks/notebook)
- **Lakeflow designer icon.** [Visual data prep](https://docs.databricks.com/aws/en/jobs/tasks/notebook#visual-data-prep)
- **Gear icon.** [Lakeflow Integrations](https://docs.databricks.com/aws/en/jobs/tasks/lakeflow-integrations) (Beta)
- **Lock share icon.** [Clean Room notebook](https://docs.databricks.com/aws/en/jobs/tasks/clean-room-notebook)
- **Python icon.** [Python script](https://docs.databricks.com/aws/en/jobs/tasks/python-script)
- **Python icon.** [Python wheel](https://docs.databricks.com/aws/en/jobs/tasks/python-wheel)
- **SQL icon.** [SQL](https://docs.databricks.com/aws/en/jobs/tasks/sql)
- **Pipeline icon.** [Pipeline](https://docs.databricks.com/aws/en/jobs/tasks/pipeline)
- **Sync icon.** [Database Table Sync pipeline](https://docs.databricks.com/aws/en/jobs/tasks/pipeline#database-table-sync)
- **Ingestion icon.** [Ingestion pipeline](https://docs.databricks.com/aws/en/jobs/tasks/pipeline#ingestion-pipeline)
- **Notification icon.** [SQL Alert](https://docs.databricks.com/aws/en/jobs/tasks/alert) (Public Preview)
- **Dashboard icon.** [Dashboard](https://docs.databricks.com/aws/en/jobs/tasks/dashboard)
- **Power bi icon.** [Power BI](https://docs.databricks.com/aws/en/jobs/tasks/powerbi)
- **Dbt icon.** [dbt](https://docs.databricks.com/aws/en/jobs/tasks/dbt)
- **Dbt icon.** [dbt platform](https://docs.databricks.com/aws/en/jobs/tasks/dbt-platform) (Public Preview)
- **File icon.** [JAR](https://docs.databricks.com/aws/en/jobs/tasks/jar)
- **Spark icon.** [Spark Submit](https://docs.databricks.com/aws/en/jobs/tasks/spark-submit)
- **Workflows icon.** [Run Job](https://docs.databricks.com/aws/en/jobs/tasks/run-job)
- **Sparkle genie code icon.** [Genie Code](https://docs.databricks.com/aws/en/jobs/tasks/genie-code)
- **Sparkle icon.** [AI Function tasks](https://docs.databricks.com/aws/en/jobs/tasks/ai-functions/) (Beta)
- **If else icon.** [If/else](https://docs.databricks.com/aws/en/jobs/tasks/if-else)
- **Loop icon.** [For each](https://docs.databricks.com/aws/en/jobs/tasks/for-each)

## Clone a task   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s3]

Clone tasks to copy all the configurations of an existing task, including upstream dependencies.

To clone a task, do the following:

1. Select the task in the task graph.
2. Click **Clone task button**.
3. Specify a **Cloned task name** and click **Clone**.

## Disable a task   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s4]

Disable a task to skip it at run time without removing it from the job. The task keeps its configuration and run history, so you can re-enable it later without rebuilding the task.

Common scenarios for disabling a task include the following:

- Temporarily excluding a task while debugging an upstream issue without losing the task's settings.
- Pausing a broken task so the rest of the job continues to run on schedule.
- Keeping the job's Directed Acyclic Graph (DAG) and run history intact while deciding whether to remove a task.

To disable a task in a job:

1. Open the job and select the task in the graph.
2. Click **Circle off large icon.** to disable the task.

To re-enable a disabled task, select the task and click **Check circle icon.**.

To skip a task for a single run without changing the job settings, use [Run a job with different settings](https://docs.databricks.com/aws/en/jobs/run-now#with-different-params) instead.

For how disabled tasks affect downstream tasks, repairs, and partial runs, see [Disabled tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/disabled-tasks).

## Delete a task   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s5]

To delete a task, do the following:

1. Select the task in the task graph.
2. Click **Trash** and select **Delete task**.

To keep the task's configuration and run history instead of deleting it, [disable the task](#disable-task).

## Copy a task path   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s6]

Certain task types, for example, notebook tasks, allow you to copy the path to the task source code:

1. Click the **Tasks** tab.
2. Select the task containing the path to copy.
3. Click **Jobs Copy Icon** next to the task path to copy the path to the clipboard.

## Advanced task settings   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s7]

The following advanced settings control retries for failed tasks and timeout policies for unresponsive tasks.

> [!note]
> You can set notifications at the task or job level. See [Add notifications on a job](https://docs.databricks.com/aws/en/jobs/notifications).

### Set a retry policy   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s8]

The default setting for task retries depends on the job configuration. For most configurations, the default setting does not retry any tasks on task failure.

Serverless jobs auto-optimize retries by default. See [Configure serverless compute auto-optimization to disallow retries](https://docs.databricks.com/aws/en/jobs/run-serverless-jobs#retry)

Continuous jobs use an exponential backoff retry policy. See [Failure handling for continuous jobs](https://docs.databricks.com/aws/en/jobs/continuous#exponential-backoff).

To configure a policy that determines when and how many times failed task runs are retried, click **Plus icon.** **Add** next to **Retries**.

The retry interval is calculated in milliseconds between the start of the failed run and the subsequent retry run.

> [!note]
> If you configure both **Timeout** and **Retries**, the timeout applies to each retry.

### Configure thresholds for task run duration or streaming backlog metrics   ^[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs#s9]

> [!preview]
> Streaming observability for Lakeflow Jobs is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types).

You can configure optional thresholds for task run duration or streaming backlog metrics. To configure duration thresholds or streaming metric thresholds, click **Metric thresholds** in the task configuration panel.

To configure task duration thresholds, including expected and maximum completion times for the task, select **Run duration** in the **Metric** drop-down menu. Enter a duration in the **Warning** field to configure the task's expected completion time. If the task run exceeds this threshold, an event is triggered. To configure a maximum completion time for a task, enter the maximum duration in the **Timeout** field. If the task does not complete in this time, Databricks sets its status to “Timed Out”.

To configure a threshold for a streaming backlog metric, select the metric in the **Metric** drop-down menu and enter a value for the threshold. To learn about the specific metrics supported by a streaming source, see [View metrics for streaming tasks](https://docs.databricks.com/aws/en/jobs/diagnose-job-performance#streaming-observability).

If an event is triggered because a threshold is exceeded, you can use the event to send a notification. See [Configure notifications for slow jobs](https://docs.databricks.com/aws/en/jobs/notifications#configure-duration-warning).

> [!note]
> Streaming backlog thresholds aren't supported for pipeline tasks. See [Streaming backlog alerts and pipeline tasks](https://docs.databricks.com/aws/en/jobs/tasks/pipeline#backlog-alerts-unsupported).

## Liên kết
- [[#Advanced task settings]] **DETAILS** → [[#Set a retry policy]] — mục con *Set a retry policy*
- [[#Advanced task settings]] **DETAILS** → [[#Configure thresholds for task run duration or streaming backlog metrics]] — mục con *Configure thresholds for task run duration or streaming backlog metrics*

## Liên quan
- [[dbx-configure-and-edit-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit Lakeflow Jobs*
- [[dbx-configure-compute-for-jobs]] — trang gốc có link tới trang *Configure compute for jobs*
- [[dbx-databricks-cli]] — trang gốc có link tới trang *Databricks CLI*
- [[dbx-notebook-task-for-jobs]] — trang gốc có link tới trang *Notebook task for jobs*
- [[dbx-sql-task-for-jobs]] — trang gốc có link tới trang *SQL task for jobs*
- [[dbx-pipeline-task-for-jobs]] — trang gốc có link tới trang *Pipeline task for jobs*
- [[dbx-dashboard-task-for-jobs]] — trang gốc có link tới trang *Dashboard task for jobs*
- [[dbx-add-branching-logic-to-a-job-with-the-ifelse-task]] — trang gốc có link tới trang *Add branching logic to a job with the If/else task*
- [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop]] — trang gốc có link tới trang *Use a For each task to run another task in a loop*
- [[dbx-run-jobs-continuously]] — trang gốc có link tới trang *Run jobs continuously*
- [[dbx-diagnose-lakeflow-jobs-performance]] — trang gốc có link tới trang *Diagnose Lakeflow Jobs performance*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs]] (silver) — https://docs.databricks.com/aws/en/jobs/configure-task
