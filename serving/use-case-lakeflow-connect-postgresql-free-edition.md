---
question: "Use-case: ingest bảng PostgreSQL vào Databricks Free Edition bằng Lakeflow Connect — làm thế nào, incremental chạy ra sao, tối ưu và đổi schema thế nào?"
asked: 2026-12-03
refreshed: 2026-12-03
topics: [databricks-docs, ai-coding-agents]
based_on:
  - databricks-docs/dbx-ingest-database-changes-with-change-data-capture#How the pipeline works  (2026-12-03)
  - databricks-docs/dbx-ingest-database-changes-with-change-data-capture#Requirements  (2026-12-03)
  - databricks-docs/dbx-ingest-database-changes-with-change-data-capture#Create the CDC pipeline  (2026-12-03)
  - databricks-docs/dbx-ingest-data-from-databases-and-saas-applications#Choose CDC or query-based ingestion  (2026-12-03)
  - databricks-docs/dbx-lakeflow-connect-connector-concepts#Incremental ingestion  (2026-12-03)
  - databricks-docs/dbx-lakeflow-connect-connector-concepts#Orchestration  (2026-12-03)
  - databricks-docs/dbx-managed-connector-faqs#Can an ingestion gateway run in a serverless-only workspace?  (2026-12-03)
  - databricks-docs/dbx-managed-connector-faqs#How do managed connectors handle schema evolution?  (2026-12-03)
  - databricks-docs/dbx-managed-connector-faqs#Can I use ALTER to modify streaming tables or materialized views created by managed ingestion pipelines?  (2026-12-03)
  - databricks-docs/dbx-managed-connector-faqs#How do I read a destination table incrementally in a downstream pipeline?  (2026-12-03)
  - databricks-docs/dbx-managed-connector-faqs#How does row filtering handle rows or queries that change after the initial load?  (2026-12-03)
  - databricks-docs/dbx-connect-to-external-databases-and-catalogs#Query federation compared to catalog federation  (2026-11-30)
  - databricks-docs/dbx-unity-catalog-connections#Create a connection  (2026-11-30)
  - databricks-docs/dbx-fully-refresh-target-tables#Full refresh behavior (SaaS and query-based connectors)  (2026-11-30)
  - databricks-docs/dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Step 1: Define variables and load CSV file  (2026-12-03)
  - databricks-docs/dbx-best-practices-delta-lake#Improve performance for Delta Lake merge  (2026-11-30)
  - databricks-docs/dbx-use-liquid-clustering-for-tables#When to use liquid clustering  (2026-11-30)
  - databricks-docs/dbx-use-liquid-clustering-for-tables#Key selection guidelines  (2026-11-30)
  - databricks-docs/dbx-use-liquid-clustering-for-tables#Supported data types  (2026-11-30)
  - databricks-docs/dbx-use-liquid-clustering-for-tables#Size thresholds for clustering  (2026-11-30)
  - databricks-docs/dbx-use-liquid-clustering-for-tables#Streaming workloads  (2026-11-30)
  - databricks-docs/dbx-use-liquid-clustering-for-tables#How automatic liquid clustering works  (2026-11-30)
  - databricks-docs/dbx-predictive-optimization-for-unity-catalog-managed-tables#Giới thiệu  (2026-11-30)
  - ai-coding-agents/sdd-wms-audit-plan#Plan: Summary  (2026-11-26)
  - ai-coding-agents/sdd-wms-audit-plan#Plan: Technical Context  (2026-11-26)
  - ai-coding-agents/sdd-wms-audit-plan#Research: Câu hỏi còn mở  (2026-11-26)
data_snapshot: "Workspace Free Edition (profile CLI dbc-66b44822-7fe7), pipeline tester_thui_nha (068f8357-…): spec, event_log(), query history + query plan của REFRESH e60c8889-…, DESCRIBE DETAIL prod.dev_bronze.videos_batch_public; truy vấn của user trên public.videos (Lakebase). Chạy 2026-12-03."
web_sources_not_in_gold:
  - https://docs.databricks.com/aws/en/getting-started/free-edition-limitations
  - https://docs.databricks.com/aws/en/catalogs/create-catalog
  - https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/query-based-overview
  - https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/query-based-pipeline
---

# Use-case: ingest PostgreSQL vào Databricks Free Edition bằng Lakeflow Connect

**Kết quả:** trên Free Edition, ingest PostgreSQL chạy được bằng **connector query-based** (không gateway, chạy serverless) với nguồn là **Lakebase Postgres**; CDC thì không. Cursor `updated_at` hoạt động đúng: nguồn chỉ trả các dòng đổi; con số ~23k "Rows read" trên UI là do bước MERGE quét **bảng đích** Delta, không phải đọc full PostgreSQL. Bảng đích là bronze đầy đủ do pipeline quản lý — tối ưu, retention, clustering đặt ở tầng sau.

