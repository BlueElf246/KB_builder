---
topic: databricks-docs
sources: [dbxdoc-choose-an-etl-approach-on-databricks#s0-s2]
updated: 2026-11-30
---

# Choose an ETL approach on Databricks

Trang tài liệu chính thức Databricks (AWS): Compare ETL approaches on Databricks, including Lakeflow pipelines, dbt, Spark notebooks and jobs, and stored procedures. Bài giữ nguyên nội dung gốc (tiếng Anh) của 3 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-choose-an-etl-approach-on-databricks#s0]

Databricks supports several ways to build extract, transform, and load (ETL) pipelines. Databricks recommends Lakeflow pipelines, built on Apache Spark™ Declarative Pipelines (SDP), for most ETL workloads. If you already use dbt or Spark, those approaches work on Databricks too.

## Available approaches   ^[dbxdoc-choose-an-etl-approach-on-databricks#s1]

Each approach differs in how you define transformations and who manages dependencies, incremental processing, and orchestration. For background on the declarative and procedural models behind these approaches, see [Procedural vs. declarative data processing in Databricks](https://docs.databricks.com/aws/en/data-engineering/procedural-vs-declarative).

| Approach | What it does | When to use it | Key constructs | Getting started |
| --- | --- | --- | --- | --- |
| Lakeflow pipelines (SDP) | You declare the tables and transformations, and the pipeline engine manages dependencies, incremental processing, and orchestration. | New batch and incremental ETL workloads. | streaming tables, materialized views, flows, `AUTO CDC`, `REPLACE WHERE` | [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/) |
| dbt on Databricks | Runs your existing dbt models on Databricks compute. | Your team already maintains a dbt project. | dbt models, dbt tasks in Lakeflow Jobs | [Tutorial: Create, run, and test dbt models locally](https://docs.databricks.com/aws/en/integrations/dbt-core-tutorial) |
| Spark notebooks and jobs | Runs Spark code that you write in notebooks or scripts and orchestrate with Lakeflow Jobs. | Complex transformation logic that you want to express directly in Spark. | Spark DataFrames, notebooks, Lakeflow Jobs | [Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/) |
| Stored procedures | Encapsulates procedural SQL logic that runs on a SQL warehouse. | Procedural SQL that you want to package and reuse. | `CREATE PROCEDURE`, SQL scripting | [CREATE PROCEDURE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-procedure) |

## Additional resources   ^[dbxdoc-choose-an-etl-approach-on-databricks#s2]

- [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/)
- [Procedural vs. declarative data processing in Databricks](https://docs.databricks.com/aws/en/data-engineering/procedural-vs-declarative)
- [When to use REPLACE WHERE vs. materialized views](https://docs.databricks.com/aws/en/sql/mv-st/replace-where-vs-materialized-views)
- [Data engineering with Databricks](https://docs.databricks.com/aws/en/data-engineering/)
- [Data engineering best practices](https://docs.databricks.com/aws/en/data-engineering/best-practices)

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-lakeflow-jobs]] — trang gốc có link tới trang *Lakeflow Jobs*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-choose-an-etl-approach-on-databricks]] (silver) — https://docs.databricks.com/aws/en/data-engineering/choose-etl-approach
