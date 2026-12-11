---
title: "Diagnose cost and performance issues using the Spark UI"
source: "https://docs.databricks.com/aws/en/optimizations/spark-ui-guide"
author:
published: 2026-10-12
created: 2026-11-30
description: "Use the Spark UI to diagnose slow or expensive Spark workloads on Databricks, starting from the jobs timeline and narrowing down to the root cause."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
When a pipeline or query runs longer or costs more than you expect, the cause is often hard to see from the code alone. The Spark UI shows what the cluster actually did: which jobs ran, how long each stage took, how much data moved, and where tasks failed. This guide describes patterns in the Spark UI and explains which page to read next for each pattern. If you aren't familiar with the concepts of driver, workers, executors, stages, and tasks, review the Spark architecture before you start.

## When to use this guide

Use this guide when a workload that runs on a cluster has any of these symptoms:

- A job, pipeline, or query takes longer than expected or longer than it used to.
- A workload costs more than expected for the amount of data it processes.
- Jobs or executors fail, and the error message doesn't identify the cause.

## Using this guide

Start with the jobs timeline. The timeline shows the overall shape of the workload, and each pattern links to the page that diagnoses that pattern. Follow the links at the end of each page to move through the guide. To diagnose a slow workload, follow these steps in order:

1. [Use the Jobs Timeline to identify major issues](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/jobs-timeline)
2. [Look at longest stage](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage)
3. [Look for skew or spill](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-page)
4. [Determine if longest stage is I/O bound](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-io)
5. [Look for other causes of slow stage runtime](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/slow-spark-stage-low-io)

If the jobs timeline shows failing jobs, long gaps between jobs, or many small jobs, skip the remaining steps and follow the link on the timeline page to the page for that pattern.

## How to open the Spark UI

1. Navigate to your cluster's page:
	![[bronze/attachments/b6ac8b309e59021f32a4b05a5615ae4f_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/open-spark-ui-1-622b948b351114cbe1b1b29c5b94f921.png)
2. Click **Spark UI**:
	![[bronze/attachments/5198a4c0033cee144b3457421e177dfc_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/open-spark-ui-2-96f7c585348ca49db3bfc4a208d00f2d.png)

## Next step

Next, review the event timeline to find out more about your pipeline or query. See [Jobs timeline](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/jobs-timeline).
