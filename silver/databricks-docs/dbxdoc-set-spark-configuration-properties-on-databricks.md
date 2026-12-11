---
doc_id: dbxdoc-set-spark-configuration-properties-on-databricks
title: "Set Spark configuration properties on Databricks"
bronze: "bronze/databricks-docs-de-associate/Set Spark configuration properties on Databricks.md"
bronze_sha1: 074147712366
source_url: https://docs.databricks.com/aws/en/spark/conf
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Set Spark configuration properties on Databricks

Trang tài liệu chính thức Databricks (AWS). Learn about supported options to configure Apache Spark and set Spark confs on Databricks. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-18 | prose | You can set Spark configuration properties (Spark confs) to customize settings in your compute environment. | [[dbx-set-spark-configuration-properties-on-databricks#Giới thiệu]] |
| s1 | Configure Spark properties for notebooks and jobs | L19-49 | prose, table, code:sql, code:python, code:scala | You can set Spark properties for notebooks and jobs. Contains table columns Properties configured, Applies to; code sql, python, scala. | [[dbx-set-spark-configuration-properties-on-databricks#Configure Spark properties for notebooks and jobs]] |
| s2 | Configure Spark properties in Databricks SQL | L50-61 | prose, code:sql | Databricks SQL allows admins to configure Spark properties for data access in the workspace settings menu. Contains code sql. | [[dbx-set-spark-configuration-properties-on-databricks#Configure Spark properties in Databricks SQL]] |
| s3 | Configure Spark properties for Lakeflow pipelines | L62-69 | prose | Lakeflow pipelines allow you to configure Spark properties for a pipeline, for one compute resource configured for a pipeline, or for individual flows, materialized views, or streaming tables. | [[dbx-set-spark-configuration-properties-on-databricks#Configure Spark properties for Lakeflow pipelines]] |
| s4 | Configure Spark properties for serverless notebooks and jobs | L70-82 | prose, table | Serverless compute does not support setting most Spark properties for notebooks or jobs. Contains table columns Property, Default, Description. | [[dbx-set-spark-configuration-properties-on-databricks#Configure Spark properties for serverless notebooks and jobs]] |
| s5 | Unsupported Spark properties | L83-96 | prose, table, callout | The following Spark configuration properties are not supported in Databricks. Contains table columns Unsupported Spark properties, Applies to, Databricks alternative. | [[dbx-set-spark-configuration-properties-on-databricks#Unsupported Spark properties]] |
| s6 | Get the current setting for a Spark configuration | L97-104 | prose, code:python | Use the following syntax to review the current setting of a Spark configuration: Contains code python. | [[dbx-set-spark-configuration-properties-on-databricks#Get the current setting for a Spark configuration]] |
