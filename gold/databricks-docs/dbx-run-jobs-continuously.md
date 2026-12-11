---
topic: databricks-docs
sources: [dbxdoc-run-jobs-continuously#s0-s2]
updated: 2026-11-30
---

# Run jobs continuously

Trang tài liệu chính thức Databricks (AWS): Run a Lakeflow Job continuously to keep an always-active run, recommended for always-on Structured Streaming streaming workloads. Bài giữ nguyên nội dung gốc (tiếng Anh) của 3 mục, gồm 0 khối code. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Lập lịch với trigger: scheduled, file arrival, table update" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-run-jobs-continuously#s0]

Use continuous mode to schedule workloads to run continuously. Databricks recommends using continuous mode for always-on streaming workloads.

Continuous mode replaces legacy recommendations for Structured Streaming workloads to configure jobs with an unlimited retry policy and a maximum of one concurrent run.

> [!note]
> Jobs with continuous schedules on serverless compute work with bounded Structured Streaming triggers, such as `Trigger.AvailableNow`. The job scheduler restarts the task when it completes, and the streaming checkpoint ensures no data is reprocessed.
> 
> Time-based triggers, such as `Trigger.ProcessingTime` and `Trigger.Continuous`, are not supported on serverless compute. See [Serverless compute limitations](https://docs.databricks.com/aws/en/compute/serverless/limitations).
> 
> For continuous streaming with low-latency requirements on serverless compute, run a pipeline with a continuous job. See [Run a continuous pipeline with a continuous job](https://docs.databricks.com/aws/en/ldp/concepts/pipeline-mode#continuous-with-jobs).

## Configure job to run in continuous mode   ^[dbxdoc-run-jobs-continuously#s1]

To configure a job to run in continuous mode, do the following:

1. In your Databricks workspace's sidebar, click **Jobs & Pipelines**.
2. Optionally, select the **Jobs** and **Owned by me** filters.
3. Click your job's **Name** link.
4. Click **Add trigger** in the **Job details** pane, select **Continuous** in **Trigger type**
5. Optionally, select a **Task retry mode**. You can choose to retry **On failure** to retry failed tasks within a job, or select **Never** to only retry at the job level. The **Task retry mode** defaults to **On failure** for continuous mode.
	> [!note]
	> For an already existing job, you may need to first click **Configure retry mode** and then select a task retry mode.
6. If the job runs a pipeline, optionally expand **Advanced** and set a **Maintenance window** to control when Databricks applies updates that restart the pipeline. See [Manage updates for continuous pipelines](https://docs.databricks.com/aws/en/ldp/maintenance-windows).
7. Click **Save**.

To stop a continuous job, click the **Pause** button. Click **Resume** to restart the job in continuous mode.

> [!note]
> - There can be only one running instance of a continuous job.
> - A delay exists between a run finishing and a new run starting. This delay should be less than 60 seconds.
> - You cannot use [task dependencies](https://docs.databricks.com/aws/en/jobs/run-if) with a continuous job.
> - You cannot use [retry policies](https://docs.databricks.com/aws/en/jobs/configure-task#retries) in a continuous job. Instead, continuous jobs automatically retry the entire job on failure using an [exponential backoff](#exponential-backoff) algorithm.
> - You can additionally configure retries at the task level by setting the **Task retry mode** to **On failure**.
> - Select **Run now** to trigger a new job run on a paused continuous job.
> - To have your continuous job pick up a new configuration, click **Restart run** to restart the run with the updated configuration. You can also do this programmatically by passing the job ID to the [run-now](https://docs.databricks.com/api/workspace/jobs/runnow) request in the Jobs API.

## Failure handling for continuous jobs   ^[dbxdoc-run-jobs-continuously#s2]

Failures are managed using an *exponential backoff* algorithm.

When **Task retry mode** is set to **On failure**, failed tasks are retried with an exponentially increasing delay until the maximum number of allowed retries is reached (three for a single task job). After the maximum retries are reached, the run is canceled, and a new run is triggered. For jobs with multiple tasks, a failed task triggers a new run if there are no other tasks running, or all other uncompleted tasks are also in a failed or retry state.

Consecutive failures at a job level are also managed using exponential backoff, which allows continuous jobs to run without pausing and return to a healthy state when recoverable failures occur.

When a continuous job exceeds the allowable threshold for consecutive failures, the following describes how subsequent job runs are managed:

1. The job is restarted after a retry period set by the system.
2. If the next job run fails, the retry period is increased, and the job is restarted after this new retry period.
	1. For each subsequent job run failure, the retry period is increased up to a maximum retry period set by the system. After reaching the maximum retry period, the job continues to be retried using the maximum retry period. There is no limit on the number of retries for a continuous job.
	2. If the job run completes successfully and starts a new run, or if the run exceeds a threshold without failure, the job is considered healthy, and the backoff sequence resets.

You can restart a continuous job in the exponential backoff state in the [Jobs UI](https://docs.databricks.com/aws/en/jobs/repair-job-failures#continuous-job-failures) or by passing the job ID to the [run-now](https://docs.databricks.com/api/workspace/jobs/runnow) request in the Jobs API.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-serverless-compute-limitations]] — trang gốc có link tới trang *Serverless compute limitations*
- [[dbx-configure-task-dependencies]] — trang gốc có link tới trang *Configure task dependencies*
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit tasks in Lakeflow Jobs*
- [[dbx-troubleshoot-and-repair-job-failures]] — trang gốc có link tới trang *Troubleshoot and repair job failures*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-run-jobs-continuously]] (silver) — https://docs.databricks.com/aws/en/jobs/continuous
