---
doc_id: dbxdoc-predictive-optimization-for-unity-catalog-managed-tables
title: "Predictive optimization for Unity Catalog managed tables"
bronze: "bronze/databricks-docs-de-associate/Predictive optimization for Unity Catalog managed tables.md"
bronze_sha1: c433d3f14854
source_url: https://docs.databricks.com/aws/en/optimizations/predictive-optimization
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Predictive optimization for Unity Catalog managed tables

Trang tài liệu chính thức Databricks (AWS). Predictive optimization automatically runs `OPTIMIZE`, `VACUUM`, and `ANALYZE` on Unity Catalog managed Delta Lake and Apache Iceberg tables on Databricks and refreshes their full-text search indexes, eliminating manual maintenance and reducing storage costs. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Liquid Clustering và predictive optimization" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-26 | prose, list, callout | Predictive optimization automatically runs OPTIMIZE, VACUUM, and ANALYZE on Unity Catalog managed tables (Delta Lake and Iceberg) on Databricks and refreshes their full-text search indexes, eliminating manual… | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Giới thiệu]] |
| s1 | What operations does predictive optimization run? | L27-51 | prose, table, callout, code:sql | Predictive optimization runs the following operations on Unity Catalog managed tables: OPTIMIZE does not run ZORDER when executed by predictive optimization. Contains table columns Operation, Description; code sql. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#What operations does predictive optimization run?]] |
| s2 | Compute and billing | L52-57 | prose | Predictive optimization runs ANALYZE, OPTIMIZE, VACUUM, and REFRESH INDEX operations using serverless compute for jobs. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Compute and billing]] |
| s3 | Prerequisites | L58-65 | prose, list | The following requirements must be met to use predictive optimization: Your Databricks workspace must be on the Premium plan or above in a supported region. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Prerequisites]] |
| s4 | Enable predictive optimization | L66-78 | prose, table | You can enable predictive optimization for an account, a catalog, a schema, or a table. Contains table columns Unity Catalog object, Privilege. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Enable predictive optimization]] |
| s5 | › Enable or disable predictive optimization for your account | L79-90 | prose, list, callout | An account admin can enable predictive optimization for all metastores in an account. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Enable or disable predictive optimization for your account]] |
| s6 | › Enable or disable predictive optimization for a catalog, schema, or table | L91-107 | prose, callout, code:sql | Predictive optimization uses an inheritance model. Contains code sql. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Enable or disable predictive optimization for a catalog, schema, or table]] |
| s7 | Verify whether predictive optimization is enabled | L108-117 | prose, code:sql | The Predictive Optimization field is a Unity Catalog property that shows whether predictive optimization is enabled. Contains code sql. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Verify whether predictive optimization is enabled]] |
| s8 | Check why predictive optimization skipped a table | L118-126 | prose, list | On Databricks Runtime 18 LTS and above, after predictive optimization evaluates a managed table, you can check why an operation was skipped in two ways: Query the table with DESCRIBE TABLE EXTENDED ... | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Check why predictive optimization skipped a table]] |
| s9 | › Use DESCRIBE TABLE EXTENDED... AS JSON | L127-145 | prose, list, code:sql | DESCRIBE TABLE EXTENDED ... Contains code sql. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Use DESCRIBE TABLE EXTENDED... AS JSON]] |
| s10 | › Use the history tab in Catalog Explorer | L146-168 | prose, table, image | You can view skip reasons in the History tab for a table in Catalog Explorer. Contains table columns DESCRIBE TABLE EXTENDED operation type, Catalog Explorer operation, Description. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Use the history tab in Catalog Explorer]] |
| s11 | Track predictive optimization with system tables | L169-172 | prose | Databricks provides the system table system.storage.predictive_optimization_operations_history for observability into predictive optimization operations, costs, and impact. | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Track predictive optimization with system tables]] |
| s12 | Limitations | L173-179 | prose, list | Predictive optimization does not run on the following table types: Tables loaded to a workspace as OpenSharing recipients; External tables | [[dbx-predictive-optimization-for-unity-catalog-managed-tables#Limitations]] |
