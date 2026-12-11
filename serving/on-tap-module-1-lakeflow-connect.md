---
question: "Lý thuyết và checkpoint tự kiểm của Module 1 (Data Ingestion with Lakeflow Connect) trong khoá Data Engineering with Databricks là gì?"
asked: 2026-12-03
refreshed: 2026-12-03
topics: [de-learning-resources, databricks-docs]
based_on:
  - de-learning-resources/khoa-hoc-data-engineering-with-databricks#Module 1 — Data Ingestion with Lakeflow Connect  (2026-11-30)
  - de-learning-resources/khoa-hoc-data-engineering-with-databricks#Điều kiện đầu vào  (2026-11-30)
  - de-learning-resources/databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án  (2026-12-02)
  - databricks-docs/dbx-what-is-lakeflow-connect#Layers of the ETL stack  (2026-12-03)
  - databricks-docs/dbx-what-is-lakeflow-connect#Ingestion partners  (2026-12-03)
  - databricks-docs/dbx-what-is-lakeflow-connect#Ingestion alternatives  (2026-12-03)
  - databricks-docs/dbx-batch-vs-streaming-data-processing-in-databricks#Batch vs. streaming  (2026-11-30)
  - databricks-docs/dbx-batch-vs-streaming-data-processing-in-databricks#Recommendations  (2026-11-30)
  - databricks-docs/dbx-copy-into#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-copy-into#Invoke COPY INTO concurrently  (2026-11-30)
  - databricks-docs/dbx-common-data-loading-patterns-using-copy-into#Create target tables for COPY INTO  (2026-11-30)
  - databricks-docs/dbx-what-is-auto-loader#How does Auto Loader work?  (2026-11-30)
  - databricks-docs/dbx-what-is-auto-loader#How does Auto Loader track ingestion progress?  (2026-11-30)
  - databricks-docs/dbx-what-is-auto-loader#Configure Auto Loader file detection modes  (2026-11-30)
  - databricks-docs/dbx-what-is-auto-loader#Handle out-of-order data  (2026-11-30)
  - databricks-docs/dbx-ingest-data-from-cloud-object-storage#When to use COPY INTO and when to use Auto Loader  (2026-11-30)
  - databricks-docs/dbx-create-streaming-table  (2026-11-30)
  - databricks-docs/dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Step 3: Configure Auto Loader to ingest data to Delta Lake  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema inference work?  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema evolution work?  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#What is the rescued data column?  (2026-11-30)
  - databricks-docs/dbx-read-and-write-json-files#Read multi-line JSON files  (2026-11-30)
  - databricks-docs/dbx-transform-complex-data-types#Explode nested elements from a map or array  (2026-11-30)
  - databricks-docs/dbx-ingest-data-as-semi-structured-variant-type#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-ingest-data-from-databases-and-saas-applications#Giới thiệu  (2026-12-03)
  - databricks-docs/dbx-ingest-data-from-databases-and-saas-applications#Choose CDC or query-based ingestion  (2026-12-03)
  - databricks-docs/dbx-lakeflow-connect-connector-concepts#Orchestration  (2026-12-03)
  - databricks-docs/dbx-lakeflow-connect-connector-concepts#Incremental ingestion  (2026-12-03)
  - databricks-docs/dbx-lakeflow-connect-connector-concepts#Failure recovery  (2026-12-03)
---

# Lý thuyết và checkpoint Module 1 — Data Ingestion with Lakeflow Connect

Module 1 (4 giờ) dạy cách đưa dữ liệu vào Databricks bằng Lakeflow Connect qua 5 phần: nền tảng (connector, batch/streaming, Medallion) → ingest từ cloud storage (CTAS, `COPY INTO`, Auto Loader, cột metadata) → rescued data và JSON → managed connector cho dữ liệu doanh nghiệp → `MERGE INTO` / Marketplace. Bài khoá học trong gold chỉ có outline; lý thuyết dưới đây lấy từ các bài docs chính thức trong `databricks-docs`. Mỗi phần kết thúc bằng checkpoint tự kiểm (đáp án ngay sau câu hỏi).

**Đầu vào cần có:** Workspace, Spark, Delta Lake, Medallion, Unity Catalog; batch/streaming/incremental, ETL; Parquet/CSV/JSON/TXT; SQL + Python; chạy notebook.

