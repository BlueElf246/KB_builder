---
doc_id: dbxdoc-trigger-jobs-when-new-files-arrive
title: "Trigger jobs when new files arrive"
bronze: "bronze/databricks-docs-de-associate/Trigger jobs when new files arrive.md"
bronze_sha1: 51eb1cc7a5b1
source_url: https://docs.databricks.com/aws/en/jobs/file-arrival-triggers
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Trigger jobs when new files arrive

Trang tài liệu chính thức Databricks (AWS). Trigger a Lakeflow Job run when new files arrive in a Unity Catalog external location or volume, useful when data arrives on an irregular schedule. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Lập lịch với trigger: scheduled, file arrival, table update" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | You can use *file arrival triggers* to trigger a run of your job when new files arrive in an external location such as Amazon S3, Azure storage, or Google Cloud Storage. | [[dbx-trigger-jobs-when-new-files-arrive#Giới thiệu]] |
| s1 | How file arrival triggers work | L15-35 | prose, code:text×2 | File arrival triggers make a best effort to check for new files every minute, although this can be affected by the performance of the underlying cloud storage. Contains code text×2. | [[dbx-trigger-jobs-when-new-files-arrive#How file arrival triggers work]] |
| s2 | › File arrival triggers with file events | L36-43 | prose | For optimal performance, the external location should be enabled for file events. | [[dbx-trigger-jobs-when-new-files-arrive#File arrival triggers with file events]] |
| s3 | Requirements | L44-52 | prose, list | The following are required to use file arrival triggers: The workspace must have Unity Catalog enabled. | [[dbx-trigger-jobs-when-new-files-arrive#Requirements]] |
| s4 | Add a file arrival trigger | L53-70 | prose, list | To add a file arrival trigger to a job: In your Databricks workspace's sidebar, click Jobs & Pipelines. | [[dbx-trigger-jobs-when-new-files-arrive#Add a file arrival trigger]] |
| s5 | Control how often runs are triggered | L71-79 | prose, list | Two advanced options on a file arrival trigger control how file arrivals translate into job runs. | [[dbx-trigger-jobs-when-new-files-arrive#Control how often runs are triggered]] |
| s6 | › Run at most every 15 minutes | L80-87 | prose, list | To create runs as files arrive, but no more frequently than every 15 minutes, set the following advanced option: Minimum time between triggers in seconds: 900; After each run completes, the trigger waits 900 seconds… | [[dbx-trigger-jobs-when-new-files-arrive#Run at most every 15 minutes]] |
| s7 | › Wait for a complete batch to arrive | L88-95 | prose, list | When files arrive in batches and you want to process each batch in a single run, set Wait after last change in seconds to a value shorter than the gap between batches but longer than the gap between files within a batch. | [[dbx-trigger-jobs-when-new-files-arrive#Wait for a complete batch to arrive]] |
| s8 | › Cap frequency and wait for complete batches | L96-104 | prose, list | You can combine both options when you want to cap how often runs are created and also avoid starting a run in the middle of a batch. | [[dbx-trigger-jobs-when-new-files-arrive#Cap frequency and wait for complete batches]] |
| s9 | Discover and process files on arrival | L105-154 | prose, code:python×2 | To process files that triggered file arrival triggers, you can use Auto Loader. Contains code python×2. | [[dbx-trigger-jobs-when-new-files-arrive#Discover and process files on arrival]] |
| s10 | Receive notifications of failed file arrival triggers | L155-158 | prose | To be notified if a file arrival trigger fails to evaluate, configure email or system destination notifications on job failure. | [[dbx-trigger-jobs-when-new-files-arrive#Receive notifications of failed file arrival triggers]] |
| s11 | Limitations | L159-174 | prose, list | Only new files trigger runs. | [[dbx-trigger-jobs-when-new-files-arrive#Limitations]] |
| s12 | › File arrival triggers on non-existent paths in S3 and GCS external locations | L175-180 | prose | When the configured directory does not exist or is deleted from Amazon S3 or Google Cloud Storage, file arrival triggers continue to be evaluated with no error. | [[dbx-trigger-jobs-when-new-files-arrive#File arrival triggers on non-existent paths in S3 and GCS external locations]] |
