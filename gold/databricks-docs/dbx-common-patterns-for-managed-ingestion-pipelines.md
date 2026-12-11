---
topic: databricks-docs
sources: [dbxdoc-common-patterns-for-managed-ingestion-pipelines#s0]
updated: 2026-12-03
---

# Common patterns for managed ingestion pipelines

Trang tài liệu chính thức Databricks (AWS): Learn about common patterns and techniques for managed ingestion pipelines. Bài giữ nguyên nội dung gốc (tiếng Anh) của 1 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-common-patterns-for-managed-ingestion-pipelines#s0]

Lakeflow Connect provides patterns and techniques to optimize your managed ingestion pipelines. Use these patterns to control which data is ingested, manage pipeline updates, and configure advanced behaviors.

Not all connectors support the common patterns in this section.

| Topic | Description |
| --- | --- |
| [Column selection](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/column-selection) | Select or exclude specific columns during ingestion to reduce data volume and improve performance. |
| [Continuous mode](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/continuous-integrated-cdc) | Run an integrated CDC pipeline as an always-on stream for low-latency ingestion. |
| [Delta table properties](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/table-properties) | Set Delta Lake table properties, such as type widening, on destination tables through the pipeline spec. |
| [Full refresh](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/full-refresh) | Force a complete reload of your data from the source system. |
| [Liquid clustering](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/clustering) | Enable liquid clustering on destination tables to optimize data layout and improve query performance. |
| [History tracking](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/scd) | Track historical changes in your data using Slowly Changing Dimension (SCD) type 2. |
| [Monitor costs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/monitor-costs) | Use system tables to track pipeline costs and monitor usage patterns. |
| [Multi-destination pipelines](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/multi-destination-pipeline) | Ingest data from a single source to multiple destination tables or catalogs. |
| [Pipeline maintenance](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/pipeline-maintenance) | Manage pipeline updates, pauses, and troubleshooting workflows. |
| [Pipeline tagging](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/pipeline-tags) | Apply pipeline tags for resource organization, ownership tracking, and cost attribution. |
| [Row filtering](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/row-filtering) | Filter rows during ingestion using SQL-like conditions. |
| [Smart closure](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/smart-closure) | Understand how a triggered integrated CDC pipeline update stops automatically after it catches up with the source, lowering cost and bounding update runtime. |
| [Configure the **Run as** identity](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/run-as) | Configure which identity's permissions are used when the pipeline runs. |
| [Source data lineage](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/source-lineage) | Track source table lineage for ingested data so that source tables appear in Unity Catalog end-to-end lineage views. |
| [Name destination tables](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/table-rename) | Name destination tables. By default, a destination table is given the name of the corresponding source table. However, naming a destination table is useful when you ingest the same source object twice in the same schema. Managed connectors don’t support duplicate table names in the same destination schema. Naming a destination table can also align tables to your organization’s naming conventions. |
| [TLS server certificate validation](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/tls-server-certificate-validation) | Configure TLS certificate validation for database connector pipelines to verify the source database server’s identity and prevent person-in-the-middle (PITM) attacks. |

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-fully-refresh-target-tables]] — trang gốc có link tới trang *Fully refresh target tables*
- [[dbx-select-rows-to-ingest]] — trang gốc có link tới trang *Select rows to ingest*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-common-patterns-for-managed-ingestion-pipelines]] (silver) — https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/common-patterns
