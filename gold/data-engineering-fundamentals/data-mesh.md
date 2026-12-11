---
topic: data-engineering-fundamentals
sources: [how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s0-s22]
updated: 2026-12-11
---

# Data mesh: vượt xa data lake tập trung

Bài viết của Zhamak Dehghani (ThoughtWorks, 2019-05-20) phân tích vì sao các nền tảng dữ liệu doanh nghiệp tập trung, monolithic lại thất bại dù đầu tư mạnh, và đề xuất **data mesh**: phân rã sở hữu dữ liệu theo domain, biến pipeline thành chi tiết nội bộ của domain, coi domain data như sản phẩm, và dùng hạ tầng dữ liệu tự phục vụ dùng chung. Bài dùng ví dụ nghiệp vụ streaming nhạc (Spotify, SoundCloud, Apple iTunes) để minh hoạ.

## Mở đầu   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s0]

- Trở thành tổ chức data-driven là mục tiêu chiến lược hàng đầu, nhưng dù đầu tư mạnh vào các nền tảng dữ liệu và intelligence thì kết quả vẫn **middling**.
- Lợi ích kỳ vọng: trải nghiệm khách hàng tốt hơn nhờ dữ liệu và hyper-personalization; giảm chi phí vận hành nhờ tối ưu dữ liệu; nhân viên có thêm phân tích và business intelligence.
- Tác giả đề xuất một góc nhìn kiến trúc nền tảng cho thấy vì sao nhiều sáng kiến nền tảng dữ liệu thất bại, và giới thiệu kiến trúc dữ liệu doanh nghiệp mới tên là **data mesh**.
- Lời nhắc trước khi đọc: hãy hoãn giả định của mô hình truyền thống; đón nhận bản chất *ever present*, *ubiquitous* và *distributed* của dữ liệu.

## Kiến trúc nền tảng dữ liệu doanh nghiệp hiện tại   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s1]