> [!note] Ba loại nguồn trên trang này
> - **Gold** — mọi mục có trích dẫn trong `## Dựa trên`.
> - **Quan sát thực tế** (`data_snapshot`) — số liệu đo trên workspace của user, đánh dấu 🔎.
> - **Docs web chưa có trong gold** (`web_sources_not_in_gold`) — đánh dấu 🌐; cần clip vào bronze để thành kiến thức của vault.

---

## 1. Bối cảnh

| Mục | Giá trị |
| --- | --- |
| Workspace | Databricks **Free Edition** (AWS, chỉ có serverless) |
| Nguồn | 🔎 PostgreSQL **Lakebase** (`ep-…database.us-east-2.cloud.databricks.com`), foreign catalog `databricks_postgres` / `lakebase_pg`, schema `public`, bảng `videos` (23.145 dòng), `channels` |
| Connection | `abc`, `TYPE POSTGRESQL` (gold: `CREATE CONNECTION` hỗ trợ `POSTGRESQL`) |
| Pipeline | 🔎 `tester_thui_nha`, ingestion pipeline, channel PREVIEW, query-based, cursor `updated_at`, PK `video_id` / `channel_id` |
| Bảng đích | `prod.dev_bronze.videos_batch_public`, `channels_batch_public` (streaming table) |

## 2. Hành trình và các lỗi gặp

| # | Bước | Chuyện xảy ra | Giải thích / cách xử lý |
| --- | --- | --- | --- |
| 1 | Tìm Data Ingestion | Mục nằm ở sidebar, nhóm **Data Engineering** | Wizard: Connection → Ingestion setup → Source → Destination → Schedules |
| 2 | Tạo pipeline lần đầu | Lỗi *"Default Storage for Unity Catalog is not supported on LakeFlow Connect pipelines"* | 🌐 Catalog mặc định của Free Edition dùng Default Storage; Lakeflow Connect cần catalog có managed location riêng (`CREATE CATALOG … MANAGED LOCATION`, cần external location). 🔎 Pipeline chạy được với catalog đích `prod` |
| 3 | Chọn CDC hay query-based | CDC không dùng được | Gold: gateway CDC cần **classic compute**, không chạy trong workspace chỉ serverless. 🌐 Free Edition liệt kê "CDC database connectors" là không hỗ trợ. Query-based không cần gateway → chạy được |
| 4 | Tạo foreign catalog từ connection | Hỏi: khác gì ingest? | Đó là **Lakehouse Federation** (query federation): dữ liệu ở lại PostgreSQL, query đẩy xuống qua JDBC, chỉ đọc; hợp ad hoc / PoC. Gold: khi nguồn hỗ trợ cả hai, chọn Lakeflow Connect nếu ưu tiên hiệu năng dữ liệu lớn, độ trễ thấp |
| 5 | Chọn cursor column | "Batch Snapshot" là gì? | 🌐 Docs không có tên này; docs ghi: không chọn cursor tăng dần ⇒ **full load mỗi lần chạy**. Có cột `updated_at` thì chọn nó |
| 6 | Sửa 1 dòng, chạy lại | UI báo Rows read ~23k | Xem mục 3 — không phải đọc full nguồn |

## 3. Incremental thật sự chạy thế nào (đo bằng CLI)

🔎 Event log + query plan của pipeline (giờ UI = UTC+7):

| Lần chạy (giờ VN) | Đọc từ PostgreSQL | Upserted | Rows read (UI) | Vì sao |
| --- | --- | --- | --- | --- |
| 04:33 | 23.145 | 23.145 | — | Lần đầu: load full, lập high-water mark |
| 04:43 · 04:53 | 1 | 1 | 23.255 (04:43; 04:53 không xem) | Có dòng mới → MERGE quét bảng đích |
| 04:58 | 0 | – | 0 | Không có gì > mốc → bỏ qua MERGE |
| 05:01 (sửa 3 dòng) | **3** (`Rdd Scan` nguồn = 3) | 3 | 23.175 | `Scan prod.dev_bronze.videos_batch_public` = **23.145** dòng; `rows_scanned` 46.310 (bảng đích quét ~2 lần) |

