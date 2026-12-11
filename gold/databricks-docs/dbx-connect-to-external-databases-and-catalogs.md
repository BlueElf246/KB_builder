---
topic: databricks-docs
sources: [dbxdoc-connect-to-external-databases-and-catalogs#s0-s6]
updated: 2026-11-30
---

# Connect to external databases and catalogs

Trang tài liệu chính thức Databricks (AWS): Learn about the options for connecting Databricks to external databases and catalogs, including Lakehouse Federation and Spark data sources. Bài giữ nguyên nội dung gốc (tiếng Anh) của 7 mục, gồm 0 khối code. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-connect-to-external-databases-and-catalogs#s0]

Databricks provides multiple options for querying and accessing data in external databases and catalogs without migrating your data. Choose the approach based on your access pattern, governance requirements, write needs, and compute preferences.

## Choose an approach   ^[dbxdoc-connect-to-external-databases-and-catalogs#s1]

The following table compares query federation and catalog federation to help you choose the right approach.

| Approach | Description | Query execution | Write support | Governance | Best for |
| --- | --- | --- | --- | --- | --- |
| Query federation | Run federated queries against external relational databases using JDBC, with automatic query pushdown and Unity Catalog governance through foreign catalogs. | Pushed down to the external database using JDBC. The query runs on both Databricks and remote compute. | Not supported (read-only). | Unity Catalog foreign catalog with table-level access controls. | Ad hoc reporting, BI, and proof-of-concept access to operational databases. |
| Catalog federation | Connect external catalog platforms (such as Hive Metastore, AWS Glue, or Snowflake) so you can query their data directly in object storage. | Runs directly against object storage on Databricks compute only. More cost-effective and performance-optimized than query federation. | Not supported (read-only). | Unity Catalog foreign catalog with table-level access controls. | Migrating to Unity Catalog incrementally, or maintaining a long-term hybrid model with data in an external catalog. |

## Lakehouse Federation   ^[dbxdoc-connect-to-external-databases-and-catalogs#s2]

Lakehouse Federation is the Databricks query federation platform. It provides governed, read-only access to external data through Unity Catalog foreign catalogs, with automatic query pushdown and fine-grained access controls at the table level.

There are two types of Lakehouse Federation: query federation and catalog federation.

### Query federation compared to catalog federation   ^[dbxdoc-connect-to-external-databases-and-catalogs#s3]

The following table describes the key differences between query federation and catalog federation.

| Approach | Query path | Use case | Overview of steps |
| --- | --- | --- | --- |
| Query federation | Unity Catalog queries are pushed down to the foreign database using JDBC. The query is run both in Databricks and using remote compute. | - You need ad hoc reporting or proof-of-concept access to operational data stored in external databases. - You want to minimize data movement and maintain live access to external systems.  When your source supports both Lakehouse Federation and Lakeflow Connect, Databricks recommends Lakeflow Connect if performance on higher data volumes and lower latency are priorities. | 1. Create a connection in Unity Catalog with your access credentials and JDBC URL. 2. Create a foreign catalog using the connection. 3. Grant privileges to users on tables in the foreign catalog. 4. Run queries. These are pushed down to the external database. |
| Catalog federation | Unity Catalog queries directly access the foreign table in object storage. Catalog federation is available for platforms that support direct access to their catalog and storage services. The query is only run on Databricks compute, meaning that catalog federation is more cost-effective and performance-optimized than query federation. | - You're migrating to Unity Catalog but need to incrementally phase in data managed from a foreign catalog. - You want a long-term hybrid model in which some data stays in an external catalog and some data is managed by Unity Catalog. | 1. Create a connection in Unity Catalog for accessing the external catalog. 2. Create a storage credential and an external location for the table paths. 3. Create a foreign catalog using the connection and the external location. 4. Grant privileges to users on tables in the foreign catalog. 5. Run queries. These run directly against the object storage. |

### Supported data sources   ^[dbxdoc-connect-to-external-databases-and-catalogs#s4]

Connect to the following sources using query federation:

- [MySQL](https://docs.databricks.com/aws/en/query-federation/mysql)
- [PostgreSQL](https://docs.databricks.com/aws/en/query-federation/postgresql)
- [Teradata](https://docs.databricks.com/aws/en/query-federation/teradata)
- [Oracle](https://docs.databricks.com/aws/en/query-federation/oracle)
- [Amazon Redshift](https://docs.databricks.com/aws/en/query-federation/redshift)
- [Salesforce Data 360](https://docs.databricks.com/aws/en/query-federation/salesforce-data-cloud)
- [Snowflake](https://docs.databricks.com/aws/en/query-federation/snowflake#query-federation)
- [Microsoft SQL Server](https://docs.databricks.com/aws/en/query-federation/sql-server)
- [Azure Synapse (SQL Data Warehouse)](https://docs.databricks.com/aws/en/query-federation/sqldw)
- [Google BigQuery](https://docs.databricks.com/aws/en/query-federation/bigquery)
- [Databricks](https://docs.databricks.com/aws/en/query-federation/databricks)

Connect to the following sources using catalog federation:

- [Legacy Databricks Hive metastore](https://docs.databricks.com/aws/en/query-federation/hms-federation-internal)
- [External Hive metastore](https://docs.databricks.com/aws/en/query-federation/hms-federation-external)
- [AWS Glue metastore](https://docs.databricks.com/aws/en/query-federation/hms-federation-glue)
- [Salesforce Data 360](https://docs.databricks.com/aws/en/query-federation/salesforce-data-cloud-file-sharing)
- [Snowflake](https://docs.databricks.com/aws/en/query-federation/snowflake-catalog-federation)
- [Palantir Foundry](https://docs.databricks.com/aws/en/query-federation/palantir-foundry)
- [Workday Data Connect](https://docs.databricks.com/aws/en/query-federation/workday-data-connect)

## Spark data sources   ^[dbxdoc-connect-to-external-databases-and-catalogs#s5]

The Spark Data Source API lets you read from and write to external databases directly from Databricks. Use it when Lakehouse Federation doesn't support your source, when you need write access, or when you need more control over query execution and parallelization.

Databricks Runtime includes bundled connectors for common databases such as PostgreSQL, SQL Server, MySQL, Snowflake, and Redshift. For any JDBC-compatible database, you can use a JDBC Unity Catalog connection to bring your own driver with centralized credential management. You can also install third-party connectors on dedicated clusters or build fully custom connectors in Python using the PySpark DataSource API.

For setup instructions and full details, see [Spark data sources](https://docs.databricks.com/aws/en/connect/spark-data-sources).

## Additional resources   ^[dbxdoc-connect-to-external-databases-and-catalogs#s6]

- [What is query federation?](https://docs.databricks.com/aws/en/query-federation/database-federation)
- [What is catalog federation?](https://docs.databricks.com/aws/en/query-federation/catalog-federation)
- [Spark data sources](https://docs.databricks.com/aws/en/connect/spark-data-sources)

## Liên kết
- [[#Lakehouse Federation]] **DETAILS** → [[#Query federation compared to catalog federation]] — mục con *Query federation compared to catalog federation*
- [[#Lakehouse Federation]] **DETAILS** → [[#Supported data sources]] — mục con *Supported data sources*

## Liên quan
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-connect-to-external-databases-and-catalogs]] (silver) — https://docs.databricks.com/aws/en/query-federation
