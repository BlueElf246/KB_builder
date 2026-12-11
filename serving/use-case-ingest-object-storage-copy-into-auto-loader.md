---
question: "Use-case: ingest file CSV từ cloud object storage (volume) vào Databricks bằng COPY INTO, Auto Loader và streaming table — dữ liệu nguồn là gì, chạy incremental, khử trùng, đặt tên file, lên lịch và vận hành thế nào?"
asked: 2026-12-04
topics: [databricks-docs, data-engineering-fundamentals, de-learning-resources]
based_on:
  - data-engineering-fundamentals/storage-raw-ingredients-and-systems#Object storage  (2026-12-02)
  - data-engineering-fundamentals/storage-raw-ingredients-and-systems#Object lookup  (2026-12-02)
  - data-engineering-fundamentals/storage-raw-ingredients-and-systems#Caching và cache hierarchy  (2026-12-02)
  - data-engineering-fundamentals/storage-abstractions-and-trends#Data lakehouse  (2026-12-10)
  - data-engineering-fundamentals/storage-abstractions-and-trends#Colocation vs separation of compute and storage  (2026-12-10)
  - data-engineering-fundamentals/source-systems-main-ideas#Files và unstructured data  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#Application databases (OLTP)  (2026-12-11)
  - data-engineering-fundamentals/ingestion-considerations#Payload: kind, shape, size  (2026-12-02)
  - data-engineering-fundamentals/ingestion-considerations#Snapshot/differential và file-based export  (2026-12-02)
  - data-engineering-fundamentals/ways-to-ingest-data#Object storage và EDI  (2026-12-09)
  - data-engineering-fundamentals/ways-to-ingest-data#Database file export và các vấn đề với file format  (2026-12-09)
  - data-engineering-fundamentals/serialization-compression-network#Row-based serialization: CSV, XML, JSON/JSONL, Avro  (2026-12-10)
  - data-engineering-fundamentals/databricks-dataops-guide#Ingestion và transformation  (2026-11-27)
  - data-engineering-fundamentals/databricks-dataops-guide#Best practice: pipeline idempotent và runbook  (2026-11-27)
  - databricks-docs/dbx-ingest-data-from-cloud-object-storage#When to use COPY INTO and when to use Auto Loader  (2026-11-30)
  - databricks-docs/dbx-copy-into#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-copy-into#Parameters  (2026-11-30)
  - databricks-docs/dbx-copy-into#Invoke COPY INTO concurrently  (2026-11-30)
  - databricks-docs/dbx-copy-into#Access file metadata  (2026-11-30)
  - databricks-docs/dbx-common-data-loading-patterns-using-copy-into#Load CSV files using COPY INTO  (2026-11-30)
  - databricks-docs/dbx-common-data-loading-patterns-using-copy-into#Infer and evolve CSV schema  (2026-11-30)
  - databricks-docs/dbx-common-data-loading-patterns-using-copy-into#Ignore corrupt files while loading data  (2026-11-30)
  - databricks-docs/dbx-get-started-using-copy-into-to-load-data#Load data into a schemaless Delta Lake table  (2026-11-30)
  - databricks-docs/dbx-get-started-using-copy-into-to-load-data#Clean up metadata files  (2026-11-30)
  - databricks-docs/dbx-load-data-using-copy-into-with-unity-catalog-volumes-or-external-locations#Load data from a volume  (2026-11-30)
  - databricks-docs/dbx-what-is-auto-loader#How does Auto Loader work?  (2026-11-30)
  - databricks-docs/dbx-what-is-auto-loader#Supported Auto Loader sources  (2026-11-30)
  - databricks-docs/dbx-what-is-auto-loader#How does Auto Loader track ingestion progress?  (2026-11-30)
  - databricks-docs/dbx-what-is-auto-loader#Handle out-of-order data  (2026-11-30)
  - databricks-docs/dbx-using-auto-loader-with-unity-catalog#Specify locations for Auto Loader resources for Unity Catalog  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Choose the right scheduling and trigger type  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Choose the right file discovery mode  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Annotate data with source file metadata  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Optimize cost and performance  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Checkpoint management  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema inference work?  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema evolution work?  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#What is the rescued data column?  (2026-11-30)
  - databricks-docs/dbx-compare-auto-loader-file-detection-modes#Cloud storage supported by modes  (2026-11-30)
  - databricks-docs/dbx-configure-auto-loader-streams-in-directory-listing-mode#How does directory listing mode work?  (2026-11-30)
  - databricks-docs/dbx-configure-auto-loader-streams-in-directory-listing-mode#Lexical ordering of files  (2026-11-30)
  - databricks-docs/dbx-configure-auto-loader-streams-in-file-notification-mode#Limitations on Auto Loader with file events  (2026-11-30)
  - databricks-docs/dbx-tutorial-build-an-etl-pipeline-with-apache-spark-on-the-databricks-platform#Step 3: Configure Auto Loader to ingest data to Delta Lake  (2026-11-30)
  - databricks-docs/dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Step 1: Define variables and load CSV file  (2026-12-03)
  - databricks-docs/dbx-create-streaming-table#Parameters  (2026-11-30)
  - databricks-docs/dbx-create-streaming-table#Required permissions  (2026-11-30)
  - databricks-docs/dbx-create-streaming-table#Differences between streaming tables and other tables  (2026-11-30)
  - databricks-docs/dbx-create-streaming-table#Limitations  (2026-11-30)
  - databricks-docs/dbx-streaming-tables#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-streaming-tables#Streaming table limitations  (2026-11-30)
  - databricks-docs/dbx-automate-jobs-with-schedules-and-triggers#Job schedules and triggers  (2026-11-30)
  - databricks-docs/dbx-run-jobs-on-a-schedule#Add a job schedule  (2026-11-30)
  - databricks-docs/dbx-trigger-jobs-when-new-files-arrive#Control how often runs are triggered  (2026-11-30)
  - databricks-docs/dbx-trigger-jobs-when-new-files-arrive#Limitations  (2026-11-30)
  - databricks-docs/dbx-pipeline-task-for-jobs#Run a pipeline continuously with a continuous job  (2026-11-30)
  - databricks-docs/dbx-monitor-pipelines-in-the-ui#Add email notifications for pipeline events  (2026-11-30)
  - databricks-docs/dbx-monitor-pipelines-in-the-ui#Debug a failed pipeline update  (2026-11-30)
  - databricks-docs/dbx-dropduplicates#Notes  (2026-11-30)
  - databricks-docs/dbx-tutorial-create-and-manage-delta-lake-tables#Upsert to a table  (2026-11-30)
  - databricks-docs/dbx-create-or-modify-a-table-using-file-upload#Format options  (2026-11-30)
  - databricks-docs/dbx-update-table-schemas-with-schema-evolution#Rename columns  (2026-11-30)
  - databricks-docs/dbx-predictive-optimization-for-unity-catalog-managed-tables#Giới thiệu  (2026-11-30)
  - de-learning-resources/databricks-de-associate-exam-guide#Câu hỏi mẫu và đáp án  (2026-12-02)
