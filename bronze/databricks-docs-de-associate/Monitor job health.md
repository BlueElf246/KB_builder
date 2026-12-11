---
title: "Monitor job health"
source: "https://docs.databricks.com/aws/en/jobs/jobs-health"
author:
published: 2026-11-25
created: 2026-11-30
description: "Learn how to use the Lakeflow Jobs health score to identify, understand, and debug problematic jobs in Databricks."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
Lakeflow Jobs health is a single, roll-up score that helps you identify jobs that need attention without checking multiple signals in different places. The health score combines run status, failure rate, user-defined warnings, automated warnings, and (optionally) data quality signals into one indicator on the **Jobs & Pipelines** list and the job page.

Use job health to:

- Filter the **Jobs & Pipelines** list to surface degraded jobs.
- Read a job's health summary to understand why it is degraded.
- Trigger Genie Code to help debug the issue.
- Enable [data quality monitoring](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/) so the health score reflects table-level completeness and freshness.

## How job health works

The job health score reflects the most severe status across all health criteria. The statuses, from most to least severe, are:

1. **Unhealthy**: At least one criterion is unhealthy.
2. **Warning**: At least one criterion is in a warning state, and no criterion is unhealthy.
3. **Healthy**: No criteria are flagged.

Job health is only shown for jobs with recent runs. If a job has not run in approximately the last two months, the health column is blank. Job health does not apply to pipelines, so the column is also blank for pipelines.

### Health criteria

The following criteria are evaluated at the end of each run or, for data quality signals, asynchronously after the run completes:

| Category | Criterion | Status when triggered | Description |
| --- | --- | --- | --- |
| Job failures | Last run status | Unhealthy | The last run failed after all retries. |
| Job failures | Failure rate | Warning | More than 50% of the last 25 runs failed. |
| User-defined warning | Metric threshold | Warning | A user-configured threshold for run duration or streaming backlog is exceeded. |
| Automated warning | Outdated DBR | Warning | The job runs on a Databricks Runtime version that is approaching [end-of-life](https://docs.databricks.com/aws/en/release-notes/runtime/databricks-runtime-ver). |
| Automated warning | Duration anomaly | Warning | Run duration is more than two standard deviations from the mean of the last 25 successful runs. Requires at least three successful runs. |
| Data quality | Data quality | Unhealthy | Aggregates table-level completeness and freshness from [anomaly detection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/anomaly-detection/) in data quality monitoring. The worst available table-level indicator is shown. Data profiling signals are not included. |

Data quality is only evaluated when monitoring is enabled at the schema level. See [Enable data quality monitoring for a job](#enable-data-quality-monitoring).

## Identify problematic jobs

To find jobs that need attention, use the **Health** filter on the **Jobs & Pipelines** list.

1. In the sidebar, click **Workflows icon.** **Jobs & Pipelines**.
2. Use the **Health** filter to select **Unhealthy**, **Warning**, or both.

The **Health** column appears to the left of the recent runs column. Jobs that are unhealthy or in a warning state are surfaced at the top of the filtered list, so you can prioritize what to investigate first.

> [!note]
> Jobs that have not run recently and pipelines have a blank **Health** column and are excluded from the **Health** filter results.

## Understand a job's health at a glance

Open a job from the **Jobs & Pipelines** list to see its health summary. The summary shows which criteria are flagged, how long the job has been in its current state, and a short explanation for each degraded criterion.

- If the job is **Unhealthy** or in **Warning**, the health section is expanded by default.
- If the job is **Healthy**, the section is collapsed. Expand it to see the criteria that were evaluated.

Each degraded criterion can be expanded to view more details and, where relevant, provides cross-links to other parts of the product (for example, the runs list for failure rate, or the data quality monitoring page for a flagged table) so you can drill into the underlying signal.

## Debug a problematic job with Genie Code

From the health summary, you can hand off to Genie Code to investigate the degraded job.

Click **Diagnose** to open a chat where you can ask Genie Code to investigate and apply fixes. It reads the health summary, produces an explanation of why the job is degraded, and lets you continue the conversation to dig deeper or apply targeted changes after confirmation.

Genie Code uses the health score as its entry point and then queries job-related and data quality-related information to root cause the issue. For more on the underlying capabilities, see [Genie Code](https://docs.databricks.com/aws/en/genie-code/). This page only describes how to launch Genie Code from the health summary.

## Enable data quality monitoring for a job

Data quality is only included in the health score if monitoring is enabled for the schemas the job writes to. Enable monitoring from the job page:

1. Open the job from the **Jobs & Pipelines** list.
2. In the sidebar, select **Job Health Configuration**.
3. In the **Data quality monitoring** section, click **Enable monitoring**.
4. Review the list of schemas the job writes to, ranked by the number of tables in each schema.
5. Confirm the selection and click **Enable monitoring**.

After monitoring is enabled, data quality signals appear in the job's health summary once the first quality evaluation completes. The health status updates whenever new data quality results become available.

> [!note]
> Data quality signals are not evaluated in real time. There can be a delay between when a job run completes and when its data quality results appear in the health summary. The scan frequency is determined by anomaly detection. For details, see [Anomaly detection](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/anomaly-detection/).

> [!note]
> Data quality is configured at the schema level.

## Health for continuous jobs

Jobs that use a **Continuous** trigger keep an always-active run. Health is evaluated when a run completes, but a continuous job's run is designed to never complete. As a result, after a run fails and is replaced by a new run, the job's health is not evaluated again, and its status stays **Unhealthy** while the new run is active. See [Run jobs continuously](https://docs.databricks.com/aws/en/jobs/continuous).

To confirm whether a continuous job is running successfully, check its recent runs on the job page instead of relying on the health status.

## Limitations

- After a failed run, a continuous job stays **Unhealthy** while the new run is active. See [Health for continuous jobs](#continuous-jobs).
- Pipelines are not supported and have a blank health status.
- Health configuration options (for example, excluding specific criteria) are not available. To submit feedback on noisy criteria, click **Send feedback** on the job page.
- You cannot manually override a job's health status.
- The health score is not persisted in system tables.
- Health is evaluated at the end of each job run. If a scheduled run is missed (the job does not run), the health status does not update until the job runs again, even if data quality monitoring detects an anomaly in the meantime.

## Additional resources

- [Monitor Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/monitor)
- [Configure and edit Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-job)
- [Jobs system table reference](https://docs.databricks.com/aws/en/admin/system-tables/jobs)
