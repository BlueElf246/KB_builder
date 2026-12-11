---
question: "Ôn Module 3 khoá Data Engineering with Databricks: Build Data Pipelines with Spark Declarative Pipelines — lý thuyết và checkpoint"
asked: 2026-12-04
topics: [de-learning-resources, databricks-docs, data-engineering-fundamentals]
based_on:
  - de-learning-resources/khoa-hoc-data-engineering-with-databricks#Module 3 — Build Data Pipelines with Spark Declarative Pipelines  (2026-11-30)
  - databricks-docs/dbx-what-are-pipelines#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-what-are-pipelines#Pipeline source code  (2026-11-30)
  - databricks-docs/dbx-what-are-pipelines#Pipeline graph  (2026-11-30)
  - databricks-docs/dbx-what-are-pipelines#Pipeline updates  (2026-11-30)
  - databricks-docs/dbx-what-are-pipelines#Pipeline types  (2026-11-30)
  - databricks-docs/dbx-what-are-pipelines#Standalone pipelines  (2026-11-30)
  - databricks-docs/dbx-what-are-pipelines#Lakeflow Pipelines Editor  (2026-11-30)
  - databricks-docs/dbx-streaming-tables#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-streaming-tables#Streaming tables for ingestion  (2026-11-30)
  - databricks-docs/dbx-streaming-tables#Streaming tables and low-latency streaming  (2026-11-30)
  - databricks-docs/dbx-streaming-tables#Streaming table limitations  (2026-11-30)
  - databricks-docs/dbx-materialized-views#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-materialized-views#Automatic incremental updates  (2026-11-30)
  - databricks-docs/dbx-materialized-views#Materialized view limitations  (2026-11-30)
  - databricks-docs/dbx-what-is-a-view#Temporary views  (2026-11-30)
  - databricks-docs/dbx-serverless-vs-classic-compute-for-pipelines#Compare compute options  (2026-11-30)
  - databricks-docs/dbx-serverless-vs-classic-compute-for-pipelines#When to use classic compute  (2026-11-30)
  - databricks-docs/dbx-pipeline-task-for-jobs#Giới thiệu  (2026-11-30)
  - databricks-docs/dbx-pipeline-task-for-jobs#Run a pipeline continuously with a continuous job  (2026-11-30)
  - databricks-docs/dbx-manage-data-quality-with-pipeline-expectations#Action on invalid record  (2026-11-30)
  - databricks-docs/dbx-manage-data-quality-with-pipeline-expectations#Constraint to evaluate  (2026-11-30)
  - databricks-docs/dbx-manage-data-quality-with-pipeline-expectations#Expectation tracking metrics  (2026-11-30)
  - databricks-docs/dbx-manage-data-quality-with-pipeline-expectations#Fail on invalid records  (2026-11-30)
  - databricks-docs/dbx-manage-data-quality-with-pipeline-expectations#Manage multiple expectations  (2026-11-30)
  - databricks-docs/dbx-manage-data-quality-with-pipeline-expectations#Limitations  (2026-11-30)
  - databricks-docs/dbx-expectation-recommendations-and-advanced-patterns#Quarantine invalid records  (2026-11-30)
  - databricks-docs/dbx-monitor-pipelines-in-the-ui#Debug a failed pipeline update  (2026-11-30)
  - databricks-docs/dbx-monitor-pipelines-in-the-ui#View streaming metrics  (2026-11-30)
  - databricks-docs/dbx-create-streaming-table#Examples  (2026-11-30)
  - data-engineering-fundamentals/data-modeling#Slowly changing dimension (SCD)  (2026-12-03)
---

# Ôn Module 3 — Build Data Pipelines with Spark Declarative Pipelines (SDP)

Pipeline là đơn vị chính để phát triển và chạy SDP. Bạn **khai báo** các bảng (streaming table, materialized view, view) bằng SQL hoặc Python. Pipeline tự suy ra thứ tự phụ thuộc giữa các bảng, tự chạy song song, xử lý incremental và kiểm tra chất lượng bằng expectations.

---

## Phần 1 — Thành phần cốt lõi: streaming table, materialized view, view

**Pipeline** gồm mã nguồn và cấu hình:
- Mã nguồn: một pipeline được trộn SQL và Python, nhưng mỗi file chỉ một ngôn ngữ. File có thể sắp theo thứ tự bất kỳ vì pipeline tự phân tích phụ thuộc.
- Cấu hình: quy định pipeline chạy thế nào và ghi vào đâu.

