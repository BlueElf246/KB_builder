---
doc_id: dbxdoc-pipeline-task-for-jobs
title: "Pipeline task for jobs"
bronze: "bronze/databricks-docs-de-associate/Pipeline task for jobs.md"
bronze_sha1: 3c140eebce22
source_url: https://docs.databricks.com/aws/en/jobs/tasks/pipeline
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Pipeline task for jobs

Trang tài liệu chính thức Databricks (AWS). Configure a pipeline task in a Lakeflow Job to run a pipeline as part of a workflow, on a schedule, or continuously with a job. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, list | Lakeflow Jobs provides a procedural approach to defining relationships between *tasks*. | [[dbx-pipeline-task-for-jobs#Giới thiệu]] |
| s1 | Configure a pipeline task with the Jobs UI | L22-38 | prose, list, callout | Lakeflow pipelines manage all configurations for source code and compute in the pipeline definition. | [[dbx-pipeline-task-for-jobs#Configure a pipeline task with the Jobs UI]] |
| s2 | › Streaming backlog alerts and pipeline tasks | L39-45 | prose, list | Streaming backlog metric thresholds and notifications aren't supported for pipeline tasks. | [[dbx-pipeline-task-for-jobs#Streaming backlog alerts and pipeline tasks]] |
| s3 | Run a pipeline continuously with a continuous job | L46-57 | prose | When a continuous job contains a pipeline task, the job runs the pipeline continuously. | [[dbx-pipeline-task-for-jobs#Run a pipeline continuously with a continuous job]] |
| s4 | › Define a continuous pipeline job in Declarative Automation Bundles | L58-89 | prose, code:yaml | The following Declarative Automation Bundles example defines a continuous job that runs a pipeline as a task. Contains code yaml. | [[dbx-pipeline-task-for-jobs#Define a continuous pipeline job in Declarative Automation Bundles]] |
| s5 | Database Table Sync pipeline | L90-97 | prose | The Database Table Sync pipeline task is a pipeline task that runs the pipeline maintaining a Lakebase synced table. | [[dbx-pipeline-task-for-jobs#Database Table Sync pipeline]] |
| s6 | Ingestion pipeline | L98-103 | prose | The Ingestion pipeline task is a pipeline task that runs an ingestion pipeline. | [[dbx-pipeline-task-for-jobs#Ingestion pipeline]] |
| s7 | Parameters | L104-109 | prose | You can access job or task parameters in your pipeline task using dynamic value references. | [[dbx-pipeline-task-for-jobs#Parameters]] |
| s8 | Concurrency limits with pipeline tasks | L110-118 | prose, list | A pipeline can only run one update at a time. | [[dbx-pipeline-task-for-jobs#Concurrency limits with pipeline tasks]] |
| s9 | Schedule a pipeline with the pipeline UI | L119-143 | prose, list, callout | Adding a schedule to a pipeline creates a job with a single pipeline task. | [[dbx-pipeline-task-for-jobs#Schedule a pipeline with the pipeline UI]] |
| s10 | Add a schedule to a materialized view or streaming table in Databricks SQL | L144-154 | prose, list | Materialized views and streaming tables defined in Databricks SQL support time-based scheduling specified in CREATE or ALTER commands. | [[dbx-pipeline-task-for-jobs#Add a schedule to a materialized view or streaming table in Databricks SQL]] |
| s11 | Additional resources | L155-160 | list | Pipeline task: Define a pipeline task as code with Declarative Automation Bundles. | [[dbx-pipeline-task-for-jobs#Additional resources]] |
