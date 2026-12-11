---
doc_id: dbxdoc-run-jobs-continuously
title: "Run jobs continuously"
bronze: "bronze/databricks-docs-de-associate/Run jobs continuously.md"
bronze_sha1: 16144c2174e0
source_url: https://docs.databricks.com/aws/en/jobs/continuous
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Run jobs continuously

Trang tài liệu chính thức Databricks (AWS). Run a Lakeflow Job continuously to keep an always-active run, recommended for always-on Structured Streaming streaming workloads. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Lập lịch với trigger: scheduled, file arrival, table update" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-23 | prose, callout | Use continuous mode to schedule workloads to run continuously. | [[dbx-run-jobs-continuously#Giới thiệu]] |
| s1 | Configure job to run in continuous mode | L24-48 | prose, list, callout | To configure a job to run in continuous mode, do the following: In your Databricks workspace's sidebar, click Jobs & Pipelines. | [[dbx-run-jobs-continuously#Configure job to run in continuous mode]] |
| s2 | Failure handling for continuous jobs | L49-65 | prose, list | Failures are managed using an *exponential backoff* algorithm. | [[dbx-run-jobs-continuously#Failure handling for continuous jobs]] |
