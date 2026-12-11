---
topic: data-engineering-fundamentals
sources: [databricks-data-governance#s0, databricks-data-governance#s2-s21, databricks-data-governance#s23]
updated: 2026-11-27
---

# Data governance theo Databricks: thành phần, framework, vai trò

Trang "Discover" của Databricks về data governance: định nghĩa, năm lợi ích nghiệp vụ, tám thành phần chính, framework (bốn trụ cột, ba mô hình, nguyên tắc và thách thức), năng lực của giải pháp governance cho lakehouse, các vai trò phụ trách và 14 bước triển khai. Đây là góc nhìn của một vendor, có phần giới thiệu sản phẩm (Unity Catalog, Delta Sharing, Marketplace, Cleanrooms).

## Data governance là gì   ^[databricks-data-governance#s0]

Cách tiếp cận toàn diện gồm **nguyên tắc, thực hành và công cụ** để quản lý tài sản dữ liệu suốt vòng đời. Bằng cách gắn yêu cầu dữ liệu với chiến lược kinh doanh, governance mang lại năng lực quản lý, chất lượng, khả năng nhìn thấy, bảo mật và tuân thủ trên toàn tổ chức: dữ liệu dễ dùng cho quyết định, đồng thời chặn truy cập trái phép và đáp ứng quy định.

## Lợi ích nghiệp vụ   ^[databricks-data-governance#s2]

| Lợi ích | Cơ chế theo bài |
| --- | --- |
| Hiệu quả vận hành, giảm chi phí | single source of truth, tránh data sprawl, silo, trùng lặp; quản lý bảo mật và governance dễ hơn |
| Năng suất, quyết định nhanh | data democratization nhờ dữ liệu chính xác, nhất quán, đáng tin; người dùng tìm dữ liệu chất lượng nhanh và hiểu ngữ cảnh |
| Cộng tác, hiện thực hóa giá trị | nền cho chia sẻ dữ liệu giữa team, đơn vị, đối tác; văn hóa dữ liệu, đổi mới |
| Bảo mật và quyền riêng tư | kiểm soát và quy trình chặn truy cập trái phép, lạm dụng dữ liệu nhạy cảm; văn hóa tin cậy, minh bạch |
| Tuân thủ quy định | HIPAA, FedRAMP, GDPR, CCPA; bảo vệ uy tín, tránh hậu quả tài chính/pháp lý |

## Tám thành phần chính   ^[databricks-data-governance#s3-s11]

| Thành phần | Nội dung |
| --- | --- |
| **Data cataloging** | kho metadata tập trung, chỉ mục tìm kiếm mọi dữ liệu (định dạng, cấu trúc, vị trí, cách dùng); hỗ trợ discovery, governance, analytics, giảm dư thừa, kiểm soát truy cập và truy xuất thông tin audit |
| **Data quality** | đánh giá accuracy, completeness, **freshness** và tuân thủ data-quality rule; truy lineage, cưỡng chế rule, theo dõi thay đổi |
| **Data classification** | phân loại theo độ nhạy cảm, giá trị, mức trọng yếu để áp biện pháp bảo mật và chính sách tương ứng |
| **Data security** | access control xác định nhóm/cá nhân nào truy cập dữ liệu nào, chi tiết tới record hoặc file; chính sách cho dataset nhạy cảm và theo dõi lạm dụng (GDPR, CCPA) |
| **Auditing data entitlements and access** | biết ai có quyền gì và truy cập gần đây để tìm user/nhóm **được cấp quá quyền**; thiếu audit thì không biết bề mặt rủi ro; một team audit trong tổ chức governance/security |
| **Data lineage** | ghi metadata và sự kiện suốt vòng đời → góc nhìn end-to-end luồng dữ liệu; sẵn sàng audit mà không phải dựng audit trail thủ công; giúp phân tích root cause, giảm thời gian debug |
| **Data discovery** | dữ liệu và tài sản hiện đại (dashboard, ML model, query, thư viện, notebook) dễ tìm cho analytics/AI/ML; tránh nhân bản dữ liệu vừa tốn tiền lưu vừa gây vấn đề governance ở các mức bảo mật khác nhau |
| **Data sharing and collaboration** | trao đổi an toàn với team nội bộ, đối tác, khách hàng qua nhiều cloud, nền tảng, vùng; **data cleanroom** cho cộng tác giữ quyền riêng tư; công nghệ chia sẻ mở, đa cloud; **data marketplace** nối bên cung và bên dùng dữ liệu |

## Framework và bốn trụ cột   ^[databricks-data-governance#s12-s13]

- **Framework** là bản thiết kế cấu trúc biến nguyên tắc governance thành thực hành: định nghĩa chính sách, vai trò, chuẩn, quy trình. Thiếu framework thì ownership mơ hồ, chính sách không được thực thi, chất lượng dữ liệu xử lý bị động thay vì có hệ thống.
- Bốn trụ cột phụ thuộc nhau, phủ cả mặt con người lẫn kỹ thuật:

| Trụ cột | Nội dung |
| --- | --- |
| **People** | data owner (chịu trách nhiệm một domain), data steward (việc stewardship hằng ngày), data architect (cấu trúc cho định nghĩa dữ liệu và tích hợp nhất quán), data governance committee/council (đặt chính sách, giải quyết tranh chấp); vai trò rõ tránh mơ hồ và silo |
| **Policies** | quy tắc tạo, lưu, dùng, bảo vệ dữ liệu suốt vòng đời: phân loại dữ liệu nhạy cảm, access control ai xem/sửa gì, yêu cầu tuân thủ GDPR, CCPA, HIPAA; tài liệu hóa thành single source of truth về cách xử lý dữ liệu |
| **Processes** | metadata management, cải thiện chất lượng, audit truy cập và entitlement, truy lineage từ nguồn tới nơi dùng — chức năng liên tục, không phải sáng kiến một lần |
| **Technology** | data catalog, công cụ lineage, hệ thống **master data management**, nền tảng governance hợp nhất áp access control nhất quán trên mọi tài sản và cloud — biến governance từ thủ công, dựa tài liệu thành tự động, audit được |

## Ba mô hình framework   ^[databricks-data-governance#s14]

| Mô hình | Cách vận hành | Hợp với / rủi ro |
| --- | --- | --- |
| **Centralized** | một council hoặc chức năng governance quyết mọi thứ | tổ chức nhỏ hoặc ngành bị quản lý chặt; có thể thành nút cổ chai khi team lớn |
| **Federated** | từng đơn vị tự quản domain dưới bộ chuẩn chung | linh hoạt, tận dụng chuyên môn domain; cần phối hợp mạnh để tránh silo, giữ toàn vẹn |
| **Hybrid** | giám sát tập trung (chính sách chung, catalog tập trung, access control hợp nhất) + stewardship phân tán ở domain | phổ biến nhất ở doanh nghiệp lớn |

Chọn mô hình dựa trên đánh giá trung thực: quy trình governance nào đã có, data literacy của các team, yêu cầu tuân thủ với dữ liệu khách hàng và domain trọng yếu.

## Nguyên tắc và thách thức   ^[databricks-data-governance#s15]

- **Nguyên tắc chung** (hướng dẫn của Data Governance Institute, framework theo chuẩn ISO về chất lượng dữ liệu): accountability, transparency, data integrity, data accuracy, stewardship.
- **Thách thức thường gặp**: ownership phân mảnh; định nghĩa dữ liệu không nhất quán giữa đơn vị; data literacy thấp ở người dùng cuối; thiếu công nghệ cưỡng chế chính sách ở quy mô lớn.
- Cách giải: nhúng governance vào quy trình và công cụ thay vì thêm thủ tục — "làm điều đúng dễ hơn làm điều sai". Coi framework là chương trình sống: xem lại chính sách định kỳ, điều chỉnh khi có nguồn mới, đầu tư công nghệ từ raw data trong data lake tới data product đã tuyển chọn.

## Giải pháp governance cho lakehouse   ^[databricks-data-governance#s16]

Tổ chức ưu tiên dữ liệu xây chiến lược trên **data lakehouse** — hợp nhất data, analytics, AI trên một nền tảng, kết hợp điểm mạnh của warehouse và lake; mọi dữ liệu nằm trong cloud data lake, quản lý bởi một lớp thống nhất, phân tích trực tiếp trên **một bản dữ liệu duy nhất** → governance đơn giản hơn, ít silo. Chín năng lực:

1. **Catalog tập trung**: dữ liệu, ML model, tài sản analytics và metadata; gộp cả catalog khác như Hive metastore.
2. **Access control hợp nhất**: một mô hình quyền cho mọi tài sản, mọi cloud; có **ABAC** (attribute-based access control) cho PII.
3. **Audit tập trung** kèm alert và monitoring.
4. **Quản lý chất lượng**: kiểm soát, test, giám sát, cưỡng chế có sẵn.
5. **Lineage** end-to-end tới **mức cột**.
6. **Discovery** cho data scientist, analyst, engineer, stakeholder.
7. **Chia sẻ** với access control chi tiết qua cloud, vùng, nền tảng.
8. **Data cleanroom** cho cộng tác trên dữ liệu nhạy cảm.
9. **Marketplace mở** cho dataset, ML model, notebook, ứng dụng, dashboard — không phụ thuộc nền tảng độc quyền, ETL phức tạp hay sao chép tốn kém.

## Ai phụ trách governance   ^[databricks-data-governance#s17-s21]

| Vai trò | Trách nhiệm |
| --- | --- |
| **Chief Data Officer (CDO)** | lãnh đạo cao nhất của team governance; chịu trách nhiệm bảo mật, khả năng truy cập, khả dụng của dữ liệu; dựng hệ thống, xin ngân sách và nhân sự (kể cả công cụ tự động hóa), kiểm tra định kỳ |
| **Data owners** | cá nhân/team quản trị kỹ thuật các dataset, quyết định ai được truy cập loại thông tin nào; có thể bị quy trách nhiệm nếu chính sách (hoặc thiếu chính sách) gây rò rỉ; thường là người cấp cao |
| **Data stewards** | do owner và CDO bổ nhiệm, vận hành workflow governance hằng ngày; thực thi chương trình, đảm bảo dữ liệu cũ và mới được quản lý đúng, giám sát tuân thủ của nhân viên và khách hàng, escalate vấn đề |
| **Data governance committee** | cơ quan chính ban hành chính sách; gồm lãnh đạo cấp cao và data owner; đặt quy trình cho steward, giải quyết tranh chấp |

## 14 bước triển khai   ^[databricks-data-governance#s23]

1. Xác định mọi nguồn dữ liệu.
2. Chuẩn bị metadata và chọn nơi lưu metadata.
3. Dựng cơ chế theo dõi lineage cho luồng và cách dùng dữ liệu.
4. Quét dữ liệu nhạy cảm.
5. Tạo framework với chính sách, quy trình cho các bên giám sát.
6. Kiểm tra framework tuân thủ quy định liên quan.
7. Kiểm tra chất lượng bằng **thư viện rule quản lý tập trung, có version**, bổ sung rule định kỳ.
8. Audit quyền và truy cập định kỳ.
9. Nhận diện rủi ro khác (thiếu bảo mật, quá quyền với dataset nhạy cảm).
10. Được lãnh đạo và governance committee chấp thuận.
11. Tuyển hoặc đào tạo nhân sự thiết yếu như data steward.
12. Thiết lập cách phân phối để mọi người tìm thấy catalog tập trung.
13. Review định kỳ với lãnh đạo (mời phản hồi của thành viên).
14. Liên tục điều chỉnh mô hình, vd khi có dataset mới.

Thường CDO bắt đầu dựng framework theo các bước này, thêm người hỗ trợ khi dự án lớn dần.

## Liên kết
- [[#Tám thành phần chính]] **DETAILS** → [[#Data governance là gì]] — các mảng cụ thể của governance
- [[#Framework và bốn trụ cột]] **EXPLAINS** → [[#Data governance là gì]] — framework biến governance thành thực hành
- [[#Ba mô hình framework]] **DETAILS** → [[#Framework và bốn trụ cột]] — các cấu hình tổ chức framework
- [[#Ai phụ trách governance]] **DETAILS** → [[#Framework và bốn trụ cột]] — chi tiết trụ cột People
- [[#Giải pháp governance cho lakehouse]] **APPLIES_RULE** → [[#Tám thành phần chính]] — các thành phần thành năng lực của nền tảng
- [[#14 bước triển khai]] **USES** → [[#Tám thành phần chính]] — các bước dựng catalog, lineage, quét dữ liệu nhạy cảm, audit

## Key Takeaways
- Governance = nguyên tắc + thực hành + công cụ quản lý dữ liệu suốt vòng đời, gắn với chiến lược kinh doanh.
- Tám thành phần: catalog, quality, classification, security, audit quyền truy cập, lineage, discovery, sharing/cleanroom/marketplace.
- Framework có bốn trụ cột (people, policies, processes, technology) và ba mô hình (centralized, federated, hybrid — hybrid phổ biến nhất ở doanh nghiệp lớn).
- Vai trò: CDO, data owner, data steward, governance committee.
- Coi framework là chương trình sống; nhúng governance vào công cụ để "làm đúng dễ hơn làm sai".

## Liên quan
- [[de-lifecycle-undercurrents]] — data governance (discoverability, accountability, metadata, data quality, MDM, lineage) là một mảng của undercurrent data management trong *Fundamentals of Data Engineering*
- [[databricks-dataops-guide]] — cùng nguồn Databricks; governance và observability được coi là hai mặt của DataOps
- [[storage-abstractions-and-trends]] — lakehouse, catalog và data sharing ở góc nhìn sách

## Nguồn
- [[databricks-data-governance]] (silver) — https://www.databricks.com/discover/data-governance
