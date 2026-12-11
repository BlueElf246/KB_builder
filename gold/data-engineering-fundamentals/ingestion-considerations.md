---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s431-s468]
updated: 2026-12-02
---

# Ingestion: khái niệm và các cân nhắc kỹ thuật

Chương 7 bàn về giai đoạn ingestion trong data engineering lifecycle: định nghĩa ingestion và data pipeline, các yếu tố kỹ thuật phải cân nhắc khi thiết kế hệ thống ingestion, rồi các vấn đề riêng của batch ingestion và message/stream ingestion. Bài này gom phần khái niệm và cân nhắc; các cách ingest cụ thể, stakeholder và undercurrents nằm ở bài [[ways-to-ingest-data]].

## Data ingestion là gì   ^[fundamentals-of-data-engineering#s431-s432]

Sau khi đã tìm hiểu các source system mà data engineer có thể gặp và các cách lưu trữ dữ liệu, Chương 7 chuyển sang các pattern và lựa chọn áp dụng khi ingest dữ liệu từ nhiều loại source system khác nhau. Chương đi qua lần lượt: data ingestion là gì (Figure 7-1: muốn bắt đầu xử lý dữ liệu thì trước hết phải ingest nó), các cân nhắc kỹ thuật chính của giai đoạn ingestion, các pattern lớn cho batch ingestion và streaming ingestion, các công nghệ người đọc sẽ gặp, những người data engineer làm việc cùng khi xây pipeline ingestion, và cách các undercurrents thể hiện trong giai đoạn ingestion.

**Định nghĩa.** *Data ingestion* là quá trình di chuyển dữ liệu từ nơi này sang nơi khác. Trong data engineering lifecycle, ingestion ngụ ý việc di chuyển dữ liệu từ source system vào storage, với ingestion là một bước trung gian (Figure 7-2: dữ liệu từ hệ thống 1 được ingest vào hệ thống 2).

**Ingestion khác data integration.** Nên đặt nhanh hai khái niệm cạnh nhau: *data ingestion* là di chuyển dữ liệu từ điểm A tới điểm B, còn *data integration* là kết hợp dữ liệu từ nhiều nguồn khác nhau thành một dataset mới. Ví dụ của sách: dùng data integration để kết hợp dữ liệu từ hệ thống CRM, dữ liệu advertising analytics và web analytics để tạo một user profile, lưu vào data warehouse. Hơn nữa, bằng **reverse ETL**, có thể gửi user profile vừa tạo này *ngược lại* CRM để nhân viên sales dùng dữ liệu đó ưu tiên các lead. Data integration được mô tả đầy đủ hơn ở Chương 8 (chương về data transformation); reverse ETL được bàn ở Chương 9.

**Ingestion khác internal ingestion.** Sách cũng lưu ý data ingestion khác với *internal ingestion* bên trong một hệ thống: dữ liệu lưu trong một database được copy từ bảng này sang bảng khác, hoặc dữ liệu trong một stream được cache tạm thời. Sách coi loại này là một phần khác của quá trình data transformation nói chung, được bàn ở Chương 8.

## Data pipeline   ^[fundamentals-of-data-engineering#s433]

Data pipeline bắt đầu ở source system, nhưng ingestion là stage mà data engineer bắt đầu chủ động thiết kế các hoạt động của data pipeline. Trong lĩnh vực data engineering có khá nhiều "nghi thức" xoay quanh việc di chuyển và xử lý dữ liệu: có những pattern đã thành nếp như ETL, những pattern mới hơn như ELT, và những cái tên mới cho các thực hành đã có từ lâu (reverse ETL) cùng data sharing.

Tất cả các khái niệm này đều nằm trong ý niệm *data pipeline*. Điều cốt yếu là phải hiểu chi tiết các pattern này và biết rằng một data pipeline hiện đại bao gồm tất cả chúng. Khi thế giới rời bỏ cách tiếp cận monolithic truyền thống với các ràng buộc cứng nhắc về việc di chuyển dữ liệu, để chuyển sang một hệ sinh thái mở các cloud service được lắp ghép như những viên gạch LEGO để làm ra sản phẩm, data engineer ưu tiên dùng đúng công cụ để đạt kết quả mong muốn hơn là bám theo một triết lý hẹp về di chuyển dữ liệu.

Định nghĩa data pipeline của sách:

> A data pipeline is the combination of architecture, systems, and processes that move data through the stages of the data engineering lifecycle.

Tức là data pipeline là sự kết hợp của **kiến trúc, hệ thống và quy trình** đưa dữ liệu đi qua các stage của data engineering lifecycle. Định nghĩa này cố ý linh hoạt — và cố ý mơ hồ — để data engineer có thể cắm vào bất cứ thứ gì họ cần cho việc đang làm. Hai ví dụ ở hai đầu:

1. Một data pipeline có thể là hệ thống ETL truyền thống: dữ liệu được ingest từ một hệ thống giao dịch on-premises, đi qua một processor monolithic, rồi được ghi vào data warehouse.
2. Hoặc là một data pipeline trên cloud kéo dữ liệu từ 100 nguồn, gộp thành 20 wide table, train năm ML model khác, deploy chúng lên production và giám sát hiệu năng liên tục.

Một data pipeline cần đủ linh hoạt để đáp ứng mọi nhu cầu dọc theo data engineering lifecycle. Sách đề nghị giữ ý niệm data pipeline này trong đầu khi đi tiếp chương.

## Câu hỏi khi thiết kế ingestion   ^[fundamentals-of-data-engineering#s434]

Khi chuẩn bị thiết kế kiến trúc hoặc xây một hệ thống ingestion, đây là các cân nhắc và câu hỏi chính cần tự đặt ra:

- Use case của dữ liệu tôi đang ingest là gì?
- Tôi có thể tái sử dụng dữ liệu này và tránh ingest nhiều phiên bản của cùng một dataset không?
- Dữ liệu đi đâu? Destination là gì?
- Dữ liệu cần được cập nhật từ nguồn bao lâu một lần?
- Volume dữ liệu dự kiến là bao nhiêu?
- Dữ liệu ở format nào? Storage và transformation phía sau có nhận được format này không?
- Dữ liệu nguồn có ở trạng thái tốt để dùng ngay phía sau không? Tức là dữ liệu có chất lượng tốt không? Cần post-processing gì để serve nó? Rủi ro data quality là gì (ví dụ: bot traffic vào một website có thể làm bẩn dữ liệu không)?
- Nếu dữ liệu đến từ một nguồn streaming, nó có cần xử lý in-flight cho việc ingest phía sau không?

