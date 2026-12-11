# data-engineering-fundamentals

Lý thuyết data engineering: lifecycle, kiến trúc, ingestion, modeling, serving. Hiện gồm ghi chú cô đọng (diễn giải) toàn bộ sách *Fundamentals of Data Engineering* (Reis & Housley, O'Reilly 2022), theo thứ tự chương.

## Bài viết

### Phần I — Nền tảng
- [[data-engineering-described]] — Lời nói đầu + Ch1: định nghĩa data engineering, lịch sử, kỹ năng, mức trưởng thành dữ liệu, type A/B, vị trí trong tổ chức và các stakeholder.
- [[de-lifecycle-stages]] — Ch2: năm giai đoạn của lifecycle (generation, storage, ingestion, transformation, serving).
- [[de-lifecycle-undercurrents]] — Ch2: sáu undercurrents (security, data management, DataOps, data architecture, orchestration, software engineering).
- [[data-architecture-principles]] — Ch3: enterprise/data architecture là gì và 9 nguyên tắc của kiến trúc tốt.
- [[data-architecture-concepts-and-types]] — Ch3: domain, coupling, tier, monolith/microservices, event-driven; warehouse, lake, lakehouse, modern data stack, Lambda, Kappa, Dataflow, IoT, data mesh.
- [[choosing-data-technologies]] — Ch4: tiêu chí chọn công nghệ (team, speed, interoperability, TCO/TOCO/FinOps, immutable vs transitory, on-prem/cloud/hybrid/multicloud).
- [[build-buy-monolith-serverless]] — Ch4: build vs buy (OSS, proprietary), monolith vs modular, serverless vs servers, benchmark wars, undercurrents.

### Phần II — Lifecycle chi tiết
- [[source-systems-main-ideas]] — Ch5: file, API, OLTP/OLAP, ACID, CDC, log, CRUD vs insert-only, message vs stream, các loại thời gian.
- [[source-systems-practical-details]] — Ch5: database (RDBMS, NoSQL), REST/GraphQL/webhook/gRPC, data sharing, third-party data, message queue, event streaming, data contract, undercurrents.
- [[storage-raw-ingredients-and-systems]] — Ch6: HDD/SSD/RAM, serialization, compression, caching; file/block/object/cache/HDFS/streaming storage; index, partition, clustering.
- [[storage-abstractions-and-trends]] — Ch6: warehouse, lake, lakehouse, data platform; catalog, sharing, schema, tách compute/storage, cloning, data temperature, retention, tenancy.
- [[ingestion-considerations]] — Ch7: ingestion là gì, bounded/unbounded, frequency, sync/async, serialization, throughput, reliability, payload, schema; batch và stream.
- [[ways-to-ingest-data]] — Ch7: direct DB connection, CDC, API, message queue, managed connector, object storage, EDI, export, SFTP, webhook, web scraping, transfer appliance, data sharing.
- [[queries]] — Ch8: query hoạt động thế nào, tối ưu hiệu năng, query trên streaming data.
- [[data-modeling]] — Ch8: conceptual/logical/physical, normalization, Inmon, Kimball, SCD, Data Vault, wide table, modeling streaming data.
- [[transformations]] — Ch8: batch transformation, update pattern, materialized/federated view, data virtualization, streaming transformation.
- [[serving-data]] — Ch9: trust, use case, data product, analytics (business/operational/embedded), ML, cách serve dữ liệu, semantic/metrics layer, reverse ETL.

### Phần III — Security và tương lai
- [[security-and-privacy]] — Ch10: con người, quy trình (security theater, least privilege, shared responsibility, backup) và công nghệ.
- [[future-of-data-engineering]] — Ch11: công cụ dễ dùng hơn, cloud-scale data OS, "enterprisey" DE, vai trò thay đổi, live data stack.
- [[serialization-compression-network]] — Phụ lục A/B: định dạng serialization, storage engine, compression, cloud network topology, CDN, egress fee.

### Bài từ nguồn ngoài sách
- [[databricks-data-governance-guide]] — Databricks: data governance là gì, 5 lợi ích, 8 thành phần (catalog, quality, classification, security, audit, lineage, discovery, sharing), framework 4 trụ cột và 3 mô hình, giải pháp cho lakehouse, vai trò CDO/owner/steward/committee, 14 bước triển khai.
- [[databricks-dataops-guide]] — Databricks: chiến lược DataOps — medallion làm quality gate, CI/CD, unit/contract/regression test, SPC, job idempotent, runbook, KPI (MTTD/MTTR), lộ trình pilot và triển khai ba đợt, khác DevOps.
- [[data-mesh]] — Bài viết của Zhamak Dehghani (ThoughtWorks, 2019-05-20) phân tích vì sao các nền tảng dữ liệu doanh nghiệp tập trung, monolithic lại thất bại dù đầu tư mạnh, và đề xuất **data mesh**: phân rã sở hữu d
