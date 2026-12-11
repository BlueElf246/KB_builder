---
doc_id: dbxdoc-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform
title: "Tutorial: Build an ETL pipeline with Apache Spark on the Databricks platform"
bronze: "bronze/databricks-docs-de-associate/Tutorial Build an ETL pipeline with Apache Spark on the Databricks platform.md"
bronze_sha1: 7641045412ee
source_url: https://docs.databricks.com/aws/en/getting-started/etl-quick-start
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Tutorial: Build an ETL pipeline with Apache Spark on the Databricks platform

Trang tài liệu chính thức Databricks (AWS). Learn how to create and deploy an ETL (extract, transform, and load) pipeline with Apache Spark on the Databricks platform. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L15-30 | prose, list | This tutorial shows you how to develop and deploy your first ETL (extract, transform, and load) pipeline for data orchestration with Apache Spark. | [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Giới thiệu]] |
| s1 | Requirements | L31-38 | prose, list, callout | You are logged into a Databricks workspace. | [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Requirements]] |
| s2 | Step 1: Create a compute resource | L39-51 | prose, list, callout | To do exploratory data analysis and data engineering, create a compute resource to execute commands. | [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Step 1: Create a compute resource]] |
| s3 | Step 2: Create a Databricks notebook | L52-57 | prose | To create a notebook in your workspace, click New Icon New in the sidebar, and then click Notebook. | [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Step 2: Create a Databricks notebook]] |
| s4 | Step 3: Configure Auto Loader to ingest data to Delta Lake | L58-130 | prose, callout, code:python, code:scala | Databricks recommends using Auto Loader for incremental data ingestion. Contains code python, scala. | [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Step 3: Configure Auto Loader to ingest data to Delta Lake]] |
| s5 | Step 4: Process and interact with data | L131-156 | prose, list, code:python×2, code:scala×2 | Notebooks execute logic cell-by-cell. Contains code python×2, scala×2. | [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Step 4: Process and interact with data]] |
| s6 | Step 5: Schedule a job | L157-175 | prose, list, callout | You can run Databricks notebooks as production scripts by adding them as a task in a Databricks job. | [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Step 5: Schedule a job]] |
| s7 | Additional integrations | L176-185 | prose, list | Learn more about integrations and tools for data engineering with Databricks: Tutorial: Build an ETL pipeline with Lakeflow pipelines; Developer tools use cases; Connect to dbt Core; Databricks CLI; Databricks… | [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Additional integrations]] |
