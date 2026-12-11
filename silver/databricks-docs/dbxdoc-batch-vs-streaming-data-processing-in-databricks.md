---
doc_id: dbxdoc-batch-vs-streaming-data-processing-in-databricks
title: "Batch vs. streaming data processing in Databricks"
bronze: "bronze/databricks-docs-de-associate/Batch vs. streaming data processing in Databricks.md"
bronze_sha1: f5cab3a2dab1
source_url: https://docs.databricks.com/aws/en/data-engineering/batch-vs-streaming
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Batch vs. streaming data processing in Databricks

Trang tài liệu chính thức Databricks (AWS). Batch processing reprocesses all available source data, while streaming processes only new data. Compare the two and when to use each in Databricks. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-23 | prose, list | Batch and streaming are two data processing semantics used for data engineering workloads, including ingestion, transformation, and real-time processing. | [[dbx-batch-vs-streaming-data-processing-in-databricks#Giới thiệu]] |
| s1 | Batch semantics | L24-32 | prose, image | With batch processing, the engine does not keep track of what data is already being processed in the source. | [[dbx-batch-vs-streaming-data-processing-in-databricks#Batch semantics]] |
| s2 | Streaming semantics | L33-39 | prose, image | With streaming processing, the engine keeps track of what data is being processed and only processes new data in subsequent runs. | [[dbx-batch-vs-streaming-data-processing-in-databricks#Streaming semantics]] |
| s3 | › Micro-batch and real-time processing | L40-48 | prose, list | Choose a Structured Streaming execution mode based on your workload's latency requirements: Micro-batch mode: Process new data in small batches for analytical pipelines and ETL workloads with latency requirements… | [[dbx-batch-vs-streaming-data-processing-in-databricks#Micro-batch and real-time processing]] |
| s4 | Batch vs. streaming | L49-68 | prose, list, table | In the example above, streaming is more efficient than batch processing because it processes data incrementally, meaning each run processes only the data added since the previous run. Contains table columns Processing semantic, Pros, Cons, Data engineering products. | [[dbx-batch-vs-streaming-data-processing-in-databricks#Batch vs. streaming]] |
| s5 | Recommendations | L69-78 | prose, table | The table below outlines the recommended processing semantics based on the characteristics of the data processing workloads at each layer of the medallion architecture. Contains table columns Medallion layer, Workload characteristics, Recommendation. | [[dbx-batch-vs-streaming-data-processing-in-databricks#Recommendations]] |
