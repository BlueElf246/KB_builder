---
doc_id: databricks-de-associate-doc-links
title: "Databricks DE Associate — tài liệu docs chọn lọc theo đề cương"
bronze: "bronze/Databricks DE Associate - curated docs links 2026-11-30.md"
bronze_sha1: a538c1171b79
source_url: https://docs.databricks.com/aws/en
doc_type: note
topic: de-learning-resources
topics_secondary: []
language: vi
indexed: 2026-11-30
---

# Databricks DE Associate — tài liệu docs chọn lọc theo đề cương

Danh sách 174 trang docs Databricks (AWS) chọn lọc từ crawl `docs.databricks.com/aws/en` ngày 2026-11-30, xếp theo 7 phần và từng mục tiêu của đề cương Data Engineer Associate (exam guide 6/8/2026).

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | Databricks DE Associate — tài liệu docs chọn lọc theo đề cương | L13-16 | prose | Cách lấy danh sách: crawl sitemap + BFS 6.683 trang HTTP 200, gán theo đường dẫn vào mục tiêu đề cương, giữ trang khái niệm/hướng dẫn/tutorial và trang cú pháp-API được đề nêu; bỏ legacy, Beta, trang ngách, trang connector riêng. | [[databricks-de-associate-doc-links#Cách chọn tài liệu]] |
| s2 | 1. Databricks Intelligence Platform (6%) | L17-18 | — | Heading phần đề; 22 link chia vào 2 mục tiêu con. | skip: heading only |
| s3 | › Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog | L19-32 | list | 11 link, gồm: What is Databricks?; Architecture; Databricks components; What is Delta Lake in Databricks?... | [[databricks-de-associate-doc-links#Databricks Intelligence Platform]] |
| s4 | › Compute: đặc điểm, giới hạn, chi phí; chọn loại phù hợp workload | L33-46 | list | 11 link, gồm: Compute; Compute selection recommendations; Dedicated compute overview; Standard compute overview... | [[databricks-de-associate-doc-links#Databricks Intelligence Platform]] |
| s5 | 2. Data Ingestion and Loading (21%) | L47-48 | — | Heading phần đề; 40 link chia vào 7 mục tiêu con. | skip: heading only |
| s6 | › Pattern ingestion: batch, streaming, incremental; file local, Lakeflow Connect standard/managed connectors | L49-60 | list | 9 link, gồm: Ingest with SQL and Spark APIs; What is Lakeflow Connect?; Create or modify a table using file upload; Batch vs. streaming data processing in Databricks... | [[databricks-de-associate-doc-links#Data Ingestion and Loading]] |
| s7 | › COPY INTO load incremental từ cloud object storage vào bảng UC | L61-69 | list | 6 link, gồm: Ingest data from cloud object storage; Get started using COPY INTO to load data; Common data loading patterns using COPY INTO; Load data using COPY INTO with Unity Catalog volumes or external locations... | [[databricks-de-associate-doc-links#Data Ingestion and Loading]] |
| s8 | › Auto Loader: schema enforcement/evolution, directory listing vs file notification | L70-82 | list | 10 link, gồm: What is Auto Loader?; Auto Loader best practices; Configure Auto Loader streams in directory listing mode; Compare Auto Loader file detection modes... | [[databricks-de-associate-doc-links#Data Ingestion and Loading]] |
| s9 | › Cấu hình Lakeflow Connect ingest từ nguồn doanh nghiệp vào bảng UC | L83-90 | list | 5 link, gồm: Managed connector FAQs; Fully refresh target tables; Ingest data from databases and SaaS applications; Ingest database changes with change data capture... | [[databricks-de-associate-doc-links#Data Ingestion and Loading]] |
| s10 | › JDBC/ODBC hoặc REST client trong notebook, điều phối bằng Lakeflow Jobs | L91-96 | list | 3 link, gồm: JDBC connection; Ingest data from an API in pipelines; Connect to external databases and catalogs. | [[databricks-de-associate-doc-links#Data Ingestion and Loading]] |
| s11 | › Chọn Auto Loader / Lakeflow Connect / partner connectors theo yêu cầu | L97-101 | list | 2 link, gồm: Auto Loader best practices; Common data loading patterns. | [[databricks-de-associate-doc-links#Data Ingestion and Loading]] |
| s12 | › Ingest dữ liệu bán cấu trúc / phi cấu trúc (JSON, nested) vào Delta UC | L102-109 | list | 5 link, gồm: Transform complex data types; Query JSON strings; Query variant data; Ingest data as semi-structured variant type... | [[databricks-de-associate-doc-links#Data Ingestion and Loading]] |
| s13 | 3. Data Transformation and Modeling (22%) | L110-111 | — | Heading phần đề; 41 link chia vào 7 mục tiêu con. | skip: heading only |
| s14 | › Làm sạch bronze -> silver: null, chuẩn hoá kiểu dữ liệu (PySpark/SQL) | L112-121 | list | 7 link, gồm: Tutorial: Load and transform data using Apache Spark DataFrames; Tutorial: Build an ETL pipeline with Apache Spark on the Databricks platform; PySpark basics; Clean and validate data with batch or stream processing... | [[databricks-de-associate-doc-links#Data Transformation and Modeling]] |
| s15 | › Kết hợp DataFrame: inner/left/broadcast/multi-key/cross join, union, union all | L122-132 | list | 8 link, gồm: Work with joins on Databricks; Optimize join performance in Databricks; crossJoin; join... | [[databricks-de-associate-doc-links#Data Transformation and Modeling]] |
| s16 | › Thao tác cột/dòng: thêm, xoá, tách, đổi tên, filter, explode | L133-141 | list | 6 link, gồm: drop (DataFrame); filter (DataFrame); withColumn; withColumnRenamed... | [[databricks-de-associate-doc-links#Data Transformation and Modeling]] |
| s17 | › Khử trùng lặp và tổng hợp: count, approx count distinct, mean, summary | L142-149 | list | 5 link, gồm: Aggregate data on Databricks; dropDuplicates; groupBy; summary... | [[databricks-de-associate-doc-links#Data Transformation and Modeling]] |
| s18 | › Tuning cơ bản: shuffle.partitions, default.parallelism, memory, autoBroadcastJoinThreshold | L150-155 | list | 3 link, gồm: Set Spark configuration properties on Databricks; Optimization recommendations on Databricks; Adaptive query execution. | [[databricks-de-associate-doc-links#Data Transformation and Modeling]] |
| s19 | › Đối tượng tầng Gold trong UC: materialized view, view, streaming table, table | L156-167 | list | 9 link, gồm: Tables and views in Databricks; What is a view?; Materialized views; What are pipelines?... | [[databricks-de-associate-doc-links#Data Transformation and Modeling]] |
| s20 | › Data quality và rule validate cho Silver/Gold | L168-173 | list | 3 link, gồm: Expectation recommendations and advanced patterns; Manage data quality with pipeline expectations; Constraints on Databricks. | [[databricks-de-associate-doc-links#Data Transformation and Modeling]] |
| s21 | 4. Working with Lakeflow Jobs (16%) | L174-175 | — | Heading phần đề; 20 link chia vào 3 mục tiêu con. | skip: heading only |
| s22 | › Control flow: retry, task điều kiện (branching, looping) | L176-184 | list | 6 link, gồm: Control the flow of tasks within Lakeflow Jobs; Troubleshoot and repair job failures; Configure task dependencies; Use a For each task to run another task in a loop... | [[databricks-de-associate-doc-links#Working with Lakeflow Jobs]] |
| s23 | › Cấu hình task (notebook, SQL, dashboard, pipeline) và phụ thuộc DAG | L185-196 | list | 9 link, gồm: Lakeflow Jobs; Configure and edit Lakeflow Jobs; Configure and edit tasks in Lakeflow Jobs; Create your first workflow with Lakeflow Jobs... | [[databricks-de-associate-doc-links#Working with Lakeflow Jobs]] |
| s24 | › Lập lịch với trigger: scheduled, file arrival, table update | L197-204 | list | 5 link, gồm: Run jobs continuously; Trigger jobs when new files arrive; Run jobs on a schedule; Trigger jobs when source tables are updated... | [[databricks-de-associate-doc-links#Working with Lakeflow Jobs]] |
| s25 | 5. Implementing CI/CD (10%) | L205-206 | — | Heading phần đề; 17 link chia vào 4 mục tiêu con. | skip: heading only |
| s26 | › Git folders: branch, commit, push, pull request trong workspace UI | L207-213 | list | 4 link, gồm: Databricks Git folders; CI/CD with Databricks Git folders; Databricks Git folders concepts; Create and manage Git folders. | [[databricks-de-associate-doc-links#Implementing CI/CD]] |
| s27 | › Variables và overrides của Declarative Automation Bundles theo môi trường | L214-220 | list | 4 link, gồm: Declarative Automation Bundles deployment modes; Override with target settings; Declarative Automation Bundles configuration; Substitutions and variables in Declarative Automation Bundles. | [[databricks-de-associate-doc-links#Implementing CI/CD]] |
| s28 | › Deploy bundle: jobs, pipelines, asset qua các môi trường | L221-228 | list | 5 link, gồm: What are Declarative Automation Bundles?; Develop a job with Declarative Automation Bundles; Develop pipelines with Declarative Automation Bundles; Declarative Automation Bundles resources... | [[databricks-de-associate-doc-links#Implementing CI/CD]] |
| s29 | › Databricks CLI: validate, deploy, quản lý bundle trong CI/CD | L229-235 | list | 4 link, gồm: Databricks CLI; bundle command group; CI/CD on Databricks; GitHub Actions. | [[databricks-de-associate-doc-links#Implementing CI/CD]] |
| s30 | 6. Troubleshooting, Monitoring, and Optimization (10%) | L236-237 | — | Heading phần đề; 16 link chia vào 5 mục tiêu con. | skip: heading only |
| s31 | › Run history Lakeflow Jobs, so với baseline | L238-242 | list | 2 link, gồm: Diagnose Lakeflow Jobs performance; Monitor Lakeflow Jobs. | [[databricks-de-associate-doc-links#Troubleshooting, Monitoring, and Optimization]] |
| s32 | › Sức khoẻ pipeline trên Jobs UI: trạng thái, DAG, thời gian chạy, tỷ lệ lỗi | L243-247 | list | 2 link, gồm: Monitor job health; Monitor pipelines in the UI. | [[databricks-de-associate-doc-links#Troubleshooting, Monitoring, and Optimization]] |
| s33 | › Bottleneck Spark UI: skew, shuffle, spill | L248-255 | list | 5 link, gồm: Diagnose cost and performance issues using the Spark UI; Skew and spill; Long Spark stage with one task; Spark memory issues... | [[databricks-de-associate-doc-links#Troubleshooting, Monitoring, and Optimization]] |
| s34 | › Liquid Clustering và predictive optimization | L256-261 | list | 3 link, gồm: Use liquid clustering for tables; Predictive optimization for Unity Catalog managed tables; Optimize data file layout. | [[databricks-de-associate-doc-links#Troubleshooting, Monitoring, and Optimization]] |
| s35 | › Lỗi khởi động cluster, xung đột thư viện, out-of-memory | L262-268 | list | 4 link, gồm: Troubleshoot compute issues; Classic compute termination error codes; Install libraries; Notebook-scoped Python libraries. | [[databricks-de-associate-doc-links#Troubleshooting, Monitoring, and Optimization]] |
| s36 | 7. Governance and Security (15%) | L269-270 | — | Heading phần đề; 20 link chia vào 4 mục tiêu con. | skip: heading only |
| s37 | › Managed vs external table trong UC: tạo, sửa, xoá, chuyển đổi | L271-278 | list | 5 link, gồm: Convert external or foreign Delta Lake tables to Unity Catalog managed tables; Work with external tables; Unity Catalog managed tables for Delta Lake and Apache Iceberg; Drop or replace a table... | [[databricks-de-associate-doc-links#Governance and Security]] |
| s38 | › Quyền GRANT / REVOKE / DENY theo principal và cấp phân quyền | L279-287 | list | 6 link, gồm: Unity Catalog permissions model concepts; Unity Catalog privileges reference; Manage privileges in Unity Catalog; DENY... | [[databricks-de-associate-doc-links#Governance and Security]] |
| s39 | › Column masking và row-level security | L288-294 | list | 4 link, gồm: Row filters and column masks; Manually apply row filters and column masks; Create a dynamic view; is_account_group_member function. | [[databricks-de-associate-doc-links#Governance and Security]] |
| s40 | › ABAC policy của Unity Catalog | L295-301 | list | 5 link, gồm: Attribute-based access control in Unity Catalog; When to use ABAC vs table-level row filters and column masks; Core concepts for attribute-based access control (ABAC); Create and manage row filter and column mask policies... | [[databricks-de-associate-doc-links#Governance and Security]] |
