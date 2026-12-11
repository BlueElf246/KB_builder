---
doc_id: dbxdoc-use-task-values-to-pass-information-between-tasks
title: "Use task values to pass information between tasks"
bronze: "bronze/databricks-docs-de-associate/Use task values to pass information between tasks.md"
bronze_sha1: 27556fc9b0fe
source_url: https://docs.databricks.com/aws/en/jobs/task-values
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Use task values to pass information between tasks

Trang tài liệu chính thức Databricks (AWS). Use task values in Lakeflow Jobs to pass arbitrary values between tasks with the Databricks Utilities taskValues subutility. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Control flow: retry, task điều kiện (branching, looping)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | *Task values refer to the Databricks Utilities taskValues subutility, which lets you pass arbitrary values between tasks in a Databricks job. | [[dbx-use-task-values-to-pass-information-between-tasks#Giới thiệu]] |
| s1 | Set task values | L20-61 | prose, code:python×3 | Set task values in Python notebooks using dbutils.jobs.taskValues.set(). Contains code python×3. | [[dbx-use-task-values-to-pass-information-between-tasks#Set task values]] |
| s2 | Reference task values | L62-69 | prose | Databricks recommends referencing task values as task parameters configured using the dynamic value reference pattern {{tasks.<task_name>.values.<value_name>}}. | [[dbx-use-task-values-to-pass-information-between-tasks#Reference task values]] |
| s3 | › Use dbutils.jobs.taskValues.get | L70-84 | prose, callout, code:python | The syntax dbutils.jobs.taskValues.get() requires specifying the upstream task name. Contains code python. | [[dbx-use-task-values-to-pass-information-between-tasks#Use dbutils.jobs.taskValues.get]] |
| s4 | › Read values from a For each task's iterations | L85-106 | prose, callout, code:python | A task that runs inside a For each task runs one time per iteration, and each iteration can set a task value with dbutils.jobs.taskValues.set() as in any task. Contains code python. | [[dbx-use-task-values-to-pass-information-between-tasks#Read values from a For each task's iterations]] |
| s5 | View task values | L107-110 | prose | The returned value of a task value for each run is displayed in the Output pane of the Task run details. | [[dbx-use-task-values-to-pass-information-between-tasks#View task values]] |
