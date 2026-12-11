---
question: "Các khó khăn khi ingest dữ liệu từ API là gì?"
asked: 2026-11-30
refreshed: 2026-12-11
topics: [data-engineering-fundamentals]
based_on:
  - data-engineering-fundamentals/ways-to-ingest-data#APIs  (2026-12-09)
  - data-engineering-fundamentals/ways-to-ingest-data#Managed data connectors  (2026-12-09)
  - data-engineering-fundamentals/ways-to-ingest-data#Webhooks  (2026-12-09)
  - data-engineering-fundamentals/ways-to-ingest-data#Web interface và web scraping  (2026-12-09)
  - data-engineering-fundamentals/ways-to-ingest-data#Undercurrents: security, data management và schema changes  (2026-12-09)
  - data-engineering-fundamentals/ways-to-ingest-data#DataOps: monitoring ingestion  (2026-12-09)
  - data-engineering-fundamentals/ways-to-ingest-data#Data-quality tests  (2026-12-09)
  - data-engineering-fundamentals/source-systems-main-ideas#APIs  (2026-12-11)
  - data-engineering-fundamentals/source-systems-practical-details#APIs và REST  (2026-12-03)
  - data-engineering-fundamentals/source-systems-practical-details#Làm việc với ai: stakeholders, data contract, SLA/SLO  (2026-12-03)
  - data-engineering-fundamentals/ingestion-considerations#Schema, data types và metadata  (2026-12-02)
  - data-engineering-fundamentals/ingestion-considerations#Message/stream: schema evolution, late data, ordering  (2026-12-02)
---

# Các khó khăn khi ingest dữ liệu từ API là gì?

**Khó nhất là không có chuẩn chung:** mỗi API một kiểu, nên data engineer phải tự viết và bảo trì code kết
nối cho từng nguồn — phần "plumbing" nặng nhọc nhưng không tạo khác biệt (undifferentiated heavy lifting).

| # | Khó khăn | Gold ghi gì |
| --- | --- | --- |
| 1 | Không có chuẩn trao đổi dữ liệu | Tổ chức có thể có hàng trăm nguồn ngoài (SaaS, đối tác); mỗi nguồn tốn thời gian đọc tài liệu, liên lạc chủ dữ liệu, viết và bảo trì code kết nối. |
| 2 | API vẫn để lộ độ phức tạp dữ liệu | Lý thuyết API giúp ingest dễ hơn, thực tế nhiều API vẫn để lộ độ phức tạp; dù có framework, vẫn tốn công duy trì kết nối tự viết. |
| 3 | REST không phải đặc tả đầy đủ | Người dùng API phải có nhiều domain knowledge; mức abstraction khác nhau rất lớn — từ lớp vỏ mỏng bảo vệ hệ thống đến REST data API thiết kế công phu cho analytics. |
| 4 | Phải hiểu schema bên dưới | Có vendor cung cấp phương thức báo cáo thân thiện cho analytics; có API chỉ là lớp vỏ mỏng, buộc phải hiểu nội bộ ứng dụng. |
| 5 | Nhiều API không có client library/connector | Data engineer phải tự hiểu cấu trúc dữ liệu, viết code extract, chọn chiến lược đồng bộ. |
| 6 | Schema/payload đổi không báo trước | Ví dụ API bên thứ ba đổi payload event; công cụ tự cập nhật bảng đích vẫn có thể làm gãy pipeline phía sau staging. Regression nguy hiểm nhất là thầm lặng: dữ liệu bên thứ ba đổi không ai biết, metric bị méo. |
| 7 | Phụ thuộc hệ thống ngoài tầm kiểm soát | Được cảnh báo outage thế nào, kế hoạch ứng phó ra sao? Một trường hợp lỗi ingestion **6 tháng** không ai phát hiện. |
| 8 | Webhook ("reverse API") dễ giòn | Consumer phải tự dựng endpoint, tự ingest, aggregate, lưu từng request; kiến trúc dễ giòn, khó bảo trì, kém hiệu quả. |
| 9 | Bảo mật khi truyền | Qua internet công cộng phải mã hóa — luôn mã hóa dữ liệu khi truyền. |

**Cách gold đề xuất xử lý**

- **Đừng tái phát minh**: dùng API client library của vendor, managed data connector, hoặc data sharing
  (BigQuery, Snowflake, Redshift, S3). Managed service trông đắt nhưng hãy tính giá trị thời gian và
  opportunity cost.
- **Chỉ tự viết cho API chưa được framework hỗ trợ tốt**; khi đó áp dụng software development (version
  control, continuous delivery, automated testing) và orchestration framework để giảm gánh nặng vận hành.
