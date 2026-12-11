---
doc_id: dbxdoc-what-is-auto-loader
title: "What is Auto Loader?"
bronze: "bronze/databricks-docs-de-associate/What is Auto Loader.md"
bronze_sha1: f419b171e3f7
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# What is Auto Loader?

Trang tài liệu chính thức Databricks (AWS). Learn how to ingest data to the lakehouse with Auto Loader. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Auto Loader incrementally and efficiently processes new data files as they arrive in cloud storage without any additional setup. | [[dbx-what-is-auto-loader#Giới thiệu]] |
| s1 | How does Auto Loader work? | L15-20 | prose | Auto Loader incrementally and efficiently processes new data files as they arrive in cloud storage. | [[dbx-what-is-auto-loader#How does Auto Loader work?]] |
| s2 | Supported Auto Loader sources | L21-36 | prose, list, callout | Auto Loader can load data files from the following sources: Amazon S3 (s3://); Azure Data Lake Storage (ADLS, abfss://); Google Cloud Storage (GCS, gs://); Unity Catalog volumes (/Volumes/); Azure Blob Storage… | [[dbx-what-is-auto-loader#Supported Auto Loader sources]] |
| s3 | How does Auto Loader track ingestion progress? | L37-42 | prose | As files are discovered, their metadata is persisted in a scalable key-value store (RocksDB) in the *checkpoint location* of your Auto Loader pipeline. | [[dbx-what-is-auto-loader#How does Auto Loader track ingestion progress?]] |
| s4 | Incremental ingestion using Auto Loader with Lakeflow pipelines | L43-48 | prose | Databricks recommends Auto Loader in Lakeflow pipelines for incremental data ingestion. | [[dbx-what-is-auto-loader#Incremental ingestion using Auto Loader with Lakeflow pipelines]] |
| s5 | Get started with Databricks Auto Loader | L49-56 | prose, list | See the following articles to get started configuring incremental data ingestion using Auto Loader with Lakeflow pipelines: Tutorial: Build an ETL pipeline with Lakeflow pipelines; Set up incremental ingestion from… | [[dbx-what-is-auto-loader#Get started with Databricks Auto Loader]] |
| s6 | Examples: Common Auto Loader patterns | L57-60 | prose | For examples of common Auto Loader patterns, see Common data loading patterns. | [[dbx-what-is-auto-loader#Examples: Common Auto Loader patterns]] |
| s7 | Configure Auto Loader options | L61-64 | prose | For a complete reference of the configuration options that control how Auto Loader reads and processes files, see Auto Loader. | [[dbx-what-is-auto-loader#Configure Auto Loader options]] |
| s8 | Customize Auto Loader | L65-76 | prose, list | You can tune Auto Loader based on data volume, variety, and velocity. | [[dbx-what-is-auto-loader#Customize Auto Loader]] |
| s9 | Configure Auto Loader file detection modes | L77-83 | prose, list | Auto Loader supports two file detection modes. | [[dbx-what-is-auto-loader#Configure Auto Loader file detection modes]] |
| s10 | Handle out-of-order data | L84-87 | prose | Auto Loader does not guarantee the order in which files are discovered or processed, regardless of whether you use directory listing or file notification mode. | [[dbx-what-is-auto-loader#Handle out-of-order data]] |
| s11 | › Lakeflow pipelines with AUTO CDC | L88-91 | prose | If you use Lakeflow pipelines with Auto Loader and AUTO CDC, configure tombstone retention so that deleted records are retained long enough to handle out-of-order file arrivals. | [[dbx-what-is-auto-loader#Lakeflow pipelines with AUTO CDC]] |
| s12 | › Structured Streaming without Lakeflow pipelines | L92-98 | prose, list | If you use Apache Spark Structured Streaming directly with Auto Loader (without Lakeflow pipelines), consider the following patterns to handle out-of-order data: Prefer soft deletes over hard deletes: Track a deleted… | [[dbx-what-is-auto-loader#Structured Streaming without Lakeflow pipelines]] |
| s13 | Benefits of Auto Loader over using Structured Streaming directly on files | L99-107 | prose, list | In Apache Spark, you can read files incrementally using spark.readStream.format(fileFormat).load(directory). | [[dbx-what-is-auto-loader#Benefits of Auto Loader over using Structured Streaming directly on files]] |