Các câu hỏi này xuyên suốt cả batch lẫn streaming ingestion và áp dụng cho kiến trúc nền tảng mà bạn sẽ tạo, xây và bảo trì. Bất kể dữ liệu được ingest với tần suất nào, cần cân nhắc các yếu tố sau khi thiết kế kiến trúc ingestion:

- Bounded versus unbounded
- Frequency
- Synchronous versus asynchronous
- Serialization and deserialization
- Throughput and scalability
- Reliability and durability
- Payload
- Push versus pull versus poll patterns

Các mục dưới đây xét lần lượt từng yếu tố.

## Bounded và unbounded data   ^[fundamentals-of-data-engineering#s435]

Như đã nói ở Chương 3, dữ liệu có hai dạng: bounded và unbounded (Figure 7-3). **Unbounded data** là dữ liệu như nó tồn tại trong thực tế, khi các sự kiện xảy ra — rải rác hoặc liên tục, không ngừng và cứ thế chảy. **Bounded data** là một cách tiện lợi để gom dữ liệu vào từng "thùng" theo một kiểu ranh giới nào đó, chẳng hạn thời gian.

Sách đề nghị dùng câu thần chú: *All data is unbounded until it's bounded* — mọi dữ liệu đều unbounded cho đến khi bị bound. Như nhiều câu thần chú khác, câu này không chính xác 100% mọi lúc. Danh sách đi chợ tác giả viết vội chiều nay là bounded data: tác giả viết nó ra như một dòng suy nghĩ (unbounded data) lên một mẩu giấy nháp, và giờ các ý nghĩ đó tồn tại dưới dạng một danh sách các thứ (bounded data) cần mua ở cửa hàng. Tuy nhiên, về mặt thực tế, ý tưởng này đúng với phần lớn dữ liệu người đọc sẽ xử lý trong bối cảnh kinh doanh. Ví dụ, một nhà bán lẻ online sẽ xử lý giao dịch của khách hàng 24 giờ mỗi ngày cho tới khi doanh nghiệp phá sản, nền kinh tế ngừng lại, hoặc mặt trời nổ tung.

Các quy trình kinh doanh từ lâu đã áp những ranh giới nhân tạo lên dữ liệu bằng cách cắt ra từng batch rời rạc. Hãy nhớ tính unbounded thật sự của dữ liệu; các hệ thống streaming ingestion đơn giản chỉ là công cụ để giữ nguyên tính unbounded của dữ liệu, để các bước sau trong lifecycle cũng có thể xử lý nó một cách liên tục.

## Tần suất ingestion (Frequency)   ^[fundamentals-of-data-engineering#s436]

Một trong những quyết định then chốt mà data engineer phải đưa ra khi thiết kế quy trình ingestion là **tần suất ingest dữ liệu**. Quy trình ingestion có thể là batch, micro-batch hoặc real-time.

Tần suất ingestion trải từ rất chậm đến rất nhanh (Figure 7-4: phổ tần suất ingestion từ batch tới real-time). Ở đầu chậm, một doanh nghiệp có thể gửi dữ liệu thuế cho công ty kế toán mỗi năm một lần. Ở phía nhanh hơn, một hệ thống CDC có thể lấy các cập nhật log mới từ database nguồn mỗi phút một lần. Nhanh hơn nữa, một hệ thống có thể ingest liên tục event từ các sensor IoT và xử lý chúng trong vài giây. Trong một công ty, các tần suất ingestion thường được trộn lẫn, tùy use case và công nghệ.

Sách ghi nhận các pattern ingestion "real-time" ngày càng phổ biến. Chữ "real-time" được đặt trong ngoặc kép vì **không hệ thống ingestion nào thực sự real-time**: database, queue hay pipeline nào cũng có độ trễ cố hữu khi chuyển dữ liệu tới hệ thống đích. Nói chính xác hơn là *near real-time*, nhưng sách thường dùng *real-time* cho gọn. Pattern near real-time thường bỏ đi tần suất cập nhật tường minh; event được xử lý trong pipeline hoặc từng cái một khi chúng đến, hoặc theo micro-batch (tức batch trên những khoảng thời gian rất ngắn). Trong sách, *real-time* và *streaming* được dùng thay thế cho nhau.

Ngay cả với quy trình streaming ingestion, xử lý batch ở phía sau vẫn khá chuẩn mực. Tại thời điểm viết sách, ML model thường được train theo batch, dù online training liên tục đang ngày càng phổ biến. Hiếm khi data engineer có điều kiện xây một pipeline thuần near real-time không có thành phần batch nào. Thay vào đó, họ chọn **chỗ đặt ranh giới batch** — tức là chỗ trong data engineering lifecycle mà dữ liệu sẽ được cắt thành batch. Một khi dữ liệu đi tới một batch process, tần suất của batch đó trở thành nút thắt cổ chai cho mọi xử lý phía sau.

Ngoài ra, hệ thống streaming là lựa chọn phù hợp nhất cho nhiều loại nguồn dữ liệu. Trong ứng dụng IoT, pattern điển hình là mỗi sensor ghi event hoặc số đo vào hệ thống streaming ngay khi chúng xảy ra. Tuy dữ liệu này có thể được ghi thẳng vào database, một nền tảng streaming ingestion như Amazon Kinesis hay Apache Kafka phù hợp hơn với ứng dụng. Các ứng dụng phần mềm cũng có thể áp dụng pattern tương tự: ghi event vào message queue ngay khi chúng xảy ra, thay vì chờ một quy trình extract kéo event và thông tin trạng thái từ database backend. Pattern này đặc biệt hiệu quả với các event-driven architecture vốn đã trao đổi message qua queue. Và một lần nữa, kiến trúc streaming nhìn chung cùng tồn tại với xử lý batch.

