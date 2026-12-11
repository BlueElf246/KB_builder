---
doc_id: dbxdoc-diagnose-cost-and-performance-issues-using-the-spark-ui
title: "Diagnose cost and performance issues using the Spark UI"
bronze: "bronze/databricks-docs-de-associate/Diagnose cost and performance issues using the Spark UI.md"
bronze_sha1: e95ec82ecc49
source_url: https://docs.databricks.com/aws/en/optimizations/spark-ui-guide
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Diagnose cost and performance issues using the Spark UI

Trang tài liệu chính thức Databricks (AWS). Use the Spark UI to diagnose slow or expensive Spark workloads on Databricks, starting from the jobs timeline and narrowing down to the root cause. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | When a pipeline or query runs longer or costs more than you expect, the cause is often hard to see from the code alone. | [[dbx-diagnose-cost-and-performance-issues-using-the-spark-ui#Giới thiệu]] |
| s1 | When to use this guide | L15-22 | prose, list | Use this guide when a workload that runs on a cluster has any of these symptoms: A job, pipeline, or query takes longer than expected or longer than it used to. | [[dbx-diagnose-cost-and-performance-issues-using-the-spark-ui#When to use this guide]] |
| s2 | Using this guide | L23-34 | prose, list | Start with the jobs timeline. | [[dbx-diagnose-cost-and-performance-issues-using-the-spark-ui#Using this guide]] |
| s3 | How to open the Spark UI | L35-43 | prose, list, image | Navigate to your cluster's page: Click Spark UI: | [[dbx-diagnose-cost-and-performance-issues-using-the-spark-ui#How to open the Spark UI]] |
| s4 | Next step | L44-47 | prose | Next, review the event timeline to find out more about your pipeline or query. | [[dbx-diagnose-cost-and-performance-issues-using-the-spark-ui#Next step]] |