Mỗi **update** gồm ba bước:
1. Bật cluster.
2. Dựng DAG.
3. Tính hoặc cập nhật incremental từng dataset theo thứ tự phụ thuộc.

|          | **Streaming table**                                      | **Materialized view**                                                                             | **Temporary view**                                                                        |
| -------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Bản chất | Bảng Delta, hỗ trợ xử lý streaming / incremental         | Cache kết quả query, refresh theo chu kỳ                                                          | Không đăng ký vào catalog hay schema                                                      |
| Xử lý    | Mỗi dòng input xử lý **một lần**, append-only            | Luôn **đúng** tại thời điểm update, kể cả với dữ liệu đến trễ hoặc sai thứ tự; thường incremental | Chỉ tính khi được query                                                                   |
| Hợp với  | Ingest append-only khối lượng lớn, streaming độ trễ thấp | Transform, join, aggregate                                                                        | Bước trung gian                                                                           |
| Hạn chế  | Xem các điểm ngay dưới bảng                              | Xem các điểm ngay dưới bảng                                                                       | Metrics chất lượng có thể không có, hoặc có nhiều bộ metrics nếu nhiều bảng đọc cùng view |

Hạn chế của streaming table:
- Sửa query thì dòng cũ **không** đổi theo (ví dụ đổi `LOWER` thành `UPPER`), trừ khi full refresh.
- **Join không tính lại** khi dimension đổi, tức kết quả nhanh nhưng có thể sai.
- Stream phải có giới hạn tự nhiên hoặc có watermark.

Hạn chế của materialized view:
- Một số thay đổi ở input buộc tính lại toàn bộ, tốn kém.
- Độ trễ tính bằng giây đến phút.
- Không phải phép tính nào cũng incremental được.

Điểm chung và trường hợp đặc biệt:
- Mỗi bảng chỉ do **một pipeline** sở hữu.
- Cả hai loại bảng đều không `CLONE` được.
- Với nguồn có update hoặc delete, dùng `AUTO CDC` thay vì append.
- **Standalone MV/ST** (tạo bằng Databricks SQL): Databricks tự tạo một pipeline loại `MV/ST` (`DBSQL`). Loại này luôn chạy ở chế độ triggered.

**Lakeflow Pipelines Editor**:
- Editor nhiều file, trình duyệt asset, graph tương tác.
- Xem trước dữ liệu, ô Issues.
- **Selective execution**: chỉ refresh một file hoặc một bảng.
- Khi chạy từ editor, pipeline dùng lại cluster và **tắt retry tự động** để thử nhanh.

> [!question] Checkpoint 1
> 1. `sales_by_country` join `customers` với `transactions` rồi group by. Khách có thể đổi quốc gia, và số liệu phải luôn đúng. Dùng ST hay MV?
> 2. Thêm `UPPER(name)` vào query của streaming table thì các dòng cũ có thành chữ hoa không?
>
> **Đáp án:**
> 1. **Materialized view**. Join trong ST không tính lại khi dimension đổi; MV luôn đúng.
> 2. Không, chỉ các dòng mới đổi. Muốn đổi cả dòng cũ phải **full refresh**.

---

## Phần 2 — Cấu hình: chế độ chạy và compute

Pipeline có hai chế độ chạy:
- **Triggered**: chạy một lần, dừng khi mọi dataset đã cập nhật.
- **Continuous**: chạy liên tục, xử lý dữ liệu ngay khi đến.

**Pipeline task trong job**:
- Job theo lịch hoặc triggered: mỗi lần chạy là một update rồi dừng.
- **Job continuous**: pipeline chạy liên tục, kể cả khi *Pipeline mode* của pipeline đang để triggered.
- Task có tuỳ chọn full refresh.

| | Serverless | Classic |
| --- | --- | --- |
| Hạ tầng | Databricks quản lý | Tự cấu hình cluster, autoscaling, instance |
| **Incremental refresh MV** | Có | **Không** |
| Stream pipelining | Bật mặc định | Không có |
| Quyền tạo compute | Không cần | Cần |
| Catalog | Luôn Unity Catalog | Unity Catalog hoặc Hive metastore |

