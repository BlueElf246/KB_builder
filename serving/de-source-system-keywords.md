---
question: "Khi làm dự án xây đường ống dữ liệu, giai đoạn Generation (source systems) và 6 undercurrents có những keyword nào cần nắm?"
asked: 2026-11-27
refreshed: 2026-12-11
topics: [data-engineering-fundamentals]
based_on:
  - data-engineering-fundamentals/de-lifecycle-stages#Generation: source systems  (2026-12-02)
  - data-engineering-fundamentals/de-lifecycle-stages#Đánh giá source system  (2026-12-02)
  - data-engineering-fundamentals/source-systems-main-ideas#Files và unstructured data  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#APIs  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#Application databases (OLTP)  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#OLAP  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#Change Data Capture (CDC)  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#Log encoding  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#Database logs (write-ahead log)  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#CRUD  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#Insert-only  (2026-12-11)
  - data-engineering-fundamentals/source-systems-main-ideas#Các loại thời gian  (2026-12-11)
  - data-engineering-fundamentals/source-systems-practical-details#Database: các cân nhắc chính  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#Nonrelational databases (NoSQL)  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#APIs và REST  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#Webhooks  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#Message queues  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#Event-streaming platforms  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#Làm việc với ai: stakeholders, data contract, SLA/SLO  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#Undercurrents và tác động lên source systems  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#Kết luận chương 5  (2026-12-03)
---

# Keyword cho giai đoạn Generation và 6 undercurrents khi xây pipeline

Trước khi xây pipeline, cần khảo sát source system theo 4 nhóm keyword (loại nguồn, cách dữ liệu thay đổi, đặc tính dữ liệu, con người & cam kết), rồi soát 6 undercurrents (security, data management, DataOps, data architecture, orchestration, software engineering) ngay tại nguồn. Mỗi keyword đi kèm câu hỏi dự án phải trả lời được.

## A. Giai đoạn 1 — Generation (source systems)

### A1. Loại nguồn
| Keyword | Câu hỏi trong dự án |
| --- | --- |
| **OLTP / application database** | Nguồn là DB của app (low latency, high concurrency, ACID)? Chạy analytics thẳng trên OLTP không scale |
| **OLAP** | Nguồn là hệ phân tích, tối ưu scan lớn? |
| **RDBMS vs NoSQL** | Relational hay key-value / document / wide-column / graph / search / time series? Mỗi loại có cách extract riêng (full scan, CDC, reencode) |
| **API: REST / GraphQL / Webhook / gRPC** | Pagination, khối lượng response, retry/timeout? Webhook là "reverse API" |
| **Files / unstructured** | Dữ liệu đến dạng file, văn bản thô? |
| **Logs** | Encoding binary / semi-structured / plain text? Log level, resolution? |
| **Message queue** | Giao trùng, sai thứ tự? *at least once* vs *exactly once*? |
| **Event-streaming platform** | Topic, partition key, replay được không? |
| **Data sharing / third-party** | Dữ liệu từ bên ngoài hoặc chia sẻ qua nền tảng? |

### A2. Cách dữ liệu thay đổi
| Keyword | Câu hỏi |
| --- | --- |
| **CDC** | Có lấy được insert/update/delete gần real time? |
| **Periodic snapshot** | Nếu không CDC thì chụp toàn bảng theo chu kỳ |
| **Database log / WAL** | DB có write-ahead log để dựng CDC? |
| **CRUD vs insert-only** | Nguồn ghi đè hay chỉ thêm dòng? Insert-only giữ lịch sử nhưng bảng phình |
| **Schema: fixed vs schemaless** | DB ép schema hay app tự định nghĩa khi ghi? |
| **Schema evolution** | Nguồn thêm/đổi cột thì xử lý và báo downstream thế nào? |

### A3. Đặc tính dữ liệu
| Keyword | Câu hỏi |
| --- | --- |
| **Velocity / volume** | Events/giây, GB/giờ, kích thước trung bình event? |
| **Late-arriving data** | Có dữ liệu đến muộn, muộn bao lâu? |
| **Duplicate** | Nguồn có sinh bản trùng? |
| **Event / ingestion / process / processing time** | Có gắn timestamp ở mọi bước? |
| **Consistency** | Strong hay eventual consistency? |
| **Index (B-tree, LSM)** | Extract có tận dụng index được không? |
| **Pull frequency** | Kéo bao lâu một lần? |
| **Ảnh hưởng tới nguồn** | Đọc có làm chậm production không? |

### A4. Con người và cam kết
| Keyword | Câu hỏi |
| --- | --- |
| **Systems stakeholders / data stakeholders** | Ai xây hệ thống nguồn, ai sở hữu và cấp quyền dữ liệu? |
| **Data contract** | Lấy dữ liệu gì, full hay incremental, tần suất, đầu mối hai bên? Lưu ở đâu (repo, wiki)? |
| **SLA / SLO** | Kỳ vọng uptime, chất lượng và chỉ số đo (vd uptime 99%)? |
| **Feedback loop** | Team nguồn có báo trước khi đổi schema hoặc server hỏng? |

## B. Sáu undercurrents áp vào source system

