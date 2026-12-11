---
doc_id: dbxdoc-configure-compute-for-jobs
title: "Configure compute for jobs"
bronze: "bronze/databricks-docs-de-associate/Configure compute for jobs.md"
bronze_sha1: 12b28214cf2b
source_url: https://docs.databricks.com/aws/en/jobs/compute
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Configure compute for jobs

Trang tài liệu chính thức Databricks (AWS). Configure compute for Lakeflow Jobs: choose serverless or classic compute per task, share compute across tasks, and review or swap job compute. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-27 | prose, callout, image | Configure serverless or classic compute for the tasks in a Lakeflow Job, and choose the right type for each task. | [[dbx-configure-compute-for-jobs#Giới thiệu]] |
| s1 | Recommended compute for each task | L28-48 | prose, table, callout | The following table indicates the recommended and supported compute types for each task type. Contains table columns Task, Recommended compute, Supported compute. | [[dbx-configure-compute-for-jobs#Recommended compute for each task]] |
| s2 | Configure compute for jobs | L49-64 | prose, table | Classic jobs compute is configured directly from the Lakeflow Jobs UI, and these configurations are part of the job definition. Contains table columns Compute type, Details. | [[dbx-configure-compute-for-jobs#Configure compute for jobs]] |
| s3 | Share compute across tasks | L65-82 | prose, table | Configure tasks to use the same jobs compute resources to optimize resource usage with jobs that orchestrate multiple tasks. Contains table columns Single task, Shared across tasks. | [[dbx-configure-compute-for-jobs#Share compute across tasks]] |
| s4 | › Shared driver state across tasks | L83-95 | prose, list | When multiple tasks share a jobs compute resource, the tasks run on the same driver JVM. | [[dbx-configure-compute-for-jobs#Shared driver state across tasks]] |
| s5 | Review, configure, and swap jobs compute | L96-107 | prose | The Compute section in the Job details pane lists all compute configured for tasks in the current job. | [[dbx-configure-compute-for-jobs#Review, configure, and swap jobs compute]] |
| s6 | Additional resources | L108-111 | prose | For additional details on configuring Databricks classic jobs, see Configure classic compute for Lakeflow Jobs. | [[dbx-configure-compute-for-jobs#Additional resources]] |