Chỉ dùng classic khi bắt buộc: còn dùng Hive metastore, cần private networking mà serverless chưa hỗ trợ, hoặc region chưa có serverless.

> [!question] Checkpoint 2
> Pipeline có nhiều MV, refresh tốn chi phí. Chọn compute nào?
>
> **Đáp án:** **Serverless**, vì chỉ serverless có incremental refresh cho MV.

---

## Phần 3 — Expectations (chất lượng dữ liệu)

Cú pháp SQL: `CONSTRAINT <tên> EXPECT (<điều kiện>) [ON VIOLATION ...]`. Python dùng decorator `@dp.expect(...)`.

| Hành động | SQL | Python | Kết quả |
| --- | --- | --- | --- |
| **warn** (mặc định) | `EXPECT` | `dp.expect` | Dòng sai vẫn được ghi; có metrics |
| **drop** | `... ON VIOLATION DROP ROW` | `dp.expect_or_drop` | Loại dòng sai trước khi ghi; đếm số dòng bị loại |
| **fail** | `... ON VIOLATION FAIL UPDATE` | `dp.expect_or_fail` | Update thất bại và rollback; cần người can thiệp; **không có metrics** |

```sql
CREATE OR REFRESH STREAMING TABLE customers(
  CONSTRAINT valid_customer_age EXPECT (age BETWEEN 0 AND 120)
) AS SELECT * FROM STREAM(datasets.samples.raw_customers);
```

Quy tắc:
- Tên expectation phải duy nhất trong một dataset.
- Điều kiện là biểu thức SQL trả về đúng/sai. Không dùng được hàm Python tự viết, lời gọi dịch vụ ngoài, hay subquery tới bảng khác.

Gom nhiều expectation một lúc:
- Chỉ **Python** làm được, qua `expect_all`, `expect_all_or_drop`, `expect_all_or_fail`.
- Các hàm này nhận một dict `{tên: điều kiện}`.

Khi expectation **fail**:
- Pipeline triggered: các flow chạy song song không lỗi theo.
- Pipeline continuous: flow đó và mọi flow phụ thuộc đều dừng.

Metrics:
- Xem ở tab *Data quality*, hoặc query event log.
- Standalone ST/MV không có tab này, chỉ xem được qua event log.

Không hỗ trợ:
- Với `AUTO CDC FROM SNAPSHOT`.
- Với bảng là đích của flow `REPLACE WHERE`.

**Quarantine**:
1. Tạo private streaming table có cột `is_quarantined = NOT(điều kiện hợp lệ)`, partition theo cột này.
2. Tạo view `valid_…` lọc `false` và view `invalid_…` lọc `true`.

> [!question] Checkpoint 3
> 1. Dòng `price < 0` phải bị loại; dòng thiếu `email` vẫn giữ nhưng cần đếm. Viết hai constraint.
> 2. Vì sao `fail` không có metrics?
>
> **Đáp án:**
> 1. `CONSTRAINT non_negative_price EXPECT (price >= 0) ON VIOLATION DROP ROW` và `CONSTRAINT has_email EXPECT (email IS NOT NULL)`.
> 2. Vì update dừng ngay khi gặp dòng sai, nên không có lượt chạy hoàn tất để ghi metrics.

---

## Phần 4 — Production: lịch, theo dõi, debug

**Lịch chạy**:
- Pipeline: chạy qua pipeline task trong Lakeflow Jobs (xem Module 2).
- Standalone ST/MV: đặt `SCHEDULE` trong câu SQL.

**Theo dõi**:
- Danh sách Jobs & Pipelines (cột *Pipeline type*).
- Trang monitoring: graph, chi tiết dataset, lịch sử update.
- Email thông báo theo sự kiện.
- **Streaming metrics** (Public Preview): backlog tính theo bytes, records, seconds hoặc files, tuỳ nguồn (Kafka, Kinesis, Delta, Auto Loader, Pub/Sub).

**Debug một update lỗi**:
1. Mở ô **Issues** và bấm **View logs** để tới event log.
2. Trên **Graph**, bảng hoặc flow lỗi được tô sáng. Kiểm tra lỗi chỉ ở một bảng hay đã lan xuống các bảng phía sau.
3. Query **event log** (cột `error`, `details`) để có stack trace đầy đủ, vì UI có thể cắt ngắn.
4. Dùng **Refresh failed tables** để chỉ chạy lại bảng lỗi và các bảng phía sau nó.
5. Nếu nghi lỗi do code hoặc cấu hình, chạy **Dry run**: kiểm tra graph và code mà không ghi dữ liệu.
6. Nhớ khác biệt về retry: update chạy theo lịch hoặc qua API tự retry; update chạy từ editor thì không.
7. Lỗi checkpoint streaming không tương thích (sau khi đổi `dropDuplicates()`, aggregation hoặc nguồn) không tự hết khi retry: phải xử lý lại dữ liệu.

