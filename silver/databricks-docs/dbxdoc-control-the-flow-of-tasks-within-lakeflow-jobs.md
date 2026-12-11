---
doc_id: dbxdoc-control-the-flow-of-tasks-within-lakeflow-jobs
title: "Control the flow of tasks within Lakeflow Jobs"
bronze: "bronze/databricks-docs-de-associate/Control the flow of tasks within Lakeflow Jobs.md"
bronze_sha1: 74076aacaa4f
source_url: https://docs.databricks.com/aws/en/jobs/control-flow
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Control the flow of tasks within Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS). Control the flow of tasks within a Lakeflow Job with retries, conditional run-if and if/else tasks, For each loops, and disabled tasks. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Control flow: retry, task điều kiện (branching, looping)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Some jobs are a list of tasks that need to be completed. | [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs#Giới thiệu]] |
| s1 | Retries | L17-24 | prose | Retries specify how many times a particular task should be re-run if the task fails with an error message. | [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs#Retries]] |
| s2 | Run if conditional tasks | L25-37 | prose, list | You can use the Run if task type to specify conditionals for later tasks based on the outcome of other tasks. | [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs#Run if conditional tasks]] |
| s3 | If/else conditional tasks | L38-58 | prose, list | You can use the If/else task type to specify conditionals based on some value. | [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs#If/else conditional tasks]] |
| s4 | For each tasks | L59-66 | prose | Use the For each task to run another task in a loop, passing a different set of parameters to each iteration of the task. | [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs#For each tasks]] |
| s5 | Disabled tasks | L67-72 | prose | Disable a task to skip it at run time without removing it from the job. | [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs#Disabled tasks]] |