## Synchronous và asynchronous ingestion   ^[fundamentals-of-data-engineering#s437]

| | Synchronous | Asynchronous |
| --- | --- | --- |
| Phụ thuộc | Source, ingestion, destination gắn chặt; A fail thì B, C không chạy | Phụ thuộc ở mức từng event, giống backend microservices |
| Khi lỗi | Phải chạy lại toàn bộ | Event sẵn sàng trong storage ngay khi được ingest |
| Hay gặp ở | ETL đời cũ: extract → transform xong mới load vào DW | Pipeline streaming trên cloud |

**Synchronous ingestion.** Với *synchronous ingestion*, source, ingestion và destination có các phụ thuộc phức tạp và gắn chặt với nhau. Như Figure 7-5 cho thấy (một quy trình synchronous ingestion chạy thành các bước batch rời rạc), mỗi stage của data engineering lifecycle có các process A, B và C phụ thuộc trực tiếp vào nhau: nếu process A fail thì B và C không thể bắt đầu; nếu B fail thì C không bắt đầu. Kiểu workflow synchronous này phổ biến ở các hệ thống ETL đời cũ, nơi dữ liệu extract từ source system phải được transform xong rồi mới load vào data warehouse. Các process phía sau ingestion không thể bắt đầu cho tới khi toàn bộ dữ liệu trong batch đã được ingest. Nếu quy trình ingestion hoặc transformation fail, cả quy trình phải chạy lại.

**Case study "đừng thiết kế pipeline như thế này".** Ở một công ty, chính quy trình transformation là một chuỗi gồm hàng chục workflow synchronous gắn chặt, cả quy trình mất hơn 24 giờ mới xong. Nếu bất kỳ bước nào của pipeline transformation đó fail, toàn bộ quy trình transformation phải khởi động lại từ đầu! Trong trường hợp này, tác giả chứng kiến hết process này đến process khác fail, và vì thông báo lỗi hoặc không tồn tại hoặc khó hiểu, việc sửa pipeline thành trò "đập chuột" (whack-a-mole) mất hơn một tuần để chẩn đoán và chữa xong. Trong khoảng thời gian đó, business không có báo cáo cập nhật. Mọi người không vui.

**Asynchronous ingestion.** Với *asynchronous ingestion*, phụ thuộc giờ có thể vận hành ở mức từng event riêng lẻ, giống như trong một software backend xây từ microservices (Figure 7-6: xử lý asynchronous một event stream trên AWS). Từng event trở nên sẵn sàng trong storage ngay khi được ingest riêng lẻ. Ví dụ: một web application trên AWS phát event vào Amazon Kinesis Data Streams (ở đây đóng vai buffer). Stream này được Apache Beam đọc; Beam parse và enrich event rồi chuyển tiếp chúng sang một Kinesis stream thứ hai; Kinesis Data Firehose gom (roll up) các event và ghi object vào Amazon S3.

Ý tưởng lớn là: thay vì kiểu xử lý mà ở đó một batch process chạy cho mỗi stage khi batch đầu vào đóng lại và một số điều kiện thời gian được thỏa — mỗi stage của pipeline asynchronous có thể xử lý từng item dữ liệu ngay khi nó sẵn sàng, song song trên cluster Beam. Tốc độ xử lý phụ thuộc vào tài nguyên sẵn có. Kinesis Data Stream đóng vai "bộ giảm xóc", điều hòa tải để các đợt tăng đột biến của event rate không làm quá tải xử lý phía sau. Khi event rate thấp và mọi backlog đã được giải quyết, event sẽ đi qua pipeline nhanh chóng. Cũng có thể sửa kịch bản này: dùng một Kinesis Data Stream làm storage, rồi cuối cùng extract event ra S3 trước khi chúng hết hạn khỏi stream.

## Serialization và deserialization   ^[fundamentals-of-data-engineering#s438]

Di chuyển dữ liệu từ nguồn tới đích bao gồm serialization và deserialization. Nhắc lại: *serialization* nghĩa là mã hóa dữ liệu từ nguồn và chuẩn bị các cấu trúc dữ liệu cho việc truyền đi và cho các stage lưu trữ trung gian.

Khi ingest dữ liệu, phải đảm bảo destination **deserialize được** dữ liệu nó nhận. Tác giả đã thấy những trường hợp dữ liệu được ingest từ nguồn nhưng sau đó nằm "chết", không dùng được ở destination vì không thể deserialize đúng cách. Thảo luận đầy đủ hơn về serialization nằm ở Appendix A.

## Throughput và scalability   ^[fundamentals-of-data-engineering#s439]

Về lý thuyết, ingestion không bao giờ được là nút thắt cổ chai. Trong thực tế, nút thắt ở ingestion lại khá phổ biến. Throughput dữ liệu và khả năng scale của hệ thống trở nên then chốt khi volume dữ liệu tăng và yêu cầu thay đổi. Hãy thiết kế hệ thống để có thể scale lên và thu nhỏ lại, khớp linh hoạt với throughput dữ liệu mong muốn.

Ingest dữ liệu từ đâu là điều rất quan trọng. Nếu nhận dữ liệu ngay khi nó được sinh ra, liệu hệ thống upstream có vấn đề gì có thể ảnh hưởng tới pipeline ingestion phía sau không? Ví dụ, giả sử một database nguồn bị sập. Khi nó online trở lại và cố backfill các đợt nạp dữ liệu bị lỡ, liệu ingestion có theo kịp dòng dữ liệu tồn đọng ập đến đột ngột đó không?

Một điều khác cần cân nhắc là khả năng xử lý **bursty data ingestion**. Việc sinh dữ liệu hiếm khi diễn ra với tốc độ không đổi, mà thường lúc lên lúc xuống. Cần có **buffering** tích hợp sẵn để gom event trong các đợt tăng đột biến, tránh mất dữ liệu. Buffering bắc cầu qua khoảng thời gian hệ thống đang scale, và cho phép các hệ thống storage chịu được các đợt dồn dữ liệu, kể cả trong một hệ thống scale động.

