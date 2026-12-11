---
question: "Auto Loader trong read_files (streaming table) có những option nào, đặt schemaEvolutionMode ở đâu và nên dùng mode gì?"
asked: 2026-12-07
refreshed: 2026-12-07
topics: [databricks-docs, data-engineering-fundamentals]
based_on:
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#Syntax for schema inference and evolution  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema inference work?  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema evolution work?  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#How do partitions work with Auto Loader?  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#What is the rescued data column?  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#Change case-sensitive behavior  (2026-11-30)
  - databricks-docs/dbx-configure-schema-inference-and-evolution-in-auto-loader#Override schema inference with schema hints  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Enable file events  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Manage schema evolution  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Use schema hints for known field types  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Ingest as Variant type for unpredictable schemas  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Enable _rescued_data and _corrupt_record  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Use Lakeflow pipelines expectations for monitoring  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Isolate corrupt data  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Annotate data with source file metadata  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Optimize cost and performance  (2026-11-30)
  - databricks-docs/dbx-auto-loader-best-practices#Checkpoint management  (2026-11-30)
  - databricks-docs/dbx-common-data-loading-patterns#Filtering directories or files using glob patterns  (2026-11-30)
  - databricks-docs/dbx-common-data-loading-patterns#Auto Loader syntax for Lakeflow pipelines  (2026-11-30)
  - databricks-docs/dbx-configure-auto-loader-streams-in-file-notification-mode#Unsupported Auto Loader settings  (2026-11-30)
  - databricks-docs/dbx-configure-auto-loader-streams-in-file-notification-mode#Cloud resources used in classic Auto Loader file notification mode  (2026-11-30)
  - databricks-docs/dbx-configure-auto-loader-streams-in-file-notification-mode#Classic file notification events  (2026-11-30)
  - databricks-docs/dbx-configure-auto-loader-streams-in-directory-listing-mode#Incremental Listing (deprecated)  (2026-11-30)
  - databricks-docs/dbx-configure-structured-streaming-trigger-intervals#AvailableNow: Incremental batch processing  (2026-11-30)
  - data-engineering-fundamentals/ingestion-considerations#Schema, data types và metadata  (2026-12-02)
---

# Auto Loader trong read_files (streaming table) có những option nào, đặt schemaEvolutionMode ở đâu và nên dùng mode gì?

Trong streaming table, option của Auto Loader truyền thẳng vào `read_files(...)` dưới dạng `key => value` (cùng chỗ với `format`, `multiLine`); `schemaEvolutionMode` cũng đặt ở đó. Gold không chọn một mode cho mọi nguồn mà đưa bảng chọn theo tình huống, kèm các thực hành chung (schema hints, cột `_rescued_data` / `_corrupt_record`, expectation, metadata file) và yêu cầu cảnh báo khi schema đổi.

## Cách truyền option

```sql
CREATE OR REFRESH STREAMING TABLE my_table
AS SELECT *
  FROM STREAM read_files(
    "/Volumes/my_volume/path/to/files/*",
    option-key => option-value,
    ...
  )
```

Ví dụ trong gold: `format => "json"`, `multiLine => true`, `inferColumnTypes => true`, `schema => "..."`, `useManagedFileEvents => 'True'`. Với Lakeflow pipelines, Databricks tự quản lý schema location và checkpoint, nên không cần `cloudFiles.schemaLocation`.

