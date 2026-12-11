---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s469-s503]
updated: 2026-12-09
---

# Các cách ingest dữ liệu, stakeholder và undercurrents của ingestion

Phần sau của Chương 7 điểm qua các cách ingest dữ liệu phổ biến — từ kết nối DB trực tiếp, CDC, API, streaming, managed connector tới SFTP, webhook, web scraping và transfer appliance — rồi bàn về người làm việc cùng (upstream/downstream) và cách các undercurrents (security, data management, DataOps, orchestration, software engineering) tác động lên ingestion. Các cân nhắc thiết kế nền tảng nằm ở [[ingestion-considerations]].

## Kết nối database trực tiếp (ODBC/JDBC)   ^[fundamentals-of-data-engineering#s469-s470]

Sau khi đã mô tả các pattern quan trọng của batch và streaming ingestion, chương này tập trung vào cách ingest dữ liệu. Sách lưu ý ngay: dù nêu một số cách phổ biến, "vũ trụ" thực hành và công nghệ ingestion là rất rộng và lớn lên mỗi ngày.

Cách cơ bản nhất là pull dữ liệu từ database bằng cách query và đọc qua một kết nối mạng; phổ biến nhất là dùng **ODBC** hoặc **JDBC**.

- **ODBC**: một driver chạy trên máy client truy cập database, dịch các lệnh gửi tới ODBC API chuẩn thành lệnh gửi tới database. Database trả kết quả query qua đường truyền, driver nhận và dịch ngược về dạng chuẩn để client đọc. Trong ingestion, ứng dụng dùng ODBC driver chính là công cụ ingestion; công cụ này có thể kéo dữ liệu qua nhiều query nhỏ hoặc một query lớn duy nhất.
- **JDBC**: về khái niệm rất giống ODBC — một driver Java kết nối tới database từ xa và làm lớp dịch giữa JDBC API chuẩn và giao diện mạng gốc của database đích. Có vẻ lạ khi có một database API dành riêng cho một ngôn ngữ lập trình, nhưng có lý do mạnh: Java Virtual Machine (JVM) là chuẩn, portable trên nhiều kiến trúc phần cứng và hệ điều hành, và cho hiệu năng của code biên dịch nhờ just-in-time (JIT) compiler. JVM là một compiling VM cực kỳ phổ biến để chạy code theo cách portable.

JDBC mang lại khả năng portable driver đặc biệt. Driver ODBC được ship dưới dạng binary native theo OS và kiến trúc, nên vendor database phải duy trì phiên bản cho từng kiến trúc/phiên bản OS mà họ muốn hỗ trợ. Ngược lại, vendor có thể ship một driver JDBC duy nhất tương thích với mọi ngôn ngữ JVM (Java, Scala, Clojure hay Kotlin) và mọi framework dữ liệu JVM (tức Spark). JDBC phổ biến đến mức còn được dùng làm interface cho cả ngôn ngữ không phải JVM như Python: hệ sinh thái Python có công cụ dịch để code Python nói chuyện được với driver JDBC chạy trên JVM cục bộ.

JDBC và ODBC được dùng rất nhiều cho ingest dữ liệu từ relational database. Nhiều cải tiến giúp tăng tốc: nhiều data framework song song hoá nhiều connection cùng lúc và chia nhỏ (partition) query để pull dữ liệu song song. Nhưng không có gì miễn phí — dùng connection song song cũng tăng tải lên database nguồn.

Hai chuẩn này từng là "chuẩn vàng" cho ingest từ database, nhưng bắt đầu lộ tuổi với nhiều ứng dụng data engineering. Chúng gặp khó với dữ liệu lồng nhau (nested) và gửi dữ liệu theo dòng: dữ liệu nested gốc phải mã hoá lại thành string để truyền qua đường truyền, còn cột từ database columnar phải serialize lại thành dòng. Để tránh điều này, nhiều database nay hỗ trợ native file export, bỏ qua JDBC/ODBC và export thẳng ra các format như Parquet, ORC, Avro; hoặc nhiều cloud data warehouse cung cấp REST API trực tiếp.

Kết nối JDBC nên được tích hợp với các công nghệ ingestion khác. Ví dụ thường dùng một reader process kết nối database bằng JDBC, ghi dữ liệu đã trích ra thành nhiều object (Figure 7-13), rồi orchestration điều phối việc ingest vào hệ thống downstream; database đích có thể được gọi bằng một API call từ hệ orchestration. Reader process có thể chạy trên một cloud instance hoàn toàn tạm thời hoặc chạy trong hệ orchestration.

## Change Data Capture: batch và continuous   ^[fundamentals-of-data-engineering#s471-s473]

**Change data capture (CDC)** là quá trình ingest các thay đổi từ một hệ thống database nguồn. Ví dụ có một hệ PostgreSQL phục vụ một ứng dụng; ta ingest thay đổi của bảng theo định kỳ hoặc liên tục để phục vụ analytics. Sách nói rõ phần này không đầy đủ: mục tiêu là giới thiệu các pattern phổ biến, còn chi tiết chiến lược CDC thì phải đọc tài liệu của từng database.

**Batch-oriented CDC**: nếu bảng đang xét có cột `updated_at` lưu lần cuối bản ghi được ghi hoặc cập nhật, ta có thể query bảng để tìm mọi dòng đã thay đổi kể từ một mốc thời gian. Mốc lọc được đặt theo lần cuối cùng ta lấy các dòng thay đổi từ bảng; quá trình này cho phép pull các thay đổi và cập nhật differential vào bảng đích.

Cách CDC theo batch này có một hạn chế then chốt: ta dễ dàng xác định dòng nào đã thay đổi kể từ một thời điểm, nhưng không nhất thiết có được **mọi** thay đổi đã áp lên những dòng đó. Ví dụ sách nêu: chạy batch CDC trên bảng tài khoản ngân hàng mỗi 24 giờ. Bảng vận hành này hiển thị số dư hiện tại của từng tài khoản; khi tiền vào/ra, ứng dụng ngân hàng chạy một transaction để cập nhật số dư. Khi chạy query trả về mọi dòng trong bảng tài khoản đã thay đổi trong 24 giờ qua, ta thấy bản ghi của từng tài khoản có giao dịch. Giả sử một khách rút tiền 5 lần bằng thẻ debit trong 24 giờ đó: query chỉ trả về số dư cuối cùng được ghi trong khoảng 24 giờ, còn các bản ghi khác trong khoảng không xuất hiện. Vấn đề này có thể giảm thiểu bằng schema **insert-only**, trong đó mỗi giao dịch tài khoản được ghi thành một bản ghi mới trong bảng.

**Continuous CDC** nắm toàn bộ lịch sử bảng và hỗ trợ ingest gần real-time, phục vụ hoặc replication database real-time, hoặc cấp dữ liệu cho streaming analytics real-time. Thay vì chạy query định kỳ để lấy một batch thay đổi, continuous CDC coi mỗi lần ghi vào database là một event.

