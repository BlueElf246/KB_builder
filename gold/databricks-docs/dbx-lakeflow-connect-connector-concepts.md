---
topic: databricks-docs
sources: [dbxdoc-lakeflow-connect-connector-concepts#s0-s14]
updated: 2026-12-03
---

# Lakeflow Connect connector concepts

Trang tài liệu chính thức Databricks (AWS): Learn the core concepts behind Databricks Lakeflow Connect connectors, including connector types, architecture, orchestration, and incremental ingestion. Bài giữ nguyên nội dung gốc (tiếng Anh) của 15 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-lakeflow-connect-connector-concepts#s0]

> [!note]
> Lakeflow Connect connectors are in various [release states](https://docs.databricks.com/aws/en/release-notes/release-types).

Lakeflow Connect organizes connectors by source type, including database, SaaS, file, and streaming connectors, along with community and custom connectors for sources without a built-in option. This page describes the concepts shared by Lakeflow Connect's managed connectors: the connector types available, how a connector is structured, how it runs, and how it ingests data incrementally. Managed connectors produce ingestion pipelines that are governed by Unity Catalog and powered by serverless compute and Lakeflow pipelines, using efficient incremental reads and writes to keep your data fresh for downstream consumption.

If you need more control over your pipelines, you can also use SQL and Spark APIs, which trade some automation for broader source support and customization. See [Ingest with SQL and Spark APIs](https://docs.databricks.com/aws/en/ingestion/).

## Connector types   ^[dbxdoc-lakeflow-connect-connector-concepts#s1]

- - [Community connectors](https://docs.databricks.com/aws/en/ingestion/community-connectors)
	- Ingest data using open-source, community-built connectors.
- - [Database connectors (CDC)](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview)
	- Ingest data from relational databases including MySQL, PostgreSQL, and SQL Server using change data capture.
- - [File source connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/file-connectors-overview)
	- Ingest unstructured and structured files from enterprise file storage services including Google Drive and SharePoint.
- - [Query-based connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/query-based-overview)
	- Ingest data from databases by querying the source directly, without requiring change data capture (CDC) configuration.
- - [SaaS connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/saas-overview)
	- Ingest data from enterprise SaaS applications including Salesforce, HubSpot, Jira, Workday, and more.
- - [Streaming connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/streaming-overview)
	- Continuously ingest data from message buses and event streaming sources including RabbitMQ.

## Architecture   ^[dbxdoc-lakeflow-connect-connector-concepts#s2]

Each connector type has a distinct set of components. SaaS and file connectors use a connection, an ingestion pipeline, and destination tables. Database connectors also include an ingestion gateway and staging storage to support continuous change capture. Query-based and streaming connectors use the components described in the following sections. For details on SaaS and database connectors, see [Managed SaaS connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/saas-overview) and [Managed database connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview).

## Query-based connector components   ^[dbxdoc-lakeflow-connect-connector-concepts#s3]

A query-based connector queries the source database directly on a schedule, without a gateway or staging storage. For an overview of how query-based connectors work, see [Query-based connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/query-based-overview).

| Component | Description |
| --- | --- |
| Connection | A Unity Catalog securable object that stores authentication details for the source database. Either a direct Unity Catalog connection (for foreign connection ingestion) or a Unity Catalog foreign catalog (for foreign catalog ingestion using Lakehouse Federation). |
| Ingestion pipeline | A pipeline that queries the source database directly and writes the results to streaming tables. The pipeline runs on serverless compute by default. |
| Destination tables | The [streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables) where the ingestion pipeline writes the data. |

## Streaming connector components   ^[dbxdoc-lakeflow-connect-connector-concepts#s4]

A streaming connector continuously reads messages from a message bus or event streaming source and writes them to streaming tables. For an overview of how streaming connectors work, see [Streaming connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/streaming-overview).

| Component | Description |
| --- | --- |
| Connection | A Unity Catalog securable object that stores the source endpoint and authentication credentials for your streaming source. The managed connector uses this connection to authenticate without requiring credentials in your pipeline configuration. |
| Ingestion pipeline | A pipeline that continuously reads messages from the streaming source and writes the results to [streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables). The pipeline runs on serverless compute. |
| Destination tables | The [streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables) where the ingestion pipeline writes the data. |

## Orchestration   ^[dbxdoc-lakeflow-connect-connector-concepts#s5]

You can run your ingestion pipeline on one or more custom schedules. For each schedule that you add to a pipeline, Lakeflow Connect automatically creates a [job](https://docs.databricks.com/aws/en/jobs/) for it. The ingestion pipeline is a task within the job. You can optionally add more tasks to the job.

![[bronze/attachments/b9144d6af81166af6c35a465d09096c4_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/saas-connector-orchestration-18ab6ef96dab616bb8d5bfb122f33bd9.png)

For database connectors, the ingestion gateway runs in its own job as a continuous task.

![[bronze/attachments/8e6f1ffd1e7871ffd26c38489ff33818_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/database-connector-orchestration-d6d9fba6b1a6b61da413e0d800334d40.png)

## Incremental ingestion   ^[dbxdoc-lakeflow-connect-connector-concepts#s6]

Lakeflow Connect uses incremental ingestion to improve pipeline efficiency. On the first run of your pipeline, it ingests all of the selected data from the source. In parallel, it tracks changes to the source data. On each subsequent run of the pipeline, it uses that change tracking to ingest only the data that's changed from the prior run, when possible.

The exact approach depends on what's available in your data source. For example, you can use both change tracking and change data capture (CDC) with SQL Server. In contrast, the Salesforce connector selects a cursor column from a set list of options.

Some sources or specific tables don't support incremental ingestion at this time. Databricks plans to expand coverage for incremental support.

## Networking   ^[dbxdoc-lakeflow-connect-connector-concepts#s7]

There are several options for connecting to a SaaS application or database.

- Connectors for SaaS applications reach out to the source's APIs from serverless compute. If your workspace's [serverless network policy](https://docs.databricks.com/aws/en/security/network/serverless-network-security/network-policies) uses **Restricted access**, add the source's API domains to the policy's **Allowed domains** list. See [Set egress rules](https://docs.databricks.com/aws/en/security/network/serverless-network-security/manage-network-policies#set).
- Connectors for cloud databases can connect to the source using Private Link. Alternatively, if your workspace has a Virtual Network (VNet) or Virtual Private Cloud (VPC) that's peered with the VNet or VPC hosting your database, then you can deploy the gateway inside of it.
- Connectors for on-premises databases can connect using services like AWS Direct Connect.

## Deployment   ^[dbxdoc-lakeflow-connect-connector-concepts#s8]

You can deploy ingestion pipelines using [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/), which enable best practices like source control, code review, testing, and continuous integration and delivery (CI/CD). Bundles are managed using the Databricks CLI and can be run in different target workspaces, such as development, staging, and production.

### Create connections programmatically   ^[dbxdoc-lakeflow-connect-connector-concepts#s9]

For connectors that use API-only authentication (all database connectors and most SaaS connectors), you can create connections programmatically using notebooks, the Databricks CLI, or Declarative Automation Bundles instead of the Catalog Explorer UI.

- **Notebooks**: Use the [Connections API](https://docs.databricks.com/api/workspace/connections/create) from a notebook to create a connection and pass it to your pipeline.
- **Databricks CLI**: Run [`databricks connections create`](https://docs.databricks.com/aws/en/dev-tools/cli/reference/connections-commands#databricks-connections-create) with `--json` to pass connection type and credentials. The JSON body follows the same schema as the [Connections REST API](https://docs.databricks.com/api/workspace/connections/create).
- **Declarative Automation Bundles**: Use a pre-deploy script or job task to call [`databricks connections create`](https://docs.databricks.com/aws/en/dev-tools/cli/reference/connections-commands#databricks-connections-create) as part of your bundle workflow before deploying the pipeline.

If a connector supports OAuth machine-to-machine (M2M) authentication, you can create its connection programmatically without an interactive sign-in. With M2M, the connection authenticates as an app or service account with a client ID and client secret, using the OAuth client credentials flow. To see which authentication methods a connector supports, check the authentication methods table on the connector's page.

> [!note]
> Connectors that use browser-based OAuth (OAuth U2M) as their only authentication option cannot be created programmatically. These connectors require interactive sign-in to obtain the initial OAuth token. This includes: Confluence, Google Ads, HubSpot, Meta Ads, Slack, Slack Audit Logs, TikTok Ads, and Zendesk Support.

## Failure recovery   ^[dbxdoc-lakeflow-connect-connector-concepts#s10]

As a fully-managed service, Lakeflow Connect aims to automatically recover from issues when possible. For example, when a connector fails, it automatically retries with exponential backoff.

However, it's possible that an error requires your intervention (for example, when credentials expire). In these cases, the connector tries to avoid missing data by storing the last position of the cursor. It can then pick back up from that position on the next run of the pipeline when possible.

## Monitoring   ^[dbxdoc-lakeflow-connect-connector-concepts#s11]

Lakeflow Connect provides alerting and monitoring to help you maintain your pipelines. This includes event logs, cluster logs, pipeline health metrics, and data quality metrics. You can also use the `system.billing.usage` table to track costs and monitor pipeline usage. See [Monitor managed ingestion pipeline cost](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/monitor-costs).

For database connectors, you can monitor gateway progress in real time using event logs. See [Monitor ingestion gateway progress with event logs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/gateway-event-logs). To see how current each CDC table is compared to the source, see [Monitor data freshness for change data capture (CDC) tables](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-data-freshness).

## Community connectors   ^[dbxdoc-lakeflow-connect-connector-concepts#s12]

Community connectors extend Lakeflow Connect to sources without managed connector support. They're built and maintained by the community. See [Community connectors in Lakeflow Connect](https://docs.databricks.com/aws/en/ingestion/community-connectors).

## Custom connectors   ^[dbxdoc-lakeflow-connect-connector-concepts#s13]

If no managed or community connector supports your source, you can build your own custom connector and run it in your workspace. See [Build a custom connector for Lakeflow Connect](https://docs.databricks.com/aws/en/ingestion/custom-connectors).

## Dependence on external services   ^[dbxdoc-lakeflow-connect-connector-concepts#s14]

Databricks SaaS, database, and other fully-managed connectors depend on the accessibility, compatibility, and stability of the application, database, or external service they connect to. Databricks does not control these external services and, therefore, has limited (if any) influence over their changes, updates, and maintenance.

If changes, disruptions, or circumstances related to an external service impede or render impractical the operation of a connector, Databricks may discontinue or cease maintaining that connector. Databricks will make reasonable efforts to notify customers of discontinuation or cessation of maintenance, including updates to the applicable documentation.

## Liên kết
- [[#Deployment]] **DETAILS** → [[#Create connections programmatically]] — mục con *Create connections programmatically*

## Liên quan
- [[dbx-ingest-with-sql-and-spark-apis]] — trang gốc có link tới trang *Ingest with SQL and Spark APIs*
- [[dbx-managed-database-connectors]] — trang gốc có link tới trang *Managed database connectors*
- [[dbx-query-based-connectors]] — trang gốc có link tới trang *Query-based connectors*
- [[dbx-streaming-tables]] — trang gốc có link tới trang *Streaming tables*
- [[dbx-lakeflow-jobs]] — trang gốc có link tới trang *Lakeflow Jobs*
- [[dbx-what-are-declarative-automation-bundles]] — trang gốc có link tới trang *What are Declarative Automation Bundles?*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-lakeflow-connect-connector-concepts]] (silver) — https://docs.databricks.com/aws/en/ingestion/lakeflow-connect