- **Data contract** với chủ nguồn: dữ liệu nào, full hay incremental, tần suất, đầu mối hai bên; kèm
  SLA/SLO và feedback loop để được báo trước khi schema thay đổi. Với schema evolution: schema registry,
  dead-letter queue, và trao đổi thường xuyên với upstream.
- **Monitor từ đầu**: uptime, latency, data volume; thêm data-quality test để bắt regression thầm lặng.

**Gold không ghi** các khó khăn kỹ thuật cụ thể khi gọi API như xác thực / token hết hạn, rate limit,
phân trang, retry và idempotency khi gọi lại (chỉ phần web scraping nhắc điều tiết lưu lượng, tránh bị chặn
IP). Cần thêm tài liệu về thiết kế API connector vào `bronze/` để KB trả lời được các ý này.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Công ty muốn gom dữ liệu từ nhiều phần mềm và đối tác bên ngoài về một chỗ để phân tích, nhưng mỗi bên
"mở cửa" theo một kiểu riêng, nên việc lấy dữ liệu tốn công, dễ hỏng và khó giữ ổn định.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| API | "Cửa giao dịch" một phần mềm mở ra để phần mềm khác xin dữ liệu |
| Ingest | Đưa dữ liệu từ nguồn về kho của mình |
| Connector | Bộ chuyển đổi làm sẵn để nối với một nguồn cụ thể |
| Webhook | Nguồn chủ động "gọi" báo cho mình khi có sự kiện, thay vì mình phải hỏi |
| Schema | Cấu trúc dữ liệu: có những trường nào, mỗi trường kiểu gì |
| Data contract | Thỏa thuận bằng văn bản với bên cung cấp: đưa dữ liệu gì, bao lâu một lần, ai liên hệ |
| SLA / SLO | Cam kết chất lượng dịch vụ / con số đo cam kết đó (ví dụ "uptime 99%") |
| Regression thầm lặng | Dữ liệu sai dần mà báo cáo vẫn chạy, không ai nhận ra |

### Từng bước bằng lời thường

1. **Mỗi nguồn một kiểu**: không có "ổ cắm chung", nên mỗi nguồn cần người đọc hướng dẫn, hỏi bên cung cấp,
   viết và giữ cho phần kết nối chạy được.
2. **Cửa mở nhưng hàng bên trong rối**: có nguồn đưa dữ liệu gọn cho phân tích; có nguồn chỉ "mở hé", buộc
   mình phải hiểu cách phần mềm của họ vận hành.
3. **Bên cung cấp đổi mà không báo**: họ thêm hay đổi trường thì báo cáo phía mình có thể sai lệch âm thầm —
   đây là loại lỗi khó phát hiện nhất.
4. **Phụ thuộc người khác**: nguồn ngừng hoạt động thì mình phải biết sớm và có phương án; từng có trường hợp
   dữ liệu không về suốt 6 tháng mà không ai hay.
5. **Cách giảm khó**: ưu tiên giải pháp làm sẵn thay vì tự xây, ký thỏa thuận rõ với bên cung cấp, và theo dõi
   dữ liệu liên tục ngay từ ngày đầu.

## Dựa trên

- [[ways-to-ingest-data#APIs]] — không có chuẩn trao đổi, ba xu hướng cải thiện, đừng tái phát minh, khi nào tự viết
- [[ways-to-ingest-data#Managed data connectors]] — outsource phần "plumbing"
- [[ways-to-ingest-data#Webhooks]] — reverse API dễ giòn, khó bảo trì
- [[ways-to-ingest-data#Web interface và web scraping]] — điều tiết lưu lượng, tránh bị chặn IP (chỉ cho scraping)
- [[ways-to-ingest-data#Undercurrents: security, data management và schema changes]] — mã hóa khi truyền, schema change
- [[ways-to-ingest-data#DataOps: monitoring ingestion]] — phụ thuộc bên thứ ba, lỗi 6 tháng, monitor uptime/latency/volume
- [[ways-to-ingest-data#Data-quality tests]] — regression thầm lặng, dữ liệu bên thứ ba đổi không ai biết
- [[source-systems-main-ideas#APIs]] — API vẫn để lộ độ phức tạp dữ liệu
- [[source-systems-practical-details#APIs và REST]] — REST không phải đặc tả đầy đủ, thiếu client library
- [[source-systems-practical-details#Làm việc với ai: stakeholders, data contract, SLA/SLO]] — data contract, SLA/SLO, feedback loop
- [[ingestion-considerations#Schema, data types và metadata]] — API là lớp vỏ mỏng, phát hiện schema change
- [[ingestion-considerations#Message/stream: schema evolution, late data, ordering]] — API bên thứ ba đổi payload, schema registry, dead-letter queue

## Câu hỏi liên quan

- [[de-source-system-keywords]] — keyword khảo sát source system (loại nguồn, data contract, SLA) khi xây pipeline