Có vài cách capture event stream cho continuous CDC:
- Cách phổ biến nhất với database giao dịch như PostgreSQL là **log-based CDC**: binary log của database ghi tuần tự mọi thay đổi; một công cụ CDC đọc log này và gửi event tới đích, ví dụ nền tảng streaming Apache Kafka Debezium.
- Một số database hỗ trợ mô hình CDC managed được đơn giản hoá: nhiều database chạy trên cloud có thể được cấu hình để mỗi khi có thay đổi thì trực tiếp gọi một serverless function hoặc ghi vào một event stream. Cách này giải phóng kỹ sư khỏi việc lo chi tiết event được capture và chuyển tiếp trong database.

## CDC, replication và cân nhắc chi phí   ^[fundamentals-of-data-engineering#s474-s475]

CDC có thể dùng để replicate giữa các database: event được buffer vào một stream rồi ghi **bất đồng bộ** (asynchronously) sang database thứ hai. Tuy nhiên nhiều database hỗ trợ sẵn một phiên bản replication gắn chặt hơn (synchronous replication), giữ replica đồng bộ hoàn toàn với database primary. Synchronous replication thường đòi primary và replica cùng loại (ví dụ PostgreSQL sang PostgreSQL).

| | Synchronous replication (native) | Asynchronous CDC replication |
| --- | --- | --- |
| Cách làm | Replica luôn đồng bộ hoàn toàn với primary | Event buffer vào stream, ghi bất đồng bộ sang DB thứ hai |
| Ràng buộc | Thường cùng loại DB (PostgreSQL → PostgreSQL) | Loosely coupled, đích đa dạng |
| Lợi ích | Read replica gánh tải đọc, trả cùng kết quả; dùng cho batch scan lớn; failover không mất dữ liệu | Replica có thể trễ chút (thường ổn cho analytics); vừa replicate vừa gửi event tới object storage và stream processor |

Lợi ích của synchronous replication là database thứ cấp có thể gánh việc cho primary bằng cách đóng vai **read replica**: query đọc có thể được chuyển hướng sang replica, và query sẽ trả về đúng kết quả như khi chạy trên primary. Read replica thường được dùng trong các pattern batch data ingestion để cho phép scan lớn chạy mà không làm quá tải database production chính. Ngoài ra, ứng dụng có thể được cấu hình để failover sang replica nếu primary không còn sẵn sàng; trong failover không mất dữ liệu vì replica đồng bộ hoàn toàn với primary.

Lợi ích của asynchronous CDC replication là pattern kiến trúc loosely coupled. Dù replica có thể trễ hơn primary một chút, điều này thường không thành vấn đề với ứng dụng analytics, và event giờ có thể được chuyển tới nhiều đích khác nhau: có thể vừa replicate vừa đồng thời chuyển event vào object storage và tới một stream analytics processor.

CDC không miễn phí. Nó tiêu tốn nhiều tài nguyên database như memory, disk bandwidth, storage, CPU time và network bandwidth. Kỹ sư nên làm việc với team production và chạy test trước khi bật CDC trên hệ production để tránh sự cố vận hành; cân nhắc tương tự cũng áp cho synchronous replication.

Với batch CDC, cần biết rằng chạy bất kỳ query batch lớn nào trên một hệ giao dịch production đều có thể gây tải quá mức. Hoặc chỉ chạy những query này ngoài giờ, hoặc dùng read replica để không đè nặng database primary.

## APIs   ^[fundamentals-of-data-engineering#s476]

> The bulk of software engineering is just plumbing.
> — Karl Hughes

API là một nguồn dữ liệu ngày càng quan trọng và phổ biến. Một tổ chức điển hình có thể có hàng trăm nguồn dữ liệu bên ngoài như các nền tảng SaaS hay công ty đối tác. Thực tế phũ phàng là **không tồn tại chuẩn đúng nghĩa** cho việc trao đổi dữ liệu qua API. Data engineer có thể tốn rất nhiều thời gian đọc tài liệu, trao đổi với chủ dữ liệu bên ngoài, và viết rồi bảo trì code kết nối API.

Ba xu hướng đang dần thay đổi tình hình:
1. Nhiều vendor cung cấp API client library cho các ngôn ngữ lập trình khác nhau, loại bỏ phần lớn độ phức tạp khi truy cập API.
2. Nhiều nền tảng data connector có sẵn dưới dạng SaaS, open source hoặc managed open source. Các nền tảng này cung cấp kết nối dữ liệu "turnkey" tới nhiều nguồn, kèm framework để viết connector custom cho nguồn chưa được hỗ trợ.
3. Sự xuất hiện của **data sharing** — khả năng trao đổi dữ liệu qua một nền tảng chuẩn như BigQuery, Snowflake, Redshift hoặc S3. Một khi dữ liệu đã nằm trên một trong các nền tảng này, việc lưu, xử lý hoặc chuyển nó đi nơi khác là chuyện đơn giản. Data sharing đã tạo tác động lớn và nhanh trong mảng data engineering.

Đừng tái phát minh bánh xe khi data sharing không phải là lựa chọn và buộc phải truy cập API trực tiếp. Dù một managed service có vẻ là lựa chọn đắt, hãy cân nhắc giá trị thời gian của bạn và opportunity cost của việc xây connector API trong khi lẽ ra bạn dành thời gian cho việc giá trị cao hơn.

Ngoài ra, nhiều managed service nay hỗ trợ xây connector API custom: có thể đưa spec kỹ thuật API ở một format chuẩn, hoặc viết code connector chạy trong framework serverless function (ví dụ AWS Lambda) và để managed service lo phần lập lịch và đồng bộ. Những service này có thể tiết kiệm rất nhiều thời gian cho kỹ sư, cả lúc phát triển lẫn khi bảo trì.

Hãy dành công việc kết nối custom cho những API mà framework hiện có hỗ trợ kém; bạn sẽ thấy vẫn còn đủ nhiều API như vậy. Xử lý kết nối API custom có hai mặt chính: phát triển phần mềm và vận hành (ops). Hãy theo best practice phát triển phần mềm — dùng version control, continuous delivery và automated testing. Ngoài việc theo best practice DevOps, nên cân nhắc một orchestration framework, vì nó có thể giảm mạnh gánh nặng vận hành của ingestion.

## Message queue và event-streaming platform   ^[fundamentals-of-data-engineering#s477]

Message queue và event-streaming platform là cách phổ biến để ingest dữ liệu real-time từ ứng dụng web và mobile, cảm biến IoT và smart device. Khi dữ liệu real-time ngày càng phổ biến, bạn sẽ thường phải đưa vào hoặc "độ" lại workflow ingestion để xử lý dữ liệu real-time; vì thế biết cách ingest dữ liệu real-time là cần thiết. Các công cụ phổ biến là message queue và event-streaming platform, đã bàn ở Chương 5. Dù bản thân chúng là source system, chúng cũng đóng vai trò cách ingest dữ liệu: trong cả hai trường hợp, bạn consume event từ publisher mà mình subscribe.

