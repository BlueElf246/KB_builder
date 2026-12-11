---
doc_id: dbxdoc-query-based-connectors
title: "Query-based connectors"
bronze: "bronze/databricks-docs-de-associate/Query-based connectors.md"
bronze_sha1: 8d9d128ff08d
source_url: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/query-based-overview
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-03
---

# Query-based connectors

Trang tài liệu chính thức Databricks (AWS). Learn how query-based connectors in Lakeflow Connect ingest database data by querying the source directly using a cursor column, without CDC or an ingestion gateway.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-16 | prose | Query-based connectors in Lakeflow Connect ingest data from databases by querying the source directly, without requiring change data capture (CDC) configuration. | [[dbx-query-based-connectors#Giới thiệu]] |
| s1 | How it works | L17-24 | prose | On each pipeline run, a query-based connector queries the source database and retrieves all rows whose cursor column value is greater than the high-water mark from the previous run. | [[dbx-query-based-connectors#How it works]] |
| s2 | Query-based connectors compared to CDC database connectors | L25-35 | prose, list | Query-based connectors differ from CDC database connectors in the following ways: No ingestion gateway: CDC connectors require a gateway to capture binlog events. | [[dbx-query-based-connectors#Query-based connectors compared to CDC database connectors]] |
| s3 | Supported ingestion approaches | L36-44 | prose, table | Query-based connectors support multiple ingestion approaches. Contains table columns Approach, How it connects, Required parameters. | [[dbx-query-based-connectors#Supported ingestion approaches]] |
| s4 | Supported sources | L45-61 | prose, list | The following database sources are supported. | [[dbx-query-based-connectors#Supported sources]] |
| s5 | Supported interfaces | L62-65 | prose | You can use the Databricks UI or Declarative Automation Bundles to create query-based pipelines. | [[dbx-query-based-connectors#Supported interfaces]] |
| s6 | Compute requirements | L66-71 | prose | Query-based ingestion pipelines run on serverless compute by default, though classic compute deployments are also supported. | [[dbx-query-based-connectors#Compute requirements]] |
| s7 | History tracking (SCD) modes | L72-79 | prose, list | Query-based connectors support the following history tracking modes—also known as slowly changing dimension (SCD) modes—for destination tables: SCD_TYPE_1: Overwrites the existing row in the destination table with… | [[dbx-query-based-connectors#History tracking (SCD) modes]] |
| s8 | Schema evolution | L80-83 | prose | Query-based connectors handle schema evolution the same way as other managed connectors in Lakeflow Connect. | [[dbx-query-based-connectors#Schema evolution]] |
