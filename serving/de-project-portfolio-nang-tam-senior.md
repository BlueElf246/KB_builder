---
question: "Junior DE muốn build một project DE chuyên nghiệp (pipeline medallion phổ thông): cần thêm gì để thể hiện trình độ senior?"
asked: 2026-12-02
topics: [data-engineering-fundamentals, de-learning-resources, data-side-income]
based_on:
  - data-engineering-fundamentals/data-architecture-principles#Định nghĩa enterprise architecture của tác giả  (2026-12-02)
  - data-engineering-fundamentals/data-architecture-principles#Data architecture "tốt"  (2026-12-02)
  - data-engineering-fundamentals/data-architecture-principles#Nguyên tắc 2: Plan for failure  (2026-12-02)
  - data-engineering-fundamentals/data-architecture-principles#Nguyên tắc 4: Architecture is leadership  (2026-12-02)
  - data-engineering-fundamentals/data-architecture-principles#Nguyên tắc 5: Always be architecting  (2026-12-02)
  - data-engineering-fundamentals/data-architecture-principles#Nguyên tắc 6: Build loosely coupled systems  (2026-12-02)
  - data-engineering-fundamentals/choosing-data-technologies#Kiến trúc trước, công nghệ sau  (2026-12-02)
  - data-engineering-fundamentals/choosing-data-technologies#Total Opportunity Cost of Ownership (TOCO)  (2026-12-02)
  - data-engineering-fundamentals/choosing-data-technologies#FinOps: kiếm tiền chứ không chỉ tiết kiệm  (2026-12-02)
  - data-engineering-fundamentals/choosing-data-technologies#Immutable vs transitory technologies  (2026-12-02)
  - data-engineering-fundamentals/ingestion-considerations#Tần suất ingestion (Frequency)  (2026-12-02)
  - data-engineering-fundamentals/ingestion-considerations#Synchronous và asynchronous ingestion  (2026-12-02)
  - data-engineering-fundamentals/ingestion-considerations#Throughput và scalability  (2026-12-02)
  - data-engineering-fundamentals/ingestion-considerations#Schema, data types và metadata  (2026-12-02)
  - data-engineering-fundamentals/de-lifecycle-undercurrents#Security  (2026-12-02)
  - data-engineering-fundamentals/de-lifecycle-undercurrents#Data governance  (2026-12-02)
  - data-engineering-fundamentals/de-lifecycle-undercurrents#Data quality  (2026-12-02)
  - data-engineering-fundamentals/de-lifecycle-undercurrents#Data lineage  (2026-12-02)
  - data-engineering-fundamentals/de-lifecycle-undercurrents#Data lifecycle management  (2026-12-02)
  - data-engineering-fundamentals/de-lifecycle-undercurrents#Ethics và privacy  (2026-12-02)
  - data-engineering-fundamentals/de-lifecycle-undercurrents#DataOps  (2026-12-02)
  - data-engineering-fundamentals/databricks-dataops-guide#CI/CD, test và SPC  (2026-11-27)
  - data-engineering-fundamentals/databricks-dataops-guide#Metric và KPI  (2026-11-27)
  - data-engineering-fundamentals/databricks-dataops-guide#Best practice: pipeline idempotent và runbook  (2026-11-27)
  - de-learning-resources/15-ky-nang-data-engineer-2026#Design pattern cho pipeline  (2026-11-30)
  - data-side-income/du-an-pipeline-kiem-tien#Pipeline dữ liệu crypto real-time  (2026-12-02)
---
.
# Nâng project DE phổ thông lên mức senior

**Giữ project pipeline medallion (ví dụ nguồn API CoinGecko), rồi thêm bảy lớp mà gold coi là phần phân biệt người làm kiến trúc với người chỉ chạy được pipeline.** Mỗi lớp cần một bằng chứng cụ thể trong repo. Cách ghép lớp vào project là đề xuất, không phải mô tả nguyên văn của gold.

## Project nền

| Lớp | Việc |
| --- | --- |
| Nguồn | API công khai (gold có code mẫu CoinGecko, có chỗ lỗi cần viết lại) |
| Bronze → Silver → Gold | Ingest thô, làm sạch/khử trùng lặp, bảng tổng hợp |
| Công cụ | Airflow hoặc Databricks Workflows, `dbt`/Great Expectations, Git + CI/CD |

## Bảy lớp nâng tầm

