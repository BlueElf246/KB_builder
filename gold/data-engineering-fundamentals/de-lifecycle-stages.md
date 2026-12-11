---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s62-s82]
updated: 2026-12-02
---

# Vòng đời data engineering: năm giai đoạn

Chương 2 giới thiệu *data engineering lifecycle* — khung mô tả data engineering "cradle to grave" (từ lúc sinh ra tới lúc kết thúc), là chủ đề trung tâm của cuốn sách: generation, storage, ingestion, transformation và serving data, đặt trên nền các undercurrents. Bài này trình bày từng giai đoạn cùng các khái niệm cốt lõi và bộ câu hỏi đánh giá của tác giả; phần undercurrents nằm ở [[de-lifecycle-undercurrents]].

## Vòng đời data engineering là gì   ^[fundamentals-of-data-engineering#s62-s63]

**Mục tiêu của sách.** Mục tiêu lớn của cuốn sách là khuyến khích người đọc thoát khỏi cách nhìn data engineering như một tập hợp công nghệ dữ liệu cụ thể. Bức tranh dữ liệu đang bùng nổ các công nghệ và thực hành mới, với mức trừu tượng và độ dễ dùng ngày càng cao. Chính vì công nghệ ngày càng trừu tượng hóa, data engineer sẽ ngày càng trở thành *data lifecycle engineer* — suy nghĩ và làm việc theo các **nguyên tắc** (principles) của quản lý vòng đời dữ liệu.

Chương 2 giới thiệu *data engineering lifecycle* — chủ đề trung tâm của sách, là khung mô tả data engineering "cradle to grave". Chương cũng giới thiệu các **undercurrents** của vòng đời: những nền tảng then chốt chống đỡ mọi nỗ lực data engineering.

**Vòng đời gồm những gì.** Data engineering lifecycle gồm các stage biến "nguyên liệu" dữ liệu thô thành một sản phẩm cuối hữu ích, sẵn sàng cho analyst, data scientist, ML engineer và những người khác tiêu thụ. Chương này giới thiệu các stage chính, tập trung vào khái niệm cốt lõi của từng stage và để dành chi tiết cho các chương sau. Vòng đời được chia thành năm stage (Figure 2-1, phần trên — "Components and undercurrents of the data engineering lifecycle"):

| # | Giai đoạn | Ý chính |
| --- | --- | --- |
| 1 | Generation | lấy dữ liệu từ source system |
| 2 | Storage | lưu trữ — thực tế là nền móng chạy suốt các giai đoạn khác |
| 3 | Ingestion | thu thập dữ liệu về |
| 4 | Transformation | biến đổi thành dạng hữu ích |
| 5 | Serving data | mục tiêu trung tâm: phục vụ người dùng dữ liệu |

Vòng đời bắt đầu bằng việc lấy dữ liệu từ source system và lưu nó lại. Tiếp theo, dữ liệu được transform, rồi đi tới mục tiêu trung tâm: phục vụ dữ liệu (serving) cho analyst, data scientist, ML engineer và những người khác. Trên thực tế, storage diễn ra suốt vòng đời khi dữ liệu chảy từ đầu tới cuối — vì vậy sơ đồ vẽ "stage" storage như một **nền móng** đỡ các stage khác.

- Nhìn chung, các stage ở giữa — storage, ingestion, transformation — có thể hơi lẫn lộn vào nhau, và điều đó không sao. Dù sách tách vòng đời thành các phần riêng biệt, đây không phải lúc nào cũng là một luồng liên tục, gọn gàng: các stage có thể lặp lại, diễn ra không theo thứ tự, chồng lấn, hoặc đan vào nhau theo những cách thú vị và bất ngờ.
- Làm "đá nền" là **undercurrents** (Figure 2-1, phần dưới) cắt ngang nhiều stage của vòng đời: security, data management, DataOps, data architecture, orchestration và software engineering. Không phần nào của data engineering lifecycle có thể vận hành đầy đủ nếu thiếu các undercurrents này.

## Data lifecycle và data engineering lifecycle   ^[fundamentals-of-data-engineering#s64]

Người đọc có thể thắc mắc khác biệt giữa data lifecycle tổng thể và data engineering lifecycle là gì. Khác biệt này khá tinh tế: data engineering lifecycle là **tập con** của toàn bộ data lifecycle (Figure 2-2 — "The data engineering lifecycle is a subset of the full data lifecycle"). Trong khi data lifecycle đầy đủ bao quát dữ liệu trong toàn bộ đời sống của nó, data engineering lifecycle chỉ tập trung vào những stage mà data engineer **kiểm soát**.

## Generation: source systems   ^[fundamentals-of-data-engineering#s65]

**Source system là gì.** *Source system* là nơi phát sinh dữ liệu được dùng trong data engineering lifecycle. Ví dụ, source system có thể là một thiết bị IoT, một message queue của ứng dụng, hay một transactional database. Data engineer tiêu thụ dữ liệu từ source system nhưng thường **không sở hữu hay kiểm soát** chính source system đó. Data engineer cần hiểu ở mức làm việc được: source system vận hành ra sao, sinh dữ liệu thế nào, tần suất và velocity của dữ liệu, và mức đa dạng (variety) của dữ liệu nó sinh ra.

Engineer cũng cần giữ **kênh liên lạc mở** với chủ của source system về những thay đổi có thể làm gãy pipeline và analytics. Code ứng dụng có thể đổi cấu trúc dữ liệu trong một field, hoặc team ứng dụng thậm chí có thể quyết định migrate backend sang một công nghệ database hoàn toàn mới.

Một thách thức lớn của data engineering là số lượng source system đa dạng đến chóng mặt mà engineer phải làm việc cùng và hiểu được. Để minh họa, sách xem hai source system phổ biến — một rất truyền thống (application database), một ví dụ mới hơn (IoT swarm):