Nhớ lại khác biệt giữa message và stream:
- **Message** được xử lý ở mức từng event riêng lẻ và mang tính tạm thời: một khi message được consume, nó được acknowledge và xoá khỏi queue.
- **Stream** ghi event vào một log có thứ tự. Log tồn tại bao lâu tuỳ bạn muốn, cho phép query event theo nhiều khoảng khác nhau, aggregate, và kết hợp với stream khác để tạo transformation mới publish cho downstream consumer.

Trong Figure 7-14, hai producer (producer 1 và 2) gửi event tới hai consumer (consumer 1 và 2); các event này được kết hợp thành một dataset mới và gửi tới một producer cho downstream tiêu thụ (producer 3).

Điểm cuối là khác biệt cốt lõi giữa batch và streaming ingestion. Trong khi batch thường là workflow tĩnh (ingest dữ liệu, lưu, biến đổi, serve), message và stream thì linh hoạt: ingestion có thể phi tuyến, dữ liệu được publish, consume, republish và reconsume. Khi thiết kế workflow real-time ingestion, phải để ý dữ liệu sẽ chảy thế nào.

Một cân nhắc khác là throughput của pipeline dữ liệu real-time. Message và event nên chảy với độ trễ thấp nhất có thể, nghĩa là cần cấp đủ partition (hay shard) bandwidth và throughput; cấp đủ memory, disk và CPU cho xử lý event; và nếu tự quản pipeline real-time thì nên có autoscaling để xử lý đỉnh tải và tiết kiệm khi tải giảm. Vì những lý do này, tự quản streaming platform có thể kéo theo gánh nặng đáng kể. Hãy cân nhắc managed service cho pipeline real-time ingestion và dồn chú ý vào cách lấy giá trị từ dữ liệu real-time.

## Managed data connectors   ^[fundamentals-of-data-engineering#s478]

Ngày nay, nếu đang tính viết một connector ingest dữ liệu tới database hoặc API, hãy tự hỏi: cái này đã có ai làm chưa? Và hơn nữa, có dịch vụ nào quản lý giúp những chi tiết lắt nhắt của kết nối này không? Các nền tảng và framework managed data connector nhằm cung cấp một bộ connector chuẩn dùng ngay, giúp data engineer khỏi phải xây hệ "plumbing" phức tạp để kết nối một nguồn cụ thể. Thay vì tự tạo và quản lý connector, bạn thuê ngoài dịch vụ này cho bên thứ ba.

Nhìn chung, các lựa chọn trong mảng này cho phép người dùng chọn target và source, ingest theo nhiều cách (ví dụ CDC, replication, truncate and reload), đặt quyền và credential, cấu hình tần suất cập nhật rồi bắt đầu sync dữ liệu. Vendor hoặc cloud phía sau quản lý và giám sát toàn bộ việc đồng bộ; nếu sync thất bại, bạn nhận được cảnh báo kèm thông tin log về nguyên nhân lỗi.

Sách khuyến nghị dùng nền tảng managed connector thay vì tự tạo và quản lý connector. Vendor và dự án OSS thường có hàng trăm connector dựng sẵn và có thể tạo custom connector dễ dàng. Việc tạo và quản lý data connector ngày nay phần lớn là "undifferentiated heavy lifting" và nên thuê ngoài bất cứ khi nào có thể.

## Object storage và EDI   ^[fundamentals-of-data-engineering#s479-s480]

**Object storage** là một hệ multitenant trong public cloud và hỗ trợ lưu khối lượng dữ liệu khổng lồ. Điều này khiến object storage lý tưởng để chuyển dữ liệu vào/ra data lake, giữa các team và giữa các tổ chức. Bạn thậm chí có thể cấp quyền truy cập ngắn hạn tới một object bằng **signed URL**, cho người dùng quyền tạm thời.

Theo quan điểm của sách, object storage là cách tối ưu và an toàn nhất để xử lý trao đổi file: storage public cloud áp dụng các chuẩn bảo mật mới nhất, có thành tích scalability và reliability vững chắc, nhận file loại và kích thước tuỳ ý, và cung cấp di chuyển dữ liệu hiệu năng cao. Object storage được bàn kỹ hơn ở Chương 6.

**EDI (electronic data interchange)** là một thực tế khác của data engineer. Thuật ngữ này đủ mơ hồ để chỉ bất kỳ phương thức di chuyển dữ liệu nào; nó thường chỉ những cách trao đổi file khá cổ, như qua email hay USB. Data engineer sẽ gặp những nguồn dữ liệu không hỗ trợ phương thức vận chuyển hiện đại hơn, thường vì hệ thống IT cũ hoặc giới hạn của quy trình con người.

Kỹ sư ít nhất có thể cải thiện EDI bằng tự động hoá. Ví dụ, có thể dựng một email server trên cloud để lưu file vào object storage của công ty ngay khi nhận được; việc này có thể kích hoạt các quy trình orchestration để ingest và xử lý dữ liệu. Cách này bền vững hơn nhiều so với việc một nhân viên tải file đính kèm về rồi upload thủ công vào hệ thống nội bộ — cách mà sách vẫn thường gặp.

## Database file export và các vấn đề với file format   ^[fundamentals-of-data-engineering#s481-s482]

Kỹ sư nên biết các hệ database nguồn xử lý việc file export thế nào. Export bao gồm các lần quét dữ liệu lớn, gây tải đáng kể lên database với nhiều hệ giao dịch. Kỹ sư phía hệ nguồn phải đánh giá khi nào có thể chạy những lần quét này mà không ảnh hưởng hiệu năng ứng dụng, và có thể chọn chiến lược giảm tải:
- Chia export query thành các export nhỏ hơn bằng cách query theo key range hoặc từng partition một.
- Hoặc dùng read replica để giảm tải — đặc biệt phù hợp nếu export diễn ra nhiều lần mỗi ngày và trùng với lúc hệ nguồn đang tải cao.

Các cloud data warehouse lớn được tối ưu cao cho export file trực tiếp: Snowflake, BigQuery, Redshift và những cái khác hỗ trợ export trực tiếp ra object storage với nhiều format.

Kỹ sư cũng nên biết các vấn đề thực tế của file format. **CSV** vẫn có mặt khắp nơi và rất dễ lỗi: delimiter mặc định của CSV cũng là một trong những ký tự quen thuộc nhất trong tiếng Anh — dấu phẩy! Nhưng tệ hơn thế. CSV hoàn toàn không phải một format thống nhất: kỹ sư phải quy định delimiter, ký tự quote và escaping để xử lý đúng việc export dữ liệu string. CSV cũng không tự mã hoá thông tin schema và không hỗ trợ trực tiếp cấu trúc nested; encoding và schema của file CSV phải được cấu hình ở hệ đích để ingest đúng. Autodetection là tính năng tiện lợi ở nhiều môi trường cloud nhưng không phù hợp cho ingest production. Best practice là ghi chi tiết encoding và schema của CSV vào metadata của file.