| #   | Lớp                          | Việc thêm                                                                                                                                                           | Bằng chứng trong repo                                                                        | Gold nói gì                                                                                                                                        |
| --- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Quyết định kiến trúc         | Mỗi lựa chọn công nghệ ghi thành ADR: phương án đã loại, trade-off, cách quay lại; phân biệt one-way / two-way door                                                 | `docs/adr/`; `ARCHITECTURE.md` có baseline → target → sequencing plan                        | Kiến trúc là quyết định linh hoạt, đảo ngược được, sau khi đánh giá trade-off; "architecture first, technology second"; "always be architecting"   |
| 2   | Tách immutable / transitory  | Lưu trên nền ổn định (object storage, SQL, định dạng file mở); tool orchestration/ingestion thay được                                                               | Demo thay một tool mà phần còn lại gần như không đổi                                         | Dựng tool transitory quanh công nghệ immutable; đánh giá lại tool mỗi hai năm; tránh "bear trap"                                                   |
| 3   | Chi phí                      | TCO + TOCO cho lựa chọn chính; báo cáo chi phí theo pipeline/bảng; scale to zero                                                                                    | Trang so sánh phương án có số liệu; cảnh báo ngân sách                                       | TOCO là "điểm mù khổng lồ"; FinOps là kiếm tiền chứ không chỉ tiết kiệm                                                                            |
| 4   | Lên kế hoạch cho lỗi         | RTO/RPO cho từng data product; nguồn giả cố ý sinh lỗi; chính sách dữ liệu đến muộn; chọn có chủ đích vị trí ranh giới batch                                        | Test/runbook cho: nguồn sập rồi backfill, đổi schema, chạy lại, trùng, đến muộn              | "Everything fails"; RTO/RPO; buffer cho dữ liệu bùng nổ; tần suất batch là nút thắt phía sau; dữ liệu đến muộn phải chọn chuẩn và áp nhất quán     |
| 5   | Quản trị dữ liệu             | 4 loại metadata, lineage truy vấn được, owner cho từng data product, chất lượng theo accuracy/completeness/timeliness, xóa dữ liệu theo yêu cầu, che PII, retention | Data dictionary, bảng run log, báo cáo lineage, demo xóa một người dùng kèm lần theo lineage | Governance có chủ đích; xóa dữ liệu trong data lake khó hơn warehouse (Delta Lake / Hive ACID hỗ trợ); GDPR/CCPA                                   |
| 6   | Vận hành có đo lường         | 3 loại test (unit, data contract, regression hằng đêm); SPC với giới hạn 2–3 độ lệch chuẩn; KPI thành công / MTTD / MTTR; runbook đã chạy thử; rollback đã diễn tập | Báo cáo KPI tự sinh, đo bằng lỗi chèn từ nguồn giả; runbook cùng repo                        | Mốc theo bài Databricks: thành công ≥ 95%, MTTD < 1 giờ, MTTR < 4 giờ; runbook chưa chạy thử là giả thuyết; nên bắt đầu DataOps bằng observability |
| 7   | Bảo mật và lãnh đạo kỹ thuật | Least privilege, quyền có thời hạn, secret trong vault; README/ADR cho người mới; hướng dẫn "thêm nguồn mới" kèm template contract                                  | Bảng ai đọc được gì; tài liệu onboard                                                        | Admin cho tất cả là "thảm họa chờ xảy ra"; kiến trúc là lãnh đạo, nâng trình độ người khác                                                         |

## Junior so với senior

| Junior | Senior |
| --- | --- |
| Pipeline chạy được | Chạy lại, lỗi, backfill vẫn cho cùng kết quả, có bằng chứng |
| Chọn tool vì phổ biến | ADR: vì sao chọn, vì sao bỏ, cách quay lại |
| Có test | Test gắn SLA, đo MTTD/MTTR |
| Có bảng gold | Có owner, contract, lineage, chính sách xóa/retention |
| Không nói chi phí | Có TCO và chi phí theo pipeline |
| Chỉ code | Code + runbook + tài liệu cho người khác vận hành |

## Gold không ghi

- Thiết kế "nguồn giả sinh lỗi", cách dựng lineage từ code, cách chấm điểm project portfolio.
- Phần mô hình hóa (Kimball/Inmon/Data Vault, SCD) và serving (data product, metrics layer, reverse ETL) lấy theo mô tả trong mục lục gold, chưa đọc từng bài (`data-modeling`, `serving-data`, `transformations`, `security-and-privacy`).
- Ước lượng thời gian 12 tuần và kế hoạch theo tuần đã đưa trong chat là của người trả lời, không phải gold.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Làm đường ống dữ liệu chạy được chỉ là mức đầu. Mức cao hơn là chứng minh nó đáng tin, rẻ, an toàn và người khác tiếp quản được.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| ADR | Ghi lại "vì sao làm thế này, đã cân nhắc gì, sai thì quay lại ra sao" |
| One-way / two-way door | Quyết định khó đảo ngược / dễ đảo ngược |
| RTO / RPO | Hệ thống được ngừng tối đa bao lâu / được mất tối đa bao nhiêu dữ liệu |
| Idempotent | Chạy lại bao nhiêu lần kết quả vẫn y nguyên |
| Lineage | Sơ đồ cho biết một con số đến từ đâu, và đổi nguồn thì ảnh hưởng gì |
| Metadata | Thông tin mô tả dữ liệu: nghĩa, chủ sở hữu, lịch chạy, lỗi |
| SLA | Cam kết dữ liệu sẵn sàng giờ nào, đầy đủ tới mức nào |
| MTTD / MTTR | Thời gian trung bình để phát hiện / để sửa xong một sự cố |
| SPC | Đo mức dao động bình thường của chính dữ liệu, chỉ báo động khi lệch hơn bình thường |
| FinOps | Quản lý chi phí đám mây để mỗi đồng chi gắn với giá trị tạo ra |
| Quyền được lãng quên | Khi khách yêu cầu, phải xóa dữ liệu của họ ở mọi nơi |

