---
doc_id: dbxdoc-automate-jobs-with-schedules-and-triggers
title: "Automate jobs with schedules and triggers"
bronze: "bronze/databricks-docs-de-associate/Automate jobs with schedules and triggers.md"
bronze_sha1: b73ef9505f50
source_url: https://docs.databricks.com/aws/en/jobs/triggers
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Automate jobs with schedules and triggers

Trang tài liệu chính thức Databricks (AWS). Configure Lakeflow Jobs triggers to run on a schedule, when upstream jobs complete, when files arrive, or when tables and models update. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Lập lịch với trigger: scheduled, file arrival, table update" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-23 | prose, list | Configure Lakeflow Jobs to trigger automatically in any of the following situations: On a time-based schedule; On the update of source tables; On the arrival of files to a Unity Catalog storage location; On the… | [[dbx-automate-jobs-with-schedules-and-triggers#Giới thiệu]] |
| s1 | Job schedules and triggers | L24-39 | prose, table | To start a run only when your data is ready, you can add a SQL condition to scheduled, table update, file arrival, model update, and job completion triggers (Beta). Contains table columns Trigger type, Behavior. | [[dbx-automate-jobs-with-schedules-and-triggers#Job schedules and triggers]] |
| s2 | Configure a trigger on a job | L40-50 | prose, list, callout | Open the job that you want to configure a trigger on. | [[dbx-automate-jobs-with-schedules-and-triggers#Configure a trigger on a job]] |
| s3 | Use AI trigger recommendations | L51-67 | prose, list | If a job has no trigger, the Schedules & Triggers section can recommend up to two triggers. | [[dbx-automate-jobs-with-schedules-and-triggers#Use AI trigger recommendations]] |
| s4 | Add multiple triggers to a job | L68-82 | prose, callout | Support for multiple triggers in Lakeflow Jobs is in Beta. | [[dbx-automate-jobs-with-schedules-and-triggers#Add multiple triggers to a job]] |
| s5 | Manage existing triggers | L83-95 | prose, list, callout | To edit, pause, resume, or remove a trigger, use the Schedules & Triggers section of the Job details pane. | [[dbx-automate-jobs-with-schedules-and-triggers#Manage existing triggers]] |
| s6 | Limitations | L96-101 | prose, list | The following limits apply to job triggers: A workspace can have up to 12,000 active triggers across all jobs and trigger types. | [[dbx-automate-jobs-with-schedules-and-triggers#Limitations]] |
