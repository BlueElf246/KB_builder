---
topic: databricks-docs
sources: [dbxdoc-what-is-lakeflow-connect#s0-s14]
updated: 2026-12-03
---

# What is Lakeflow Connect?

Trang tài liệu chính thức Databricks (AWS): Learn about Databricks Lakeflow Connect, which offers efficient connectors to ingest data from enterprise applications, databases, cloud storage, local files, and more. Bài giữ nguyên nội dung gốc (tiếng Anh) của 15 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-what-is-lakeflow-connect#s0]

Lakeflow Connect offers connectors to ingest data from local files, popular enterprise applications, databases, cloud storage, message buses, and more. This page outlines some of the ways that Lakeflow Connect can improve ETL performance. It also covers common use cases and the range of supported ingestion tools, from fully-managed connectors to fully-customizable frameworks.

## Connectors by type   ^[dbxdoc-what-is-lakeflow-connect#s1]

Lakeflow Connect organizes connectors by the type of source you ingest from. Each type has a set of connectors and an overview of how they work:

- - [Database connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview)
	- Ingest from relational databases such as MySQL, PostgreSQL, Oracle, and SQL Server using change data capture.
- - [SaaS connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/saas-overview)
	- Ingest from enterprise SaaS applications such as Salesforce, HubSpot, Jira, and Workday.
- - [File connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/file-connectors-overview)
	- Ingest structured and unstructured files from cloud object storage and enterprise file services such as Google Drive and SharePoint.
- - [Streaming connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/streaming-overview)
	- Continuously ingest from message buses and event streaming sources such as Apache Kafka and RabbitMQ.
- - [Query-based connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/query-based-overview)
	- Ingest from databases by querying the source directly, without change data capture.
- - [Direct write (Zerobus Ingest API)](https://docs.databricks.com/aws/en/ingestion/zerobus-overview)
	- Write records directly to streaming tables from your application using the Zerobus Ingest API.

## Flexible service models   ^[dbxdoc-what-is-lakeflow-connect#s2]

Lakeflow Connect offers a broad range of connectors for enterprise applications, cloud storage, databases, message buses, and more. It also gives you the flexibility to choose between the following:

| Option | Description |
| --- | --- |
| A fully-managed service | Out-of-the-box connectors that democratize data access with UIs and APIs. This allows you to create ingestion pipelines while minimizing long-term maintenance costs. |
| A custom pipeline | If you need more customization, you can use Lakeflow pipelines or Structured Streaming. Ultimately, this versatility enables Lakeflow Connect to meet your organization's specific needs. |

## Unification with core Databricks tools   ^[dbxdoc-what-is-lakeflow-connect#s3]

Lakeflow Connect uses core Databricks features to provide comprehensive data management. For example, it offers governance using Unity Catalog, orchestration using Lakeflow Jobs, and holistic monitoring across your pipelines. This helps your organization manage data security, quality, and cost while unifying your ingestion processes with your other data engineering tools. Lakeflow Connect is built on an open Data + AI Platform, with full flexibility to incorporate your preferred third-party tools. This ensures a tailored solution that aligns with your existing infrastructure and future data strategies.

## Fast, scalable ingestion   ^[dbxdoc-what-is-lakeflow-connect#s4]

Lakeflow Connect uses incremental reads and writes to enable efficient ingestion. When combined with [incremental transformations downstream](https://docs.databricks.com/aws/en/ldp/incremental-refresh), this can significantly improve ETL performance.

## Common use cases   ^[dbxdoc-what-is-lakeflow-connect#s5]

Customers ingest data to solve their organizations' most challenging problems. Sample use cases include the following:

| Use case | Description |
| --- | --- |
| [Customer 360](https://www.databricks.com/resources/demos/tutorials/lakehouse-platform/c360-platform-reduce-churn) | Measuring campaign performance and customer lead scoring |
| [Portfolio management](https://www.databricks.com/solutions/accelerators/modern-investment-data-platform) | Maximizing ROI with historical and forecasting models |
| [Consumer analytics](https://www.databricks.com/discover/enterprise-data-platform/customer-insights) | Personalizing your customers' purchasing experiences |
| Centralized human resources | Supporting your organization's workforce |
| [Digital twins](https://www.databricks.com/solutions/accelerators/digital-twins) | Increasing manufacturing efficiency |
| [RAG chatbots](https://www.databricks.com/solutions/accelerators/building-a-chatbot-with-large-language-models) | Building chatbots to help users understand policies, products, and more |

## Layers of the ETL stack   ^[dbxdoc-what-is-lakeflow-connect#s6]

Some connectors operate at one level of the ETL stack. For example, Databricks offers fully-managed connectors for enterprise applications like Salesforce and databases like SQL Server. Other connectors operate at a different layer of the ETL stack. For example, you can use SQL and Spark APIs in Lakeflow pipelines for more customization options. Similarly, you can choose your level of customization for streaming data from Apache Kafka, Amazon Kinesis, Google Pub/Sub, and Apache Pulsar.

Databricks recommends starting with the most managed layer. If it doesn't satisfy your requirements (for example, if it doesn't support your data source), drop down to the next layer.

The following table describes the layers of ingestion products:

| Layer | Description |
| --- | --- |
| [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/concepts/) | Lakeflow pipelines offer a declarative framework for creating data pipelines. Define your transformations, and Lakeflow pipelines manage orchestration, monitoring, data quality, errors, and more. They build on Structured Streaming for streaming and support most Structured Streaming features. For any Structured Streaming feature not yet available in Lakeflow pipelines, you can use Structured Streaming APIs directly. |
| [Fully-managed connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/) | Fully-managed connectors build on Lakeflow pipelines, offering even more automation for the most popular data sources. They extend Lakeflow pipelines functionality to also include source-specific authentication, CDC, edge case handling, long-term API maintenance, automated retries, automated schema evolution, and so on. Therefore, they offer even more automation for any supported data sources. |

## Managed connectors   ^[dbxdoc-what-is-lakeflow-connect#s7]

You can use fully-managed connectors to ingest from enterprise applications and databases. See [Lakeflow Connect connector concepts](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/) for a full list of supported connectors.

Supported interfaces include:

- Databricks UI
- Declarative Automation Bundles
- Databricks APIs
- Databricks SDKs
- Databricks CLI

## Community connectors   ^[dbxdoc-what-is-lakeflow-connect#s8]

Community connectors extend Lakeflow Connect to sources without managed connector support. They're open-source, built and maintained by the community, and not backed by Databricks SLAs. Use a connector that the community has already registered to ingest from a supported source. See [Community connectors in Lakeflow Connect](https://docs.databricks.com/aws/en/ingestion/community-connectors).

## Custom connectors   ^[dbxdoc-what-is-lakeflow-connect#s9]

Custom connectors let you build your own connector for a source that has no managed connector. You build, test, deploy, and run a custom connector in your own Databricks workspace, without registering it with the community. See [Build a custom connector for Lakeflow Connect](https://docs.databricks.com/aws/en/ingestion/custom-connectors).

## SQL and Spark APIs   ^[dbxdoc-what-is-lakeflow-connect#s10]

In addition to the managed connectors, Databricks offers customizable SQL and Spark APIs for ingesting from cloud object storage and message buses. See [Ingest with SQL and Spark APIs](https://docs.databricks.com/aws/en/ingestion/).

## Create or modify a table from file upload (Add data UI)   ^[dbxdoc-what-is-lakeflow-connect#s11]

You can ingest files that reside on your local network, files uploaded to a volume, or files downloaded from an internet location. See [Create or modify a table using file upload](https://docs.databricks.com/aws/en/ingestion/create-or-modify-table).

## Ingestion partners   ^[dbxdoc-what-is-lakeflow-connect#s12]

Many third-party tools support batch or streaming ingestion into Databricks. Databricks validates various third-party integrations, although the steps to configure access to source systems and ingest data vary by tool. See [Ingestion partners](https://docs.databricks.com/aws/en/partner-connect/ingestion) for a list of validated tools. Some technology partners are also featured in [Databricks Partner Connect](https://docs.databricks.com/aws/en/partner-connect/), which has a UI that simplifies connecting third-party tools to Lakehouse data.

## DIY ingestion   ^[dbxdoc-what-is-lakeflow-connect#s13]

Databricks provides a general compute platform. As a result, you can create your own ingestion connectors using any programming language supported by Databricks, like Python or Java. You can also import and use popular open source connector libraries like data load tool, Airbyte, and Debezium.

## Ingestion alternatives   ^[dbxdoc-what-is-lakeflow-connect#s14]

Databricks recommends ingestion for most use cases because it scales to accommodate high data volumes, low-latency querying, and third-party API limits. Ingestion copies data from your source systems to Databricks, which results in duplicate data that might become stale over time. If you don't want to copy data, you can use the following tools:

| Tool | Description |
| --- | --- |
| Lakehouse Federation | Allows you to query external data sources without moving your data. |
| OpenSharing | Allows you to securely share data across platforms, clouds, and regions. |

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-managed-database-connectors]] — trang gốc có link tới trang *Managed database connectors*
- [[dbx-query-based-connectors]] — trang gốc có link tới trang *Query-based connectors*
- [[dbx-lakeflow-connect-connector-concepts]] — trang gốc có link tới trang *Lakeflow Connect connector concepts*
- [[dbx-ingest-with-sql-and-spark-apis]] — trang gốc có link tới trang *Ingest with SQL and Spark APIs*
- [[dbx-create-or-modify-a-table-using-file-upload]] — trang gốc có link tới trang *Create or modify a table using file upload*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-what-is-lakeflow-connect]] (silver) — https://docs.databricks.com/aws/en/ingestion/overview
