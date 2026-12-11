# databricks-docs

Tài liệu chính thức Databricks (docs.databricks.com, bản AWS, tiếng Anh) — 185 trang chọn lọc để ôn đề Databricks Certified Data Engineer Associate, mỗi trang một bài giữ nguyên nội dung gốc, xếp theo 7 phần và mục tiêu của đề cương.

## Databricks Intelligence Platform (6%)

**Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog**
- [[dbx-architecture]] — Architecture: Learn about Databricks architecture concepts including platform fundamentals and lakehouse design patterns.
- [[dbx-best-practices-delta-lake]] — Best practices: Delta Lake: Best practices and recommendations for using Delta Lake on Databricks.
- [[dbx-databricks-components]] — Databricks components: Learn fundamental Databricks components such as workspaces, data objects, clusters, machine learning models, and access.
- [[dbx-tutorial-create-and-manage-delta-lake-tables]] — Tutorial: Create and manage Delta Lake tables: Create, upsert, read, write, update, delete, display history, query using time travel, optimize, liquid clustering, and clean up operations for Delta Lake tables.
- [[dbx-unity-catalog-best-practices]] — Unity Catalog best practices: Learn best practices for setting up data governance and data isolation in Databricks using Unity Catalog.
- [[dbx-unity-catalog-securable-objects-reference]] — Unity Catalog securable objects reference: Learn about securable objects in Unity Catalog.
- [[dbx-what-are-tables-in-databricks]] — What are tables in Databricks?: Learn about the different table types that Databricks supports.
- [[dbx-what-is-databricks]] — What is Databricks?: Learn what the Databricks Data + AI Platform is.
- [[dbx-what-is-delta-lake-in-databricks]] — What is Delta Lake in Databricks?: Delta Lake is the default open-source storage format for all Databricks tables, providing ACID transactions, scalable metadata handling, and unified support for batch and streaming workloads.
- [[dbx-what-is-unity-catalog]] — What is Unity Catalog?: Learn how to use Unity Catalog to perform unified data governance for data and AI assets across Databricks workspaces.
- [[dbx-work-with-table-history]] — Work with table history: Audit every write to a Delta Lake or Apache Iceberg table with DESCRIBE HISTORY, query earlier versions with time travel, and restore a table to a past state.

**Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload**
- [[dbx-choose-a-performance-mode-for-serverless-jobs-and-pipelines]] — Choose a performance mode for serverless jobs and pipelines: Choose a performance mode for serverless jobs and pipelines, compare startup time and cost, and set the mode for each workload.
- [[dbx-classic-compute-overview]] — Classic compute overview: Learn how users can access and create compute to run their queries and workloads.
- [[dbx-compute-selection-recommendations]] — Compute selection recommendations: Choose Databricks compute for notebooks, jobs, pipelines, and SQL workloads, and evaluate serverless performance modes for scheduled batch jobs.
- [[dbx-compute]] — Compute: Learn about the types of Databricks compute available in your workspace.
- [[dbx-configure-compute-for-jobs]] — Configure compute for jobs: Configure compute for Lakeflow Jobs: choose serverless or classic compute per task, share compute across tasks, and review or swap job compute.
- [[dbx-connect-to-serverless-compute]] — Connect to serverless compute: Run notebooks, jobs, and Lakeflow pipelines on Databricks-managed serverless compute. Check requirements and choose a performance mode for scheduled workloads.
- [[dbx-dedicated-compute-overview]] — Dedicated compute overview: Learn about dedicated compute access mode for enhanced security and fine-grained access control.
- [[dbx-sql-warehouse-sizing-scaling-and-queuing-behavior]] — SQL warehouse sizing, scaling, and queuing behavior: Learn about SQL warehouse sizing, autoscaling, and queuing behavior.
- [[dbx-sql-warehouse-types]] — SQL warehouse types: Compare serverless, pro, classic, and Lakehouse Real-Time SQL warehouse types on Databricks by performance features, use cases, and defaults.
- [[dbx-serverless-compute-limitations]] — Serverless compute limitations: Check supported languages, user-defined function memory limits, networking, and caching requirements for Databricks serverless notebooks and jobs.
- [[dbx-standard-compute-overview]] — Standard compute overview: Learn about standard compute access mode for collaborative data engineering and analytics workloads.

## Data Ingestion and Loading (21%)

