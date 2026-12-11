---
doc_id: dbxdoc-diagnose-lakeflow-jobs-performance
title: "Diagnose Lakeflow Jobs performance"
bronze: "bronze/databricks-docs-de-associate/Diagnose Lakeflow Jobs performance.md"
bronze_sha1: c27b6abfec42
source_url: https://docs.databricks.com/aws/en/jobs/diagnose-job-performance
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Diagnose Lakeflow Jobs performance

Trang tài liệu chính thức Databricks (AWS). Diagnose and reduce Lakeflow Jobs run time using the run breakdown, streaming task metrics, and serverless query performance metrics. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Run history Lakeflow Jobs, so với baseline" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | When a job or task takes longer than expected, use the Jobs UI to understand where time is spent and what you can do to reduce it. | [[dbx-diagnose-lakeflow-jobs-performance#Giới thiệu]] |
| s1 | View the run breakdown by phase | L15-33 | prose, list, callout, image | The run breakdown shows where a job or task run spends time. | [[dbx-diagnose-lakeflow-jobs-performance#View the run breakdown by phase]] |
| s2 | › Queued phase | L34-47 | prose, list | Your job or task is waiting to start because of concurrency limits. | [[dbx-diagnose-lakeflow-jobs-performance#Queued phase]] |
| s3 | › Waiting for resources phase | L48-56 | prose, table | Your job or task is waiting for compute to become available before it can start running. Contains table columns Compute type, Possible causes, What you can do. | [[dbx-diagnose-lakeflow-jobs-performance#Waiting for resources phase]] |
| s4 | › Library installation phase | L57-65 | prose, table | Your job is spending time installing libraries before it begins running. Contains table columns Compute type, Possible causes, What you can do. | [[dbx-diagnose-lakeflow-jobs-performance#Library installation phase]] |
| s5 | › Running phase | L66-83 | prose, list | A run can take longer than expected for many reasons. | [[dbx-diagnose-lakeflow-jobs-performance#Running phase]] |
| s6 | View metrics for streaming tasks | L84-111 | prose, list, table, callout | Streaming observability for Lakeflow Jobs is in Public Preview. Contains table columns source, backlog bytes, backlog records, backlog seconds, backlog files. | [[dbx-diagnose-lakeflow-jobs-performance#View metrics for streaming tasks]] |
| s7 | › Streaming observability limitations | L112-118 | list | Databricks updates metrics every minute unless a run has more than four streams. | [[dbx-diagnose-lakeflow-jobs-performance#Streaming observability limitations]] |
| s8 | View query performance metrics for serverless jobs | L119-174 | prose, list, table, callout, image | When you run a serverless job, Databricks surfaces selected Query Profile metrics and performance insights directly in the job run UI, so you can identify performance issues without opening a separate query profile… Contains table columns Where it appears, What you see. | [[dbx-diagnose-lakeflow-jobs-performance#View query performance metrics for serverless jobs]] |
| s9 | › Query performance metrics limitations | L175-180 | list | These metrics and insights apply to serverless Lakeflow Jobs only. | [[dbx-diagnose-lakeflow-jobs-performance#Query performance metrics limitations]] |