> [!question] Checkpoint 4
> Pipeline 10 bảng lỗi ở `silver_orders`. Sửa code xong, làm sao kiểm tra nhanh và chạy lại ít nhất?
>
> **Đáp án:** Chạy **Dry run** để kiểm tra, sau đó dùng **Refresh failed tables**: chỉ `silver_orders` và các bảng phía sau nó chạy lại.

---

## Phần 5 — CDC và SCD với `AUTO CDC`

| SCD | Cách xử lý thay đổi |
| --- | --- |
| **Type 1** | Ghi đè, mất lịch sử. Mặc định của hầu hết data warehouse |
| **Type 2** | Đóng bản ghi cũ bằng effective end date, thêm bản ghi mới. Giữ đủ lịch sử; phổ biến nhất trong thực tế |
| Type 3 | Thêm cột mới (ví dụ `Original ZipCode` và `Current ZipCode`) thay vì thêm dòng |

```sql
CREATE OR REFRESH STREAMING TABLE target
  FLOW AUTO CDC
  FROM stream(cdc_data.users)
  KEYS (userId)
  SEQUENCE BY sequenceNum
  STORED AS SCD TYPE 1;
```

- `KEYS` xác định bản ghi; `SEQUENCE BY` quyết định thứ tự các thay đổi.
- `AUTO CDC ... FROM SNAPSHOT` (Beta) tự suy ra thay đổi bằng cách so sánh các snapshot.
- Biến thể `FLOW REPLACE USING (payment_id) SEQUENCE BY payment_date` giữ dòng mới nhất cho mỗi khoá, dùng khi nguồn gồm các snapshot từng phần.

> [!question] Checkpoint 5
> 1. Bảng khách hàng cần giữ cả địa chỉ cũ khi khách chuyển nhà. Dùng SCD loại nào?
> 2. Trong `AUTO CDC`, cột nào quyết định thay đổi nào thắng khi cùng một khoá có nhiều thay đổi?
>
> **Đáp án:**
> 1. **Type 2**.
> 2. Cột trong `SEQUENCE BY`.

---

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Bài toán: biến dữ liệu thô thành bảng sạch, đáng tin và luôn mới, mà không phải tự viết logic về thứ tự chạy, phần dữ liệu mới hay việc kiểm tra lỗi.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Pipeline (SDP) | Dây chuyền xử lý dữ liệu: chỉ cần mô tả bảng muốn có, hệ thống tự lo thứ tự chạy |
| Streaming table | Sổ ghi chép chỉ thêm dòng mới, mỗi dòng ghi đúng một lần (ví dụ log đơn hàng) |
| Materialized view | Bảng báo cáo tính sẵn, tự cập nhật và luôn khớp với dữ liệu gốc |
| Temporary view | Bảng nháp dùng trong lúc xử lý, không được lưu lại |
| Incremental | Chỉ xử lý phần mới hoặc phần thay đổi |
| Full refresh | Xoá kết quả cũ và tính lại toàn bộ |
| Expectation | Luật kiểm tra chất lượng, ví dụ "tuổi từ 0 đến 120" |
| warn / drop / fail | Khi gặp dòng sai: vẫn giữ nhưng đếm / bỏ dòng đó / dừng cả lần chạy |
| Quarantine | Cách ly các dòng lỗi sang một chỗ riêng để xem lại |
| Event log | Nhật ký chi tiết mọi sự kiện của pipeline |
| CDC | Bắt các thay đổi (thêm, sửa, xoá) từ hệ thống nguồn |
| SCD Type 1 / 2 | Khi thông tin khách hàng đổi: ghi đè và mất lịch sử / giữ cả bản cũ lẫn bản mới |

### Từng bước bằng lời thường