Bất cứ khi nào có thể, hãy dùng managed service tự lo việc scale throughput. Dù có thể tự làm thủ công bằng cách thêm server, shard hoặc worker, việc này thường không tạo thêm giá trị, và rất dễ bỏ sót điều gì đó. Phần lớn công việc nặng nhọc này giờ đã được tự động hóa. Đừng "phát minh lại bánh xe" ingestion nếu không bắt buộc.

## Reliability và durability   ^[fundamentals-of-data-engineering#s440]

Reliability và durability là sống còn ở các stage ingestion của data pipeline. **Reliability** đòi hỏi uptime cao và cơ chế failover đúng cho hệ thống ingestion. **Durability** đòi hỏi đảm bảo dữ liệu không bị mất hoặc hỏng.

Một số nguồn dữ liệu (ví dụ thiết bị IoT và cache) có thể không giữ lại dữ liệu nếu nó không được ingest đúng. Một khi đã mất, nó mất hẳn. Theo nghĩa này, *reliability* của hệ thống ingestion dẫn trực tiếp tới *durability* của dữ liệu được sinh ra. Nếu dữ liệu đã được ingest, về lý thuyết các process phía sau có thể chạy trễ khi chúng hỏng tạm thời.

Lời khuyên của sách: đánh giá rủi ro và xây một mức redundancy và self-healing phù hợp, dựa trên tác động và chi phí của việc mất dữ liệu. Reliability và durability có cả chi phí trực tiếp lẫn gián tiếp. Ví dụ: quy trình ingestion còn tiếp tục chạy không nếu một AWS zone bị sập? Cả một region thì sao? Lưới điện hay internet thì sao? Dĩ nhiên chẳng có gì miễn phí. Nó sẽ tốn bao nhiêu? Bạn có thể xây một hệ thống redundancy rất cao và có một team trực 24 giờ mỗi ngày để xử lý sự cố. Điều đó cũng có nghĩa là chi phí cloud và nhân công trở nên quá đắt (chi phí trực tiếp), và công việc liên tục này gây tổn hao đáng kể cho team (chi phí gián tiếp). Không có một câu trả lời đúng duy nhất; phải đánh giá chi phí và lợi ích của các quyết định về reliability và durability.

Đừng cho rằng có thể xây một hệ thống ingest dữ liệu tin cậy và bền vững trong mọi kịch bản có thể. Ngay cả ngân sách gần như vô hạn của chính phủ liên bang Mỹ cũng không đảm bảo được điều này. Trong nhiều kịch bản cực đoan, việc ingest dữ liệu thực ra chẳng còn quan trọng: nếu internet sập thì sẽ có rất ít thứ để ingest, kể cả khi bạn xây nhiều data center airgapped trong các boongke dưới lòng đất với nguồn điện độc lập. Hãy liên tục đánh giá trade-off và chi phí của reliability và durability.

## Payload: kind, shape, size   ^[fundamentals-of-data-engineering#s441-s449]

**Payload** là dataset đang được ingest, có các đặc tính như kind, shape, size, schema và data types, và metadata. Các mục dưới đây xem một số đặc tính đó để hiểu vì sao chúng quan trọng.

**Kind.** *Kind* của dữ liệu ảnh hưởng trực tiếp tới cách nó được xử lý ở phía sau trong data engineering lifecycle. Kind gồm **type** và **format**. Dữ liệu có type — tabular, image, video, text, v.v. Type ảnh hưởng trực tiếp tới format của dữ liệu, tức cách nó được biểu diễn bằng byte, tên và đuôi file. Ví dụ, dữ liệu kind tabular có thể ở các format như CSV hoặc Parquet, mỗi format có byte pattern khác nhau cho serialization và deserialization. Một kind dữ liệu khác là image, có format JPG hoặc PNG và bản chất là unstructured.

**Shape.** Mọi payload đều có *shape* mô tả các chiều (dimension) của nó. Shape dữ liệu quan trọng xuyên suốt data engineering lifecycle. Chẳng hạn, các chiều pixel và red, green, blue (RGB) của một ảnh là cần thiết để train deep learning model. Một ví dụ khác: nếu đang import một file CSV vào một bảng database, và CSV có nhiều cột hơn bảng database, nhiều khả năng sẽ gặp lỗi trong quá trình import. Một số ví dụ về shape của các kind dữ liệu khác nhau:

| Loại | Shape |
| --- | --- |
| Tabular | M hàng × N cột |
| Semistructured JSON | Các cặp key-value và độ sâu lồng nhau |
| Unstructured text | Số từ, ký tự hoặc byte |
| Images | Rộng, cao, độ sâu màu RGB (vd. 8 bit/pixel) |
| Uncompressed audio | Số kênh (2 = stereo), sample depth (16 bit), sample rate (48 kHz), độ dài (vd. 10.003 giây) |

Diễn giải từng dòng bảng theo sách:

- *Tabular*: số hàng và số cột của dataset, thường được biểu diễn là *M* hàng và *N* cột.
- *Semistructured JSON*: các cặp key-value và độ sâu lồng nhau xuất hiện cùng các phần tử con.
- *Unstructured text*: số từ, số ký tự hoặc số byte trong phần thân văn bản.
- *Images*: chiều rộng, chiều cao và độ sâu màu RGB (ví dụ 8 bit mỗi pixel).
- *Uncompressed audio*: số kênh (ví dụ hai kênh cho stereo), sample depth (ví dụ 16 bit mỗi sample), sample rate (ví dụ 48 kHz) và độ dài (ví dụ 10.003 giây).

**Size.** *Size* của dữ liệu mô tả số byte của một payload. Một payload có thể có kích thước từ vài byte tới terabyte và lớn hơn. Để giảm size của payload, có thể nén nó thành nhiều format như ZIP và TAR (xem phần compression ở Appendix A).

Một payload khổng lồ cũng có thể được **chia thành chunk**, thực chất là giảm size của payload thành các phần nhỏ hơn. Khi nạp một file rất lớn vào cloud object storage hoặc data warehouse, đây là thực hành phổ biến, vì các file nhỏ riêng lẻ dễ truyền qua mạng hơn (đặc biệt khi chúng đã được nén). Các file chunk nhỏ hơn được gửi tới đích rồi được ghép lại sau khi toàn bộ dữ liệu đã tới.

