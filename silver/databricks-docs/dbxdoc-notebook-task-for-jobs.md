---
doc_id: dbxdoc-notebook-task-for-jobs
title: "Notebook task for jobs"
bronze: "bronze/databricks-docs-de-associate/Notebook task for jobs.md"
bronze_sha1: 40b8c566ee11
source_url: https://docs.databricks.com/aws/en/jobs/tasks/notebook
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Notebook task for jobs

Trang tài liệu chính thức Databricks (AWS). Configure a notebook task in a Lakeflow Job to run a Databricks notebook from the workspace or a Git provider. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Use the notebook task to deploy Databricks notebooks. | [[dbx-notebook-task-for-jobs#Giới thiệu]] |
| s1 | Requirements | L15-18 | list | Your notebook must be in a location accessible by the user configuring the job. | [[dbx-notebook-task-for-jobs#Requirements]] |
| s2 | Configure a notebook task | L19-30 | prose, list, callout | The jobs UI displays options dynamically based on other configured settings. | [[dbx-notebook-task-for-jobs#Configure a notebook task]] |
| s3 | Configure the source | L31-34 | prose | In the Source drop-down menu, select a location for the notebook using one of the following options. | [[dbx-notebook-task-for-jobs#Configure the source]] |
| s4 | › Workspace | L35-44 | prose, list, callout | Use Workspace to configure a notebook stored in the workspace by completing the following steps: Click the Path field. | [[dbx-notebook-task-for-jobs#Workspace]] |
| s5 | › Git provider | L45-60 | prose, callout | Use Git provider to configure a notebook in a remote Git repository. | [[dbx-notebook-task-for-jobs#Git provider]] |
| s6 | Configure compute and dependent libraries | L61-72 | prose, list, callout | You can select a SQL warehouse as the compute for a notebook task only when the notebook is written entirely in SQL and SQL is set as its default language. | [[dbx-notebook-task-for-jobs#Configure compute and dependent libraries]] |
| s7 | Finalize job configuration | L73-80 | prose, list | (Optional) Configure Parameters as key-value pairs that can be accessed in the notebook using dbutils.widgets. | [[dbx-notebook-task-for-jobs#Finalize job configuration]] |
| s8 | Visual data prep | L81-86 | prose | Select Visual data prep in the task Type drop-down menu to run a file that you built in Lakeflow Designer. | [[dbx-notebook-task-for-jobs#Visual data prep]] |
| s9 | Limitations | L87-92 | prose | Total notebook cell output (the combined output of all notebook cells) is subject to a 30MB size limit. | [[dbx-notebook-task-for-jobs#Limitations]] |
| s10 | Additional resources | L93-98 | list | Notebook task: Define a notebook task as code with Declarative Automation Bundles. | [[dbx-notebook-task-for-jobs#Additional resources]] |
