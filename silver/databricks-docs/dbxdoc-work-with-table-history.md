---
doc_id: dbxdoc-work-with-table-history
title: "Work with table history"
bronze: "bronze/databricks-docs-de-associate/Work with table history.md"
bronze_sha1: 66426d76d242
source_url: https://docs.databricks.com/aws/en/tables/history
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Work with table history

Trang tài liệu chính thức Databricks (AWS). Audit every write to a Delta Lake or Apache Iceberg table with DESCRIBE HISTORY, query earlier versions with time travel, and restore a table to a past state. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-17 | prose, callout | For Apache Iceberg and Delta Lake tables, each operation that modifies a table creates a new table version. | [[dbx-work-with-table-history#Giới thiệu]] |
| s1 | Retrieve table history | L18-40 | prose, callout, code:sql | Run the DESCRIBE HISTORY command to retrieve information including the operations, user, and timestamp for each write to a table. Contains code sql. | [[dbx-work-with-table-history#Retrieve table history]] |
| s2 | Identify the type of OPTIMIZE operation | L41-70 | prose, code:sql | Auto compaction, liquid clustering, and Z-ordering all appear in table history as OPTIMIZE operations. Contains code sql. | [[dbx-work-with-table-history#Identify the type of OPTIMIZE operation]] |
| s3 | › Auto compaction | L71-84 | prose, code:text | Auto compaction sets the auto parameter to true. Contains code text. | [[dbx-work-with-table-history#Auto compaction]] |
| s4 | › Liquid clustering | L85-98 | prose, code:text | Liquid clustering populates the clusterBy parameter with the clustering column names. Contains code text. | [[dbx-work-with-table-history#Liquid clustering]] |
| s5 | › Z-ordering | L99-110 | prose, code:text | Z-ordering populates the zOrderBy parameter with the Z-order column names. Contains code text. | [[dbx-work-with-table-history#Z-ordering]] |
| s6 | › Operation scope | L111-125 | prose, list, code:text | The predicate parameter indicates whether the operation ran on the full table or only part of it: An empty predicate array ([]) means the operation ran on the entire table. Contains code text. | [[dbx-work-with-table-history#Operation scope]] |
| s7 | Time travel | L126-137 | prose, list, callout | Time travel supports querying previous table versions based on timestamp or table version (as recorded in the transaction log). | [[dbx-work-with-table-history#Time travel]] |
| s8 | › Time travel syntax | L138-188 | prose, list, code:sql×2, code:python×2 | You query a table with time travel by adding a clause after the table name specification. Contains code sql×2, python×2. | [[dbx-work-with-table-history#Time travel syntax]] |
| s9 | › In-commit timestamps | L189-200 | prose | In-commit timestamps record commit timestamps in the Delta Lake transaction log. | [[dbx-work-with-table-history#In-commit timestamps]] |
| s10 | › Configure data retention for time travel queries | L201-220 | prose, list, callout | To query a previous table version, you must retain *both* the log and the data files for that version: Data files are deleted when VACUUM runs against a table. | [[dbx-work-with-table-history#Configure data retention for time travel queries]] |
| s11 | › Time travel examples | L221-254 | prose, code:sql×3 | To fix accidental deletes to a table for the user 111: To fix accidental incorrect updates to a table: To query the number of new customers added over the last week: Contains code sql×3. | [[dbx-work-with-table-history#Time travel examples]] |
| s12 | Transaction log checkpoints | L255-262 | prose | The transaction log records table versions as JSON files within the transaction log directory alongside table data. | [[dbx-work-with-table-history#Transaction log checkpoints]] |
| s13 | Restore a table to an earlier state | L263-281 | prose, list, code:sql | Use the RESTORE command to restore a table to a previous version or timestamp, including for these scenarios: You can restore an already restored table. Contains code sql. | [[dbx-work-with-table-history#Restore a table to an earlier state]] |
| s14 | › Streaming behavior | L282-298 | prose, table | Restore is a data-changing operation and might result in duplicate data for downstream workloads. Contains table columns Table version, Operation, Log updates, Records in data change log updates. | [[dbx-work-with-table-history#Streaming behavior]] |
| s15 | › Restore metrics | L299-311 | prose, list, image | After completing, RESTORE reports the following metrics as a single row DataFrame: table_size_after_restore: The size of the table after restoring. | [[dbx-work-with-table-history#Restore metrics]] |
| s16 | Find the last commit version | L312-340 | prose, callout, code:sql, code:python, code:scala | To get the version number of the last commit written by the current SparkSession across all threads and all tables, query the SQL configuration spark.databricks.<format>.lastCommitVersionInSession. Contains code sql, python, scala. | [[dbx-work-with-table-history#Find the last commit version]] |
