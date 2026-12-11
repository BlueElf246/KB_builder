---
topic: databricks-docs
sources: [dbxdoc-diagnose-cost-and-performance-issues-using-the-spark-ui#s0-s4]
updated: 2026-11-30
---

# Diagnose cost and performance issues using the Spark UI

Trang tài liệu chính thức Databricks (AWS): Use the Spark UI to diagnose slow or expensive Spark workloads on Databricks, starting from the jobs timeline and narrowing down to the root cause. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 0 khối code. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Bottleneck Spark UI: skew, shuffle, spill" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-diagnose-cost-and-performance-issues-using-the-spark-ui#s0]

When a pipeline or query runs longer or costs more than you expect, the cause is often hard to see from the code alone. The Spark UI shows what the cluster actually did: which jobs ran, how long each stage took, how much data moved, and where tasks failed. This guide describes patterns in the Spark UI and explains which page to read next for each pattern. If you aren't familiar with the concepts of driver, workers, executors, stages, and tasks, review the Spark architecture before you start.

## When to use this guide   ^[dbxdoc-diagnose-cost-and-performance-issues-using-the-spark-ui#s1]

Use this guide when a workload that runs on a cluster has any of these symptoms:

- A job, pipeline, or query takes longer than expected or longer than it used to.
- A workload costs more than expected for the amount of data it processes.
- Jobs or executors fail, and the error message doesn't identify the cause.

## Using this guide   ^[dbxdoc-diagnose-cost-and-performance-issues-using-the-spark-ui#s2]

Start with the jobs timeline. The timeline shows the overall shape of the workload, and each pattern links to the page that diagnoses that pattern. Follow the links at the end of each page to move through the guide. To diagnose a slow workload, follow these steps in order:

1. [Use the Jobs Timeline to identify major issues](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/jobs-timeline)
2. [Look at longest stage](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage)
3. [Look for skew or spill](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-page)
4. [Determine if longest stage is I/O bound](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-io)
5. [Look for other causes of slow stage runtime](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/slow-spark-stage-low-io)

If the jobs timeline shows failing jobs, long gaps between jobs, or many small jobs, skip the remaining steps and follow the link on the timeline page to the page for that pattern.

## How to open the Spark UI   ^[dbxdoc-diagnose-cost-and-performance-issues-using-the-spark-ui#s3]

1. Navigate to your cluster's page:
	![[bronze/attachments/b6ac8b309e59021f32a4b05a5615ae4f_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/open-spark-ui-1-622b948b351114cbe1b1b29c5b94f921.png)
2. Click **Spark UI**:
	![[bronze/attachments/5198a4c0033cee144b3457421e177dfc_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/open-spark-ui-2-96f7c585348ca49db3bfc4a208d00f2d.png)

## Next step   ^[dbxdoc-diagnose-cost-and-performance-issues-using-the-spark-ui#s4]

Next, review the event timeline to find out more about your pipeline or query. See [Jobs timeline](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/jobs-timeline).

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-skew-and-spill]] — trang gốc có link tới trang *Skew and spill*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-diagnose-cost-and-performance-issues-using-the-spark-ui]] (silver) — https://docs.databricks.com/aws/en/optimizations/spark-ui-guide