data_snapshot: "Bảng thật của user: prod.dev_bronze.gold_checks, nguồn /Volumes/prod/dev_bronze/source_data (CSV), lỗi DELTA_INVALID_CHARACTERS_IN_COLUMN_NAMES ở cột `dung_khong (Y/N/sửa)`; user quan sát TRUNCATE + COPY INTO không nạp lại. 2026-12-04."
web_sources_not_in_gold:
  - https://kb.databricks.com/dbsql/copy-into-not-loading-new-data-to-destination-table
  - https://community.databricks.com/t5/machine-learning/how-is-idempotency-ensured-for-copy-into-command/td-p/19795
  - https://community.databricks.com/t5/data-engineering/copy-into-generating-duplicate-rows-in-delta-table/td-p/18189
  - https://community.databricks.com/t5/data-engineering/ingesting-files-same-file-name-modified-content/td-p/66361
  - https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/faq
  - https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/options
  - "https://docs.databricks.com/aws/en/tables/features/column-mapping (đã clip vào bronze 2026-12-04, chưa compile)"
---

# Use-case: ingest CSV từ object storage vào Databricks (COPY INTO · Auto Loader · streaming table)

**Kết quả:** với file CSV thả vào volume `/Volumes/prod/dev_bronze/source_data`, cả ba cách đều chạy **incremental** — file đã nạp bị bỏ qua. Nguyên tắc vận hành rút ra: **mỗi đợt dữ liệu là một file mới (không ghi đè), bronze nhận cả bản trùng kèm cột truy vết, silver khử trùng theo khoá `head, relation, tail` giữ bản mới nhất.**