**Auto Loader: schema enforcement/evolution, directory listing vs file notification**
- [[dbx-auto-loader-best-practices]] — Auto Loader best practices: Best practices for setting up and running Auto Loader reliably, cost-effectively, and at scale.
- [[dbx-common-data-loading-patterns]] — Common data loading patterns: Learn common data loading patterns leveraging Auto Loader.
- [[dbx-compare-auto-loader-file-detection-modes]] — Compare Auto Loader file detection modes: Compare directory listing and file notification modes for Auto Loader.
- [[dbx-configure-auto-loader-streams-in-directory-listing-mode]] — Configure Auto Loader streams in directory listing mode: Learn about features and optimizations when using Auto Loader in directory listing mode.
- [[dbx-configure-auto-loader-streams-in-file-notification-mode]] — Configure Auto Loader streams in file notification mode: Configure Auto Loader to use file notification mode to incrementally discover and ingest cloud data.
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader]] — Configure schema inference and evolution in Auto Loader: Learn how schema inference and evolution work in Auto Loader.
- [[dbx-schema-enforcement]] — Schema enforcement: Databricks tables enforce schema on write, rejecting inserts that don't match the table schema and attempting safe type casting for compatible types.
- [[dbx-update-table-schemas-with-schema-evolution]] — Update table schemas with schema evolution: Databricks supports explicit DDL and automatic schema evolution to add, rename, reorder, drop, or change columns in Delta Lake and Apache Iceberg tables.
- [[dbx-using-auto-loader-with-unity-catalog]] — Using Auto Loader with Unity Catalog: Use Auto Loader for incremental data ingestion from external locations or to tables managed by Unity Catalog.
- [[dbx-what-is-auto-loader]] — What is Auto Loader?: Learn how to ingest data to the lakehouse with Auto Loader.

**Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors**
- [[dbx-batch-vs-streaming-data-processing-in-databricks]] — Batch vs. streaming data processing in Databricks: Batch processing reprocesses all available source data, while streaming processes only new data. Compare the two and when to use each in Databricks.
- [[dbx-choose-an-etl-approach-on-databricks]] — Choose an ETL approach on Databricks: Compare ETL approaches on Databricks, including Lakeflow pipelines, dbt, Spark notebooks and jobs, and stored procedures.
- [[dbx-common-patterns-for-managed-ingestion-pipelines]] — Common patterns for managed ingestion pipelines: Learn about common patterns and techniques for managed ingestion pipelines.
- [[dbx-configure-structured-streaming-trigger-intervals]] — Configure Structured Streaming trigger intervals: Learn how to configure Structured Streaming trigger intervals, including processingTime, AvailableNow, and real-time mode, to balance cost and latency on Databricks.
- [[dbx-create-or-modify-a-table-using-file-upload]] — Create or modify a table using file upload: Learn about uploading data and creating tables using the Create or modify a table using file upload page.
- [[dbx-ingest-with-sql-and-spark-apis]] — Ingest with SQL and Spark APIs: Learn how to ingest data into Databricks Lakeflow Connect using SQL and Spark APIs for more customizable ingestion pipelines than managed connectors.
- [[dbx-lakeflow-connect-connector-concepts]] — Lakeflow Connect connector concepts: Learn the core concepts behind Databricks Lakeflow Connect connectors, including connector types, architecture, orchestration, and incremental ingestion.
- [[dbx-structured-streaming-concepts]] — Structured Streaming concepts: Learn how Structured Streaming supports real-time operational workloads and micro-batch analytical pipelines with familiar Spark APIs.
- [[dbx-what-is-lakeflow-connect]] — What is Lakeflow Connect?: Learn about Databricks Lakeflow Connect, which offers efficient connectors to ingest data from enterprise applications, databases, cloud storage, local files, and more.

**COPY INTO load incremental từ cloud object storage vào bảng UC**
- [[dbx-copy-into]] — COPY INTO: Load data from a file location into a Delta table with COPY INTO, a retryable, idempotent command in Databricks SQL and Databricks Runtime.
- [[dbx-common-data-loading-patterns-using-copy-into]] — Common data loading patterns using COPY INTO: Learn common patterns for using COPY INTO to load data to Delta Lake.
- [[dbx-get-started-using-copy-into-to-load-data]] — Get started using COPY INTO to load data: Use the COPY INTO SQL command to load data incrementally and idempotently from cloud storage into a Delta table in Databricks SQL.
- [[dbx-ingest-data-from-cloud-object-storage]] — Ingest data from cloud object storage: Learn about options for data ingestion from cloud object storage.
- [[dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations]] — Load data using COPY INTO with Unity Catalog volumes or external locations: Learn how to use COPY INTO to load data into Unity Catalog managed tables from volumes or external locations.
- [[dbx-manage-external-locations]] — Manage external locations: This article describes administration tasks for Unity Catalog external locations on Databricks.

**JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs**
- [[dbx-connect-to-external-databases-and-catalogs]] — Connect to external databases and catalogs: Learn about the options for connecting Databricks to external databases and catalogs, including Lakehouse Federation and Spark data sources.
- [[dbx-ingest-data-from-an-api-in-pipelines]] — Ingest data from an API in pipelines: Ingest data from an HTTP or REST API into Lakeflow pipelines using a materialized view, the Python Data Source API, or a scheduled job with Auto Loader.
- [[dbx-jdbc-connection]] — JDBC connection: Learn how to connect to external databases using JDBC with Unity Catalog connections, including driver installation, query options, and migration guidance.

**Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC**
- [[dbx-fully-refresh-target-tables]] — Fully refresh target tables: Learn how to fully refresh target tables in your managed ingestion pipelines.
- [[dbx-ingest-data-from-databases-and-saas-applications]] — Ingest data from databases and SaaS applications: Ingest data from databases and SaaS applications into Unity Catalog tables with Lakeflow Connect managed connectors, and learn how each connector type runs.
- [[dbx-ingest-database-changes-with-change-data-capture]] — Ingest database changes with change data capture: Ingest database changes into Unity Catalog with a Lakeflow Connect gateway on classic compute and a scheduled ingestion pipeline.
- [[dbx-managed-connector-faqs]] — Managed connector FAQs: Find answers to frequently asked questions about managed connectors in Databricks Lakeflow Connect.
- [[dbx-unity-catalog-connections]] — Unity Catalog connections: Learn about Unity Catalog connections, the securable objects that store endpoint and credential information for accessing external systems from Databricks.

**Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC**
- [[dbx-ingest-data-as-semi-structured-variant-type]] — Ingest data as semi-structured variant type: Learn about using the VARIANT type for ingesting semi-structured data.
- [[dbx-query-json-strings]] — Query JSON strings: Learn how to easily query semi-structured JSON string data with Databricks.
- [[dbx-query-variant-data]] — Query variant data: Learn how to query semi-structured data stored as VARIANT with Databricks.
- [[dbx-read-and-write-json-files]] — Read and write JSON files: Learn how to read and write JSON files in Databricks using single-line and multi-line modes, with options for schema inference and rescued data.
- [[dbx-transform-complex-data-types]] — Transform complex data types: Transform nested and complex data types in Databricks using dot notation, explode, arrays, maps, and JSON conversion in SQL and PySpark.

## Data Transformation and Modeling (22%)

**Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold**
- [[dbx-adaptive-query-execution]] — Adaptive query execution: Adaptive query execution (AQE) re-optimizes Spark queries at runtime in Databricks, coalescing partitions, switching join strategies, and handling skew.
- [[dbx-optimization-recommendations-on-databricks]] — Optimization recommendations on Databricks: Speed up Databricks workloads with automatic optimizations, such as disk caching and AQE, and ones you configure, such as range joins and isolation levels.
- [[dbx-set-spark-configuration-properties-on-databricks]] — Set Spark configuration properties on Databricks: Learn about supported options to configure Apache Spark and set Spark confs on Databricks.

**Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary**
- [[dbx-aggregate-data-on-databricks]] — Aggregate data on Databricks: Learn the basics of data aggregation on Databricks.
- [[dbx-approx-count-distinct]] — approx_count_distinct: approx\\_count\\_distinct function in PySpark: Returns a new Column, which estimates the approximate distinct count of elements in a specified column or a group of columns.
- [[dbx-dropduplicates]] — dropDuplicates: DataFrame.dropDuplicates method in PySpark: Return a new DataFrame with duplicate rows removed, optionally only considering certain columns.
- [[dbx-groupby]] — groupBy: DataFrame.groupBy method in PySpark: Groups the DataFrame by the specified columns so that aggregation can be performed on them. See GroupedData for all the available aggregate functions.
- [[dbx-summary]] — summary: DataFrame.summary method in PySpark: Computes specified statistics for numeric and string columns.

**Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table**
- [[dbx-create-materialized-view]] — CREATE MATERIALIZED VIEW: Create a materialized view with precomputed, refreshable query results with CREATE MATERIALIZED VIEW in Databricks SQL.
- [[dbx-create-streaming-table]] — CREATE STREAMING TABLE: Create a streaming table for incremental and streaming data processing with CREATE STREAMING TABLE in Databricks SQL.
- [[dbx-data-modeling]] — Data modeling: Data modeling on Databricks: how transactions, keys, joins, and normalization affect query performance, compute, and storage costs for Delta tables.
- [[dbx-materialized-views]] — Materialized views: A materialized view in Lakeflow pipelines caches query results and refreshes them incrementally, for transformations and aggregations reused by many datasets.
- [[dbx-serverless-vs-classic-compute-for-pipelines]] — Serverless vs. classic compute for pipelines: Compare serverless and classic compute for Lakeflow pipelines: incremental refresh, autoscaling, setup, permissions, and when to choose each.
- [[dbx-streaming-tables]] — Streaming tables: A streaming table is a Delta table with built-in streaming and incremental processing, for append-only ingestion and low-latency streaming in pipelines.
- [[dbx-tables-and-views-in-databricks]] — Tables and views in Databricks: Compare tables, views, materialized views, and streaming tables in Databricks: how each stores and serves data, and when to use each one.
- [[dbx-what-are-pipelines]] — What are pipelines?: A pipeline is the unit of development and execution in Lakeflow pipelines: code and settings that declare streaming tables, materialized views, and views.
- [[dbx-what-is-a-view]] — What is a view?: Learn about Unity Catalog views, temp views, materialized views, and dynamic views in Databricks.

**Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)**
- [[dbx-clean-and-validate-data-with-batch-or-stream-processing]] — Clean and validate data with batch or stream processing: Clean and validate data on Databricks using schema enforcement, table constraints, Lakeflow pipelines expectations, data monitoring, and custom business logic.
- [[dbx-pyspark-basics]] — PySpark basics: Discover everything you need to know to quickly start using PySpark.
- [[dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform]] — Tutorial: Build an ETL pipeline with Apache Spark on the Databricks platform: Learn how to create and deploy an ETL (extract, transform, and load) pipeline with Apache Spark on the Databricks platform.
- [[dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes]] — Tutorial: Load and transform data using Apache Spark DataFrames: Learn how to load and transform data using the Apache Spark Python (PySpark) DataFrame API, the Apache Spark Scala DataFrame API, and the SparkR SparkDataFrame API in Databricks.
- [[dbx-cast]] — cast: Column.cast method in PySpark: Convert the column to a different data type.
- [[dbx-dropna]] — dropna: DataFrame.dropna method in PySpark: Returns a new DataFrame omitting rows with null or NaN values.
- [[dbx-fillna]] — fillna: DataFrame.fillna method in PySpark: Returns a new DataFrame in which null values are filled with a new value.

**Data quality và rule validate cho Silver/Gold**
- [[dbx-constraints-on-databricks]] — Constraints on Databricks: Delta Lake tables on Databricks support enforced constraints (`NOT NULL`, `CHECK`) that reject invalid data, and informational primary key, foreign key, and unique constraints for query optimization.
- [[dbx-expectation-recommendations-and-advanced-patterns]] — Expectation recommendations and advanced patterns: Advanced expectation patterns in Lakeflow pipelines: reusable rules, row count and primary key checks, schema evolution, and quarantining invalid records.
- [[dbx-manage-data-quality-with-pipeline-expectations]] — Manage data quality with pipeline expectations: Expectations in Lakeflow pipelines apply SQL constraints that validate data as it flows through a pipeline, and can warn, drop, or fail on invalid records.

**Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all**
- [[dbx-optimize-join-performance-in-databricks]] — Optimize join performance in Databricks: Optimize join performance in Databricks: avoid cross joins, order joins smallest-first, save intermediate results, and keep fresh table statistics.
- [[dbx-set-operators]] — Set operators: Combine query results with the UNION, INTERSECT, EXCEPT, and MINUS set operators in Databricks SQL and Databricks Runtime.
- [[dbx-work-with-joins-on-databricks]] — Work with joins on Databricks: Learn common patterns for joining datasets on Databricks with batch or stream processing.
- [[dbx-broadcast]] — broadcast: broadcast function in PySpark: Marks a DataFrame as small enough for use in broadcast joins.
- [[dbx-crossjoin]] — crossJoin: DataFrame.crossJoin method in PySpark: Returns the cartesian product with another DataFrame.
- [[dbx-join]] — join: DataFrame.join method in PySpark: Joins with another DataFrame, using the given join expression.
- [[dbx-union]] — union: DataFrame.union method in PySpark: Return a new DataFrame containing the union of rows in this and another DataFrame.
- [[dbx-unionbyname]] — unionByName: DataFrame.unionByName method in PySpark: Returns a new DataFrame containing union of rows in this and another DataFrame.

**Thao tác cột/dòng: thêm, xoá, tách, đổi tên, filter, explode**
- [[dbx-drop-dataframe]] — drop (DataFrame): DataFrame.drop method in PySpark: Returns a new DataFrame without specified columns. This is a no-op if the schema doesn't contain the given column name(s).
- [[dbx-explode]] — explode: explode function in PySpark: Returns a new row for each element in the given array or map.
- [[dbx-filter-dataframe]] — filter (DataFrame): DataFrame.filter method in PySpark: Filters rows using the given condition.
- [[dbx-split]] — split: split function in PySpark: Splits str around matches of the given pattern.
- [[dbx-withcolumn]] — withColumn: DataFrame.withColumn method in PySpark: Returns a new DataFrame by adding a column or replacing the existing column that has the same name.
- [[dbx-withcolumnrenamed]] — withColumnRenamed: DataFrame.withColumnRenamed method in PySpark: Returns a new DataFrame by renaming an existing column. This is a no-op if the schema doesn't contain the given column name.