## Schema, data types và metadata   ^[fundamentals-of-data-engineering#s450-s451]

**Schema và data types.** Nhiều payload dữ liệu có schema, chẳng hạn dữ liệu tabular và semistructured. Như đã nói ở phần trước của sách, schema mô tả các field và kiểu dữ liệu trong các field đó. Dữ liệu khác, như unstructured text, ảnh và audio, sẽ không có schema hay data type tường minh. Tuy nhiên, chúng có thể đi kèm mô tả kỹ thuật của file về shape, format dữ liệu và file, encoding, size, v.v.

Dù có thể kết nối tới database bằng nhiều cách (như file export, CDC, JDBC/ODBC), việc kết nối là dễ. Thách thức kỹ thuật lớn là **hiểu schema bên dưới**. Các ứng dụng tổ chức dữ liệu theo nhiều cách khác nhau, và kỹ sư cần nắm rất kỹ cách dữ liệu được tổ chức cũng như các pattern cập nhật liên quan để hiểu được nó. Vấn đề còn bị làm trầm trọng thêm bởi sự phổ biến của object-relational mapping (ORM), thứ tự động sinh schema dựa trên cấu trúc object trong các ngôn ngữ như Java hay Python. Những cấu trúc tự nhiên trong một ngôn ngữ hướng đối tượng thường ánh xạ thành thứ gì đó lộn xộn trong database vận hành. Data engineer có thể phải làm quen với class structure của code ứng dụng.

Schema không chỉ dành cho database. Như đã bàn, API cũng có những phức tạp riêng về schema. Nhiều API của vendor có các phương thức báo cáo thân thiện, chuẩn bị sẵn dữ liệu cho analytics. Trong những trường hợp khác, kỹ sư không may mắn như vậy: API chỉ là một lớp vỏ mỏng bọc quanh các hệ thống bên dưới, đòi hỏi kỹ sư phải hiểu nội bộ ứng dụng mới dùng được dữ liệu.

Phần lớn công việc gắn với việc ingest từ schema nguồn diễn ra ở stage transformation của data engineering lifecycle, được bàn ở Chương 8. Sách đặt phần thảo luận này ở đây vì data engineer cần bắt đầu nghiên cứu schema nguồn ngay khi lên kế hoạch ingest dữ liệu từ một nguồn mới.

Giao tiếp là then chốt để hiểu dữ liệu nguồn, và kỹ sư cũng có cơ hội đảo chiều dòng giao tiếp, giúp software engineer cải thiện dữ liệu ngay tại nơi nó được sinh ra. Sách quay lại chủ đề này trong mục "Whom You'll Work With" (trang 262) — xem [[ways-to-ingest-data]].

**Phát hiện và xử lý schema change ở upstream và downstream.** Thay đổi schema thường xuyên xảy ra ở source system và thường nằm ngoài tầm kiểm soát của data engineer. Ví dụ về schema change:

- Thêm một cột mới
- Đổi kiểu của một cột
- Tạo một bảng mới
- Đổi tên một cột

Ngày càng phổ biến việc công cụ ingestion tự động phát hiện schema change và thậm chí tự cập nhật bảng đích. Rốt cuộc, đây là một thứ "phúc họa lẫn lộn": schema change vẫn có thể làm gãy pipeline nằm phía sau staging và ingestion.

Kỹ sư vẫn phải triển khai chiến lược để tự động phản ứng với thay đổi và cảnh báo về những thay đổi không thể tự động xử lý. Tự động hóa là tuyệt vời, nhưng các analyst và data scientist dựa vào dữ liệu này cần được thông báo về những schema change vi phạm các giả định hiện có. Ngay cả khi tự động hóa xử lý được một thay đổi, schema mới vẫn có thể ảnh hưởng xấu tới hiệu năng của report và model. Giao tiếp giữa những người thực hiện schema change và những người bị ảnh hưởng bởi thay đổi đó quan trọng ngang với tự động hóa tin cậy kiểm tra schema change.

**Schema registry.** Trong dữ liệu streaming, mỗi message đều có schema, và các schema này có thể tiến hóa giữa producer và consumer. *Schema registry* là một kho metadata dùng để giữ toàn vẹn schema và data type trước các schema thay đổi liên tục. Schema registry cũng có thể theo dõi version và lịch sử của schema. Nó mô tả data model của message, cho phép serialize và deserialize nhất quán giữa producer và consumer. Schema registry được dùng trong hầu hết các công cụ dữ liệu và cloud lớn.

**Metadata.** Ngoài các đặc tính hiển nhiên vừa nói, payload thường chứa metadata (đã giới thiệu lần đầu ở Chương 2). Metadata là dữ liệu về dữ liệu, và có thể quan trọng ngang chính dữ liệu. Một trong những hạn chế lớn của cách tiếp cận data lake thời đầu — hay "data swamp", thứ có thể trở thành một "data superfund site" (bãi ô nhiễm dữ liệu) — là hoàn toàn không chú ý tới metadata. Không có mô tả chi tiết về dữ liệu thì dữ liệu có thể chẳng mấy giá trị. Sách đã bàn một số loại metadata (ví dụ schema) và sẽ còn đề cập nhiều lần trong chương.

## Push, pull và poll   ^[fundamentals-of-data-engineering#s452]

Push và pull đã được nhắc khi giới thiệu data engineering lifecycle ở Chương 2. Chiến lược **push** (Figure 7-7: đẩy dữ liệu từ nguồn tới đích) là source system gửi dữ liệu tới target, còn chiến lược **pull** (Figure 7-8: đích kéo dữ liệu từ nguồn) là target đọc dữ liệu trực tiếp từ nguồn. Như đã nói trong phần thảo luận đó, ranh giới giữa hai chiến lược này khá mờ.

Một pattern khác liên quan tới pull là **polling** dữ liệu (Figure 7-9: polling để tìm thay đổi trong một source system). Polling là định kỳ kiểm tra một nguồn dữ liệu xem có thay đổi nào không. Khi phát hiện thay đổi, destination pull dữ liệu như trong một tình huống pull thông thường.

## Batch ingestion: theo thời gian và theo kích thước   ^[fundamentals-of-data-engineering#s453]

