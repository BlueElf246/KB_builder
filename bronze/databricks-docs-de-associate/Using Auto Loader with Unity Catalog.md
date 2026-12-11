---
title: "Using Auto Loader with Unity Catalog"
source: "https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/unity-catalog"
author:
published: 2026-11-11
created: 2026-11-30
description: "Use Auto Loader for incremental data ingestion from external locations or to tables managed by Unity Catalog."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
Auto Loader can securely ingest data from external locations configured with Unity Catalog. To learn more about securely connecting storage with Unity Catalog, see [Connect to cloud object storage using Unity Catalog](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/). Auto Loader relies on Structured Streaming for incremental processing; for recommendations and limitations see [Using Unity Catalog with Structured Streaming](https://docs.databricks.com/aws/en/structured-streaming/unity-catalog).

> [!note]
> In Databricks Runtime 11.3 LTS and above, you can use Auto Loader with either standard or dedicated access modes (formerly shared and single-user access modes).
> 
> Directory listing mode is supported by default.

## Specify locations for Auto Loader resources for Unity Catalog

The Unity Catalog security model assumes that all storage locations referenced in a workload will be managed by Unity Catalog. Databricks recommends always storing checkpoint and schema evolution information in storage locations managed by Unity Catalog. Unity Catalog does not allow you to nest checkpoint or schema inference and evolution files under the table directory.

## Ingest data from cloud storage using Unity Catalog

The following examples assume the executing user has `READ FILES` permissions on the external location, owner privileges on the target tables, and the following configurations and grants.

| Storage location | Grant |
| --- | --- |
| `s3://autoloader-source/json-data` | `READ FILES` |
| `s3://dev-bucket` | `READ FILES`, `WRITE FILES`, `CREATE TABLE` |

## Use Auto Loader to load to a Unity Catalog managed table

The following examples demonstrate how to use Auto Loader to ingest data to a Unity Catalog managed table.

**Python**

```python
checkpoint_path = "s3://dev-bucket/_checkpoint/dev_table"

(spark.readStream
  .format("cloudFiles")
  .option("cloudFiles.format", "json")
  .option("cloudFiles.schemaLocation", checkpoint_path)
  .load("s3://autoloader-source/json-data")
  .writeStream
  .option("checkpointLocation", checkpoint_path)
  .trigger(availableNow=True)
  .toTable("dev_catalog.dev_database.dev_table"))
```

**SQL**

```sql
CREATE OR REFRESH STREAMING TABLE dev_catalog.dev_database.dev_table
AS SELECT * FROM STREAM read_files(
  's3://autoloader-source/json-data',
  format => 'json'
);
```

When you use `read_files` in a `CREATE STREAMING TABLE` statement inside Lakeflow pipelines, checkpoint and schema locations are managed automatically.

## Use Auto Loader to load to a Unity Catalog external table

To keep data in a specific storage location, use a Unity Catalog external table instead of a managed table. For example, use an external table to share data with non-Databricks clients or to register existing data. With external tables, you set the storage path. See [Work with external tables](https://docs.databricks.com/aws/en/tables/external).

To use Auto Loader with a Unity Catalog external table, first register the table with `CREATE TABLE ... LOCATION`, then stream into it by name. The table location must be inside an [external location](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/#external-locations) where you have `CREATE EXTERNAL TABLE` permissions. The checkpoint location must also live in a Unity Catalog-managed external location. Use a separate path from the table data.

```python
checkpoint_path = "s3://dev-bucket/_checkpoint/dev_table"
table_path = "s3://dev-bucket/external/dev_table"

# One-time: register the external table in UC.
spark.sql(f"""
  CREATE TABLE IF NOT EXISTS dev_catalog.dev_database.dev_table
  USING DELTA
  LOCATION '{table_path}'
""")

(spark.readStream
  .format("cloudFiles")
  .option("cloudFiles.format", "json")
  .option("cloudFiles.schemaLocation", checkpoint_path)
  .load("s3://autoloader-source/json-data")
  .writeStream
  .option("checkpointLocation", checkpoint_path)
  .trigger(availableNow=True)
  .toTable("dev_catalog.dev_database.dev_table"))
```
