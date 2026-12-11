---
doc_id: dbxdoc-read-and-write-json-files
title: "Read and write JSON files"
bronze: "bronze/databricks-docs-de-associate/Read and write JSON files.md"
bronze_sha1: b9bd3daca8b7
source_url: https://docs.databricks.com/aws/en/query/formats/json
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Read and write JSON files

Trang tài liệu chính thức Databricks (AWS). Learn how to read and write JSON files in Databricks using single-line and multi-line modes, with options for schema inference and rescued data. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | JSON (JavaScript Object Notation) is a widely used semi-structured format for data exchange and storage. | [[dbx-read-and-write-json-files#Giới thiệu]] |
| s1 | Prerequisites | L15-18 | prose | Databricks does not require additional configuration to use JSON files. | [[dbx-read-and-write-json-files#Prerequisites]] |
| s2 | Options | L19-22 | prose | Use the .option() and .options() methods of DataFrameReader and DataFrameWriter to configure JSON data sources. | [[dbx-read-and-write-json-files#Options]] |
| s3 | Usage | L23-26 | prose | The following examples use the Wanderbricks sample dataset to demonstrate reading and writing JSON files in single-line and multi-line modes using the Spark DataFrame API and SQL. | [[dbx-read-and-write-json-files#Usage]] |
| s4 | › Write and read JSON files | L27-56 | prose, code:python, code:scala | In single-line mode (the default), each line of the output contains one complete JSON object. Contains code python, scala. | [[dbx-read-and-write-json-files#Write and read JSON files]] |
| s5 | › Read multi-line JSON files | L57-82 | prose, code:python, code:scala, code:sql | In multi-line mode, a single JSON object can span multiple lines. Contains code python, scala, sql. | [[dbx-read-and-write-json-files#Read multi-line JSON files]] |
| s6 | › Read JSON files using SQL | L83-105 | prose, code:sql×2 | You can use the read_files table-valued function table-valued function in SQL to read JSON files. Contains code sql×2. | [[dbx-read-and-write-json-files#Read JSON files using SQL]] |
| s7 | › Specify character encoding | L106-133 | prose, code:python, code:scala, code:sql | By default, the charset of input files is detected automatically. Contains code python, scala, sql. | [[dbx-read-and-write-json-files#Specify character encoding]] |
| s8 | › Enable the rescued data column | L134-179 | prose, list, code:python×2, code:scala, code:sql | The rescued data column ensures that you never lose data during ETL. Contains code python×2, scala, sql. | [[dbx-read-and-write-json-files#Enable the rescued data column]] |
| s9 | Additional resources | L180-184 | list | Read and write Parquet files: If your workload is primarily analytical and read-heavy, Parquet's columnar layout offers more efficient query performance than JSON's row-based text format. | [[dbx-read-and-write-json-files#Additional resources]] |
