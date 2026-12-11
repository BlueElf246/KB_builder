---
doc_id: dbxdoc-sql-task-for-jobs
title: "SQL task for jobs"
bronze: "bronze/databricks-docs-de-associate/SQL task for jobs.md"
bronze_sha1: 90771c1db2b2
source_url: https://docs.databricks.com/aws/en/jobs/tasks/sql
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# SQL task for jobs

Trang tài liệu chính thức Databricks (AWS). Configure a SQL task in a Lakeflow Job to run a Databricks SQL query, alert, or SQL file on a serverless or pro SQL warehouse. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Use the SQL task type to configure a SQL query, alert, or SQL file. | [[dbx-sql-task-for-jobs#Giới thiệu]] |
| s1 | Requirements | L17-20 | list | You must have your SQL asset in a location accessible by the user configuring the job. | [[dbx-sql-task-for-jobs#Requirements]] |
| s2 | Configure a SQL task | L21-30 | prose, list, callout | The jobs UI displays options dynamically based on other configured settings. | [[dbx-sql-task-for-jobs#Configure a SQL task]] |
| s3 | Configure the SQL task type | L31-34 | prose | In the SQL task drop-down menu, select a SQL task type using one of the following options. | [[dbx-sql-task-for-jobs#Configure the SQL task type]] |
| s4 | › Query | L35-38 | prose | Select a SQL query to run against the specified SQL warehouse. | [[dbx-sql-task-for-jobs#Query]] |
| s5 | › Alert | L39-44 | prose | Select a SQL alert to evaluate using the specified SQL warehouse. | [[dbx-sql-task-for-jobs#Alert]] |
| s6 | › File | L45-52 | prose | Use File to run a .sql file using the specified SQL warehouse. | [[dbx-sql-task-for-jobs#File]] |
| s7 | › › Workspace | L53-62 | prose, list, callout | Use Workspace to configure a SQL file stored as a workspace file. | [[dbx-sql-task-for-jobs#Workspace]] |
| s8 | › › Git provider | L63-75 | prose, callout | Use Git provider to configure a SQL file stored in a remote Git repository. | [[dbx-sql-task-for-jobs#Git provider]] |
| s9 | Finalize job configuration | L76-83 | prose, list | (Optional) Configure Parameters as key-value pairs referenced in the configured SQL asset. | [[dbx-sql-task-for-jobs#Finalize job configuration]] |
| s10 | Additional resources | L84-89 | list | SQL task: Define a SQL task as code with Declarative Automation Bundles. | [[dbx-sql-task-for-jobs#Additional resources]] |
