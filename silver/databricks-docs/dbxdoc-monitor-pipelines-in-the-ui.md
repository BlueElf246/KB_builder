---
doc_id: dbxdoc-monitor-pipelines-in-the-ui
title: "Monitor pipelines in the UI"
bronze: "bronze/databricks-docs-de-associate/Monitor pipelines in the UI.md"
bronze_sha1: ad043b2bfee9
source_url: https://docs.databricks.com/aws/en/ldp/monitoring-ui
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Monitor pipelines in the UI

Trang tài liệu chính thức Databricks (AWS). Monitor Lakeflow pipelines in the UI: update progress, email notifications, the pipeline graph, dataset details, update history, and streaming metrics. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Sức khoẻ pipeline trên Jobs UI: trạng thái, DAG, thời gian chạy, tỷ lệ lỗi" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose, list | Monitor Lakeflow pipelines in the Databricks user interface to track update progress, alert on pipeline events, and view streaming source metrics. | [[dbx-monitor-pipelines-in-the-ui#Giới thiệu]] |
| s1 | Add email notifications for pipeline events | L21-34 | prose, list, callout | You can configure one or more email addresses to receive notifications when the following occurs: A pipeline update completes successfully. | [[dbx-monitor-pipelines-in-the-ui#Add email notifications for pipeline events]] |
| s2 | View pipelines in the UI | L35-41 | prose, callout | Find your pipeline from the Workflows icon. | [[dbx-monitor-pipelines-in-the-ui#View pipelines in the UI]] |
| s3 | › Use the Jobs & Pipelines list | L42-63 | prose, list, image | To view the list of pipelines you have access to, click Workflows icon. | [[dbx-monitor-pipelines-in-the-ui#Use the Jobs & Pipelines list]] |
| s4 | › Pipeline details available in the monitoring page | L64-83 | prose, callout | The Unified Runs List preview adds pipeline runs to the jobs run list. | [[dbx-monitor-pipelines-in-the-ui#Pipeline details available in the monitoring page]] |
| s5 | › › Changes in the Unified Runs List preview | L84-124 | prose, list, callout | If you have the Unified Runs List preview enabled, you can see pipeline run updates in the Jobs & Pipelines page. | [[dbx-monitor-pipelines-in-the-ui#Changes in the Unified Runs List preview]] |
| s6 | › View dataset details | L125-134 | prose, list | Clicking on a dataset in the pipeline graph or dataset list shows information about the dataset in the bottom pane. | [[dbx-monitor-pipelines-in-the-ui#View dataset details]] |
| s7 | › View update history | L135-143 | prose, callout | To view the history and status of pipeline updates, click the update history drop-down menu in the top bar. | [[dbx-monitor-pipelines-in-the-ui#View update history]] |
| s8 | Debug a failed pipeline update | L144-158 | prose, list, callout | When an update fails, start at the Issues pane in the Lakeflow Pipelines Editor or the bottom pane of the monitoring page. | [[dbx-monitor-pipelines-in-the-ui#Debug a failed pipeline update]] |
| s9 | View streaming metrics | L159-177 | prose, table, callout | Streaming observability for pipelines is in Public Preview. Contains table columns source, backlog bytes, backlog records, backlog seconds, backlog files. | [[dbx-monitor-pipelines-in-the-ui#View streaming metrics]] |
