---
doc_id: dbxdoc-create-your-first-workflow-with-lakeflow-jobs
title: "Create your first workflow with Lakeflow Jobs"
bronze: "bronze/databricks-docs-de-associate/Create your first workflow with Lakeflow Jobs.md"
bronze_sha1: 422f30c3e062
source_url: https://docs.databricks.com/aws/en/jobs/jobs-quickstart
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Create your first workflow with Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS). Create your first Lakeflow Job: build two notebook tasks that read and process a sample dataset, then run the job and view the results. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose, list | Orchestrate tasks with Lakeflow Jobs to read and process a sample dataset. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Giới thiệu]] |
| s1 | Requirements | L21-30 | prose | If your workspace is Unity Catalog-enabled and Serverless Jobs is enabled, by default, the job runs on Serverless compute. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Requirements]] |
| s2 | Create notebooks | L31-34 | prose | The following steps create two notebooks to run in this workflow. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Create notebooks]] |
| s3 | › Retrieve and save data | L35-50 | prose, list, code:python | To create a notebook that reads the sample dataset and saves it to Unity Catalog: Click New Icon New in the sidebar, then click Notebook. Contains code python. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Retrieve and save data]] |
| s4 | › Read and display filtered data | L51-69 | prose, list, code:python | To create a notebook that filters and displays your data: Click New Icon New in the sidebar, then click Notebook. Contains code python. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Read and display filtered data]] |
| s5 | Create a job | L70-93 | prose, list | The job you are creating consists of two tasks. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Create a job]] |
| s6 | Run the job | L94-97 | prose | To run the job immediately, click Run Now Button in the upper right corner. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Run the job]] |
| s7 | View run details | L98-104 | prose, list, image | Click the Runs tab and click the link in the Start time column to open the run that you want to view. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#View run details]] |
| s8 | Run with different parameters | L105-112 | prose, list | To re-run the job and filter bookings for a different year: Click Blue Down Caret next to Run now and select Run now with different settings. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Run with different parameters]] |
| s9 | Additional resources | L113-119 | list | Configure job settings such as schedules, notifications, and parameters. | [[dbx-create-your-first-workflow-with-lakeflow-jobs#Additional resources]] |
