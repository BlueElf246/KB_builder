---
doc_id: dbxdoc-ingest-data-from-an-api-in-pipelines
title: "Ingest data from an API in pipelines"
bronze: "bronze/databricks-docs-de-associate/Ingest data from an API in pipelines.md"
bronze_sha1: b5ac52e4561a
source_url: https://docs.databricks.com/aws/en/ldp/api-ingestion
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Ingest data from an API in pipelines

Trang tài liệu chính thức Databricks (AWS). Ingest data from an HTTP or REST API into Lakeflow pipelines using a materialized view, the Python Data Source API, or a scheduled job with Auto Loader. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | Ingesting from an API means pulling data over HTTP from a web service, usually as paginated JSON, rather than reading from a file or a database. | [[dbx-ingest-data-from-an-api-in-pipelines#Giới thiệu]] |
| s1 | Prerequisites | L18-24 | list | A pipeline. To create one, see Lakeflow pipelines tutorials. | [[dbx-ingest-data-from-an-api-in-pipelines#Prerequisites]] |
| s2 | Choose a pattern | L25-34 | prose, table | There's no native generic REST-API source in pipelines, so when you pull from an arbitrary API, pick one of three patterns based on data volume and how often you ingest: Contains table columns Pattern, Use when. | [[dbx-ingest-data-from-an-api-in-pipelines#Choose a pattern]] |
| s3 | Pattern 1: Periodic pulls as a materialized view | L35-103 | prose, list, code:json, code:python×2 | For small-to-medium payloads pulled once per pipeline run, write a Python function that calls the API and returns a Spark DataFrame. Contains code json, python×2. | [[dbx-ingest-data-from-an-api-in-pipelines#Pattern 1: Periodic pulls as a materialized view]] |
| s4 | Pattern 2: High-volume or streaming APIs with the Python Data Source API | L104-122 | prose, list, code:python×2 | For APIs you need to poll incrementally with offset tracking, implement a custom data source using Spark's Python Data Source API. Contains code python×2. | [[dbx-ingest-data-from-an-api-in-pipelines#Pattern 2: High-volume or streaming APIs with the Python Data Source API]] |
| s5 | Pattern 3: Decouple ingestion with a scheduled job and Auto Loader | L123-158 | prose, list, code:python×2 | A common production pattern is to separate the API call from the pipeline. Contains code python×2. | [[dbx-ingest-data-from-an-api-in-pipelines#Pattern 3: Decouple ingestion with a scheduled job and Auto Loader]] |
| s6 | Best practices for API ingestion | L159-164 | list | Keep secrets out of source code. | [[dbx-ingest-data-from-an-api-in-pipelines#Best practices for API ingestion]] |
| s7 | Additional resources | L165-171 | list | Load data in pipelines; Lakeflow Connect connector concepts; PySpark custom data sources; Manage data quality with pipeline expectations | [[dbx-ingest-data-from-an-api-in-pipelines#Additional resources]] |
