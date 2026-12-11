---
topic: databricks-docs
sources: [dbxdoc-ingest-database-changes-with-change-data-capture#s0-s13]
updated: 2026-12-03
---

# Ingest database changes with change data capture

Trang tài liệu chính thức Databricks (AWS): Ingest database changes into Unity Catalog with a Lakeflow Connect gateway on classic compute and a scheduled ingestion pipeline. Bài giữ nguyên nội dung gốc (tiếng Anh) của 14 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s0]

Use a change data capture (CDC) connector to ingest the changes from a relational database into Unity Catalog tables. This page builds the standard, gateway-based CDC architecture with the SQL Server connector. The MySQL and PostgreSQL connectors follow the same workflow, but their source preparation and authentication steps differ, so follow the source setup page for your database. MySQL, Oracle, and SQL Server also offer integrated CDC pipelines, which run extraction and application in one pipeline and don't use a separate gateway. You create SQL Server integrated pipelines with the API, the Databricks CLI, notebooks, or Declarative Automation Bundles. For SQL Server and Oracle, contact your Databricks account team to enable integrated CDC for the workspace. See [Create an integrated CDC pipeline for SQL Server](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sql-server-integrated-pipeline).

## How the pipeline works   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s1]

A CDC pipeline has three parts:

- **Ingestion gateway**: Runs continuously on classic compute in your workspace network. It reads the source database and writes the changes to a Unity Catalog staging volume.
- **Ingestion pipeline**: Runs on serverless compute on the schedule you set. It applies the staged changes to the destination tables.
- **Destination tables**: The streaming tables that the ingestion pipeline writes.