> [!note] Ký hiệu nguồn
> Không đánh dấu = từ gold. 🌐 = docs/KB/Community Databricks trên web, chưa có trong gold. 🔎 = quan sát trên workspace của user.

## 1. Dữ liệu nguồn trên object storage là gì, vì sao không để trong DB

| Nhóm | Ví dụ |
| --- | --- |
| Export dạng bảng | CSV, Parquet, Avro, ORC — database / warehouse xuất ra (file-based export, nguồn chủ động "push") |
| Semi-structured | JSON, JSONL, XML từ API, app, log (vd. audit log Databricks giao vào S3 dạng JSON) |
| Unstructured | text, ảnh, video, audio cho ML |

- Object là **immutable**: không append, không sửa tại chỗ — muốn đổi phải ghi lại cả object → dữ liệu nguồn là **dòng file mới đổ vào liên tục**.
- Vì sao object storage chứ không phải DB: DB giao dịch (OLTP) giỏi đọc/ghi từng dòng < 1 ms nhưng **kém với analytics lớn** và chạy analytics trên OLTP tranh tài nguyên production; object storage rẻ (~$0,02/GB/tháng), gần như vô hạn, mọi loại file, đọc/ghi song song khối lớn, **tách compute khỏi storage**, multi-AZ. Đổi lại latency ~100 ms, list theo prefix tốn kém, không có update nhỏ — lakehouse (Delta) bù phần bảng/update.
- CSV "nonstandard": delimiter/quote/escape không thống nhất, không mang schema → phải cấu hình ở đích; autodetect không hợp production.

## 2. Ba cách ingest và khi nào dùng

| | COPY INTO | Auto Loader (notebook) | Streaming table (SQL) |
| --- | --- | --- | --- |
| Quy mô | ~nghìn file | triệu file | như Auto Loader (bên dưới là Auto Loader) |
| Vết file đã nạp | ẩn, gắn với **bảng đích** | RocksDB trong `checkpointLocation` **bạn chọn** | Databricks tự quản |
| Cột mới | `mergeSchema` | `addNewColumns`: dừng `UnknownFieldException` rồi chạy lại | tự quản (xem §8) |
| Dữ liệu lệch | `ignoreCorruptFiles` | `_rescued_data` | `_rescued_data` |
| Nạp lại vài file | dễ: `force` + `FILES` | khó | `REFRESH ... FULL` (toàn bộ) |
| Lên lịch | Job (SQL task) | Job (Notebook task) | `SCHEDULE` ngay trong câu SQL |

## 3. COPY INTO — những điều đã xác minh