- Gold: lần đầu ingest toàn bộ, các lần sau chỉ phần đổi (*Incremental ingestion*). 🌐 Query-based: lưu high-water mark, lần sau lọc `cursor > last_value`; cursor phải là timestamp/số **tăng dần**; dòng bị sửa phải tăng `updated_at` mới được lấy.
- 🔎 Bảng đích: 2 file, 6,2 MB, không clustering, **deletion vectors bật** (MERGE chỉ ghi ~40 KB).
- Hạn chế: query-based chỉ lấy **trạng thái mới nhất** lúc truy vấn, mất trạng thái trung gian (gold, bảng CDC vs query-based). 🌐 Dòng bị xoá ở nguồn không tự phát hiện; cần `deletion_condition` (soft delete) qua API.

## 4. Tối ưu khi bảng lớn dần

**Bảng nào?** Bảng **đích** (nơi MERGE quét). Bảng nguồn PostgreSQL không có liquid clustering; nếu lọc `updated_at` ở nguồn chậm thì xử lý phía Postgres (gold không ghi).

**Gold nói gì về MERGE và clustering:**
- Mặc định `merge` **tìm trong toàn bộ bảng đích**; cách giảm đầu tiên là **thêm ràng buộc đã biết vào điều kiện khớp** (vd theo ngày). Thêm: gộp file nhỏ, optimized writes, tự chỉnh kích thước file, **Low Shuffle Merge** (giữ layout liquid clustering ở phần không sửa).
- Liquid clustering: khuyên cho mọi bảng mới, cả streaming table; đặc biệt có lợi với cột **cardinality cao**; kiểu **String** được phép làm key (vd `video_id = 'FbdtDu2t2kg'`); key phải có thống kê (mặc định 32 cột đầu); bảng < 10 TB dùng 1–2 key.
- Ngưỡng cluster-on-write (bảng UC managed): 1 key **64 MB**, 2 key 256 MB, 3 key 512 MB, 4 key 1 GB mỗi transaction; streaming chỉ cluster lúc ghi khi bật `eagerClustering.streaming` và 1 trong 5 lần cập nhật gần nhất vượt ngưỡng → bảng ghi nhỏ giọt dựa vào `OPTIMIZE`.
- Automatic liquid clustering có thể không chọn key khi bảng *quá nhỏ*; predictive optimization tự chạy `OPTIMIZE` / `VACUUM` / `ANALYZE` cho bảng UC managed, bật mặc định.
- **Gold không ghi:** ngưỡng "đủ lớn" để MERGE bỏ qua file; MERGE của connector có tự prune file theo clustering key không; cách đặt clustering cho bảng của managed ingestion (`ALTER` trên bảng này không có `CLUSTER BY`); predictive optimization có áp cho bảng đích của managed ingestion không.

**Kết luận cho use-case:** 6 MB / 2 file → chưa cần tối ưu. Khi lớn: theo dõi số file và `rows_scanned` của MERGE; tối ưu ở tầng sau.

## 5. Bảng bronze (đích) — được và không được làm gì

| | Việc |
| --- | --- |
| ❌ Không | Tự `INSERT/UPDATE/DELETE`, cắt retention 7 ngày, đổi layout — pipeline MERGE theo PK và **full refresh** (query-based: xoá data + state, nạp lại toàn bộ) sẽ ghi đè; cắt 7 ngày làm mất video không đổi trong 7 ngày |
| ✅ Được (gold) | `ALTER STREAMING TABLE`: comment cột, tag, column mask, row filter (quyền xem — dữ liệu vẫn còn, MERGE vẫn quét) |
| 👀 Vận hành | Theo dõi event log; full refresh khi có sự cố schema; đổi cấu hình (bảng, cursor, PK, cột) trong **pipeline**, không trên bảng |
| ➡️ Tầng sau | Retention, cửa sổ 7 ngày, clustering riêng, logic nghiệp vụ: đọc bronze bằng **change data feed** (bật sẵn cho mọi bảng đích) + `AUTO CDC`, hoặc **materialized view**. Streaming read thẳng bảng đích SCD1/2 sẽ **lỗi** ở commit MERGE (trừ khi `skipChangeCommits`, khi đó mất update/delete) |

**So với kiến trúc công ty (WMS audit trail, gold):** fact `vac_dw.fact_wms_audit_log` đọc stg `lc_stg.lc_audit_log_audit_log` theo cửa sổ `ingestedAt [fromDate, toDate)`, upsert theo `audit_id`, partition theo `occurred_date_vn`, retention *"không xóa dữ liệu"*. Stg giữ 7 ngày (thông tin từ user, gold không ghi) được vì **lịch sử nằm ở fact**. Áp vào use-case: muốn chỉ giữ 7 ngày thì phải có bảng lịch sử phía sau.