Các format export mạnh và diễn đạt tốt hơn gồm **Parquet, Avro, Arrow, ORC** hoặc **JSON**. Những format này tự mã hoá thông tin schema và xử lý dữ liệu string tuỳ ý mà không cần can thiệp đặc biệt; nhiều format còn xử lý cấu trúc nested gốc, nên các field JSON được lưu bằng cấu trúc nested bên trong chứ không phải string đơn giản. Với database columnar, các format columnar (Parquet, Arrow, ORC) cho phép export hiệu quả hơn vì cột có thể được transcode trực tiếp giữa các format; những format này cũng thường được tối ưu cho query engine. Format file Arrow được thiết kế để ánh xạ dữ liệu trực tiếp vào bộ nhớ của processing engine, cho hiệu năng cao trong môi trường data lake.

Nhược điểm của các format mới này là nhiều hệ nguồn không hỗ trợ native. Data engineer thường buộc phải làm việc với dữ liệu CSV rồi xây xử lý ngoại lệ và phát hiện lỗi chắc chắn để đảm bảo chất lượng dữ liệu khi ingest. Appendix A bàn kỹ hơn về file format.

## Shell, SSH, SFTP và SCP   ^[fundamentals-of-data-engineering#s483-s485]

**Shell** là một interface để chạy lệnh ingest dữ liệu. Shell có thể dùng để script hoá workflow cho gần như mọi công cụ phần mềm, và shell script vẫn được dùng rộng rãi trong các quy trình ingestion. Một shell script có thể đọc dữ liệu từ database, serialize lại sang format file khác, upload lên object storage và kích hoạt một quy trình ingest ở database đích. Dù lưu dữ liệu trên một instance hay server đơn không scale cao, nhiều nguồn dữ liệu không đặc biệt lớn và cách làm này vẫn ổn.

Ngoài ra, cloud vendor thường cung cấp CLI mạnh: có thể chạy các quy trình ingestion phức tạp chỉ bằng cách gửi lệnh tới AWS CLI. Khi quy trình ingestion phức tạp dần và SLA chặt hơn, kỹ sư nên cân nhắc chuyển sang một hệ orchestration đúng nghĩa.

**SSH** không phải một chiến lược ingest mà là giao thức dùng kèm các chiến lược khác. SSH được dùng theo hai cách:
1. Truyền file bằng SCP.
2. **SSH tunnel** để tạo kết nối an toàn, cô lập tới database.

Database của ứng dụng không bao giờ nên được phơi trực tiếp ra internet. Thay vào đó, kỹ sư có thể dựng một **bastion host** — một instance host trung gian có thể kết nối tới database đang xét. Host này được phơi ra internet nhưng bị khoá xuống mức truy cập tối thiểu, chỉ từ những IP và tới những port chỉ định. Để kết nối database, máy từ xa trước hết mở một SSH tunnel tới bastion host rồi từ host đó kết nối tới database.

**SFTP và SCP**: truy cập và gửi dữ liệu qua secure FTP (SFTP) và secure copy (SCP) là những kỹ thuật nên biết, dù data engineer thường không dùng chúng thường xuyên (IT hoặc security/secOps sẽ xử lý). Kỹ sư đúng là "nhăn mặt" khi nghe tới SFTP — đôi khi sách còn nghe nói FTP vẫn được dùng trong production. Dù vậy, SFTP vẫn là thực tế với nhiều doanh nghiệp: họ làm việc với đối tác dùng hoặc cung cấp dữ liệu qua SFTP và không chịu dựa vào chuẩn khác. Để tránh rò rỉ dữ liệu, phân tích bảo mật là then chốt trong những tình huống này.

SCP là giao thức trao đổi file chạy trên một kết nối SSH; SCP có thể là lựa chọn truyền file an toàn nếu được cấu hình đúng. Một lần nữa, nên thêm network access control (defense in depth) để tăng bảo mật cho SCP.

## Webhooks   ^[fundamentals-of-data-engineering#s486]

**Webhook** thường được gọi là **reverse API**. Với một REST data API điển hình, nhà cung cấp dữ liệu đưa cho kỹ sư spec API và kỹ sư dùng nó để viết code ingest: code gửi request và nhận dữ liệu trong response.

Với webhook (Figure 7-15), nhà cung cấp dữ liệu định nghĩa spec của một API request, nhưng chính **nhà cung cấp gọi API** thay vì nhận lời gọi; trách nhiệm của người tiêu thụ dữ liệu là cung cấp một API endpoint để nhà cung cấp gọi tới. Người tiêu thụ chịu trách nhiệm ingest từng request và xử lý việc aggregate, lưu trữ và xử lý dữ liệu.

Kiến trúc ingest dựa trên webhook có thể dễ giòn, khó bảo trì và kém hiệu quả. Với công cụ có sẵn phù hợp, data engineer có thể xây kiến trúc webhook bền hơn, tốn ít chi phí bảo trì và hạ tầng hơn. Ví dụ một pattern webhook trên AWS: dùng framework serverless function (Lambda) để nhận event tới, một managed event-streaming platform để lưu và buffer message (Kinesis), một framework stream-processing để xử lý analytics real-time (Flink), và một object store để lưu dài hạn (S3).

Kiến trúc này làm nhiều hơn việc chỉ ingest dữ liệu. Điều đó cho thấy ingestion gắn chặt với các giai đoạn khác của data engineering lifecycle: thường không thể định nghĩa kiến trúc ingestion mà không đưa ra quyết định về storage và processing.

## Web interface và web scraping   ^[fundamentals-of-data-engineering#s487-s488]

**Web interface** để truy cập dữ liệu vẫn là thực tế với data engineer. Thường gặp tình huống không phải mọi dữ liệu và chức năng trong một nền tảng SaaS đều được phơi ra qua interface tự động như API hay file drop; thay vào đó, ai đó phải thủ công vào web interface, tạo report rồi tải file về máy local. Cách này có nhược điểm rõ ràng, như người ta quên chạy report hoặc laptop hỏng. Khi có thể, hãy chọn công cụ và workflow cho phép truy cập dữ liệu tự động.

**Web scraping** tự động trích dữ liệu từ trang web, thường bằng cách "lược" các phần tử HTML khác nhau của trang. Người ta có thể scrape site thương mại điện tử để lấy thông tin giá sản phẩm, hoặc scrape nhiều site tin tức cho một news aggregator. Web scraping phổ biến và data engineer có thể gặp nó; đây cũng là vùng mờ nơi ranh giới đạo đức và pháp lý không rõ ràng.

Vài lời khuyên ở mức cao trước khi làm bất kỳ dự án web scraping nào:
1. Tự hỏi có nên scrape không, hay dữ liệu có sẵn từ bên thứ ba. Nếu quyết định scrape thì hãy là "công dân tốt": đừng vô tình tạo ra một cuộc tấn công denial-of-service (DoS) và đừng để IP bị chặn. Hiểu mình tạo ra bao nhiêu traffic và điều tiết hoạt động crawl cho phù hợp — chỉ vì có thể dựng hàng nghìn Lambda function chạy song song để scrape không có nghĩa là nên làm; scrape quá mức có thể khiến tài khoản AWS của bạn bị vô hiệu hoá.
2. Ý thức hệ quả pháp lý: gây DoS có thể kéo theo hậu quả pháp lý; hành động vi phạm terms of service có thể gây rắc rối cho công ty hoặc cá nhân bạn.
3. Trang web liên tục thay đổi cấu trúc phần tử HTML, khiến việc giữ scraper cập nhật trở nên khó; hãy tự hỏi cơn đau đầu bảo trì các hệ này có đáng công không.
4. Web scraping có hệ quả thú vị với giai đoạn processing của lifecycle, nên kỹ sư phải nghĩ tới nhiều yếu tố ngay từ đầu dự án: định làm gì với dữ liệu? Chỉ pull các field cần từ HTML bằng code Python rồi ghi giá trị vào database, hay định giữ toàn bộ HTML của các site đã scrape và xử lý bằng một framework như Spark? Những quyết định này có thể dẫn tới kiến trúc downstream của ingestion rất khác nhau.

