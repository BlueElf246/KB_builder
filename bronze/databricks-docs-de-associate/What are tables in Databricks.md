---
title: "What are tables in Databricks?"
source: "https://docs.databricks.com/aws/en/tables/table-overview"
author:
published: 2026-09-11
created: 2026-11-30
description: "Learn about the different table types that Databricks supports."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
In Databricks, a table is a structured collection of data stored within a schema. Tables are used to store, query, and manage data using SQL or Spark. The default table type is a Unity Catalog managed table, which uses Delta Lake for reliable data storage.

Databricks supports three main table types, each with different ownership and data management characteristics:

| Table type | Description | Managed by | Write support |
| --- | --- | --- | --- |
| [Managed](https://docs.databricks.com/aws/en/tables/managed) | Databricks manages both metadata and data files. | Unity Catalog | Yes |
| [External](https://docs.databricks.com/aws/en/tables/external) | Metadata is in Databricks, data is stored externally. | None or Unity Catalog | Yes |
| [Foreign](https://docs.databricks.com/aws/en/tables/foreign) | References read-only data in external systems via federation. | External system | No |
| [Temporary](https://docs.databricks.com/aws/en/tables/temporary-tables) | Session-scoped tables for intermediate data storage. | None (session-scoped) | Yes |

For most use cases, Databricks recommends using managed tables.
