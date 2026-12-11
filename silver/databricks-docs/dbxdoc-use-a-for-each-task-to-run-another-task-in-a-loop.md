---
doc_id: dbxdoc-use-a-for-each-task-to-run-another-task-in-a-loop
title: "Use a For each task to run another task in a loop"
bronze: "bronze/databricks-docs-de-associate/Use a For each task to run another task in a loop.md"
bronze_sha1: 56e2a88ab308
source_url: https://docs.databricks.com/aws/en/jobs/tasks/for-each
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Use a For each task to run another task in a loop

Trang tài liệu chính thức Databricks (AWS). Run a Lakeflow Job task in a loop with the For each task, passing different parameters to each iteration and running iterations concurrently. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Control flow: retry, task điều kiện (branching, looping)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose | Use the For each task to run a nested task in a loop, passing a different set of parameters to each iteration of the task. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Giới thiệu]] |
| s1 | Add the For each task to a job | L21-40 | prose, list, image | You can add a For each task when you create a job or edit a task in an existing job. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Add the For each task to a job]] |
| s2 | Switch between the For each task and the nested task | L41-50 | prose, image | The For each task appears in the Jobs UI as a node with the nested task node inside the For each node. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Switch between the For each task and the nested task]] |
| s3 | Parameter types for the For each task | L51-57 | prose, callout | The For each task passes parameters to each iteration of the nested task. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Parameter types for the For each task]] |
| s4 | › A JSON formatted array of values | L58-69 | prose, list | When you create or edit a task, you can directly define an array of values for the nested task, using the Inputs text box. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#A JSON formatted array of values]] |
| s5 | › Task value references | L70-81 | prose | You can pass task values from a preceding task. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Task value references]] |
| s6 | › Job parameters | L82-87 | prose | You can also use job parameters as input. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Job parameters]] |
| s7 | Reference a For each task in downstream tasks | L88-94 | prose, callout | The For each task is the top-level task, and downstream tasks can specify it as a dependency. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Reference a For each task in downstream tasks]] |
| s8 | Run and monitor a job with a For each task | L95-100 | prose | Running a job with a For each task is identical to running any other job. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Run and monitor a job with a For each task]] |
| s9 | Tutorial | L101-104 | prose | To build a metadata-driven job using a SQL task and a For each task, see Use a control table to drive a For each job. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Tutorial]] |
| s10 | Additional resources | L105-110 | list | For each task: Define a For each task as code with Declarative Automation Bundles. | [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop#Additional resources]] |