- **Application database** (Figure 2-3 — "Source system example: an application database"): một source system truyền thống gồm nhiều application server được một database hỗ trợ. Mẫu source system này trở nên phổ biến từ thập niên 1980 cùng thành công bùng nổ của hệ quản trị cơ sở dữ liệu quan hệ (RDBMS). Mẫu application + database vẫn phổ biến tới hôm nay, với nhiều biến thể hiện đại theo sự tiến hóa của thực hành phát triển phần mềm — ví dụ, ứng dụng thường gồm nhiều cặp service/database nhỏ theo kiểu microservices thay vì một khối monolith duy nhất.
- **IoT swarm** (Figure 2-4 — "Source system example: an IoT swarm and message queue"): một đội thiết bị (các hình tròn trong hình) gửi message dữ liệu (các hình chữ nhật) về một hệ thống thu thập trung tâm. Loại source system IoT này ngày càng phổ biến khi các thiết bị IoT như sensor, thiết bị thông minh và nhiều thứ khác ngày càng xuất hiện nhiều ngoài thực tế.

## Đánh giá source system   ^[fundamentals-of-data-engineering#s66]

Khi đánh giá source system có nhiều điều cần cân nhắc, gồm cách hệ thống xử lý ingestion, state và việc sinh dữ liệu. Dưới đây là bộ câu hỏi đánh giá khởi đầu mà data engineer phải xem xét:

- Đặc tính cốt lõi của nguồn dữ liệu là gì? Nó là một ứng dụng? Một đàn (swarm) thiết bị IoT?
- Dữ liệu được lưu (persist) trong source system thế nào? Được lưu lâu dài, hay chỉ tạm thời rồi bị xóa nhanh?
- Dữ liệu được sinh ra với tốc độ nào? Bao nhiêu events mỗi giây? Bao nhiêu gigabyte mỗi giờ?
- Data engineer có thể kỳ vọng mức nhất quán nào ở dữ liệu output? Nếu chạy data-quality check trên output, tình trạng dữ liệu không nhất quán xảy ra thường xuyên tới đâu — null ở chỗ không lường trước, định dạng tồi, v.v.?
- Lỗi xảy ra thường xuyên tới mức nào?
- Dữ liệu có chứa bản trùng (duplicate) không?
- Có giá trị nào đến muộn không, thậm chí muộn hơn nhiều so với các message khác được sinh ra cùng lúc?
- Schema của dữ liệu được ingest là gì? Data engineer có phải join qua nhiều bảng, thậm chí nhiều hệ thống, mới có được bức tranh đầy đủ về dữ liệu?
- Nếu schema thay đổi (ví dụ thêm một cột mới), việc đó được xử lý thế nào và được thông báo tới các stakeholder downstream ra sao?
- Nên pull dữ liệu từ source system với tần suất nào?
- Với hệ thống stateful (ví dụ một database theo dõi thông tin tài khoản khách hàng), dữ liệu được cung cấp dưới dạng **periodic snapshot** hay **update event từ change data capture (CDC)**? Logic thực hiện thay đổi là gì, và các thay đổi được theo dõi trong source database thế nào?
- Ai/cái gì là data provider sẽ truyền dữ liệu cho downstream tiêu thụ?
- Việc đọc từ nguồn dữ liệu có ảnh hưởng tới hiệu năng của nó không?
- Source system có phụ thuộc dữ liệu upstream không? Các hệ thống upstream đó có đặc tính gì?
- Đã có data-quality check để phát hiện dữ liệu đến muộn hoặc bị thiếu chưa?

Các nguồn sinh ra dữ liệu cho hệ thống downstream tiêu thụ, gồm spreadsheet do con người tạo, IoT sensor, ứng dụng web và mobile. Mỗi nguồn có volume và nhịp (cadence) sinh dữ liệu riêng. Data engineer nên biết nguồn sinh dữ liệu ra sao, kể cả các "quirk" hay sắc thái liên quan, và cũng cần hiểu **giới hạn** của source system mình tương tác. Ví dụ: chạy query analytics trên application database nguồn có gây tranh chấp tài nguyên (resource contention) và vấn đề hiệu năng không?

**Schema** là một trong những sắc thái khó nhất của dữ liệu nguồn. *Schema* định nghĩa tổ chức phân cấp của dữ liệu: về mặt logic, có thể nhìn dữ liệu ở mức cả source system, đi sâu xuống từng bảng, rồi tới cấu trúc của từng field. Schema của dữ liệu gửi từ source system được xử lý theo nhiều cách; hai lựa chọn phổ biến là schemaless và fixed schema:

- **Schemaless** không có nghĩa là không có schema. Thay vào đó, ứng dụng định nghĩa schema ngay khi ghi dữ liệu — dù ghi vào message queue, flat file, blob hay document database như MongoDB.
- **Fixed schema**: mô hình truyền thống hơn, xây trên storage của relational database, dùng schema cố định do database cưỡng chế; mọi lần ghi từ ứng dụng phải tuân theo schema đó.
- Cả hai mô hình đều gây khó cho data engineer. Schema thay đổi theo thời gian; thực tế, schema evolution còn được khuyến khích trong cách phát triển phần mềm Agile. Một phần then chốt trong công việc của data engineer là lấy dữ liệu thô theo schema của source system và biến nó thành output có giá trị cho analytics — việc này càng khó hơn khi schema nguồn tiến hóa.

Sách đi sâu vào source systems ở chương 5; schema và data modeling lần lượt được bàn ở chương 6 và chương 8.

## Storage   ^[fundamentals-of-data-engineering#s67]

Cần có chỗ để lưu dữ liệu. Chọn giải pháp storage là chìa khóa cho thành công ở phần còn lại của data lifecycle, và cũng là một trong những stage phức tạp nhất, vì nhiều lý do:
1. Kiến trúc dữ liệu trên cloud thường tận dụng **nhiều** giải pháp storage cùng lúc.
2. Rất ít giải pháp storage chỉ thuần làm nhiệm vụ lưu trữ; nhiều giải pháp hỗ trợ cả query transformation phức tạp — ngay cả giải pháp object storage cũng có thể hỗ trợ khả năng query mạnh, ví dụ Amazon S3 Select.
3. Dù storage là một stage của data engineering lifecycle, nó thường xuyên chạm tới các stage khác như ingestion, transformation và serving.