```sql
COPY INTO prod.dev_bronze.gold_checks
FROM (
  SELECT * EXCEPT (`dung_khong (Y/N/sửa)`),
         `dung_khong (Y/N/sửa)` AS dung_khong,
         _metadata.file_path    AS source_file,
         current_timestamp()    AS processing_time
  FROM '/Volumes/prod/dev_bronze/source_data'
)
FILEFORMAT = CSV
PATTERN = '*.csv'
FORMAT_OPTIONS ('header'='true', 'inferSchema'='true', 'mergeSchema'='true', 'ignoreCorruptFiles'='true')
COPY_OPTIONS ('mergeSchema'='true');
```

- **FROM là thư mục**; mọi file trong đó phải đúng `FILEFORMAT`. Lọc bằng `FILES = (...)` (≤ 1000) hoặc `PATTERN` (glob), không dùng cùng lúc.
- **Header/delimiter**: `'header'='true'` lấy tên cột; không header → cột `_c0, _c1…` (đổi tên/ép kiểu bằng SELECT, hoặc `BY POSITION`); `'delimiter'='|'` (mặc định dấu phẩy); không `inferSchema` → mọi cột STRING. Thử trước bằng `VALIDATE ALL`.
- **Incremental**: file đã nạp bị bỏ qua — **kể cả khi file bị sửa** sau đó. Phần `SELECT` không ảnh hưởng tính idempotent.
- **Cột truy vết không tự có**: `SELECT * FROM gold_checks` chỉ thấy cột của CSV; phải tự thêm `_metadata.file_path`/`current_timestamp()` (gold chỉ có ví dụ `_metadata` cho Auto Loader — kiểm bằng `VALIDATE`). Dòng đã nạp trước đó không được điền lại.
- **Vết nạp lưu ở đâu**: gold chỉ ghi COPY INTO tạo metadata file, dọn bằng `VACUUM` (DBR 15.2+). 🌐 Nhân viên Databricks trên Community: COPY INTO dùng **RocksDB lưu trong thư mục `_delta_log` của bảng đích**.
- **TRUNCATE rồi chạy lại không nạp gì** (🔎 user gặp): 🌐 KB Databricks — file đã nạp vẫn bị bỏ qua kể cả khi đã xoá hết dòng của bảng. Cách nạp lại: chạy một lần với `COPY_OPTIONS ('force'='true')` khi bảng đang rỗng, rồi **bỏ `force`** ở job định kỳ (để nguyên sẽ trùng mọi lần). Chưa nguồn nào xác nhận DROP/CREATE OR REPLACE có xoá lịch sử nạp.
- 🌐 Lịch sử chỉ ghi lần nạp **bằng COPY INTO**: bảng tạo bằng CTAS rồi mới COPY INTO sẽ trùng ở lần đầu.

## 4. Tên cột có ký tự cấm

Lỗi `DELTA_INVALID_CHARACTERS_IN_COLUMN_NAMES`: tên cột Delta không được chứa dấu cách và `,;{}()\n\t=`.

1. **Alias trong SELECT** (như §3) — đơn giản, an toàn cho bronze.
2. 🌐 Làm sạch mọi tên cột bằng PySpark trước khi ghi (`re.sub` + `toDF(*names)` / `withColumnRenamed`) — hợp khi nhiều nguồn tên bẩn.
3. **Column Mapping** — giữ nguyên tên gốc. Gold chỉ ghi trang upload file dùng Column Mapping để hỗ trợ ký tự đặc biệt và nó là điều kiện để rename/drop cột không ghi lại dữ liệu. 🌐 (bronze mới clip, chưa compile): `'delta.columnMapping.mode'` = `name` (bật được trên bảng đã có) hoặc `id` (chỉ lúc tạo, Databricks khuyên dùng); cần reader ≥ 2 / writer ≥ 5; có thể làm hỏng change data feed và streaming read phía sau.

## 5. File mới: cùng header, thêm cột, file lạ, ghi đè cùng tên

