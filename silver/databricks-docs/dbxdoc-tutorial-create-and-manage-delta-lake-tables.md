---
doc_id: dbxdoc-tutorial-create-and-manage-delta-lake-tables
title: "Tutorial: Create and manage Delta Lake tables"
bronze: "bronze/databricks-docs-de-associate/Tutorial Create and manage Delta Lake tables.md"
bronze_sha1: 2a4b3bcc4de0
source_url: https://docs.databricks.com/aws/en/delta/tutorial
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Tutorial: Create and manage Delta Lake tables

Trang tài liệu chính thức Databricks (AWS). Create, upsert, read, write, update, delete, display history, query using time travel, optimize, liquid clustering, and clean up operations for Delta Lake tables. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This tutorial demonstrates common Delta Lake table operations using sample data. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Giới thiệu]] |
| s1 | Prerequisites | L15-45 | prose, list | To complete this tutorial, you need: Permission to use an existing compute resource or create a new compute resource. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Prerequisites]] |
| s2 | Create a table | L46-180 | prose, callout, code:python×2, code:scala×2, code:sql×2 | Create a new Unity Catalog managed table named workspace.default.people_10k from person_10000.csv. Contains code python×2, scala×2, sql×2. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Create a table]] |
| s3 | Upsert to a table | L181-317 | prose, code:python, code:scala, code:sql | Modify existing records in a table or add new ones using an operation called *upsert*. Contains code python, scala, sql. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Upsert to a table]] |
| s4 | Read a table | L318-341 | prose, code:python, code:scala, code:sql | Use the table name or path to access data in Delta Lake tables. Contains code python, scala, sql. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Read a table]] |
| s5 | Write to a table | L342-440 | prose, code:python×2, code:scala×2, code:sql×2 | Delta Lake uses the standard syntax for writing data to tables. Contains code python×2, scala×2, sql×2. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Write to a table]] |
| s6 | Update a table | L441-514 | prose, code:python, code:scala, code:sql | Update data in a Delta Lake table based on a predicate. Contains code python, scala, sql. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Update a table]] |
| s7 | Delete from a table | L515-569 | prose, callout, code:python, code:scala, code:sql | Remove data that matches a predicate from a Delta Lake table. Contains code python, scala, sql. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Delete from a table]] |
| s8 | Display table history | L570-597 | prose, code:python, code:scala, code:sql | Use the DeltaTable.history method in Python and Scala and the DESCRIBE HISTORY statement in SQL to view the provenance information for each write to a table. Contains code python, scala, sql. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Display table history]] |
| s9 | Query an earlier version of the table using time travel | L598-691 | prose, code:python×2, code:scala×2, code:sql×2 | Query an older snapshot of a Delta Lake table using Delta Lake time travel. Contains code python×2, scala×2, sql×2. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Query an earlier version of the table using time travel]] |
| s10 | Optimize a table | L692-722 | prose, callout, code:python, code:scala, code:sql | Multiple changes to a table can create several small files, which slows read query performance. Contains code python, scala, sql. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Optimize a table]] |
| s11 | Use liquid clustering | L723-747 | prose, code:python, code:scala, code:sql | To further improve read performance, use liquid clustering to colocate related data. Contains code python, scala, sql. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Use liquid clustering]] |
| s12 | Clean up snapshots with the vacuum operation | L748-777 | prose, code:python, code:scala, code:sql | Delta Lake has snapshot isolation for reads, which means that it is safe to run an optimize operation while other users or jobs are querying the table. Contains code python, scala, sql. | [[dbx-tutorial-create-and-manage-delta-lake-tables#Clean up snapshots with the vacuum operation]] |
| s13 | Additional resources | L778-783 | list | Use liquid clustering for tables; Best practices: Delta Lake; What is Delta Lake in Databricks? | [[dbx-tutorial-create-and-manage-delta-lake-tables#Additional resources]] |
