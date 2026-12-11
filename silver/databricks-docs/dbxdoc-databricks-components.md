---
doc_id: dbxdoc-databricks-components
title: "Databricks components"
bronze: "bronze/databricks-docs-de-associate/Databricks components.md"
bronze_sha1: aa06caa60c55
source_url: https://docs.databricks.com/aws/en/getting-started/concepts
doc_type: article
topic: databricks-docs
topics_secondary: [de-learning-resources]
language: en
indexed: 2026-11-30
---

# Databricks components

Trang tài liệu chính thức Databricks (AWS). Learn fundamental Databricks components such as workspaces, data objects, clusters, machine learning models, and access. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (phần mở đầu) | L13-14 | prose | This article introduces fundamental components you need to understand in order to use Databricks effectively. | [[dbx-databricks-components#Giới thiệu]] |
| s1 | Accounts and workspaces | L15-20 | prose | In Databricks, a *workspace* is a Databricks deployment in the cloud that functions as an environment for your team to access Databricks assets. | [[dbx-databricks-components#Accounts and workspaces]] |
| s2 | Billing: Databricks units (DBUs) | L21-26 | prose | Databricks bills based on Databricks units (DBUs), which are units of processing capability per hour based on VM instance type. | [[dbx-databricks-components#Billing: Databricks units (DBUs)]] |
| s3 | Authentication and authorization | L27-30 | prose | This section describes concepts that you need to know when you manage Databricks identities and their access to Databricks assets. | [[dbx-databricks-components#Authentication and authorization]] |
| s4 | › User | L31-34 | prose | A unique individual who has access to the system. | [[dbx-databricks-components#User]] |
| s5 | › Service principal | L35-38 | prose | A service identity for use with jobs, automated tools, and systems such as scripts, apps, and CI/CD platforms. | [[dbx-databricks-components#Service principal]] |
| s6 | › Group | L39-42 | prose | A collection of identities. | [[dbx-databricks-components#Group]] |
| s7 | › Access control list (ACL) | L43-46 | prose | A list of permissions attached to the workspace, cluster, job, table, or experiment. | [[dbx-databricks-components#Access control list (ACL)]] |
| s8 | › Personal access token (PAT) | L47-50 | prose | A personal access token is a string used to authenticate REST API calls, Technology partners connections, and other tools. | [[dbx-databricks-components#Personal access token (PAT)]] |
| s9 | Databricks interfaces | L51-54 | prose | This section describes the interfaces for accessing your assets in Databricks. | [[dbx-databricks-components#Databricks interfaces]] |
| s10 | › UI | L55-58 | prose | The Databricks UI is a graphical interface for interacting with features, such as workspace folders and their contained objects, data objects, and computational resources. | [[dbx-databricks-components#UI]] |
| s11 | › Genie One | L59-62 | prose | Genie One is a simplified Databricks interface designed for business users. | [[dbx-databricks-components#Genie One]] |
| s12 | › REST API | L63-66 | prose | The Databricks REST API provides endpoints for modifying or requesting information about Databricks account and workspace objects. | [[dbx-databricks-components#REST API]] |
| s13 | › SQL REST API | L67-70 | prose | The SQL REST API allows you to automate tasks on SQL objects. | [[dbx-databricks-components#SQL REST API]] |
| s14 | › CLI | L71-74 | prose | The Databricks CLI is hosted on GitHub. | [[dbx-databricks-components#CLI]] |
| s15 | Data management | L75-78 | prose | This section describes the tools and logical objects used to organize and govern data on Databricks. | [[dbx-databricks-components#Data management]] |
| s16 | › Unity Catalog | L79-82 | prose | Unity Catalog is a unified governance solution for data and AI assets on Databricks that provides centralized access control, auditing, lineage, and data discovery capabilities across Databricks workspaces. | [[dbx-databricks-components#Unity Catalog]] |
| s17 | › Catalog | L83-86 | prose | Catalogs are the highest level container for organizing and isolating data on Databricks. | [[dbx-databricks-components#Catalog]] |
| s18 | › Schema | L87-90 | prose | Schemas, also known as databases, are contained within catalogs and provide a more granular level of organization. | [[dbx-databricks-components#Schema]] |
| s19 | › Table | L91-94 | prose | Tables organize and govern access to structured data. | [[dbx-databricks-components#Table]] |
| s20 | › View | L95-98 | prose | A view is a read-only object derived from one or more tables and views. | [[dbx-databricks-components#View]] |
| s21 | › Volume | L99-102 | prose | Volumes represent a logical volume of storage in a cloud object storage location and organize and govern access to non-tabular data. | [[dbx-databricks-components#Volume]] |
| s22 | › Delta tables | L103-106 | prose | By default, all tables created in Databricks are Delta tables. | [[dbx-databricks-components#Delta tables]] |
| s23 | › Metastore | L107-112 | prose | Unity Catalog provides an account-level metastore that registers metadata about data, AI, and permissions about catalogs, schemas, and tables. | [[dbx-databricks-components#Metastore]] |
| s24 | › Catalog Explorer | L113-116 | prose | Catalog Explorer allows you to explore and manage data and AI assets, including schemas (databases), tables, models, volumes (non-tabular data), functions, and registered ML models. | [[dbx-databricks-components#Catalog Explorer]] |
| s25 | › DBFS root | L117-123 | prose, callout | Storing and accessing data using DBFS root or DBFS mounts is a deprecated pattern and not recommended by Databricks. | [[dbx-databricks-components#DBFS root]] |
| s26 | Computation management | L124-127 | prose | This section describes concepts that you need to know to run computations in Databricks. | [[dbx-databricks-components#Computation management]] |
| s27 | › Cluster | L128-134 | prose, list | A set of computation resources and configurations on which you run notebooks and jobs. | [[dbx-databricks-components#Cluster]] |
| s28 | › Pool | L135-140 | prose | A set of idle, ready-to-use instances that reduce cluster start and auto-scaling times. | [[dbx-databricks-components#Pool]] |
| s29 | › Databricks runtime | L141-147 | prose, list | The set of core components that run on the clusters managed by Databricks. | [[dbx-databricks-components#Databricks runtime]] |
| s30 | › Jobs & Pipelines UI | L148-151 | prose | The Jobs & Pipelines workspace UI provides entry to the Jobs, Lakeflow pipelines, and Lakeflow Connect UIs, which are tools that allow you to orchestrate and schedule workflows. | [[dbx-databricks-components#Jobs & Pipelines UI]] |
| s31 | › Jobs | L152-155 | prose | A non-interactive mechanism for orchestrating and scheduling notebooks, libraries, and other tasks. | [[dbx-databricks-components#Jobs]] |
| s32 | › Pipelines | L156-159 | prose | Lakeflow pipelines are built on Apache Spark™ Declarative Pipelines (SDP), a declarative framework for building reliable, maintainable, and testable data processing pipelines. | [[dbx-databricks-components#Pipelines]] |
| s33 | › Workload | L160-166 | prose, list | Workload is the amount of processing capability needed to perform a task or group of tasks. | [[dbx-databricks-components#Workload]] |
| s34 | › Execution context | L167-170 | prose | The state for a read–eval–print loop (REPL) environment for each supported programming language. | [[dbx-databricks-components#Execution context]] |
| s35 | Data engineering | L171-174 | prose | Data engineering tools aid collaboration among data scientists, data engineers, data analysts, and machine learning engineers. | [[dbx-databricks-components#Data engineering]] |
| s36 | › Workspace | L175-178 | prose | A workspace is an environment for accessing all of your Databricks assets. | [[dbx-databricks-components#Workspace]] |
| s37 | › Notebook | L179-182 | prose | A web-based interface for creating data science and machine learning workflows that can contain runnable commands, visualizations, and narrative text. | [[dbx-databricks-components#Notebook]] |
| s38 | › Library | L183-186 | prose | A package of code available to the notebook or job running on your cluster. | [[dbx-databricks-components#Library]] |
| s39 | › Git folder (formerly Repos) | L187-190 | prose | A folder whose contents are co-versioned together by syncing them to a remote Git repository. | [[dbx-databricks-components#Git folder (formerly Repos)]] |
| s40 | AI and machine learning | L191-194 | prose | Databricks provides an integrated end-to-end environment with managed services for developing and deploying AI and machine learning applications. | [[dbx-databricks-components#AI and machine learning]] |
| s41 | › Machine learning runtime | L195-198 | prose | To help you develop ML and AI models, Databricks provides a Databricks Runtime for Machine Learning, which automates compute creation with pre-built machine learning and deep learning infrastructure including the… | [[dbx-databricks-components#Machine learning runtime]] |
| s42 | › Experiment | L199-202 | prose | A collection of MLflow runs for developing agents, LLM applications, and ML models. | [[dbx-databricks-components#Experiment]] |
| s43 | › Features | L203-206 | prose | Features are an important component of ML models. | [[dbx-databricks-components#Features]] |
| s44 | › AI models | L207-217 | prose, list | Databricks supports the exploration, development, and deployment of AI models, including: AI playground, a chat-like environment in the workspace where you can test, prompt, and compare LLMs. | [[dbx-databricks-components#AI models]] |
| s45 | › Model registry | L218-221 | prose | Databricks provides a hosted version of MLflow Model Registry in Unity Catalog. | [[dbx-databricks-components#Model registry]] |
| s46 | › Model serving | L222-225 | prose | Model Serving provides a unified interface to deploy, govern, and query AI models. | [[dbx-databricks-components#Model serving]] |
| s47 | Data warehousing | L226-229 | prose | Data warehousing refers to collecting and storing data from multiple sources so it can be quickly accessed for business insights and reporting. | [[dbx-databricks-components#Data warehousing]] |
| s48 | › Query | L230-233 | prose | A query is a valid SQL statement that allows you to interact with your data. | [[dbx-databricks-components#Query]] |
| s49 | › SQL warehouse | L234-237 | prose | A computation resource on which you run SQL queries. | [[dbx-databricks-components#SQL warehouse]] |
| s50 | › Query history | L238-241 | prose | A list of executed queries and their performance characteristics. | [[dbx-databricks-components#Query history]] |
| s51 | › Visualization | L242-245 | prose | A graphical presentation of the result of running a query. | [[dbx-databricks-components#Visualization]] |
| s52 | › Dashboard | L246-249 | prose | A presentation of data visualizations and commentary. | [[dbx-databricks-components#Dashboard]] |
