---
doc_id: dbxdoc-dedicated-compute-overview
title: "Dedicated compute overview"
bronze: "bronze/databricks-docs-de-associate/Dedicated compute overview.md"
bronze_sha1: f795320c268b
source_url: https://docs.databricks.com/aws/en/compute/dedicated-overview
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Dedicated compute overview

Trang tài liệu chính thức Databricks (AWS). Learn about dedicated compute access mode for enhanced security and fine-grained access control. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This page provides an overview of dedicated compute access mode. | [[dbx-dedicated-compute-overview#Giới thiệu]] |
| s1 | What is dedicated compute? | L15-18 | prose | Dedicated compute is compute configured with dedicated access mode. | [[dbx-dedicated-compute-overview#What is dedicated compute?]] |
| s2 | › Access mode selection | L19-24 | prose | Access mode is configured when creating an all-purpose or job compute resource. | [[dbx-dedicated-compute-overview#Access mode selection]] |
| s3 | When to use dedicated compute | L25-35 | prose, list | Choose dedicated compute for workloads that require: RDD APIs: Workloads that need direct access to Spark's RDD (Resilient Distributed Dataset) APIs; GPU instances: Workloads that require access to GPU resources; R… | [[dbx-dedicated-compute-overview#When to use dedicated compute]] |
| s4 | › User and group assignment | L36-44 | prose, list | Single user: Assign compute to one specific user for exclusive access. | [[dbx-dedicated-compute-overview#User and group assignment]] |
| s5 | Limitations and considerations | L45-48 | list | Fine-grain access control functionality requires Databricks Runtime 15.4 LTS or above and serverless compute enablement. | [[dbx-dedicated-compute-overview#Limitations and considerations]] |