Storage chạy suốt toàn bộ data engineering lifecycle, thường xuất hiện ở nhiều chỗ trong một data pipeline, với các hệ storage giao thoa với source system, ingestion, transformation và serving. Theo nhiều cách, **cách dữ liệu được lưu ảnh hưởng tới cách nó được dùng** ở mọi stage của vòng đời. Ví dụ: cloud data warehouse có thể lưu dữ liệu, xử lý dữ liệu trong pipeline, và phục vụ nó cho analyst. Các streaming framework như Apache Kafka và Pulsar có thể đồng thời đóng vai trò hệ ingestion, storage và query cho message, còn object storage là một lớp chuẩn để truyền dữ liệu.

## Đánh giá storage system   ^[fundamentals-of-data-engineering#s68]

Một số câu hỏi kỹ thuật then chốt khi chọn storage system cho data warehouse, data lakehouse, database hay object storage:

- Giải pháp storage này có tương thích với tốc độ ghi và đọc mà kiến trúc yêu cầu không?
- Storage có tạo bottleneck cho các tiến trình downstream không?
- Có hiểu công nghệ storage này hoạt động thế nào không? Đang dùng storage system một cách tối ưu hay đang làm những "hành vi trái tự nhiên" (unnatural acts)? Ví dụ: có đang áp tần suất cao các cập nhật random access lên một hệ object storage không? (Đây là **antipattern** với chi phí hiệu năng đáng kể.)
- Storage system có chịu được quy mô dự kiến trong tương lai không? Cần xét mọi giới hạn dung lượng của storage system: tổng dung lượng khả dụng, tốc độ thao tác đọc, khối lượng ghi, v.v.
- Người dùng và tiến trình downstream có lấy được dữ liệu trong khung **service-level agreement (SLA)** yêu cầu không?
- Có đang thu metadata về schema evolution, data flow, data lineage, v.v. không? Metadata ảnh hưởng lớn tới mức hữu dụng của dữ liệu. Metadata là **khoản đầu tư cho tương lai**, tăng mạnh khả năng khám phá (discoverability) và tri thức tổ chức, giúp các dự án và thay đổi kiến trúc sau này trôi chảy hơn.
- Đây là giải pháp thuần lưu trữ (object storage), hay hỗ trợ các pattern query phức tạp (tức cloud data warehouse)?
- Storage system có schema-agnostic (object storage)? Flexible schema (Cassandra)? Hay enforced schema (cloud data warehouse)?
- Đang theo dõi master data, chất lượng dữ liệu của golden records, và data lineage cho data governance thế nào? (Sách bàn thêm ở mục "Data Management", trang 50.)
- Đang xử lý tuân thủ quy định (regulatory compliance) và **data sovereignty** thế nào? Ví dụ: có được lưu dữ liệu ở một số vùng địa lý nhưng không được ở các vùng khác?

## Nhiệt độ dữ liệu   ^[fundamentals-of-data-engineering#s69]

Không phải dữ liệu nào cũng được truy cập theo cùng một cách; pattern truy xuất thay đổi rất nhiều tùy dữ liệu được lưu và query. Từ đó sinh ra khái niệm "nhiệt độ" (temperature) của dữ liệu: **tần suất truy cập quyết định nhiệt độ của dữ liệu**.

| Nhiệt độ | Tần suất truy cập | Cách lưu |
| --- | --- | --- |
| Hot | nhiều lần/ngày, có khi nhiều lần/giây (hệ phục vụ request người dùng) | lưu để truy xuất nhanh ("nhanh" tùy use case) |
| Lukewarm | thỉnh thoảng — hàng tuần, hàng tháng | — |
| Cold | hiếm khi query; giữ vì compliance hoặc phòng sự cố thảm họa | hệ archival; xưa là băng từ gửi đi kho xa, nay là storage tier cloud rất rẻ/tháng nhưng phí truy xuất cao |

- **Hot data** là dữ liệu được truy cập thường xuyên nhất — thường được lấy nhiều lần mỗi ngày, có khi nhiều lần mỗi giây, ví dụ trong các hệ thống phục vụ request của người dùng. Dữ liệu này nên được lưu để truy xuất nhanh, trong đó "nhanh" là tương đối theo use case.
- **Lukewarm data** có thể được truy cập thỉnh thoảng — chẳng hạn mỗi tuần hoặc mỗi tháng.
- **Cold data** hiếm khi được query và phù hợp để lưu trong hệ archival. Cold data thường được giữ vì mục đích compliance, hoặc phòng trường hợp một hệ thống khác gặp sự cố thảm họa. "Ngày xưa", cold data được lưu trên băng từ và gửi tới các cơ sở lưu trữ ở xa; trong môi trường cloud, vendor cung cấp các storage tier chuyên biệt với chi phí lưu trữ hàng tháng rất rẻ nhưng giá truy xuất dữ liệu cao.

## Chọn storage system   ^[fundamentals-of-data-engineering#s70]

Nên dùng loại giải pháp storage nào? Điều này phụ thuộc vào use case, volume dữ liệu, tần suất ingestion, format và kích thước của dữ liệu được ingest — về cơ bản chính là các cân nhắc then chốt trong danh sách câu hỏi ở trên. **Không có khuyến nghị storage "one-size-fits-all"** nào áp dụng chung; mọi công nghệ storage đều có trade-off của nó. Có vô số loại công nghệ storage, và rất dễ bị choáng ngợp khi quyết định lựa chọn tốt nhất cho kiến trúc dữ liệu của mình.

Chương 6 trình bày chi tiết hơn các best practice và cách tiếp cận storage, cũng như sự giao thoa giữa storage và các stage khác của vòng đời.

## Ingestion   ^[fundamentals-of-data-engineering#s71]

Sau khi đã hiểu nguồn dữ liệu, đặc tính của source system đang dùng và cách dữ liệu được lưu, cần thu thập dữ liệu về. Stage tiếp theo của data engineering lifecycle là **data ingestion** từ source system.

Theo kinh nghiệm của tác giả, **source systems và ingestion là những bottleneck đáng kể nhất** của data engineering lifecycle. Source system thường nằm ngoài tầm kiểm soát trực tiếp, có thể bất ngờ ngừng phản hồi hoặc cung cấp dữ liệu chất lượng kém. Hoặc chính dịch vụ ingestion có thể ngừng hoạt động một cách bí ẩn vì nhiều lý do. Kết quả là luồng dữ liệu dừng lại hoặc cung cấp không đủ dữ liệu cho storage, processing và serving.

