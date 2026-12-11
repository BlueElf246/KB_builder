---
doc_id: dbxdoc-notebook-scoped-python-libraries
title: "Notebook-scoped Python libraries"
bronze: "bronze/databricks-docs-de-associate/Notebook-scoped Python libraries.md"
bronze_sha1: f3f0e68b41d3
source_url: https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Notebook-scoped Python libraries

Trang tài liệu chính thức Databricks (AWS). Learn how to manage Python packages and notebook-scoped libraries in Databricks. Thuộc phần *Troubleshooting, Monitoring, and Optimization* (10%), mục tiêu "Lỗi khởi động cluster, xung đột thư viện, out-of-memory" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-26 | prose | Notebook-scoped libraries let you create, modify, save, reuse, and share custom Python environments that are specific to a notebook. | [[dbx-notebook-scoped-python-libraries#Giới thiệu]] |
| s1 | Manage libraries with %uv commands | L27-30 | prose | The %uv magic command uses uv, a Python package and project manager. | [[dbx-notebook-scoped-python-libraries#Manage libraries with %uv commands]] |
| s2 | › Create reproducible project environments with %uv | L31-67 | prose, table, callout, code:toml | %uv project commands require a serverless notebook running environment version 5 or above. Contains table columns Command, Description; code toml. | [[dbx-notebook-scoped-python-libraries#Create reproducible project environments with %uv]] |
| s3 | › Faster installs with %uv pip | L68-87 | prose, callout, code:python×2 | %uv pip is only available on serverless notebooks running environment version 5 or above. Contains code python×2. | [[dbx-notebook-scoped-python-libraries#Faster installs with %uv pip]] |
| s4 | › › %uv pip limitations | L88-94 | list | %uv pip uninstall cannot fully remove libraries that are preinstalled on the serverless environment. | [[dbx-notebook-scoped-python-libraries#%uv pip limitations]] |
| s5 | Manage libraries with %pip commands | L95-102 | prose, callout | The %pip command is equivalent to the pip command and supports the same API. | [[dbx-notebook-scoped-python-libraries#Manage libraries with %pip commands]] |
| s6 | Install a library with %pip | L103-108 | code:python | Contains code python. | [[dbx-notebook-scoped-python-libraries#Install a library with %pip]] |
| s7 | Install a Python wheel package with %pip | L109-114 | code:python | Contains code python. | [[dbx-notebook-scoped-python-libraries#Install a Python wheel package with %pip]] |
| s8 | Uninstall a library with %pip | L115-125 | prose, callout, code:python | You cannot uninstall a library that is included in Databricks Runtime release notes versions and compatibility or a library that has been installed as a cluster library. Contains code python. | [[dbx-notebook-scoped-python-libraries#Uninstall a library with %pip]] |
| s9 | Install a library from a version control system with %pip | L126-133 | prose, code:python | You can add parameters to the URL to specify things like the version or git subdirectory. Contains code python. | [[dbx-notebook-scoped-python-libraries#Install a library from a version control system with %pip]] |
| s10 | Install a private package with credentials managed by Databricks secrets with %pip | L134-155 | prose, code:python×2, code:bash×2 | pip supports installing packages from private sources with basic authentication, including private version control systems and private package repositories, such as Nexus and Artifactory. Contains code python×2, bash×2. | [[dbx-notebook-scoped-python-libraries#Install a private package with credentials managed by Databricks secrets with %pip]] |
| s11 | Install a package from DBFS with %pip | L156-168 | prose, callout, code:python | Any workspace user can modify files stored in DBFS. Contains code python. | [[dbx-notebook-scoped-python-libraries#Install a package from DBFS with %pip]] |
| s12 | Install a package from a volume with %pip | L169-181 | prose, callout, code:python | This feature is in Public Preview. Contains code python. | [[dbx-notebook-scoped-python-libraries#Install a package from a volume with %pip]] |
| s13 | Install a package stored as a workspace file with %pip | L182-189 | prose, code:python | With Databricks Runtime 11.3 LTS and above, you can use %pip to install a private package that has been saved as a workspace file. Contains code python. | [[dbx-notebook-scoped-python-libraries#Install a package stored as a workspace file with %pip]] |
| s14 | Save libraries in a requirements file | L190-197 | prose, code:python | Any subdirectories in the file path must already exist. Contains code python. | [[dbx-notebook-scoped-python-libraries#Save libraries in a requirements file]] |
| s15 | Use a requirements file to install libraries | L198-210 | prose, callout, code:python | A requirements file contains a list of packages to be installed using pip. Contains code python. | [[dbx-notebook-scoped-python-libraries#Use a requirements file to install libraries]] |
| s16 | Driver node size recommendations | L211-221 | prose, list | Using notebook-scoped libraries might result in more traffic to the driver node as it works to keep the environment consistent across executor nodes. | [[dbx-notebook-scoped-python-libraries#Driver node size recommendations]] |
| s17 | Differences between %pip, %sh pip, and!pip | L222-227 | prose | %sh and ! execute a shell command in a notebook; the former is a Databricks auxiliary magic command while the latter is a feature of IPython. | [[dbx-notebook-scoped-python-libraries#Differences between %pip, %sh pip, and!pip]] |
| s18 | Known issues | L228-231 | list | On Databricks Runtime 9.1 LTS, notebook-scoped libraries are incompatible with batch streaming jobs. | [[dbx-notebook-scoped-python-libraries#Known issues]] |