Batch ingestion — xử lý dữ liệu theo khối lớn — thường là một cách tiện để ingest dữ liệu. Nghĩa là dữ liệu được ingest bằng cách lấy một tập con dữ liệu từ source system, dựa trên **khoảng thời gian** hoặc **kích thước dữ liệu tích lũy** (Figure 7-10: time-interval batch ingestion).

- **Time-interval batch ingestion** rất phổ biến trong ETL kinh doanh truyền thống cho data warehousing. Pattern này thường dùng để xử lý dữ liệu mỗi ngày một lần, qua đêm trong giờ thấp điểm, để cung cấp báo cáo hằng ngày, nhưng cũng có thể dùng các tần suất khác.
- **Size-based batch ingestion** (Figure 7-11) khá phổ biến khi dữ liệu được chuyển từ một hệ thống dựa trên streaming vào object storage; rốt cuộc phải cắt dữ liệu thành các khối rời rạc để xử lý về sau trong data lake. Một số hệ thống size-based ingestion có thể chia dữ liệu thành object dựa trên nhiều tiêu chí, như kích thước tính bằng byte của tổng số event.

Một số pattern batch ingestion thường dùng, được bàn trong phần này:

- Snapshot or differential extraction
- File-based export and ingestion
- ETL versus ELT
- Inserts, updates, and batch size
- Data migration

## Snapshot/differential và file-based export   ^[fundamentals-of-data-engineering#s454-s455]

**Snapshot hay differential extraction.** Data engineer phải chọn giữa việc chụp **full snapshot** của source system hay lấy cập nhật **differential** (đôi khi gọi là *incremental*). Với full snapshot, kỹ sư lấy toàn bộ trạng thái hiện tại của source system ở mỗi lần đọc cập nhật. Với pattern differential update, kỹ sư có thể chỉ pull các cập nhật và thay đổi kể từ lần đọc trước từ source system. Dù differential update là lý tưởng để giảm thiểu lưu lượng mạng và mức dùng storage ở đích, đọc full snapshot vẫn cực kỳ phổ biến vì sự đơn giản của nó.

**File-based export và ingestion.** Dữ liệu khá thường được di chuyển giữa các database và hệ thống bằng file. Dữ liệu được serialize thành file ở một format trao đổi được, và các file này được cung cấp cho một hệ thống ingestion. Sách coi file-based export là một pattern ingestion **dựa trên push**, vì việc export và chuẩn bị dữ liệu được làm ở phía source system.

File-based ingestion có một số lợi thế tiềm năng so với cách kết nối database trực tiếp. Vì lý do bảo mật, thường không muốn cho phép truy cập trực tiếp vào các hệ thống backend. Với file-based ingestion, các process export chạy ở phía nguồn dữ liệu, cho kỹ sư của source system toàn quyền kiểm soát dữ liệu nào được export và dữ liệu được tiền xử lý thế nào. Khi file đã xong, có thể giao chúng cho hệ thống đích theo nhiều cách. Các phương thức trao đổi file phổ biến là object storage, secure file transfer protocol (SFTP), electronic data interchange (EDI), hoặc secure copy (SCP).

## ETL/ELT và batch size   ^[fundamentals-of-data-engineering#s456-s457]

Chương 3 đã giới thiệu ETL và ELT — cả hai đều là các pattern ingestion, storage và transformation cực kỳ phổ biến mà người đọc sẽ gặp trong batch workload. Dưới đây là định nghĩa ngắn về phần extract và load của ETL và ELT:

- **Extract**: lấy dữ liệu từ một source system. Dù *extract* nghe có vẻ ngụ ý *pull* dữ liệu, nó cũng có thể dựa trên push. Extract cũng có thể cần đọc metadata và schema change.
- **Load**: sau khi dữ liệu được extract, nó có thể được transform (ETL) trước khi load vào storage đích, hoặc đơn giản được load thẳng vào storage để transform về sau. Khi load dữ liệu, cần lưu ý loại hệ thống đang load vào, schema của dữ liệu và tác động hiệu năng của việc load.

ETL và ELT được bàn chi tiết hơn ở Chương 8.

**Inserts, updates và batch size.** Các hệ thống hướng batch thường chạy kém khi người dùng cố thực hiện nhiều thao tác small-batch thay vì một số ít thao tác lớn. Ví dụ, insert từng dòng một là bình thường trong database giao dịch, nhưng đây là pattern xấu với nhiều columnar database, vì nó buộc tạo ra nhiều file nhỏ, kém tối ưu, và buộc hệ thống chạy rất nhiều thao tác *create object*. Chạy nhiều thao tác update tại chỗ (in-place) nhỏ còn là vấn đề lớn hơn, vì nó khiến database phải quét từng column file hiện có để chạy update.

Hãy hiểu pattern cập nhật phù hợp với database hoặc data store đang làm việc. Cũng cần hiểu rằng một số công nghệ được thiết kế riêng cho insert rate cao. Ví dụ, Apache Druid và Apache Pinot xử lý được insert rate cao. SingleStore quản lý được các workload lai kết hợp đặc điểm OLAP và OLTP. BigQuery chạy kém với tỉ lệ cao các lệnh insert từng dòng bằng SQL thông thường (vanilla SQL), nhưng chạy cực tốt nếu dữ liệu được nạp qua stream buffer của nó. Hãy biết giới hạn và đặc tính của công cụ mình dùng.

## Data migration   ^[fundamentals-of-data-engineering#s458]

Chuyển dữ liệu sang một database hoặc môi trường mới thường không đơn giản, và dữ liệu cần được di chuyển hàng loạt. Đôi khi điều này nghĩa là di chuyển lượng dữ liệu hàng trăm terabyte hoặc lớn hơn nhiều, thường gồm cả việc migrate các bảng cụ thể lẫn chuyển toàn bộ database và hệ thống.

