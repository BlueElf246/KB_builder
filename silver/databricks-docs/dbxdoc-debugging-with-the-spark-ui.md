---
doc_id: dbxdoc-debugging-with-the-spark-ui
title: "Debugging with the Spark UI"
bronze: "bronze/databricks-docs-de-associate/Debugging with the Spark UI.md"
bronze_sha1: 95a014c15034
source_url: https://docs.databricks.com/aws/en/compute/troubleshooting/debugging-spark-ui
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Debugging with the Spark UI

Trang tài liệu chính thức Databricks (AWS). Learn how to troubleshoot and debug Spark applications using the UI and compute logs in Databricks. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose, list | This article outlines a few debugging options available for your Apache Spark application: Spark UI; Driver logs; Executor logs; See Diagnose cost and performance issues using the Spark UI to walk through diagnosing… | [[dbx-debugging-with-the-spark-ui#Giới thiệu]] |
| s1 | Spark UI | L21-27 | prose, image | Once you start a job, the Spark UI shows information about what's happening in your application. | [[dbx-debugging-with-the-spark-ui#Spark UI]] |
| s2 | › Streaming tab | L28-38 | prose, callout | Within the Spark UI, you will see a Streaming tab if a streaming job is running on the compute. | [[dbx-debugging-with-the-spark-ui#Streaming tab]] |
| s3 | › Processing time | L39-44 | prose | As you scroll down, find the graph for Processing Time. | [[dbx-debugging-with-the-spark-ui#Processing time]] |
| s4 | › Completed batches | L45-48 | prose | Towards the end of the page, you will see a list of all the completed batches. | [[dbx-debugging-with-the-spark-ui#Completed batches]] |
| s5 | › Batch details page | L49-55 | prose, list | The Batch details page has all the details about a batch. | [[dbx-debugging-with-the-spark-ui#Batch details page]] |
| s6 | › Job details page | L56-63 | prose | The job details page shows a DAG visualization. | [[dbx-debugging-with-the-spark-ui#Job details page]] |
| s7 | › Task details page | L64-70 | prose, callout | This is the most granular level of debugging you can get into from the Spark UI for a Spark application. | [[dbx-debugging-with-the-spark-ui#Task details page]] |
| s8 | › Thread dump | L71-89 | prose, list | A thread dump shows a snapshot of a JVM's thread states. | [[dbx-debugging-with-the-spark-ui#Thread dump]] |
| s9 | Driver logs | L90-99 | prose, list, callout | Driver logs are helpful in the following cases: Exceptions: Sometimes, you may not see the Streaming tab in the Spark UI. | [[dbx-debugging-with-the-spark-ui#Driver logs]] |
| s10 | Executor logs | L100-106 | prose, callout | Executor logs are helpful if you see certain tasks are misbehaving and would like to see the logs for specific tasks. | [[dbx-debugging-with-the-spark-ui#Executor logs]] |