**Outline:** Data Engineering in Databricks · Exploring the Lab Environment · Data Ingestion from Cloud Storage · Demo CTAS và COPY INTO · Demo streaming table SQL với Auto Loader · Appending Metadata Columns on Ingest · Working with the Rescued Data Column · Demo CSV + rescued data · **Lab** bronze từ CSV · Ingesting Semi-Structured Data: JSON · **Lab** bronze từ JSON · Ingesting Enterprise Data Overview · Demo enterprise ingest · Additional Features / Ingesting into Existing Delta Tables · Demo BONUS: MERGE INTO.

---

## Phần 1 — Nền tảng

**Hai cách dùng Lakeflow Connect:**

| Cách                                  | Đặc điểm                                                                                                                                            |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Managed connector** (fully-managed) | Connector dựng sẵn, có UI/API; tự lo xác thực theo nguồn, CDC, edge case, bảo trì API lâu dài, retry, schema evolution. Xây trên Lakeflow pipelines |
| **Custom / SQL & Spark API**          | Lakeflow pipelines hoặc Structured Streaming cho cloud object storage và message bus (Auto Loader, `COPY INTO`) — nhiều tuỳ biến hơn                |

- Databricks khuyên **bắt đầu ở tầng được quản lý nhiều nhất**; chỉ xuống tầng dưới khi không đáp ứng (ví dụ không hỗ trợ nguồn).
- Không muốn sao chép dữ liệu: **Lakehouse Federation** (truy vấn tại chỗ) hoặc **OpenSharing**.

**Batch, incremental batch, streaming:**
- **Batch**: engine không theo dõi phần đã xử lý; mỗi lần xử lý toàn bộ dữ liệu có. Logic đơn giản, kết quả luôn đúng; kém hiệu quả, độ trễ từ giờ tới phút.
- **Incremental batch**: batch nhưng chỉ xử lý phần mới (ví dụ partition mới) — bạn phải **tự** theo dõi phần đã xử lý.
- **Streaming**: engine theo dõi bằng **checkpoint**, chỉ xử lý dữ liệu mới. Hiệu quả, nhanh; phức tạp khi có xử lý stateful (join, aggregation, dedup) và dữ liệu đến trễ / sai thứ tự.

| Tầng Medallion | Khuyến nghị |
| --- | --- |
| Bronze (ingest, append không trạng thái, dữ liệu lớn) | **Streaming** |
| Silver (lọc + join/aggregation/dedup) | Batch (incremental refresh của materialized view); streaming khi hiệu quả/độ trễ quan trọng hơn độ chính xác |
| Gold (tổng hợp cuối) | Batch (incremental refresh) |

> [!question] Checkpoint 1
> 1. Managed connector khác SQL/Spark API ở đâu, nên bắt đầu với cái nào? → Managed tự lo xác thực, CDC, retry, schema evolution; bắt đầu ở tầng managed nhất.
> 2. Incremental batch khác streaming ở đâu? → Incremental batch phải tự theo dõi phần đã xử lý; streaming tự theo dõi bằng checkpoint.
> 3. Vì sao bronze nên dùng streaming? → Ingest bronze là append không trạng thái: hưởng lợi streaming mà không dính phức tạp stateful.
> 4. (Câu mẫu exam guide) Cần rollback sau ingest lỗi, audit trail, một nguồn sự thật cho AI/BI → chọn gì? → Delta Lake (ACID + time travel) quản trị bởi Unity Catalog.

---

## Phần 2 — Ingest từ cloud object storage

**COPY INTO**
- Nạp file vào **Delta table phải có sẵn**. Retryable, **idempotent**: file đã nạp bị bỏ qua, kể cả khi file đã bị sửa sau đó.
- Chạy trong Databricks SQL, notebook, Lakeflow Jobs.
- Chạy song song được nếu mỗi lệnh nạp **tập file khác nhau** (trùng → xung đột transaction). Không chạy song song để tăng tốc: một lệnh nhiều file thường nhanh hơn.

```sql
COPY INTO target_table
  FROM 's3://...'
  FILEFORMAT = JSON
  [FILES = (...) | PATTERN = '...']
  [FORMAT_OPTIONS (...)] [COPY_OPTIONS (...)]
```

