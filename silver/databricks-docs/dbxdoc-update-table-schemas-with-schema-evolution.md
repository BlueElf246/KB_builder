---
doc_id: dbxdoc-update-table-schemas-with-schema-evolution
title: "Update table schemas with schema evolution"
bronze: "bronze/databricks-docs-de-associate/Update table schemas with schema evolution.md"
bronze_sha1: c446ad7fffdf
source_url: https://docs.databricks.com/aws/en/tables/update-schema
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Update table schemas with schema evolution

Trang tài liệu chính thức Databricks (AWS). Databricks supports explicit DDL and automatic schema evolution to add, rename, reorder, drop, or change columns in Delta Lake and Apache Iceberg tables. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Auto Loader: schema enforcement/evolution, directory listing vs file notification" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-26 | prose, list, callout | Tables support schema evolution, allowing modifications to table structure as data requirements change. | [[dbx-update-table-schemas-with-schema-evolution#Giới thiệu]] |
| s1 | Manual schema changes | L27-30 | prose | Use ALTER TABLE statements to explicitly change a table's schema without writing new data. | [[dbx-update-table-schemas-with-schema-evolution#Manual schema changes]] |
| s2 | › Add columns | L31-42 | prose, code:sql | Use ALTER TABLE ... ADD COLUMNS to add one or more columns to an existing table, optionally specifying position and a comment: By default, nullability is true. Contains code sql. | [[dbx-update-table-schemas-with-schema-evolution#Add columns]] |
| s3 | › › Example: Add nested fields | L43-90 | prose, list, code:sql×2, code:text×2 | To add a column to a nested field, use: For example, if you have a table with this schema: After running ALTER TABLE boxes ADD COLUMNS (colB.nested STRING AFTER field1), the schema changes to: To add a field to a… Contains code sql×2, text×2. | [[dbx-update-table-schemas-with-schema-evolution#Example: Add nested fields]] |
| s4 | › Change column comments and ordering | L91-98 | prose, code:sql | Use ALTER TABLE ... ALTER COLUMN to update a column's comment or reorder it relative to other columns: Contains code sql. | [[dbx-update-table-schemas-with-schema-evolution#Change column comments and ordering]] |
| s5 | › › Example: Change nested fields | L99-126 | prose, code:sql, code:text×2 | To change a column in a nested field, use: For example, if you have a table with this schema: After running ALTER TABLE boxes ALTER COLUMN colB.field2 FIRST, the schema changes to: Contains code sql, text×2. | [[dbx-update-table-schemas-with-schema-evolution#Example: Change nested fields]] |
| s6 | › Replace columns | L127-134 | prose, code:sql | Use ALTER TABLE ... REPLACE COLUMNS to redefine the full column list of a table, including adding, removing, reordering, or renaming columns in a single operation: Contains code sql. | [[dbx-update-table-schemas-with-schema-evolution#Replace columns]] |
| s7 | › › Example: Replace nested fields | L135-164 | prose, code:sql, code:text×2 | For example, when running the following DDL: If you have a table with this schema: The schema changes to: Contains code sql, text×2. | [[dbx-update-table-schemas-with-schema-evolution#Example: Replace nested fields]] |
| s8 | › Rename columns | L165-174 | prose, code:sql | To rename columns without rewriting any of the columns' existing data, you must enable column mapping for the table. Contains code sql. | [[dbx-update-table-schemas-with-schema-evolution#Rename columns]] |
| s9 | › › Example: Rename nested fields | L175-210 | prose, code:sql×2, code:text×2 | To rename a nested field: For example, when you run the following command: If you have a table with this schema: The schema changes to: See Rename and drop columns with Delta Lake column mapping. Contains code sql×2, text×2. | [[dbx-update-table-schemas-with-schema-evolution#Example: Rename nested fields]] |
| s10 | › Drop columns | L211-232 | prose, callout, code:sql×2 | To drop columns as a metadata-only operation without rewriting any data files, you must enable column mapping for the table. Contains code sql×2. | [[dbx-update-table-schemas-with-schema-evolution#Drop columns]] |
| s11 | › Change column type or name | L233-260 | prose, code:python×2 | You can change a column's type or name or drop a column by rewriting the table. Contains code python×2. | [[dbx-update-table-schemas-with-schema-evolution#Change column type or name]] |
| s12 | Enable schema evolution | L261-275 | prose, list | Use WITH SCHEMA EVOLUTION or set mergeSchema to true to make schema changes based on the schema of the data you want to INSERT or MERGE into an existing table. | [[dbx-update-table-schemas-with-schema-evolution#Enable schema evolution]] |
| s13 | › Enable schema evolution for writes to add new columns | L276-285 | prose, list | When schema evolution is enabled, columns that are present in the source query but missing from the target table are automatically added as part of a write transaction. | [[dbx-update-table-schemas-with-schema-evolution#Enable schema evolution for writes to add new columns]] |
| s14 | › › INSERT with schema evolution using SQL | L286-300 | prose, code:sql | In Databricks Runtime 18.1 and above, use the WITH SCHEMA EVOLUTION clause in INSERT statements to enable schema evolution: If the query on source_table returns columns that don't exist in the target table, those… Contains code sql. | [[dbx-update-table-schemas-with-schema-evolution#INSERT with schema evolution using SQL]] |
| s15 | › › INSERT with schema evolution using DataFrame API | L301-327 | prose, code:python, code:scala | The following example demonstrates using the mergeSchema option with a batch write operation: *Python *Scala Contains code python, scala. | [[dbx-update-table-schemas-with-schema-evolution#INSERT with schema evolution using DataFrame API]] |
| s16 | › › INSERT with schema evolution with Structured Streaming | L328-345 | prose, code:python | The following example demonstrates using the mergeSchema option with Auto Loader for Structured Streaming. Contains code python. | [[dbx-update-table-schemas-with-schema-evolution#INSERT with schema evolution with Structured Streaming]] |
| s17 | › Automatic schema evolution for merge | L346-394 | prose, list, callout, code:sql×3 | For MERGE, schema evolution allows you to resolve schema mismatches between the target and source table. Contains code sql×3. | [[dbx-update-table-schemas-with-schema-evolution#Automatic schema evolution for merge]] |
| s18 | › › MERGE with schema evolution using SQL, Python, and Scala | L395-444 | prose, code:sql, code:python, code:scala | In Databricks Runtime 15.4 LTS and above, you can specify schema evolution in a merge statement using SQL or table APIs: *SQL *Python *Scala Contains code sql, python, scala. | [[dbx-update-table-schemas-with-schema-evolution#MERGE with schema evolution using SQL, Python, and Scala]] |
| s19 | › › Example operations of MERGE with schema evolution | L445-457 | prose, table | Here are a few examples of the effects of MERGE operation with and without schema evolution. Contains table columns Columns, Query (in SQL), Behavior without schema evolution (default), Behavior with schema evolution. | [[dbx-update-table-schemas-with-schema-evolution#Example operations of MERGE with schema evolution]] |
| s20 | › Exclude columns with merge | L458-465 | prose | In Databricks Runtime 12.2 LTS and above, you can use EXCEPT clauses in merge conditions to explicitly exclude columns. | [[dbx-update-table-schemas-with-schema-evolution#Exclude columns with merge]] |
| s21 | › › Examples of EXCLUDE with MERGE | L466-474 | prose, table | The following examples demonstrate this syntax: Contains table columns Columns, Query (in SQL), Behavior without schema evolution (default), Behavior with schema evolution. | [[dbx-update-table-schemas-with-schema-evolution#Examples of EXCLUDE with MERGE]] |
| s22 | › Enable schema evolution with Spark configuration (legacy) | L475-506 | prose, callout, code:python, code:scala, code:sql | You can set the Spark configuration spark.databricks.delta.schema.autoMerge.enabled to true to enable schema evolution for all write operations in the current SparkSession: *Python *Scala *SQL Databricks doesn't… Contains code python, scala, sql. | [[dbx-update-table-schemas-with-schema-evolution#Enable schema evolution with Spark configuration (legacy)]] |
| s23 | Replace table schema | L507-519 | prose, callout, code:python | By default, overwriting the data in a table doesn't overwrite the schema. Contains code python. | [[dbx-update-table-schemas-with-schema-evolution#Replace table schema]] |
