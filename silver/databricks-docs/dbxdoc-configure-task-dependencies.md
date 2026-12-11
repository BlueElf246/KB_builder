---
doc_id: dbxdoc-configure-task-dependencies
title: "Configure task dependencies"
bronze: "bronze/databricks-docs-de-associate/Configure task dependencies.md"
bronze_sha1: 554c24141a6e
source_url: https://docs.databricks.com/aws/en/jobs/run-if
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Configure task dependencies

Trang tài liệu chính thức Databricks (AWS). Configure task dependencies in a Lakeflow Job and run a task conditionally based on the success, failure, or completion of its dependencies. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Control flow: retry, task điều kiện (branching, looping)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-27 | prose, list, callout | The Run if dependencies field allows you to add control flow logic to tasks based on other tasks' success, failure, or completion. | [[dbx-configure-task-dependencies#Giới thiệu]] |
| s1 | Add a Run if condition to a task | L28-38 | prose, list | If you have a task selected in the graph when you create a new task, your new task has a dependency configured on this task by default. | [[dbx-configure-task-dependencies#Add a Run if condition to a task]] |
| s2 | Run if condition options | L39-57 | prose, list, callout | You can add the following Run if conditions to a task: All succeeded: All dependencies have run and succeeded. | [[dbx-configure-task-dependencies#Run if condition options]] |
| s3 | Example job with task dependencies | L58-73 | prose, list, image | Configuring task dependencies creates a Directed Acyclic Graph (DAG) of task execution, a common way of representing execution order in job schedulers. | [[dbx-configure-task-dependencies#Example job with task dependencies]] |