**Auto Loader** (Structured Streaming source `cloudFiles`)
- Tự xử lý file mới khi đến (tuỳ chọn xử lý cả file có sẵn); tới hàng triệu file/giờ, backfill hàng tỷ file.
- Định dạng: JSON, CSV, XML, Parquet, Avro, ORC, Text, BinaryFile.
- Metadata file đã thấy lưu trong RocksDB ở **checkpoint location** → **exactly-once**, chạy tiếp sau lỗi.
- Hai chế độ phát hiện file: **directory listing** (mặc định) và **file notification** (được khuyên cho đa số workload).
- **Không đảm bảo thứ tự** file.
- Trong Lakeflow pipelines không cần khai schema hay checkpoint location.

```sql
CREATE OR REFRESH STREAMING TABLE raw_data
AS SELECT * FROM STREAM read_files('s3://bucket/path');
```

| Tiêu chí | Chọn |
| --- | --- |
| Hàng nghìn file theo thời gian | `COPY INTO` |
| Hàng triệu file trở lên | **Auto Loader** (ít thao tác dò file, rẻ hơn khi lớn) |
| Schema đổi thường xuyên | **Auto Loader** |
| Nạp lại một tập file chọn lọc | `COPY INTO` (chạy được song song với stream Auto Loader) |

**Cột metadata khi ingest** (ví dụ trong tutorial): `col("_metadata.file_path").alias("source_file")` và `current_timestamp().alias("processing_time")`.

> [!question] Checkpoint 2
> 1. Chạy `COPY INTO` hai lần trên cùng thư mục? → File đã nạp bị bỏ qua (idempotent), kể cả file đã sửa.
> 2. `COPY INTO` có tự tạo bảng đích? → Không, bảng Delta phải có sẵn.
> 3. Auto Loader nhớ file đã xử lý ở đâu? → RocksDB tại checkpoint location (exactly-once).
> 4. Hai chế độ phát hiện file; mặc định và khuyên dùng? → Directory listing (mặc định); file notification (khuyên).
> 5. 5 triệu file, schema hay đổi → dùng gì? → Auto Loader.

---

## Phần 3 — Rescued data column và JSON

**Schema inference (Auto Loader):** lấy mẫu **50 GB hoặc 1000 file đầu**, tuỳ giới hạn nào chạm trước; lưu schema ở `_schemas` trong `cloudFiles.schemaLocation`. JSON/CSV/XML → **mọi cột là string** (bật `cloudFiles.inferColumnTypes = true` để suy kiểu); Parquet/Avro → kiểu trong file, khác kiểu giữa các file thì lấy kiểu rộng nhất.

**Schema evolution** (`cloudFiles.schemaEvolutionMode`):

| Mode | Khi gặp cột mới |
| --- | --- |
| `addNewColumns` (mặc định khi không khai schema) | Stream dừng với `UnknownFieldException` sau khi cập nhật schema; restart thì đọc tiếp với schema mới |
| `addNewColumnsWithTypeWidening` | Như trên + tự nới kiểu (int → long); đổi kiểu không hỗ trợ vào rescued |
| `rescue` | Không đổi schema, không dừng; cột mới vào rescued |
| `failOnNewColumns` | Dừng, không tự restart tới khi sửa schema / bỏ file |
| `none` (mặc định khi có khai schema) | Bỏ qua cột mới; không rescue trừ khi đặt `rescuedDataColumn` |

Databricks khuyên chạy stream bằng **Lakeflow Jobs** để tự restart sau khi schema đổi.

**`_rescued_data`:** giữ dữ liệu không parse được vì **thiếu cột trong schema, sai kiểu, sai hoa thường**; là JSON blob chứa các cột bị rescue + đường dẫn file nguồn. Khi có rescued column, `DROPMALFORMED` / `FAILFAST` không bỏ/lỗi vì sai kiểu; chỉ bản ghi hỏng (JSON/CSV không đủ, sai định dạng) mới lỗi hoặc vào `badRecordsPath`.

**JSON:** file nhiều dòng dùng `multiLine => true`; trường lồng truy cập bằng `col.field`, lấy hết bằng `col.*`; `explode()` tách mảng thành dòng (map → cặp key/value); có thể ingest dưới kiểu **VARIANT**.

> [!question] Checkpoint 3
> 1. Auto Loader đọc CSV không khai schema → kiểu cột? → String (bật `inferColumnTypes` để suy kiểu).
> 2. Gặp cột mới ở mode mặc định? → Dừng với `UnknownFieldException` sau khi cập nhật schema; restart là chạy tiếp.
> 3. Ba lý do dữ liệu vào `_rescued_data`? → Thiếu cột, sai kiểu, sai hoa thường.
> 4. Muốn stream không bao giờ dừng vì schema? → `rescue`.
> 5. Mảng `items` thành mỗi item một dòng? → `explode(items)`.