Because the gateway captures changes continuously, the ingestion pipeline can run on any schedule without losing changes. The gateway must keep running for this to work. See [Troubleshooting](#troubleshooting).

## Requirements   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s2]

You need the following:

- Serverless compute enabled for your workspace. See [Serverless compute requirements](https://docs.databricks.com/aws/en/compute/serverless/#requirements).
- A supported source database that is configured for CDC. See the source setup page for your database, such as [Configure Microsoft SQL Server for ingestion into Databricks](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sql-server-source-setup).
- A network path from classic compute in your workspace to the source database. See [Network connectivity](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview#network-connectivity).
- Permission to create a Unity Catalog connection with `CREATE CONNECTION` on the metastore, or `USE CONNECTION` on an existing connection.
- Unrestricted permissions to create clusters, or a custom compute policy. A custom policy is available only through the API. See [Requirements](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sql-server-pipeline#requirements).
- Destination privileges: `USE CATALOG` on the destination catalog, and `USE SCHEMA`, `CREATE TABLE`, and `CREATE VOLUME` on an existing destination schema, or `CREATE SCHEMA` on the destination catalog.
- A catalog and schema for the gateway's staging location. The staging catalog can't be a foreign catalog.

Choose an authentication method that your database supports. The following steps use a username and password for SQL Server.

## Create the CDC pipeline   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s3]

Each step after [Open Data Ingestion](#open-data-ingestion) matches a page in the ingestion wizard.

### Open Data Ingestion   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s4]

In the sidebar of the Databricks workspace, click **Data Ingestion**. On the **Add data** page, under **Databricks connectors**, click your database. This example uses **SQL Server**.

### Select a connection   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s5]

On the **Connection** page of the ingestion wizard, select the connection that stores your source credentials. If none exists and you have `CREATE CONNECTION` on the metastore, click **Create connection**, enter the authentication details, and then click **Create connection**. Click **Next**.

### Configure the pipeline and gateway   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s6]

On the **Ingestion setup** page, configure the pipeline and gateway:

1. Enter a unique name for the ingestion pipeline.
2. Select a catalog and a schema for the event logs.
3. (Optional) Set **Auto full refresh for all tables** to **On**. When it's on, the pipeline tries to fix issues such as log cleanup events and some schema changes by fully refreshing the affected table. A full refresh erases the history of any table that uses history tracking.
4. Enter a unique name for the ingestion gateway.
5. Select a catalog and a schema for the **Staging location**. Databricks creates a volume there to stage the extracted data.

Click **Create pipeline and continue**.

### Select the source tables   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s7]

On the **Source** page, expand the source database and schema, and then select the tables to ingest. Optionally, open the **Settings** tab to set a **Destination name** or change the **History tracking** setting for each table. Click **Next**, and then click **Save and continue**.

### Select the destination   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s8]

On the **Destination** page, select a catalog and a schema to load the data into, and then click **Save and continue**.

### Validate the source database   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s9]

On the **Database setup** page, click **Validate**. Validation reports any missing source configuration. To see what to fix, click **Complete configuration**. When validation passes, click **Next**. You can also click **Skip validation**. If you skip validation, the pipeline can fail later for the same reasons.

### Set a schedule and run the pipeline   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s10]

On the **Schedules and notifications** page, optionally click **Create schedule** and set how often to refresh the destination tables. Optionally, click **Add notification** to send email on success or failure. Then click **Save and run pipeline**.

> [!warning]
> Don't stop the gateway manually. It must run continuously so that it captures changes before the source truncates its change logs. The schedule controls only the ingestion pipeline.

## Verify the pipeline   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s11]

Confirm that the pipeline ingests data and that the gateway keeps running:

1. In **Jobs & Pipelines**, open the ingestion pipeline.
2. Confirm that the run completed and that the selected tables show records processed. The list view shows the number of records as the pipeline ingests them. To see the **Upserted records** and **Deleted records** columns, use the column configuration control in the list view.
3. Confirm that the gateway pipeline is still running.

## Troubleshooting   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s12]

Use these entries when validation fails, when the gateway can't reach the source, or when changes are missing after the gateway stops.

Database validation fails

Click **Complete configuration** to see what the source is missing. Common causes include CDC or change tracking that isn't enabled on the database or the table, and a connection user without the permissions that the connector needs. For the checks that the SQL Server connector runs, see [Troubleshoot SQL Server ingestion](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sql-server-troubleshoot).

The gateway can't reach the source database

The gateway runs on classic compute in your workspace network. Check the routing, private connectivity, firewall rules, and the database port between the workspace network and the source before you change pipeline settings.

The gateway was stopped and changes are missing

Restarting the gateway doesn't recover changes that the source has already removed from its change log. If the gateway was stopped long enough for the source to remove changes, run a full refresh of the affected tables after the gateway is healthy. Stopping and restarting the gateway also reprovisions its compute, which lengthens startup. If you need to troubleshoot the gateway, see [Troubleshoot SQL Server ingestion](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/sql-server-troubleshoot) or contact Databricks Support.

## Next steps   ^[dbxdoc-ingest-database-changes-with-change-data-capture#s13]

- - [Build your first ETL pipeline](https://docs.databricks.com/aws/en/getting-started/starter-journey/build-first-pipeline/)
	- Transform the data that you ingested with Lakeflow pipelines
- - [Managed database connectors](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/cdc-overview)
	- Learn about managed database connectors, their components, and their network connectivity options in Lakeflow Connect

## Liên kết
- [[#Create the CDC pipeline]] **DETAILS** → [[#Open Data Ingestion]] — mục con *Open Data Ingestion*
- [[#Create the CDC pipeline]] **DETAILS** → [[#Select a connection]] — mục con *Select a connection*
- [[#Create the CDC pipeline]] **DETAILS** → [[#Configure the pipeline and gateway]] — mục con *Configure the pipeline and gateway*
- [[#Create the CDC pipeline]] **DETAILS** → [[#Select the source tables]] — mục con *Select the source tables*
- [[#Create the CDC pipeline]] **DETAILS** → [[#Select the destination]] — mục con *Select the destination*
- [[#Create the CDC pipeline]] **DETAILS** → [[#Validate the source database]] — mục con *Validate the source database*
- [[#Create the CDC pipeline]] **DETAILS** → [[#Set a schedule and run the pipeline]] — mục con *Set a schedule and run the pipeline*

## Liên quan
- [[dbx-connect-to-serverless-compute]] — trang gốc có link tới trang *Connect to serverless compute*
- [[dbx-managed-database-connectors]] — trang gốc có link tới trang *Managed database connectors*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-ingest-database-changes-with-change-data-capture]] (silver) — https://docs.databricks.com/aws/en/getting-started/starter-journey/access-your-data/managed-connectors/cdc
