---
doc_id: dbxdoc-lakeflow-jobs
title: "Lakeflow Jobs"
bronze: "bronze/databricks-docs-de-associate/Lakeflow Jobs.md"
bronze_sha1: 2412af5bb225
source_url: https://docs.databricks.com/aws/en/jobs
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Lakeflow Jobs

Trang tài liệu chính thức Databricks (AWS). Lakeflow Jobs orchestrates data processing, machine learning, and analytics workflows on Databricks, with scheduling, triggers, and control flow. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Lakeflow Jobs is workflow automation for Databricks, providing orchestration for data processing workloads so that you can coordinate and run multiple tasks as part of a larger workflow. | [[dbx-lakeflow-jobs#Giới thiệu]] |
| s1 | What are jobs? | L15-20 | prose | In Databricks, a job is used to schedule and orchestrate tasks on Databricks in a workflow. | [[dbx-lakeflow-jobs#What are jobs?]] |
| s2 | › Example: Daily data processing and validation job | L21-37 | prose, list, image | The example below shows a job in Databricks. | [[dbx-lakeflow-jobs#Example: Daily data processing and validation job]] |
| s3 | Orchestration concepts | L38-58 | prose, list | There are three main concepts when using Lakeflow Jobs for orchestration in Databricks: jobs, tasks, and triggers. | [[dbx-lakeflow-jobs#Orchestration concepts]] |
| s4 | Monitoring and observability | L59-70 | prose | Jobs provide built-in support for monitoring and observability. | [[dbx-lakeflow-jobs#Monitoring and observability]] |
| s5 | Limitations | L71-80 | prose, list | The following limitations exist: A workspace is limited to 2000 concurrent task runs. | [[dbx-lakeflow-jobs#Limitations]] |
| s6 | Manage workflows programmatically | L81-94 | prose, list | Databricks has tools and APIs that allow you to schedule and orchestrate your workflows programmatically, including the following: Databricks CLI; Declarative Automation Bundles; Databricks extension for Visual… | [[dbx-lakeflow-jobs#Manage workflows programmatically]] |
