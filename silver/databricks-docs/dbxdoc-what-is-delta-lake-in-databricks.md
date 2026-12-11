---
doc_id: dbxdoc-what-is-delta-lake-in-databricks
title: "What is Delta Lake in Databricks?"
bronze: "bronze/databricks-docs-de-associate/What is Delta Lake in Databricks.md"
bronze_sha1: 6fbfad20e3b6
source_url: https://docs.databricks.com/aws/en/delta
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# What is Delta Lake in Databricks?

Trang tài liệu chính thức Databricks (AWS). Delta Lake is the default open-source storage format for all Databricks tables, providing ACID transactions, scalable metadata handling, and unified support for batch and streaming workloads. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-20 | prose | Delta Lake is the optimized storage layer that provides the foundation for tables in a lakehouse on Databricks. | [[dbx-what-is-delta-lake-in-databricks#Giới thiệu]] |
| s1 | Getting started with Delta Lake | L21-28 | prose | All tables on Databricks are Delta Lake tables by default. | [[dbx-what-is-delta-lake-in-databricks#Getting started with Delta Lake]] |
| s2 | Converting and ingesting data to Delta Lake | L29-53 | prose, list | Databricks has many features to accelerate and simplify loading data to your lakehouse. | [[dbx-what-is-delta-lake-in-databricks#Converting and ingesting data to Delta Lake]] |
| s3 | Updating and modifying Delta Lake tables | L54-68 | prose, list | Atomic transactions with Delta Lake allow you to use many options for updating data and metadata. | [[dbx-what-is-delta-lake-in-databricks#Updating and modifying Delta Lake tables]] |
| s4 | Incremental and streaming workloads on Delta Lake | L69-77 | prose, list | Delta Lake is optimized for Structured Streaming on Databricks. | [[dbx-what-is-delta-lake-in-databricks#Incremental and streaming workloads on Delta Lake]] |
| s5 | Querying previous versions of a table | L78-81 | prose | Each write to a Delta Lake table creates a new table version. | [[dbx-what-is-delta-lake-in-databricks#Querying previous versions of a table]] |
| s6 | Delta Lake schema enhancements | L82-94 | prose, list | Delta Lake validates schema on write, ensuring that all data written to a table matches the requirements you've set. | [[dbx-what-is-delta-lake-in-databricks#Delta Lake schema enhancements]] |
| s7 | Managing files and indexing data with Delta Lake | L95-111 | prose, list | Databricks sets many default parameters for Delta Lake that impact the size of data files and number of table versions that are retained in history. | [[dbx-what-is-delta-lake-in-databricks#Managing files and indexing data with Delta Lake]] |
| s8 | Configuring and reviewing Delta Lake settings | L112-120 | prose, list | Databricks stores all data and metadata for Delta Lake tables in cloud object storage. | [[dbx-what-is-delta-lake-in-databricks#Configuring and reviewing Delta Lake settings]] |
| s9 | Data pipelines using Delta Lake and Lakeflow pipelines | L121-124 | prose | Databricks encourages users to leverage a medallion architecture to process data through a series of tables as data is cleaned and enriched. | [[dbx-what-is-delta-lake-in-databricks#Data pipelines using Delta Lake and Lakeflow pipelines]] |
| s10 | Delta Lake feature compatibility | L125-128 | prose | Not all Delta Lake features are in all versions of Databricks Runtime. | [[dbx-what-is-delta-lake-in-databricks#Delta Lake feature compatibility]] |
| s11 | Delta Lake API documentation | L129-136 | prose | For most read and write operations on Delta Lake tables, you can use Spark SQL or Apache Spark DataFrame APIs. | [[dbx-what-is-delta-lake-in-databricks#Delta Lake API documentation]] |