Source và hệ ingestion thiếu tin cậy tạo **hiệu ứng lan truyền** (ripple effect) khắp data engineering lifecycle. Nhưng nếu đã trả lời được những câu hỏi lớn về source system thì tình hình đã khá ổn.

## Câu hỏi cho ingestion   ^[fundamentals-of-data-engineering#s72]

Khi chuẩn bị thiết kế kiến trúc hoặc xây dựng một hệ thống, đây là những câu hỏi chính về stage ingestion:

- Use case của dữ liệu đang ingest là gì? Có thể tái sử dụng dữ liệu này thay vì tạo nhiều phiên bản của cùng một dataset không?
- Các hệ thống sinh và ingest dữ liệu này có hoạt động tin cậy không, và dữ liệu có sẵn khi cần không?
- Đích đến (destination) của dữ liệu sau ingestion là đâu?
- Sẽ cần truy cập dữ liệu với tần suất nào?
- Dữ liệu thường đến với volume bao nhiêu?
- Dữ liệu ở format nào? Hệ storage và transformation downstream có xử lý được format này không?
- Dữ liệu nguồn có ở trạng thái tốt để dùng ngay downstream không? Nếu có, trong bao lâu, và điều gì có thể khiến nó không dùng được nữa?
- Nếu dữ liệu đến từ streaming source, có cần transform trước khi tới đích không? Một **in-flight transformation** — dữ liệu được transform ngay trong chính stream — có phù hợp không?

Đây mới chỉ là một mẫu các yếu tố cần nghĩ tới với ingestion; chương 7 bàn các câu hỏi này và nhiều hơn nữa. Trước khi rời stage này, sách điểm qua hai khái niệm ingestion lớn: **batch vs streaming** và **push vs pull**.

## Batch và streaming   ^[fundamentals-of-data-engineering#s73]

- Hầu như mọi dữ liệu ta xử lý **vốn mang tính streaming**: dữ liệu gần như luôn được sinh ra và cập nhật liên tục tại nguồn. **Batch ingestion** đơn giản chỉ là một cách chuyên biệt và tiện lợi để xử lý stream này theo những khối lớn — ví dụ xử lý dữ liệu của cả một ngày trong một batch duy nhất.
- **Streaming ingestion** cho phép cung cấp dữ liệu cho hệ thống downstream — dù là ứng dụng khác, database hay hệ analytics — theo cách liên tục, real-time. Ở đây *real-time* (hay *near real-time*) nghĩa là dữ liệu có ở hệ downstream một thời gian ngắn sau khi được sinh ra (ví dụ chưa tới một giây sau). Mức latency đủ để gọi là real-time thay đổi theo domain và yêu cầu.
- Dữ liệu batch được ingest hoặc theo một khoảng thời gian định trước, hoặc khi dữ liệu đạt một ngưỡng kích thước định sẵn. Batch ingestion là một **"one-way door"** (cánh cửa một chiều): một khi dữ liệu đã bị chia thành batch, latency cho người tiêu thụ downstream bị giới hạn một cách cố hữu. Do giới hạn của các hệ thống legacy, batch từng là cách mặc định để ingest dữ liệu trong thời gian dài. Batch processing vẫn là cách cực kỳ phổ biến để ingest dữ liệu cho downstream tiêu thụ, đặc biệt trong analytics và ML.
- Tuy nhiên, việc tách storage và compute trong nhiều hệ thống, cùng sự phổ biến khắp nơi của các nền tảng event-streaming và processing, khiến việc xử lý liên tục các data stream dễ tiếp cận hơn nhiều và ngày càng phổ biến. Lựa chọn giữa hai cách phần lớn phụ thuộc vào use case và kỳ vọng về độ kịp thời (timeliness) của dữ liệu.

## Cân nhắc batch hay stream   ^[fundamentals-of-data-engineering#s74]

Có nên đi theo hướng streaming-first? Dù cách tiếp cận streaming-first hấp dẫn, có rất nhiều trade-off cần hiểu và cân nhắc. Dưới đây là những câu hỏi nên tự đặt ra khi xác định streaming ingestion có phải lựa chọn phù hợp hơn batch ingestion không:
- Nếu ingest dữ liệu real-time, hệ storage downstream có chịu được tốc độ luồng dữ liệu không?
- Có thật sự cần ingestion real-time ở mức mili-giây? Hay cách tiếp cận **micro-batch** — gom dữ liệu rồi ingest, chẳng hạn mỗi phút một lần — là đủ?
- Use case của streaming ingestion là gì? Triển khai streaming đem lại lợi ích cụ thể nào? Nếu có dữ liệu real-time, có thể thực hiện hành động gì trên dữ liệu đó mà là cải thiện so với batch?
- Cách tiếp cận streaming-first có tốn hơn về thời gian, tiền bạc, bảo trì, downtime và opportunity cost so với chỉ đơn giản làm batch không?
- Pipeline và hệ thống streaming có tin cậy và có dự phòng (redundant) khi hạ tầng hỏng không?
- Công cụ nào phù hợp nhất cho use case? Nên dùng managed service (Amazon Kinesis, Google Cloud Pub/Sub, Google Cloud Dataflow) hay tự dựng các instance Kafka, Flink, Spark, Pulsar, v.v.? Nếu tự dựng, ai sẽ quản lý? Chi phí và trade-off là gì?
- Nếu đang deploy một ML model, có lợi ích gì từ online prediction và có thể là continuous training?
- Có đang lấy dữ liệu từ một production instance đang chạy không? Nếu có, tiến trình ingestion ảnh hưởng thế nào tới source system này?

Như vậy, streaming-first có vẻ là ý hay nhưng không phải lúc nào cũng đơn giản; chi phí và độ phức tạp tăng thêm là điều cố hữu. Nhiều ingestion framework tốt xử lý được cả kiểu batch lẫn micro-batch. Tác giả cho rằng batch là cách tiếp cận xuất sắc cho nhiều use case phổ biến như model training và báo cáo hàng tuần. Chỉ áp dụng streaming real-time thực sự **sau khi đã xác định được business use case** biện minh cho các trade-off so với dùng batch.

