---
doc_id: dbxdoc-serverless-compute-limitations
title: "Serverless compute limitations"
bronze: "bronze/databricks-docs-de-associate/Serverless compute limitations.md"
bronze_sha1: 0030ada5a333
source_url: https://docs.databricks.com/aws/en/compute/serverless/limitations
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Serverless compute limitations

Trang tài liệu chính thức Databricks (AWS). Check supported languages, user-defined function memory limits, networking, and caching requirements for Databricks serverless notebooks and jobs. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Before moving notebooks or jobs to serverless compute, check the supported languages and APIs, data access requirements, user-defined function limits, networking rules, and caching requirements. | [[dbx-serverless-compute-limitations#Giới thiệu]] |
| s1 | Language and API support | L15-23 | list | R is not supported. Only Spark Connect APIs are supported. | [[dbx-serverless-compute-limitations#Language and API support]] |
| s2 | Data access and storage | L24-32 | list | You must use Unity Catalog to connect to external data sources. | [[dbx-serverless-compute-limitations#Data access and storage]] |
| s3 | User-defined functions (UDFs) | L33-38 | list | Unity Catalog Python UDFs on serverless notebooks and jobs support outbound network access, subject to workspace network policies and UDF networking restrictions. | [[dbx-serverless-compute-limitations#User-defined functions (UDFs)]] |
| s4 | UI and logging | L39-43 | list | The Spark UI is not available. | [[dbx-serverless-compute-limitations#UI and logging]] |
| s5 | Networking and workspace access | L44-49 | list | Cross-workspace access depends on the source workspace's egress rules and the destination workspace's ingress rules. | [[dbx-serverless-compute-limitations#Networking and workspace access]] |
| s6 | Streaming limitations | L50-70 | prose, list | Serverless compute for notebooks and jobs supports the following Structured Streaming triggers: Trigger.AvailableNow(). | [[dbx-serverless-compute-limitations#Streaming limitations]] |
| s7 | Notebooks limitations | L71-80 | list | Scala and R are not supported in notebooks. | [[dbx-serverless-compute-limitations#Notebooks limitations]] |
| s8 | Job limitations | L81-87 | list | Task logs displayed on the job run page are not isolated per task run and contain output from multiple tasks. | [[dbx-serverless-compute-limitations#Job limitations]] |
| s9 | Compute-specific limitations | L88-99 | prose, list | The following compute-specific features are not supported: Compute policies; Compute-scoped init scripts. | [[dbx-serverless-compute-limitations#Compute-specific limitations]] |
| s10 | Caching limitations | L100-114 | list | Metadata is cached in serverless compute sessions. | [[dbx-serverless-compute-limitations#Caching limitations]] |
| s11 | Hive limitations | L115-120 | prose, list | Hive SerDe tables are not supported, except for reading tables in a foreign catalog created with Hive metastore federation that use a Parquet, ORC, Avro, JSON, text, or RCFile SerDe. | [[dbx-serverless-compute-limitations#Hive limitations]] |
| s12 | Supported data sources | L121-168 | prose, list | For data manipulation language (DML) operations, serverless compute permits the following data-source providers. | [[dbx-serverless-compute-limitations#Supported data sources]] |
