---
topic: databricks-docs
sources: [dbxdoc-databricks-components#s0-s52]
updated: 2026-11-30
---

# Databricks components

Trang tài liệu chính thức Databricks (AWS): Learn fundamental Databricks components such as workspaces, data objects, clusters, machine learning models, and access. Bài giữ nguyên nội dung gốc (tiếng Anh) của 53 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-databricks-components#s0]

This article introduces fundamental components you need to understand in order to use Databricks effectively.

## Accounts and workspaces   ^[dbxdoc-databricks-components#s1]

In Databricks, a *workspace* is a Databricks deployment in the cloud that functions as an environment for your team to access Databricks assets. Your organization can choose to have either multiple workspaces or just one, depending on its needs.

A Databricks *account* represents a single entity that can include multiple workspaces. Accounts enabled for [Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) can be used to manage users and their access to data centrally across all of the workspaces in the account. Billing and support are also handled at the account level.

## Billing: Databricks units (DBUs)   ^[dbxdoc-databricks-components#s2]

Databricks bills based on Databricks units (DBUs), which are units of processing capability per hour based on VM instance type.

See the [Databricks on AWS pricing estimator](https://databricks.com/product/aws-pricing/instance-types).

## Authentication and authorization   ^[dbxdoc-databricks-components#s3]

This section describes concepts that you need to know when you manage Databricks identities and their access to Databricks assets.

### User   ^[dbxdoc-databricks-components#s4]

A unique individual who has access to the system. User identities are represented by email addresses. See [Manage Databricks users](https://docs.databricks.com/aws/en/admin/users-groups/users).

### Service principal   ^[dbxdoc-databricks-components#s5]

A service identity for use with jobs, automated tools, and systems such as scripts, apps, and CI/CD platforms. Service principals are represented by an application ID. See [Service principals](https://docs.databricks.com/aws/en/admin/users-groups/service-principals).

### Group   ^[dbxdoc-databricks-components#s6]

A collection of identities. Groups simplify identity management, making it easier to assign access to workspaces, data, and other securable objects. All Databricks identities can be assigned as members of groups. See [Groups](https://docs.databricks.com/aws/en/admin/users-groups/groups).

### Access control list (ACL)   ^[dbxdoc-databricks-components#s7]

A list of permissions attached to the workspace, cluster, job, table, or experiment. An ACL specifies which users or system processes are granted access to the objects, as well as what operations are allowed on the assets. Each entry in a typical ACL specifies a subject and an operation. See [Access control lists](https://docs.databricks.com/aws/en/security/auth/access-control/).

### Personal access token (PAT)   ^[dbxdoc-databricks-components#s8]

A personal access token is a string used to authenticate REST API calls, [Technology partners](https://docs.databricks.com/aws/en/integrations/) connections, and other tools. See [Authenticate with Databricks personal access tokens (legacy)](https://docs.databricks.com/aws/en/dev-tools/auth/pat).

## Databricks interfaces   ^[dbxdoc-databricks-components#s9]

This section describes the interfaces for accessing your assets in Databricks.

### UI   ^[dbxdoc-databricks-components#s10]

The Databricks UI is a graphical interface for interacting with features, such as workspace folders and their contained objects, data objects, and computational resources.

### Genie One   ^[dbxdoc-databricks-components#s11]

Genie One is a simplified Databricks interface designed for business users. It provides a single entry point to view AI/BI dashboards, ask data questions, and use Databricks Apps, without navigating technical workspace concepts. See [Genie One](https://docs.databricks.com/aws/en/genie-one/).

### REST API   ^[dbxdoc-databricks-components#s12]

The Databricks REST API provides endpoints for modifying or requesting information about Databricks account and workspace objects. See [account reference](https://docs.databricks.com/api/account/introduction) and [workspace reference](https://docs.databricks.com/api/workspace/introduction).

### SQL REST API   ^[dbxdoc-databricks-components#s13]

The SQL REST API allows you to automate tasks on SQL objects. See [SQL API](https://docs.databricks.com/api/statement-execution/v1/statement-execution).

### CLI   ^[dbxdoc-databricks-components#s14]

The [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/) is hosted on [GitHub](https://github.com/databricks/cli). The CLI is built on top of the Databricks REST API.

## Data management   ^[dbxdoc-databricks-components#s15]

This section describes the tools and logical objects used to organize and govern data on Databricks. See [Database objects in Databricks](https://docs.databricks.com/aws/en/database-objects/).

### Unity Catalog   ^[dbxdoc-databricks-components#s16]

Unity Catalog is a unified governance solution for data and AI assets on Databricks that provides centralized access control, auditing, lineage, and data discovery capabilities across Databricks workspaces. See [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog/).

### Catalog   ^[dbxdoc-databricks-components#s17]

Catalogs are the highest level container for organizing and isolating data on Databricks. You can share catalogs across workspaces within the same region and account. See [What are catalogs in Databricks?](https://docs.databricks.com/aws/en/catalogs/).

### Schema   ^[dbxdoc-databricks-components#s18]

Schemas, also known as databases, are contained within catalogs and provide a more granular level of organization. They contain database objects and AI assets, such as volumes, tables, functions, and models. See [What are schemas in Databricks?](https://docs.databricks.com/aws/en/schemas/).

### Table   ^[dbxdoc-databricks-components#s19]

Tables organize and govern access to structured data. You query tables with Apache Spark SQL and Apache Spark APIs. See [Databricks tables](https://docs.databricks.com/aws/en/tables/).

### View   ^[dbxdoc-databricks-components#s20]

A view is a read-only object derived from one or more tables and views. Views save queries that are defined against tables. See [What is a view?](https://docs.databricks.com/aws/en/views/).

### Volume   ^[dbxdoc-databricks-components#s21]

Volumes represent a logical volume of storage in a cloud object storage location and organize and govern access to non-tabular data. Databricks recommends using volumes for managing all access to non-tabular data on cloud object storage. See [What are Unity Catalog volumes?](https://docs.databricks.com/aws/en/volumes/).

### Delta tables   ^[dbxdoc-databricks-components#s22]

By default, all tables created in Databricks are Delta tables. Delta tables are based on the [Delta Lake open source project](https://delta.io/), a framework for high-performance ACID table storage over cloud object stores. A Delta table stores data as a directory of files on cloud object storage and registers table metadata to the metastore within a catalog and schema.

### Metastore   ^[dbxdoc-databricks-components#s23]

Unity Catalog provides an account-level metastore that registers metadata about data, AI, and permissions about catalogs, schemas, and tables. See [Metastore](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects#metastore).

Databricks provides a legacy Hive metastore for customers that have not adopted Unity Catalog. See [Hive metastore table access control (legacy)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/table-acls/).

### Catalog Explorer   ^[dbxdoc-databricks-components#s24]

Catalog Explorer allows you to explore and manage data and AI assets, including schemas (databases), tables, models, volumes (non-tabular data), functions, and registered ML models. You can use it to find data objects and owners, understand data relationships across tables, and manage permissions and sharing. See [What is Catalog Explorer?](https://docs.databricks.com/aws/en/catalog-explorer/).

### DBFS root   ^[dbxdoc-databricks-components#s25]

> [!important]
> Storing and accessing data using DBFS root or DBFS mounts is a deprecated pattern and not recommended by Databricks. Instead, Databricks recommends using Unity Catalog to manage access to all data. See [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog/).

The DBFS root is a storage location available to all users by default. See [What is DBFS?](https://docs.databricks.com/aws/en/dbfs/).

## Computation management   ^[dbxdoc-databricks-components#s26]

This section describes concepts that you need to know to run computations in Databricks.

### Cluster   ^[dbxdoc-databricks-components#s27]

A set of computation resources and configurations on which you run notebooks and jobs. There are two types of clusters: all-purpose and job. See [Compute](https://docs.databricks.com/aws/en/compute/).

- You create an *all-purpose cluster* using the UI, CLI, or REST API. You can manually terminate and restart an all-purpose cluster. Multiple users can share such clusters to do collaborative interactive analysis.
- The Databricks job scheduler creates *a job cluster* when you run a job on a *new job cluster* and terminates the cluster when the job is complete. You *cannot* restart a job cluster.

### Pool   ^[dbxdoc-databricks-components#s28]

A set of idle, ready-to-use instances that reduce cluster start and auto-scaling times. When attached to a pool, a cluster allocates its driver and worker nodes from the pool. See [Pool configuration reference](https://docs.databricks.com/aws/en/compute/pools).

If the pool does not have sufficient idle resources to accommodate the cluster's request, the pool expands by allocating new instances from the instance provider. When an attached cluster is terminated, the instances it used are returned to the pool and can be reused by a different cluster.

### Databricks runtime   ^[dbxdoc-databricks-components#s29]

The set of core components that run on the clusters managed by Databricks. See [Compute](https://docs.databricks.com/aws/en/compute/). Databricks has the following runtimes:

- [Databricks Runtime](https://docs.databricks.com/aws/en/release-notes/runtime/) includes Apache Spark but also adds a number of components and updates that substantially improve the usability, performance, and security of big data analytics.
- [Databricks Runtime for Machine Learning](https://docs.databricks.com/aws/en/machine-learning/) is built on Databricks Runtime and provides prebuilt machine learning infrastructure that is integrated with all of the capabilities of the Databricks workspace. It contains multiple popular libraries, including TensorFlow, Keras, PyTorch, and XGBoost.

### Jobs & Pipelines UI   ^[dbxdoc-databricks-components#s30]

The **Jobs & Pipelines** workspace UI provides entry to the Jobs, Lakeflow pipelines, and Lakeflow Connect UIs, which are tools that allow you to orchestrate and schedule workflows.

### Jobs   ^[dbxdoc-databricks-components#s31]

A non-interactive mechanism for orchestrating and scheduling notebooks, libraries, and other tasks. See [Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/)

### Pipelines   ^[dbxdoc-databricks-components#s32]

Lakeflow pipelines are built on Apache Spark™ Declarative Pipelines (SDP), a declarative framework for building reliable, maintainable, and testable data processing pipelines. See [Spark Declarative Pipelines on Lakeflow](https://docs.databricks.com/aws/en/ldp/).

### Workload   ^[dbxdoc-databricks-components#s33]

Workload is the amount of processing capability needed to perform a task or group of tasks. Databricks identifies two types of workloads: data engineering (job) and data analytics (all-purpose).

- **Data engineering** An (automated) workload runs on *a job cluster* which the Databricks job scheduler creates for each workload.
- **Data analytics** An (interactive) workload runs on an *all-purpose cluster*. Interactive workloads typically run commands within a Databricks [notebook](https://docs.databricks.com/aws/en/notebooks/). However, running a *job* on an *existing all-purpose* cluster is also treated as an interactive workload.

### Execution context   ^[dbxdoc-databricks-components#s34]

The state for a read–eval–print loop (REPL) environment for each supported programming language. The languages supported are Python, R, Scala, and SQL.

## Data engineering   ^[dbxdoc-databricks-components#s35]

Data engineering tools aid collaboration among data scientists, data engineers, data analysts, and machine learning engineers.

### Workspace   ^[dbxdoc-databricks-components#s36]

A [workspace](https://docs.databricks.com/aws/en/workspace/) is an environment for accessing all of your Databricks assets. A workspace organizes objects (notebooks, libraries, dashboards, and experiments) into [folders](https://docs.databricks.com/aws/en/workspace/workspace-browser#folders) and provides access to data objects and computational resources.

### Notebook   ^[dbxdoc-databricks-components#s37]

A web-based interface for creating data science and machine learning workflows that can contain runnable commands, visualizations, and narrative text. See [Databricks notebooks](https://docs.databricks.com/aws/en/notebooks/).

### Library   ^[dbxdoc-databricks-components#s38]

A package of code available to the notebook or job running on your cluster. Databricks runtimes include many libraries, and you can also upload your own. See [Install libraries](https://docs.databricks.com/aws/en/libraries/).

### Git folder (formerly Repos)   ^[dbxdoc-databricks-components#s39]

A folder whose contents are co-versioned together by syncing them to a remote Git repository. [Databricks Git folders](https://docs.databricks.com/aws/en/repos/) integrate with Git to provide source and version control for your projects.

## AI and machine learning   ^[dbxdoc-databricks-components#s40]

Databricks provides an integrated end-to-end environment with managed services for developing and deploying AI and machine learning applications.

### Machine learning runtime   ^[dbxdoc-databricks-components#s41]

To help you develop ML and AI models, Databricks provides a Databricks Runtime for Machine Learning, which automates compute creation with pre-built machine learning and deep learning infrastructure including the most common ML and DL libraries. It also has built-in, pre-configured GPU support including drivers and supporting libraries. Browse to information about the latest runtime releases from [Databricks Runtime release notes versions and compatibility](https://docs.databricks.com/aws/en/release-notes/runtime/).

### Experiment   ^[dbxdoc-databricks-components#s42]

A collection of [MLflow runs](https://docs.databricks.com/aws/en/mlflow/tracking) for developing agents, LLM applications, and ML models. See [Organize training runs with MLflow experiments](https://docs.databricks.com/aws/en/mlflow/experiments).

### Features   ^[dbxdoc-databricks-components#s43]

Features are an important component of ML models. A feature store enables feature sharing and discovery across your organization and also ensures that the same feature computation code is used for model training and inference. See [Databricks Feature Store](https://docs.databricks.com/aws/en/machine-learning/feature-store/).

### AI models   ^[dbxdoc-databricks-components#s44]

Databricks supports the exploration, development, and deployment of AI models, including:

- AI playground, a chat-like environment in the workspace where you can test, prompt, and compare LLMs. See [Chat with LLMs and prototype AI apps using AI Playground](https://docs.databricks.com/aws/en/large-language-models/ai-playground).
- A built-in set of pre-configured foundation models that you can query:
	- See [Pay-per-token Foundation Model APIs](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/#token-foundation-apis).
	- See [\[Recommended\] Deploy foundation models from Unity Catalog](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/deploy-prov-throughput-foundation-model-apis#uc) for foundation models you can serve with a single click.
- Third-party hosted LLMs, called [external models](https://docs.databricks.com/aws/en/machine-learning/foundation-models/external-models/). These models are meant to be used as-is.
- Capabilities to customize a foundation model to optimize its performance for your specific application (often called fine-tuning). See [Foundation Model Fine-tuning (EoL)](https://docs.databricks.com/aws/en/large-language-models/foundation-model-training/).

### Model registry   ^[dbxdoc-databricks-components#s45]

Databricks provides a hosted version of MLflow Model Registry in Unity Catalog. Models registered in Unity Catalog inherit centralized access control, lineage, and cross-workspace discovery and access. See [Manage model lifecycle in Unity Catalog](https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/).

### Model serving   ^[dbxdoc-databricks-components#s46]

Model Serving provides a unified interface to deploy, govern, and query AI models. Each model you serve is available as a REST API that you can integrate into your web or client application. With Model Serving, you can deploy your own models, foundation models, or third-party models hosted outside of Databricks. See [Deploy models using Model Serving](https://docs.databricks.com/aws/en/machine-learning/model-serving/).

## Data warehousing   ^[dbxdoc-databricks-components#s47]

Data warehousing refers to collecting and storing data from multiple sources so it can be quickly accessed for business insights and reporting. Databricks SQL is the collection of services that bring data warehousing capabilities and performance to your existing data lakes. See [Data warehousing architecture](https://docs.databricks.com/aws/en/sql/get-started/data-warehousing-concepts).

### Query   ^[dbxdoc-databricks-components#s48]

A query is a valid SQL statement that allows you to interact with your data. You can author queries using the in-platform [SQL editor](https://docs.databricks.com/aws/en/sql/user/sql-editor/), or connect using a [SQL connector, driver, or API](https://docs.databricks.com/aws/en/dev-tools/sql-drivers-tools). See [Access and manage saved queries](https://docs.databricks.com/aws/en/sql/user/queries/) to learn more about how to work with queries.

### SQL warehouse   ^[dbxdoc-databricks-components#s49]

A computation resource on which you run SQL queries. There are three types of SQL warehouses: Classic, Pro, and Serverless. Databricks recommends using serverless warehouses where available. See [SQL warehouse types](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-types) to compare available features for each warehouse type.

### Query history   ^[dbxdoc-databricks-components#s50]

A list of executed queries and their performance characteristics. Query history allows you to monitor query performance, helping you identify bottlenecks and optimize query runtimes. See [Query history](https://docs.databricks.com/aws/en/sql/user/queries/query-history).

### Visualization   ^[dbxdoc-databricks-components#s51]

A graphical presentation of the result of running a query. See [Visualizations in Databricks notebooks and SQL editor](https://docs.databricks.com/aws/en/visualizations/).

### Dashboard   ^[dbxdoc-databricks-components#s52]

A presentation of data visualizations and commentary. You can use dashboards to automatically send reports to anyone in your Databricks account. Use the Genie Code to help you build visualizations based on natural language prompts. See [Dashboards](https://docs.databricks.com/aws/en/dashboards/). You can also create a dashboard from a notebook. See [Dashboards in Databricks notebooks](https://docs.databricks.com/aws/en/notebooks/dashboards).

## Liên kết
- [[#Authentication and authorization]] **DETAILS** → [[#User]] — mục con *User*
- [[#Authentication and authorization]] **DETAILS** → [[#Service principal]] — mục con *Service principal*
- [[#Authentication and authorization]] **DETAILS** → [[#Group]] — mục con *Group*
- [[#Authentication and authorization]] **DETAILS** → [[#Access control list (ACL)]] — mục con *Access control list (ACL)*
- [[#Authentication and authorization]] **DETAILS** → [[#Personal access token (PAT)]] — mục con *Personal access token (PAT)*
- [[#Databricks interfaces]] **DETAILS** → [[#UI]] — mục con *UI*
- [[#Databricks interfaces]] **DETAILS** → [[#Genie One]] — mục con *Genie One*
- [[#Databricks interfaces]] **DETAILS** → [[#REST API]] — mục con *REST API*
- [[#Databricks interfaces]] **DETAILS** → [[#SQL REST API]] — mục con *SQL REST API*
- [[#Databricks interfaces]] **DETAILS** → [[#CLI]] — mục con *CLI*
- [[#Data management]] **DETAILS** → [[#Unity Catalog]] — mục con *Unity Catalog*
- [[#Data management]] **DETAILS** → [[#Catalog]] — mục con *Catalog*
- [[#Data management]] **DETAILS** → [[#Schema]] — mục con *Schema*
- [[#Data management]] **DETAILS** → [[#Table]] — mục con *Table*
- [[#Data management]] **DETAILS** → [[#View]] — mục con *View*
- [[#Data management]] **DETAILS** → [[#Volume]] — mục con *Volume*
- [[#Data management]] **DETAILS** → [[#Delta tables]] — mục con *Delta tables*
- [[#Data management]] **DETAILS** → [[#Metastore]] — mục con *Metastore*
- [[#Data management]] **DETAILS** → [[#Catalog Explorer]] — mục con *Catalog Explorer*
- [[#Data management]] **DETAILS** → [[#DBFS root]] — mục con *DBFS root*
- [[#Computation management]] **DETAILS** → [[#Cluster]] — mục con *Cluster*
- [[#Computation management]] **DETAILS** → [[#Pool]] — mục con *Pool*
- [[#Computation management]] **DETAILS** → [[#Databricks runtime]] — mục con *Databricks runtime*
- [[#Computation management]] **DETAILS** → [[#Jobs & Pipelines UI]] — mục con *Jobs & Pipelines UI*
- [[#Computation management]] **DETAILS** → [[#Jobs]] — mục con *Jobs*
- [[#Computation management]] **DETAILS** → [[#Pipelines]] — mục con *Pipelines*
- [[#Computation management]] **DETAILS** → [[#Workload]] — mục con *Workload*
- [[#Computation management]] **DETAILS** → [[#Execution context]] — mục con *Execution context*
- [[#Data engineering]] **DETAILS** → [[#Workspace]] — mục con *Workspace*
- [[#Data engineering]] **DETAILS** → [[#Notebook]] — mục con *Notebook*
- [[#Data engineering]] **DETAILS** → [[#Library]] — mục con *Library*
- [[#Data engineering]] **DETAILS** → [[#Git folder (formerly Repos)]] — mục con *Git folder (formerly Repos)*
- [[#AI and machine learning]] **DETAILS** → [[#Machine learning runtime]] — mục con *Machine learning runtime*
- [[#AI and machine learning]] **DETAILS** → [[#Experiment]] — mục con *Experiment*
- [[#AI and machine learning]] **DETAILS** → [[#Features]] — mục con *Features*
- [[#AI and machine learning]] **DETAILS** → [[#AI models]] — mục con *AI models*
- [[#AI and machine learning]] **DETAILS** → [[#Model registry]] — mục con *Model registry*
- [[#AI and machine learning]] **DETAILS** → [[#Model serving]] — mục con *Model serving*
- [[#Data warehousing]] **DETAILS** → [[#Query]] — mục con *Query*
- [[#Data warehousing]] **DETAILS** → [[#SQL warehouse]] — mục con *SQL warehouse*
- [[#Data warehousing]] **DETAILS** → [[#Query history]] — mục con *Query history*
- [[#Data warehousing]] **DETAILS** → [[#Visualization]] — mục con *Visualization*
- [[#Data warehousing]] **DETAILS** → [[#Dashboard]] — mục con *Dashboard*

## Liên quan
- [[dbx-what-is-unity-catalog]] — trang gốc có link tới trang *What is Unity Catalog?*
- [[dbx-databricks-cli]] — trang gốc có link tới trang *Databricks CLI*
- [[dbx-what-is-a-view]] — trang gốc có link tới trang *What is a view?*
- [[dbx-unity-catalog-securable-objects-reference]] — trang gốc có link tới trang *Unity Catalog securable objects reference*
- [[dbx-compute]] — trang gốc có link tới trang *Compute*
- [[dbx-lakeflow-jobs]] — trang gốc có link tới trang *Lakeflow Jobs*
- [[dbx-install-libraries]] — trang gốc có link tới trang *Install libraries*
- [[dbx-databricks-git-folders]] — trang gốc có link tới trang *Databricks Git folders*
- [[dbx-sql-warehouse-types]] — trang gốc có link tới trang *SQL warehouse types*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-databricks-components]] (silver) — https://docs.databricks.com/aws/en/getting-started/concepts
