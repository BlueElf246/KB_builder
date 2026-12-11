---
doc_id: dbxdoc-trigger-jobs-when-source-tables-are-updated
title: "Trigger jobs when source tables are updated"
bronze: "bronze/databricks-docs-de-associate/Trigger jobs when source tables are updated.md"
bronze_sha1: f6e75d876cc8
source_url: https://docs.databricks.com/aws/en/jobs/trigger-table-update
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Trigger jobs when source tables are updated

Trang tài liệu chính thức Databricks (AWS). Trigger a Lakeflow Job run when source tables are updated, so jobs run when new data is ready without a continuously running cluster. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Lập lịch với trigger: scheduled, file arrival, table update" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | You can use *table update triggers* to trigger a run of your job when source tables are updated. | [[dbx-trigger-jobs-when-source-tables-are-updated#Giới thiệu]] |
| s1 | How table update triggers work | L15-22 | prose | A table update trigger checks for table updates, and when a table is updated, the job is run. | [[dbx-trigger-jobs-when-source-tables-are-updated#How table update triggers work]] |
| s2 | Requirements | L23-32 | prose, list | The principal configured in the job's Run as field must have SELECT permissions on every object the trigger monitors, because the trigger reads each object's metadata and change history to detect updates. | [[dbx-trigger-jobs-when-source-tables-are-updated#Requirements]] |
| s3 | Add a table update trigger | L33-57 | prose, list, callout | To add a table update trigger to an existing job: In the left navigation of your workspace, click Jobs & Pipelines. | [[dbx-trigger-jobs-when-source-tables-are-updated#Add a table update trigger]] |
| s4 | Add a trigger to OpenSharing and system tables | L58-72 | prose, list | In addition to local tables, you can configure table update triggers to monitor data shared with your workspace through OpenSharing and system tables. | [[dbx-trigger-jobs-when-source-tables-are-updated#Add a trigger to OpenSharing and system tables]] |
| s5 | Table update triggers with file events | L73-84 | prose | For best performance and scalability, enable file events on the external location where the tables are stored. | [[dbx-trigger-jobs-when-source-tables-are-updated#Table update triggers with file events]] |
| s6 | Job parameters associated with table update triggers | L85-96 | prose, list | When you use table update triggers for a job, three new dynamic value references are available to use as parameter values in the job. | [[dbx-trigger-jobs-when-source-tables-are-updated#Job parameters associated with table update triggers]] |
| s7 | Receive notifications of failed table update triggers | L97-100 | prose | To be notified if a table update trigger fails to evaluate, configure email or system destination notifications on job failure. | [[dbx-trigger-jobs-when-source-tables-are-updated#Receive notifications of failed table update triggers]] |
| s8 | Limitations | L101-120 | prose, list | *Table update triggers have the following limitations: A trigger can monitor up to 25 tables. | [[dbx-trigger-jobs-when-source-tables-are-updated#Limitations]] |
| s9 | › How tables count toward the trigger limit | L121-129 | prose, list | The table limit applies to the physical tables that a trigger monitors, not to the number of objects you select: Each table, materialized view, or streaming table counts as one table. | [[dbx-trigger-jobs-when-source-tables-are-updated#How tables count toward the trigger limit]] |