| Tình huống | COPY INTO | Auto Loader |
| --- | --- | --- |
| Cùng header | nạp thêm bình thường | như vậy |
| Thêm cột | cần `COPY_OPTIONS mergeSchema` (+ `FORMAT_OPTIONS mergeSchema` khi header khác nhau) | `addNewColumns` (mặc định): thêm cột vào schema rồi **dừng** `UnknownFieldException`; chạy lại thì tiếp → chạy trong Job có retry |
| File hỏng / lạ | `ignoreCorruptFiles`: bỏ qua, không ghi vết → sửa xong nạp lại được | cột lạ, lệch kiểu, lệch hoa thường → `_rescued_data` (JSON + đường dẫn file) |
| **Ghi đè cùng tên (thêm data)** | **không nạp lại** | 🌐 mặc định `cloudFiles.allowOverwrites=false`: xử lý đúng một lần, không đảm bảo bản nào; `true` → xử lý lại **cả file** → trùng, tự khử |
| File arrival trigger | ghi đè cùng tên **không** kích hoạt run | — |

Gold không ghi: COPY INTO thiếu `mergeSchema` gặp cột mới báo lỗi gì; file thiếu cột nhận giá trị gì; `* EXCEPT` khi file mới không có cột đó.

## 6. Khử trùng (luật đã chốt cho gold_checks)

- Loại trùng: (a) **y hệt mọi cột** → `dropDuplicates()` / `DISTINCT`; (b) **cùng khoá, khác nội dung** → giữ bản mới nhất theo khoá.
- Streaming: `dropDuplicates` giữ state qua mọi trigger → thêm `withWatermark` để giới hạn (dữ liệu cũ hơn watermark bị bỏ).
- Silver nên dùng `MERGE INTO ... ON khoá WHEN MATCHED UPDATE SET * WHEN NOT MATCHED INSERT *` (idempotent); 🌐 phải khử trùng nguồn trước, vì nguồn có 2 dòng cùng khoá thì MERGE lỗi.
- **Luật của user** (🌐 `QUALIFY`/`ROW_NUMBER` là SQL chung, không có trong gold):

```sql
SELECT *
FROM prod.dev_bronze.gold_checks
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY head, relation, tail
  ORDER BY processing_time DESC, source_file DESC
) = 1;
```

Cần cột `processing_time`, `source_file` ở bronze; dòng nạp trước khi có hai cột này không xác định được thứ tự. Auto Loader **không đảm bảo thứ tự file** → bước này luôn cần.

## 7. Đặt tên file & cách đưa file lên

- **Mỗi đợt một tên mới, không ghi đè**; tên **tăng dần theo thứ tự chữ** (lexical) — từ DBR 9.1 Auto Loader tự nhận ra và giảm mạnh số lần gọi LIST; **đệm số 0** (`month=03`, `2021/05/03`); chia thư mục theo ngày; kiểu Hive `year=/month=/day=` được suy ra thành cột partition; mỗi loại dữ liệu một thư mục.
- Mẫu: `.../source_data/gold_checks/year=2026/month=12/day=04/gold_checks_20261204T103000_<uuid>.csv`.
- **Kéo tay vẫn được** (New → Add or upload data → Upload files to a volume) nếu đổi tên đúng trước khi upload. File đều đặn/nhiều → script (`dbutils.fs.cp` trong notebook; 🌐 `databricks fs cp` từ máy) hoặc để nguồn tự đẩy — FoDE: tải về rồi upload tay là cách cũ, kém bền vững.
- Nhiều file một thư mục: directory listing quét cả thư mục mỗi lần (Auto Loader đã list phẳng: số lần gọi = số file / 1000 với S3). Giải pháp: file events (`cloudFiles.useManagedFileEvents`), `cloudFiles.cleanSource` (delete/move — không bật khi nhiều stream cùng đọc), chia thư mục con. File arrival trigger chưa có file events: tối đa 10.000 file trong thư mục theo dõi, 50 job/workspace.

## 8. Auto Loader và streaming table