Data migration có lẽ không phải chuyện thường xuyên với một data engineer, nhưng vẫn nên quen thuộc với nó. Như thường thấy ở data ingestion, **schema management** là một cân nhắc then chốt. Giả sử đang migrate dữ liệu từ một hệ database sang một hệ khác (ví dụ SQL Server sang Snowflake). Dù hai database giống nhau tới đâu, gần như luôn tồn tại những khác biệt tinh tế trong cách chúng xử lý schema. May mắn là nhìn chung khá dễ test ingest một mẫu dữ liệu và tìm ra vấn đề schema trước khi tiến hành migrate cả bảng.

Phần lớn hệ thống dữ liệu chạy tốt nhất khi dữ liệu được di chuyển theo khối lớn thay vì theo từng dòng hay từng event. File hoặc object storage thường là một stage trung gian tuyệt vời để chuyển dữ liệu. Ngoài ra, một trong những thách thức lớn nhất của database migration không phải là di chuyển chính dữ liệu, mà là **chuyển các kết nối data pipeline** từ hệ thống cũ sang hệ thống mới.

Cần biết rằng có nhiều công cụ để tự động hóa các loại data migration khác nhau. Đặc biệt với các migration lớn và phức tạp, sách khuyên xem xét các lựa chọn này trước khi làm thủ công hoặc tự viết giải pháp migration riêng.

## Message/stream: schema evolution, late data, ordering   ^[fundamentals-of-data-engineering#s459-s462]

Ingest event data là việc phổ biến. Phần này bàn các vấn đề cần cân nhắc khi ingest event, dựa trên các chủ đề đã bàn ở Chương 5 và 6.

**Schema evolution.** Schema evolution là chuyện thường gặp khi xử lý event data: field có thể được thêm hoặc bớt, hoặc kiểu giá trị có thể đổi (ví dụ từ string sang integer). Schema evolution có thể gây tác động ngoài ý muốn lên data pipeline và destination. Ví dụ, một thiết bị IoT được cập nhật firmware thêm một field mới vào event nó gửi đi, hoặc một API bên thứ ba thay đổi payload event của nó, hay vô số kịch bản khác. Tất cả đều có thể ảnh hưởng tới khả năng của các hệ thống phía sau.

Để giảm nhẹ các vấn đề liên quan tới schema evolution, sách đưa ra vài gợi ý:

1. Nếu framework xử lý event có schema registry (đã bàn ở phần trước của chương), hãy dùng nó để version các schema change.
2. Một dead-letter queue (mô tả ở mục "Error Handling and Dead-Letter Queues", trang 249) có thể giúp điều tra vấn đề với những event không được xử lý đúng.
3. Cuối cùng, con đường "low-fidelity" (và hiệu quả nhất) là thường xuyên trao đổi với các stakeholder upstream về những schema change có thể xảy ra, và chủ động xử lý schema change cùng các team đưa ra thay đổi đó, thay vì bị động ở đầu nhận các breaking change.

**Late-arriving data.** Dù ai cũng muốn mọi event data đến đúng giờ, event data có thể đến muộn. Một nhóm event có thể xảy ra quanh cùng một khung thời gian (event time tương tự nhau), nhưng một số có thể đến muộn hơn các event khác (ingestion time trễ) vì nhiều hoàn cảnh khác nhau. Ví dụ, một thiết bị IoT có thể gửi message muộn vì vấn đề độ trễ internet. Điều này phổ biến khi ingest dữ liệu. Cần ý thức về late-arriving data và tác động của nó lên các hệ thống và mục đích sử dụng phía sau. Giả sử bạn coi ingestion time hoặc process time giống như event time: có thể nhận được kết quả kỳ lạ nếu report hay phân tích phụ thuộc vào việc mô tả chính xác thời điểm event xảy ra. Để xử lý late-arriving data, cần đặt một **cutoff time** — mốc mà sau đó dữ liệu đến muộn sẽ không còn được xử lý.

**Ordering và multiple delivery.** Các streaming platform nhìn chung được xây từ hệ thống phân tán, điều này có thể gây một số phức tạp. Cụ thể, message có thể được giao sai thứ tự và nhiều hơn một lần (at-least-once delivery). Chi tiết xem phần thảo luận về event-streaming platform ở Chương 5.

## Replay, TTL và message size   ^[fundamentals-of-data-engineering#s463-s465]

**Replay.** *Replay* cho phép reader yêu cầu một khoảng message trong lịch sử, tức là "tua lại" lịch sử event về một thời điểm cụ thể. Replay là một năng lực then chốt của nhiều nền tảng streaming ingestion, và đặc biệt hữu ích khi cần reingest và reprocess dữ liệu cho một khoảng thời gian cụ thể. Ví dụ, RabbitMQ thường xóa message sau khi mọi subscriber đã tiêu thụ chúng. Kafka, Kinesis và Pub/Sub đều hỗ trợ event retention và replay.

**Time to live.** Bạn sẽ giữ bản ghi event bao lâu? Một tham số then chốt là *maximum message retention time*, còn gọi là *time to live* (TTL). TTL thường là một cấu hình đặt ra để quy định event được "sống" bao lâu trước khi được acknowledge và ingest. Bất kỳ event nào chưa được acknowledge, chưa được ingest sau khi TTL hết hạn sẽ tự động biến mất. Điều này giúp giảm backpressure và volume event không cần thiết trong pipeline event ingestion.

Cần tìm điểm cân bằng đúng cho tác động của TTL lên data pipeline. Một TTL cực ngắn (mili giây hoặc giây) có thể khiến phần lớn message biến mất trước khi được xử lý. Một TTL rất dài (vài tuần hoặc vài tháng) sẽ tạo backlog nhiều message chưa xử lý, dẫn tới thời gian chờ lâu.

Cách một số nền tảng phổ biến xử lý TTL tại thời điểm viết sách:

| Nền tảng (thời điểm viết sách) | Retention |
| --- | --- |
| Google Cloud Pub/Sub | tối đa 7 ngày |
| Amazon Kinesis Data Streams | có thể tăng tới 365 ngày |
| Kafka | vô thời hạn, giới hạn bởi dung lượng đĩa; có thể đẩy message cũ ra object storage |

Với Kafka, retention có thể cấu hình vô thời hạn, chỉ bị giới hạn bởi dung lượng đĩa sẵn có; Kafka cũng hỗ trợ tùy chọn ghi các message cũ hơn ra cloud object storage, mở ra không gian lưu trữ và retention gần như không giới hạn.