## Push và pull   ^[fundamentals-of-data-engineering#s75]

- Trong mô hình ingestion **push**, source system ghi dữ liệu ra một đích — dù là database, object store hay filesystem. Trong mô hình **pull**, dữ liệu được lấy về từ source system. Ranh giới giữa hai paradigm push và pull có thể khá mờ; dữ liệu thường vừa được push vừa được pull khi đi qua các stage khác nhau của một data pipeline.
- Các ví dụ trong sách:

| Cơ chế | Kiểu | Mô tả |
| --- | --- | --- |
| ETL truyền thống (batch) | pull | chữ *E* (extract) cho thấy pull: hệ ingestion query snapshot bảng nguồn theo lịch cố định |
| CDC qua message mỗi lần row thay đổi | push | message được push vào queue, hệ ingestion nhặt lên |
| CDC qua binary log | push | DB push vào log; ingestion đọc log, gần như không thêm tải cho DB |
| Batch CDC theo timestamp | pull | ingestion query và kéo các row đổi từ lần cập nhật trước |
| Streaming ingestion | push | dữ liệu bỏ qua DB backend, push thẳng tới endpoint, thường được đệm bởi event-streaming platform |

- **ETL.** Quy trình extract, transform, load (ETL) thường dùng trong các workflow ingestion hướng batch. Phần *extract* (*E*) của ETL cho thấy rõ đây là mô hình ingestion pull. Trong ETL truyền thống, hệ ingestion query một snapshot hiện tại của bảng nguồn theo lịch cố định. Sách sẽ bàn thêm về ETL và extract, load, transform (ELT) trong suốt cuốn sách.
- **CDC liên tục** được thực hiện theo một vài cách. Một cách phổ biến kích hoạt một message mỗi khi một row thay đổi trong source database; message này được *push* vào một queue, nơi hệ ingestion nhặt nó lên. Một cách CDC phổ biến khác dùng **binary log**, ghi lại mọi commit vào database: database *push* vào log của nó, hệ ingestion đọc log nhưng ngoài ra không tương tác trực tiếp với database, nên gần như không thêm tải nào cho source database. Một số phiên bản **batch CDC** dùng pattern *pull* — ví dụ trong CDC dựa trên timestamp, hệ ingestion query source database và kéo về các row đã thay đổi kể từ lần cập nhật trước.
- **Streaming ingestion.** Dữ liệu bỏ qua database backend và được push thẳng tới một endpoint, thường được đệm bởi một nền tảng event-streaming. Pattern này hữu ích với các đội IoT sensor phát dữ liệu cảm biến: thay vì dựa vào database để duy trì state hiện tại, ta chỉ đơn giản coi mỗi lần đo được ghi nhận là một **event**. Pattern này cũng ngày càng phổ biến trong ứng dụng phần mềm vì nó đơn giản hóa xử lý real-time, cho phép developer ứng dụng tùy biến message của mình cho analytics downstream, và giúp cuộc sống của data engineer đơn giản hơn rất nhiều.

Chương 7 bàn sâu các best practice và kỹ thuật ingestion. Tiếp theo là stage transformation.

## Transformation   ^[fundamentals-of-data-engineering#s76]

Sau khi đã ingest và lưu dữ liệu, cần làm gì đó với nó. Stage tiếp theo của data engineering lifecycle là *transformation*: dữ liệu cần được đổi từ dạng gốc sang thứ hữu ích cho các use case downstream. Không có transformation đúng mức, dữ liệu sẽ "nằm im" (inert) và không ở dạng hữu ích cho report, phân tích hay ML. Thông thường, stage transformation là nơi dữ liệu **bắt đầu tạo giá trị** cho người dùng downstream tiêu thụ.
- Ngay sau ingestion, các transformation cơ bản map dữ liệu sang kiểu đúng (ví dụ đổi dữ liệu string đã ingest sang kiểu số và ngày), đưa record về định dạng chuẩn, và loại bỏ record xấu.
- Các giai đoạn transformation sau có thể biến đổi schema dữ liệu và áp normalization.
- Xa hơn về downstream, có thể áp aggregation quy mô lớn cho báo cáo hoặc featurize dữ liệu cho các tiến trình ML.

## Cân nhắc cho transformation   ^[fundamentals-of-data-engineering#s77]

- Khi xem xét transformation trong data engineering lifecycle, nên cân nhắc: chi phí và lợi tức đầu tư (**ROI**) của transformation là gì, giá trị nghiệp vụ đi kèm là gì? Transformation có đơn giản và tự cô lập (self-isolated) nhất có thể không? Transformation hỗ trợ những business rule nào?
- Có thể transform dữ liệu theo batch hoặc trong lúc streaming in flight. Như đã nói ở mục "Ingestion" (trang 39), hầu như mọi dữ liệu bắt đầu đời sống của nó dưới dạng một stream liên tục; batch chỉ là một cách chuyên biệt để xử lý data stream. Batch transformation hiện áp đảo về độ phổ biến, nhưng với sự phổ biến ngày càng tăng của các giải pháp stream-processing và lượng dữ liệu streaming nói chung tăng lên, tác giả dự đoán streaming transformation sẽ tiếp tục phổ biến hơn, có lẽ sẽ sớm thay thế hoàn toàn batch processing ở một số domain.
- Về mặt logic, sách coi transformation là một vùng độc lập của vòng đời, nhưng thực tế phức tạp hơn nhiều: transformation thường **đan xen** với các phase khác. Thông thường dữ liệu được transform ngay trong source system hoặc in flight trong lúc ingestion. Ví dụ, source system có thể gắn một event timestamp vào record trước khi chuyển nó tới tiến trình ingestion; hoặc một record trong streaming pipeline có thể được "enrich" thêm field và phép tính trước khi được gửi tới data warehouse. Transformation có mặt khắp nơi trong các phần của vòng đời. Data preparation, data wrangling và cleaning — những tác vụ mang tính biến đổi này đều tạo giá trị cho người tiêu thụ dữ liệu cuối.
- **Business logic** là động lực chính của data transformation, thường thông qua data modeling. Dữ liệu chuyển business logic thành các phần tử tái sử dụng được — ví dụ, một "sale" nghĩa là "ai đó mua của tôi 12 khung ảnh với giá $30 mỗi cái, tổng cộng $360". Data modeling rất quan trọng để có bức tranh rõ ràng và cập nhật về quy trình nghiệp vụ. Một cái nhìn đơn giản vào giao dịch bán lẻ thô có thể chẳng hữu ích nếu không thêm logic của quy tắc kế toán để CFO có bức tranh rõ ràng về sức khỏe tài chính. Hãy bảo đảm có một **cách tiếp cận chuẩn** để cài đặt business logic trên mọi transformation.
- **Featurization** dữ liệu cho ML là một quy trình transformation khác. Featurization nhằm trích xuất và tăng cường các feature hữu ích cho việc train ML model. Featurization có thể là một "nghệ thuật bí ẩn" (dark art), kết hợp domain expertise (để nhận ra feature nào có thể quan trọng cho dự đoán) với kinh nghiệm sâu về data science. Điểm chính với cuốn sách: một khi data scientist đã xác định cách featurize dữ liệu, data engineer có thể **tự động hóa** quy trình featurization trong stage transformation của data pipeline.
- Transformation là một chủ đề sâu rộng mà phần giới thiệu ngắn này không thể bàn trọn. Chương 8 đi sâu vào queries, data modeling và các thực hành, sắc thái transformation khác nhau.