- **Bên trong Auto Loader**: nguồn Structured Streaming `cloudFiles` → phát hiện file (directory listing mặc định, hoặc file notification + file events — khuyên dùng; trên volume: listing DBR 13.3+, file events DBR 14.3+) → đối chiếu metadata file trong **RocksDB ở checkpoint** → đọc theo schema ở `schemaLocation/_schemas` (lần đầu lấy mẫu 50 GB hoặc 1000 file; CSV/JSON suy ra STRING) → ghi Delta exactly-once. File events cần chạy ít nhất 7 ngày/lần, không thì quay về listing.
- **Notebook**: ghi vào **bảng mới** (`gold_checks_al`), không trùng bảng COPY INTO (Auto Loader không biết COPY INTO đã nạp gì → nạp lại tất cả). Checkpoint ở volume riêng phía output (`prod.dev_bronze.checkpoints`), không lồng trong nguồn hay thư mục bảng, mỗi stream một checkpoint, không gắn lifecycle policy; `trigger(availableNow=True)`.
- **Streaming table**: `CREATE OR REFRESH STREAMING TABLE ... SCHEDULE ... AS SELECT ... FROM STREAM read_files(...)`. Databricks **tự tạo pipeline** loại `MV/ST` (xem ở Jobs & Pipelines) chạy `REFRESH` theo lịch, luôn ở chế độ triggered; mỗi refresh chỉ xử lý dữ liệu đến trước lúc bắt đầu.
  - Lịch: `EVERY n HOUR(S)` (1–72) / `DAY(S)` (1–31) / `WEEK(S)` (1–8); `CRON '<6 trường>' AT TIME ZONE '...'` (thiếu time zone và session chưa đặt → lỗi); `TRIGGER ON UPDATE` chỉ cho nguồn là bảng Delta (hợp silver), tối thiểu 1 phút.
  - `CREATE OR REFRESH` là **khai báo toàn phần**: chạy lại mà quên `SCHEDULE`/comment/property → bị xoá.

## 9. Lên lịch & vận hành

- Trigger của Job: Scheduled (Simple/Advanced cron; chọn UTC để chạy đúng mỗi giờ; tối thiểu 10 s giữa hai run) · **File arrival** (khuyên dùng kèm file events; cooldown "Minimum time between triggers", debounce "Wait after last change") · Continuous (chỉ khi cần < 1 s) · Table update · Job completion.
- Vận hành streaming table:
  1. Bật **email notification** khi update lỗi; xem update history của pipeline `MV/ST`.
  2. Lỗi: pane Issues → View logs; event log có `error`/`details` đầy đủ; update theo lịch **tự retry** lỗi khôi phục được; lỗi checkpoint không tương thích (sau khi đổi stateful op hoặc đổi nguồn) → full refresh.
  3. Đổi query chỉ áp cho dòng mới; áp cho dữ liệu cũ → `REFRESH TABLE ... FULL` (xử lý lại mọi file trong nguồn).
  4. Không được: `TRUNCATE`, `COPY INTO`, `ALTER TABLE` (dùng `ALTER STREAMING TABLE`), `RESTORE`, `CREATE OR REPLACE TABLE`, `CLONE`, đổi tên, đổi owner.
  5. Chỉ owner refresh được trên serverless general compute (người khác cần `SELECT` + `MANAGE`) → nên tạo bằng tài khoản/service principal chung (gợi ý vận hành, ngoài gold).
  6. Data quality: `CONSTRAINT ... EXPECT (...) [ON VIOLATION DROP ROW | FAIL UPDATE]`, mặc định warn, số vi phạm vào `ExpectationMetrics` trong event log.
  7. Predictive optimization tự chạy OPTIMIZE / VACUUM / ANALYZE cho bảng managed UC.

## 10. Bài học