## Transfer appliance cho data migration   ^[fundamentals-of-data-engineering#s489]

Với khối lượng dữ liệu khổng lồ (**100 TB** trở lên), truyền dữ liệu trực tiếp qua internet có thể là quá trình chậm và tốn kém. Ở quy mô này, cách nhanh và hiệu quả nhất để di chuyển dữ liệu không phải qua đường truyền mà là **chở bằng xe tải**. Cloud vendor cung cấp khả năng gửi dữ liệu qua một "hộp ổ cứng" vật lý: chỉ cần đặt một thiết bị lưu trữ gọi là **transfer appliance**, nạp dữ liệu từ server của mình rồi gửi trả lại cloud vendor để họ upload dữ liệu.

Gợi ý là cân nhắc transfer appliance nếu kích thước dữ liệu của bạn quanh 100 TB. Ở mức cực đoan, AWS còn cung cấp Snowmobile — một transfer appliance gửi tới bạn trên một xe đầu kéo! Snowmobile nhằm "lift and shift" cả một data center, nơi kích thước dữ liệu tính bằng petabyte trở lên.

Transfer appliance tiện cho việc tạo môi trường hybrid-cloud hoặc multicloud. Ví dụ data transfer appliance của Amazon (AWS Snowball) hỗ trợ cả import lẫn export. Để migrate sang cloud thứ hai, người dùng có thể export dữ liệu vào một thiết bị Snowball rồi import vào một transfer appliance thứ hai để chuyển dữ liệu sang GCP hoặc Azure. Nghe có vẻ vụng về, nhưng kể cả khi có thể đẩy dữ liệu qua internet giữa các cloud, phí egress khiến việc đó tốn kém; transfer appliance vật lý là lựa chọn rẻ hơn khi khối lượng dữ liệu lớn.

Hãy nhớ transfer appliance và dịch vụ data migration là những sự kiện ingest **một lần**, không được khuyến nghị cho workload liên tục. Nếu bạn có workload cần di chuyển dữ liệu liên tục trong kịch bản hybrid hoặc multicloud, kích thước dữ liệu của bạn chắc là batch hoặc stream những khối nhỏ hơn nhiều một cách liên tục.

## Data sharing   ^[fundamentals-of-data-engineering#s490]

**Data sharing** ngày càng là lựa chọn phổ biến để tiêu thụ dữ liệu (xem Chương 5 và 6). Nhà cung cấp dữ liệu cung cấp dataset cho subscriber bên thứ ba, miễn phí hoặc có phí. Những dataset này thường được chia sẻ theo kiểu read-only, nghĩa là bạn có thể tích hợp chúng với dữ liệu của mình (và với dataset bên thứ ba khác) nhưng không sở hữu dataset được chia sẻ. Theo nghĩa nghiêm ngặt, đây không phải ingestion — nơi bạn nắm giữ dataset về mặt vật lý; nếu nhà cung cấp quyết định thu quyền truy cập của bạn, bạn sẽ không còn truy cập được nữa.

Nhiều cloud platform cung cấp data sharing, cho phép bạn chia sẻ dữ liệu và tiêu thụ dữ liệu từ nhiều nhà cung cấp khác nhau; một số nền tảng còn có data marketplace nơi công ty và tổ chức có thể rao bán dữ liệu.

## Người làm việc cùng: upstream và downstream   ^[fundamentals-of-data-engineering#s491-s493]

Data ingestion nằm ở nhiều ranh giới tổ chức. Khi phát triển và quản lý pipeline ingestion, data engineer làm việc với cả người và hệ thống ở phía upstream (data producer) lẫn downstream (data consumer).

**Upstream**: thường có sự ngắt kết nối đáng kể giữa những người chịu trách nhiệm *sinh ra dữ liệu* — thường là software engineer — và data engineer, những người sẽ chuẩn bị dữ liệu đó cho analytics và data science. Software engineer và data engineer thường nằm ở các silo tổ chức khác nhau; nếu có nghĩ tới data engineer, họ thường chỉ thấy đó là người tiêu thụ downstream "data exhaust" từ ứng dụng của mình, không phải stakeholder.

Sách xem tình trạng này vừa là vấn đề vừa là cơ hội lớn. Data engineer có thể cải thiện chất lượng dữ liệu bằng cách mời software engineer làm stakeholder của kết quả data engineering. Đại đa số software engineer hiểu rõ giá trị của analytics và data science, nhưng không nhất thiết có incentive gắn với việc đóng góp trực tiếp cho nỗ lực data engineering.

Chỉ cải thiện giao tiếp đã là bước đầu quan trọng: software engineer thường đã nhận ra dữ liệu có tiềm năng giá trị cho downstream; mở một kênh liên lạc khuyến khích họ chuẩn hoá dữ liệu cho người tiêu thụ và báo trước các thay đổi dữ liệu để tránh pipeline bị regression.

Ngoài giao tiếp, data engineer có thể làm nổi bật đóng góp của software engineer với thành viên team, lãnh đạo và đặc biệt là product manager. Đưa product manager vào kết quả và coi dữ liệu downstream được xử lý như một phần của sản phẩm sẽ khuyến khích họ phân bổ nguồn lực phát triển phần mềm vốn khan hiếm cho việc cộng tác với data engineer. Lý tưởng là software engineer có thể làm việc một phần như phần mở rộng của team data engineering; điều này cho phép họ cộng tác trong nhiều dự án, ví dụ cùng tạo một event-driven architecture để bật real-time analytics.

**Downstream**: ai là khách hàng cuối cùng của data ingestion? Data engineer thường tập trung vào người làm dữ liệu và lãnh đạo công nghệ như data scientist, analyst và chief technical officer; họ cũng nên nhớ tới vòng stakeholder kinh doanh rộng hơn như giám đốc marketing, phó chủ tịch phụ trách supply chain và CEO.

Sách thường thấy data engineer theo đuổi các dự án tinh vi (ví dụ streaming bus real-time hay hệ dữ liệu phức tạp) trong khi giám đốc digital marketing ngay bên cạnh vẫn phải tải report Google Ads bằng tay. Hãy xem data engineering như một business và nhận ra ai là khách hàng của mình. Thường thì tự động hoá cơ bản cho các quy trình ingestion đã có giá trị đáng kể, nhất là với những phòng ban như marketing — nơi kiểm soát ngân sách khổng lồ và nằm ở trung tâm doanh thu của doanh nghiệp. Việc ingest cơ bản có thể trông tẻ nhạt, nhưng mang giá trị cho những phần cốt lõi này của công ty sẽ mở ra nhiều ngân sách hơn và những cơ hội data engineering dài hạn thú vị hơn.