## Working with Lakeflow Jobs (16%)

**Control flow: retry, task điều kiện (branching, looping)**
- [[dbx-add-branching-logic-to-a-job-with-the-ifelse-task]] — Add branching logic to a job with the If/else task: Add branching logic to a Lakeflow Job with the If/else task, using boolean conditions on job or task state, parameters, and task values.
- [[dbx-configure-task-dependencies]] — Configure task dependencies: Configure task dependencies in a Lakeflow Job and run a task conditionally based on the success, failure, or completion of its dependencies.
- [[dbx-control-the-flow-of-tasks-within-lakeflow-jobs]] — Control the flow of tasks within Lakeflow Jobs: Control the flow of tasks within a Lakeflow Job with retries, conditional run-if and if/else tasks, For each loops, and disabled tasks.
- [[dbx-troubleshoot-and-repair-job-failures]] — Troubleshoot and repair job failures: Troubleshoot failed tasks in Lakeflow Jobs, fix common causes such as misconfiguration or insufficient compute, and repair runs by re-running failed tasks.
- [[dbx-use-a-for-each-task-to-run-another-task-in-a-loop]] — Use a For each task to run another task in a loop: Run a Lakeflow Job task in a loop with the For each task, passing different parameters to each iteration and running iterations concurrently.
- [[dbx-use-task-values-to-pass-information-between-tasks]] — Use task values to pass information between tasks: Use task values in Lakeflow Jobs to pass arbitrary values between tasks with the Databricks Utilities taskValues subutility.

**Lập lịch với trigger: scheduled, file arrival, table update**
- [[dbx-automate-jobs-with-schedules-and-triggers]] — Automate jobs with schedules and triggers: Configure Lakeflow Jobs triggers to run on a schedule, when upstream jobs complete, when files arrive, or when tables and models update.
- [[dbx-run-jobs-continuously]] — Run jobs continuously: Run a Lakeflow Job continuously to keep an always-active run, recommended for always-on Structured Streaming streaming workloads.
- [[dbx-run-jobs-on-a-schedule]] — Run jobs on a schedule: Run a Lakeflow Job on a time-based schedule using the Scheduled trigger, with a simple interval or an advanced cron schedule.
- [[dbx-trigger-jobs-when-new-files-arrive]] — Trigger jobs when new files arrive: Trigger a Lakeflow Job run when new files arrive in a Unity Catalog external location or volume, useful when data arrives on an irregular schedule.
- [[dbx-trigger-jobs-when-source-tables-are-updated]] — Trigger jobs when source tables are updated: Trigger a Lakeflow Job run when source tables are updated, so jobs run when new data is ready without a continuously running cluster.

**Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG**
- [[dbx-configure-and-edit-lakeflow-jobs]] — Configure and edit Lakeflow Jobs: Create, configure, and edit Lakeflow Jobs in the workspace UI: set schedules and triggers, control flow, parameters, tags, compute, and concurrency.
- [[dbx-configure-and-edit-tasks-in-lakeflow-jobs]] — Configure and edit tasks in Lakeflow Jobs: Create, configure, and edit tasks in a Lakeflow Job in the workspace UI, including task types, retries, and run-duration thresholds.
- [[dbx-create-your-first-workflow-with-lakeflow-jobs]] — Create your first workflow with Lakeflow Jobs: Create your first Lakeflow Job: build two notebook tasks that read and process a sample dataset, then run the job and view the results.
- [[dbx-dashboard-task-for-jobs]] — Dashboard task for jobs: Configure a dashboard task in a Lakeflow Job to refresh a published Databricks dashboard as part of a workflow.
- [[dbx-lakeflow-jobs]] — Lakeflow Jobs: Lakeflow Jobs orchestrates data processing, machine learning, and analytics workflows on Databricks, with scheduling, triggers, and control flow.
- [[dbx-notebook-task-for-jobs]] — Notebook task for jobs: Configure a notebook task in a Lakeflow Job to run a Databricks notebook from the workspace or a Git provider.
- [[dbx-parameterize-jobs]] — Parameterize jobs: Parameterize Lakeflow Jobs using job parameters, task parameters, dynamic value references, and task values to pass values into and between tasks.
- [[dbx-pipeline-task-for-jobs]] — Pipeline task for jobs: Configure a pipeline task in a Lakeflow Job to run a pipeline as part of a workflow, on a schedule, or continuously with a job.
- [[dbx-sql-task-for-jobs]] — SQL task for jobs: Configure a SQL task in a Lakeflow Job to run a Databricks SQL query, alert, or SQL file on a serverless or pro SQL warehouse.

