---
doc_id: dbxdoc-read-files-table-valued-function
title: "read_files table-valued function"
bronze: "bronze/databricks-docs-de-associate/read_files table-valued function.md"
bronze_sha1: 11fe1872bc8b
source_url: https://docs.databricks.com/aws/en/sql/language-manual/functions/read_files
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-07
---

# read_files table-valued function

Trang tài liệu chính thức Databricks (AWS). Learn the syntax of the read\\_files function of the SQL language in Databricks SQL and Databricks Runtime.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-21 | prose, callout | *Applies to: check marked yes Databricks SQL check marked yes Databricks Runtime 13.3 LTS and above Reads files under a provided location and returns the data in tabular form. | [[dbx-read-files-table-valued-function#Giới thiệu]] |
| s1 | Syntax | L22-27 | code:text | Contains code text. | [[dbx-read-files-table-valued-function#Syntax]] |
| s2 | Arguments | L28-35 | prose, list | This function requires named parameter invocation for the option keys. | [[dbx-read-files-table-valued-function#Arguments]] |
| s3 | Returns | L36-49 | prose, list, table | A table containing the data from files read under the given path. Contains table columns Column, Type, Description. | [[dbx-read-files-table-valued-function#Returns]] |
| s4 | _metadata column | L50-69 | prose, table, code:sql | read_files exposes a _metadata column with file-level metadata. Contains table columns Field, Type, Description; code sql. | [[dbx-read-files-table-valued-function#_metadata column]] |
| s5 | File discovery | L70-73 | prose | read_files can read an individual file or read files under a provided directory. | [[dbx-read-files-table-valued-function#File discovery]] |
| s6 | › Filtering directories or files using glob patterns | L74-108 | prose, table | Glob patterns can be used for filtering directories and files when provided in the path. Contains table columns Pattern, Description. | [[dbx-read-files-table-valued-function#Filtering directories or files using glob patterns]] |
| s7 | Schema inference | L109-116 | prose | The schema of the files can be explicitly provided to read_files with the schema option. | [[dbx-read-files-table-valued-function#Schema inference]] |
| s8 | › Partition schema inference | L117-128 | prose | read_files can also infer *partitioning columns* if files are stored under *Hive-style partitioned* directories, that is /column_name=column_value/. | [[dbx-read-files-table-valued-function#Partition schema inference]] |
| s9 | Authentication for cloud storage | L129-132 | prose | read_files reads files from Unity Catalog external locations or Unity Catalog volumes (both managed and external). | [[dbx-read-files-table-valued-function#Authentication for cloud storage]] |
| s10 | Usage in streaming tables | L133-138 | prose | read_files can be used in streaming tables to ingest files into Delta Lake. | [[dbx-read-files-table-valued-function#Usage in streaming tables]] |
| s11 | Options | L139-144 | list | Basic options; Format-specific options; Streaming options | [[dbx-read-files-table-valued-function#Options]] |
| s12 | › Basic options | L145-155 | table | Contains table columns Option, Type, Description, Default value. | [[dbx-read-files-table-valued-function#Basic options]] |
| s13 | › Format-specific options | L156-159 | prose | For options specific to each file format (JSON, CSV, XML, Parquet, Avro, text, ORC, and binary), see DataFrameReader options. | [[dbx-read-files-table-valued-function#Format-specific options]] |
| s14 | › Streaming options | L160-172 | prose, table | These options apply when using read_files inside a streaming table or streaming query. Contains table columns Option, Type, Description, Default value. | [[dbx-read-files-table-valued-function#Streaming options]] |
| s15 | Examples | L173-221 | code:sql | Contains code sql. | [[dbx-read-files-table-valued-function#Examples]] |
| s16 | › Work with unstructured files | L222-323 | prose, code:sql×6 | The following examples use BINARYFILE format to read and filter unstructured files stored in Unity Catalog volumes, and combine read_files with AI functions to process file contents. Contains code sql×6. | [[dbx-read-files-table-valued-function#Work with unstructured files]] |
| s17 | Related functions | L324-327 | list | list_files table-valued function | [[dbx-read-files-table-valued-function#Related functions]] |
| s18 | Related articles | L328-332 | list | CREATE STREAMING TABLE; read_kafka table-valued function | [[dbx-read-files-table-valued-function#Related articles]] |
