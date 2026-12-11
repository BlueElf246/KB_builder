---
doc_id: dbxdoc-install-libraries
title: "Install libraries"
bronze: "bronze/databricks-docs-de-associate/Install libraries.md"
bronze_sha1: be0ed24870c7
source_url: https://docs.databricks.com/aws/en/libraries
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Install libraries

Trang tài liệu chính thức Databricks (AWS). Learn how to make third-party or custom code available in Databricks using libraries. Learn about the different modes for installing libraries on Databricks. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Lỗi khởi động cluster, xung đột thư viện, out-of-memory" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-19 | prose, callout | This section doesn't apply to compute that manages dependencies with environments. | [[dbx-install-libraries#Giới thiệu]] |
| s1 | Compute-scoped libraries | L20-40 | prose, list, callout | You can install libraries on a compute resource so that they can be used by all notebooks and jobs running on the compute. | [[dbx-install-libraries#Compute-scoped libraries]] |
| s2 | › Recommendations for uploading libraries | L41-55 | prose, table, callout | Databricks supports most configuration installations of Python, JAR, and R libraries, but there are some unsupported scenarios. Contains table columns Configuration, Recommendation. | [[dbx-install-libraries#Recommendations for uploading libraries]] |
| s3 | › Python library support | L56-72 | prose, table, callout | The following table indicates Databricks Runtime version compatibility for Python wheel files for different compute access modes based on the library source location. Contains table columns Standard access mode, Dedicated access mode, No isolation shared access mode *(Legacy)*. | [[dbx-install-libraries#Python library support]] |
| s4 | › Java and Scala library support | L73-89 | prose, table, callout | The following table indicates Databricks Runtime version compatibility for JAR files for different compute access modes based on the library source location. Contains table columns Standard access mode, Dedicated access mode, No isolation shared access mode *(Legacy)*. | [[dbx-install-libraries#Java and Scala library support]] |
| s5 | › R library support | L90-97 | prose, table | The following table indicates Databricks Runtime version compatibility for CRAN packages for different compute access modes. Contains table columns Standard access mode, Dedicated access mode, No isolation shared access mode *(Legacy)*. | [[dbx-install-libraries#R library support]] |
| s6 | › Installer identity | L98-105 | prose, table | When you install a library from Workspace files or Unity Catalog volumes, an identity may be associated with the installation depending on the compute access mode. Contains table columns Standard access mode, Dedicated access mode, No isolation shared access mode *(Legacy)*. | [[dbx-install-libraries#Installer identity]] |
| s7 | Notebook-scoped libraries | L106-118 | prose, list, callout | Notebook-scoped libraries, available for Python and R, allow you to install libraries and create an environment scoped to a notebook session. | [[dbx-install-libraries#Notebook-scoped libraries]] |
| s8 | Python environment management | L119-131 | prose, table | The following table provides an overview of options you can use to install Python libraries in Databricks. Contains table columns Python package source, Notebook-scoped libraries with %pip, Notebook-scoped libraries with base environment YAML file, Compute-scoped libraries, Job libraries with Jobs API. | [[dbx-install-libraries#Python environment management]] |
| s9 | Python library precedence | L132-149 | prose, list, callout | You might encounter a situation where you need to override the version for a built-in library, or have a custom library that conflicts in name with another library installed on the compute resource. | [[dbx-install-libraries#Python library precedence]] |
