---
title: "Tables and views in Databricks"
source: "https://docs.databricks.com/aws/en/data-engineering/tables-views"
author:
published: 2026-10-15
created: 2026-11-30
description: "Compare tables, views, materialized views, and streaming tables in Databricks: how each stores and serves data, and when to use each one."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
Tables, views, materialized views, and streaming tables are the core data objects for data engineering in Databricks, each with different storage and refresh behavior.

## Table

A table is a structured dataset stored in a specific location. The default table type created in Databricks is a Unity Catalog managed table. Tables can be queried and manipulated using SQL commands or DataFrame APIs, supporting operations like `INSERT`, `UPDATE`, `DELETE`, and `MERGE INTO`. See [Databricks tables](https://docs.databricks.com/aws/en/tables/)

## View

A view is a virtual table defined by a query that does not store data and can present data from one or more tables in a specific format or abstraction. Views are useful for simplifying complex queries, encapsulating business logic, and providing a consistent interface to the underlying data without duplicating storage. See [What is a view?](https://docs.databricks.com/aws/en/views/)

## Materialized view

Similar to a view, a materialized view is defined by a query. However, unlike a view, a materialized view precomputes and stores the query's result. Queries can run faster against materialized view than views, but take up extra storage. You can use Databricks SQL to create and refresh a standalone materialized view or use Lakeflow pipelines to create and refresh one or more materialized views, streaming tables, and views. See [Use standalone materialized views](https://docs.databricks.com/aws/en/sql/mv-st/materialized) and [Materialized views](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views).

## Streaming table

A streaming table is a type of Unity Catalog managed table that includes the processing logic using [flows](https://docs.databricks.com/aws/en/ldp/concepts/flows) to define it. You can use Databricks SQL to create and refresh a standalone streaming table or use Lakeflow pipelines to create and refresh one or more streaming tables, materialized views, and views. See [Use standalone streaming tables](https://docs.databricks.com/aws/en/sql/mv-st/streaming) and [Streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables).

## Materialized view vs. streaming table

Materialized views and streaming tables are two common data objects used for data engineering. Materialized views use batch semantics and streaming tables use streaming semantics. For a comparison between batch and streaming, and considerations for choosing them for your data engineering workloads, see [Batch vs. streaming data processing in Databricks](https://docs.databricks.com/aws/en/data-engineering/batch-vs-streaming).
