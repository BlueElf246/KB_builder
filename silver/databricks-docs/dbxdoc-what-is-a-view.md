---
doc_id: dbxdoc-what-is-a-view
title: "What is a view?"
bronze: "bronze/databricks-docs-de-associate/What is a view.md"
bronze_sha1: 5ae4ab26f95c
source_url: https://docs.databricks.com/aws/en/views
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# What is a view?

Trang tài liệu chính thức Databricks (AWS). Learn about Unity Catalog views, temp views, materialized views, and dynamic views in Databricks. Thuộc phần *Data Transformation and Modeling* (22%), mục tiêu "Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-23 | prose, list | A view is a read-only object that is the result of a query over one or more tables and views in a Unity Catalog metastore. | [[dbx-what-is-a-view#Giới thiệu]] |
| s1 | Views in Unity Catalog | L24-35 | prose, callout, image | In Unity Catalog, views sit at the third level of the three-level namespace (catalog.schema.view): A view stores the text of a query typically against one or more data sources or tables in the metastore. | [[dbx-what-is-a-view#Views in Unity Catalog]] |
| s2 | Metric views | L36-41 | prose | Metric views in Unity Catalog define reusable business metrics that are centrally maintained and accessible to all users in your workspace. | [[dbx-what-is-a-view#Metric views]] |
| s3 | Materialized views | L42-47 | prose | Materialized views incrementally calculate and update the results returned by the defining query. | [[dbx-what-is-a-view#Materialized views]] |
| s4 | Temporary views | L48-54 | prose, list | A temporary view has limited scope and persistence and is not registered to a schema or catalog. | [[dbx-what-is-a-view#Temporary views]] |
| s5 | Dynamic views | L55-58 | prose | Dynamic views can be used to provide row- and column-level access control, in addition to data masking. | [[dbx-what-is-a-view#Dynamic views]] |
| s6 | Views in the Hive metastore (legacy) | L59-62 | prose | You can define legacy Hive views against any data source and register them in the legacy Hive metastore. | [[dbx-what-is-a-view#Views in the Hive metastore (legacy)]] |
| s7 | Hive global temp view (legacy) | L63-66 | prose | Global temp views are a legacy Databricks feature that allow you to register a temp view that is available to all workloads running against a compute resource. | [[dbx-what-is-a-view#Hive global temp view (legacy)]] |
| s8 | Requirements for querying views | L67-89 | prose, list, callout | To read views that are registered in Unity Catalog, the permissions required depend on the compute type, Databricks Runtime version, and access mode. | [[dbx-what-is-a-view#Requirements for querying views]] |