**Gold không ghi** quy tắc tên khoá trong `read_files` có tiền tố `cloudFiles.` hay không (các ví dụ đều viết không tiền tố). Trang nói rõ là [read_files → Options](https://docs.databricks.com/aws/en/sql/language-manual/functions/read_files#options), chưa có trong gold.

## Schema evolution: 5 mode và nên dùng mode gì

| Mode | Khi gặp cột mới |
| --- | --- |
| `addNewColumns` (mặc định khi **không** khai schema) | Stream dừng với `UnknownFieldException` sau khi thêm cột vào schema; restart thì chạy tiếp với schema mới; kiểu cột cũ không đổi |
| `addNewColumnsWithTypeWidening` | Như trên, thêm nới kiểu được hỗ trợ (vd `int` → `long`); đổi kiểu không hỗ trợ vào `_rescued_data` |
| `rescue` | Không đổi schema, stream không dừng; mọi cột mới vào `_rescued_data` |
| `failOnNewColumns` | Stream dừng, không restart cho tới khi sửa schema hoặc bỏ file gây lỗi |
| `none` (mặc định khi **có** khai schema) | Bỏ qua cột mới, không cứu dữ liệu trừ khi đặt `rescuedDataColumn`; stream không dừng |

Bảng chọn chiến lược:

| Tình huống | Khuyên dùng |
| --- | --- |
| Schema đã biết, cố định | Khai schema tường minh |
| Schema chưa biết, sẽ thêm cột | `addNewColumns` |
| Schema chưa biết, có thể đổi kiểu | `addNewColumnsWithTypeWidening` |
| Cần hợp đồng schema chặt | `failOnNewColumns` |
| Schema tuỳ ý, không đoán trước | Ingest dạng `Variant` |

JSON/CSV/XML mặc định được suy ra **mọi cột là string** (trừ khi `inferColumnTypes = true`), nên với JSON không bật suy kiểu thì nới kiểu không có tác dụng. Nguyên tắc chung: tự động cập nhật schema là "phúc họa lẫn lộn" vì vẫn có thể làm gãy bước sau; phải tự động phản ứng **và cảnh báo** thay đổi không xử lý tự động được, để người dùng dữ liệu biết.

## Các option gold có nhắc tới

**Schema**

| Option | Ý nghĩa |
| --- | --- |
| `cloudFiles.schemaLocation` | Bật suy luận/tiến hoá schema; Lakeflow pipelines tự quản lý |
| `cloudFiles.inferColumnTypes` | `true` để suy kiểu thật cho JSON/CSV/XML |
| `cloudFiles.schemaHints` | Ép kiểu trường đã biết (vd `"id long, amount double"`), phần còn lại vẫn suy luận; thêm được cột chưa xuất hiện; chỉ có tác dụng khi **không** khai schema |
| `cloudFiles.schemaEvolutionMode` | 5 mode ở trên |
| `rescuedDataColumn` | Đổi tên `_rescued_data`, hoặc giữ cột này khi đã khai schema |
| `columnNameOfCorruptRecord` | Đưa dòng không parse được vào `_corrupt_record`; khuyên dùng thay `badRecordsPath` (race condition có thể bỏ sót bản ghi hỏng) |
| `readerCaseSensitive` | `false` để đọc không phân biệt hoa thường (trường khác hoa thường không bị đẩy vào `_rescued_data`) |
| `singleVariantColumn` | Ingest cả bản ghi thành một cột `VARIANT`; truy vấn kém hiệu quả hơn cột có cấu trúc |
| `cloudFiles.partitionColumns` | Khai cột partition kiểu Hive; Auto Loader không coi partition mới là đổi schema |
| `spark.databricks.cloudFiles.schemaInference.sampleSize.numBytes` / `.numFiles` | SQL config đổi cỡ mẫu suy luận (mặc định 50 GB hoặc 1000 file) |

**Định dạng và lọc file**

| Option | Ý nghĩa |
| --- | --- |
| `format` / `cloudFiles.format` | `json`, `csv`, `parquet`, `avro`, `xml`, `text`, `binaryFile` |
| `multiLine` | JSON trải nhiều dòng |
| `header` | CSV có dòng tiêu đề (Auto Loader mặc định giả định có) |
| `pathGlobFilter` | Lọc theo đuôi file (đường dẫn chỉ lọc tiền tố) |
| `cloudFiles.useStrictGlobber` | `true` để glob giống các file source Spark khác |

**Phát hiện file mới**

| Option | Ý nghĩa |
| --- | --- |
| `cloudFiles.useManagedFileEvents` | `true` để dùng file events trên external location; gold khuyên chuyển từ directory listing sang đây |
| `cloudFiles.useNotifications` | Notification kiểu cũ, Auto Loader tự tạo tài nguyên cloud (kèm option xác thực theo cloud: `region`, `roleArn`, `subscriptionId`, `clientId`, `projectId`, …) |
| `cloudFiles.backfillInterval` | Notification kiểu cũ: backfill định kỳ để không sót file; file events tự làm |
| `cloudFiles.useIncrementalListing` | Thuộc directory listing, đã deprecated |
| `cloudFiles.fetchParallelism`, `cloudFiles.pathRewrites` | Không dùng với file events; `pathRewrites` chỉ cho mount DBFS (deprecated) |

**Chi phí và state**

| Option | Ý nghĩa |
| --- | --- |
| `cloudFiles.cleanSource` | Tự xoá/chuyển file đã xử lý, giảm chi phí lưu trữ và list; **không bật** khi nhiều stream hoặc client khác cùng đọc thư mục |
| `cloudFiles.maxFileAge` | Giới hạn state cho stream lâu dài, khối lượng lớn; tối thiểu 90 ngày, thấp quá có thể xử lý lại file cũ |
| `maxBytesPerTrigger` | Giới hạn cỡ batch với trigger `AvailableNow` |

## Thực hành chống dữ liệu xấu (gold khuyên)

1. Bật `_corrupt_record`: `schemaHints => '_corrupt_record string'` + `columnNameOfCorruptRecord => '_corrupt_record'` (ví dụ gold dùng đúng cặp này).
2. Expectation `_rescued_data IS NULL` và `_corrupt_record IS NULL`: giá trị khác NULL báo schema trôi hoặc dữ liệu hỏng.
3. Tách dòng có `_corrupt_record IS NOT NULL` ra sink riêng để điều tra, không cho chảy xuống tầng sau.
4. Ghi kèm `_metadata.file_path` và `_metadata.file_modification_time` để lần ngược lỗi về file, và join với `cloud_files_state()`.

## Gold không ghi

- Danh sách đầy đủ option (vd `maxFilesPerTrigger`, `modifiedAfter`, `allowOverwrites`): cần đưa trang [Auto Loader options](https://docs.databricks.com/aws/en/spark/api-options#stream-reader-al) vào bronze.
- Tiền tố `cloudFiles.` trong `read_files`: cần trang `read_files` Options.
- Khuyến nghị riêng cho dữ liệu lấy từ API, cho bronze dạng envelope (`_meta` + `payload`), và cách xử lý trường mới **lồng trong** một struct.
- Vì sao ví dụ `_corrupt_record` cần `schemaHints` đi kèm (gold chỉ đưa ví dụ, không giải thích).

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Auto Loader là bộ phận tự phát hiện file mới trong một thư mục và nạp vào bảng. Câu hỏi là có những "nút chỉnh" nào, và khi dữ liệu nhận về có thêm thông tin mới thì nên cho hệ thống tự thích nghi, dừng lại, hay cất riêng phần lạ.

### Từ điển thuật ngữ
| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Option | Một nút chỉnh cách Auto Loader đọc file |
| Schema | Danh sách cột của bảng và kiểu dữ liệu từng cột |
| Schema evolution | Bảng tự thêm cột khi dữ liệu có trường mới |
| `_rescued_data` | Ngăn chứa phần dữ liệu không khớp bảng hiện tại |
| `_corrupt_record` | Ngăn chứa bản ghi đọc không được (file hỏng, sai định dạng) |
| Expectation | Luật kiểm chất lượng; ở chế độ cảnh báo thì vẫn nạp nhưng đếm số dòng vi phạm |
| File events / notification | Cách biết có file mới nhờ thông báo, thay vì liệt kê lại cả thư mục |

### Từng bước bằng lời thường
1. Các nút chỉnh được viết ngay trong câu lệnh đọc file, cạnh loại file.
2. Năm nhóm nút: hiểu cấu trúc dữ liệu, loại file, chọn file nào để đọc, cách biết có file mới, tiết kiệm chi phí.
3. Khi có trường mới: nguồn chỉ hay thêm thông tin thì cho tự thêm cột (dừng một lần rồi chạy tiếp); nguồn phải đúng hợp đồng thì dừng hẳn chờ người sửa; nguồn không đoán trước được thì lưu nguyên khối để đọc sau.
4. Dù chọn cách nào, phải có cơ chế báo cho người dùng dữ liệu biết, vì thay đổi tự động vẫn có thể làm gãy báo cáo phía sau.
5. Nên luôn bật hai ngăn "dữ liệu lạ" và "bản ghi hỏng", đặt luật cảnh báo khi hai ngăn này có dữ liệu, và ghi lại file gốc của từng dòng để lần ngược.
6. Nút "tự xoá file đã đọc" giúp tiết kiệm, nhưng không bật khi còn người hay chương trình khác cần đọc cùng thư mục.

## Dựa trên
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader#Syntax for schema inference and evolution]] — Lakeflow pipelines tự quản lý schema location
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema inference work?]] — mẫu 50 GB / 1000 file, JSON/CSV/XML suy ra string, `inferColumnTypes`
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader#How does Auto Loader schema evolution work?]] — 5 mode, mặc định theo có/không khai schema
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader#How do partitions work with Auto Loader?]] — `partitionColumns`
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader#What is the rescued data column?]] — `_rescued_data`, `rescuedDataColumn`, `badRecordsPath`
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader#Change case-sensitive behavior]] — `readerCaseSensitive`
- [[dbx-configure-schema-inference-and-evolution-in-auto-loader#Override schema inference with schema hints]] — `schemaHints`
- [[dbx-auto-loader-best-practices#Enable file events]] — `useManagedFileEvents`
- [[dbx-auto-loader-best-practices#Manage schema evolution]] — bảng chọn chiến lược
- [[dbx-auto-loader-best-practices#Use schema hints for known field types]] — ép kiểu trường đã biết
- [[dbx-auto-loader-best-practices#Ingest as Variant type for unpredictable schemas]] — `singleVariantColumn`
- [[dbx-auto-loader-best-practices#Enable _rescued_data and _corrupt_record]] — `columnNameOfCorruptRecord` thay `badRecordsPath`
- [[dbx-auto-loader-best-practices#Use Lakeflow pipelines expectations for monitoring]] — expectation hai cột NULL
- [[dbx-auto-loader-best-practices#Isolate corrupt data]] — sink riêng cho dòng hỏng
- [[dbx-auto-loader-best-practices#Annotate data with source file metadata]] — `file_path`, `file_modification_time`
- [[dbx-auto-loader-best-practices#Optimize cost and performance]] — `cleanSource` và cảnh báo nhiều reader
- [[dbx-auto-loader-best-practices#Checkpoint management]] — `maxFileAge` ≥ 90 ngày
- [[dbx-common-data-loading-patterns#Filtering directories or files using glob patterns]] — `pathGlobFilter`, `useStrictGlobber`
- [[dbx-common-data-loading-patterns#Auto Loader syntax for Lakeflow pipelines]] — cú pháp `read_files` với `key => value`
- [[dbx-configure-auto-loader-streams-in-file-notification-mode#Unsupported Auto Loader settings]] — `backfillInterval`, `fetchParallelism`, `pathRewrites` với file events
- [[dbx-configure-auto-loader-streams-in-file-notification-mode#Cloud resources used in classic Auto Loader file notification mode]] — `useNotifications`
- [[dbx-configure-auto-loader-streams-in-file-notification-mode#Classic file notification events]] — backfill định kỳ
- [[dbx-configure-auto-loader-streams-in-directory-listing-mode#Incremental Listing (deprecated)]] — `useIncrementalListing`
- [[dbx-configure-structured-streaming-trigger-intervals#AvailableNow: Incremental batch processing]] — `maxBytesPerTrigger`
- [[ingestion-considerations#Schema, data types và metadata]] — tự động hoá schema change phải đi kèm cảnh báo

## Câu hỏi liên quan
- [[on-tap-module-1-lakeflow-connect]] — schema evolution 5 mode, `_rescued_data`, COPY INTO vs Auto Loader
- [[use-case-ingest-object-storage-copy-into-auto-loader]] — use-case ingest CSV từ volume bằng Auto Loader / streaming table
- [[kho-khan-ingest-du-lieu-tu-api]] — schema/payload của API đổi thầm lặng