## Serving data   ^[fundamentals-of-data-engineering#s78]

Đây là stage cuối của data engineering lifecycle. Dữ liệu đã được ingest, lưu trữ và transform thành các cấu trúc nhất quán, hữu ích; giờ là lúc **lấy giá trị từ dữ liệu**. "Lấy giá trị" từ dữ liệu có nghĩa khác nhau với những người dùng khác nhau.

Dữ liệu có *giá trị* khi được dùng cho mục đích thực tế; dữ liệu không được tiêu thụ hay query thì chỉ đơn giản là "nằm im". **Data vanity project** (dự án dữ liệu phô trương) là rủi ro lớn cho công ty. Nhiều công ty theo đuổi vanity project trong thời kỳ big data, gom những dataset khổng lồ vào data lake mà không bao giờ được tiêu thụ theo cách hữu ích nào. Thời kỳ cloud đang khơi lên một làn sóng vanity project mới, xây trên các data warehouse, hệ object storage và công nghệ streaming mới nhất. Dự án dữ liệu phải **có chủ đích** xuyên suốt vòng đời: mục đích nghiệp vụ cuối cùng của dữ liệu được thu thập, làm sạch và lưu trữ cẩn thận đến vậy là gì?

Data serving có lẽ là phần thú vị nhất của data engineering lifecycle — nơi "phép màu" xảy ra, nơi ML engineer có thể áp dụng những kỹ thuật tiên tiến nhất. Sách xem xét ba cách dùng dữ liệu phổ biến: analytics, ML và reverse ETL.

## Analytics   ^[fundamentals-of-data-engineering#s79]

Analytics là cốt lõi của hầu hết nỗ lực dữ liệu. Khi dữ liệu đã được lưu và transform, có thể tạo report hoặc dashboard và làm ad hoc analysis trên dữ liệu. Trước đây phần lớn analytics là BI, nay nó gồm thêm các khía cạnh khác như operational analytics và embedded analytics (Figure 2-5 — "Types of analytics"):

| Loại | Đặc điểm |
| --- | --- |
| **Business intelligence (BI)** | Mô tả trạng thái quá khứ và hiện tại của doanh nghiệp, cần business logic. Xu hướng **logic-on-read**: lưu dữ liệu sạch nhưng khá thô, BI giữ kho business logic/định nghĩa và dùng nó khi query data warehouse để report khớp định nghĩa nghiệp vụ. Khi trưởng thành, công ty đi từ ad hoc sang **self-service analytics** (người dùng tự truy cập, không cần IT) — dễ trên lý thuyết nhưng khó thực tế vì chất lượng dữ liệu kém, silo tổ chức, thiếu kỹ năng. |
| **Operational analytics** | Chi tiết vận hành để hành động ngay: xem tồn kho trực tiếp, dashboard real-time sức khỏe website/app. Dữ liệu tiêu thụ real-time từ source hoặc streaming pipeline; tập trung hiện tại, không nhất thiết xu hướng lịch sử. |
| **Embedded analytics** (customer-facing) | Analytics cung cấp cho khách trên nền SaaS. BI nội bộ có khán giả hẹp, vài vai trò/tier truy cập. Embedded thì request rate và tải tăng mạnh, access control phức tạp và quan trọng hơn nhiều — có thể phục vụ hàng nghìn khách, mỗi khách chỉ thấy dữ liệu của mình. Lỗi truy cập nội bộ chỉ dẫn tới review quy trình; rò dữ liệu giữa khách hàng là vi phạm niềm tin lớn, lên báo, mất khách. Hãy thu nhỏ "blast radius", áp security mức tenant/dữ liệu trong storage và mọi nơi có khả năng rò rỉ. |

**Business intelligence.** BI tập hợp dữ liệu đã thu thập để mô tả trạng thái quá khứ và hiện tại của doanh nghiệp. BI đòi hỏi dùng business logic để xử lý dữ liệu thô. Data serving cho analytics là thêm một vùng nữa mà các stage của vòng đời có thể rối vào nhau: business logic thường được áp lên dữ liệu ở stage transformation, nhưng cách tiếp cận **logic-on-read** ngày càng phổ biến — dữ liệu được lưu ở dạng sạch nhưng khá thô, với tối thiểu business logic hậu xử lý. Hệ BI duy trì một kho business logic và định nghĩa; business logic này được dùng để query data warehouse sao cho report và dashboard khớp với định nghĩa nghiệp vụ.

Khi công ty tăng mức trưởng thành dữ liệu, nó sẽ chuyển từ ad hoc data analysis sang **self-service analytics**, cho phép người dùng nghiệp vụ truy cập dữ liệu một cách dân chủ hóa mà không cần IT can thiệp. Năng lực self-service analytics giả định dữ liệu đủ tốt để mọi người trong tổ chức có thể tự truy cập, cắt lát (slice and dice) theo ý muốn và có insight ngay lập tức. Dù đơn giản trên lý thuyết, self-service analytics khó thực hiện trong thực tế, chủ yếu vì chất lượng dữ liệu kém, silo tổ chức và thiếu kỹ năng dữ liệu phù hợp thường cản trở việc dùng analytics rộng rãi.

