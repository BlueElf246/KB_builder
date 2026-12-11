---
doc_id: dbxdoc-ingest-data-as-semi-structured-variant-type
title: "Ingest data as semi-structured variant type"
bronze: "bronze/databricks-docs-de-associate/Ingest data as semi-structured variant type.md"
bronze_sha1: 740c92d2be18
source_url: https://docs.databricks.com/aws/en/ingestion/variant
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Ingest data as semi-structured variant type

Trang tài liệu chính thức Databricks (AWS). Learn about using the VARIANT type for ingesting semi-structured data. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-22 | prose, table | In Databricks Runtime 15.3 and above, you can use the VARIANT type to ingest semi-structured data. Contains table columns File format, Supported Databricks Runtime version. | [[dbx-ingest-data-as-semi-structured-variant-type#Giới thiệu]] |
| s1 | Create a table with a variant column | L23-46 | prose, list, callout, code:sql×2 | VARIANT is a standard SQL type in Databricks Runtime 15.3 and above and is supported by tables backed by Delta Lake. Contains code sql×2. | [[dbx-ingest-data-as-semi-structured-variant-type#Create a table with a variant column]] |
| s2 | Insert data using parse_json | L47-72 | prose, code:sql, code:python | If the target table already contains a column encoded as VARIANT, you can use parse_json to insert JSON string records as VARIANT. Contains code sql, python. | [[dbx-ingest-data-as-semi-structured-variant-type#Insert data using parse_json]] |
| s3 | Insert data using from_xml | L73-98 | prose, code:sql, code:python | If the target table already contains a column encoded as VARIANT, you can use from_xml to insert XML string records as VARIANT. Contains code sql, python. | [[dbx-ingest-data-as-semi-structured-variant-type#Insert data using from_xml]] |
| s4 | Insert data using from_csv | L99-126 | prose, code:sql, code:python | If the target table already contains a column encoded as VARIANT, you can use from_csv to insert CSV string records as VARIANT. Contains code sql, python. | [[dbx-ingest-data-as-semi-structured-variant-type#Insert data using from_csv]] |
| s5 | Ingest data from cloud object storage as variant | L127-188 | prose, list, callout, code:python×2 | Auto Loader can be used to load all data from the supported file sources as a single VARIANT column in a target table. Contains code python×2. | [[dbx-ingest-data-as-semi-structured-variant-type#Ingest data from cloud object storage as variant]] |
| s6 | Use COPY INTO with variant | L189-203 | prose, code:sql | Databricks recommends using Auto Loader over COPY INTO when available. Contains code sql. | [[dbx-ingest-data-as-semi-structured-variant-type#Use COPY INTO with variant]] |
| s7 | Stream Kafka data as variant | L204-228 | prose, code:python | Many Kafka streams encode their payloads using JSON. Contains code python. | [[dbx-ingest-data-as-semi-structured-variant-type#Stream Kafka data as variant]] |
| s8 | Next steps | L229-234 | list | Query variant data. Configure Variant type support for Apache Iceberg and Delta Lake. | [[dbx-ingest-data-as-semi-structured-variant-type#Next steps]] |