---

## Phần 4 — Managed connector cho dữ liệu doanh nghiệp

- Thành phần: **connection** (securable của UC; người có `USE CONNECTION` dựng pipeline mà không thấy credential) + **ingestion pipeline** (mặc định serverless) + **bảng đích** (streaming table).
- **CDC database connector** (MySQL, PostgreSQL, SQL Server, Oracle) thêm **ingestion gateway** (chạy liên tục trên classic compute trong VPC/VNet; tốn tiền cả khi pipeline rảnh) và **staging storage** (UC volume, xoá sau 30 ngày).

| | Query-based | CDC |
| --- | --- | --- |
| Gateway / staging | Không | Có |
| Lịch sử thay đổi | Trạng thái mới nhất lúc truy vấn | Có thay đổi trung gian |
| Tải lên nguồn | Truy vấn thẳng bảng nguồn | Đọc change log |
| Chọn khi | Nguồn không hỗ trợ CDC / chấp nhận tải thêm | Nguồn hỗ trợ CDC, cần dữ liệu tươi |

- **Incremental:** lần đầu lấy hết, sau đó chỉ phần thay đổi (Salesforce dùng cursor column).
- **Orchestration:** mỗi lịch tự tạo một **job**, pipeline là một task; gateway chạy job riêng dạng continuous task.
- **Lỗi:** tự retry với exponential backoff; lỗi cần người (credential hết hạn) thì lưu vị trí cursor để chạy tiếp.
- **Partner Connect:** UI đơn giản hoá việc nối công cụ đối tác vào dữ liệu lakehouse.

> [!question] Checkpoint 4
> 1. Hai thành phần chỉ CDC connector có? → Ingestion gateway, staging storage.
> 2. Gateway chạy compute gì, tốn tiền lúc rảnh không? → Classic compute; có.
> 3. Nguồn không bật được CDC? → Query-based connector.
> 4. Vì sao tạo pipeline không cần biết mật khẩu nguồn? → Connection của UC + quyền `USE CONNECTION`.

---

## Phần 5 — MERGE INTO, Marketplace

> [!note] Gold chưa có
> Gold không có bài giải thích `MERGE INTO`, Databricks Marketplace, cú pháp CTAS, danh sách đủ các trường của `_metadata`, hay trang Medallion architecture riêng — các mục này chỉ có trong outline khoá. Cần clip vào bronze các trang docs *MERGE INTO*, *File metadata column*, *Medallion architecture*, *Databricks Marketplace*.

Lab của module (bronze từ CSV, bronze từ JSON): làm sau khi trả lời trơn Checkpoint 2 và 3.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Module 1 trả lời câu hỏi: làm sao đưa dữ liệu từ file, database và phần mềm doanh nghiệp vào nền tảng dữ liệu một cách tự động, không nạp trùng, không mất dữ liệu khi định dạng nguồn thay đổi.

### Từ điển thuật ngữ
| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Ingest | Đưa dữ liệu từ hệ thống nguồn vào Databricks |
| Connector | "Ống nối" có sẵn tới một nguồn (Salesforce, SQL Server…) |
| Bronze / Silver / Gold | Ba tầng dữ liệu: thô → đã làm sạch → đã tổng hợp để dùng |
| Batch / Streaming | Xử lý theo đợt toàn bộ / chỉ xử lý phần mới đến |
| Idempotent | Chạy lại nhiều lần vẫn ra cùng kết quả, không nạp trùng |
| Checkpoint | Nơi ghi "đã xử lý tới đâu" để chạy tiếp không trùng không sót |
| Schema | Danh sách cột và kiểu dữ liệu của bảng |
| Rescued data | Ngăn chứa dữ liệu không khớp schema, giữ lại thay vì vứt bỏ |
| CDC | Chỉ lấy phần dữ liệu đã thay đổi ở database nguồn |

