---
topic: de-learning-resources
sources: [data-engineering-with-databricks#s0-s1, data-engineering-with-databricks#s4]
updated: 2026-11-30
---

# Khoá học Data Engineering with Databricks (Databricks Academy)

*Data Engineering with Databricks* là khoá nhập môn có giảng viên của Databricks Academy, cấp độ Associate, tổng 16 giờ. Khoá gồm bốn module, mỗi module 4 giờ: ingest bằng Lakeflow Connect, điều phối bằng Lakeflow Jobs, dựng pipeline bằng Spark Declarative Pipelines và DevOps cho data engineer. Exam guide Data Engineer Associate khuyến nghị khoá này làm khoá có giảng viên.

## Tổng quan khoá học   ^[data-engineering-with-databricks#s0] ^[data-engineering-with-databricks#s4]

| Mục | Chi tiết |
| --- | --- |
| Cấp độ | Associate |
| Thời lượng | 16 giờ (4 module × 4 giờ) |
| Hình thức bài giảng | đang chuyển sang notebook chạy trong môi trường Databricks, bỏ slide; notebook bài giảng nằm trong lab Vocareum |
| Học phí lớp public | $1500.00 mỗi lớp |
| Lịch lớp public (giờ Asia/Bangkok, lúc clip) | 12 lớp tiếng Anh từ Dec 01 tới Jan 29, dạng 2 ngày (9h–17h giờ địa phương) hoặc 4 ngày nửa buổi (4 giờ/ngày) |

Lịch lớp public lúc clip:

| Ngày | Giờ (múi giờ lớp) | Giờ Bangkok |
| --- | --- | --- |
| Dec 01 – 02 | 09 AM – 05 PM (Europe/Paris) | 03 PM – 11 PM |
| Dec 01 – 02 | 09 AM – 05 PM (Europe/London) | 04 PM – 12 AM |
| Dec 01 – 02 | 09 AM – 05 PM (America/New_York) | 09 PM – 05 AM |
| Dec 08 – 11 | 01 PM – 05 PM (Europe/Paris) | 07 PM – 11 PM |
| Dec 15 – 16 | 09 AM – 05 PM (Europe/Paris) | 03 PM – 11 PM |
| Jan 05 – 06 | 10 AM – 06 PM (Asia/Singapore) | 09 AM – 05 PM |
| Jan 05 – 06 | 10 AM – 06 PM (Asia/Kolkata) | 11 AM – 07 PM |
| Jan 05 – 06 | 09 AM – 05 PM (America/New_York) | 09 PM – 05 AM |
| Jan 19 – 22 | 09 AM – 01 PM (Asia/Kolkata) | 10 AM – 02 PM |
| Jan 19 – 20 | 09 AM – 05 PM (Europe/Paris) | 03 PM – 11 PM |
| Jan 19 – 22 | 02 PM – 06 PM (America/New_York) | 02 AM – 06 AM |
| Jan 28 – 29 | 09 AM – 05 PM (America/Los_Angeles) | 12 AM – 08 AM |

## Module 1 — Data Ingestion with Lakeflow Connect   ^[data-engineering-with-databricks#s0] ^[data-engineering-with-databricks#s1]

Module này nhập môn Lakeflow Connect, giải pháp ingest dữ liệu vào Databricks từ nhiều loại nguồn.
- **Nền tảng:** hai loại connector (Standard và Managed); các kỹ thuật ingest batch, incremental batch và streaming; lợi ích của Delta table và Medallion architecture.
- **Ingest từ cloud object storage bằng Standard Connectors:** CTAS (`CREATE TABLE AS SELECT`), `COPY INTO`, Auto Loader, kèm lợi ích và lưu ý của từng cách. Học thêm metadata column vào bảng bronze lúc ingest.
- **Rescued data column:** dùng để xử lý các bản ghi không khớp schema, kèm chiến lược quản lý và phân tích dữ liệu bị "rescue". Học ingest và làm phẳng (flatten) JSON bán cấu trúc.
- **Ingest dữ liệu doanh nghiệp bằng Managed Connectors:** lấy dữ liệu từ database và ứng dụng SaaS. Giới thiệu Partner Connect để tích hợp công cụ đối tác.
- **Cách ingest khác:** `MERGE INTO` và Databricks Marketplace.

**Outline:** Data Engineering in Databricks · Exploring the Lab Environment · Data Ingestion from Cloud Storage · Demo CTAS và COPY INTO · Demo tạo streaming table bằng SQL với Auto Loader · Appending Metadata Columns on Ingest (+ demo) · Working with the Rescued Data Column · Demo ingest CSV với rescued data column · **Lab** tạo bảng bronze từ CSV · Ingesting Semi-Structured Data: JSON (+ demo) · **Lab** tạo bảng bronze từ JSON · Ingesting Enterprise Data Overview · Demo enterprise ingest với Lakeflow Connect · Additional Features and Ingesting into Existing Delta Tables · Demo BONUS: MERGE INTO.

## Module 2 — Deploy Workloads with Lakeflow Jobs   ^[data-engineering-with-databricks#s0] ^[data-engineering-with-databricks#s1]

Module này dạy điều phối và tự động hoá workflow data, analytics và AI bằng Lakeflow Jobs, nền tảng điều phối hợp nhất trong Databricks.
- Thiết kế workload dạng DAG (Directed Acyclic Graph) và cấu hình các tuỳ chọn lập lịch.
- Tính năng nâng cao: thực thi task có điều kiện, phụ thuộc run-if, vòng lặp for each.
- Best practice cho pipeline production: chọn compute phù hợp, điều phối module hoá, xử lý lỗi, thiết kế chịu lỗi.

**Outline:** Introduction to Data Engineering in Databricks · Lakeflow Jobs Core Components · Course Project Overview · Demo tạo job bằng Lakeflow Jobs UI · **Lab** tạo job đầu tiên · Creating and Scheduling Jobs · Demo tự động hoá bằng scheduling và trigger · Conditional and Iterative Task · Demo advanced task · **Lab** thêm If-Else task và tự động hoá job · Handling Task Failures and Monitoring Jobs Performance · Demo monitoring và repair task · Lakeflow Jobs in Production and Best Practices · BONUS LAB Modular Orchestration.

## Module 3 — Build Data Pipelines with Spark Declarative Pipelines   ^[data-engineering-with-databricks#s0] ^[data-engineering-with-databricks#s1]

Module dành cho data engineer mới dùng Apache Spark Declarative Pipelines (SDP). Học viên dựng pipeline ingest và xử lý incremental batch hoặc streaming qua nhiều streaming table và materialized view.
- **Thành phần lõi:** incremental processing, streaming table, materialized view, temporary view; mục đích và khác biệt giữa chúng.
- Phát triển và debug ETL pipeline bằng multi-file editor với SQL (có ví dụ Python).
- Pipeline graph dùng để theo dõi phụ thuộc dữ liệu.
- Cấu hình compute, data asset, trigger mode và các tuỳ chọn nâng cao.
- **Data quality expectations:** tích hợp expectation để kiểm tra và ép tính toàn vẹn dữ liệu.
- **Đưa lên production:** lập lịch, bật event logging của pipeline để theo dõi hiệu năng và sức khoẻ.
- **CDC:** dùng cú pháp `AUTO CDC INTO` để quản lý SCD Type 1 và Type 2.

**Outline:** Introduction to Data Engineering in Databricks · Demo setup và tạo pipeline · Course Project and Dataset Types Overview · Simplified Pipeline Development and Common Pipeline Settings · Demo pipeline đơn giản · Ensure Data Quality with Expectations (+ demo) · **Lab** tạo pipeline · Streaming Joins and Deploying Pipelines to Production · Demo deploy pipeline lên production · Change Data Capture (CDC) Overview · Demo AUTO CDC với SCD Type 1 · Bonus Lab AUTO CDC INTO với SCD Type 1.

## Module 4 — DevOps Essentials for Data Engineering   ^[data-engineering-with-databricks#s0] ^[data-engineering-with-databricks#s1]

Module này dạy best practice software engineering và nguyên tắc DevOps cho data engineer làm việc trên Databricks.
- **Nền tảng:** code quality, version control, documentation, testing. Thành phần và lợi ích của DevOps, vai trò của CI/CD.
- **Module hoá PySpark:** tạo component tái sử dụng, tổ chức code hiệu quả.
- **Test:** unit test hàm PySpark bằng `pytest`; integration test pipeline với Spark Declarative Pipeline và Jobs.
- **Git:** thao tác Git trong Databricks, dùng Databricks Git Folders để áp dụng CI.
- **Deploy:** tổng quan các cách deploy asset Databricks qua REST API, CLI, SDK và Declarative Automation Bundles (DABs).

**Outline — CI:** Introduction to SWE Best Practices · Introduction to Modularizing PySpark Code · Demo module hoá PySpark (REQUIRED) · **Lab** module hoá PySpark · DevOps Fundamentals · The Role of CI and CD in DevOps · Planning the Project · Demo Project Setup Exploration · Introduction to Unit Tests for PySpark · Demo tạo và chạy unit test · **Lab** unit test · Executing Integration Tests with SDP and Jobs · Demo integration test · Version Control with Git Overview · **Lab** Databricks Git Folders và GitHub.
**Outline — CD:** Deploying Databricks Assets Overview · Demo deploy Databricks assets.

## Điều kiện đầu vào   ^[data-engineering-with-databricks#s0]

| Module | Yêu cầu |
| --- | --- |
| 1. Lakeflow Connect | Hiểu cơ bản Databricks Data Intelligence Platform (Workspaces, Apache Spark, Delta Lake, Medallion, Unity Catalog); hiểu workflow ingest batch/streaming/incremental và nguyên tắc ETL; đã làm với Parquet, CSV, JSON, TXT; thành thạo SQL và Python; quen chạy code trong notebook |
| 2. Lakeflow Jobs | Đã học "Get Started with Databricks for Data Engineering" hoặc hiểu vững platform; biết workspace, Spark, Delta Lake, Medallion, Unity Catalog; quen Python/PySpark; viết được SQL trung cấp |
| 3. Spark Declarative Pipelines | Hiểu cơ bản platform (thêm Lakeflow Jobs); đã ingest dữ liệu thô vào Delta table, kể cả dùng hàm SQL `read_files` cho CSV, JSON, TXT, Parquet; SQL trung cấp và hiểu join; hiểu ETL và batch/streaming |
| 4. DevOps Essentials | Thành thạo platform (Workspaces, Spark, Delta Lake, Medallion, Unity Catalog, Delta Live Tables, Workflows) và hiểu cơ bản Git; thành thạo PySpark và DataFrame, SQL trung cấp; Python trung cấp (hàm, class, tạo/import/dùng package) |

## Liên kết
- [[#Điều kiện đầu vào]] **PREREQUISITE_OF** → [[#Tổng quan khoá học]] — yêu cầu đầu vào cho từng module của khoá

## Key Takeaways
- Khoá có giảng viên, 16 giờ, $1500. Gồm 4 module 4 giờ: Lakeflow Connect, Lakeflow Jobs, Spark Declarative Pipelines, DevOps Essentials.
- Mỗi module xen kẽ bài giảng, demo và lab, thêm bonus lab (MERGE INTO, modular orchestration, AUTO CDC SCD Type 1).
- Đầu vào cần SQL/Python và hiểu cơ bản Delta Lake, Medallion, Unity Catalog; module DevOps đòi Python trung cấp và Git.

## Liên quan
- [[databricks-de-associate-exam-guide]] — exam guide khuyến nghị khoá này làm khoá có giảng viên để chuẩn bị chứng chỉ Data Engineer Associate

## Nguồn
- [[data-engineering-with-databricks]] (silver) — https://www.databricks.com/training/catalog/data-engineering-with-databricks-911
