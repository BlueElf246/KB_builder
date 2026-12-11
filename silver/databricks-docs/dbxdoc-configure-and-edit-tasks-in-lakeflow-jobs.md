---
doc_id: dbxdoc-configure-and-edit-tasks-in-lakeflow-jobs
title: "Configure and edit tasks in Lakeflow Jobs"
bronze: "bronze/databricks-docs-de-associate/Configure and edit tasks in Lakeflow Jobs.md"
bronze_sha1: f6ef82545dfa
source_url: https://docs.databricks.com/aws/en/jobs/configure-task
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Configure and edit tasks in Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS). Create, configure, and edit tasks in a Lakeflow Job in the workspace UI, including task types, retries, and run-duration thresholds. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-24 | prose, list | Create, configure, and edit tasks in a Lakeflow Job using the Jobs & Pipelines workspace UI. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Giới thiệu]] |
| s1 | Create or configure a task | L25-37 | prose, list | To edit an existing task or add a new task with the workspace UI, select an existing job using the following steps: In your Databricks workspace's sidebar, click Jobs & Pipelines. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Create or configure a task]] |
| s2 | Types of tasks | L38-64 | prose, list | Configuration options and instructions vary by task. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Types of tasks]] |
| s3 | Clone a task | L65-74 | prose, list | Clone tasks to copy all the configurations of an existing task, including upstream dependencies. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Clone a task]] |
| s4 | Disable a task | L75-95 | prose, list | Disable a task to skip it at run time without removing it from the job. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Disable a task]] |
| s5 | Delete a task | L96-104 | prose, list | To delete a task, do the following: Select the task in the task graph. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Delete a task]] |
| s6 | Copy a task path | L105-112 | prose, list | Certain task types, for example, notebook tasks, allow you to copy the path to the task source code: Click the Tasks tab. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Copy a task path]] |
| s7 | Advanced task settings | L113-119 | prose, callout | The following advanced settings control retries for failed tasks and timeout policies for unresponsive tasks. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Advanced task settings]] |
| s8 | › Set a retry policy | L120-134 | prose, callout | The default setting for task retries depends on the job configuration. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Set a retry policy]] |
| s9 | › Configure thresholds for task run duration or streaming backlog metrics | L135-150 | prose, callout | Streaming observability for Lakeflow Jobs is in Public Preview. | [[dbx-configure-and-edit-tasks-in-lakeflow-jobs#Configure thresholds for task run duration or streaming backlog metrics]] |
