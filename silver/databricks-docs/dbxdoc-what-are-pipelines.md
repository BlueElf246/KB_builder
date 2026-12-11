---
doc_id: dbxdoc-what-are-pipelines
title: "What are pipelines?"
bronze: "bronze/databricks-docs-de-associate/What are pipelines.md"
bronze_sha1: 17a5da79588d
source_url: https://docs.databricks.com/aws/en/ldp/concepts/pipelines
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# What are pipelines?

Trang tài liệu chính thức Databricks (AWS). A pipeline is the unit of development and execution in Lakeflow pipelines: code and settings that declare streaming tables, materialized views, and views. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | A pipeline is the main unit of development and execution of Apache Spark™ Declarative Pipelines (SDP) in Lakeflow. | [[dbx-what-are-pipelines#Giới thiệu]] |
| s1 | Pipeline source code | L17-22 | prose | Pipeline source code is written in Python or SQL. | [[dbx-what-are-pipelines#Pipeline source code]] |
| s2 | Pipeline graph | L23-26 | prose | Pipelines automatically infer dependencies between datasets and arrange them in a directed acyclic graph (DAG). | [[dbx-what-are-pipelines#Pipeline graph]] |
| s3 | Pipeline updates | L27-41 | prose, list | A pipeline update computes the current state of each dataset by: Starting a cluster with the correct configuration. | [[dbx-what-are-pipelines#Pipeline updates]] |
| s4 | Pipeline types | L42-52 | prose, table | The Jobs & Pipelines list includes more than just pipelines created with Lakeflow pipelines. Contains table columns Type in Jobs & Pipelines, pipeline_type in event log, Description. | [[dbx-what-are-pipelines#Pipeline types]] |
| s5 | Standalone pipelines | L53-58 | prose | You can create and manage streaming tables and materialized views outside of a Lakeflow pipeline as *standalone pipelines*. | [[dbx-what-are-pipelines#Standalone pipelines]] |
| s6 | Lakeflow Pipelines Editor | L59-71 | prose, list | The Lakeflow Pipelines Editor is an IDE built for pipeline development. | [[dbx-what-are-pipelines#Lakeflow Pipelines Editor]] |
| s7 | Additional resources | L72-80 | list | Build pipelines; Pipeline SQL language reference; Lakeflow pipelines Python language reference; Pipeline settings and configurations; Pipelines REST API; Pipeline limitations | [[dbx-what-are-pipelines#Additional resources]] |
