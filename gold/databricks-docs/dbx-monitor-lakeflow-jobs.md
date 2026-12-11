---
topic: databricks-docs
sources: [dbxdoc-monitor-lakeflow-jobs#s0-s18]
updated: 2026-11-30
---

# Monitor Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS): Monitor Lakeflow Jobs in the Databricks UI: view jobs and runs, inspect run details and run status, view task run history, and export run results. Bài giữ nguyên nội dung gốc (tiếng Anh) của 19 mục, gồm 0 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Run history Lakeflow Jobs, so với baseline" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-monitor-lakeflow-jobs#s0]

The Databricks UI lets you view the jobs you have access to, browse a history of runs for each job, and inspect the details of individual job runs. To configure notifications for jobs, see [Add notifications on a job](https://docs.databricks.com/aws/en/jobs/notifications).

To learn about using the Databricks CLI to view jobs and run jobs, run the CLI commands `databricks jobs list -h`, `databricks jobs get -h`, and `databricks jobs run-now -h`. To learn about using the Jobs API, see the [Jobs API](https://docs.databricks.com/api/workspace/jobs).

If you have access to the `system.lakeflow` schema, you can also view and query records of job runs and tasks from across your account. See [Jobs system table reference](https://docs.databricks.com/aws/en/admin/system-tables/jobs). You can also join the jobs system tables with billing tables to monitor the cost of jobs across your account. See [Monitor job costs & performance with system tables](https://docs.databricks.com/aws/en/admin/system-tables/jobs-cost).

## View jobs and pipelines   ^[dbxdoc-monitor-lakeflow-jobs#s1]

To view the list of jobs you have access to, click **Workflows icon.** **Jobs & Pipelines** in the sidebar. The **Jobs & pipelines** tab in the Lakeflow Jobs UI lists information about all available jobs and pipelines, such as the creator, the trigger (if any), and the result of the last five runs.

To change the columns displayed in the list, click **Column settings icon** and select or deselect columns.

> [!preview]
> The unified **Jobs & pipelines** list is in [Public Preview](https://docs.databricks.com/aws/en/release-notes/release-types). You can disable the feature and return to the default experience by disabling **Jobs and pipelines: Unified management, search, & filtering**. See [Manage Databricks previews](https://docs.databricks.com/aws/en/admin/workspace-settings/manage-previews) for more information.

You can filter jobs in the **Jobs & pipelines** list as shown in the following screenshot.

![[bronze/attachments/503428ee0bd54a179d2cbe3bb2a4f7d5_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-list-screenshot-9bda7e63ad2514aac69cdc485a2ca54f.png)

1. **Text search**: keyword search is supported for the **Name** and **Job ID** fields. To search for a tag created with a key and value, you can search by the key, the value, or both the key and value. For example, for a tag with the key `department` and the value `finance`, you can search for `department` or `finance` to find matching jobs. To search by the key and value, enter the key and value separated by a colon (for example, `department:finance`).
2. **Type**: select only jobs, pipelines, or all.
3. **Owner**: select only the jobs or pipelines you own.
4. **Favorites**: select all jobs or pipelines you have marked as favorites.
5. **Tags**: Use [tags](https://docs.databricks.com/aws/en/jobs/configure-job#job-tags). To search by tag you can use the tags drop-down menu to filter for up to five tags at the same time or directly use the keyword search.
6. **Run as**: Filter by up to two `run as` values.

To start a job or pipeline, click the **Play Icon** play button. To stop a workflow, click the **Stop Icon** stop button. To access other actions, click the kebab menu **Kebab menu icon.**. For example, you can delete the workflow or access settings for a pipeline from this menu.

## View recent runs across all jobs and pipelines   ^[dbxdoc-monitor-lakeflow-jobs#s2]

You can view a list of running and recently completed runs for all jobs and pipelines in a workspace that are accessible by you, including runs started by external orchestration tools such as Apache Airflow or Azure Data Factory. To view the list of recent runs:

1. Click **Workflows icon.** **Jobs & Pipelines** in the sidebar.
2. Click the **Runs** tab to display the Finished runs count graph and the list of job and pipeline runs.
3. (Optional) Click **Jobs** or **Pipelines** to filter the list by type.

![[bronze/attachments/0b0b24f7e44be77a91d718d5f71dd62d_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/runs-list-unified-4936fbdcf5e61b3d11a0055a02d765e6.png)

The runs list includes filtering options across the top, a [graph](#finished-runs-graph) of recently finished runs and top 5 errors, and a [list](#finished-runs-list) of recently completed runs.

You can filter by:

- **Name** of the job or pipeline.
- **All**, **Jobs**, or **Pipelines**.
- **Pipeline type** (ETL, Ingestion, MV/ST, or Database Table Sync).
- The **Run as** user.
- The run **Start or end time**. The selected time range is matched against each run's end time for completed runs, or its start time for in-progress runs.
- The **Run status**.
- **Run ID** to find a specific run.
- The **Error code** for failed runs.

Filters apply to the graph, the error codes, and the list of runs.

> [!note]
> Runs submitted through the Jobs API `runs/submit` endpoint, including runs from the Apache Airflow `DatabricksSubmitRunOperator`, are one-time runs that aren't backed by a saved job. Because these runs have no associated job, you can't find them by filtering on a job **Name**. Filter by **Run ID**, **Run as**, or **Start time** instead. To create durable jobs that appear in **Name** searches and support retries, create a job and then run it rather than using `runs/submit`.

### Finished runs count graph   ^[dbxdoc-monitor-lakeflow-jobs#s3]

The **Finished runs count** graph shows the number of runs completed in the last 48 hours. By default, the graph shows failed, skipped, and successful runs. You can also filter the graph to show specific run statuses or restrict the graph to a specific time range.

![[bronze/attachments/6d170846529d196a83ec66c405868e7d_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-finished-runs-count-graph-53227e11e236134ca1af1086afc1d6d5.png)

> [!note]
> The **Finished runs count** graph appears only when you filter to **Jobs** or **Pipelines**. It is not shown when **All** is selected. The graph is shown for admins for all runs. For non-admins, you must click **Run as** and select **me**.

The filters at the top of the **Runs** tab apply to the graph.

To limit the time range displayed in the **Finished runs count** graph, define a time range in the filter. Alternatively, you can click and drag your cursor in the graph to select the time range. The graph and the runs table update to show runs from only the defined time range.

The **Top 5 error types** table shows a list of the most frequent error types from the selected time range, allowing you to quickly see the most common causes of issues in your workspace.

### Runs list   ^[dbxdoc-monitor-lakeflow-jobs#s4]

The **Runs** tab also includes a table of job and pipeline runs from the last 60 days. Databricks retains run history for 60 days for both jobs and pipelines. By default, the table includes details on failed, skipped, and successful runs.

![[bronze/attachments/2fb4faae9107414241b09d33eb037a23_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/job-runs-list-7b350f76a76766c923946e10233cf42a.png)

The filters at the top of the **Runs** tab apply to the list.

By default, the list of runs in the runs table displays the following:

- The start time for the run.
- The name of the job or pipeline associated with the run.
- The type (**Job** or **Pipeline**) of the run.
- The username the run runs as.
- What triggered the run (**Launched**): a schedule, an API request, or a manual start.
- The time elapsed for a running job or pipeline or the total running time for a completed run. The UI displays a warning if the duration exceeds a configured [expected completion time](https://docs.databricks.com/aws/en/jobs/configure-job#timeout-setting-job).
- The status of the run: **Queued**, **Pending**, **Running**, **Skipped**, **Succeeded**, **Succeeded with failures**, **Failed**, **Timed Out**, **Canceling**, or **Canceled**.
- Any error code that the run terminated with.
- Any parameters for the run.
- To stop a running job or pipeline, click the stop button. To open actions for the run, click the **Kebab menu icon.** (for example, to stop an active run or delete a completed run).

To change the columns displayed in the runs list, click **Columns icon.** and select or clear columns.

To view [job run details](#job-run-details), click the link in the **Start time** column for the run. To view job or pipeline details, click the name in the **Job** column.

## View runs for a single job   ^[dbxdoc-monitor-lakeflow-jobs#s5]

You can view a list of currently running and recently completed runs for a job that you have access to, including runs started by external orchestration tools such as Apache Airflow or Azure Data Factory. To view the list of recent job runs:

1. In your Databricks workspace's sidebar, click **Jobs & Pipelines**.
2. Optionally, select the **Jobs** and **Owned by me** filters.
3. Click your job's **Name** link.
	The **Runs** tab appears with matrix and list views of active and completed runs.

The matrix view shows a history of runs for the job, including each job task.

![[bronze/attachments/b16a0dfe8df647820a1aef70df87c5c6_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-matrix-view-65c38b6a00bc5962ad2ed9548bb9458a.png)

The **Run total duration** row of the matrix displays the run's total duration and the run's state. To view details of the run, including the start time, duration, and status, hover over the bar in the **Run total duration** row.

Each cell in the **Tasks** row represents a task and the corresponding status of the task. To view details of each task, including the start time, duration, cluster, and status, hover over the cell for that task.

The job run and task run bars are color-coded to indicate the status of the run. Successful runs are green. Unsuccessful runs are red, skipped runs are pink, and waiting for retry is yellow. Pending, canceled, or timed out are grey. The height of the individual job run and task run bars visually indicates the run duration.

If you have configured an [expected completion time](https://docs.databricks.com/aws/en/jobs/configure-job#timeout-setting-job), the matrix view displays a warning when the duration of a run exceeds the configured time.

By default, the runs list view displays the following:

- The start time for the run.
- The run identifier. See [Job run URL and ID](https://docs.databricks.com/aws/en/workspace/workspace-details#job-run-url) for how to find and share the run URL.
- Whether the run was triggered by a job schedule or an API request, or was manually started.
- The time elapsed for a currently running job or the total running time for a completed run. A warning is displayed if the duration exceeds a configured [expected completion time](https://docs.databricks.com/aws/en/jobs/configure-job#timeout-setting-job).
- The status of the run, either **Queued**, **Pending**, **Running**, **Skipped**, **Succeeded**, **Succeeded with failures**, **Failed**, **Timed Out**, **Canceling**, or **Canceled**.
- The error code the run terminated with.
- The run parameters.

Currently active runs display a stop button. To stop all active and queued runs, select **Cancel runs** or **Cancel all queued runs** from the drop-down menu.

To access context-specific actions for the run, click the kebab menu **Kebab menu icon.** (for example, to stop an active run or delete a completed run).

To change the columns displayed in the runs list view, click **Settings icon** and select or deselect columns.

To view [details for a job run](#job-run-details), click the link for the run in the **Start time** column in the runs list view. To view details for this job's most recent successful run, click **Go to the latest successful run**.

Databricks maintains a history of your job runs for up to 60 days. If you need to preserve job runs, Databricks recommends exporting results before they expire. For more information, see [Export job run results](#export-job-runs).

## View job run details   ^[dbxdoc-monitor-lakeflow-jobs#s6]

The job run details page contains job output and links to logs, including information about the success or failure of each task in the job run. You can access job run details from the **Runs** tab for the job.

To view job run details from the **Runs** tab, click the link for the run in the **Start time** column in the runs list view. To return to the **Runs** tab for the job, click the **Job ID** value.

The **Job run details** page has **Graph**, **Timeline**, and **List** views for single-task and multi-task jobs. For serverless jobs, the job run sidebar also shows query metrics and performance insights across task runs. See [View query performance metrics for serverless jobs](https://docs.databricks.com/aws/en/jobs/diagnose-job-performance#query-performance-metrics).

### Graph view   ^[dbxdoc-monitor-lakeflow-jobs#s7]

The **Graph** view shows the tasks in the job run and their dependencies as a directed acyclic graph (DAG).

Click a task node in the graph to view task run details, including:

- Task details including run as, how the job was launched, start time, end time, duration, and status.
- The source code.
- The cluster that ran the task and links to its query history and logs.
- Metrics for the task.

![[bronze/attachments/fc2bc05b09111201a513fc0b94822cd5_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-graph-view-b5531192581a05630243feaa9c52178b.png)

### Timeline view   ^[dbxdoc-monitor-lakeflow-jobs#s8]

Jobs have a timeline view to identify tasks that are taking a long time to complete, understand dependencies and overlap to help debug and optimize these jobs.

![[bronze/attachments/c800716e060fe9221e03da17878468ca_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-timeline-view-1d4d752cd20e85134bd9b40e3235f8f7.png)

For serverless jobs, queries and [query profiles](https://docs.databricks.com/aws/en/sql/user/queries/query-profile) are integrated into the timeline view. Click the arrow next to a task name to view the query statements and their durations. Tasks and queries with performance insights show a lightbulb. Click a query statement to inspect its insights or open its query profile. See [View query performance metrics for serverless jobs](https://docs.databricks.com/aws/en/jobs/diagnose-job-performance#query-performance-metrics).

### List view   ^[dbxdoc-monitor-lakeflow-jobs#s9]

By default, the list view shows the status, name, type, resource, duration, and dependencies. You can add and remove columns in this view.

You can search for a task by name, filter by task status or task type, and sort tasks by status, name, or duration.

For serverless jobs, a lightbulb in the **Insights** column marks tasks with query performance insights.

Click the **Job ID** value to return to the **Runs** tab for the job.

![[bronze/attachments/9bacc0b81b80291191f7af08e8b60886_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-list-view-ba297492289f531b0f4de578675fff74.png)

To see where time is spent in a run and what you can do to reduce it, view the phase breakdown. See [View the run breakdown by phase](https://docs.databricks.com/aws/en/jobs/diagnose-job-performance#run-breakdown).

## How Databricks determines job run status   ^[dbxdoc-monitor-lakeflow-jobs#s10]

Databricks determines whether a job run was successful based on the outcome of the job's *leaf tasks*. A leaf task is a task that has no downstream dependencies. A job run can have one of the following outcomes:

- Succeeded: All tasks were successful.
- Succeeded with failures: Some tasks failed, but all leaf tasks were successful.
- Failed: One or more leaf tasks failed.
- Skipped: The job run was skipped (for example, a task might be skipped because you exceeded the maximum concurrent runs for your job or your workspace).
- Timed Out: The job run took too long to complete and timed out.
- Canceled: The job run was canceled (for example, a user manually canceled the ongoing run).

Individual tasks can also terminate with a `Disabled` status when you explicitly disable them in the job settings, or when Lakeflow Jobs disables them for a run because an upstream task is disabled. Disabled tasks show a **Circle off large icon.** in the upper-right corner of the task in the graph. See [Disabled tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/disabled-tasks).

## View job performance metrics   ^[dbxdoc-monitor-lakeflow-jobs#s11]

Streaming task metrics and serverless query performance metrics are documented with the other job performance tools. See [Diagnose Lakeflow Jobs performance](https://docs.databricks.com/aws/en/jobs/diagnose-job-performance).

## View task run history   ^[dbxdoc-monitor-lakeflow-jobs#s12]

To view the run history of a task, including successful and unsuccessful runs:

1. Click a task on the **Job run details** page. The **Task run details** page appears.
2. Select the task run in the run history drop-down menu.

## View task run history for a For each task   ^[dbxdoc-monitor-lakeflow-jobs#s13]

Accessing the run history of a `For each` task is the same as for a standard Lakeflow Jobs task. You can click the `For each` task node on the **Job run details** page or the corresponding cell in the matrix view. However, unlike a standard task, the run details for a `For each` task are presented as a table of the nested task's iterations.

To view only failed iterations, click **Only failed iterations**.

To view the output of an iteration, click the **Start time** or **End time** values of the iteration.

![[bronze/attachments/20710a39e8f781ed29e514b32c815178_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/jobs-for-each-task-run-history-43e8013b346eb31d140a0bf392ac5550.png)

## View lineage information for a job   ^[dbxdoc-monitor-lakeflow-jobs#s14]

If Unity Catalog is enabled in your workspace, you can view [lineage information](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-lineage) for any Unity Catalog tables in your workflow. If lineage information is available for your workflow, you see a link with a count of upstream and downstream tables in the **Job details** pane for your job, the **Job run details** pane for a job run, or the **Task run details** pane for a task run. Click the link to show the list of tables. Click a table to see detailed information in [Catalog Explorer](https://docs.databricks.com/aws/en/catalog-explorer/).

## View and run a job created with Declarative Automation Bundles   ^[dbxdoc-monitor-lakeflow-jobs#s15]

You can use the Lakeflow Jobs UI to view and run jobs deployed by [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/jobs-tutorial). By default, these jobs are read-only in the Jobs UI. To edit a job deployed by a bundle, change the bundle configuration file and redeploy the job. Applying changes only to the bundle configuration ensures that the bundle source files always capture the current job configuration.

However, if you must make immediate changes to a job, you can disconnect the job from the bundle configuration to enable editing the job settings in the UI. To disconnect the job, click **Disconnect from source**. In the **Disconnect from source** dialog, click **Disconnect** to confirm.

Any changes you make to the job in the UI are not applied to the bundle configuration. To apply changes you make in the UI to the bundle, you must manually update the bundle configuration. To reconnect the job to the bundle configuration, redeploy the job using the bundle.

## Export job run results   ^[dbxdoc-monitor-lakeflow-jobs#s16]

You can export notebook run results and job run logs for all job types.

### Export notebook run results   ^[dbxdoc-monitor-lakeflow-jobs#s17]

You can persist job runs by exporting their results. For notebook job runs, you can [export](https://docs.databricks.com/aws/en/notebooks/notebook-export-import#export-notebook) a rendered notebook that can later be [imported](https://docs.databricks.com/aws/en/notebooks/notebook-export-import#import-notebook) into your Databricks workspace.

To export notebook run results for a job with a single task:

1. On the job detail page, click the **View Details** link for the run in the **Run** column of the **Completed Runs (past 60 days)** table.
2. Click **Export to HTML**.

To export notebook run results for a job with multiple tasks:

1. On the job detail page, click the **View Details** link for the run in the **Run** column of the **Completed Runs (past 60 days)** table.
2. Click the notebook task to export.
3. Click **Export to HTML**.

> [!note]
> Exporting a run to HTML captures the notebook source and cell outputs as a static file. For an eligible serverless compute notebook run, you can instead restore the run's Python variables and Spark session into a new interactive notebook to debug or explore without rerunning the job. See [Session restore for serverless jobs](https://docs.databricks.com/aws/en/notebooks/schedule-notebook-jobs#session-restore-serverless-jobs).

### Export job run logs   ^[dbxdoc-monitor-lakeflow-jobs#s18]

You can export the logs for your job run. You can set up your job to automatically deliver logs to DBFS or S3 while configuring jobs compute (see [Compute configuration reference](https://docs.databricks.com/aws/en/compute/configure)) or through the Job API. See the `new_cluster.cluster_log_conf` object in the request body passed to the [Create a new job](https://docs.databricks.com/api/workspace/jobs) operation (`POST /jobs/create`) in the Jobs API.

## Liên kết
- [[#View recent runs across all jobs and pipelines]] **DETAILS** → [[#Finished runs count graph]] — mục con *Finished runs count graph*
- [[#View recent runs across all jobs and pipelines]] **DETAILS** → [[#Runs list]] — mục con *Runs list*
- [[#View job run details]] **DETAILS** → [[#Graph view]] — mục con *Graph view*
- [[#View job run details]] **DETAILS** → [[#Timeline view]] — mục con *Timeline view*
- [[#View job run details]] **DETAILS** → [[#List view]] — mục con *List view*
- [[#Export job run results]] **DETAILS** → [[#Export notebook run results]] — mục con *Export notebook run results*
- [[#Export job run results]] **DETAILS** → [[#Export job run logs]] — mục con *Export job run logs*

## Liên quan
- [[dbx-configure-and-edit-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit Lakeflow Jobs*
- [[dbx-diagnose-lakeflow-jobs-performance]] — trang gốc có link tới trang *Diagnose Lakeflow Jobs performance*
- [[dbx-develop-a-job-with-declarative-automation-bundles]] — trang gốc có link tới trang *Develop a job with Declarative Automation Bundles*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-monitor-lakeflow-jobs]] (silver) — https://docs.databricks.com/aws/en/jobs/monitor
