---
doc_id: dbxdoc-serverless-vs-classic-compute-for-pipelines
title: "Serverless vs. classic compute for pipelines"
bronze: "bronze/databricks-docs-de-associate/Serverless vs. classic compute for pipelines.md"
bronze_sha1: e52d087cf8ca
source_url: https://docs.databricks.com/aws/en/ldp/concepts/serverless-vs-classic-compute
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Serverless vs. classic compute for pipelines

Trang tài liệu chính thức Databricks (AWS). Compare serverless and classic compute for Lakeflow pipelines: incremental refresh, autoscaling, setup, permissions, and when to choose each. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | Every Lakeflow pipeline runs its updates on either serverless or classic compute. | [[dbx-serverless-vs-classic-compute-for-pipelines#Giới thiệu]] |
| s1 | Compare compute options | L20-36 | prose, table | The following table compares serverless and classic compute across the capabilities that most often drive the choice: Contains table columns Capability, Serverless, Classic. | [[dbx-serverless-vs-classic-compute-for-pipelines#Compare compute options]] |
| s2 | When to use serverless compute | L37-46 | prose, list | Use serverless compute for any pipeline that does not hit one of the classic-only limitations below. | [[dbx-serverless-vs-classic-compute-for-pipelines#When to use serverless compute]] |
| s3 | When to use classic compute | L47-58 | prose, list | Serverless supports nearly every pipeline workload, so use classic compute only when serverless cannot run your pipeline at all: Your tables use the legacy Hive metastore instead of Unity Catalog. | [[dbx-serverless-vs-classic-compute-for-pipelines#When to use classic compute]] |
| s4 | Set the compute type | L59-65 | prose, list | You choose the compute type in the pipeline's Compute settings by enabling or disabling the Serverless setting. | [[dbx-serverless-vs-classic-compute-for-pipelines#Set the compute type]] |
| s5 | Additional resources | L66-71 | list | What are pipelines? How do pipelines refresh? | [[dbx-serverless-vs-classic-compute-for-pipelines#Additional resources]] |
