---
doc_id: dbxdoc-jdbc-connection
title: "JDBC connection"
bronze: "bronze/databricks-docs-de-associate/JDBC connection.md"
bronze_sha1: 1442da184ec8
source_url: https://docs.databricks.com/aws/en/connect/jdbc-connection
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# JDBC connection

Trang tài liệu chính thức Databricks (AWS). Learn how to connect to external databases using JDBC with Unity Catalog connections, including driver installation, query options, and migration guidance. Thuộc phần *Data Ingestion and Loading* (21%), mục tiêu "JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | Databricks supports connecting to external databases using JDBC. | [[dbx-jdbc-connection#Giới thiệu]] |
| s1 | Benefits of using a JDBC connection | L15-23 | list | Read and write to data sources using JDBC with the Spark Data Source API. | [[dbx-jdbc-connection#Benefits of using a JDBC connection]] |
| s2 | JDBC versus query federation | L24-41 | prose, list, callout | JDBC is complementary to query federation. | [[dbx-jdbc-connection#JDBC versus query federation]] |
| s3 | Why use JDBC versus PySpark data sources? | L42-61 | prose, list | PySpark data sources are an alternative to the JDBC Spark data source. | [[dbx-jdbc-connection#Why use JDBC versus PySpark data sources?]] |
| s4 | How it works | L62-65 | prose | To connect to a data source using a JDBC connection, install the JDBC driver on Spark compute. | [[dbx-jdbc-connection#How it works]] |
| s5 | Requirements | L66-87 | prose, list | To use a JDBC connection with the Spark Data Source API on serverless and standard clusters, you must first meet the following requirements: *Workspace requirements: A Databricks workspace enabled for Unity Catalog;… | [[dbx-jdbc-connection#Requirements]] |
| s6 | Authentication methods | L88-102 | prose, callout | Static Credential Static credential authentication stores credentials directly on the connection — for example, a username and password, an API key, or any other credential field accepted by the target JDBC driver. | [[dbx-jdbc-connection#Authentication methods]] |
| s7 | Step 1: Create a volume and install the JDBC JAR | L103-116 | prose, list, code:sql×2 | The JDBC connection installs the JDBC driver from JAR files in a Unity Catalog volume or from Maven coordinates. Contains code sql×2. | [[dbx-jdbc-connection#Step 1: Create a volume and install the JDBC JAR]] |
| s8 | Step 2: Create a JDBC connection | L117-272 | prose, list, table, callout, code:sql×5 | A JDBC connection is a securable object in Unity Catalog. Contains table columns Property, Description; code sql×5. | [[dbx-jdbc-connection#Step 2: Create a JDBC connection]] |
| s9 | › (Optional) Install the JDBC driver from Maven | L273-286 | prose, list | Instead of uploading the JDBC driver JAR to a volume, you can add the driver to java_dependencies as a Maven coordinate. | [[dbx-jdbc-connection#(Optional) Install the JDBC driver from Maven]] |
| s10 | › (Optional) Add an SSL certificate | L287-310 | prose, code:sql | If your database server presents a certificate from a private or internal certificate authority that isn't in the default Java trust store, add the certificate to the connection with the userProvidedServerCertificate… Contains code sql. | [[dbx-jdbc-connection#(Optional) Add an SSL certificate]] |
| s11 | Step 3: Grant the USE privilege | L311-320 | prose, code:sql | Grant the USE privilege on the connection to the users: For information about managing existing connections, see Manage connections for Lakehouse Federation. Contains code sql. | [[dbx-jdbc-connection#Step 3: Grant the USE privilege]] |
| s12 | Step 4: Query the data source | L321-361 | prose, callout, code:sql×3, code:python | Users with the USE CONNECTION privilege can query the data source using the JDBC connection through Spark or the remote queries SQL API. Contains code sql×3, python. | [[dbx-jdbc-connection#Step 4: Query the data source]] |
| s13 | Migration | L362-371 | prose, list | To migrate from existing Spark Data Source API workloads, Databricks recommends doing the following: Remove the URL and credentials from the options in the Spark Data Source API. | [[dbx-jdbc-connection#Migration]] |
| s14 | Limitations | L372-373 | — | Heading only; sub-sections: Spark Data Source API, Support, Authentication, SSL certificates, Maven coordinates, Networking. | [[dbx-jdbc-connection#Limitations]] |
| s15 | › Spark Data Source API | L374-382 | list | URL and host cannot be included in the Spark Data Source API. | [[dbx-jdbc-connection#Spark Data Source API]] |
| s16 | › Support | L383-391 | list | Spark data sources are not supported. | [[dbx-jdbc-connection#Support]] |
| s17 | › Authentication | L392-395 | list | This connector supports Static Credential and OAuth Machine-to-Machine. | [[dbx-jdbc-connection#Authentication]] |
| s18 | › SSL certificates | L396-401 | list | userProvidedServerCertificate requires serverless compute or Databricks Runtime 19 and above. | [[dbx-jdbc-connection#SSL certificates]] |
| s19 | › Maven coordinates | L402-406 | list | Packages are downloaded from Maven Central. | [[dbx-jdbc-connection#Maven coordinates]] |
| s20 | › Networking | L407-410 | list | The target database system and the Databricks workspace cannot be in the same VPC. | [[dbx-jdbc-connection#Networking]] |
| s21 | Network connectivity | L411-414 | prose | Network connectivity from your compute resource to the target database system is required. | [[dbx-jdbc-connection#Network connectivity]] |
| s22 | › Classic compute: standard and dedicated clusters | L415-423 | prose, list | Databricks VPCs are configured to allow only Spark clusters. | [[dbx-jdbc-connection#Classic compute: standard and dedicated clusters]] |
| s23 | › Serverless | L424-427 | prose | When using your JDBC connection on serverless compute, you can configure a firewall for serverless compute access to the target database system by adding outbound IPs to an allowlist. | [[dbx-jdbc-connection#Serverless]] |
| s24 | › Connectivity test | L428-445 | prose, code:sql | To test the connectivity between the Databricks compute and your database system, use the following UDF: Contains code sql. | [[dbx-jdbc-connection#Connectivity test]] |
| s25 | FAQ | L446-449 | prose | The following frequently asked questions cover predicate pushdown behavior for JDBC connections. | [[dbx-jdbc-connection#FAQ]] |
| s26 | › Does JDBC support predicate pushdown? | L450-455 | prose | Yes. Filters are pushed down to the remote database by default for both the Spark Data Source API (format('jdbc')) and the remote_query SQL function. | [[dbx-jdbc-connection#Does JDBC support predicate pushdown?]] |