Data engineer cũng có thể mời lãnh đạo tham gia nhiều hơn vào quá trình cộng tác này. Văn hoá data-driven đang khá thời thượng trong giới lãnh đạo doanh nghiệp, và có lý do chính đáng; nhưng chính data engineer và những người làm dữ liệu khác phải cung cấp cho lãnh đạo hướng dẫn về cấu trúc tốt nhất cho một doanh nghiệp data-driven. Nghĩa là truyền đạt giá trị của việc hạ thấp rào cản giữa data producer và data engineer, đồng thời hỗ trợ lãnh đạo phá silo và đặt incentive để dẫn tới một văn hoá data-driven thống nhất hơn.

Một lần nữa, **giao tiếp** là từ khoá: giao tiếp trung thực, sớm và thường xuyên với stakeholder sẽ giúp đảm bảo ingestion của bạn mang lại giá trị.

## Undercurrents: security, data management và schema changes   ^[fundamentals-of-data-engineering#s494-s497]

Gần như mọi undercurrent đều chạm tới giai đoạn ingestion, nhưng ở đây sách nhấn mạnh những cái nổi bật nhất.

**Security**: di chuyển dữ liệu tạo ra lỗ hổng bảo mật vì bạn phải chuyển dữ liệu giữa các vị trí; điều tệ nhất là bị capture hoặc compromise dữ liệu trong lúc di chuyển. Hãy xét dữ liệu sống ở đâu và đi đâu:
- Dữ liệu cần di chuyển trong VPC nên dùng secure endpoint và không bao giờ rời khỏi phạm vi VPC.
- Nếu cần gửi dữ liệu giữa cloud và mạng on-premises, dùng VPN hoặc một kết nối riêng chuyên dụng. Việc này có thể tốn tiền, nhưng bảo mật là khoản đầu tư đáng.
- Nếu dữ liệu đi qua internet công cộng, hãy đảm bảo đường truyền được mã hoá. Luôn mã hoá dữ liệu khi truyền là thực hành tốt.

**Data management** đương nhiên bắt đầu từ ingest dữ liệu. Đây là điểm khởi đầu của lineage và data cataloging; từ điểm này, data engineer cần nghĩ tới schema change, ethics, privacy và compliance.

**Schema changes** — ví dụ thêm, đổi hay bỏ cột trong một bảng database — theo góc nhìn của sách vẫn là một vấn đề chưa được giải quyết trong data management:
- Cách truyền thống là quy trình review "command-and-control" cẩn thận. Làm việc với khách hàng ở các doanh nghiệp lớn, sách từng được báo lead time **6 tháng** cho việc thêm một field duy nhất — một cản trở không thể chấp nhận cho sự linh hoạt.
- Ở thái cực ngược lại, mọi thay đổi schema ở nguồn kích hoạt việc tạo lại bảng đích với schema mới. Cách này giải quyết vấn đề schema ở giai đoạn ingestion nhưng vẫn có thể làm gãy pipeline downstream và hệ storage đích.
- Một giải pháp khả dĩ mà sách đã suy nghĩ một thời gian là cách tiếp cận khởi nguồn từ Git version control. Khi Linus Torvalds phát triển Git, nhiều lựa chọn của ông được truyền cảm hứng từ hạn chế của Concurrent Versions System (CVS). CVS hoàn toàn tập trung: nó chỉ hỗ trợ một phiên bản chính thức hiện hành của code, lưu trên một project server trung tâm. Để Git thành hệ thống thực sự phân tán, Torvalds dùng khái niệm cây (tree): mỗi developer có thể giữ nhánh code đã xử lý của mình rồi merge vào hoặc từ các nhánh khác.

Vài năm trước, cách tiếp cận như vậy với dữ liệu là không tưởng: hệ MPP on-premises thường chạy gần mức dung lượng storage tối đa. Nhưng storage rẻ trong môi trường big data và cloud data warehouse. Người ta có thể khá dễ dàng giữ nhiều phiên bản của một bảng với schema khác nhau và thậm chí transformation upstream khác nhau. Các team có thể hỗ trợ nhiều phiên bản "development" của một bảng bằng orchestration tool như Airflow; thay đổi schema, transformation upstream và thay đổi code có thể xuất hiện ở bảng development trước khi có thay đổi chính thức trên bảng *main*.

## Data ethics, privacy và compliance   ^[fundamentals-of-data-engineering#s498]

Khách hàng thường hỏi sách cách mã hoá dữ liệu nhạy cảm trong database, và câu trả lời thường bắt đầu bằng một câu hỏi nền tảng: **bạn có thật cần dữ liệu nhạy cảm mà bạn đang cố mã hoá không?** Hoá ra câu hỏi này thường bị bỏ qua khi tạo yêu cầu và giải quyết vấn đề.

Data engineer nên tự rèn việc hỏi câu này khi dựng pipeline ingestion. Họ sẽ chắc chắn gặp dữ liệu nhạy cảm; xu hướng tự nhiên là ingest nó và chuyển tiếp sang bước kế tiếp của pipeline. Nhưng nếu dữ liệu này không cần thì tại sao lại thu thập? Tại sao không đơn giản bỏ các field nhạy cảm trước khi lưu dữ liệu? Dữ liệu không thể rò rỉ nếu nó không bao giờ được thu thập.

Khi thật sự cần theo dõi danh tính nhạy cảm, thực hành phổ biến là áp **tokenization** để ẩn danh danh tính trong model training và analytics. Nhưng kỹ sư nên xem tokenization được dùng ở đâu; nếu có thể, hãy hash dữ liệu ngay tại thời điểm ingest.

Có trường hợp data engineer không thể tránh làm việc với dữ liệu rất nhạy cảm: một số hệ analytics phải trình bày thông tin nhạy cảm, có thể định danh. Khi xử lý dữ liệu nhạy cảm, kỹ sư phải hành động theo chuẩn mực đạo đức cao nhất. Ngoài ra họ có thể đặt ra nhiều thực hành để giảm việc xử lý trực tiếp dữ liệu nhạy cảm, hướng tới **touchless production** khi có dữ liệu nhạy cảm: kỹ sư phát triển và test code trên dữ liệu mô phỏng hoặc đã làm sạch ở môi trường development và staging, nhưng deploy code tự động lên production.

Touchless production là lý tưởng nên hướng tới, nhưng chắc chắn có tình huống không thể giải quyết trọn vẹn ở môi trường development và staging: một số bug không thể tái hiện nếu không xem dữ liệu thật đang gây regression. Với những trường hợp này, hãy dựng quy trình **broken-glass**: yêu cầu ít nhất hai người phê duyệt truy cập dữ liệu nhạy cảm trong môi trường production; quyền truy cập phải giới hạn chặt theo đúng một sự cố cụ thể và có ngày hết hạn.

