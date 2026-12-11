---
doc_id: dbxdoc-monitor-job-health
title: "Monitor job health"
bronze: "bronze/databricks-docs-de-associate/Monitor job health.md"
bronze_sha1: 1dd678bd4966
source_url: https://docs.databricks.com/aws/en/jobs/jobs-health
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Monitor job health

Trang tài liệu chính thức Databricks (AWS). Learn how to use the Lakeflow Jobs health score to identify, understand, and debug problematic jobs in Databricks. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Sức khoẻ pipeline trên Jobs UI: trạng thái, DAG, thời gian chạy, tỷ lệ lỗi" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, list | Lakeflow Jobs health is a single, roll-up score that helps you identify jobs that need attention without checking multiple signals in different places. | [[dbx-monitor-job-health#Giới thiệu]] |
| s1 | How job health works | L22-31 | prose, list | The job health score reflects the most severe status across all health criteria. | [[dbx-monitor-job-health#How job health works]] |
| s2 | › Health criteria | L32-46 | prose, table | The following criteria are evaluated at the end of each run or, for data quality signals, asynchronously after the run completes: Data quality is only evaluated when monitoring is enabled at the schema level. Contains table columns Category, Criterion, Status when triggered, Description. | [[dbx-monitor-job-health#Health criteria]] |
| s3 | Identify problematic jobs | L47-58 | prose, list, callout | To find jobs that need attention, use the Health filter on the Jobs & Pipelines list. | [[dbx-monitor-job-health#Identify problematic jobs]] |
| s4 | Understand a job's health at a glance | L59-67 | prose, list | Open a job from the Jobs & Pipelines list to see its health summary. | [[dbx-monitor-job-health#Understand a job's health at a glance]] |
| s5 | Debug a problematic job with Genie Code | L68-75 | prose | From the health summary, you can hand off to Genie Code to investigate the degraded job. | [[dbx-monitor-job-health#Debug a problematic job with Genie Code]] |
| s6 | Enable data quality monitoring for a job | L76-93 | prose, list, callout | Data quality is only included in the health score if monitoring is enabled for the schemas the job writes to. | [[dbx-monitor-job-health#Enable data quality monitoring for a job]] |
| s7 | Health for continuous jobs | L94-99 | prose | Jobs that use a Continuous trigger keep an always-active run. | [[dbx-monitor-job-health#Health for continuous jobs]] |
| s8 | Limitations | L100-108 | list | After a failed run, a continuous job stays Unhealthy while the new run is active. | [[dbx-monitor-job-health#Limitations]] |
| s9 | Additional resources | L109-114 | list | Monitor Lakeflow Jobs; Configure and edit Lakeflow Jobs; Jobs system table reference | [[dbx-monitor-job-health#Additional resources]] |