### Từng bước bằng lời thường
1. **Chọn cách nạp**: ưu tiên ống nối dựng sẵn vì nó tự lo đăng nhập, thử lại và thay đổi cấu trúc; chỉ tự viết khi nguồn không được hỗ trợ.
2. **Nạp file từ kho lưu trữ đám mây**: ít file thì dùng lệnh nạp một lần không trùng (`COPY INTO`); file nhiều và liên tục thì dùng công cụ tự phát hiện file mới (Auto Loader), công cụ này ghi lại file nào đã nạp để không nạp hai lần.
3. **Khi cấu trúc nguồn thay đổi**: hệ thống có thể dừng để cập nhật cấu trúc rồi chạy lại, hoặc gom phần lạ vào một cột "cứu hộ" để không mất dữ liệu.
4. **Nạp từ database và phần mềm doanh nghiệp**: ống nối quản lý lưu mật khẩu tập trung, lần đầu lấy hết, sau đó chỉ lấy phần thay đổi; với database hỗ trợ ghi nhận thay đổi thì có một bộ phận chạy liên tục để bắt thay đổi.

## Dựa trên
- [[de-learning-resources/khoa-hoc-data-engineering-with-databricks#Module 1 — Data Ingestion with Lakeflow Connect]] — nội dung và outline module
- [[de-learning-resources/khoa-hoc-data-engineering-with-databricks#Điều kiện đầu vào]] — yêu cầu đầu vào
- [[de-learning-resources/databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án]] — câu mẫu Delta Lake ACID + time travel
- [[databricks-docs/dbx-what-is-lakeflow-connect#Layers of the ETL stack]] — managed vs custom, bắt đầu tầng managed
- [[databricks-docs/dbx-what-is-lakeflow-connect#Ingestion partners]] — Partner Connect
- [[databricks-docs/dbx-what-is-lakeflow-connect#Ingestion alternatives]] — Lakehouse Federation, OpenSharing
- [[databricks-docs/dbx-batch-vs-streaming-data-processing-in-databricks#Batch vs. streaming]] — batch / incremental / streaming
- [[databricks-docs/dbx-batch-vs-streaming-data-processing-in-databricks#Recommendations]] — khuyến nghị theo tầng Medallion
- [[databricks-docs/dbx-copy-into#Giới thiệu]] — COPY INTO idempotent
- [[databricks-docs/dbx-copy-into#Invoke COPY INTO concurrently]] — chạy song song
- [[databricks-docs/dbx-common-data-loading-patterns-using-copy-into#Create target tables for COPY INTO]] — bảng đích phải có sẵn
- [[databricks-docs/dbx-what-is-auto-loader#How does Auto Loader work?]] — cloudFiles, quy mô
- [[databricks-docs/dbx-what-is-auto-loader#How does Auto Loader track ingestion progress?]] — RocksDB, checkpoint, exactly-once
- [[databricks-docs/dbx-what-is-auto-loader#Configure Auto Loader file detection modes]] — directory listing vs file notification
- [[databricks-docs/dbx-what-is-auto-loader#Handle out-of-order data]] — không đảm bảo thứ tự
- [[databricks-docs/dbx-ingest-data-from-cloud-object-storage#When to use COPY INTO and when to use Auto Loader]] — bảng chọn
- [[databricks-docs/dbx-create-streaming-table]] — streaming table với `read_files`
- [[databricks-docs/dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Step 3: Configure Auto Loader to ingest data to Delta Lake]] — cột `_metadata.file_path`
- [[databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema inference work?]] — lấy mẫu, kiểu string
- [[databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema evolution work?]] — 5 mode
- [[databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#What is the rescued data column?]] — `_rescued_data`
- [[databricks-docs/dbx-read-and-write-json-files#Read multi-line JSON files]] — multiLine
- [[databricks-docs/dbx-transform-complex-data-types#Explode nested elements from a map or array]] — explode, flatten
- [[databricks-docs/dbx-ingest-data-as-semi-structured-variant-type#Giới thiệu]] — VARIANT
- [[databricks-docs/dbx-ingest-data-from-databases-and-saas-applications#Giới thiệu]] — connection, pipeline, gateway, staging
- [[databricks-docs/dbx-ingest-data-from-databases-and-saas-applications#Choose CDC or query-based ingestion]] — bảng CDC vs query-based
- [[databricks-docs/dbx-lakeflow-connect-connector-concepts#Orchestration]] — job tự tạo theo lịch
- [[databricks-docs/dbx-lakeflow-connect-connector-concepts#Incremental ingestion]] — lần đầu full, sau incremental
- [[databricks-docs/dbx-lakeflow-connect-connector-concepts#Failure recovery]] — retry, lưu cursor

## Câu hỏi liên quan
- [[kho-khan-ingest-du-lieu-tu-api]] — khó khăn khi ingest từ API, managed connector là một cách xử lý