1. Mô tả các bảng cần có. Dữ liệu chỉ có thêm mới (log, đơn hàng) dùng streaming table. Báo cáo cần luôn đúng dùng materialized view.
2. Chọn chạy một lần rồi dừng, hay chạy liên tục. Nên dùng serverless: Databricks lo máy chạy, và báo cáo chỉ phải cập nhật phần thay đổi nên đỡ tốn tiền.
3. Gắn luật chất lượng cho từng bảng và chọn cách xử lý dòng sai: giữ lại, bỏ đi, dừng chạy, hoặc cách ly.
4. Đặt lịch chạy tự động. Khi có lỗi: xem trên sơ đồ bảng nào hỏng, đọc nhật ký, chạy thử khô (dry run), rồi chỉ chạy lại phần hỏng.
5. Khi dữ liệu nguồn có sửa hoặc xoá (ví dụ khách đổi địa chỉ), dùng `AUTO CDC` để áp các thay đổi, và chọn ghi đè (Type 1) hay giữ lịch sử (Type 2).

## Còn thiếu trong gold

Gold không ghi:
- Cú pháp **`STORED AS SCD TYPE 2`** của `AUTO CDC`, các cột lịch sử, và cách xử lý delete hay dữ liệu đến sai thứ tự (gold chỉ có ví dụ Type 1).
- **Streaming join** (stream-static, stream-stream, watermark).
- Cách **query event log**.
- **Flow** và các cài đặt pipeline (target catalog/schema, multi-file editor từng bước).

Bronze nên clip thêm các trang: `ldp/cdc`, `ldp/stateful-processing`, `ldp/monitor-event-logs`, `ldp/multi-file-editor`, `ldp/concepts/flows`.

## Dựa trên

- [[khoa-hoc-data-engineering-with-databricks#Module 3 — Build Data Pipelines with Spark Declarative Pipelines]] — dàn bài
- [[dbx-what-are-pipelines#Pipeline updates]] — 3 bước update, triggered/continuous, editor tắt retry
- [[dbx-what-are-pipelines#Standalone pipelines]] — pipeline MV/ST tự tạo
- [[dbx-what-are-pipelines#Lakeflow Pipelines Editor]] — selective execution
- [[dbx-streaming-tables#Streaming tables for ingestion]] — append-only, đổi query không sửa dòng cũ
- [[dbx-streaming-tables#Streaming table limitations]] — join không tính lại, cần watermark
- [[dbx-materialized-views#Giới thiệu]] — luôn đúng, thường incremental
- [[dbx-materialized-views#Materialized view limitations]]
- [[dbx-what-is-a-view#Temporary views]]
- [[dbx-serverless-vs-classic-compute-for-pipelines#Compare compute options]] — incremental refresh chỉ có trên serverless
- [[dbx-serverless-vs-classic-compute-for-pipelines#When to use classic compute]]
- [[dbx-pipeline-task-for-jobs#Run a pipeline continuously with a continuous job]]
- [[dbx-manage-data-quality-with-pipeline-expectations#Action on invalid record]] — warn/drop/fail
- [[dbx-manage-data-quality-with-pipeline-expectations#Constraint to evaluate]] — điều kiện không được chứa gì
- [[dbx-manage-data-quality-with-pipeline-expectations#Fail on invalid records]] — triggered vs continuous
- [[dbx-manage-data-quality-with-pipeline-expectations#Manage multiple expectations]] — `expect_all` chỉ có ở Python
- [[dbx-manage-data-quality-with-pipeline-expectations#Limitations]] — không dùng với FROM SNAPSHOT, REPLACE WHERE
- [[dbx-expectation-recommendations-and-advanced-patterns#Quarantine invalid records]]
- [[dbx-monitor-pipelines-in-the-ui#Debug a failed pipeline update]] — Issues, event log, Refresh failed tables, Dry run
- [[dbx-monitor-pipelines-in-the-ui#View streaming metrics]]
- [[dbx-create-streaming-table#Examples]] — AUTO CDC SCD Type 1, REPLACE USING
- [[data-engineering-fundamentals/data-modeling#Slowly changing dimension (SCD)]] — Type 1/2/3

## Câu hỏi liên quan

- [[on-tap-module-2-lakeflow-jobs]] — chạy pipeline bằng pipeline task, job continuous
- [[on-tap-module-1-lakeflow-connect]] — ingest vào bronze trước khi dựng pipeline
- [[use-case-ingest-object-storage-copy-into-auto-loader]] — standalone streaming table với `SCHEDULE`
