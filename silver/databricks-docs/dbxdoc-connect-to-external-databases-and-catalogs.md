---
doc_id: dbxdoc-connect-to-external-databases-and-catalogs
title: "Connect to external databases and catalogs"
bronze: "bronze/databricks-docs-de-associate/Connect to external databases and catalogs.md"
bronze_sha1: a64c4f8a571c
source_url: https://docs.databricks.com/aws/en/query-federation
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Connect to external databases and catalogs

Trang tài liệu chính thức Databricks (AWS). Learn about the options for connecting Databricks to external databases and catalogs, including Lakehouse Federation and Spark data sources. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Databricks provides multiple options for querying and accessing data in external databases and catalogs without migrating your data. | [[dbx-connect-to-external-databases-and-catalogs#Giới thiệu]] |
| s1 | Choose an approach | L15-23 | prose, table | The following table compares query federation and catalog federation to help you choose the right approach. Contains table columns Approach, Description, Query execution, Write support, Governance, Best for. | [[dbx-connect-to-external-databases-and-catalogs#Choose an approach]] |
| s2 | Lakehouse Federation | L24-29 | prose | Lakehouse Federation is the Databricks query federation platform. | [[dbx-connect-to-external-databases-and-catalogs#Lakehouse Federation]] |
| s3 | › Query federation compared to catalog federation | L30-38 | prose, table | The following table describes the key differences between query federation and catalog federation. Contains table columns Approach, Query path, Use case, Overview of steps. | [[dbx-connect-to-external-databases-and-catalogs#Query federation compared to catalog federation]] |
| s4 | › Supported data sources | L39-64 | prose, list | Connect to the following sources using query federation: MySQL; PostgreSQL; Teradata; Oracle; Amazon Redshift; Salesforce Data 360; Snowflake; Microsoft SQL Server; Azure Synapse (SQL Data Warehouse); Google… | [[dbx-connect-to-external-databases-and-catalogs#Supported data sources]] |
| s5 | Spark data sources | L65-72 | prose | The Spark Data Source API lets you read from and write to external databases directly from Databricks. | [[dbx-connect-to-external-databases-and-catalogs#Spark data sources]] |
| s6 | Additional resources | L73-78 | list | What is query federation? | [[dbx-connect-to-external-databases-and-catalogs#Additional resources]] |