Lời khuyên cuối về dữ liệu nhạy cảm: hãy cảnh giác với các giải pháp công nghệ ngây thơ cho vấn đề con người. Encryption và tokenization thường được coi như "viên đạn bạc" cho privacy. Hầu hết hệ storage trên cloud và gần như mọi database đã mã hoá dữ liệu at rest và in motion mặc định. Nhìn chung sách không thấy vấn đề encryption mà thấy vấn đề **data access**: giải pháp là áp thêm một lớp mã hoá cho một field, hay kiểm soát truy cập tới field đó? Suy cho cùng vẫn phải quản lý chặt quyền truy cập vào khoá mã hoá. Có use case hợp lệ cho mã hoá từng field, nhưng hãy cảnh giác với "ritualistic encryption".

Về tokenization, hãy dùng lẽ thường và đánh giá các kịch bản truy cập dữ liệu: nếu ai đó có email của một khách hàng, liệu họ có thể dễ dàng hash email đó và tìm ra khách hàng trong dữ liệu của bạn? Hash dữ liệu một cách thiếu suy nghĩ, không salt và không có chiến lược khác, có thể không bảo vệ privacy tốt như bạn tưởng.

## DataOps: monitoring ingestion   ^[fundamentals-of-data-engineering#s499]

Pipeline dữ liệu tin cậy là nền tảng của data engineering lifecycle. Khi chúng gãy, mọi phụ thuộc downstream dừng khựng lại: data warehouse và data lake không được nạp dữ liệu mới, data scientist và analyst không làm việc hiệu quả được, doanh nghiệp buộc phải "bay mù".

Đảm bảo pipeline được monitor đúng là bước then chốt để có độ tin cậy và phản ứng sự cố hiệu quả. Nếu có một giai đoạn trong lifecycle mà monitoring là tối quan trọng thì đó là giai đoạn ingestion: monitoring yếu hoặc không có nghĩa là pipeline có thể đang chạy hoặc không. Nhớ lại phần bàn về thời gian ở đầu sách, hãy theo dõi các khía cạnh khác nhau của thời gian — event creation, ingestion, process và processing time. Pipeline của bạn nên xử lý dữ liệu theo batch hoặc stream một cách có thể dự đoán được. Sách đã thấy vô số ví dụ report và ML model được tạo từ dữ liệu cũ; trong một trường hợp cực đoan, lỗi của một pipeline ingestion **6 tháng** không được phát hiện (có thể đặt câu hỏi về giá trị thực tế của dữ liệu trong trường hợp đó, nhưng đó là chuyện khác). Điều này hoàn toàn tránh được nếu monitor đúng.

Nên monitor gì? Uptime, latency và khối lượng dữ liệu được xử lý là điểm khởi đầu tốt. Nếu một job ingestion thất bại, bạn sẽ phản ứng thế nào? Nhìn chung, hãy xây monitoring vào pipeline ngay từ đầu thay vì đợi tới lúc deploy.

Monitoring là then chốt, cũng như việc hiểu hành vi của các hệ upstream mà bạn phụ thuộc và cách chúng sinh dữ liệu. Cần biết số event được sinh ra trong mỗi khoảng thời gian bạn quan tâm (events/phút, events/giây…) và kích thước trung bình của mỗi event; pipeline phải xử lý được cả tần suất lẫn kích thước event đang ingest.

Điều này cũng áp cho dịch vụ bên thứ ba. Với những dịch vụ này, cái bạn được về hiệu quả vận hành tinh gọn (giảm nhân sự) được thay bằng các hệ thống bạn phụ thuộc nhưng nằm ngoài tầm kiểm soát. Nếu dùng dịch vụ bên thứ ba (cloud, dịch vụ data integration…), bạn sẽ được cảnh báo thế nào khi có outage? Kế hoạch phản ứng ra sao nếu một dịch vụ bạn phụ thuộc đột ngột ngừng hoạt động? Đáng buồn là không có kế hoạch phản ứng phổ quát cho lỗi bên thứ ba; nếu có thể failover sang server khác, ưu tiên ở zone hoặc region khác, thì nhất định nên dựng.

Nếu quy trình ingestion do bạn tự xây, bạn có testing và deployment automation đúng để đảm bảo code chạy đúng trên production không? Và nếu code có bug hoặc thất bại, bạn có thể rollback về phiên bản chạy được không?

## Data-quality tests   ^[fundamentals-of-data-engineering#s500]

Sách hay gọi dữ liệu là "sát thủ thầm lặng". Nếu dữ liệu chất lượng, hợp lệ là nền tảng thành công của doanh nghiệp ngày nay thì dùng dữ liệu xấu để ra quyết định còn tệ hơn nhiều so với không có dữ liệu. Dữ liệu xấu đã gây thiệt hại không kể xiết cho doanh nghiệp; những thảm hoạ dữ liệu này đôi khi được gọi là *datastrophes*.

Dữ liệu có tính entropy: nó thường thay đổi theo cách không mong đợi mà không báo trước. Một khác biệt cố hữu giữa DevOps và DataOps là ta chỉ kỳ vọng software regression khi deploy thay đổi, trong khi dữ liệu thường có regression độc lập vì các sự kiện ngoài tầm kiểm soát.

Kỹ sư DevOps thường phát hiện vấn đề bằng điều kiện nhị phân: tỉ lệ request thất bại có vượt ngưỡng nào đó không? Response latency thì sao? Trong không gian dữ liệu, regression thường biểu hiện thành những méo mó thống kê tinh vi: thay đổi trong thống kê search term là do hành vi khách hàng, do đợt bot traffic lọt lưới, hay do một công cụ test site được triển khai ở bộ phận khác của công ty?

Như lỗi hệ thống trong DevOps, một số regression dữ liệu hiện ra ngay. Ví dụ đầu những năm 2000, Google cung cấp search term cho website khi người dùng tới từ tìm kiếm; năm 2011, Google bắt đầu giữ lại thông tin này trong một số trường hợp để bảo vệ quyền riêng tư người dùng tốt hơn, và analyst nhanh chóng thấy "not provided" nổi lên đầu report của mình.

Những regression dữ liệu thật sự nguy hiểm là loại thầm lặng, có thể đến từ bên trong hoặc bên ngoài doanh nghiệp: application developer có thể đổi ý nghĩa một field database mà không trao đổi đầy đủ với team dữ liệu; thay đổi dữ liệu từ nguồn bên thứ ba có thể đi qua mà không ai biết. Trong trường hợp tốt nhất, report gãy theo cách rõ ràng; thường thì business metric bị méo mà người ra quyết định không hề hay.

Khi có thể, hãy làm việc với software engineer để sửa vấn đề chất lượng dữ liệu tại nguồn. Đáng ngạc nhiên là rất nhiều vấn đề chất lượng dữ liệu có thể xử lý bằng cách tôn trọng các best practice cơ bản của software engineering: log để ghi lại lịch sử thay đổi dữ liệu, các check (null…), và exception handling (try, catch…).

Công cụ test dữ liệu truyền thống thường được xây trên logic nhị phân đơn giản: có null xuất hiện ở field không cho null không? Có item mới, không mong đợi xuất hiện trong một cột categorical không? Statistical data testing là một lĩnh vực mới, nhưng nhiều khả năng sẽ tăng trưởng mạnh trong 5 năm tới.

