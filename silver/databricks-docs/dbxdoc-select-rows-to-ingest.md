---
doc_id: dbxdoc-select-rows-to-ingest
title: "Select rows to ingest"
bronze: "bronze/databricks-docs-de-associate/Select rows to ingest.md"
bronze_sha1: 412745900c1e
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/row-filtering
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-03
---

# Select rows to ingest

Trang tài liệu chính thức Databricks (AWS). Learn how to filter rows during ingestion with Lakeflow Connect to improve performance and minimize data duplication.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | *Applies to: Green check icon SaaS connectors Red X icon Database connectors Green check icon Query-based connectors Row filtering allows you to ingest only the data you need by applying conditions similar to a SQL… | [[dbx-select-rows-to-ingest#Giới thiệu]] |
| s1 | Supported connectors | L17-25 | list | Google Analytics; Google Drive; Salesforce; ServiceNow; SharePoint; All query-based connectors, including Oracle, Teradata, SQL Server, MySQL, MariaDB, and PostgreSQL | [[dbx-select-rows-to-ingest#Supported connectors]] |
| s2 | How row filtering works | L26-31 | prose | Row filtering acts like a WHERE filter in SQL. | [[dbx-select-rows-to-ingest#How row filtering works]] |
| s3 | Limitations | L32-42 | prose, list | Row filtering has the following limitations: Salesforce: Row filtering is only supported on two columns: the primary key (ID, if available) and the cursor column. | [[dbx-select-rows-to-ingest#Limitations]] |
| s4 | Configure row filtering | L43-73 | prose, code:python | To configure a pipeline with row filtering, add the row_filter config to your pipeline specification. Contains code python. | [[dbx-select-rows-to-ingest#Configure row filtering]] |
| s5 | Examples | L74-156 | prose, callout, code:json×12 | *Salesforce *Ingest data after a certain system timestamp: *Ingest a specific row: *Google Analytics Numeric columns such as event_timestamp (a long) must use unquoted numeric literals in the filter value (for… Contains code json×12. | [[dbx-select-rows-to-ingest#Examples]] |
| s6 | Supported operators | L157-171 | prose, table | The following table shows which operators are supported for row filtering: Contains table columns Operator, Supported. | [[dbx-select-rows-to-ingest#Supported operators]] |
| s7 | Row filtering behavior in edge cases | L172-182 | prose, table | The following table describes row filtering behavior in edge case scenarios. Contains table columns Scenario, Behavior, Refresh required. | [[dbx-select-rows-to-ingest#Row filtering behavior in edge cases]] |
| s8 | Additional resources | L183-189 | list | Ingest data from Salesforce; Ingest data from ServiceNow; Ingest data from Google Analytics 4; Select columns to ingest | [[dbx-select-rows-to-ingest#Additional resources]] |