## 6. Thay đổi DDL ở nguồn (gold: schema evolution của managed connector)

| Thay đổi | Hành vi |
| --- | --- |
| Thêm cột | Lấy tự động ở **lần chạy kế tiếp** (lịch hay bấm tay như nhau); dòng có trước để trống |
| Xoá cột | Không xoá ở đích, đánh dấu *inactive*; cột trùng tên xuất hiện lại → pipeline lỗi → full refresh hoặc drop cột inactive |
| Thêm/xoá bảng (khi ingest cả schema) | Tự lấy / đánh dấu *inactive* |
| Đổi tên, đổi kiểu | Tuỳ connector (SQL Server cần full refresh); **gold không ghi PostgreSQL** |

Điều kiện: connector hỗ trợ automated schema evolution (xem *Feature availability* — chưa có trong gold) và chưa giới hạn danh sách cột (🔎 spec `tester_thui_nha` không khai cột). Suy luận (gold không ghi): với cursor, dòng cũ chỉ có giá trị cột mới khi `updated_at` của nó tăng hoặc khi full refresh.

## 7. Bài học

1. Free Edition: chỉ query-based connector, catalog đích phải hợp với Lakeflow Connect; nguồn Lakebase đi được dù mạng ra ngoài bị giới hạn.
2. "Rows read" trên UI gộp cả bảng đích của MERGE — muốn biết nguồn trả bao nhiêu dòng, xem query plan (`Rdd Scan` nguồn) hoặc event log `num_upserted_rows`.
3. Lần đầu luôn full load; mỗi lần tạo pipeline mới, đổi cursor hoặc full refresh cũng vậy.
4. Bronze giữ đầy đủ, không sửa tay; tối ưu và retention ở tầng sau.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Bài toán: sao chép dữ liệu video/kênh YouTube từ một cơ sở dữ liệu vận hành (PostgreSQL) sang nền tảng phân tích Databricks bản miễn phí, sao cho mỗi lần chỉ lấy phần thay đổi, và biết cách giữ hệ thống chạy ổn khi dữ liệu lớn lên.

### Từ điển thuật ngữ
| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Lakeflow Connect | Công cụ "ống nối" có sẵn để kéo dữ liệu từ hệ thống khác vào Databricks |
| Connector query-based | Ống nối hỏi thẳng cơ sở dữ liệu theo lịch: "có gì mới từ lần trước không?" |
| CDC | Đọc nhật ký thay đổi của cơ sở dữ liệu; cần máy chạy liên tục — bản miễn phí không có |
| Cursor column (`updated_at`) | Cột "thời điểm sửa gần nhất" dùng làm mốc để chỉ lấy dòng mới/sửa |
| High-water mark | Mốc lớn nhất đã lấy; lần sau chỉ lấy dòng có mốc lớn hơn |
| Bronze / bảng đích | Bản sao đầy đủ của dữ liệu nguồn trong Databricks |
| MERGE | Gộp dòng mới vào bảng có sẵn: dòng đã có thì cập nhật, chưa có thì thêm |
| Liquid clustering | Sắp xếp dữ liệu trong file theo một cột để khi tìm thì bỏ qua được nhiều file |
| Federation (foreign catalog) | Xem dữ liệu tại chỗ ở hệ thống nguồn, không sao chép |
| Full refresh | Xoá và nạp lại toàn bộ một bảng |

### Từng bước bằng lời thường
1. Lưu thông tin đăng nhập cơ sở dữ liệu vào một "connection", chọn bảng cần lấy và nơi lưu.
2. Bản miễn phí không chạy được kiểu đọc nhật ký thay đổi, nên dùng kiểu hỏi theo lịch, lấy cột "thời điểm sửa" làm mốc.
3. Lần đầu lấy hết 23 nghìn dòng; các lần sau chỉ lấy vài dòng vừa sửa — kiểm chứng bằng nhật ký chạy.
4. Con số "23 nghìn dòng đã đọc" trên màn hình là do bước gộp phải dò lại bảng đích trong Databricks để tìm dòng cần cập nhật, không phải đọc lại cơ sở dữ liệu nguồn.
5. Bảng đích hiện nhỏ nên chưa cần tối ưu. Khi lớn, việc sắp xếp dữ liệu và giới hạn thời gian lưu nên làm ở bảng phía sau, giống công ty đang làm: bảng tạm giữ 7 ngày, bảng sự kiện giữ lịch sử.
6. Thêm cột ở nguồn thì lần chạy kế tiếp tự có cột mới; xoá hoặc đổi tên cột cần xem kỹ, có thể phải nạp lại toàn bộ bảng.

