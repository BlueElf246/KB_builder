---
topic: de-learning-resources
sources: [databricks-de-associate-exam-guide-2026-08#s2-s5, databricks-de-associate-exam-guide-2026-08#s7-s10, databricks-de-associate-exam-guide-2026-08#s12-s30]
updated: 2026-12-02
---

# Chứng chỉ Databricks Certified Data Engineer Associate — Exam Guide (8/2026)

Exam guide chính thức của Databricks cho chứng chỉ Data Engineer Associate: đề thi phát hành 4/5/2026, guide cập nhật 6/8/2026. Gồm thông số kỳ thi (45 câu tính điểm, 90 phút, USD 200, hiệu lực 2 năm), tài liệu chuẩn bị, đề cương 7 phần có tỷ trọng và 10 câu hỏi mẫu kèm đáp án, giải thích. Guide khuyên kiểm tra lại bản mới trên web hai tuần trước ngày thi.

## Thông tin kỳ thi   ^[databricks-de-associate-exam-guide-2026-08#s2-s5]

**Mục đích guide**: cho cái nhìn tổng quan để tự đánh giá mức sẵn sàng; được cập nhật mỗi khi đề thi thay đổi (ghi rõ ngày hiệu lực) và áp dụng cho phiên bản đề đang chạy tính từ ngày hiệu lực.

| Mốc | Ngày |
| --- | --- |
| Exam Published | 4/5/2026 |
| Exam Guide Updated | 6/8/2026 |

**Đối tượng**: đánh giá khả năng dùng Databricks Platform cho các việc data engineering nền tảng — hiểu platform, workspace, kiến trúc, năng lực; ingestion, loading, transformation và modeling (ETL bằng PySpark), làm việc với Lakeflow Jobs, CI/CD; troubleshooting, monitoring, optimization; governance và security trên Databricks.

| Mục | Chi tiết |
| --- | --- |
| Câu tính điểm | 45 câu trắc nghiệm |
| Câu không tính điểm | tối đa 10 câu (không được đánh dấu trên đề, không ảnh hưởng điểm, dùng để thu thống kê cho đề sau) |
| Tổng số câu có thể gặp | 45 câu tính điểm cộng các câu không tính điểm |
| Thời gian | 90 phút (đã cộng thời gian cho câu không tính điểm) |
| Lệ phí | USD 200 + thuế theo luật địa phương |
| Hình thức | online có giám thị hoặc tại trung tâm thi |
| Ngôn ngữ | English, Japanese, Brazilian Portuguese (pt-BR), Korean |
| Tài liệu hỗ trợ | không được dùng |
| Điều kiện tiên quyết | không bắt buộc; rất nên học khoá liên quan |
| Kinh nghiệm khuyến nghị | 6 tháng thực hành trên Databricks theo đề cương |
| Hiệu lực | 2 năm |

**Recertification**: phải thi lại mỗi hai năm để giữ chứng chỉ — thi *Data Engineer Associate Renewal Exam* hoặc bản đầy đủ hiện hành.

## Chuẩn bị   ^[databricks-de-associate-exam-guide-2026-08#s7-s10]

**Khoá học**
- Có giảng viên: *Data Engineering with Databricks*.
- Tự học trên Databricks Academy: *Data Ingestion with Lakeflow Connect*; *Deploy Workloads with Lakeflow Jobs*; *DevOps Essentials for Data Engineering*; *Build Data Pipelines with Apache Spark™ Declarative Pipelines*; *Getting started with Governance*.

**AI Prep Guide (dùng cho mọi kỳ thi Databricks)**: biến chatbot AI đang dùng thành gia sư cá nhân — nạp exam guide chính thức, bắt các câu trả lời lỗi thời mà AI hay đưa ra, tìm điểm yếu, kết hợp với thực hành. Prompt ở mục *"Step 5 -- Hands-on minimum"* sinh checklist **6–10 bài thực hành** bám theo mục tiêu đề thi, mỗi bài đủ nhỏ để làm trên **Databricks Free Edition**.

**Tài liệu Databricks**: tài liệu chính thức là nguồn mới và có thẩm quyền nhất — dùng để quyết định học sâu tới đâu và để học tính năng hiện hành, không học tính năng đã deprecated.

## Đề cương 7 phần   ^[databricks-de-associate-exam-guide-2026-08#s12-s18]

| Phần | Tỷ trọng |
| --- | --- |
| 1. Databricks Intelligence Platform | 6% |
| 2. Data Ingestion and Loading | 21% |
| 3. Data Transformation and Modeling | 22% |
| 4. Working with Lakeflow Jobs | 16% |
| 5. Implementing CI/CD | 10% |
| 6. Troubleshooting, Monitoring, and Optimization | 10% |
| 7. Governance and Security | 15% |

**1. Databricks Intelligence Platform (6%)**
- Thành phần lõi: kiến trúc, Delta Lake, Unity Catalog.
- Các dịch vụ compute: đặc điểm, giới hạn, mô hình chi phí; chọn loại phù hợp nhất cho từng workload.

**2. Data Ingestion and Loading (21%)**
- Pattern ingestion: batch, streaming, incremental; nhập từ file local, Lakeflow Connect standard connectors và managed connectors.
- `COPY INTO` để load incremental file từ cloud object storage (ADLS/S3/GCS) vào bảng do Unity Catalog quản lý.
- Auto Loader với schema enforcement và schema evolution ở chế độ batch (ví dụ directory listing hoặc file notification) để đổ dữ liệu vào bảng UC.
- Cấu hình Lakeflow Connect ingest tin cậy từ nhiều nguồn doanh nghiệp vào bảng UC.
- Dùng JDBC/ODBC hoặc REST client trong notebook để đổ dữ liệu vào cloud storage hoặc thẳng vào bảng UC, thường được điều phối và lập lịch bằng Lakeflow Jobs.
- Chọn giữa Auto Loader, Lakeflow Connect (standard/managed), partner connectors và cách khác theo yêu cầu kỹ thuật: khối lượng, tần suất ingest, kiểu dữ liệu, nhu cầu governance với UC.
- Ingest dữ liệu bán cấu trúc và phi cấu trúc (ví dụ JSON, dữ liệu lồng) qua Lakeflow Connect và managed connectors vào bảng Delta do UC quản lý.

**3. Data Transformation and Modeling (22%)**
- Làm sạch: đọc bảng bronze bằng PySpark/SQL, xử lý null, chuẩn hoá kiểu dữ liệu, ghi ra bảng silver mới.
- Kết hợp DataFrame: inner join, left join, broadcast join, join nhiều key, cross join, union, union all.
- Thao tác cột/dòng/cấu trúc bảng: thêm, xoá, tách, đổi tên cột, filter, explode mảng.
- Khử trùng lặp và tổng hợp: count, approximate count distinct, mean, summary.
- Tham số tuning cơ bản rồi đo lại hiệu năng: `spark.sql.shuffle.partitions`, `spark.default.parallelism`, `spark.executor/driver.memory`, `spark.sql.autoBroadcastJoinThreshold`.
- Phân biệt và dựng đối tượng tầng Gold cho BI/analytics trong UC: materialized view, view, streaming table, table.
- Kiểm tra chất lượng dữ liệu và rule validate để dataset Silver/Gold tin cậy.

**4. Working with Lakeflow Jobs (16%)**
- Control flow: retry, task điều kiện (branching, looping).
- Cấu hình task phổ biến (notebook, SQL query, dashboard, pipeline) và phụ thuộc giữa chúng trên task graph dạng DAG.
- Lập lịch với các loại trigger: scheduled, file arrival, table update.
- Chọn trigger theo thời gian hay theo dữ liệu dựa trên thời điểm dữ liệu sẵn sàng và phụ thuộc pipeline.

**5. Implementing CI/CD (10%)**
- Quy trình code trong workspace UI: tạo/chuyển branch trong Databricks Git folders (trước là Databricks Repos), commit, push, tạo pull request.
- Cấu hình theo môi trường bằng variables và overrides của Declarative Automation Bundles (trước là Databricks Asset Bundles) khi promote cùng codebase qua dev, test, prod.
- Deploy bundle để đóng gói, cấu hình, promote Lakeflow Jobs, Lakeflow Declarative Pipelines và asset khác qua các môi trường.
- Dùng Databricks CLI để validate, deploy, quản lý bundle và asset trong CI/CD tự động.

**6. Troubleshooting, Monitoring, and Optimization (10%)**
- Xem xu hướng hiệu năng job qua run history của Lakeflow Jobs, so thời gian chạy hiện tại với baseline lịch sử.
- Theo dõi sức khoẻ pipeline trên Jobs UI: đọc trạng thái job, xem task graph DAG để tìm upstream blocker, theo dõi thời gian chạy và tỷ lệ lỗi.
- Nhận diện nút thắt hiệu năng (data skew, shuffling, disk spilling) qua metric cấp stage trong Spark UI.
- Tính năng Liquid Clustering và predictive optimization.
- Chẩn đoán lỗi khởi động cluster, xung đột thư viện, out-of-memory.

**7. Governance and Security (15%)**
- Phân biệt managed và external table trong UC; tạo, sửa, xoá, chuyển đổi qua lại.
- Cấu hình quyền bằng UI và SQL: `GRANT`, `REVOKE`, `DENY` cho principal (user, group, service principal) ở đúng cấp trong hệ phân cấp bảo mật.
- Column-level masking và row-level security để giới hạn dữ liệu theo nhóm người dùng.
- ABAC policy của Unity Catalog để quản lý tập trung row filtering và column masking cho dữ liệu nhạy cảm.

## Câu hỏi mẫu và đáp án   ^[databricks-de-associate-exam-guide-2026-08#s19-s30]

Câu hỏi mẫu minh hoạ mục tiêu đề thi đúng như guide phát biểu; guide nhấn mạnh cách chuẩn bị tốt nhất là ôn toàn bộ đề cương.

| # | Mục tiêu (phần) | Tình huống | Đáp án đúng | Vì sao (theo guide) |
| --- | --- | --- | --- | --- |
| 1 | Bottleneck trong Spark UI (6) | Job batch `groupBy` theo `customer_id` chạy lâu gấp đôi sau khi thêm nguồn mới; đa số task < 30 giây, một task > 10 phút; shuffle read Min/Median ~400 MB, Max > 5 GB; AQE đã bật mặc định | **D** — thêm salt key vào key aggregation để rải giá trị lệch ra nhiều task | Đây là key skew điển hình. AQE skew handling chỉ tối ưu skewed **join** (sort-merge/shuffle-hash), không áp dụng cho groupBy → loại B. Thêm executor (A) thì task khổng lồ vẫn chạy một mình; giảm `shuffle.partitions` (C) làm partition to hơn, skew nặng hơn. Salt xong cần một lượt thứ hai để gộp kết quả từng phần. |
| 2 | Thành phần lõi (1) | Cần lặp pipeline nhanh, rollback tin cậy sau ingest lỗi, audit trail cho tuân thủ, một nguồn sự thật cho AI và BI | **B** — Delta Lake ACID + time travel, quản trị bởi Unity Catalog | ACID + time travel cho rollback và lịch sử audit; UC quản lý quyền truy cập và lineage. Các lựa chọn khác (CSV trên DBFS, chỉ object storage, DataFrame trong bộ nhớ) dựa vào bản sao thủ công hoặc lưu trữ không được quản trị. |
| 3 | Pattern ingestion (2) | Pipeline đọc audit log Databricks từ S3 bucket của khách hàng; cần biết định dạng, độ trễ, có bị ghi đè không | **A** — JSON, thường dưới 15 phút sau khi bắt đầu giao, lần giao sau có thể ghi đè file cũ | Pipeline ingest phải chịu được việc file bị ghi đè, không được giả định file bất biến. |
| 4 | Chọn compute (1) | Nhiều analyst chạy SQL ad hoc cả ngày trên bảng Delta đã curate; cần hiệu năng, khởi động nhanh, nhiều người đồng thời, tránh scale quá lớn | **C** — serverless SQL warehouse bật autoscaling | Dành cho nhiều người dùng SQL tương tác đồng thời: khởi động nhanh, cô lập query, chỉ scale theo nhu cầu. Job cluster dành cho ETL lập lịch; cluster cố định hoặc single-node không cân được concurrency với chi phí. |
| 5 | Deploy bundle (5) | Cần cách module hoá để deploy, version, điều phối pipeline ETL, có CI/CD và lặp lại được | **D** — Declarative Automation Bundles định nghĩa resource và code, version trong Git, promote qua môi trường bằng CI/CD | Bundle khai báo job, pipeline, code thành cấu hình có version trong Git, cùng một định nghĩa được promote dev → test → prod. Các lựa chọn khác dựa vào kho artifact hoặc lịch sử revision notebook, không version được phần điều phối. |
| 6 | Databricks CLI với bundle (5) | Job trong bundle kết nối DB ngoài; mật khẩu không được hardcode trong `databricks.yml` hay notebook | **A** — khai báo biến trong khối `variables` của `databricks.yml`, truyền giá trị qua biến môi trường tiền tố `BUNDLE_VAR_` | Với `BUNDLE_VAR_<variable_name>`, CLI tự lấy giá trị từ môi trường (ví dụ GitHub Secrets) lúc deploy, secret không nằm trong source code hay file YAML. |
| 7 | Column masking / row-level security (7) | Chỉ group `finance_team` thấy đầy đủ cột `credit_card_number`, người khác thấy bản che | **C** — column masking function dùng `is_account_group_member('finance_team')` | Bảo mật chi tiết động: cùng một bảng, mỗi người query thấy dữ liệu nhạy cảm bị che hay không tuỳ nhóm. |
| 8 | Managed vs external table (7) | Đã convert external → managed, cần hoàn tác (runtime mới) | **A** — `ALTER TABLE ... UNSET MANAGED` | Rollback chính thức: cập nhật metadata trỏ về external location gốc; chỉ dùng được trong **14 ngày** sau khi convert. Dữ liệu ghi vào managed location sau convert được giữ; commit giữa convert và rollback time travel được theo version nhưng không theo timestamp. Databricks xoá dữ liệu ở managed location **7 ngày** sau rollback; streaming job phải khởi động lại. |
| 9 | Theo dõi job trên UI (6) | Task báo `Timed Out` sau 45 phút; có thể cần tới 60 phút vì dữ liệu tăng | **B** — ngưỡng thời lượng chạy task (timeout) | `Timed Out` nghĩa là vượt timeout cấu hình trên task (45 phút). Nâng lên trên 60 phút, có dư (ví dụ 90 phút). |
| 10 | Trigger (4) | Vendor đẩy file JSON nén vào cloud storage ngoài vào thời điểm không đoán được; job dùng Auto Loader + merge vào Delta; muốn xử lý ngay khi có file, không cần người theo dõi, không tốn compute lúc rảnh, không chạy khi không có dữ liệu mới | **B** — file arrival trigger trên storage của vendor | File arrival trigger theo dõi external location, chỉ chạy khi có file mới: tự động, độ trễ thấp, không tốn compute khi không đổi. |

Đủ bốn phương án của từng câu (nguyên văn tiếng Anh như guide; đáp án đúng ở bảng trên, guide chỉ giải thích lý do loại cho câu 1, 2, 4, 5):

| Câu | A | B | C | D |
| --- | --- | --- | --- | --- |
| 1 | Increase cluster size to add more executors so the slow task finishes faster | Rely on AQE skew-join handling to automatically split the oversized partition at runtime | Reduce spark.sql.shuffle.partitions to coalesce more work into fewer tasks | Add a salt key to the aggregation key so the skewed value is spread across multiple tasks |
| 2 | DBFS CSV storage with manual file versioning and nightly copies for rollback. | Delta Lake ACID transactions and time travel, governed by Unity Catalog for consistent access and lineage. | Cloud object storage only, with ad hoc SQL queries for recovery and governance. | Ephemeral in-memory DataFrames for audit trails and BI distribution. |
| 3 | Files are delivered as JSON with typical event logging under 15 minutes after delivery begins, and new deliveries can overwrite existing files | Files are delivered as CSV with sub-minute latency guarantees, and overwrites never occur once a file is written to preserve immutability | Files are delivered as Parquet with eventual consistency beyond 24 hours, and overwrites are disabled to simplify streaming ingestion | Files are delivered as JSON with delivery on a weekly batch cadence, and overwrites replace prior content completely without appending |
| 4 | A job cluster with autoscaling designed for scheduled ETL workflows | An all-purpose cluster configured with a fixed number of worker nodes | A serverless SQL warehouse with autoscaling enabled | A single-node cluster configured for lightweight development tasks |
| 5 | Use models in Unity Catalog to represent ETL jobs, where each model stores the pipeline code artifact and CI/CD promotes versions by updating model aliases tied to job tasks. | Package transformation logic as wheel libraries stored in Unity Catalog Volumes and bind them to Lakeflow Jobs tasks to ensure deterministic deployment across environments. | Package API logic inside a Volume-mounted notebook, and use Jobs API v2 to trigger the notebook, depending on notebook revision history to act as a versioning system. | Use Declarative Automation Bundles (DABs) to define resources and code assets, version them in Git, and promote deployments across environments through automated CI/CD actions. |
| 6 | Define a variable in the variables block of databricks.yml and provide its value via an environment variable prefixed with BUNDLE_VAR_ | Store the password in a plain text file named passwords.txt in the bundle root and include it in the deployment | Use the Databricks bundle encrypt command to obfuscate the string before committing to Git | Use a standard Spark configuration spark.conf.set("db_pass", "...") directly inside the notebook. |
| 7 | Create a separate Delta table for each user group with redacted values | Enable AWS IAM roles on the specific column within the Delta table properties | Apply a column masking function using the is_account_group_member('finance_team') logic | Set a DENY permission on the specific column for all users except the finance team |
| 8 | Run ALTER TABLE ... UNSET MANAGED to revert to external | Drop the managed table and recreate it as external using the original LOCATION, since rollback is not supported | Run ALTER TABLE ... SET EXTERNAL to change the table type back without moving data | Restore the table from the Delta time travel history using RESTORE TABLE ... TO VERSION AS OF |
| 9 | The dependency condition on the upstream task | The threshold for task run duration | The maximum concurrent runs setting on the job | The cluster auto-termination setting on the compute resource |
| 10 | Scheduled trigger every 5 minutes to poll for new export files | File arrival trigger on the vendor's external storage location | Continuous trigger to keep the job always running | Manual trigger started by an operator whenever a vendor upload notification arrives |

## Liên kết
- [[#Câu hỏi mẫu và đáp án]] **EXAMPLE_OF** → [[#Đề cương 7 phần]] — mỗi câu mẫu gắn với một mục tiêu trong đề cương
- [[#Chuẩn bị]] **PREREQUISITE_OF** → [[#Thông tin kỳ thi]] — khoá học và thực hành được khuyến nghị trước khi thi

## Key Takeaways
- 45 câu tính điểm (+ tối đa 10 câu không tính), 90 phút, USD 200, hiệu lực 2 năm, không cần điều kiện tiên quyết nhưng nên có 6 tháng thực hành.
- Hai phần nặng nhất: Transformation and Modeling (22%) và Ingestion and Loading (21%); tiếp theo Lakeflow Jobs (16%) và Governance and Security (15%).
- Đề dùng tên mới: Lakeflow Jobs, Lakeflow Connect, Declarative Automation Bundles (trước là Databricks Asset Bundles), Git folders (trước là Repos).
- Guide khuyên học theo tài liệu chính thức để tránh tính năng deprecated, và dùng AI Prep Guide + Databricks Free Edition để thực hành.

## Liên quan
- [[khoa-hoc-data-engineering-with-databricks]] — nội dung chi tiết khoá có giảng viên mà guide khuyến nghị (4 module, outline, điều kiện đầu vào)
- [[data-engineering-fundamentals/databricks-data-governance-guide]] — nền tảng governance trên Databricks/Unity Catalog, khớp với phần 7 của đề
- [[data-engineering-fundamentals/databricks-dataops-guide]] — DataOps trên Databricks, gần với phần CI/CD và monitoring của đề

## Nguồn
- [[databricks-de-associate-exam-guide-2026-08]] (silver) — PDF `Databricks-Certified-Data-Engineer-Associate-Exam-Guide-August-2026.pdf`