| Undercurrent | Keywords | Câu hỏi / việc cần làm |
| --- | --- | --- |
| **Security** | encryption at rest / in transit, VPN vs public internet, key manager, password manager, SSO, IAM role, least privilege, "trust but verify" | Nguồn có mã hóa? Kết nối qua đâu? Credential cất ở đâu để không lộ trong code? Có tin nguồn không? |
| **Data management** | data governance, data quality, schema change, MDM, golden record, privacy / obfuscation, retention, regulatory, data catalog, lineage | Ai quản trị dữ liệu nguồn? Kỳ vọng chất lượng đã thống nhất? Raw hay đã obfuscate, giữ bao lâu? Có được phép truy cập theo quy định? |
| **DataOps** | uptime monitoring, observability, automation decoupling, incident response, backfill, schema conformance, alerting | Nguồn offline thì pipeline làm gì? Kế hoạch backfill? Automation phía nguồn có làm gãy pipeline (nếu có thì decouple)? Dữ liệu đúng schema, được hash theo chính sách? |
| **Data architecture** | reliability, durability, availability, MTTR, blast radius, breaking change, SLA | Nguồn hỏng bao lâu một lần, sửa mất bao lâu? Mất zone/region thì sao? Ai thông báo breaking change? |
| **Orchestration** | cadence, frequency, network access, authentication, Kubernetes, Airflow, tight coupling | Dữ liệu theo lịch cố định? Orchestrator truy cập được nguồn? Dùng chung cluster với team app không (rủi ro tight coupling)? |
| **Software engineering** | networking (HTTPS/SSH/VPN), credentials, REST/GraphQL pagination, DB driver, retry/timeout, parallelization, deployment, custom connector | Code tới được network nguồn? Xử lý pagination, retry, song song? Deploy thay đổi thế nào? Không có connector (Fivetran, Airbyte, Matillion) thì tự viết |

## C. Checklist kickoff ("Đánh giá source system")

Nguồn là gì · lưu lâu dài hay tạm thời · tốc độ sinh dữ liệu · null/lỗi định dạng · duplicate · dữ liệu muộn · schema & join · tần suất pull · snapshot hay CDC · ai cung cấp · đọc có ảnh hưởng nguồn · upstream dependency · có check dữ liệu muộn/thiếu.

Gold không ghi template data contract hay danh sách công cụ cụ thể cho từng keyword ngoài các tên nêu trên.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Trước khi xây "đường ống" dữ liệu, phải hiểu "giếng nước" — nơi dữ liệu sinh ra. Giếng thường thuộc team khác, nên phải hỏi kỹ và thỏa thuận ngay từ đầu.

### Từ điển thuật ngữ
| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Source system | Hệ thống nơi dữ liệu phát sinh (app bán hàng, cảm biến…) |
| CDC | Chỉ lấy phần thay đổi (thêm, sửa, xóa) thay vì chép lại toàn bộ |
| Snapshot | Chụp toàn bộ dữ liệu tại một thời điểm |
| Data contract | Văn bản thỏa thuận lấy dữ liệu gì, bao lâu một lần, ai liên hệ |
| SLA / SLO | Cam kết chất lượng dịch vụ / con số đo cam kết đó (vd hoạt động 99% thời gian) |
| Partition key | Khóa chia luồng dữ liệu thành nhiều làn chạy song song |
| Backfill | Lấy bù dữ liệu bị thiếu khi nguồn hoạt động lại |

### Từng bước bằng lời thường
1. Xác định dữ liệu đến từ đâu và theo dạng nào: database, API, file hay luồng sự kiện.
2. Hỏi dữ liệu thay đổi ra sao, đến nhanh cỡ nào, có trùng hay đến muộn không.
3. Ký "hợp đồng dữ liệu" với chủ nguồn để được báo trước khi họ thay đổi.
4. Soát sáu nền tảng ngay tại nguồn: kết nối an toàn và không lộ mật khẩu (bảo mật); ai chịu trách nhiệm, có được phép dùng (quản trị); nguồn sập thì làm gì, lấy bù thế nào (vận hành); nguồn có ổn định không (kiến trúc); lịch lấy dữ liệu (điều phối); tự viết phần kết nối khi công cụ không hỗ trợ (lập trình).

## Dựa trên
- [[de-lifecycle-stages#Generation: source systems]] — định nghĩa source system, DE không sở hữu nguồn
- [[de-lifecycle-stages#Đánh giá source system]] — bộ câu hỏi kickoff, schemaless vs fixed schema
- [[source-systems-main-ideas#Application databases (OLTP)]], [[source-systems-main-ideas#OLAP]] — loại nguồn
- [[source-systems-main-ideas#Files và unstructured data]], [[source-systems-main-ideas#APIs]], [[source-systems-main-ideas#Log encoding]] — loại nguồn
- [[source-systems-main-ideas#Change Data Capture (CDC)]], [[source-systems-main-ideas#Database logs (write-ahead log)]], [[source-systems-main-ideas#CRUD]], [[source-systems-main-ideas#Insert-only]] — cách dữ liệu thay đổi
- [[source-systems-main-ideas#Các loại thời gian]] — event/ingestion/process/processing time
- [[source-systems-practical-details#Database: các cân nhắc chính]], [[source-systems-practical-details#Nonrelational databases (NoSQL)]] — index, consistency, loại DB
- [[source-systems-practical-details#APIs và REST]], [[source-systems-practical-details#Webhooks]] — API
- [[source-systems-practical-details#Message queues]], [[source-systems-practical-details#Event-streaming platforms]] — queue, topic, partition key
- [[source-systems-practical-details#Làm việc với ai: stakeholders, data contract, SLA/SLO]] — con người và cam kết
- [[source-systems-practical-details#Undercurrents và tác động lên source systems]] — bảng 6 undercurrents
- [[source-systems-practical-details#Kết luận chương 5]] — hợp tác với team nguồn

## Câu hỏi liên quan
- [[fode-chuong-1-ke-chuyen]] — chương 1: định nghĩa data engineering và lifecycle
