---
doc_id: dbxdoc-monitor-lakeflow-jobs
title: "Monitor Lakeflow Jobs"
bronze: "bronze/databricks-docs-de-associate/Monitor Lakeflow Jobs.md"
bronze_sha1: 2d632e77ce3b
source_url: https://docs.databricks.com/aws/en/jobs/monitor
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Monitor Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS). Monitor Lakeflow Jobs in the Databricks UI: view jobs and runs, inspect run details and run status, view task run history, and export run results. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Run history Lakeflow Jobs, so với baseline" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | The Databricks UI lets you view the jobs you have access to, browse a history of runs for each job, and inspect the details of individual job runs. | [[dbx-monitor-lakeflow-jobs#Giới thiệu]] |
| s1 | View jobs and pipelines | L19-41 | prose, list, callout, image | To view the list of jobs you have access to, click Workflows icon. | [[dbx-monitor-lakeflow-jobs#View jobs and pipelines]] |
| s2 | View recent runs across all jobs and pipelines | L42-70 | prose, list, callout, image | You can view a list of running and recently completed runs for all jobs and pipelines in a workspace that are accessible by you, including runs started by external orchestration tools such as Apache Airflow or Azure… | [[dbx-monitor-lakeflow-jobs#View recent runs across all jobs and pipelines]] |
| s3 | › Finished runs count graph | L71-86 | prose, callout, image | The Finished runs count graph shows the number of runs completed in the last 48 hours. | [[dbx-monitor-lakeflow-jobs#Finished runs count graph]] |
| s4 | › Runs list | L87-112 | prose, list, image | The Runs tab also includes a table of job and pipeline runs from the last 60 days. | [[dbx-monitor-lakeflow-jobs#Runs list]] |
| s5 | View runs for a single job | L113-154 | prose, list, image | You can view a list of currently running and recently completed runs for a job that you have access to, including runs started by external orchestration tools such as Apache Airflow or Azure Data Factory. | [[dbx-monitor-lakeflow-jobs#View runs for a single job]] |
| s6 | View job run details | L155-162 | prose | The job run details page contains job output and links to logs, including information about the success or failure of each task in the job run. | [[dbx-monitor-lakeflow-jobs#View job run details]] |
| s7 | › Graph view | L163-176 | prose, list, image | The Graph view shows the tasks in the job run and their dependencies as a directed acyclic graph (DAG). | [[dbx-monitor-lakeflow-jobs#Graph view]] |
| s8 | › Timeline view | L177-185 | prose, image | Jobs have a timeline view to identify tasks that are taking a long time to complete, understand dependencies and overlap to help debug and optimize these jobs. | [[dbx-monitor-lakeflow-jobs#Timeline view]] |
| s9 | › List view | L186-200 | prose, image | By default, the list view shows the status, name, type, resource, duration, and dependencies. | [[dbx-monitor-lakeflow-jobs#List view]] |
| s10 | How Databricks determines job run status | L201-213 | prose, list | Databricks determines whether a job run was successful based on the outcome of the job's *leaf tasks*. | [[dbx-monitor-lakeflow-jobs#How Databricks determines job run status]] |
| s11 | View job performance metrics | L214-217 | prose | Streaming task metrics and serverless query performance metrics are documented with the other job performance tools. | [[dbx-monitor-lakeflow-jobs#View job performance metrics]] |
| s12 | View task run history | L218-224 | prose, list | To view the run history of a task, including successful and unsuccessful runs: Click a task on the Job run details page. | [[dbx-monitor-lakeflow-jobs#View task run history]] |
| s13 | View task run history for a For each task | L225-235 | prose, image | Accessing the run history of a For each task is the same as for a standard Lakeflow Jobs task. | [[dbx-monitor-lakeflow-jobs#View task run history for a For each task]] |
| s14 | View lineage information for a job | L236-239 | prose | If Unity Catalog is enabled in your workspace, you can view lineage information for any Unity Catalog tables in your workflow. | [[dbx-monitor-lakeflow-jobs#View lineage information for a job]] |
| s15 | View and run a job created with Declarative Automation Bundles | L240-247 | prose | You can use the Lakeflow Jobs UI to view and run jobs deployed by Declarative Automation Bundles. | [[dbx-monitor-lakeflow-jobs#View and run a job created with Declarative Automation Bundles]] |
| s16 | Export job run results | L248-251 | prose | You can export notebook run results and job run logs for all job types. | [[dbx-monitor-lakeflow-jobs#Export job run results]] |
| s17 | › Export notebook run results | L252-269 | prose, list, callout | You can persist job runs by exporting their results. | [[dbx-monitor-lakeflow-jobs#Export notebook run results]] |
| s18 | › Export job run logs | L270-273 | prose | You can export the logs for your job run. | [[dbx-monitor-lakeflow-jobs#Export job run logs]] |