## Implementing CI/CD (10%)

**Databricks CLI: validate, deploy, quản lý bundle trong CI/CD**
- [[dbx-cicd-on-databricks]] — CI/CD on Databricks: Learn how to use continuous integration and continuous delivery (CI/CD) systems with Databricks.
- [[dbx-databricks-cli]] — Databricks CLI: Learn about the Databricks CLI, a command-line interface utility that enables you to work with Databricks.
- [[dbx-github-actions]] — GitHub Actions: Learn how to use GitHub Actions developed for Databricks in your CI/CD workflows.
- [[dbx-bundle-command-group]] — bundle command group: Use the Databricks CLI bundle commands to define, configure, deploy, and run bundles.

**Git folders: branch, commit, push, pull request trong workspace UI**
- [[dbx-cicd-with-databricks-git-folders]] — CI/CD with Databricks Git folders: Learn how to use Databricks Git folders in CI/CD workflows.
- [[dbx-create-and-manage-git-folders]] — Create and manage Git folders: Learn how to create and manage Databricks Git folders, including cloning repositories, branching, committing, pushing, and more.
- [[dbx-databricks-git-folders-concepts]] — Databricks Git folders concepts: Learn about Git folders concepts, capabilities, and supported Git providers for version control in Databricks.
- [[dbx-databricks-git-folders]] — Databricks Git folders: Learn how to integrate Git repositories within your Databricks workspace for version control, collaboration, and CI/CD workflows.

**Variables và overrides của Declarative Automation Bundles theo môi trường**
- [[dbx-declarative-automation-bundles-configuration]] — Declarative Automation Bundles configuration: Learn about Declarative Automation Bundles configuration file syntax. Bundles enable programmatic management of Databricks workflows.
- [[dbx-declarative-automation-bundles-deployment-modes]] — Declarative Automation Bundles deployment modes: Learn about the syntax and behaviors for declaring and using deployment modes for Declarative Automation Bundles. Bundles enable programmatic management of Databricks workflows.
- [[dbx-override-with-target-settings]] — Override with target settings: Learn how to override or join top-level settings with target settings in Declarative Automation Bundles.
- [[dbx-substitutions-and-variables-in-declarative-automation-bundles]] — Substitutions and variables in Declarative Automation Bundles: Learn about substitutions and how to define custom variables in Declarative Automation Bundles

**Deploy bundle: jobs, pipelines, asset qua các môi trường**
- [[dbx-declarative-automation-bundles-resources]] — Declarative Automation Bundles resources: Learn about resources supported by Declarative Automation Bundles and how to configure them.
- [[dbx-deploy-bundles-and-run-workflows-from-the-workspace]] — Deploy bundles and run workflows from the workspace: Learn how to deploy and run Declarative Automation Bundles from the workspace.
- [[dbx-develop-a-job-with-declarative-automation-bundles]] — Develop a job with Declarative Automation Bundles: Complete a hands-on tutorial that demonstrates how to use Declarative Automation Bundles to work with jobs in Databricks.
- [[dbx-develop-pipelines-with-declarative-automation-bundles]] — Develop pipelines with Declarative Automation Bundles: Complete a hands-on tutorial that demonstrates how to use Declarative Automation Bundles to work with Lakeflow pipelines.
- [[dbx-what-are-declarative-automation-bundles]] — What are Declarative Automation Bundles?: Learn about Declarative Automation Bundles, which enable programmatic management of resources such as Lakeflow Jobs, Lakeflow pipelines, and MLOps stacks.

## Troubleshooting, Monitoring, and Optimization (10%)

**Lỗi khởi động cluster, xung đột thư viện, out-of-memory**
- [[dbx-classic-compute-termination-error-codes]] — Classic compute termination error codes: Troubleshoot common cluster termination error codes in Databricks, including cloud-specific errors for AWS, Azure, and GCP.
- [[dbx-install-libraries]] — Install libraries: Learn how to make third-party or custom code available in Databricks using libraries. Learn about the different modes for installing libraries on Databricks.
- [[dbx-notebook-scoped-python-libraries]] — Notebook-scoped Python libraries: Learn how to manage Python packages and notebook-scoped libraries in Databricks.
- [[dbx-troubleshoot-compute-issues]] — Troubleshoot compute issues: Learn how to troubleshoot potential compute start-up issues, such as an unresponsive compute resource or a metastore issue.

