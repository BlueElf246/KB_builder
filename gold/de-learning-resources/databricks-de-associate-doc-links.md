---
topic: de-learning-resources
sources: [databricks-de-associate-doc-links#s1-s40]
updated: 2026-12-02
---

# Databricks DE Associate — tài liệu docs chọn lọc theo đề cương

174 trang tài liệu chính thức Databricks (bản AWS, tiếng Anh) được chọn để ôn đề Data Engineer Associate, xếp đúng theo 7 phần và từng mục tiêu của đề cương exam guide 6/8/2026. Mỗi mục tiêu có danh sách trang nên đọc, từ trang khái niệm/hướng dẫn tới trang cú pháp SQL hoặc API PySpark mà đề nêu đích danh.

## Cách chọn tài liệu   ^[databricks-de-associate-doc-links#s1]

- Nguồn: crawl toàn bộ `docs.databricks.com/aws/en` ngày 2026-11-30 (sitemap + BFS), 6.683 trang tải được (HTTP 200).
- Gán trang vào từng mục tiêu đề cương theo đường dẫn trang.
- Giữ: trang khái niệm, hướng dẫn, tutorial, và trang tham chiếu cú pháp/API mà đề cương nêu đích danh (ví dụ `COPY INTO`, `GRANT`/`REVOKE`/`DENY`, `broadcast`, `explode`, `approx_count_distinct`).
- Bỏ: trang legacy, Beta, quá ngách (CI tool khác GitHub Actions, spot instance, Hive metastore ACL...) và từng trang connector riêng của Lakeflow Connect.

## Databricks Intelligence Platform   ^[databricks-de-associate-doc-links#s2-s4]

Phần 1 của đề, tỷ trọng 6%; 22 trang.

**Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog**  ^[databricks-de-associate-doc-links#s3]
- [What is Databricks?](https://docs.databricks.com/aws/en/introduction)
- [Architecture](https://docs.databricks.com/aws/en/getting-started/architecture)
- [Databricks components](https://docs.databricks.com/aws/en/getting-started/concepts)
- [What is Delta Lake in Databricks?](https://docs.databricks.com/aws/en/delta)
- [Best practices: Delta Lake](https://docs.databricks.com/aws/en/delta/best-practices)
- [Tutorial: Create and manage Delta Lake tables](https://docs.databricks.com/aws/en/delta/tutorial)
- [Work with table history](https://docs.databricks.com/aws/en/tables/history)
- [What are tables in Databricks?](https://docs.databricks.com/aws/en/tables/table-overview)
- [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog)
- [Unity Catalog best practices](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices)
- [Unity Catalog securable objects reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/securable-objects)

**Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload**  ^[databricks-de-associate-doc-links#s4]
- [Compute](https://docs.databricks.com/aws/en/compute)
- [Compute selection recommendations](https://docs.databricks.com/aws/en/compute/choose-compute)
- [Dedicated compute overview](https://docs.databricks.com/aws/en/compute/dedicated-overview)
- [Standard compute overview](https://docs.databricks.com/aws/en/compute/standard-overview)
- [Classic compute overview](https://docs.databricks.com/aws/en/compute/use-compute)
- [Connect to serverless compute](https://docs.databricks.com/aws/en/compute/serverless)
- [Serverless compute limitations](https://docs.databricks.com/aws/en/compute/serverless/limitations)
- [Choose a performance mode for serverless jobs and pipelines](https://docs.databricks.com/aws/en/compute/serverless/performance-modes)
- [SQL warehouse sizing, scaling, and queuing behavior](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-behavior)
- [SQL warehouse types](https://docs.databricks.com/aws/en/compute/sql-warehouse/warehouse-types)
- [Configure compute for jobs](https://docs.databricks.com/aws/en/jobs/compute)

## Data Ingestion and Loading   ^[databricks-de-associate-doc-links#s5-s12]

Phần 2 của đề, tỷ trọng 21%; 40 trang.

**Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors**  ^[databricks-de-associate-doc-links#s6]
- [Ingest with SQL and Spark APIs](https://docs.databricks.com/aws/en/ingestion)
- [What is Lakeflow Connect?](https://docs.databricks.com/aws/en/ingestion/overview)
- [Create or modify a table using file upload](https://docs.databricks.com/aws/en/ingestion/create-or-modify-table)
- [Batch vs. streaming data processing in Databricks](https://docs.databricks.com/aws/en/data-engineering/batch-vs-streaming)
- [Choose an ETL approach on Databricks](https://docs.databricks.com/aws/en/data-engineering/choose-etl-approach)
- [Lakeflow Connect connector concepts](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect)
- [Common patterns for managed ingestion pipelines](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/common-patterns)
- [Structured Streaming concepts](https://docs.databricks.com/aws/en/structured-streaming/concepts)
- [Configure Structured Streaming trigger intervals](https://docs.databricks.com/aws/en/structured-streaming/triggers)

**COPY INTO load incremental từ cloud object storage vào bảng UC**  ^[databricks-de-associate-doc-links#s7]
- [Ingest data from cloud object storage](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage)
- [Get started using COPY INTO to load data](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into)
- [Common data loading patterns using COPY INTO](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/examples)
- [Load data using COPY INTO with Unity Catalog volumes or external locations](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/copy-into/unity-catalog)
- [COPY INTO](https://docs.databricks.com/aws/en/sql/language-manual/delta-copy-into)
- [Manage external locations](https://docs.databricks.com/aws/en/connect/unity-catalog/cloud-storage/manage-external-locations)

**Auto Loader: schema enforcement/evolution, directory listing vs file notification**  ^[databricks-de-associate-doc-links#s8]
- [What is Auto Loader?](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader)
- [Auto Loader best practices](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/best-practices)
- [Configure Auto Loader streams in directory listing mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/directory-listing-mode)
- [Compare Auto Loader file detection modes](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-detection-modes)
- [Configure Auto Loader streams in file notification mode](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-notification-mode)
- [Common data loading patterns](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/patterns)
- [Configure schema inference and evolution in Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema)
- [Using Auto Loader with Unity Catalog](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/unity-catalog)
- [Schema enforcement](https://docs.databricks.com/aws/en/tables/schema-enforcement)
- [Update table schemas with schema evolution](https://docs.databricks.com/aws/en/tables/update-schema)

**Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC**  ^[databricks-de-associate-doc-links#s9]
- [Managed connector FAQs](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/faq)
- [Fully refresh target tables](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/full-refresh)
- [Ingest data from databases and SaaS applications](https://docs.databricks.com/aws/en/getting-started/starter-journey/access-your-data/managed-connectors)
- [Ingest database changes with change data capture](https://docs.databricks.com/aws/en/getting-started/starter-journey/access-your-data/managed-connectors/cdc)
- [Unity Catalog connections](https://docs.databricks.com/aws/en/connect/uc-connections)

**JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs**  ^[databricks-de-associate-doc-links#s10]
- [JDBC connection](https://docs.databricks.com/aws/en/connect/jdbc-connection)
- [Ingest data from an API in pipelines](https://docs.databricks.com/aws/en/ldp/api-ingestion)
- [Connect to external databases and catalogs](https://docs.databricks.com/aws/en/query-federation)

**Chọn Auto Loader / Lakeflow Connect / partner connectors theo yêu cầu**  ^[databricks-de-associate-doc-links#s11]
- [Auto Loader best practices](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/best-practices)
- [Common data loading patterns](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/patterns)

**Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC**  ^[databricks-de-associate-doc-links#s12]
- [Transform complex data types](https://docs.databricks.com/aws/en/semi-structured/complex-types)
- [Query JSON strings](https://docs.databricks.com/aws/en/semi-structured/json)
- [Query variant data](https://docs.databricks.com/aws/en/semi-structured/variant)
- [Ingest data as semi-structured variant type](https://docs.databricks.com/aws/en/ingestion/variant)
- [Read and write JSON files](https://docs.databricks.com/aws/en/query/formats/json)

## Data Transformation and Modeling   ^[databricks-de-associate-doc-links#s13-s20]

Phần 3 của đề, tỷ trọng 22%; 41 trang.

**Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL)**  ^[databricks-de-associate-doc-links#s14]
- [Tutorial: Load and transform data using Apache Spark DataFrames](https://docs.databricks.com/aws/en/getting-started/dataframes)
- [Tutorial: Build an ETL pipeline with Apache Spark on the Databricks platform](https://docs.databricks.com/aws/en/getting-started/etl-quick-start)
- [PySpark basics](https://docs.databricks.com/aws/en/pyspark/basics)
- [Clean and validate data with batch or stream processing](https://docs.databricks.com/aws/en/transform/validate)
- [dropna](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/dropna)
- [fillna](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/fillna)
- [cast](https://docs.databricks.com/aws/en/pyspark/reference/classes/column/cast)

**Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all**  ^[databricks-de-associate-doc-links#s15]
- [Work with joins on Databricks](https://docs.databricks.com/aws/en/transform/join)
- [Optimize join performance in Databricks](https://docs.databricks.com/aws/en/transform/optimize-joins)
- [crossJoin](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/crossJoin)
- [join](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/join)
- [union](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/union)
- [unionByName](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/unionByName)
- [broadcast](https://docs.databricks.com/aws/en/pyspark/reference/functions/broadcast)
- [Set operators](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-setops)

**Thao tác cột/dòng: thêm, xoá, tách, đổi tên, filter, explode**  ^[databricks-de-associate-doc-links#s16]
- [drop (DataFrame)](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/drop)
- [filter (DataFrame)](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/filter)
- [withColumn](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/withColumn)
- [withColumnRenamed](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/withColumnRenamed)
- [explode](https://docs.databricks.com/aws/en/pyspark/reference/functions/explode)
- [split](https://docs.databricks.com/aws/en/pyspark/reference/functions/split)

**Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary**  ^[databricks-de-associate-doc-links#s17]
- [Aggregate data on Databricks](https://docs.databricks.com/aws/en/transform/aggregation)
- [dropDuplicates](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/dropDuplicates)
- [groupBy](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/groupBy)
- [summary](https://docs.databricks.com/aws/en/pyspark/reference/classes/dataframe/summary)
- [approx_count_distinct](https://docs.databricks.com/aws/en/pyspark/reference/functions/approx_count_distinct)

**Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold**  ^[databricks-de-associate-doc-links#s18]
- [Set Spark configuration properties on Databricks](https://docs.databricks.com/aws/en/spark/conf)
- [Optimization recommendations on Databricks](https://docs.databricks.com/aws/en/optimizations)
- [Adaptive query execution](https://docs.databricks.com/aws/en/optimizations/aqe)

**Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table**  ^[databricks-de-associate-doc-links#s19]
- [Tables and views in Databricks](https://docs.databricks.com/aws/en/data-engineering/tables-views)
- [What is a view?](https://docs.databricks.com/aws/en/views)
- [Materialized views](https://docs.databricks.com/aws/en/ldp/concepts/materialized-views)
- [What are pipelines?](https://docs.databricks.com/aws/en/ldp/concepts/pipelines)
- [Serverless vs. classic compute for pipelines](https://docs.databricks.com/aws/en/ldp/concepts/serverless-vs-classic-compute)
- [Streaming tables](https://docs.databricks.com/aws/en/ldp/concepts/streaming-tables)
- [Data modeling](https://docs.databricks.com/aws/en/transform/data-modeling)
- [CREATE MATERIALIZED VIEW](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-materialized-view)
- [CREATE STREAMING TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-streaming-table)

**Data quality và rule validate cho Silver/Gold**  ^[databricks-de-associate-doc-links#s20]
- [Expectation recommendations and advanced patterns](https://docs.databricks.com/aws/en/ldp/expectation-patterns)
- [Manage data quality with pipeline expectations](https://docs.databricks.com/aws/en/ldp/expectations)
- [Constraints on Databricks](https://docs.databricks.com/aws/en/tables/constraints)

## Working with Lakeflow Jobs   ^[databricks-de-associate-doc-links#s21-s24]

Phần 4 của đề, tỷ trọng 16%; 20 trang.

**Control flow: retry, task điều kiện (branching, looping)**  ^[databricks-de-associate-doc-links#s22]
- [Control the flow of tasks within Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/control-flow)
- [Troubleshoot and repair job failures](https://docs.databricks.com/aws/en/jobs/repair-job-failures)
- [Configure task dependencies](https://docs.databricks.com/aws/en/jobs/run-if)
- [Use a For each task to run another task in a loop](https://docs.databricks.com/aws/en/jobs/tasks/for-each)
- [Add branching logic to a job with the If/else task](https://docs.databricks.com/aws/en/jobs/tasks/if-else)
- [Use task values to pass information between tasks](https://docs.databricks.com/aws/en/jobs/task-values)

**Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG**  ^[databricks-de-associate-doc-links#s23]
- [Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs)
- [Configure and edit Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-job)
- [Configure and edit tasks in Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/configure-task)
- [Create your first workflow with Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/jobs-quickstart)
- [Parameterize jobs](https://docs.databricks.com/aws/en/jobs/parameters)
- [Dashboard task for jobs](https://docs.databricks.com/aws/en/jobs/tasks/dashboard)
- [Notebook task for jobs](https://docs.databricks.com/aws/en/jobs/tasks/notebook)
- [Pipeline task for jobs](https://docs.databricks.com/aws/en/jobs/tasks/pipeline)
- [SQL task for jobs](https://docs.databricks.com/aws/en/jobs/tasks/sql)

**Lập lịch với trigger: scheduled, file arrival, table update**  ^[databricks-de-associate-doc-links#s24]
- [Run jobs continuously](https://docs.databricks.com/aws/en/jobs/continuous)
- [Trigger jobs when new files arrive](https://docs.databricks.com/aws/en/jobs/file-arrival-triggers)
- [Run jobs on a schedule](https://docs.databricks.com/aws/en/jobs/scheduled)
- [Trigger jobs when source tables are updated](https://docs.databricks.com/aws/en/jobs/trigger-table-update)
- [Automate jobs with schedules and triggers](https://docs.databricks.com/aws/en/jobs/triggers)

## Implementing CI/CD   ^[databricks-de-associate-doc-links#s25-s29]

Phần 5 của đề, tỷ trọng 10%; 17 trang.

**Git folders: branch, commit, push, pull request trong workspace UI**  ^[databricks-de-associate-doc-links#s26]
- [Databricks Git folders](https://docs.databricks.com/aws/en/repos)
- [CI/CD with Databricks Git folders](https://docs.databricks.com/aws/en/repos/ci-cd)
- [Databricks Git folders concepts](https://docs.databricks.com/aws/en/repos/git-folders-concepts)
- [Create and manage Git folders](https://docs.databricks.com/aws/en/repos/git-operations-with-repos)

**Variables và overrides của Declarative Automation Bundles theo môi trường**  ^[databricks-de-associate-doc-links#s27]
- [Declarative Automation Bundles deployment modes](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes)
- [Override with target settings](https://docs.databricks.com/aws/en/dev-tools/bundles/overrides)
- [Declarative Automation Bundles configuration](https://docs.databricks.com/aws/en/dev-tools/bundles/settings)
- [Substitutions and variables in Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/variables)

**Deploy bundle: jobs, pipelines, asset qua các môi trường**  ^[databricks-de-associate-doc-links#s28]
- [What are Declarative Automation Bundles?](https://docs.databricks.com/aws/en/dev-tools/bundles)
- [Develop a job with Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/jobs-tutorial)
- [Develop pipelines with Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/pipelines-tutorial)
- [Declarative Automation Bundles resources](https://docs.databricks.com/aws/en/dev-tools/bundles/resources)
- [Deploy bundles and run workflows from the workspace](https://docs.databricks.com/aws/en/dev-tools/bundles/workspace-deploy)

**Databricks CLI: validate, deploy, quản lý bundle trong CI/CD**  ^[databricks-de-associate-doc-links#s29]
- [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli)
- [bundle command group](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands)
- [CI/CD on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd)
- [GitHub Actions](https://docs.databricks.com/aws/en/dev-tools/ci-cd/github)

## Troubleshooting, Monitoring, and Optimization   ^[databricks-de-associate-doc-links#s30-s35]

Phần 6 của đề, tỷ trọng 10%; 16 trang.

**Run history Lakeflow Jobs, so với baseline**  ^[databricks-de-associate-doc-links#s31]
- [Diagnose Lakeflow Jobs performance](https://docs.databricks.com/aws/en/jobs/diagnose-job-performance)
- [Monitor Lakeflow Jobs](https://docs.databricks.com/aws/en/jobs/monitor)

**Sức khoẻ pipeline trên Jobs UI: trạng thái, DAG, thời gian chạy, tỷ lệ lỗi**  ^[databricks-de-associate-doc-links#s32]
- [Monitor job health](https://docs.databricks.com/aws/en/jobs/jobs-health)
- [Monitor pipelines in the UI](https://docs.databricks.com/aws/en/ldp/monitoring-ui)

**Bottleneck Spark UI: skew, shuffle, spill**  ^[databricks-de-associate-doc-links#s33]
- [Diagnose cost and performance issues using the Spark UI](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide)
- [Skew and spill](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/long-spark-stage-page)
- [Long Spark stage with one task](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/one-spark-task)
- [Spark memory issues](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/spark-memory-issues)
- [Debugging with the Spark UI](https://docs.databricks.com/aws/en/compute/troubleshooting/debugging-spark-ui)

**Liquid Clustering và predictive optimization**  ^[databricks-de-associate-doc-links#s34]
- [Use liquid clustering for tables](https://docs.databricks.com/aws/en/tables/clustering)
- [Predictive optimization for Unity Catalog managed tables](https://docs.databricks.com/aws/en/optimizations/predictive-optimization)
- [Optimize data file layout](https://docs.databricks.com/aws/en/tables/operations/optimize)

**Lỗi khởi động cluster, xung đột thư viện, out-of-memory**  ^[databricks-de-associate-doc-links#s35]
- [Troubleshoot compute issues](https://docs.databricks.com/aws/en/compute/troubleshooting)
- [Classic compute termination error codes](https://docs.databricks.com/aws/en/compute/troubleshooting/cluster-error-codes)
- [Install libraries](https://docs.databricks.com/aws/en/libraries)
- [Notebook-scoped Python libraries](https://docs.databricks.com/aws/en/libraries/notebooks-python-libraries)

## Governance and Security   ^[databricks-de-associate-doc-links#s36-s40]

Phần 7 của đề, tỷ trọng 15%; 20 trang.

**Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi**  ^[databricks-de-associate-doc-links#s37]
- [Convert external or foreign Delta Lake tables to Unity Catalog managed tables](https://docs.databricks.com/aws/en/tables/convert-to-managed)
- [Work with external tables](https://docs.databricks.com/aws/en/tables/external)
- [Unity Catalog managed tables for Delta Lake and Apache Iceberg](https://docs.databricks.com/aws/en/tables/managed)
- [Drop or replace a table](https://docs.databricks.com/aws/en/tables/operations/drop-table)
- [Managed versus external assets in Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/managed-versus-external)

**Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền**  ^[databricks-de-associate-doc-links#s38]
- [Unity Catalog permissions model concepts](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/permissions-concepts)
- [Unity Catalog privileges reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference)
- [Manage privileges in Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges)
- [DENY](https://docs.databricks.com/aws/en/sql/language-manual/security-deny)
- [GRANT](https://docs.databricks.com/aws/en/sql/language-manual/security-grant)
- [REVOKE](https://docs.databricks.com/aws/en/sql/language-manual/security-revoke)

**Column masking và row-level security**  ^[databricks-de-associate-doc-links#s39]
- [Row filters and column masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks)
- [Manually apply row filters and column masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/manually-apply)
- [Create a dynamic view](https://docs.databricks.com/aws/en/views/dynamic)
- [is_account_group_member function](https://docs.databricks.com/aws/en/sql/language-manual/functions/is_account_group_member)

**ABAC policy của Unity Catalog**  ^[databricks-de-associate-doc-links#s40]
- [Attribute-based access control in Unity Catalog](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac)
- [When to use ABAC vs table-level row filters and column masks](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/abac-vs-rls-cm)
- [Core concepts for attribute-based access control (ABAC)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/core-concepts)
- [Create and manage row filter and column mask policies](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/policies)
- [Tutorial: Configure ABAC with SQL](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/tutorial-sql)

## Liên kết
- [[#Databricks Intelligence Platform]] **APPLIES_RULE** → [[#Cách chọn tài liệu]] — danh sách phần này được lọc theo tiêu chí giữ / bỏ
- [[#Data Ingestion and Loading]] **APPLIES_RULE** → [[#Cách chọn tài liệu]] — như trên
- [[#Data Transformation and Modeling]] **APPLIES_RULE** → [[#Cách chọn tài liệu]] — như trên
- [[#Working with Lakeflow Jobs]] **APPLIES_RULE** → [[#Cách chọn tài liệu]] — như trên
- [[#Implementing CI/CD]] **APPLIES_RULE** → [[#Cách chọn tài liệu]] — như trên
- [[#Troubleshooting, Monitoring, and Optimization]] **APPLIES_RULE** → [[#Cách chọn tài liệu]] — như trên
- [[#Governance and Security]] **APPLIES_RULE** → [[#Cách chọn tài liệu]] — như trên

## Key Takeaways
- Hai phần nặng nhất của đề (Transformation and Modeling 22%, Ingestion and Loading 21%) cũng có nhiều trang nhất.
- Với Lakeflow Connect chỉ giữ trang khái niệm và pattern chung; trang riêng từng connector không cần cho mức Associate.
- Trang API PySpark và cú pháp SQL chỉ giữ những gì đề cương nêu đích danh; còn lại đọc trang khái niệm.

## Liên quan
- [[databricks-de-associate-exam-guide]] — đề cương 7 phần và mục tiêu mà danh sách này bám theo

## Nguồn
- [[databricks-de-associate-doc-links]] (silver) — crawl https://docs.databricks.com/aws/en, 2026-11-30
