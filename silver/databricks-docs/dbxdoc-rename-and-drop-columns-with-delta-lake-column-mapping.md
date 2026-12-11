---
doc_id: dbxdoc-rename-and-drop-columns-with-delta-lake-column-mapping
title: "Rename and drop columns with Delta Lake column mapping"
bronze: "bronze/databricks-docs-de-associate/Rename and drop columns with Delta Lake column mapping.md"
bronze_sha1: b5636fc06dd3
source_url: https://docs.databricks.com/aws/en/tables/features/column-mapping
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-12-07
---

# Rename and drop columns with Delta Lake column mapping

Trang tài liệu chính thức Databricks (AWS). Delta Lake column mapping on Databricks enables metadata-only column renames and drops without rewriting data files, and supports special characters in column names.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Delta Lake column mapping enables metadata-only changes to rename or drop columns without rewriting data files. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Giới thiệu]] |
| s1 | Prerequisites | L15-23 | prose, list | Before enabling column mapping, review the Limitations. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Prerequisites]] |
| s2 | Enable column mapping | L24-48 | prose, code:sql×2 | Use the following command to enable column mapping with id mode on a new table: Use the following command to enable column mapping with name mode on an existing table: For details on column mapping modes, see Column… Contains code sql×2. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Enable column mapping]] |
| s3 | Rename a column | L49-58 | prose, code:sql | When column mapping is enabled for a Delta Lake table, you can rename a column: For more examples, see Update table schemas with schema evolution. Contains code sql. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Rename a column]] |
| s4 | Drop columns | L59-69 | prose, code:sql | When column mapping is enabled for a Delta Lake table, you can drop one or more columns: For more details, see Update table schemas with schema evolution. Contains code sql. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Drop columns]] |
| s5 | Column mapping modes | L70-80 | prose, list, callout | The delta.columnMapping.mode table property enables metadata-only changes to mark columns as deleted or renamed without rewriting data files. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Column mapping modes]] |
| s6 | Supported characters in column names | L81-84 | prose | When column mapping is enabled for a Delta Lake table, you can include spaces and any of these characters in column names: ,;{}()\n\t=. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Supported characters in column names]] |
| s7 | Remove column mapping | L85-105 | prose, list, callout, code:sql | Removing column mapping rewrites all data files to replace physical column names with logical names. Contains code sql. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Remove column mapping]] |
| s8 | › Maintain compatibility | L106-114 | prose, callout | In Databricks Runtime 15.4 LTS and above, you can use the DROP FEATURE command to remove column mapping and downgrade the table protocol, maintaining compatibility with readers using Databricks Runtime 10.3 and below. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Maintain compatibility]] |
| s9 | Column mapping and streaming | L115-118 | prose | Non-additive schema changes, such as column renames or drops, can break streaming reads. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Column mapping and streaming]] |
| s10 | › Configuration | L119-128 | prose, list | When configuring schemaTrackingLocation: Each streaming read from a source table must have its own schemaTrackingLocation. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Configuration]] |
| s11 | › Enable column mapping on an active stream | L129-139 | prose, list | To enable column mapping on an active streaming job: Stop the stream; Enable column mapping on the table; Restart the stream (first restart - initializes column mapping); Restart the stream again (second restart -… | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Enable column mapping on an active stream]] |
| s12 | › Example | L140-155 | prose, code:python | To specify a schemaTrackingLocation for a streaming read from a Delta Lake table with column mapping, use the following example: Contains code python. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Example]] |
| s13 | Limitations | L156-163 | prose, list | Enabling column mapping might break the following: Legacy workloads that rely on directory names for reading Delta Lake tables. | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Limitations]] |
| s14 | Additional resources | L164-170 | list | Update table schemas with schema evolution; Delta Lake feature compatibility and protocols; Use change data feed on Databricks; When to partition tables on Databricks | [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping#Additional resources]] |