**Bottleneck Spark UI: skew, shuffle, spill**
- [[dbx-debugging-with-the-spark-ui]] — Debugging with the Spark UI: Learn how to troubleshoot and debug Spark applications using the UI and compute logs in Databricks.
- [[dbx-diagnose-cost-and-performance-issues-using-the-spark-ui]] — Diagnose cost and performance issues using the Spark UI: Use the Spark UI to diagnose slow or expensive Spark workloads on Databricks, starting from the jobs timeline and narrowing down to the root cause.
- [[dbx-long-spark-stage-with-one-task]] — Long Spark stage with one task: A long Spark stage with only one task leaves the cluster idle. Fix common causes such as a window without PARTITION BY, gzip files, or coalesce(1).
- [[dbx-skew-and-spill]] — Skew and spill: Find skew and spill in a long Spark stage on the Spark UI stage page, then fix them with AQE skew handling, shuffle partition tuning, or more memory.
- [[dbx-spark-memory-issues]] — Spark memory issues: Verify Spark executor out-of-memory errors in the Spark UI, then fix common causes such as too few shuffle partitions, large broadcasts, skew, and UDFs.

**Run history Lakeflow Jobs, so với baseline**
- [[dbx-diagnose-lakeflow-jobs-performance]] — Diagnose Lakeflow Jobs performance: Diagnose and reduce Lakeflow Jobs run time using the run breakdown, streaming task metrics, and serverless query performance metrics.
- [[dbx-monitor-lakeflow-jobs]] — Monitor Lakeflow Jobs: Monitor Lakeflow Jobs in the Databricks UI: view jobs and runs, inspect run details and run status, view task run history, and export run results.

**Sức khoẻ pipeline trên Jobs UI: trạng thái, DAG, thời gian chạy, tỷ lệ lỗi**
- [[dbx-monitor-job-health]] — Monitor job health: Learn how to use the Lakeflow Jobs health score to identify, understand, and debug problematic jobs in Databricks.
- [[dbx-monitor-pipelines-in-the-ui]] — Monitor pipelines in the UI: Monitor Lakeflow pipelines in the UI: update progress, email notifications, the pipeline graph, dataset details, update history, and streaming metrics.

**Liquid Clustering và predictive optimization**
- [[dbx-optimize-data-file-layout]] — Optimize data file layout: `OPTIMIZE` compacts small files and improves data layout for Delta Lake and Apache Iceberg tables. For Unity Catalog managed tables, predictive optimization runs `OPTIMIZE` automatically.
- [[dbx-predictive-optimization-for-unity-catalog-managed-tables]] — Predictive optimization for Unity Catalog managed tables: Predictive optimization automatically runs `OPTIMIZE`, `VACUUM`, and `ANALYZE` on Unity Catalog managed Delta Lake and Apache Iceberg tables on Databricks and refreshes their full-text search indexes, eliminating manual maintenance and reducing storage costs.
- [[dbx-use-liquid-clustering-for-tables]] — Use liquid clustering for tables: Liquid clustering replaces partitioning and Z-order for Delta Lake and managed Apache Iceberg tables, simplifying data layout and optimizing query performance. You can redefine clustering keys without rewriting existing data.

## Governance and Security (15%)

**ABAC policy của Unity Catalog**
- [[dbx-attribute-based-access-control-in-unity-catalog]] — Attribute-based access control in Unity Catalog: Learn about attribute-based access control (ABAC) in Unity Catalog for row filtering and column masking, including policies, governed tags, tutorials, and best practices.
- [[dbx-core-concepts-for-attribute-based-access-control-abac]] — Core concepts for attribute-based access control (ABAC): Learn ABAC core concepts: governed tags, policies, UDFs, policy scope, tag inheritance, separation of duties, and benefits in Unity Catalog.
- [[dbx-create-and-manage-row-filter-and-column-mask-policies]] — Create and manage row filter and column mask policies: Create, edit, view, and delete ABAC row filter and column mask policies in Unity Catalog using Catalog Explorer, SQL, and REST APIs.
- [[dbx-tutorial-configure-abac-with-sql]] — Tutorial: Configure ABAC with SQL: Create ABAC row filter, column mask, and conditional email masking policies in Unity Catalog using SQL DDL.
- [[dbx-when-to-use-abac-vs-table-level-row-filters-and-column-masks]] — When to use ABAC vs table-level row filters and column masks: Compare ABAC policies and table-level row filters and column masks in Unity Catalog: scope, governance model, exemptions, and when to use each approach.

**Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi**
- [[dbx-convert-external-or-foreign-delta-lake-tables-to-unity-catalog-managed-tables]] — Convert external or foreign Delta Lake tables to Unity Catalog managed tables: Convert external or foreign Delta Lake tables to Unity Catalog managed tables with minimal downtime in Databricks using `ALTER TABLE SET MANAGED`.
- [[dbx-drop-or-replace-a-table]] — Drop or replace a table: Use `DROP TABLE` to permanently remove a table or `CREATE OR REPLACE TABLE` to atomically overwrite one. Drop behavior differs between Unity Catalog managed, external, and Hive-managed tables.
- [[dbx-managed-versus-external-assets-in-unity-catalog]] — Managed versus external assets in Unity Catalog: Learn about managed and external tables and volumes in Unity Catalog, including the key differences and when to use each.
- [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg]] — Unity Catalog managed tables for Delta Lake and Apache Iceberg: Unity Catalog managed tables are the default table type in Databricks, with automatic storage optimization, maintenance, and governed access for Delta Lake and Apache Iceberg clients.
- [[dbx-work-with-external-tables]] — Work with external tables: Unity Catalog external tables store data in cloud object storage you manage, with Unity Catalog governing access but not the data lifecycle. Use for existing data or formats incompatible with managed tables.

**Column masking và row-level security**
- [[dbx-create-a-dynamic-view]] — Create a dynamic view: Learn what a dynamic view is on Databricks.
- [[dbx-manually-apply-row-filters-and-column-masks]] — Manually apply row filters and column masks: Apply row filters and column masks using mapping tables.
- [[dbx-row-filters-and-column-masks]] — Row filters and column masks: Learn how to govern your data at the row and column level using row filters and column masks.
- [[dbx-is-account-group-member-function]] — is_account_group_member function: Learn the syntax of the is\\_account\\_group\\_member function of the SQL language in Databricks SQL and Databricks Runtime.

**Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền**
- [[dbx-deny]] — DENY: Deny a privilege on a securable object to a principal with DENY in Databricks SQL and Databricks Runtime.
- [[dbx-grant]] — GRANT: Grant a privilege on a securable object to a principal with GRANT in Databricks SQL and Databricks Runtime.
- [[dbx-manage-privileges-in-unity-catalog]] — Manage privileges in Unity Catalog: Grant, revoke, and inspect privileges on Unity Catalog securable objects, and manage object ownership.
- [[dbx-revoke]] — REVOKE: Revoke an explicitly granted or denied privilege on a securable object with REVOKE in Databricks SQL and Databricks Runtime.
- [[dbx-unity-catalog-permissions-model-concepts]] — Unity Catalog permissions model concepts: Learn how the Unity Catalog permissions model works, including the object hierarchy, privileges, ownership, usage privileges, and inheritance.
- [[dbx-unity-catalog-privileges-reference]] — Unity Catalog privileges reference: Learn about each privilege in Unity Catalog.

## Khác

- [[dbx-configure-postgresql-for-ingestion-into-databricks]] — Configure PostgreSQL for ingestion into Databricks
- [[dbx-create-a-query-based-ingestion-pipeline]] — Create a query-based ingestion pipeline
- [[dbx-create-catalogs]] — Create catalogs
- [[dbx-databricks-free-edition-limitations]] — Databricks Free Edition limitations
- [[dbx-ingest-data-from-postgresql]] — Ingest data from PostgreSQL
- [[dbx-managed-database-connectors]] — Managed database connectors
- [[dbx-postgresql-connector-faqs]] — PostgreSQL connector FAQs
- [[dbx-postgresql-connector-limitations]] — PostgreSQL connector limitations
- [[dbx-postgresql-ingestion-connector]] — PostgreSQL ingestion connector
- [[dbx-query-based-connectors]] — Query-based connectors
- [[dbx-select-rows-to-ingest]] — Select rows to ingest

## Liên quan
- [[de-learning-resources/_index|de-learning-resources]] — exam guide và danh sách link chọn lọc mà bộ tài liệu này bám theo
- [[dbx-read-files-table-valued-function]] — Trang tài liệu chính thức Databricks (AWS): Learn the syntax of the read\\_files function of the SQL language in Databricks SQL and Databricks Runtime.
- [[dbx-rename-and-drop-columns-with-delta-lake-column-mapping]] — Trang tài liệu chính thức Databricks (AWS): Delta Lake column mapping on Databricks enables metadata-only column renames and drops without rewriting data files, and supports special characters in colu
- [[dbx-spark-api-options-reference]] — Trang tài liệu chính thức Databricks (AWS): Reference documentation for Spark DataFrameReader, DataFrameWriter, DataStreamReader, and DataStreamWriter options on Databricks.
- [[mv-vs-job-maintained-delta-table]] — Thread Databricks Community (không phải docs chính thức): chọn view thường, materialized view, Delta table dựng lại bằng job hay Delta table incremental MERGE cho query 3 phút; đề xuất bắt đầu bằng MV rồi đo refresh history (Incremental hay Complete).