1. File nguồn phải **bất biến**: đợt mới = tên mới. Ghi đè cùng tên là nguồn gốc của "không nạp lại" và "nạp trùng".
2. Idempotency của COPY INTO gắn với **bảng đích**, không phải dữ liệu trong bảng — TRUNCATE không reset; `force` là công tắc duy nhất.
3. Bronze giữ thô + `source_file` + `processing_time` ngay từ lần nạp đầu — thêm sau thì dòng cũ không có.
4. Đừng trộn hai cơ chế vết (COPY INTO và Auto Loader) trên cùng một bảng.
5. Khử trùng là việc của silver, theo khoá nghiệp vụ, vì Auto Loader không đảm bảo thứ tự.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Bài toán: các hệ thống thả file CSV vào "kho file" trên cloud mỗi ngày. Cần tự động chuyển file mới vào bảng để phân tích — không bỏ sót, không nạp trùng, không chậm dần khi kho đầy, và không phải trực tay.

### Từ điển thuật ngữ
| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Object storage / volume | Kho chứa file trên cloud, rẻ, chứa vô hạn; volume là một "ngăn kho" được phân quyền |
| COPY INTO | Lệnh "chép các file chưa chép vào bảng", chạy lại không trùng |
| Auto Loader | Nhân viên nhận hàng tự phát hiện file mới, hợp lượng file rất lớn |
| Streaming table | Bảng tự cập nhật theo lịch ghi ngay trong câu tạo bảng |
| Checkpoint / vết nạp | Sổ ghi "file nào đã nhận"; mất sổ thì phải làm lại từ đầu |
| Idempotent | Chạy bao nhiêu lần cũng ra cùng kết quả, không nhân đôi dữ liệu |
| `force` | Lệnh "nhận lại mọi kiện bất kể sổ ghi gì" — chỉ dùng khi kệ đang trống |
| Schema / `_rescued_data` | Mẫu phiếu nhập kho / thùng giữ những món không khớp phiếu |
| Bronze / silver | Kho thô (nhận hết, kể cả trùng) / kho sạch (đã khử trùng) |
| Khoá `head, relation, tail` | "Số căn cước" của một bản ghi kiểm tra |
| File arrival / schedule | Chuông cửa khi có hàng / báo thức theo giờ |

### Từng bước bằng lời thường
1. **Hàng về kho**: mỗi đợt dữ liệu là một file mới, dán nhãn ngày-giờ đủ 2 chữ số, không bao giờ dùng lại nhãn cũ, bỏ vào ngăn đúng loại.
2. **Nhận hàng**: COPY INTO, Auto Loader hay streaming table đều tra sổ, chỉ nhận file chưa nhận, và đổi tên những cột có ký tự lạ.
3. **Dán nhãn truy vết**: mỗi dòng ghi "đến từ file nào, lúc mấy giờ" — phải dán từ đầu, hàng nhận trước đó không có nhãn.
4. **Sổ ghi nằm đâu**: với COPY INTO, sổ kẹp vào hồ sơ của chính bảng — dọn sạch bảng không xé sổ, nên muốn nhận lại phải ra lệnh "nhận lại bất kể sổ" một lần.
5. **Kho sạch**: gom theo mã `head, relation, tail`, mỗi mã giữ bản mới nhất, rồi đối chiếu với bảng sạch (có thì sửa, chưa có thì thêm).
6. **Tự động & trông coi**: đặt báo thức hoặc chuông cửa; bật email khi lỗi; đổi "công thức" chỉ áp cho hàng mới, muốn làm lại toàn bộ thì phải "xả máy" (full refresh).

## Còn thiếu trong gold

- Vị trí/định dạng vết nạp của COPY INTO và việc DROP/CREATE OR REPLACE có xoá nó không → bronze cần: KB "COPY INTO not loading new data" (🌐 đã đọc, chưa clip).
- `cloudFiles.allowOverwrites`, Auto Loader FAQ, options → trang `/auto-loader/faq`, `/auto-loader/options`.
- Cú pháp chi tiết Column Mapping → đã clip `bronze/databricks-docs-de-associate/Rename and drop columns with Delta Lake column mapping.md`, chờ nightly.
- `ALTER STREAMING TABLE ... SCHEDULE`, `read_files` với `header`/`_metadata`, chi tiết RocksDB/micro-batch, file events explained (`/auto-loader/production`, `/auto-loader/file-events-explained`).