**Operational analytics** tập trung vào các chi tiết vận hành ở mức hạt mịn, thúc đẩy những hành động mà người dùng report có thể làm ngay. Ví dụ: một live view tồn kho, hoặc dashboard real-time về sức khỏe website hay ứng dụng. Trường hợp này dữ liệu được tiêu thụ real-time, trực tiếp từ source system hoặc từ một streaming data pipeline. Loại insight của operational analytics khác BI truyền thống vì nó tập trung vào hiện tại và không nhất thiết quan tâm xu hướng lịch sử.

**Embedded analytics.** Lý do tách embedded analytics (analytics hướng khách hàng) riêng khỏi BI: trên thực tế, analytics cung cấp cho khách hàng trên một nền tảng SaaS đi kèm một bộ yêu cầu và phức tạp riêng. BI nội bộ đối diện khán giả hạn chế và thường trình bày một số ít view thống nhất; access control quan trọng nhưng không quá phức tạp, được quản lý bằng một nhóm nhỏ role và access tier. Với embedded analytics, tốc độ request report — và gánh nặng tương ứng lên hệ analytics — tăng vọt; access control phức tạp và quan trọng hơn đáng kể. Doanh nghiệp có thể đang phục vụ analytics và dữ liệu riêng cho hàng nghìn khách hàng trở lên, và mỗi khách phải thấy dữ liệu của mình và **chỉ** dữ liệu của mình. Một lỗi truy cập dữ liệu nội bộ trong công ty nhiều khả năng chỉ dẫn tới một cuộc review quy trình; còn rò rỉ dữ liệu giữa các khách hàng sẽ bị coi là vi phạm niềm tin nghiêm trọng, dẫn tới sự chú ý của truyền thông và mất khách đáng kể. Hãy thu nhỏ "blast radius" liên quan tới rò rỉ dữ liệu và lỗ hổng bảo mật; áp security ở mức tenant hoặc mức dữ liệu trong storage và ở bất cứ đâu có khả năng rò rỉ dữ liệu.

## Multitenancy   ^[fundamentals-of-data-engineering#s80]

Nhiều hệ storage và analytics hiện nay hỗ trợ multitenancy theo nhiều cách khác nhau. Data engineer có thể chọn lưu dữ liệu của nhiều khách hàng trong các bảng chung để có một góc nhìn hợp nhất cho analytics và ML nội bộ. Dữ liệu này được trình bày ra ngoài cho từng khách hàng thông qua **logical view** với các control và filter được định nghĩa phù hợp. Data engineer có trách nhiệm hiểu đến từng chi tiết nhỏ về multitenancy trong những hệ thống mình triển khai, để bảo đảm bảo mật và cô lập dữ liệu tuyệt đối.

## Machine learning   ^[fundamentals-of-data-engineering#s81]

- Sự xuất hiện và thành công của ML là một trong những cuộc cách mạng công nghệ thú vị nhất. Khi tổ chức đạt mức trưởng thành dữ liệu cao, họ mới có thể bắt đầu nhận diện những bài toán phù hợp với ML và tổ chức một thực hành (practice) quanh nó.
- Trách nhiệm của data engineer chồng lấn đáng kể giữa analytics và ML, và ranh giới giữa data engineering, ML engineering và analytics engineering có thể mờ. Ví dụ: data engineer có thể cần hỗ trợ các Spark cluster phục vụ cả analytics pipeline lẫn việc train ML model; có thể cần cung cấp một hệ thống orchestrate task giữa các team, và hỗ trợ hệ metadata và cataloging theo dõi lịch sử và lineage của dữ liệu. Việc xác lập các vùng trách nhiệm này và cấu trúc báo cáo liên quan là một quyết định tổ chức then chốt.
- **Feature store** là công cụ mới phát triển gần đây, kết hợp data engineering và ML engineering. Feature store được thiết kế để giảm gánh nặng vận hành cho ML engineer bằng cách duy trì lịch sử và version của feature, hỗ trợ chia sẻ feature giữa các team, và cung cấp năng lực vận hành và orchestration cơ bản như backfilling. Trên thực tế, data engineer là một phần của team hỗ trợ lõi cho feature store để hỗ trợ ML engineering.
- Data engineer có nên quen với ML không? Chắc chắn là có ích. Bất kể ranh giới vận hành giữa data engineering, ML engineering, business analytics, v.v. ra sao, data engineer nên duy trì hiểu biết vận hành về các team của mình. Một data engineer giỏi nắm được các kỹ thuật ML cơ bản và yêu cầu xử lý dữ liệu liên quan, các use case của model trong công ty, và trách nhiệm của các team analytics khác nhau trong tổ chức. Điều này giúp giữ giao tiếp hiệu quả và thúc đẩy cộng tác. Lý tưởng nhất, data engineer sẽ cùng các team khác xây những công cụ mà không team nào có thể tự làm một mình.
- Sách không thể bàn ML chuyên sâu; có một hệ sinh thái sách, video, bài viết và cộng đồng ngày càng lớn cho ai muốn học thêm, và sách đưa vài gợi ý ở mục "Additional Resources" (trang 69).
- Những cân nhắc riêng cho phase serving data dành cho ML:
  - Dữ liệu có đủ chất lượng để làm feature engineering tin cậy không? Yêu cầu và đánh giá chất lượng được xây dựng trong cộng tác chặt chẽ với các team tiêu thụ dữ liệu.
  - Dữ liệu có discoverable không? Data scientist và ML engineer có dễ dàng tìm thấy dữ liệu có giá trị không?
  - Ranh giới kỹ thuật và tổ chức giữa data engineering và ML engineering nằm ở đâu? Câu hỏi tổ chức này có hệ quả kiến trúc đáng kể.
  - Dataset có đại diện đúng cho ground truth không? Nó có bị thiên lệch (bias) không công bằng không?
