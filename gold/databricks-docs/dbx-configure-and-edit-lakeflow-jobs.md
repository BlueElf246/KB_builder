---
topic: databricks-docs
sources: [dbxdoc-configure-and-edit-lakeflow-jobs#s0-s15]
updated: 2026-11-30
---

# Configure and edit Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS): Create, configure, and edit Lakeflow Jobs in the workspace UI: set schedules and triggers, control flow, parameters, tags, compute, and concurrency. Bài giữ nguyên nội dung gốc (tiếng Anh) của 16 mục, gồm 0 khối code. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s0]

You can create and run a job using the Jobs UI, or developer tools such as the Databricks CLI or the REST API. Using the UI or API, you can repair and rerun a failed or canceled job. This article shows how to create, configure, and edit jobs using the **Jobs & Pipelines** workspace UI. For information about other tools, see the following:

- To learn about using the Databricks CLI to create and run jobs, see [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/).
- To learn about using the Jobs API to create and run jobs, see [Jobs](https://docs.databricks.com/api/workspace/jobs) in the REST API reference.
- If you prefer an infrastructure-as-code (IaC) approach to configuring jobs, you can use Declarative Automation Bundles. To learn about using bundles to configure and orchestrate your jobs, see [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/).
- To learn how to run and schedule jobs directly in a Databricks notebook, see [Create and manage scheduled notebook jobs](https://docs.databricks.com/aws/en/notebooks/schedule-notebook-jobs).

> [!tip]
> To view a job as YAML, click the kebab menu to the left of **Run now** for the job and then click **Switch to code version (YAML)**.

## Minimum configuration for a job   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s1]

All jobs on Databricks require the following:

- A task that contains logic to be run, such as a Databricks notebook. See [Configure and edit tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-task)
- A compute resource to run the logic. The compute resource can be serverless compute, classic jobs compute, or all-purpose compute. See [Configure compute for jobs](https://docs.databricks.com/aws/en/jobs/compute).
- A specified schedule for when the job should be run. Optionally, you can omit setting a schedule and trigger the job manually.
- A unique name.

## Create a new job   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s2]

This section describes the steps to create a new job with a notebook task and schedule with the workspace UI.

Jobs contain one or more tasks. You create a new job by configuring the first task for that job.

> [!note]
> Each task type has dynamic configuration options in the workspace UI. See [Configure and edit tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-task).

1. In your workspace, click **Workflows icon.** **Jobs & Pipelines** in the sidebar.
2. Click **Create**, then **Job**.
3. Click the **Notebook** tile to configure the first task. If the **Notebook** tile is not available, click **Add another task type** and search for **Notebook**.
4. Enter a **Task name**.
5. Select a notebook for the **Path** field.
6. Click **Save task**.

If your workspace is not enabled for serverless compute for jobs, you must select a **Compute** option. Databricks recommends always using jobs compute when configuring tasks.

A new job appears in the workspace jobs list with the default name `New Job <date> <time>`.

For a scheduled batch job with supported serverless tasks, evaluate standard mode for lower cost when representative runs meet your completion and data freshness requirements. New serverless jobs default to performance-optimized mode. To select standard mode, turn off **Performance optimized** in the **Job details** pane. See [Switch a job to standard mode](https://docs.databricks.com/aws/en/compute/serverless/performance-modes#job) for mode selection and task support.

You can continue to add more tasks within the same job, if needed for your workflow. Jobs with greater than 100 tasks may have special requirements. For more information, see [Jobs with a large number of tasks](https://docs.databricks.com/aws/en/jobs/large-jobs).

## Schedule a job   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s3]

You can decide when your job is run. By default, it only runs when you [manually start it](https://docs.databricks.com/aws/en/jobs/run-now), but you can also configure it to run automatically. You can create a [trigger](https://docs.databricks.com/aws/en/jobs/triggers) to run a job on a schedule, or based on an event.

## Control the flow of tasks within the job   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s4]

When configuring multiple tasks in jobs, you can use specialized tasks to control how the tasks run. See [Control the flow of tasks within Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/control-flow).

## Select a job to edit in the workspace   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s5]

To edit an existing job with the workspace UI, do the following:

1. In your Databricks workspace's sidebar, click **Jobs & Pipelines**.
2. Optionally, select the **Jobs** and **Owned by me** filters.
3. Click your job's **Name** link.

Use the jobs UI to do the following:

- Edit job settings
- Rename, clone, or delete a job
- Add new tasks to an existing job
- Edit task settings

> [!note]
> You can also view the JSON definitions for use with REST API [get](https://docs.databricks.com/api/workspace/jobs/get), [create](https://docs.databricks.com/api/workspace/jobs/create), and [reset](https://docs.databricks.com/api/workspace/jobs/reset) endpoints.

## Edit job settings   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s6]

The side pane contains the **Job details**. You can change the job schedule or trigger, job parameters, compute configuration, the serverless [performance mode](https://docs.databricks.com/aws/en/compute/serverless/performance-modes#job), tags, [notifications](https://docs.databricks.com/aws/en/jobs/notifications), the maximum number of concurrent runs, duration thresholds, and Git settings. You can also edit job permissions if [job access control](https://docs.databricks.com/aws/en/jobs/privileges#acls) is enabled.

## Add parameters for all job tasks   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s7]

Parameters configured at the job level are passed to the job's tasks that accept key-value parameters, including Python wheel files configured to accept keyword arguments. See [Parameterize jobs](https://docs.databricks.com/aws/en/jobs/parameters).

## Add tags to a job   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s8]

To add labels or key-value attributes to your job, you can add *tags* when you edit the job. You can use tags to filter jobs in the [Jobs list](https://docs.databricks.com/aws/en/jobs/monitor#view-jobs-list). For example, you can use a `department` tag to filter all jobs that belong to a specific department.

> [!note]
> Because job tags are not designed to store sensitive information such as personally identifiable information or passwords, Databricks recommends using tags for non-sensitive values only.

Tags also propagate to job clusters created when a job is run, allowing you to use tags with your existing [cluster monitoring](https://docs.databricks.com/aws/en/admin/account-settings/usage-detail-tags).

Click **Plus icon.** **Tag** in the **Job details** side pane to add or edit tags. You can add the tag as a label or key-value pair. To add a label, enter the label in the **Key** field and leave the **Value** field empty.

## Use Git with jobs   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s9]

You can configure job tasks to check out source code directly from a remote Git repository. For instructions and best practices, including sparse checkout for large repositories, see [Use Git with Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/git).

## Add a serverless usage policy to a job   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s10]

> [!preview]
> This feature is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types).

If your workspace uses serverless usage policies to attribute serverless usage, you can select your job's serverless usage policy using the **Usage policy** setting in the **Job details** side pane. See [Attribute usage with serverless usage policies](https://docs.databricks.com/aws/en/admin/usage/budget-policies).

## Rename, clone, or delete a job   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s11]

To rename a job, go to the Jobs UI, click the job name, and enter a new name.

You can quickly create a new job by cloning an existing job. Cloning a job creates an identical copy of the job except for the job ID. To clone a job, do the following:

1. Click **Workflows icon.** Jobs & Pipelines on the left sidebar.
2. Click the name of the job you want to clone to open the Jobs UI.
3. Click **Kebab menu icon.** next to the **Run now** button.
4. Select **Clone job** from the drop-down menu.
5. Enter a name for the cloned job.
6. Click **Clone**.

### Delete a job   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s12]

To delete a job, go to the job page, click **Kebab menu icon.** next to the job name, and select **Delete job** from the drop-down menu.

## Configure thresholds for job run duration or streaming backlog metrics   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s13]

> [!preview]
> Streaming observability for Lakeflow Jobs is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types).

You can configure optional thresholds for job run duration or streaming backlog metrics. To configure duration or streaming metric thresholds, click **Duration and streaming backlog thresholds** in the **Job details** pane.

To configure job duration thresholds, including expected and maximum completion times for the job, select **Run duration** in the **Metric** drop-down menu. Enter a duration in the **Warning** field to configure the job's expected completion time. If the job exceeds this threshold, an event is triggered. You can use this event to notify when a job is running slowly. See [Configure notifications for slow jobs](https://docs.databricks.com/aws/en/jobs/notifications#configure-duration-warning). To configure a maximum completion time for a job, enter the maximum duration in the **Timeout** field. If the job does not complete in this time, Databricks sets its status to “Timed Out”.

To configure a threshold for a streaming backlog metric, select the metric in the **Metric** drop-down menu and enter a value for the threshold. To learn about the specific metrics supported by a streaming source, see [View metrics for streaming tasks](https://docs.databricks.com/aws/en/jobs/diagnose-job-performance#streaming-observability).

If an event is triggered because a threshold is exceeded, you can use the event to send a notification. See [Configure notifications for slow jobs](https://docs.databricks.com/aws/en/jobs/notifications#configure-duration-warning).

> [!note]
> Streaming backlog thresholds aren't supported for pipeline tasks. See [Streaming backlog alerts and pipeline tasks](https://docs.databricks.com/aws/en/jobs/tasks/pipeline#backlog-alerts-unsupported).

You can optionally specify duration thresholds for tasks. See [Configure thresholds for task run duration or streaming backlog metrics](https://docs.databricks.com/aws/en/jobs/configure-task#timeout-setting-task).

## Enable queueing of job runs   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s14]

> [!note]
> Queueing is enabled by default for jobs created through the UI after April 15, 2024.

To prevent runs of a job from being skipped because of concurrency limits, you can enable queueing for the job. When queueing is enabled, the run is queued for up to 48 hours if resources are unavailable for a job run. When capacity is available, the job run is dequeued and run. Queued runs are displayed in the [runs list for the job](https://docs.databricks.com/aws/en/jobs/monitor#view-job-run-list) and the [recent job runs list](https://docs.databricks.com/aws/en/jobs/monitor#view-runs).

A run is queued when one of the following limits is reached:

- The maximum concurrent active runs in the workspace.
- The maximum concurrent `Run Job` task runs in the workspace.
- The maximum concurrent runs of the job.

Queueing is a job-level property that queues runs only for that job.

To enable or disable queueing, click **Advanced settings** and click the **Queue** toggle button in the **Job details** side pane.

## Configure maximum concurrent runs   ^[dbxdoc-configure-and-edit-lakeflow-jobs#s15]

By default, the maximum concurrent runs for all new jobs is 1.

Click **Edit concurrent runs** under **Advanced settings** to set this job's maximum number of parallel runs.

If [queueing](#queue) is disabled for the job and the job has already reached its maximum number of active runs, Databricks skips runs from most trigger types. Job completion triggers retain ready completions until another run can start.

Set this value higher than 1 to allow multiple concurrent runs of the same job. This is useful, for example, if you trigger your job on a frequent schedule and want to enable consecutive runs to overlap or trigger multiple runs that differ by their input parameters.

## Liên kết
- [[#Rename, clone, or delete a job]] **DETAILS** → [[#Delete a job]] — mục con *Delete a job*

## Liên quan
- [[dbx-databricks-cli]] — trang gốc có link tới trang *Databricks CLI*
- [[dbx-what-are-declarative-automation-bundles]] — trang gốc có link tới trang *What are Declarative Automation Bundles?*
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit tasks in Lakeflow Jobs*
- [[dbx-configure-compute-for-jobs]] — trang gốc có link tới trang *Configure compute for jobs*
- [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines]] — trang gốc có link tới trang *Choose a performance mode for serverless jobs and pipelines*
- [[dbx-automate-jobs-with-schedules-and-triggers]] — trang gốc có link tới trang *Automate jobs with schedules and triggers*
- [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs]] — trang gốc có link tới trang *Control the flow of tasks within Lakeflow Jobs*
- [[dbx-parameterize-jobs]] — trang gốc có link tới trang *Parameterize jobs*
- [[dbx-monitor-lakeflow-jobs]] — trang gốc có link tới trang *Monitor Lakeflow Jobs*
- [[dbx-diagnose-lakeflow-jobs-performance]] — trang gốc có link tới trang *Diagnose Lakeflow Jobs performance*
- [[dbx-pipeline-task-for-jobs]] — trang gốc có link tới trang *Pipeline task for jobs*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-configure-and-edit-lakeflow-jobs]] (silver) — https://docs.databricks.com/aws/en/jobs/configure-job