- Mô hình hiện tại là *centralized*, *monolithic* và *domain agnostic* — tức là **data lake**.
- **Thế hệ thứ nhất**: kho dữ liệu doanh nghiệp (enterprise data warehouse) và BI độc quyền; giải pháp đắt đỏ để lại nợ kỹ thuật lớn — hàng ngàn ETL job, bảng, báo cáo khó bảo trì, chỉ một nhóm chuyên gia hiểu.
- **Thế hệ thứ hai**: hệ sinh thái big data với data lake như "viên đạn bạc"; job batch chạy lâu do một team data engineer siêu chuyên môn trung tâm vận hành tạo ra "data lake monster", chỉ hỗ trợ R&D analytics theo từng hợp, hứa hẹn quá nhiều so với kết quả.
- **Thế hệ thứ ba (hiện tại)**: tương tự thế hệ trước, thêm (a) streaming cho dữ liệu thời gian thực kiến trúc [Kappa](http://milinda.pathirage.org/kappa-architecture.com), (b) hợp nhất batch và stream với framework như [Apache Beam](https://www.thoughtworks.com/radar/languages-and-frameworks/apache-beam), và (c) dùng dịch vụ cloud quản lý cho storage, pipeline engine và ML.
- Thế hệ thứ ba khắc phục một phần khoảng trống (real-time analytics, giảm chi phí hạ tầng big data) nhưng vẫn mang nhiều đặc điểm nền tảng dẫn tới thất bại của các thế hệ trước.

## Ba chế độ hỏng kiến trúc   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s2-s5]

### Centralized and monolithic   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s3]

- Ở mức 30.000 feet, nền tảng tập trung có ba mục tiêu: *ingest* dữ liệu từ mọi ngóc ngách; *cleanse, enrich, transform* thành dữ liệu đáng tin; *serve* cho nhiều loại consumer.
- Nền tảng tập trung lưu trữ và sở hữu dữ liệu về mặt logic thuộc các domain khác nhau (play events, sales KPIs, artists, albums, labels, audio, podcasts, music events).
- Công nghệ đã áp dụng domain-driven design và bounded context cho hệ thống vận hành, nhưng bỏ qua khái niệm domain trong nền tảng dữ liệu: từ *domain oriented data ownership* chuyển sang *domain agnostic data ownership* tập trung.
- Hai điểm áp lực dẫn tới hỏng:
  - **Ubiquitous data and source proliferation**: không thể nạp và hòa tất cả dữ liệu ở một nơi dưới quyền của một nền tảng.
  - **Innovation agenda và consumer proliferation**: nhiều use case tiêu thụ hơn, nhiều transformation (aggregate, projection, slice) hơn; thời gian phản hồi dài là ma sát tổ chức.
- Tác giả không ủng hộ silo phân mảnh; phản ứng với silo không phải là tạo nền tảng tập trung do một team sở hữu và tạo lập dữ liệu của mọi domain.

### Coupled pipeline decomposition   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s4]

- Ở mức 10.000 feet, kiến trúc bị phân rã quanh các chức năng cơ học: *ingestion*, *cleansing*, *aggregation*, *serving*.
- **Architectural quantum** (theo *Building Evolutionary Architectures*) là component deploy độc lập, có functional cohesion cao, gồm mọi phần tối cần để hệ thống hoạt động; mục tiêu để các team độc lập build và vận hành song song.
- Phân rã theo pipeline cung cấp một mức scale nhưng có coupling cao giữa các stage để giao một tính năng độc lập; pipeline bị phân rã **vuông góc với trục thay đổi**.
- Ví dụ: bật tính năng "podcasts play rate" đòi thay đổi mọi component của pipeline (ingestion, cleansing, aggregate) và phải phối hợp nhiều team; thực tế toàn bộ pipeline — tức monolithic platform — mới là đơn vị nhỏ nhất phải thay đổi.

### Siloed and hyper-specialized ownership   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s5]

- Ở mức gần hơn, một nhóm data engineer siêu chuyên môn bị tách khỏi đơn vị vận hành — nơi dữ liệu sinh ra hoặc được dùng — và được nhóm theo chuyên môn big data tooling, thường không có domain knowledge.
- Họ phải nạp dữ liệu từ team không có động lực cung cấp dữ liệu đúng, phải phục vụ nhiều nhu cầu khác nhau mà không hiểu ứng dụng của dữ liệu.
- Ví dụ streaming nhạc: source end có team media player cung cấp play song events, purchase events, play audio quality; consumer end có song recommendation, sales reporting, artists payment; ở giữa là team nền tảng dữ liệu quá tải.
- Kết quả là source team không kết nối, consumer bất mãn tranh thủ chỗ trong backlog, và team nền tảng dữ liệu căng quá tải.

## Kiến trúc nền tảng dữ liệu tiếp theo   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s6]

- Cần một **paradigm shift** ở giao điểm của kỹ thuật đã được chứng minh: *Distributed Domain Driven Architecture*, *Self-serve Platform Design*, và *Product Thinking* với *Data*.

## Giao thoa dữ liệu và kiến trúc domain phân tán   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s7-s11]

### Phân rã và sở hữu dữ liệu theo domain   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s8]

- Eric Evans, *Domain-Driven Design*, ảnh hưởng tới phân rã hệ thống thành dịch vụ phân tán quanh năng lực nghiệp vụ và định hình lại cách team hình thành.
- Khi làm dữ liệu, domain bị bỏ qua: ứng dụng DDD gần nhất là source phát domain events và nền tảng tập trung nạp chúng; sau điểm ingestion, khái niệm domain và sở hữu bị mất.
- Ben Stopford, *Data Dichotomy*, thảo luận chia sẻ domain dataset qua stream; Domain Bounded Context là công cụ mạnh để thiết kế sở hữu dataset.
- Thay vì *flowing* dữ liệu vào data lake trung tâm, domain cần *host and serve* dataset của mình; vị trí fizik và luồng dữ liệu là chi tiết kỹ thuật, nội dung và sở hữu vẫn ở domain.
- Dữ liệu có thể bị **duplicate** giữa các domain khi biến đổi thành hình dạng phù hợp với domain đó (vd time series play event thành artist graph).
- Chuyển từ *push and ingest* (ETL, event stream) sang *serving and pull* giữa các domain.
- **Architectural quantum** ở đây là *domain*, không phải pipeline stage.

### Source oriented domain data   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s9]

- Source domain dataset đại diện *facts and reality of the business*, gắn chặt với hệ thống vận hành gốc (system of reality).
- Ví dụ: user click streams, audio play quality stream, onboarded labels.
- Ở quy mô enterprise, không có ánh xạ 1-1 giữa khái niệm domain và source system; nhiều source aligned dataset (reality dataset) phải tổng hợp thành domain aligned dataset.
- Sự thật nghiệp vụ tốt nhất dưới dạng **domain events**, lưu và phục vụ dưới dạng distributed log các event có timestamp.
- Ngoài timed events, source domain cần cung cấp snapshot lịch sử tổng hợp theo khoảng thời gian phản ánh nhịp thay đổi (vd onboarded labels theo tháng).
- Source aligned dataset phải tách khỏi dataset nội bộ của hệ thống vận hành: khối lượng lớn hơn, fact immutable có thời gian, đổi ít hơn; storage phải phù hợp big data, tách khỏi operational database.
- Source domain dataset là dataset nền tảng, đổi ít, được giữ vĩnh viễn để tổng hợp lại khi cần; gần với *raw data* tại điểm tạo, không fit theo consumer.

### Consumer oriented and shared domain data   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s10]

- Consumer domain dataset biến đổi source domain events thành aggregate view phù hợp một access model (vd graph mạng xã hội người dùng).
- Một dataset vừa phục vụ recommendation vừa phục vụ listeners notifications có thể thành **shared, newly reified domain dataset**; domain đó tập trung cung cấp view luôn cập nhật.
- Consumer dataset đổi cấu trúc thường xuyên hơn nhiều so với source; nền tảng phải dễ dàng tái tạo consumer dataset từ source.

### Pipeline phân tán là chi tiết nội bộ của domain   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s11]

- Pipeline trở thành **internal complexity** và implementation nội bộ của domain; các stage phân tán vào từng domain.
- Source domain tự làm cleansing, dedup, enrichment; mỗi domain dataset phải định nghĩa **Service Level Objectives** (timeliness, error rates) cho dữ liệu nó cung cấp (vd play audio clickstream de-dup near-real-time đạt chuẩn encoding).
- Aggregate stage của pipeline trung tâm chuyển thành chi tiết implementation của consuming domain.

## Giao thoa dữ liệu và tư duy sản phẩm   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s12-s20]

### Domain data như một sản phẩm   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s13]

- Áp **product thinking** vào dataset: domain data team coi data asset là sản phẩm, khách hàng là data scientist, ML engineer, data engineer.
- Ví dụ domain *play events* cung hai sản phẩm: real-time play events trên event stream và aggregated play events trên object store.
- Các chất lượng cơ bản của domain data product: **Discoverable**, **Addressable**, **Trustworthy and truthful**, **Self-describing semantics and syntax**, **Inter-operable and governed by global standards**, **Secure and governed by a global access control**.

### Discoverable   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s14]

- Một registry/data catalogue tập trung ghi meta: owner, source of origin, lineage, sample dataset; mỗi domain data product phải tự đăng ký.

### Addressable   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s15]

- Dataset có địa chỉ toàn cục duy nhất theo convention chung để truy cập bằng lập trình; hỗ trợ đa dạng storage: Kafka topic, CSV, AWS S3 Parquet.

### Trustworthy and truthful   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s16]

- Chủ sở hữu data product phải cung cấp SLO chấp nhận được cho truthfulness; làm sạch và kiểm tra tính toàn vẹn tự động tại điểm tạo.
- Cung cấp **data provenance và data lineage** như meta đi kèm.
- Mỗi data product tự định nghĩa và bảo đảm mức integrity/truthfulness; vd play event domain cung hai sản phẩm — một near-real-time sai sơ hơn, một trễ hơn nhưng chính xác hơn.

### Self-describing semantics and syntax   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s17]

- Dataset tự mô tả semantics và syntax, lý tưởng kèm sample dataset; data schema là điểm bắt đầu để cung cấp self-serve data asset.

### Inter-operable và điều hành bằng global standards   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s18]

- Cần standard và harmonization thuộc **global governance**: field type formatting, xử lý **polysemes**, quy ước địa chỉ dataset, metadata chung, định dạng event như CloudEvents.
- Ví dụ: artist xuất hiện với định danh khác nhau ở các domain; cần một **federated entity** với global federated entity identifier cho artist, tương tự federated identity.

### Secure và điều hành bằng global access control   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s19]

- Access control áp ở độ chi tiết hơn, cho từng domain data product; chính sách định nghĩa tập trung nhưng thực thi khi truy cập từng dataset.
- Dùng Enterprise Identity Management (SSO) và Role Based Access Control là cách tiện lợi.

### Team đa chức năng cho domain data   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s20]

- Domain cần bổ sung hai vai: **data product owner** và **data engineer**.
- Data product owner quyết định vision/roadmap, lo sợ consumer satisfaction, đo và cải thiện chất lượng/độ phong phú của data, chịu trách nhiệm vòng đời dataset (đổi, sửa, retire data và schema), và cân bằng nhu cầu consumer.
- Data product owner định nghĩa success criteria và KPI gắn nghiệp vụ, vd lead time để consumer discover và dùng data product.
- Team cần data engineer để build và vận hành pipeline nội bộ; sự giao thoa kỹ năng làm ra nhóm data engineering sâu rộng hơn.
- Software engineer và generalist cần bổ sung kỹ năng data product development; infrastructure engineer cần bổ sung hạ tầng dữ liệu; cần lộ trình phát triển từ generalist tới data engineer.
- Bài lưu ý chuyển động **DevOps** đã cho ra đời kiểu engineer mới như SRE; Figure 10 mô tả cross functional domain data team với quyền sở hữu data product rõ ràng.

## Giao thoa dữ liệu và thiết kế nền tảng tự phục vụ   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s21]

- Gắn domain-agnostic infrastructure capability thành **data infrastructure platform** để tránh mỗi domain lặp lại việc setup pipeline engine, storage, streaming infrastructure.
- Hai khoá: (a) không chứa khái niệm domain hay business logic, giữ domain agnostic; (b) nền tảng che mọi phức tạp và cung cấp dạng tự phục vụ.
- Danh sách capability (một vài): scalable polyglot big data storage; encryption at rest/in motion; data product versioning; data product schema; de-identification; unified access control và logging; pipeline implementation và orchestration; data product discovery, catalog registration và publishing; data governance và standardization; data product lineage; monitoring/alerting/log; quality metrics; in-memory caching; federated identity management; compute và data locality.
- Tiêu chí thành công: giảm **lead time để tạo data product mới** trên nền tảng (tự động ingestion qua config/script, script scaffold, auto-register với catalog).
- Cloud làm nền giảm chi phí vận hành nhưng không thay thế các abstraction mức cao hơn trong ngữ cảnh nghiệp vụ.
- Figure 11 mô tả việc tách và gắn domain-agnostic data pipeline infrastructure/tooling thành một data infrastructure as a platform riêng.

## Chuyển paradigm tới data mesh   ^[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh#s22]

- Tóm lại: nền tảng hiện tại *centralized*, *monolithic*, pipeline kết cấu cao, vận hành bởi siêu chuyên môn bị tách bản; data mesh là *distributed data products* quanh domain, sở hữu bởi team đa chức năng có data engineer và data product owner, dùng hạ tầng dữ liệu dùng chung để host, prep, serve.
- Figure 12: data mesh architecture from 30,000 foot view.
- Data lake và data warehouse chỉ là **node trên mesh**; có thể không cần data lake vì distributed log và storage đã cung cất immutable dataset; nhu cầu đổi format (vd labeling) thì domain đó tạo lake/hub riêng.
- Data lake không còn là trung tâm; áp dụng một phần nguyên tắc data lake (immutable data cho exploration/analytics) vào source oriented domain data product; dùng lại tooling data lake cho implementation nội bộ hoặc hạ tầng dùng chung.
- Quay lại [James Dixon 2010](https://jamesdixon.wordpress.com/2010/10/14/pentaho-hadoop-and-data-lakes/): data lake dành cho một domain, nhiều domain tạo thành "water garden".
- Chuyển *domain data product* thành first-class concern, data lake tooling và pipeline thành second-class (implementation detail) — đảo ngược mô hình tập trung.
- Công nghệ không phải giới hạn: Apache Beam / Google Cloud Dataflow cho batch-stream unification; Google Cloud Data Catalog cho discoverability, access control, governance; nhiều lựa chọn cloud storage cho polyglot storage.
- Ngôn ngữ mới: *serving* over *ingesting*; *discovering and using* over *extracting and loading*; *publishing events as streams* over *flowing data around* qua pipeline trung tâm; *ecosystem of data products* over *centralized data platform*.

## Liên kết

- [[#Kiến trúc nền tảng dữ liệu doanh nghiệp hiện tại]] **CONTRASTS_WITH** → [[#Kiến trúc nền tảng dữ liệu tiếp theo]] — mô hình tập trung/monolithic đối lập với mô hình domain phân tán
- [[#Centralized and monolithic]] **DETAILS** → [[#Kiến trúc nền tảng dữ liệu doanh nghiệp hiện tại]] — phân rã trung tâm thành các điểm áp lực cụ thể
- [[#Coupled pipeline decomposition]] **DETAILS** → [[#Kiến trúc nền tảng dữ liệu doanh nghiệp hiện tại]] — giải thích vì sao pipeline kết cấu
- [[#Siloed and hyper-specialized ownership]] **DETAILS** → [[#Kiến trúc nền tảng dữ liệu doanh nghiệp hiện tại]] — giải thích vì sao team bị tách bản
- [[#Phân rã và sở hữu dữ liệu theo domain]] **TRANSFORMS** → [[#Pipeline phân tán là chi tiết nội bộ của domain]] — từ pipeline chung sang pipeline nội bộ từng domain
- [[#Domain data như một sản phẩm]] **DEFINES_SCHEMA_OF** → [[#Discoverable]] — đặc tả các chất lượng bắt buộc của data product
- [[#Discoverable]] **PREREQUISITE_OF** → [[#Addressable]] — phải discover được rồi mới truy cập được
- [[#Addressable]] **PREREQUISITE_OF** → [[#Trustworthy and truthful]] — đặc tả địa chỉ để truy cập sản phẩm đáng tin
- [[#Giao thoa dữ liệu và kiến trúc domain phân tán]] **DETAILS** → [[#Chuyển paradigm tới data mesh]] — các mảnh xây dựng tổng hợp lại ở phần kết

## Liên quan

- [[data-architecture-concepts-and-types]] — cùng bộ sách, có mục data mesh và kho/lake/lakehouse
- [[serving-data]] — cùng bộ sách, có data product và semantic/metrics layer
- [[future-of-data-engineering]] — cùng bộ sách, về các xu hướng kiến trúc tương lai

## Nguồn

- [[how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh]] (silver) — https://martinfowler.com/articles/data-monolith-to-mesh.html