## Orchestration và software engineering   ^[fundamentals-of-data-engineering#s501-s502]

**Orchestration**: ingestion thường nằm ở đầu một data graph lớn và phức tạp; vì ingestion là giai đoạn đầu của data engineering lifecycle, dữ liệu đã ingest sẽ chảy vào nhiều bước xử lý nữa, và dữ liệu từ nhiều nguồn sẽ trộn lẫn theo những cách phức tạp. Như đã nhấn mạnh xuyên sách, orchestration là quá trình then chốt để điều phối các bước này.

Các tổ chức ở giai đoạn đầu của độ trưởng thành dữ liệu có thể chọn triển khai ingestion như những cron job đơn giản. Tuy nhiên cần nhận ra cách này giòn và có thể làm chậm tốc độ triển khai và phát triển data engineering.

Khi độ phức tạp của pipeline tăng, orchestration thật là cần thiết. "Orchestration thật" nghĩa là một hệ thống có khả năng lập lịch **cả task graph** thay vì từng task riêng lẻ: orchestration có thể khởi động mỗi task ingestion đúng thời điểm đã lịch; các bước xử lý và transform downstream bắt đầu khi task ingestion xong; xa hơn nữa, các bước xử lý dẫn tới những bước xử lý tiếp theo.

**Software engineering**: giai đoạn ingestion của data engineering lifecycle nặng về kỹ thuật. Giai đoạn này nằm ở rìa domain data engineering và thường giao tiếp với hệ thống bên ngoài, nơi software engineer và data engineer phải xây nhiều "plumbing" custom.

Phía sau, ingestion cực kỳ phức tạp: thường có team vận hành framework open source như Kafka hay Pulsar, hoặc một số công ty công nghệ lớn nhất chạy giải pháp ingestion tự fork hoặc tự xây. Như đã bàn trong chương, managed data connector đã đơn giản hoá quá trình ingestion, ví dụ Fivetran, Matillion và Airbyte. Data engineer nên tận dụng công cụ tốt nhất có sẵn — chủ yếu là công cụ và dịch vụ managed làm hộ phần lớn việc nặng — và phát triển năng lực phát triển phần mềm cao ở những chỗ quan trọng. Dùng version control và quy trình code review đúng, cùng việc triển khai test phù hợp cho bất kỳ code liên quan ingestion, là đáng công.

Khi viết phần mềm, code cần được **decoupled**: tránh viết hệ monolithic phụ thuộc chặt vào hệ nguồn hoặc hệ đích.

## Kết luận chương   ^[fundamentals-of-data-engineering#s503]

Trong công việc data engineer, ingestion nhiều khả năng sẽ ngốn một phần lớn năng lượng và công sức của bạn. Về bản chất, ingestion là "plumbing" — nối ống này với ống khác, đảm bảo dữ liệu chảy ổn định và an toàn tới đích. Có lúc những chi tiết lắt nhắt của ingestion có cảm giác tẻ nhạt, nhưng các ứng dụng dữ liệu thú vị (analytics, ML) không thể có nếu thiếu nó.

Như đã nhấn mạnh, chúng ta cũng đang ở giữa một cuộc chuyển dịch lớn, từ pipeline dữ liệu batch sang streaming. Đây là cơ hội để data engineer khám phá những ứng dụng thú vị của streaming data, truyền đạt chúng cho business và triển khai các công nghệ mới hấp dẫn.

## Liên kết
- [[#Kết nối database trực tiếp (ODBC/JDBC)]] **CONTRASTS_WITH** → [[#Database file export và các vấn đề với file format]] — JDBC/ODBC gửi theo dòng, native file export ra Parquet/ORC/Avro bỏ qua chúng
- [[#Change Data Capture: batch và continuous]] **PREREQUISITE_OF** → [[#CDC, replication và cân nhắc chi phí]] — hiểu các dạng CDC trước khi so với replication
- [[#APIs]] **USES** → [[#Managed data connectors]] — nền tảng connector là một trong ba xu hướng giảm gánh nặng API
- [[#APIs]] **USES** → [[#Data sharing]] — data sharing là xu hướng thứ ba thay đổi việc trao đổi qua API
- [[#Webhooks]] **USES** → [[#Message queue và event-streaming platform]] — kiến trúc webhook dùng Kinesis để lưu và buffer message
- [[#Shell, SSH, SFTP và SCP]] **CONTRASTS_WITH** → [[#Object storage và EDI]] — SFTP/SCP là kênh cũ, object storage được coi là cách trao đổi file an toàn nhất
- [[#Database file export và các vấn đề với file format]] **USES** → [[#CDC, replication và cân nhắc chi phí]] — read replica giảm tải khi export
- [[#Undercurrents: security, data management và schema changes]] **USES** → [[#Orchestration và software engineering]] — dùng orchestration (Airflow) cho các bảng development theo kiểu Git
- [[#DataOps: monitoring ingestion]] **PREREQUISITE_OF** → [[#Data-quality tests]] — monitoring pipeline đi trước kiểm thử chất lượng dữ liệu
- [[#Người làm việc cùng: upstream và downstream]] **EXPLAINS** → [[#Data-quality tests]] — làm việc với software engineer để sửa lỗi chất lượng tại nguồn

## Key Takeaways
- JDBC/ODBC vẫn phổ biến nhưng đang già; kết hợp với object storage và orchestration, hoặc dùng native file export.
- Batch CDC theo `updated_at` mất các thay đổi trung gian; continuous CDC (log-based, managed) giữ toàn bộ lịch sử; CDC tốn tài nguyên DB nguồn.
- Ưu tiên managed connector, data sharing, object storage; dành công sức custom cho chỗ thật sự cần.
- CSV dễ lỗi; ưu tiên Parquet/Avro/Arrow/ORC/JSON khi nguồn hỗ trợ.
- Transfer appliance cho migration một lần từ ~100 TB; webhook và web scraping cần thiết kế cẩn thận (kiến trúc, pháp lý).
- Giao tiếp với upstream và downstream; monitoring, data-quality test, orchestration thật và code decoupled là nền tảng cho ingestion tin cậy.
- Không thu thập dữ liệu nhạy cảm không cần; touchless production và broken-glass cho truy cập production.

## Liên quan
- [[ingestion-considerations]] — phần đầu Chương 7: định nghĩa, cân nhắc kỹ thuật, batch/stream
- [[source-systems-main-ideas]] — database log (nền của log-based CDC) và schema insert-only được giới thiệu ở Chương 5
- [[source-systems-practical-details]] — API, webhook, data sharing, message queue và event-streaming platform ở Chương 5
- [[storage-raw-ingredients-and-systems]] — object storage được bàn kỹ ở Chương 6
- [[storage-abstractions-and-trends]] — data sharing ở Chương 6
- [[transformations]] — ETL/ELT và data integration chi tiết ở Chương 8
- [[serialization-compression-network]] — file format và serialization chi tiết ở Appendix A

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 7
