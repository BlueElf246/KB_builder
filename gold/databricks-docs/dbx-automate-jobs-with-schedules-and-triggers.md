---
topic: databricks-docs
sources: [dbxdoc-automate-jobs-with-schedules-and-triggers#s0-s6]
updated: 2026-11-30
---

# Automate jobs with schedules and triggers

Trang tài liệu chính thức Databricks (AWS): Configure Lakeflow Jobs triggers to run on a schedule, when upstream jobs complete, when files arrive, or when tables and models update. Bài giữ nguyên nội dung gốc (tiếng Anh) của 7 mục, gồm 0 khối code. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Lập lịch với trigger: scheduled, file arrival, table update" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-automate-jobs-with-schedules-and-triggers#s0]

Configure Lakeflow Jobs to trigger automatically in any of the following situations:

- On a time-based schedule
- On the update of source tables
- On the arrival of files to a Unity Catalog storage location
- On the creation or update of a Unity Catalog model
- On the completion of upstream jobs
- Continuously

You can also trigger job runs manually or through external orchestration tools.

## Job schedules and triggers   ^[dbxdoc-automate-jobs-with-schedules-and-triggers#s1]

| Trigger type | Behavior |
| --- | --- |
| Scheduled | Triggers a job run based on a time-based schedule. See [Run jobs on a schedule](https://docs.databricks.com/aws/en/jobs/scheduled). |
| Table update | Triggers a job run when source tables are updated. See [Trigger jobs when source tables are updated](https://docs.databricks.com/aws/en/jobs/trigger-table-update). |
| File arrival | Triggers a job run when new files arrive in a monitored Unity Catalog storage location. See [Trigger jobs when new files arrive](https://docs.databricks.com/aws/en/jobs/file-arrival-triggers). |
| Model update | Triggers a job run when a Unity Catalog model is created, a model version is ready, or a model alias is set (Beta). See [Trigger jobs when models are updated](https://docs.databricks.com/aws/en/jobs/model-update-triggers). |
| Job completion | Triggers a job run when one or more upstream jobs complete with a matching result (Beta). See [Trigger jobs when upstream jobs complete](https://docs.databricks.com/aws/en/jobs/job-completion-triggers). |
| Continuous | To keep the job always running, trigger another job run whenever a job run completes or fails. See [Run jobs continuously](https://docs.databricks.com/aws/en/jobs/continuous). |
| None (manual) | Runs are triggered manually with the **Run now** button or programmatically using other orchestration tools. See [Trigger a single job run](https://docs.databricks.com/aws/en/jobs/run-now) |

To start a run only when your data is ready, you can add a SQL condition to scheduled, table update, file arrival, model update, and job completion triggers (Beta). See [Add SQL conditions to job triggers](https://docs.databricks.com/aws/en/jobs/trigger-sql-conditions).

By default, only a single run of a job can be active at a time. However, it is possible to increase this limit in the Advanced settings. If [queueing](https://docs.databricks.com/aws/en/jobs/configure-job#queue) is disabled for the job, runs from most trigger types are skipped when they exceed the configured max concurrency for a job. Job completion triggers retain ready completions until another run can start. See [Configure maximum concurrent runs](https://docs.databricks.com/aws/en/jobs/configure-job#max-concurrent-runs).

## Configure a trigger on a job   ^[dbxdoc-automate-jobs-with-schedules-and-triggers#s2]

1. Open the job that you want to configure a trigger on.
2. In the **Job details** pane, scroll down to the **Schedules & Triggers** section, and then click **Add trigger**.
3. In **Schedules & Triggers**, select the type of trigger you want to configure: **Scheduled**, **Table update**, **File arrival**, **Model update**, **Upstream job completion**, or **Continuous**.
	Based on the type of trigger, other options are available to configure, as well.
4. Click **Save**. After you save, the job runs automatically based on the configured trigger.

> [!note]
> If one or more tasks in a job with multiple tasks are unsuccessful, you can re-run the subset of unsuccessful tasks. See [Re-run failed and skipped tasks](https://docs.databricks.com/aws/en/jobs/repair-job-failures#repair-run).

## Use AI trigger recommendations   ^[dbxdoc-automate-jobs-with-schedules-and-triggers#s3]

If a job has no trigger, the **Schedules & Triggers** section can recommend up to two triggers. Databricks bases each recommendation on job and task contents, upstream tables from lineage, and recent run history. For example, if a job reads a Unity Catalog table, Databricks can recommend a [table update trigger](https://docs.databricks.com/aws/en/jobs/trigger-table-update) on that table.

A recommendation appears only if:

- [Databricks AI assistive features](https://docs.databricks.com/aws/en/databricks-ai/) are enabled for the workspace. You can't turn off trigger recommendations separately.
- You have the CAN MANAGE or IS OWNER permission on the job. See [Manage identities, permissions, and privileges for Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/privileges).
- The job isn't deployed with Declarative Automation Bundles.
- The job's code or lineage gives enough evidence for a trigger.

Each recommendation shows the trigger and a short explanation. Review it, and then do one of the following:

- Click **Apply** to save the trigger to the job. The trigger is active immediately. To change or remove it, see [Manage existing triggers](#manage).
- Click **Refine** to change the recommendation in Genie Code.
- Click **Close icon.** to dismiss the recommendation. A dismissed recommendation stays hidden only in the browser where you dismissed it.

## Add multiple triggers to a job   ^[dbxdoc-automate-jobs-with-schedules-and-triggers#s4]

> [!beta]
> Support for multiple triggers in Lakeflow Jobs is in [Beta](https://docs.databricks.com/aws/en/release-notes/release-types). Workspace admins can control access to the feature from the workspace **Previews** page using the **Multiple Triggers** setting. See [Manage Databricks previews](https://docs.databricks.com/aws/en/admin/workspace-settings/manage-previews).

During the Multiple Triggers Beta, a job can have up to five triggers.

You can add multiple triggers of the same or different types to a job. When any active trigger evaluates to true, it starts a run. For example, you can use a table update trigger to start a job run when data is ready, and add an additional scheduled trigger as a backup. You can also use multiple file arrival triggers to monitor different storage locations.

Each trigger can be paused and resumed independently. A continuous trigger cannot be combined with any other trigger because the job already runs continuously.

To add multiple triggers, follow the steps in [Configure a trigger on a job](#configure-a-trigger-on-a-job) for each trigger. Click **Add trigger** in the **Schedules & Triggers** section to add another trigger.

To configure multiple triggers with Jobs API 2.1 or later, use the `triggers` array in `JobSettings`. Don't set `triggers` in the same request as the legacy `schedule`, `trigger`, or `continuous` fields. If you update `triggers`, it replaces the entire array. See the [Jobs API](https://docs.databricks.com/api/workspace/jobs) and the [Bundles `job.triggers` reference](https://docs.databricks.com/aws/en/dev-tools/bundles/resources#job-triggers).

## Manage existing triggers   ^[dbxdoc-automate-jobs-with-schedules-and-triggers#s5]

To edit, pause, resume, or remove a trigger, use the **Schedules & Triggers** section of the **Job details** pane. Each trigger has independent controls. These controls appear only for jobs that have a trigger configured.

- To modify the trigger, click **Edit trigger**.
- To pause an active trigger, click **Pause**. Any currently active runs continue, but the trigger no longer starts new runs. To resume the trigger, click **Resume**. The configured behavior resumes on the same schedule previously configured.
- To remove the trigger from the job, click **Delete**.

When creating or editing a trigger, you can also toggle between **Active** and **Paused** in the **Schedules & Triggers** dialog to control the **Trigger Status**.

> [!note]
> If a run is active when a continuous trigger is resumed, the job scheduler waits until that run is complete to trigger a new run.

## Limitations   ^[dbxdoc-automate-jobs-with-schedules-and-triggers#s6]

The following limits apply to job triggers:

- A workspace can have up to 12,000 active triggers across all jobs and trigger types. Paused triggers don't count toward this limit. This limit applies whether or not the **Multiple Triggers** preview is enabled.

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-run-jobs-on-a-schedule]] — trang gốc có link tới trang *Run jobs on a schedule*
- [[dbx-trigger-jobs-when-source-tables-are-updated]] — trang gốc có link tới trang *Trigger jobs when source tables are updated*
- [[dbx-trigger-jobs-when-new-files-arrive]] — trang gốc có link tới trang *Trigger jobs when new files arrive*
- [[dbx-run-jobs-continuously]] — trang gốc có link tới trang *Run jobs continuously*
- [[dbx-configure-and-edit-lakeflow-jobs]] — trang gốc có link tới trang *Configure and edit Lakeflow Jobs*
- [[dbx-troubleshoot-and-repair-job-failures]] — trang gốc có link tới trang *Troubleshoot and repair job failures*
- [[dbx-declarative-automation-bundles-resources]] — trang gốc có link tới trang *Declarative Automation Bundles resources*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-automate-jobs-with-schedules-and-triggers]] (silver) — https://docs.databricks.com/aws/en/jobs/triggers
