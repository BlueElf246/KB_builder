---
doc_id: how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh
title: "How to Move Beyond a Monolithic Data Lake to a Distributed Data\n  Mesh"
bronze: "bronze/How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh.md"
bronze_sha1: 46eac20092a4
source_url: https://martinfowler.com/articles/data-monolith-to-mesh.html
doc_type: article
topic: data-engineering-fundamentals
topics_secondary: []
language: en
indexed: 2026-12-11
---

# How to Move Beyond a Monolithic Data Lake to a Distributed Data\n  Mesh

Bài phân tích vì sao kiến trúc nền tảng dữ liệu tập trung, monolithic lại thất bại, và đề xuất data mesh: phân rã sở hữu dữ liệu theo domain, pipeline thành chi tiết nội bộ của domain, coi domain data như sản phẩm và dùng hạ tầng dữ liệu tự phục vụ chung.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s0 | (mở đầu) | L13-23 | prose, image | Mở đầu nêu mục tiêu data-driven và việc các tổ chức đầu tư mạnh mà kết quả chỉ trung bình; giới thiệu data mesh như kiến trúc dữ liệu doanh nghiệp mới. | [[data-mesh#Mở đầu]] |
| s1 | The current enterprise data platform architecture | L24-34 | prose, list | Định nghĩa kiến trúc hiện tại là centralized, monolithic, domain-agnostic (data lake); liệt kê ba thế hệ nền tảng và thế hệ thứ ba dùng Kappa, Apache Beam, dịch vụ cloud. | [[data-mesh#Kiến trúc nền tảng dữ liệu doanh nghiệp hiện tại]] |
| s2 | The current enterprise data platform architecture › Architectural failure modes | L35-38 | prose | Mở đầu các failure mode của kiến trúc, lấy ví dụ nghiệp vụ streaming nhạc (Spotify, SoundCloud, Apple iTunes). | [[data-mesh#Ba chế độ hỏng kiến trúc]] |
| s3 | The current enterprise data platform architecture › Architectural failure modes › Centralized and monolithic | L39-68 | prose, list, image | Phân tích nền tảng tập trung nạp/làm sạch/phục vụ dữ liệu của mọi domain; hai điểm áp lực là nguồn dữ liệu phổ biến và lịch trình innovation/consumer proliferation. | [[data-mesh#Ba chế độ hỏng kiến trúc]] |
| s4 | The current enterprise data platform architecture › Architectural failure modes › Coupled pipeline decomposition | L69-88 | prose, image | Phân rã kiến trúc theo pipeline chức năng (ingestion, preparation, aggregation, serving); pipeline đi vuông góc với trục thay đổi nên chậm ra tính năng mới. | [[data-mesh#Ba chế độ hỏng kiến trúc]] |
| s5 | The current enterprise data platform architecture › Architectural failure modes › Siloed and hyper-specialized ownership | L89-105 | prose, image | Phân tích cấu trúc team: data engineer siêu chuyên môn, bị tách khỏi đơn vị vận hành, thiếu domain knowledge. | [[data-mesh#Ba chế độ hỏng kiến trúc]] |
| s6 | The next enterprise data platform architecture | L106-120 | prose, image | Giới thiệu chuyển paradigm giao thoa của kiến trúc domain phân tán, thiết kế nền tảng tự phục vụ và tư duy sản phẩm với dữ liệu. | [[data-mesh#Kiến trúc nền tảng dữ liệu tiếp theo]] |
| s7 | The next enterprise data platform architecture › Data and distributed domain driven architecture convergence | L121-122 | (chỉ có mục con) | Heading only; sub-sections: Domain oriented data decomposition and ownership. | [[data-mesh#Giao thoa dữ liệu và kiến trúc domain phân tán]] |
| s8 | The next enterprise data platform architecture › Data and distributed domain driven architecture convergence › Domain oriented data decomposition and ownership | L123-145 | prose, image | Phân rã sở hữu dữ liệu theo domain dựa trên DDD/bounded context; domain host và serve dữ liệu, chuyển từ push-ingest sang serving-pull. | [[data-mesh#Giao thoa dữ liệu và kiến trúc domain phân tán]] |
| s9 | The next enterprise data platform architecture › Data and distributed domain driven architecture convergence › Source oriented domain data | L146-161 | prose | Nguồn domain data đại diện cho sự thật nghiệp vụ, dưới dạng domain events và snapshot lịch sử, tách khỏi DB vận hành. | [[data-mesh#Giao thoa dữ liệu và kiến trúc domain phân tán]] |
| s10 | The next enterprise data platform architecture › Data and distributed domain driven architecture convergence › Consumer oriented and shared domain data | L162-167 | prose | Consumer domain data biến đổi domain events thành aggregate view phù hợp từng use case; một dataset có thể thành shared domain cho nhiều consumer. | [[data-mesh#Giao thoa dữ liệu và kiến trúc domain phân tán]] |
| s11 | The next enterprise data platform architecture › Data and distributed domain driven architecture convergence › Distributed pipelines as domain internal implementation | L168-182 | prose, image | Pipeline trở thành chi tiết nội bộ của từng domain; mỗi domain tự làm cleansing và định nghĩa SLO chất lượng dữ liệu. | [[data-mesh#Giao thoa dữ liệu và kiến trúc domain phân tán]] |
| s12 | The next enterprise data platform architecture › Data and product thinking convergence | L183-186 | prose | Mở đầu giao thoa dữ liệu và tư duy sản phẩm để giải quyết accessibility, usability và harmonization. | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s13 | The next enterprise data platform architecture › Data and product thinking convergence › Domain data as a product | L187-203 | prose, image | Coi domain dataset như sản phẩm phục vụ data scientist/ML/data engineer; ví dụ domain play events cung hai sản phẩm real-time và aggregate. | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s14 | The next enterprise data platform architecture › Data and product thinking convergence › Domain data as a product › Discoverable | L204-209 | prose | Discoverable: một data catalogue tập trung để đăng ký meta (owner, origin, lineage, sample). | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s15 | The next enterprise data platform architecture › Data and product thinking convergence › Domain data as a product › Addressable | L210-213 | prose | Addressable: dataset có địa chỉ toàn cục duy nhất theo convention dùng chung, hỗ trợ đa dạng storage (Kafka, CSV, S3/Parquet). | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s16 | The next enterprise data platform architecture › Data and product thinking convergence › Domain data as a product › Trustworthy and truthful | L214-221 | prose | Trustworthy: định nghĩa SLO về truthfulness, làm sạch/kiểm tra tại điểm tạo, kèm provenance và lineage. | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s17 | The next enterprise data platform architecture › Data and product thinking convergence › Domain data as a product › Self-describing semantics and syntax | L222-225 | prose | Self-describing: schema và sample dataset đi kèm để consumer dùng độc lập. | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s18 | The next enterprise data platform architecture › Data and product thinking convergence › Domain data as a product › Inter-operable and governed by global standards | L226-233 | prose | Interoperable: tuân theo global standard về định dạng, định danh polyseme (vd artist) và metadata chung. | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s19 | The next enterprise data platform architecture › Data and product thinking convergence › Domain data as a product › Secure and governed by a global access control | L234-239 | prose | Secure: access control áp ở từng data product, định nghĩa tập trung nhưng thực thi khi truy cập (SSO, RBAC). | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s20 | The next enterprise data platform architecture › Data and product thinking convergence › Domain data cross-functional teams | L240-256 | prose, image | Team phụ trách domain data cần data product owner và data engineer; định nghĩa success criteria/KPI cho data product. | [[data-mesh#Giao thoa dữ liệu và tư duy sản phẩm]] |
| s21 | The next enterprise data platform architecture › Data and self-serve platform design convergence | L257-289 | prose, image, list | Gắn domain-agnostic data infrastructure thành nền tảng tự phục vụ, liệt kê các capability (storage, versioning, catalog, lineage...) và tiêu chí lead time tạo data product. | [[data-mesh#Giao thoa dữ liệu và thiết kế nền tảng tự phục vụ]] |
| s22 | The paradigm shift towards a data mesh | L290-324 | prose, image, list | Tổng kết chuyển paradigm: data lake/warehouse là các node trên mesh; đưa ra nguyên tắc và ngôn ngữ mới (serving over ingesting...). | [[data-mesh#Chuyển paradigm tới data mesh]] |