**Message size.** Message size là vấn đề dễ bị bỏ qua: phải đảm bảo streaming framework đang dùng xử lý được kích thước message tối đa dự kiến. Amazon Kinesis hỗ trợ kích thước message tối đa 1 MB. Kafka mặc định dùng mức tối đa này nhưng có thể cấu hình tới tối đa 20 MB hoặc hơn. (Khả năng cấu hình có thể khác trên các nền tảng managed service.)

## Error handling và dead-letter queue   ^[fundamentals-of-data-engineering#s466]

Đôi khi event không được ingest thành công. Có thể event được gửi tới một topic hoặc message queue không tồn tại, kích thước message quá lớn, hoặc event đã hết hạn quá TTL. Các event không thể ingest cần được định tuyến lại và lưu ở một nơi riêng gọi là **dead-letter queue**.

Dead-letter queue tách các event có vấn đề khỏi những event mà consumer có thể chấp nhận (Figure 7-12: event "tốt" được chuyển tới consumer, còn event "xấu" được lưu trong dead-letter queue). Nếu event không được định tuyến sang dead-letter queue, các event lỗi này có nguy cơ chặn các message khác không được ingest. Data engineer có thể dùng dead-letter queue để chẩn đoán vì sao xảy ra lỗi ingest event và giải quyết vấn đề của data pipeline, và có thể reprocess một số message trong queue sau khi đã sửa nguyên nhân gốc của lỗi.

## Consumer pull/push và location   ^[fundamentals-of-data-engineering#s467-s468]

**Consumer pull và push.** Một consumer subscribe vào một topic có thể nhận event theo hai cách: push và pull. Về cách một số công nghệ streaming pull và push dữ liệu: Kafka và Kinesis **chỉ** hỗ trợ pull subscription — subscriber đọc message từ topic và xác nhận khi đã xử lý xong. Ngoài pull subscription, Pub/Sub và RabbitMQ còn hỗ trợ push subscription, cho phép các dịch vụ này ghi message tới một listener.

Pull subscription là lựa chọn mặc định cho hầu hết ứng dụng data engineering, nhưng có thể cân nhắc khả năng push cho các ứng dụng chuyên biệt. Lưu ý rằng các hệ thống message ingestion chỉ-pull vẫn có thể push nếu thêm một lớp xử lý việc đó.

**Location.** Thường thì nên tích hợp streaming ở nhiều địa điểm để tăng redundancy và để tiêu thụ dữ liệu gần nơi nó được sinh ra. Theo nguyên tắc chung, ingestion càng gần nơi dữ liệu phát sinh thì bandwidth và latency càng tốt. Tuy nhiên, cần cân điều này với chi phí di chuyển dữ liệu giữa các region để chạy analytics trên một dataset gộp. Như mọi khi, chi phí data egress có thể tăng vọt rất nhanh. Hãy đánh giá cẩn thận các trade-off khi xây dựng kiến trúc.

## Liên kết
- [[#Data ingestion là gì]] **PREREQUISITE_OF** → [[#Data pipeline]] — định nghĩa ingestion trước khi mở rộng sang khái niệm pipeline
- [[#Câu hỏi khi thiết kế ingestion]] **DETAILS** → [[#Payload: kind, shape, size]] — payload là một trong tám yếu tố thiết kế được liệt kê
- [[#Bounded và unbounded data]] **EXPLAINS** → [[#Tần suất ingestion (Frequency)]] — streaming giữ tính unbounded, batch đặt ranh giới
- [[#Synchronous và asynchronous ingestion]] **USES** → [[#Throughput và scalability]] — Kinesis làm buffer "giảm xóc" cho đột biến tải
- [[#Reliability và durability]] **CONTRASTS_WITH** → [[#Throughput và scalability]] — một bên giữ không mất dữ liệu, một bên giữ tốc độ theo kịp
- [[#Schema, data types và metadata]] **DETAILS** → [[#Payload: kind, shape, size]] — schema và metadata là các đặc tính còn lại của payload
- [[#Snapshot/differential và file-based export]] **EXAMPLE_OF** → [[#Push, pull và poll]] — file-based export là pattern push
- [[#Message/stream: schema evolution, late data, ordering]] **USES** → [[#Schema, data types và metadata]] — dùng schema registry để version schema
- [[#Message/stream: schema evolution, late data, ordering]] **USES** → [[#Error handling và dead-letter queue]] — DLQ để điều tra event xử lý lỗi
- [[#Error handling và dead-letter queue]] **APPLIES_RULE** → [[#Replay, TTL và message size]] — event quá TTL hoặc quá lớn bị chuyển vào DLQ
- [[#Consumer pull/push và location]] **DETAILS** → [[#Push, pull và poll]] — push/pull ở mức subscription của streaming platform

## Key Takeaways
- Ingestion = di chuyển dữ liệu A → B; khác integration (kết hợp nguồn) và internal ingestion (thuộc transformation).
- Data pipeline = kiến trúc + hệ thống + quy trình đưa dữ liệu qua lifecycle; định nghĩa cố ý linh hoạt.
- "Mọi dữ liệu đều unbounded cho đến khi bị bound"; streaming và batch thường cùng tồn tại, và batch là nút thắt cho phía sau.
- Ưu tiên async, buffering và managed service tự scale; cân reliability/durability theo chi phí mất dữ liệu.
- Hiểu schema nguồn là thách thức chính; dùng schema registry, DLQ và giao tiếp với upstream để xử lý schema change.
- Streaming: chú ý late data (cutoff), at-least-once, replay, TTL, message size, pull vs push, egress cost.

## Liên quan
- [[ways-to-ingest-data]] — phần còn lại của Chương 7: các cách ingest cụ thể, stakeholder, undercurrents
- [[transformations]] — data integration, ETL/ELT chi tiết và xử lý schema nguồn được bàn ở Chương 8
- [[serving-data]] — reverse ETL được bàn ở Chương 9
- [[source-systems-practical-details]] — event-streaming platform, ordering và at-least-once delivery (Chương 5)
- [[serialization-compression-network]] — serialization và compression chi tiết ở Appendix A

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 7
