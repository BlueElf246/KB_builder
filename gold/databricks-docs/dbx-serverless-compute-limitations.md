---
topic: databricks-docs
sources: [dbxdoc-serverless-compute-limitations#s0-s12]
updated: 2026-11-30
---

# Serverless compute limitations

Trang tài liệu chính thức Databricks (AWS): Check supported languages, user-defined function memory limits, networking, and caching requirements for Databricks serverless notebooks and jobs. Bài giữ nguyên nội dung gốc (tiếng Anh) của 13 mục, gồm 0 khối code. Thuộc phần *Databricks Intelligence Platform* (6%), mục tiêu "Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload" của đề Data Engineer Associate.

## Giới thiệu   ^[dbxdoc-serverless-compute-limitations#s0]

Before moving notebooks or jobs to serverless compute, check the supported languages and APIs, data access requirements, user-defined function limits, networking rules, and caching requirements.

## Language and API support   ^[dbxdoc-serverless-compute-limitations#s1]

- R is not supported.
- Only Spark Connect APIs are supported. Spark RDD APIs are not supported.
- Spark Connect, which is used by serverless compute, defers analysis and name resolution to execution time, which may change the behavior of your code. See [Compare Spark Connect to Spark Classic](https://docs.databricks.com/aws/en/spark/connect-vs-classic).
- ANSI mode is enabled by default. Invalid casts, arithmetic overflow, and malformed input raise runtime errors instead of silently returning `NULL` or an incorrect result. For information on how to handle operations that change behavior and the limits on opting out, see the [SQL behavior differences section](https://docs.databricks.com/aws/en/compute/serverless/migration#sql-behavior) of the migration guide.
- The default session time zone is `Etc/UTC` (Coordinated Universal Time). To use a different time zone, set `spark.sql.session.timeZone`. See [Configure Spark properties for serverless notebooks and jobs](https://docs.databricks.com/aws/en/spark/conf#serverless).
- When creating a DataFrame from local data using `spark.createDataFrame`, row sizes cannot exceed 128MB.

## Data access and storage   ^[dbxdoc-serverless-compute-limitations#s2]

- You must use Unity Catalog to connect to external data sources. Use [external locations](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/#external-locations) to access cloud storage.
- Access to DBFS is limited. Use Unity Catalog [volumes](https://docs.databricks.com/aws/en/volumes/) or [workspace files](https://docs.databricks.com/aws/en/files/) instead.
- The working directory for notebooks and job tasks is not guaranteed, so relative file paths and relative Python imports can fail. Use absolute paths to reference files, and import shared Python code as workspace files instead of relative modules. See [Work with Python and R modules](https://docs.databricks.com/aws/en/files/workspace-modules).
- Maven coordinates are not supported.
- Global temporary views are not supported. Use [session temporary views](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-view) for results used within one session. To share computed results across sessions, write them to a [Unity Catalog table](https://docs.databricks.com/aws/en/tables/managed).
- [DBFS mounts with AWS instance profiles](https://docs.databricks.com/aws/en/dbfs/mounts) are not supported.

## User-defined functions (UDFs)   ^[dbxdoc-serverless-compute-limitations#s3]

- Unity Catalog Python UDFs on serverless notebooks and jobs support outbound network access, subject to workspace network policies and [UDF networking restrictions](https://docs.databricks.com/aws/en/udf/unity-catalog). The [CREATE FUNCTION (External)](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-function) command is not supported. Databricks recommends using [CREATE FUNCTION (SQL and Python)](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-sql-function) to create supported UDFs.
- PySpark UDFs on serverless compute run in isolated sandboxes with a default memory limit of 1 GiB (1024 MiB) per sandbox. Databricks manages this limit. Users cannot configure it.
- Scala UDFs cannot be used inside [higher-order functions](https://docs.databricks.com/aws/en/semi-structured/higher-order-functions).

## UI and logging   ^[dbxdoc-serverless-compute-limitations#s4]

- The Spark UI is not available. Instead, use the query profile to view information about your Spark queries. See [Query profile](https://docs.databricks.com/aws/en/sql/user/queries/query-profile).
- Spark logs are not available. Users only have access to client-side application logs.

## Networking and workspace access   ^[dbxdoc-serverless-compute-limitations#s5]

- Cross-workspace access depends on the source workspace's egress rules and the destination workspace's ingress rules. The cross-workspace access Beta supports configuring allowed workspace pairs. Workspaces using compatibility mode retain their pre-existing network restrictions. See [Cross-workspace access](https://docs.databricks.com/aws/en/security/network/front-end/cross-workspace-access) for requirements and service-specific limitations.
- [Databricks Container Services](https://docs.databricks.com/aws/en/compute/custom-containers) is not supported.
- Serverless compute can't connect to resources that are reachable only over IPv6. Resources must be reachable over IPv4.

## Streaming limitations   ^[dbxdoc-serverless-compute-limitations#s6]

Serverless compute for notebooks and jobs supports the following [Structured Streaming triggers](https://docs.databricks.com/aws/en/structured-streaming/triggers):

- `Trigger.AvailableNow()`. Databricks recommends this trigger mode for serverless compute.
- `Trigger.Once()`. This deprecated mode is supported but not recommended.

The following triggers are not supported in serverless notebooks or jobs:

- `Trigger.Continuous(interval)`.
- `Trigger.ProcessingTime(interval)`.
	- By default, if you don't specify a trigger mode, Apache Spark sets the trigger to `Trigger.ProcessingTime("0 seconds")`. You must set a supported trigger on serverless compute.

If you attempt to use an unsupported trigger, the query raises an error [`INFINITE_STREAMING_TRIGGER_NOT_SUPPORTED`](https://docs.databricks.com/aws/en/error-messages/error-classes#infinite_streaming_trigger_not_supported).

These trigger restrictions do not apply to Lakeflow pipelines processing modes. For continuous streaming workloads, use a [serverless pipeline](https://docs.databricks.com/aws/en/ldp/serverless) in [continuous mode](https://docs.databricks.com/aws/en/ldp/concepts/pipeline-mode), or use `Trigger.AvailableNow()` in a [continuous job](https://docs.databricks.com/aws/en/jobs/continuous). [Real-time mode in Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/real-time) supports sub-second operational workloads, with specific runtime, source, sink, and operator requirements.

For a decision guide that maps streaming use cases to the right serverless product, see [Streaming on serverless compute](https://docs.databricks.com/aws/en/compute/serverless/streaming).

All limitations for streaming on standard access mode also apply. See [Streaming limitations](https://docs.databricks.com/aws/en/compute/standard-limitations#streaming).

## Notebooks limitations   ^[dbxdoc-serverless-compute-limitations#s7]

- Scala and R are not supported in notebooks.
- JAR libraries are not supported in notebooks. For workarounds, see [Best practices for serverless compute](https://docs.databricks.com/aws/en/compute/serverless/best-practices). JAR tasks in jobs are supported. See [JAR task for jobs](https://docs.databricks.com/aws/en/jobs/tasks/jar).
- Libraries installed with `%pip` in a notebook session must be reinstalled in a new session. Dependencies configured in the **Environment** pane use the serverless environment cache. See [Add dependencies to the notebook](https://docs.databricks.com/aws/en/compute/serverless/dependencies#add-dependencies).
- Sharing TEMP tables and views when sharing a notebook among users is not supported.
- [Autocomplete and Variable Explorer](https://docs.databricks.com/aws/en/notebooks/notebooks-code) for dataframes in notebooks are not supported.
- By default, new notebooks are saved in `.ipynb` format. If your notebook is saved in source format, serverless metadata might not be captured correctly, and some features might not function as expected.
- Notebook tags are not supported. Use [serverless usage policies](https://docs.databricks.com/aws/en/admin/usage/budget-policies) to tag serverless usage.

## Job limitations   ^[dbxdoc-serverless-compute-limitations#s8]

- Task logs displayed on the job run page are not isolated per task run and contain output from multiple tasks. To deliver application logs to a volume in directories organized by task run, see [Deliver serverless logs to Unity Catalog volumes](https://docs.databricks.com/aws/en/compute/serverless/log-delivery).
- Task libraries are not supported for notebook tasks. Use notebook-scoped libraries instead. See [Notebook-scoped Python libraries](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries).
- By default, serverless jobs have no query execution timeout. You can set an execution timeout for job queries using the `spark.databricks.execution.timeout` property. For more details, see [Configure Spark properties for serverless notebooks and jobs](https://docs.databricks.com/aws/en/spark/conf#serverless).
- Serverless compute has a maximum runtime of 7 days. Runs that exceed 7 days are terminated by the platform and are not retried. To run workloads longer than 7 days, break them into smaller runs or use classic compute.

## Compute-specific limitations   ^[dbxdoc-serverless-compute-limitations#s9]

The following compute-specific features are not supported:

- Compute policies
- Compute-scoped init scripts. To install packages or configure the Python environment, use a base environment or notebook dependencies instead. See [Configure the serverless environment](https://docs.databricks.com/aws/en/compute/serverless/dependencies).
- Compute-scoped libraries, including custom data sources and Spark extensions. Use [notebook-scoped libraries](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries) instead.
- Instance pools
- Compute event logs
- Most Apache Spark compute configurations. For a list of supported configurations, see [Configure Spark properties for serverless notebooks and jobs](https://docs.databricks.com/aws/en/spark/conf#serverless).
- Compute-scoped environment variables. To pass environment variables to the application code in serverless Lakeflow Jobs tasks, use the job-level environment variables feature (Beta). See [Configure environment variables for serverless jobs](https://docs.databricks.com/aws/en/jobs/environment-variables). You can also use [widgets](https://docs.databricks.com/aws/en/notebooks/widgets) to create [job and task parameters](https://docs.databricks.com/aws/en/jobs/parameters).

## Caching limitations   ^[dbxdoc-serverless-compute-limitations#s10]

- Metadata is cached in serverless compute sessions. Because of this, the session context might not fully reset when switching catalogs. To clear the session context, reset the serverless compute resource or start a new session.
- `df.cache()`, `df.persist()`, and `df.unpersist()` are supported on serverless environment version 5 and above when the **DataFrame caching on serverless compute** Public Preview is enabled. The preview is unavailable in workspaces with the compliance security profile enabled. See [Requirements](https://docs.databricks.com/aws/en/compute/serverless/dataframe-cache#requirements) for enablement and client requirements.
- The following cache APIs and SQL commands are not supported on serverless compute. Using any of these APIs or SQL commands results in an exception.
	- [df.checkpoint()](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.checkpoint.html)
	- [spark.catalog.cacheTable()](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.Catalog.cacheTable.html)
	- [spark.catalog.uncacheTable()](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.Catalog.uncacheTable.html)
	- [spark.catalog.clearCache()](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.Catalog.clearCache.html)
	- [CACHE TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-cache-cache-table)
	- [UNCACHE TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-cache-uncache-table)
	- [REFRESH TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-cache-refresh-table)
	- [CLEAR CACHE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-cache-clear-cache)
- The Spark ML model cache is limited to 1 GB (1073741824 bytes) per session, and a single model is limited to 100 MB. Both limits are lower on serverless compute than on classic compute, and neither can be changed. Exceeding the session limit raises [ML\_CACHE\_SIZE\_OVERFLOW\_EXCEPTION](https://docs.databricks.com/aws/en/error-messages/connect-ml-error-class#ml_cache_size_overflow_exception). Exceeding the per-model limit raises [MODEL\_SIZE\_OVERFLOW\_EXCEPTION](https://docs.databricks.com/aws/en/error-messages/connect-ml-error-class#model_size_overflow_exception). To free space in the cache, delete the Python references to models you no longer use. Models left unused for 15 minutes move to local disk and still count toward the session limit.

## Hive limitations   ^[dbxdoc-serverless-compute-limitations#s11]

- [Hive SerDe tables](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-table-hiveformat) are not supported, except for reading tables in a foreign catalog created with Hive metastore federation that use a Parquet, ORC, Avro, JSON, text, or RCFile SerDe. See [Requirements and feature support](https://docs.databricks.com/aws/en/query-federation/hms-federation-concepts#support). Additionally, the corresponding [LOAD DATA](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-dml-load) command which loads data into a Hive SerDe table is not supported. Using the command will result in an exception.
- [Hive variables](https://cwiki.apache.org/confluence/display/Hive/LanguageManual+VariableSubstitution) (for example `${env:var}`, `${configName}`, `${system:var}`, and `spark.sql.variable`) or config variable references using the `${var}` syntax are not supported. Using Hive variables will result in an exception.
	Instead, use [DECLARE VARIABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-declare-variable), [SET VARIABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-aux-set-variable), and [SQL session variable references](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-variables) and parameter markers ('?', or ':var') to declare, modify, and reference session state. You can also use the [IDENTIFIER clause](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-names-identifier-clause) to parameterize object names in many cases.

## Supported data sources   ^[dbxdoc-serverless-compute-limitations#s12]

For data manipulation language (DML) operations, serverless compute permits the following data-source providers. Each provider must also support the requested operation. Inclusion in this list does not imply support for every write, update, or delete operation. For example, the [binary-file source](https://docs.databricks.com/aws/en/query/formats/binary) is read-only.

- `CSV`
- `JSON`
- `AVRO`
- `DELTA`
- `KAFKA`
- `PARQUET`
- `ORC`
- `TEXT`
- `UNITY_CATALOG`
- `BINARYFILE`
- `XML`
- `SIMPLESCAN`
- `ICEBERG`

Serverless compute supports the following data sources for read operations:

- `CSV`
- `JSON`
- `AVRO`
- `DELTA`
- `KAFKA`
- `PARQUET`
- `ORC`
- `TEXT`
- `UNITY_CATALOG`
- `BINARYFILE`
- `XML`
- `SIMPLESCAN`
- `ICEBERG`
- `MYSQL`
- `POSTGRESQL`
- `SQLSERVER`
- `REDSHIFT`
- `SNOWFLAKE`
- `SQLDW` (Azure Synapse)
- `DATABRICKS`
- `BIGQUERY`
- `ORACLE`
- `SALESFORCE`
- `SALESFORCE_DATA_CLOUD`
- `TERADATA`
- `WORKDAY_RAAS`
- `MONGODB`

## Liên kết
- Trang không có mục con nên không có quan hệ cha–con giữa các mục.

## Liên quan
- [[dbx-set-spark-configuration-properties-on-databricks]] — trang gốc có link tới trang *Set Spark configuration properties on Databricks*
- [[dbx-unity-catalog-managed-tables-for-delta-lake-and-apache-iceberg]] — trang gốc có link tới trang *Unity Catalog managed tables for Delta Lake and Apache Iceberg*
- [[dbx-configure-structured-streaming-trigger-intervals]] — trang gốc có link tới trang *Configure Structured Streaming trigger intervals*
- [[dbx-run-jobs-continuously]] — trang gốc có link tới trang *Run jobs continuously*
- [[dbx-notebook-scoped-python-libraries]] — trang gốc có link tới trang *Notebook-scoped Python libraries*
- [[dbx-parameterize-jobs]] — trang gốc có link tới trang *Parameterize jobs*
- [[de-learning-resources/databricks-de-associate-doc-links]] — danh sách tài liệu chọn lọc theo đề cương có trang này

## Nguồn
- [[dbxdoc-serverless-compute-limitations]] (silver) — https://docs.databricks.com/aws/en/compute/serverless/limitations