### Từng bước bằng lời thường

1. Ghi lại từng lựa chọn công nghệ kèm lý do và đường lui, để người sau hiểu và sửa được.
2. Đặt dữ liệu lên nền ổn định lâu năm; phần công cụ dễ thay được khi có thứ tốt hơn.
3. Tính tổng chi phí thật, gồm cả cái giá của việc bị khóa vào một công nghệ, và theo dõi chi phí theo từng đường ống.
4. Giả định mọi thứ đều hỏng: nguồn sập, dữ liệu đến muộn, nguồn đổi định dạng. Cho hỏng thử rồi chứng minh hệ thống phục hồi và cho kết quả đúng.
5. Quản trị dữ liệu có chủ đích: mỗi bảng có người chịu trách nhiệm, biết nó đến từ đâu, thông tin nhạy cảm được che, xóa được khi có yêu cầu.
6. Vận hành có đo lường: kiểm tự động, đo thời gian phát hiện và sửa sự cố, có sổ tay xử lý đã thử trước.
7. Giới hạn quyền truy cập đúng mức cần, viết tài liệu để người khác tiếp quản.

## Dựa trên
- [[data-architecture-principles#Định nghĩa enterprise architecture của tác giả]] — quyết định đảo ngược được, trade-off, one-way / two-way door
- [[data-architecture-principles#Data architecture "tốt"]] — kiến trúc "ít tệ nhất", linh hoạt
- [[data-architecture-principles#Nguyên tắc 2: Plan for failure]] — availability, reliability, RTO, RPO
- [[data-architecture-principles#Nguyên tắc 4: Architecture is leadership]] — kiến trúc là lãnh đạo
- [[data-architecture-principles#Nguyên tắc 5: Always be architecting]] — baseline, target, sequencing plan
- [[data-architecture-principles#Nguyên tắc 6: Build loosely coupled systems]] — loose coupling qua contract
- [[choosing-data-technologies#Kiến trúc trước, công nghệ sau]] — architecture first, technology second
- [[choosing-data-technologies#Total Opportunity Cost of Ownership (TOCO)]] — chi phí cơ hội
- [[choosing-data-technologies#FinOps: kiếm tiền chứ không chỉ tiết kiệm]] — FinOps
- [[choosing-data-technologies#Immutable vs transitory technologies]] — nền ổn định và tool thay được
- [[ingestion-considerations#Tần suất ingestion (Frequency)]] — vị trí ranh giới batch
- [[ingestion-considerations#Synchronous và asynchronous ingestion]] — pipeline gắn chặt dễ vỡ
- [[ingestion-considerations#Throughput và scalability]] — buffer, backfill sau sự cố
- [[ingestion-considerations#Schema, data types và metadata]] — schema change, schema registry
- [[de-lifecycle-undercurrents#Security]] — least privilege
- [[de-lifecycle-undercurrents#Data governance]] — 4 loại metadata, accountability
- [[de-lifecycle-undercurrents#Data quality]] — accuracy, completeness, timeliness, dữ liệu đến muộn
- [[de-lifecycle-undercurrents#Data lineage]] — audit trail của dữ liệu
- [[de-lifecycle-undercurrents#Data lifecycle management]] — archival, hủy dữ liệu, GDPR/CCPA
- [[de-lifecycle-undercurrents#Ethics và privacy]] — che PII
- [[de-lifecycle-undercurrents#DataOps]] — automation, observability, incident response
- [[databricks-dataops-guide#CI/CD, test và SPC]] — 3 loại test, SPC
- [[databricks-dataops-guide#Metric và KPI]] — mốc thành công, MTTD, MTTR
- [[databricks-dataops-guide#Best practice: pipeline idempotent và runbook]] — idempotent, runbook
- [[15-ky-nang-data-engineer-2026#Design pattern cho pipeline]] — incremental, CDC, SCD, idempotency
- [[du-an-pipeline-kiem-tien#Pipeline dữ liệu crypto real-time]] — code mẫu nguồn CoinGecko

## Câu hỏi liên quan
- [[de-source-system-keywords]] — keyword khảo sát source system và 6 undercurrents
- [[fode-chuong-1-ke-chuyen]] — chương 1: định nghĩa data engineering và lifecycle
