---
doc_id: dbxdoc-configure-and-edit-lakeflow-jobs
title: "Configure and edit Lakeflow Jobs"
bronze: "bronze/databricks-docs-de-associate/Configure and edit Lakeflow Jobs.md"
bronze_sha1: 9876f1120492
source_url: https://docs.databricks.com/aws/en/jobs/configure-job
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Configure and edit Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS). Create, configure, and edit Lakeflow Jobs in the workspace UI: set schedules and triggers, control flow, parameters, tags, compute, and concurrency. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-22 | prose, list, callout | You can create and run a job using the Jobs UI, or developer tools such as the Databricks CLI or the REST API. | [[dbx-configure-and-edit-lakeflow-jobs#Giới thiệu]] |
| s1 | Minimum configuration for a job | L23-31 | prose, list | All jobs on Databricks require the following: A task that contains logic to be run, such as a Databricks notebook. | [[dbx-configure-and-edit-lakeflow-jobs#Minimum configuration for a job]] |
| s2 | Create a new job | L32-55 | prose, list, callout | This section describes the steps to create a new job with a notebook task and schedule with the workspace UI. | [[dbx-configure-and-edit-lakeflow-jobs#Create a new job]] |
| s3 | Schedule a job | L56-59 | prose | You can decide when your job is run. | [[dbx-configure-and-edit-lakeflow-jobs#Schedule a job]] |
| s4 | Control the flow of tasks within the job | L60-63 | prose | When configuring multiple tasks in jobs, you can use specialized tasks to control how the tasks run. | [[dbx-configure-and-edit-lakeflow-jobs#Control the flow of tasks within the job]] |
| s5 | Select a job to edit in the workspace | L64-81 | prose, list, callout | To edit an existing job with the workspace UI, do the following: In your Databricks workspace's sidebar, click Jobs & Pipelines. | [[dbx-configure-and-edit-lakeflow-jobs#Select a job to edit in the workspace]] |
| s6 | Edit job settings | L82-85 | prose | The side pane contains the Job details. | [[dbx-configure-and-edit-lakeflow-jobs#Edit job settings]] |
| s7 | Add parameters for all job tasks | L86-89 | prose | Parameters configured at the job level are passed to the job's tasks that accept key-value parameters, including Python wheel files configured to accept keyword arguments. | [[dbx-configure-and-edit-lakeflow-jobs#Add parameters for all job tasks]] |
| s8 | Add tags to a job | L90-100 | prose, callout | To add labels or key-value attributes to your job, you can add *tags* when you edit the job. | [[dbx-configure-and-edit-lakeflow-jobs#Add tags to a job]] |
| s9 | Use Git with jobs | L101-104 | prose | You can configure job tasks to check out source code directly from a remote Git repository. | [[dbx-configure-and-edit-lakeflow-jobs#Use Git with jobs]] |
| s10 | Add a serverless usage policy to a job | L105-111 | prose, callout | This feature is in Public Preview. | [[dbx-configure-and-edit-lakeflow-jobs#Add a serverless usage policy to a job]] |
| s11 | Rename, clone, or delete a job | L112-124 | prose, list | To rename a job, go to the Jobs UI, click the job name, and enter a new name. | [[dbx-configure-and-edit-lakeflow-jobs#Rename, clone, or delete a job]] |
| s12 | › Delete a job | L125-128 | prose | To delete a job, go to the job page, click Kebab menu icon. | [[dbx-configure-and-edit-lakeflow-jobs#Delete a job]] |
| s13 | Configure thresholds for job run duration or streaming backlog metrics | L129-146 | prose, callout | Streaming observability for Lakeflow Jobs is in Public Preview. | [[dbx-configure-and-edit-lakeflow-jobs#Configure thresholds for job run duration or streaming backlog metrics]] |
| s14 | Enable queueing of job runs | L147-163 | prose, list, callout | Queueing is enabled by default for jobs created through the UI after April 15, 2024. | [[dbx-configure-and-edit-lakeflow-jobs#Enable queueing of job runs]] |
| s15 | Configure maximum concurrent runs | L164-173 | prose | By default, the maximum concurrent runs for all new jobs is 1. | [[dbx-configure-and-edit-lakeflow-jobs#Configure maximum concurrent runs]] |
