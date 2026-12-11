---
topic: databricks-docs
sources: [dbxdoc-postgresql-ingestion-connector#s0-s4]
updated: 2026-12-03
---

# PostgreSQL ingestion connector

Trang tài liệu chính thức Databricks (AWS): Learn about the PostgreSQL ingestion workflow, including factors that affect your setup and step-by-step guidance for different user personas. Bài giữ nguyên nội dung gốc (tiếng Anh) của 5 mục, gồm 0 khối code.

## Giới thiệu   ^[dbxdoc-postgresql-ingestion-connector#s0]

> [!preview]
> The PostgreSQL connector is in Public Preview. Contact your Databricks account team to request access.

This page helps you understand the PostgreSQL ingestion workflow, including the factors that determine your setup approach and the steps involved for different user personas.

> [!important]
> Before you create a PostgreSQL ingestion pipeline, you must configure the source database directly in PostgreSQL: enable logical replication, create a replication user, and create publications and replication slots. Complete these tasks first. See [Configure PostgreSQL for ingestion into Databricks](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-source-setup).

## Feature availability   ^[dbxdoc-postgresql-ingestion-connector#s1]

| Feature | Availability |
| --- | --- |
| UI-based pipeline authoring | **Green check icon** Supported |
| API-based pipeline authoring | **Green check icon** Supported |
| Declarative Automation Bundles | **Green check icon** Supported |
| Incremental ingestion | **Green check icon** Supported |
| Unity Catalog governance | **Green check icon** Supported |
| Orchestration using Lakeflow Jobs | **Green check icon** Supported |
| SCD type 2 | **Green check icon** Supported |
| API-based column selection and deselection | **Green check icon** Supported. See [Column selection for PostgreSQL](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-column-selection). |
| API-based row filtering | **Red X icon** Not supported |
| Automated schema evolution: New and deleted columns | **Green check icon** Supported |
| Automated schema evolution: Data type changes | **Red X icon** Not supported |
| Automated schema evolution: Column renames | **Red X icon** Not supported  Requires a full refresh. |
| Automated schema evolution: New tables | **Green check icon** Supported  If you ingest the entire schema. See the limitations on the number of tables per pipeline. |
| Maximum number of tables per pipeline | 250 |

## Authentication methods   ^[dbxdoc-postgresql-ingestion-connector#s2]

| Authentication method | Availability |
| --- | --- |
| OAuth U2M | **Red X icon** Not supported |
| OAuth M2M | **Red X icon** Not supported |
| OAuth (manual refresh token) | **Red X icon** Not supported |
| Basic authentication (username/password) | **Green check icon** Supported |
| Basic authentication (API key) | **Red X icon** Not supported |
| Basic authentication (service account JSON key) | **Red X icon** Not supported |

## What to know before you start   ^[dbxdoc-postgresql-ingestion-connector#s3]

| Topic | Why it matters |
| --- | --- |
| [Databricks user persona](https://docs.databricks.com/aws/en/connect/managed-ingestion) | The workflow depends on your Databricks user persona:  - Single-user: An admin user configures the source database and creates a Unity Catalog connection, an ingestion gateway, and an ingestion pipeline. - Multi-user: An admin user configures the source database and creates a connection for non-admin users to create gateway-pipeline pairs with. |
| [Deployment environment](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-source-setup) | The source database configuration depends on the PostgreSQL deployment environment. |
| [Authentication method](#authentication-methods) | The steps to create a connection depend on the authentication method you choose. |
| [Interface](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/faq) | The steps to create a connection, a gateway, and a pipeline depend on the interface. |
| [Ingestion frequency](https://docs.databricks.com/aws/en/ldp/concepts/pipeline-mode) | The pipeline schedule depends on your latency and cost requirements. |
| [Common patterns](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/common-patterns) | Depending on your ingestion needs, the pipeline might use configurations like history tracking, column selection, and row filtering. Supported configurations vary by connector. See [Feature availability](#feature-availability). |

## Start ingesting from PostgreSQL   ^[dbxdoc-postgresql-ingestion-connector#s4]

The following table provides an overview of the end-to-end PostgreSQL ingestion workflow, based on user type:

| User | Steps |
| --- | --- |
| Admin | 1. [Configure PostgreSQL for ingestion into Databricks](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-source-setup). 2. Either: 	- Use Catalog Explorer to create a connection so that non-admins can create gateway-pipeline pairs. See [Create a PostgreSQL connection](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-connection). 	- Use the data ingestion UI to create a connection, a gateway, and a pipeline. See [Ingest data from PostgreSQL](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-pipeline). |
| Non-admin | Use any supported interface to create a gateway and a pipeline. See [Ingest data from PostgreSQL](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql-pipeline). |

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-configure-postgresql-for-ingestion-into-databricks]] — trang gốc có link tới trang *Configure PostgreSQL for ingestion into Databricks*
- [[dbx-managed-connector-faqs]] — trang gốc có link tới trang *Managed connector FAQs*
- [[dbx-common-patterns-for-managed-ingestion-pipelines]] — trang gốc có link tới trang *Common patterns for managed ingestion pipelines*
- [[dbx-ingest-data-from-postgresql]] — trang gốc có link tới trang *Ingest data from PostgreSQL*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-postgresql-ingestion-connector]] (silver) — https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/postgresql
