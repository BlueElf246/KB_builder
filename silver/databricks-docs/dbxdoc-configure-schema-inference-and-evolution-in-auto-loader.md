---
doc_id: dbxdoc-configure-schema-inference-and-evolution-in-auto-loader
title: "Configure schema inference and evolution in Auto Loader"
bronze: "bronze/databricks-docs-de-associate/Configure schema inference and evolution in Auto Loader.md"
bronze_sha1: 07d898003530
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Configure schema inference and evolution in Auto Loader

Trang tài liệu chính thức Databricks (AWS). Learn how schema inference and evolution work in Auto Loader. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-29 | prose, table | You can configure Auto Loader to automatically detect the schema of loaded data, allowing you to initialize tables without explicitly declaring the data schema and evolve the table schema as new columns are introduced. Contains table columns File format, Supported versions. | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#Giới thiệu]] |
| s1 | Syntax for schema inference and evolution | L30-65 | prose, callout, code:python, code:scala | Specifying a target directory for the cloudFiles.schemaLocation option enables schema inference and evolution. Contains code python, scala. | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#Syntax for schema inference and evolution]] |
| s2 | How does Auto Loader schema inference work? | L66-90 | prose, list, table | To infer the schema when first reading data, Auto Loader samples the first 50 GB or 1000 files that it discovers, whichever limit is crossed first. Contains table columns File format, Default inferred data type. | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema inference work?]] |
| s3 | How does Auto Loader schema evolution work? | L91-111 | prose, table, callout | Auto Loader detects the addition of new columns as it processes your data. Contains table columns Mode, Behavior on reading new column. | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema evolution work?]] |
| s4 | How do partitions work with Auto Loader? | L112-119 | prose | Auto Loader attempts to infer partition columns from the underlying directory structure of the data if the data is laid out in Hive style partitioning. | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#How do partitions work with Auto Loader?]] |
| s5 | What is the rescued data column? | L120-135 | prose, list | When Auto Loader infers the schema, Auto Loader automatically adds a rescued data column to your schema as _rescued_data. | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#What is the rescued data column?]] |
| s6 | Change case-sensitive behavior | L136-141 | prose | Unless case sensitivity is enabled, Auto Loader considers the columns abc, Abc, and ABC the same column for the purposes of schema inference. | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#Change case-sensitive behavior]] |
| s7 | Override schema inference with schema hints | L142-246 | prose, callout, code:python×3, code:text×4 | You can use schema hints to enforce the schema information that you know and expect on an inferred schema. Contains code python×3, text×4. | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#Override schema inference with schema hints]] |
| s8 | Next steps | L247-252 | list | Review Auto Loader; Configure Auto Loader for production workloads; Explore Common data loading patterns | [[dbx-configure-schema-inference-and-evolution-in-auto-loader#Next steps]] |
