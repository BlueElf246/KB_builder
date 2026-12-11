---
doc_id: dbxdoc-troubleshoot-and-repair-job-failures
title: "Troubleshoot and repair job failures"
bronze: "bronze/databricks-docs-de-associate/Troubleshoot and repair job failures.md"
bronze_sha1: 4c2eac3cd1b7
source_url: https://docs.databricks.com/aws/en/jobs/repair-job-failures
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Troubleshoot and repair job failures

Trang tài liệu chính thức Databricks (AWS). Troubleshoot failed tasks in Lakeflow Jobs, fix common causes such as misconfiguration or insufficient compute, and repair runs by re-running failed tasks. Thuộc phần *Working with Lakeflow Jobs* (16%), mục tiêu "Control flow: retry, task điều kiện (branching, looping)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Suppose you have been notified (for example, through an email notification, a monitoring solution, or in the Lakeflow Jobs UI) that a task has failed in a run of your job. | [[dbx-troubleshoot-and-repair-job-failures#Giới thiệu]] |
| s1 | Identify the cause of failure | L15-25 | prose, list, image | To find the failed task in the Lakeflow Jobs UI: Click Workflows icon. | [[dbx-troubleshoot-and-repair-job-failures#Identify the cause of failure]] |
| s2 | Fix the cause of failure | L26-40 | prose, list | Your task might have failed for several reasons, for example, a data quality issue, a misconfiguration, or insufficient compute resources. | [[dbx-troubleshoot-and-repair-job-failures#Fix the cause of failure]] |
| s3 | Re-run failed and skipped tasks | L41-65 | prose, list, callout | After you identify the cause of failure, you can repair failed or canceled multi-task jobs by running only the subset of unsuccessful tasks and any dependent tasks. | [[dbx-troubleshoot-and-repair-job-failures#Re-run failed and skipped tasks]] |
| s4 | View and manage continuous job failures | L66-75 | prose, list | When consecutive failures of a continuous job exceed a threshold, Lakeflow Jobs uses exponential backoff to retry the job. | [[dbx-troubleshoot-and-repair-job-failures#View and manage continuous job failures]] |
| s5 | Use Genie Code to diagnose errors | L76-87 | prose, list, image | Genie Code helps diagnose errors in jobs. | [[dbx-troubleshoot-and-repair-job-failures#Use Genie Code to diagnose errors]] |