## Còn thiếu trong gold (nên clip vào bronze)
- *Free Edition limitations*, *Create catalogs* (Default Storage), *Query-based connectors* (cursor, high-water mark, deletion), *Query-based pipeline* (không cursor ⇒ full load).
- Trang *PostgreSQL connector* (Feature availability: schema evolution, đổi tên/đổi kiểu cột) và *PostgreSQL source setup*.
- *Row filtering* (trường hợp biên khi dòng trượt khỏi điều kiện lọc).

## Dựa trên
- [[databricks-docs/dbx-ingest-database-changes-with-change-data-capture#How the pipeline works]] — gateway + pipeline + bảng đích của CDC
- [[databricks-docs/dbx-ingest-database-changes-with-change-data-capture#Requirements]] — yêu cầu serverless, quyền, staging
- [[databricks-docs/dbx-ingest-database-changes-with-change-data-capture#Create the CDC pipeline]] — các bước wizard
- [[databricks-docs/dbx-ingest-data-from-databases-and-saas-applications#Choose CDC or query-based ingestion]] — bảng CDC vs query-based
- [[databricks-docs/dbx-lakeflow-connect-connector-concepts#Incremental ingestion]] — lần đầu full, sau incremental
- [[databricks-docs/dbx-lakeflow-connect-connector-concepts#Orchestration]] — mỗi lịch là một job
- [[databricks-docs/dbx-managed-connector-faqs#Can an ingestion gateway run in a serverless-only workspace?]] — gateway cần classic compute
- [[databricks-docs/dbx-managed-connector-faqs#How do managed connectors handle schema evolution?]] — thêm/xoá cột, bảng
- [[databricks-docs/dbx-managed-connector-faqs#Can I use ALTER to modify streaming tables or materialized views created by managed ingestion pipelines?]] — ALTER được phép
- [[databricks-docs/dbx-managed-connector-faqs#How do I read a destination table incrementally in a downstream pipeline?]] — CDF + AUTO CDC, MV, skipChangeCommits
- [[databricks-docs/dbx-managed-connector-faqs#How does row filtering handle rows or queries that change after the initial load?]] — row filtering có trường hợp biên
- [[databricks-docs/dbx-connect-to-external-databases-and-catalogs#Query federation compared to catalog federation]] — federation vs Lakeflow Connect
- [[databricks-docs/dbx-unity-catalog-connections#Create a connection]] — `TYPE POSTGRESQL`
- [[databricks-docs/dbx-fully-refresh-target-tables#Full refresh behavior (SaaS and query-based connectors)]] — full refresh xoá data + state
- [[databricks-docs/dbx-tutorial-load-and-transform-data-using-apache-spark-dataframes#Step 1: Define variables and load CSV file]] — Free Edition giới hạn mạng ra ngoài
- [[databricks-docs/dbx-best-practices-delta-lake#Improve performance for Delta Lake merge]] — merge quét toàn bảng, cách giảm
- [[databricks-docs/dbx-use-liquid-clustering-for-tables#When to use liquid clustering]] — khi nào dùng, cardinality cao
- [[databricks-docs/dbx-use-liquid-clustering-for-tables#Key selection guidelines]] — số key, cột phải có thống kê
- [[databricks-docs/dbx-use-liquid-clustering-for-tables#Supported data types]] — String được phép
- [[databricks-docs/dbx-use-liquid-clustering-for-tables#Size thresholds for clustering]] — ngưỡng 64 MB…1 GB
- [[databricks-docs/dbx-use-liquid-clustering-for-tables#Streaming workloads]] — cluster khi ghi streaming
- [[databricks-docs/dbx-use-liquid-clustering-for-tables#How automatic liquid clustering works]] — bảng quá nhỏ có thể không chọn key
- [[databricks-docs/dbx-predictive-optimization-for-unity-catalog-managed-tables#Giới thiệu]] — tự chạy OPTIMIZE/VACUUM/ANALYZE
- [[ai-coding-agents/sdd-wms-audit-plan#Plan: Summary]] — fact đọc stg theo `ingestedAt`
- [[ai-coding-agents/sdd-wms-audit-plan#Plan: Technical Context]] — fact tăng dần, partition `occurred_date_vn`
- [[ai-coding-agents/sdd-wms-audit-plan#Research: Câu hỏi còn mở]] — Q7 retention: không xoá dữ liệu

## Câu hỏi liên quan
- [[on-tap-module-1-lakeflow-connect]] — lý thuyết Module 1 (managed connector, CDC vs query-based)
- [[wms-audit-uat-table-report-readiness]] — bảng stg audit log ở công ty
