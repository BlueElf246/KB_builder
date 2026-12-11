---
doc_id: dbxdoc-get-started-using-copy-into-to-load-data
title: "Get started using COPY INTO to load data"
bronze: "bronze/databricks-docs-de-associate/Get started using COPY INTO to load data.md"
bronze_sha1: 7584a8b7e037
source_url: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Get started using COPY INTO to load data

Trang tài liệu chính thức Databricks (AWS). Use the COPY INTO SQL command to load data incrementally and idempotently from cloud storage into a Delta table in Databricks SQL. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "COPY INTO load incremental từ cloud object storage vào bảng UC" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-27 | prose, list, callout | You can use the COPY INTO SQL command to load data from a file location into a Delta table. | [[dbx-get-started-using-copy-into-to-load-data#Giới thiệu]] |
| s1 | Prerequisites | L28-31 | prose | An account administrator must follow the steps in Configure data access for ingestion to configure access to data in cloud object storage before users can load data using COPY INTO. | [[dbx-get-started-using-copy-into-to-load-data#Prerequisites]] |
| s2 | Load data into a schemaless Delta Lake table | L32-109 | prose, callout, code:sql, code:python, code:r, code:scala | In Databricks Runtime 11.3 LTS and above, you can create empty placeholder Delta tables so that the schema is inferred during a COPY INTO command by setting mergeSchema to true in COPY_OPTIONS. Contains code sql, python, r, scala. | [[dbx-get-started-using-copy-into-to-load-data#Load data into a schemaless Delta Lake table]] |
| s3 | Set schema and load data into a Delta Lake table | L110-245 | prose, code:sql×2, code:python×2, code:r×2, code:scala×2 | The following example creates a Delta table and uses the COPY INTO SQL command to load sample data from the Wanderbricks data set into the table. Contains code sql×2, python×2, r×2, scala×2. | [[dbx-get-started-using-copy-into-to-load-data#Set schema and load data into a Delta Lake table]] |
| s4 | Clean up metadata files | L246-249 | prose | You can run VACUUM to clean up unreferenced metadata files created by COPY INTO in Databricks Runtime 15.2 and above. | [[dbx-get-started-using-copy-into-to-load-data#Clean up metadata files]] |
| s5 | Additional resources | L250-255 | list | Load data using COPY INTO with Unity Catalog volumes or external locations; Common data loading patterns using COPY INTO. | [[dbx-get-started-using-copy-into-to-load-data#Additional resources]] |