## Dựa trên
- [[storage-raw-ingredients-and-systems#Object storage]] — object immutable, rẻ, tách compute; kém update nhỏ
- [[storage-raw-ingredients-and-systems#Object lookup]] — list theo prefix tốn kém
- [[source-systems-main-ideas#Application databases (OLTP)]] — OLTP kém analytics lớn
- [[ingestion-considerations#Snapshot/differential và file-based export]] — file-based export là push từ nguồn
- [[ways-to-ingest-data#Object storage và EDI]] — upload tay kém bền vững, nên tự động hoá
- [[serialization-compression-network#Row-based serialization: CSV, XML, JSON/JSONL, Avro]] — CSV "nonstandard"
- [[databricks-dataops-guide#Best practice: pipeline idempotent và runbook]] — MERGE cho job idempotent; bronze→silver khử trùng
- [[dbx-ingest-data-from-cloud-object-storage#When to use COPY INTO and when to use Auto Loader]] — nghìn vs triệu file
- [[dbx-copy-into#Giới thiệu]] — bỏ qua file đã nạp kể cả khi file bị sửa
- [[dbx-copy-into#Parameters]] — FROM, FILES, PATTERN, VALIDATE, SELECT, force, mergeSchema
- [[dbx-common-data-loading-patterns-using-copy-into#Infer and evolve CSV schema]] — delimiter, header, mergeSchema
- [[dbx-common-data-loading-patterns-using-copy-into#Ignore corrupt files while loading data]] — file hỏng không ghi vết
- [[dbx-get-started-using-copy-into-to-load-data#Clean up metadata files]] — metadata của COPY INTO, VACUUM
- [[dbx-what-is-auto-loader#How does Auto Loader track ingestion progress?]] — RocksDB trong checkpoint
- [[dbx-what-is-auto-loader#Handle out-of-order data]] — không đảm bảo thứ tự
- [[dbx-auto-loader-best-practices#Checkpoint management]] — checkpoint phía output, không lifecycle
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema evolution work?]] — addNewColumns dừng rồi chạy lại
- [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Lexical ordering of files]] — đặt tên tăng dần, đệm số 0
- [[dbx-trigger-jobs-when-new-files-arrive#Limitations]] — ghi đè cùng tên không kích hoạt
- [[dbx-create-streaming-table#Parameters]] — SCHEDULE/CRON/TRIGGER ON UPDATE, REFRESH khai báo toàn phần, EXPECT
- [[dbx-create-streaming-table#Limitations]] — không TRUNCATE/COPY INTO/ALTER TABLE…
- [[dbx-streaming-tables#Giới thiệu]] — pipeline MV/ST tự tạo
- [[dbx-monitor-pipelines-in-the-ui#Debug a failed pipeline update]] — retry, checkpoint không tương thích
- [[dbx-dropduplicates#Notes]] — dropDuplicates streaming + watermark
- [[dbx-tutorial-create-and-manage-delta-lake-tables#Upsert to a table]] — MERGE INTO
- [[dbx-update-table-schemas-with-schema-evolution#Rename columns]] — column mapping để rename

## Câu hỏi liên quan
- [[on-tap-module-1-lakeflow-connect]] — lý thuyết Module 1: COPY INTO vs Auto Loader, schema evolution, `_rescued_data`
- [[use-case-lakeflow-connect-postgresql-free-edition]] — use-case ingest từ database (Lakeflow Connect query-based), cùng chuỗi học Phần 1
- [[kho-khan-ingest-du-lieu-tu-api]] — một nguồn ingest khác (API)
