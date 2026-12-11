---
topic: databricks-docs
sources: [dbxdoc-what-is-databricks#s0-s11]
updated: 2026-11-30
---

# What is Databricks?

Trang tài liệu chính thức Databricks (AWS): Learn what the Databricks Data + AI Platform is. Bài giữ nguyên nội dung gốc (tiếng Anh) của 12 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-what-is-databricks#s0]

Databricks is a unified, open analytics platform for building, deploying, sharing, and maintaining enterprise-grade data, analytics, and AI solutions at scale. The Databricks Data + AI Platform integrates with cloud storage and security in your cloud account, and manages and deploys cloud infrastructure for you.

![[bronze/attachments/a6b2a5b5129360a733ce88756923f01c_MD5.png]]
[Source](https://docs.databricks.com/aws/en/assets/images/data_intelligence_engine-5293849e711ddffe8e6e86418e36ae31.png)

Databricks uses AI with the [data lakehouse](https://docs.databricks.com/aws/en/lakehouse/) to understand the unique semantics of your data. Then, it automatically optimizes performance and manages infrastructure to match your business needs.

Natural language processing learns your business's language, so you can search and discover data by asking a question in your own words. Natural language assistance helps you write code, troubleshoot errors, and find answers in documentation.

## Managed open source integration   ^[dbxdoc-what-is-databricks#s1]

Databricks is committed to the open source community and manages updates of open source integrations with the Databricks Runtime releases. The following technologies are open source projects originally created by Databricks employees:

- [Delta Lake](https://delta.io/) and [OpenSharing](https://opensharing.io/)
- [MLflow](https://mlflow.org/)
- [Apache Spark](https://spark.apache.org/) and [Structured Streaming](https://spark.apache.org/streaming/)
- [Redash](https://redash.io/)
- [Unity Catalog](https://docs.unitycatalog.io/)

## Common use cases   ^[dbxdoc-what-is-databricks#s2]

The following use cases highlight some of the ways customers use Databricks to accomplish tasks essential to processing, storing, and analyzing the data that drives critical business functions and decisions.

## Build an enterprise data lakehouse   ^[dbxdoc-what-is-databricks#s3]

The data lakehouse combines enterprise data warehouses and data lakes to accelerate, simplify, and unify enterprise data solutions. Data engineers, data scientists, analysts, and production systems can all use the data lakehouse as their single source of truth, providing access to consistent data and reducing the complexities of building, maintaining, and syncing many distributed data systems. See [What is a data lakehouse?](https://docs.databricks.com/aws/en/lakehouse/).

## ETL and data engineering   ^[dbxdoc-what-is-databricks#s4]

Whether you're generating dashboards or powering artificial intelligence applications, data engineering provides the backbone for data-centric companies by making sure data is available, clean, and stored in data models for efficient discovery and use. Databricks combines the power of [Apache Spark](https://docs.databricks.com/aws/en/spark/) with [Delta](https://docs.databricks.com/aws/en/delta/) and custom tools to provide an unrivaled ETL experience. Use SQL, Python, and Scala to compose ETL logic and orchestrate scheduled job deployment with a few clicks.

[Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/) further simplify ETL by intelligently managing dependencies between datasets and automatically deploying and scaling production infrastructure to ensure timely and accurate data delivery to your specifications.

Databricks provides tools for [data ingestion](https://docs.databricks.com/aws/en/ingestion/), including [Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/), an efficient and scalable tool for incrementally and idempotently loading data from cloud object storage and data lakes into the data lakehouse.

## Machine learning, AI, and data science   ^[dbxdoc-what-is-databricks#s5]

Databricks machine learning expands the core functionality of the platform with a suite of tools tailored to the needs of data scientists and ML engineers, including [MLflow](https://docs.databricks.com/aws/en/mlflow/) and [Databricks Runtime for Machine Learning](https://docs.databricks.com/aws/en/machine-learning/).

### Large language models and AI   ^[dbxdoc-what-is-databricks#s6]

Databricks Runtime for Machine Learning includes libraries like [Hugging Face Transformers](https://docs.databricks.com/aws/en/machine-learning/train-model/huggingface/) that allow you to integrate existing pre-trained models or other open source libraries into your workflow. The Databricks MLflow integration makes it easy to use the MLflow tracking service with transformer pipelines, models, and processing components. Integrate [OpenAI](https://platform.openai.com/docs/introduction) models or solutions from partners like [John Snow Labs](https://docs.databricks.com/aws/en/machine-learning/reference-solutions/natural-language-processing#john-snow-labs) in your Databricks workflows.

With Databricks, customize a LLM on your data for your specific task. With the support of open source tooling, such as Hugging Face and DeepSpeed, you can efficiently take a foundation LLM and start training with your own data for more accuracy for your domain and workload.

In addition, Databricks provides AI functions that SQL data analysts can use to access LLMs, including from OpenAI, directly within their data pipelines and workflows. See [Transform unstructured data using AI Functions](https://docs.databricks.com/aws/en/large-language-models/ai-functions).

## Data warehousing, analytics, and BI   ^[dbxdoc-what-is-databricks#s7]

Databricks combines user-friendly UIs with cost-effective compute resources and infinitely scalable, affordable storage to provide a powerful platform for running analytic queries. Administrators configure scalable compute clusters as [SQL warehouses](https://docs.databricks.com/aws/en/compute/sql-warehouse/), so end users can run queries without managing the complexities of working in the cloud. SQL users can query data in the lakehouse using the [SQL query editor](https://docs.databricks.com/aws/en/sql/user/sql-editor/) or in notebooks. [Notebooks](https://docs.databricks.com/aws/en/notebooks/) support Python, R, and Scala in addition to SQL, and let users embed [visualizations](https://docs.databricks.com/aws/en/visualizations/) alongside links, images, and commentary written in markdown.

To deliver consistent insights, define a shared semantic layer with [Unity Catalog semantics](https://docs.databricks.com/aws/en/uc-semantics/). You define business KPIs once as [metric views](https://docs.databricks.com/aws/en/uc-semantics/metric-views/) and query them across any dimension, giving both people and AI tools a single, governed source for your metrics. On top of this layer, you can build [AI/BI dashboards](https://docs.databricks.com/aws/en/dashboards/), which provide AI-assisted authoring, an enhanced visualization library, and a streamlined configuration experience. Business users can also explore data in natural language with [Genie Agents](https://docs.databricks.com/aws/en/genie-agents/), which use AI tailored to your organization's terminology and data.

## Data governance and secure data sharing   ^[dbxdoc-what-is-databricks#s8]

Unity Catalog provides a unified data governance model for the data lakehouse. Cloud administrators configure and integrate coarse access control permissions for Unity Catalog, and then Databricks administrators can manage permissions for teams and individuals. Privileges are managed with access control lists (ACLs) through either user-friendly UIs or SQL syntax, making it easier for database administrators to secure access to data without needing to scale on cloud-native identity access management (IAM) and networking.

Unity Catalog makes running secure analytics in the cloud simple, and provides a division of responsibility that helps limit the reskilling or upskilling necessary for both administrators and end users of the platform. See [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog/).

The lakehouse makes data sharing within your organization as simple as granting query access to a table or view. For sharing outside of your secure environment, Unity Catalog features a managed version of [OpenSharing](https://docs.databricks.com/aws/en/opensharing/).

## DevOps, CI/CD, and task orchestration   ^[dbxdoc-what-is-databricks#s9]

The development lifecycles for ETL pipelines, ML models, and analytics dashboards each present their own unique challenges. Databricks allows all of your users to leverage a single data source, which reduces duplicate efforts and out-of-sync reporting. By additionally providing a suite of common tools for versioning, automating, scheduling, deploying code and production resources, you can simplify your overhead for monitoring, orchestration, and operations.

[Jobs](https://docs.databricks.com/aws/en/jobs/) schedule Databricks notebooks, SQL queries, and other arbitrary code. [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/) allow you to define, deploy, and run Databricks resources such as jobs and pipelines programmatically. [Git folders](https://docs.databricks.com/aws/en/repos/) let you sync Databricks projects with a number of popular git providers.

For CI/CD best practices and recommendations, see [CI/CD workflows on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/flows) and [Developer best practices on Databricks](https://docs.databricks.com/aws/en/developers/best-practices). For a complete overview of tools for developers, see [Develop on Databricks](https://docs.databricks.com/aws/en/developers/).

## Real-time and streaming analytics   ^[dbxdoc-what-is-databricks#s10]

Databricks leverages Apache Spark Structured Streaming to work with streaming data and incremental data changes. Structured Streaming integrates tightly with Delta Lake, and these technologies provide the foundations for both Lakeflow pipelines and Auto Loader. See [Structured Streaming concepts](https://docs.databricks.com/aws/en/structured-streaming/concepts).

## Online transactional processing   ^[dbxdoc-what-is-databricks#s11]

Lakebase is an online transactional processing (OLTP) database that is fully integrated with the Databricks Data + AI Platform. This fully managed Postgres database allows you to create and manage OLTP databases stored in Databricks-managed storage. See [Lakebase Postgres](https://docs.databricks.com/aws/en/oltp/projects/).

## Liên kết
- [[#Machine learning, AI, and data science]] **DETAILS** → [[#Large language models and AI]] — mục con *Large language models and AI*

## Liên quan
- [[dbx-what-is-delta-lake-in-databricks]] — trang gốc có link tới trang *What is Delta Lake in Databricks?*
- [[dbx-ingest-with-sql-and-spark-apis]] — trang gốc có link tới trang *Ingest with SQL and Spark APIs*
- [[dbx-what-is-auto-loader]] — trang gốc có link tới trang *What is Auto Loader?*
- [[dbx-what-is-unity-catalog]] — trang gốc có link tới trang *What is Unity Catalog?*
- [[dbx-lakeflow-jobs]] — trang gốc có link tới trang *Lakeflow Jobs*
- [[dbx-what-are-declarative-automation-bundles]] — trang gốc có link tới trang *What are Declarative Automation Bundles?*
- [[dbx-databricks-git-folders]] — trang gốc có link tới trang *Databricks Git folders*
- [[dbx-structured-streaming-concepts]] — trang gốc có link tới trang *Structured Streaming concepts*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-what-is-databricks]] (silver) — https://docs.databricks.com/aws/en/introduction
