---
doc_id: dbxdoc-troubleshoot-compute-issues
title: "Troubleshoot compute issues"
bronze: "bronze/databricks-docs-de-associate/Troubleshoot compute issues.md"
bronze_sha1: e1192ce6b52c
source_url: https://docs.databricks.com/aws/en/compute/troubleshooting
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Troubleshoot compute issues

Trang tài liệu chính thức Databricks (AWS). Learn how to troubleshoot potential compute start-up issues, such as an unresponsive compute resource or a metastore issue. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Lỗi khởi động cluster, xung đột thư viện, out-of-memory" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose, list | This article provides you with resources you can use in the event you need to troubleshoot compute behavior in your workspace. | [[dbx-troubleshoot-compute-issues#Giới thiệu]] |
| s1 | Use Genie Code to debug compute environment errors | L21-31 | prose, image | Genie Code can help diagnose and suggest fixes for library installation errors. | [[dbx-troubleshoot-compute-issues#Use Genie Code to debug compute environment errors]] |
| s2 | A new compute does not respond | L32-85 | prose, code:text, code:bash×3 | After what seems like a successful workspace deployment, you might notice that your first test compute does not respond. Contains code text, bash×3. | [[dbx-troubleshoot-compute-issues#A new compute does not respond]] |
| s3 | Problems using your metastore or compute event log includes METASTORE_DOWN events | L86-89 | prose | If your workspace seems to be up and you can set up compute, but you have METASTORE_DOWN events in your compute event logs, or if your metastore does not seem to work, confirm if you use a Web Application Firewall… | [[dbx-troubleshoot-compute-issues#Problems using your metastore or compute event log includes METASTORE_DOWN events]] |
| s4 | Compute start error: failed to launch Spark container on instance | L90-116 | prose, list, code:text, code:bash | You might see a compute log error such as: This compute log error is likely due to the instance not being able to use STS to get into the root S3 bucket. Contains code text, bash. | [[dbx-troubleshoot-compute-issues#Compute start error: failed to launch Spark container on instance]] |
