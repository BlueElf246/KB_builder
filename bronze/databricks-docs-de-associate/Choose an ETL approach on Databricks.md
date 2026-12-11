---
title: "Choose an ETL approach on Databricks"
source: "https://docs.databricks.com/aws/en/data-engineering/choose-etl-approach"
author:
published: 2026-11-05
created: 2026-11-30
description: "Compare ETL approaches on Databricks, including Lakeflow pipelines, dbt, Spark notebooks and jobs, and stored procedures."
tags:
  - "clippings"
  - "databricks"
  - "de-associate"
---
Databricks supports several ways to build extract, transform, and load (ETL) pipelines. Databricks recommends Lakeflow pipelines, built on Apache Spark™ Declarative Pipelines (SDP), for most ETL workloads. If you already use dbt or Spark, those approaches work on Databricks too.

## Available approaches

Each approach differs in how you define transformations and who manages dependencies, incremental processing, and orchestration. For background on the declarative and procedural models behind these approaches, see [Procedural vs. declarative data processing in Databricks](https://docs.databricks.com/aws/en/data-engineering/procedural-vs-declarative).

| Approach | What it does | When to use it | Key constructs | Getting started |
| --- | --- | --- | --- | --- |
| Lakeflow pipelines (SDP) | You declare the tables and transformations, and the pipeline engine manages dependencies, incremental processing, and orchestration. | New batch and incremental ETL workloads. | streaming tables, materialized views, flows, `AUTO CDC`, `REPLACE WHERE` | [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/) |
| dbt on Databricks | Runs your existing dbt models on Databricks compute. | Your team already maintains a dbt project. | dbt models, dbt tasks in Lakeflow Jobs | [Tutorial: Create, run, and test dbt models locally](https://docs.databricks.com/aws/en/integrations/dbt-core-tutorial) |
| Spark notebooks and jobs | Runs Spark code that you write in notebooks or scripts and orchestrate with Lakeflow Jobs. | Complex transformation logic that you want to express directly in Spark. | Spark DataFrames, notebooks, Lakeflow Jobs | [Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/) |
| Stored procedures | Encapsulates procedural SQL logic that runs on a SQL warehouse. | Procedural SQL that you want to package and reuse. | `CREATE PROCEDURE`, SQL scripting | [CREATE PROCEDURE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-procedure) |

## Additional resources

- [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/)
- [Procedural vs. declarative data processing in Databricks](https://docs.databricks.com/aws/en/data-engineering/procedural-vs-declarative)
- [When to use REPLACE WHERE vs. materialized views](https://docs.databricks.com/aws/en/sql/mv-st/replace-where-vs-materialized-views)
- [Data engineering with Databricks](https://docs.databricks.com/aws/en/data-engineering/)
- [Data engineering best practices](https://docs.databricks.com/aws/en/data-engineering/best-practices)