- Dù ML hấp dẫn, kinh nghiệm của tác giả là các công ty thường **lao vào ML quá sớm**. Trước khi đầu tư nhiều nguồn lực vào ML, hãy dành thời gian xây nền tảng dữ liệu vững chắc — nghĩa là dựng những hệ thống và kiến trúc tốt nhất xuyên suốt data engineering lifecycle và ML lifecycle. Nói chung tốt nhất là phát triển năng lực analytics trước khi chuyển sang ML. Nhiều công ty đã đổ vỡ giấc mơ ML vì triển khai các sáng kiến mà không có nền tảng phù hợp.

## Reverse ETL   ^[fundamentals-of-data-engineering#s82]

- Reverse ETL từ lâu đã là một thực tế trong làm việc với dữ liệu, nhưng bị coi là antipattern mà người ta không thích nói tới hay không muốn "tôn vinh" bằng một cái tên. **Reverse ETL** lấy dữ liệu đã xử lý từ phía output của data engineering lifecycle và đưa ngược vào source system, như trong Figure 2-6 ("Reverse ETL"). Thực tế, luồng này có ích và thường cần thiết: reverse ETL cho phép lấy kết quả analytics, model đã chấm điểm (scored models), v.v. và đưa ngược vào hệ production hoặc nền tảng SaaS.
- Ví dụ: marketing analyst có thể tính giá bid trong Microsoft Excel bằng dữ liệu trong data warehouse của họ, rồi upload các bid này lên Google Ads. Quy trình này thường hoàn toàn thủ công và thô sơ.
- Trong lúc sách được viết, một số vendor đã đón nhận khái niệm reverse ETL và xây sản phẩm quanh nó, như Hightouch và Census. Reverse ETL vẫn còn non trẻ như một thực hành, nhưng tác giả cho rằng nó sẽ ở lại lâu dài.
- Reverse ETL trở nên đặc biệt quan trọng khi doanh nghiệp ngày càng dựa vào SaaS và các nền tảng bên ngoài. Ví dụ, công ty có thể muốn đẩy các metric cụ thể từ data warehouse sang customer data platform hoặc hệ CRM. Nền tảng quảng cáo là một use case thường ngày khác, như ví dụ Google Ads. Có thể kỳ vọng thấy nhiều hoạt động hơn trong reverse ETL, chồng lấn cả data engineering lẫn ML engineering.
- Chưa ngã ngũ liệu thuật ngữ *reverse ETL* có tồn tại lâu không, và thực hành này có thể tiến hóa. Một số kỹ sư cho rằng có thể loại bỏ reverse ETL bằng cách xử lý data transformation trong một event stream và gửi các event đó ngược về source system khi cần — nhưng để pattern này được áp dụng rộng rãi trong doanh nghiệp lại là chuyện khác. Cốt lõi: dữ liệu đã transform sẽ cần được trả về source system theo cách nào đó, lý tưởng là với lineage đúng và quy trình nghiệp vụ gắn với source system.

## Liên kết
- [[#Vòng đời data engineering là gì]] **CONTRASTS_WITH** → [[#Data lifecycle và data engineering lifecycle]] — vòng đời DE chỉ là tập con của data lifecycle
- [[#Đánh giá source system]] **DETAILS** → [[#Generation: source systems]] — bộ câu hỏi và vấn đề schema của source
- [[#Đánh giá storage system]] **DETAILS** → [[#Storage]] — câu hỏi khi chọn storage
- [[#Nhiệt độ dữ liệu]] **PREREQUISITE_OF** → [[#Chọn storage system]] — tần suất truy cập là yếu tố khi chọn storage
- [[#Câu hỏi cho ingestion]] **DETAILS** → [[#Ingestion]] — câu hỏi thiết kế ingestion
- [[#Cân nhắc batch hay stream]] **DETAILS** → [[#Batch và streaming]] — tiêu chí chọn streaming hay batch
- [[#Push và pull]] **DETAILS** → [[#Ingestion]] — khái niệm ingestion lớn thứ hai
- [[#Cân nhắc cho transformation]] **DETAILS** → [[#Transformation]] — ROI, business logic, featurization
- [[#Cân nhắc cho transformation]] **USES** → [[#Batch và streaming]] — transform theo batch hoặc in-flight, mọi dữ liệu vốn là stream
- [[#Analytics]] **CONSUMES** → [[#Transformation]] — BI cần business logic áp ở transformation hoặc logic-on-read
- [[#Multitenancy]] **DETAILS** → [[#Analytics]] — cách cô lập dữ liệu khách hàng cho embedded analytics
- [[#Machine learning]] **CONSUMES** → [[#Cân nhắc cho transformation]] — featurization được tự động hóa cho ML
- [[#Reverse ETL]] **CONTRASTS_WITH** → [[#Generation: source systems]] — đưa dữ liệu đã xử lý ngược về source

## Key Takeaways
- Năm stage: generation → storage → ingestion → transformation → serving; storage là nền chạy suốt, các stage giữa có thể chồng lấn.
- Source systems và ingestion là bottleneck lớn nhất vì nằm ngoài tầm kiểm soát; phải hỏi kỹ về schema, CDC vs snapshot, dữ liệu muộn, duplicate.
- Dữ liệu vốn là stream; batch là "one-way door" về latency. Chỉ chọn real-time khi có use case nghiệp vụ biện minh.
- Push vs pull: ETL và timestamp CDC là pull; CDC qua message/binary log và streaming ingestion là push.
- Transformation là nơi tạo giá trị; chuẩn hóa cách cài business logic.
- Serving: analytics (BI, operational, embedded + multitenancy), ML (feature store, nền analytics trước), reverse ETL (Hightouch, Census). Tránh data vanity project.

## Liên quan
- [[de-lifecycle-undercurrents]] — các undercurrents nằm dưới năm stage này (cùng chương 2)
- [[source-systems-main-ideas]] — chương 5 đi sâu vào source systems
- [[storage-raw-ingredients-and-systems]] — chương 6: storage best practices, schema
- [[ingestion-considerations]] — chương 7: ingestion best practices, batch vs stream, push vs pull
- [[queries]] — chương 8: queries (nơi chương 2 trỏ tới cho transformation)
- [[data-modeling]] — chương 8: data modeling, schema nguồn được biến đổi
- [[transformations]] — chương 8: các thực hành transformation

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 2
