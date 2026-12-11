---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s271-s295]
updated: 2026-12-11
---

# Source systems: các ý tưởng chính về sinh dữ liệu

Chương 5 mở đầu giai đoạn đầu tiên của data engineering lifecycle: dữ liệu được sinh ra trong source systems. Bài này gom các ý tưởng nền tảng về cách dữ liệu được tạo ra (file, API, OLTP/OLAP, CDC, log, CRUD, insert-only, message/stream) và các loại thời gian cần ghi lại khi ingest. Chi tiết thực hành về database, API, message queue và undercurrents nằm ở [[source-systems-practical-details]].

## Vai trò của source systems trong lifecycle   ^[fundamentals-of-data-engineering#s271]

Đây là chặng đầu tiên của data engineering lifecycle: dữ liệu được sinh ra trong source systems. Nhắc lại định nghĩa công việc của data engineer — lấy dữ liệu từ source system, làm gì đó với nó, và làm cho nó hữu ích ở các use case downstream khi serving. Nhưng trước khi lấy được raw data, có một điều kiện tiên quyết: phải hiểu **dữ liệu tồn tại ở đâu, nó được sinh ra thế nào, và nó có đặc điểm cùng những "quirks" gì**.

Chương bàn một số pattern vận hành phổ biến của source system và các loại source system quan trọng. Có rất nhiều hệ sinh dữ liệu ngoài kia và chương không liệt kê hết; nó xem xét loại dữ liệu các hệ này tạo ra, những điều cần cân nhắc khi làm việc với chúng, và cách các **undercurrent** của data engineering áp dụng vào chặng đầu tiên này (Figure 5-1 của sách: source systems sinh dữ liệu cho phần còn lại của lifecycle).

Một dự báo của tác giả: khi dữ liệu nở rộ, đặc biệt với sự gia tăng của **data sharing**, vai trò của data engineer sẽ dịch chuyển mạnh sang việc **hiểu sự tương tác giữa nguồn và đích**. Những việc "plumbing" cơ bản — chuyển dữ liệu từ A sang B — sẽ đơn giản đi rất nhiều. Ngược lại, việc hiểu **bản chất dữ liệu lúc nó được tạo ra trong source system** vẫn sẽ luôn then chốt.

## Dữ liệu được tạo ra thế nào: analog và digital   ^[fundamentals-of-data-engineering#s272]

Khi tìm hiểu các pattern vận hành bên dưới của những hệ sinh dữ liệu, cần nắm một điều căn bản: dữ liệu được tạo ra như thế nào. **Dữ liệu** ở đây được hiểu là một tập hợp facts và figures chưa được tổ chức, chưa có ngữ cảnh. Nó có thể ra đời theo nhiều cách, cả analog lẫn digital.

**Analog data** được tạo ra trong thế giới thực: lời nói, ngôn ngữ ký hiệu, viết trên giấy, chơi một nhạc cụ. Dữ liệu analog thường **thoáng qua** — thử nghĩ xem bạn đã bao nhiêu lần có một cuộc trò chuyện bằng lời mà nội dung của nó tan biến vào hư không ngay khi cuộc nói chuyện kết thúc.

**Digital data** thì hoặc được tạo bằng cách **chuyển analog sang dạng số**, hoặc là **sản phẩm tự nhiên của một hệ thống số**. Ví dụ chuyển analog sang digital: app nhắn tin trên điện thoại chuyển lời nói analog thành text số. Ví dụ dữ liệu số sinh tự nhiên: một giao dịch thẻ tín dụng trên nền tảng ecommerce — khách đặt hàng, giao dịch được charge vào thẻ, và thông tin giao dịch được lưu vào nhiều database khác nhau.

Chương dùng vài ví dụ quen thuộc như dữ liệu sinh ra khi tương tác với website hay mobile application, nhưng sự thật là **dữ liệu ở khắp nơi quanh ta**: thu thập từ thiết bị IoT, máy quẹt thẻ, cảm biến kính thiên văn, giao dịch chứng khoán, v.v.

Lời khuyên đi kèm: hãy làm quen với source system của mình và cách nó sinh dữ liệu. Bỏ công **đọc tài liệu của source system**, hiểu các pattern và quirks của nó. Nếu source system là một RDBMS, hãy học cách nó vận hành — cách write, commit, query — học tới lui những điểm có thể ảnh hưởng tới khả năng ingest dữ liệu từ nó.

## Files và unstructured data   ^[fundamentals-of-data-engineering#s273-s274]

Source system sinh dữ liệu theo nhiều cách; phần "main ideas" điểm qua những ý tưởng gặp thường xuyên khi làm việc với chúng.

**File** là một chuỗi byte, thường được lưu trên đĩa. Ứng dụng hay ghi dữ liệu ra file: file có thể chứa tham số cục bộ, event, log, ảnh và audio. Ngoài ra, file còn là **phương tiện trao đổi dữ liệu phổ quát**. Dù data engineer mong có thể lấy dữ liệu bằng lập trình, phần lớn thế giới vẫn gửi và nhận file: ví dụ lấy dữ liệu từ một cơ quan nhà nước thì rất có thể bạn sẽ tải dữ liệu về dưới dạng file Excel hoặc CSV, hoặc nhận file qua email.

Các loại định dạng file nguồn chính mà data engineer gặp — file sinh ra thủ công hoặc là output của một tiến trình trong source system — là Excel, CSV, TXT, JSON và XML. Những file này có quirks riêng và có thể ở ba mức cấu trúc khác nhau:

| Mức cấu trúc | Định dạng |
| --- | --- |
| Structured | Excel, CSV |
| Semistructured | JSON, XML, CSV |
| Unstructured | TXT, CSV |

Dù data engineer sẽ dùng rất nhiều một số định dạng khác như Parquet, ORC và Avro, chúng được bàn ở phần sau; ở đây chương dành sự chú ý cho file của source system. Chi tiết kỹ thuật về file nằm ở Chương 6.

## APIs   ^[fundamentals-of-data-engineering#s275]

**Application programming interfaces** (APIs) là cách chuẩn để trao đổi dữ liệu giữa các hệ thống. Về lý thuyết, API làm đơn giản hóa việc ingest dữ liệu cho data engineer. Nhưng trên thực tế, nhiều API vẫn phơi ra cho engineer một khối độ phức tạp dữ liệu đáng kể để quản lý. Kể cả khi các dịch vụ, framework và dịch vụ tự động hóa việc ingest dữ liệu qua API ngày càng nhiều, data engineer vẫn thường phải đầu tư rất nhiều công sức để **duy trì các kết nối API tự viết**. API được bàn kỹ hơn ở phần sau của chương.

## Application databases (OLTP)   ^[fundamentals-of-data-engineering#s276]

**Application database** lưu **state của một ứng dụng**. Ví dụ chuẩn là database lưu số dư tài khoản ngân hàng: khi khách hàng giao dịch và thanh toán, ứng dụng cập nhật số dư tài khoản.

Thông thường application database là một hệ **online transaction processing** (OLTP) — database đọc và ghi từng record dữ liệu với tốc độ cao. OLTP hay được gọi là **transactional database**, nhưng gọi vậy **không nhất thiết** có nghĩa hệ đó hỗ trợ **atomic transactions**.

Nói chung, database OLTP hỗ trợ **low latency** và **high concurrency**. Một RDBMS có thể select hoặc update một row trong **dưới 1 mili-giây** (chưa tính network latency) và xử lý **hàng nghìn reads và writes mỗi giây**. Một cluster document database có thể đạt tốc độ commit document còn cao hơn, nhưng phải đánh đổi bằng khả năng **mất nhất quán**. Một số graph database cũng xử lý được các use case transactional.

Về bản chất, database OLTP **hợp làm backend ứng dụng** khi hàng nghìn tới hàng triệu người dùng có thể tương tác với ứng dụng cùng lúc, cập nhật và ghi dữ liệu đồng thời. Ngược lại, OLTP **kém phù hợp** với những use case phân tích quy mô lớn, nơi một query đơn lẻ phải quét một khối dữ liệu khổng lồ.

## ACID và atomic transactions   ^[fundamentals-of-data-engineering#s277-s278]

Hỗ trợ atomic transaction là một trong bộ đặc tính database quan trọng gộp chung dưới tên **ACID** — viết tắt của *atomicity, consistency, isolation, durability*:

| Tính chất | Ý nghĩa theo sách |
| --- | --- |
| Atomicity | Nhiều thay đổi được commit như một đơn vị |
| Consistency | Mọi lần đọc database trả về phiên bản ghi cuối cùng của item được đọc |
| Isolation | Nếu hai update đang chạy đồng thời trên cùng một thứ, trạng thái cuối của database khớp với việc chạy tuần tự các update đó theo thứ tự chúng được gửi |
| Durability | Dữ liệu đã commit không bao giờ mất, kể cả khi mất điện |

Lưu ý quan trọng: **ACID không bắt buộc** để làm backend ứng dụng, và **nới lỏng** các ràng buộc này có thể là một lợi ích đáng kể cho hiệu năng và khả năng scale. Nhưng ACID đảm bảo database giữ một **bức tranh nhất quán về thế giới**, điều này làm đơn giản đi rất nhiều công việc của app developer.

Mọi engineer — data hay không — đều phải hiểu làm việc **có và không có** ACID. Ví dụ, để cải thiện hiệu năng, một số distributed database dùng các ràng buộc nhất quán nới lỏng như **eventual consistency**. Hiểu consistency model mình đang làm việc cùng giúp tránh được những thảm họa.

**Atomic transaction** là một tập nhiều thay đổi được commit như một đơn vị. Ví dụ trong Figure 5-2 của sách: một ứng dụng ngân hàng truyền thống chạy trên RDBMS thực thi một câu SQL kiểm tra hai số dư tài khoản — một ở Account A (nguồn) và một ở Account B (đích). Tiền được chuyển từ A sang B nếu A có đủ tiền. Toàn bộ giao dịch phải chạy với việc cập nhật **cả hai** số dư, hoặc **thất bại mà không cập nhật số dư nào**. Nói cách khác, toàn bộ thao tác phải xảy ra như một **transaction**.

## OLTP và analytics: data application   ^[fundamentals-of-data-engineering#s279]

Các công ty nhỏ thường chạy analytics **trực tiếp trên OLTP**. Pattern này hiệu quả trong ngắn hạn nhưng cuối cùng **không scale được**: đến một lúc nào đó, chạy các query analytics trên OLTP sẽ vấp phải vấn đề hiệu năng do giới hạn cấu trúc của OLTP hoặc do **tranh chấp tài nguyên** với các workload giao dịch đang cạnh tranh. Data engineer phải hiểu nội tại của OLTP và backend ứng dụng để thiết lập tích hợp phù hợp với hệ analytics mà **không làm giảm hiệu năng** của ứng dụng production.

Khi các công ty cung cấp ngày càng nhiều năng lực analytics trong ứng dụng SaaS, nhu cầu về khả năng **hybrid** — cập nhật nhanh kết hợp với analytics — tạo ra thách thức mới cho data engineer. Sách dùng thuật ngữ **data application** để chỉ những ứng dụng lai giữa workload transactional và analytics.

## OLAP   ^[fundamentals-of-data-engineering#s280]

Ngược với OLTP, hệ **online analytical processing** (OLAP) được xây để chạy các query analytics lớn và thường **kém hiệu quả** khi phải lookup từng record riêng lẻ. Ví dụ, các column database hiện đại được tối ưu để **quét khối lượng lớn dữ liệu**, bỏ index để tăng khả năng scale và tốc độ scan. Mỗi query thường phải quét một **block dữ liệu tối thiểu, thường từ 100 MB trở lên**. Thử lookup hàng nghìn item riêng lẻ mỗi giây trên một hệ như vậy sẽ làm nó **sụp**, trừ khi nó được kết hợp với một lớp caching thiết kế riêng cho use case đó.

Cần rõ một quy ước: sách dùng chữ **OLAP** để chỉ **mọi hệ database hỗ trợ query analytics tương tác quy mô lớn**, không giới hạn ở những hệ hỗ trợ OLAP cube (mảng đa chiều của dữ liệu). Phần **online** trong OLAP ngụ ý hệ **luôn lắng nghe query đến**, khiến OLAP phù hợp cho analytics tương tác.

Dù chương này bàn source systems, OLAP thường là hệ lưu trữ và query **cho** analytics. Vậy tại sao lại nói về OLAP trong chương source systems? Vì trong thực tế, engineer thường phải **đọc dữ liệu từ một OLAP system**. Ví dụ data warehouse có thể cấp dữ liệu dùng để **train ML model**; hoặc một OLAP system có thể phục vụ workflow **reverse ETL**, trong đó dữ liệu dẫn xuất trong hệ analytics được gửi ngược về source system — như CRM, nền tảng SaaS hoặc ứng dụng giao dịch.

## Change Data Capture (CDC)   ^[fundamentals-of-data-engineering#s281]

**Change data capture** (CDC) là phương pháp trích xuất **từng change event** (insert, update, delete) xảy ra trong một database. CDC thường được dùng để **replicate giữa các database gần real time**, hoặc tạo một **event stream** cho xử lý downstream.

CDC được xử lý khác nhau tùy công nghệ database. Database quan hệ thường sinh ra một **event log lưu ngay trên database server**, có thể xử lý để tạo thành stream (xem phần "Database Logs"). Nhiều cloud NoSQL database thì có thể **gửi log hoặc event stream tới một nơi lưu trữ đích**.

## Logs: nguồn và nội dung tối thiểu   ^[fundamentals-of-data-engineering#s282-s284]

**Log** ghi lại thông tin về những event xảy ra trong hệ thống: ví dụ log ghi lưu lượng và pattern sử dụng trên một web server; hệ điều hành trên desktop (Windows, macOS, Linux) ghi event khi hệ khởi động và khi ứng dụng start hoặc crash. Log là một **nguồn dữ liệu giàu giá trị**, có khả năng hữu ích cho phân tích downstream, ML và automation.

Vài nguồn log quen thuộc:

- Operating systems
- Applications
- Servers
- Containers
- Networks
- IoT devices

Mọi log đều theo dõi **event và metadata của event**. Ở mức tối thiểu, một log phải ghi được **who, what và when**:

- **Who** — người, hệ thống hoặc service account gắn với event (ví dụ user agent của trình duyệt web hoặc một user ID).
- **What happened** — event và metadata liên quan.
- **When** — timestamp của event.

## Log encoding   ^[fundamentals-of-data-engineering#s285-s288]

Log được mã hóa theo vài cách:

| Kiểu | Đặc điểm |
| --- | --- |
| Binary-encoded | Mã hóa dữ liệu theo một định dạng tùy biến, gọn, để **tiết kiệm không gian và I/O nhanh**; database log là ví dụ chuẩn |
| Semistructured | Mã hóa thành text theo một định dạng serialization đối tượng (thường nhất là JSON); **machine-readable và portable**, nhưng **kém hiệu quả hơn nhiều** so với binary log; dù trên danh nghĩa là machine-readable, khai thác giá trị từ chúng thường cần **nhiều code tùy biến** |
| Plain-text (unstructured) | Về cơ bản lưu **console output** của phần mềm; vì vậy **không có chuẩn phổ dụng** nào; có thể cung cấp thông tin hữu ích cho data scientist và ML engineer, nhưng trích xuất thông tin hữu ích từ raw text có thể **phức tạp** |

**Binary-encoded log** dùng định dạng tùy biến gọn để tiết kiệm chỗ và I/O nhanh — database log (bàn ở phần sau) là ví dụ chuẩn. **Semistructured log** dễ đọc bằng máy và portable, nhưng kém hiệu quả hơn binary nhiều và vẫn thường cần code riêng để lấy ra giá trị. **Plain-text log** không có chuẩn chung vì chỉ là output console; giá trị phân tích có nhưng việc bóc tách từ raw text có thể rất phiền.

## Log resolution, log level và latency   ^[fundamentals-of-data-engineering#s289-s290]

Log được tạo ra ở nhiều **resolution** và **log level** khác nhau.

**Log resolution** nói về **lượng dữ liệu event được ghi lại trong log**. Ví dụ database log ghi đủ thông tin từ các event database để cho phép **tái dựng trạng thái database tại bất kỳ thời điểm nào**. Ở chiều ngược lại, ghi lại **mọi** thay đổi dữ liệu trong log của một big data system thường **không thực tế**; thay vào đó, các log này có thể chỉ ghi nhận rằng một **loại commit event cụ thể đã xảy ra**.

**Log level** nói về **điều kiện cần để ghi một entry vào log**, cụ thể liên quan tới lỗi và debugging. Phần mềm thường cấu hình được để ghi mọi event, hoặc chỉ ghi lỗi, v.v.

**Log latency — batch hay real time.** Batch log thường được **ghi liên tục ra một file**. Với ứng dụng real-time, từng entry log có thể được ghi vào một **hệ messaging như Kafka hoặc Pulsar**.

## Database logs (write-ahead log)   ^[fundamentals-of-data-engineering#s291]

**Database log** quan trọng tới mức cần được bàn chi tiết hơn. Write-ahead log — thường là **file binary lưu theo một định dạng riêng của database** — đóng vai trò then chốt trong các **đảm bảo (guarantees) và khả năng phục hồi** của database.

Cách nó hoạt động: database server nhận các yêu cầu write và update lên một bảng (Figure 5-3 của sách), và **ghi từng operation vào log trước khi xác nhận** yêu cầu. Việc xác nhận đi kèm một **cam kết gắn với log**: kể cả khi server hỏng, nó có thể **khôi phục trạng thái khi khởi động lại bằng cách hoàn tất phần việc còn dang dở từ log**.

Database log cực kỳ hữu ích trong data engineering, đặc biệt cho **CDC để sinh event stream từ các thay đổi database**.

## CRUD   ^[fundamentals-of-data-engineering#s292]

**CRUD** — viết tắt của *create, read, update, delete* — là một pattern transactional dùng phổ biến trong lập trình, đại diện cho **bốn thao tác cơ bản của persistent storage**. CRUD là pattern phổ biến nhất để lưu **application state** trong database. Một nguyên tắc cơ bản của CRUD: dữ liệu phải được **tạo trước khi dùng**; sau khi tạo, dữ liệu có thể được **đọc và cập nhật**; cuối cùng dữ liệu có thể cần bị **huỷ**. CRUD đảm bảo bốn thao tác này sẽ xảy ra trên dữ liệu, bất kể nó được lưu ở đâu.

CRUD được dùng rộng rãi trong phần mềm, và bạn sẽ thường thấy nó trong **API và database**. Ví dụ một web application dùng CRUD rất nhiều cho các **RESTful HTTP request** và cho việc lưu/đọc dữ liệu từ database.

Với bất kỳ database nào, ta có thể dùng **snapshot-based extraction** để lấy dữ liệu từ database nơi ứng dụng áp dụng CRUD. Ở hướng khác, **event extraction bằng CDC** cho ta **lịch sử đầy đủ các thao tác** và có khả năng cho analytics **gần real time**.

## Insert-only   ^[fundamentals-of-data-engineering#s293]

**Insert-only pattern** giữ lịch sử **ngay trong bảng chứa dữ liệu**. Thay vì update record, người ta **chèn record mới** kèm một timestamp cho biết record được tạo khi nào (Table 5-1 của sách). Ví dụ với bảng địa chỉ khách hàng: theo CRUD, khách đổi địa chỉ thì đơn giản là update record; theo insert-only, một **record địa chỉ mới được chèn với cùng customer ID**. Muốn đọc địa chỉ hiện tại theo customer ID, ta tìm **record mới nhất** dưới ID đó.

Bảng ví dụ của sách cho thấy insert-only sinh ra nhiều phiên bản của một record:

| Record ID | Value | Timestamp |
| --- | --- | --- |
| 1 | 40 | 2021-09-19T00:10:23+00:00 |
| 1 | 51 | 2021-09-30T00:12:00+00:00 |

Theo một nghĩa nào đó, insert-only **duy trì một database log ngay trong bảng**, khiến nó đặc biệt hữu ích nếu ứng dụng cần truy cập lịch sử. Ví dụ pattern này sẽ hợp với một ứng dụng ngân hàng thiết kế để hiển thị **lịch sử địa chỉ** của khách hàng.

Một pattern **insert-only ETL** riêng thường được dùng với các bảng ứng dụng CRUD thông thường: trong pattern này, data pipeline **chèn một record mới vào bảng analytics đích mỗi khi có update xảy ra** ở bảng CRUD.

Insert-only có vài nhược điểm:

1. **Bảng có thể phình rất lớn**, đặc biệt nếu dữ liệu thay đổi thường xuyên, vì mỗi thay đổi đều được chèn vào bảng. Đôi khi record được **purge** dựa trên ngày "sunset" của record hoặc một **số lượng version tối đa** cần giữ, để bảng có kích thước hợp lý.
2. **Lookup record tốn thêm chi phí**: tìm trạng thái hiện tại nghĩa là phải chạy `MAX(created_timestamp)`. Nếu có hàng trăm hay hàng nghìn record dưới một ID, thao tác lookup này **đắt** để chạy.

## Messages và streams   ^[fundamentals-of-data-engineering#s294]

Liên quan tới **event-driven architecture**, có hai thuật ngữ hay được dùng lẫn cho nhau là **message queue** và **streaming platform**, nhưng giữa chúng có một khác biệt tinh tế mà quan trọng. Định nghĩa và so sánh hai thuật ngữ này đáng làm vì chúng bao trùm nhiều ý tưởng lớn về source systems, cũng như các thực hành và công nghệ trải khắp data engineering lifecycle.

**Message** là raw data được truyền giữa hai hay nhiều hệ thống (Figure 5-4 của sách). Ví dụ có System 1 và System 2, System 1 gửi message cho System 2; hai hệ này có thể là các microservice khác nhau, hoặc một server gửi message tới một serverless function. Message thường được gửi qua một **message queue** từ **publisher** tới **consumer**, và một khi đã được giao, nó **bị xóa khỏi queue**.

Message là những **tín hiệu rời rạc, đơn lẻ** trong một hệ event-driven. Ví dụ: một thiết bị IoT gửi message chứa nhiệt độ đọc được mới nhất vào message queue; message này được một service ingest và quyết định có nên bật hay tắt lò sưởi; service đó gửi message cho bộ điều khiển lò sưởi để thực hiện hành động; khi message đã được nhận và hành động đã xong, message **bị xóa khỏi message queue**.

Ngược lại, **stream** là một **append-only log của các event record**. Stream được ingest và lưu trong các **event-streaming platform**. Khi event xảy ra, chúng được **tích lũy theo một chuỗi có thứ tự** (Figure 5-5 của sách); thứ tự có thể do timestamp hoặc một ID quyết định. (Lưu ý: event **không phải lúc nào cũng đến đúng thứ tự** do những tinh tế của hệ phân tán.)

Bạn dùng stream khi **quan tâm tới điều gì đã xảy ra qua nhiều event**. Nhờ bản chất append-only, record trong stream được **lưu qua một cửa sổ retention dài** — thường hàng tuần hoặc hàng tháng — cho phép các thao tác phức tạp trên record như **aggregation trên nhiều record**, hoặc khả năng **rewind về một thời điểm** trong stream.

Đáng lưu ý: các hệ xử lý stream **cũng xử lý được message**, và streaming platform thường được dùng để **truyền message**. Ta hay tích lũy message thành stream khi muốn làm **message analytics**: trong ví dụ IoT, các reading nhiệt độ dùng để bật/tắt lò sưởi cũng có thể được phân tích sau đó để xác định xu hướng và thống kê nhiệt độ.

## Các loại thời gian   ^[fundamentals-of-data-engineering#s295]

Thời gian là một cân nhắc thiết yếu với mọi việc ingest dữ liệu, nhưng nó trở nên **tinh tế và quan trọng hơn nhiều** trong bối cảnh streaming, nơi ta nhìn dữ liệu như một dòng liên tục và mong tiêu thụ nó ngay sau khi được sinh ra. Các loại thời gian chính gặp khi ingest dữ liệu: lúc event được sinh ra, lúc nó được ingest và xử lý, và việc xử lý mất bao lâu (Figure 5-6 của sách):

| Loại | Định nghĩa |
| --- | --- |
| Event time | Lúc một event được sinh ra trong source system, gồm timestamp của chính event gốc; sau khi event được tạo sẽ có một **độ trễ không xác định trước** cho tới khi nó được ingest và xử lý downstream |
| Ingestion time | Lúc một event được ingest từ source system vào message queue, cache, memory, object storage, database hoặc bất kỳ nơi nào khác lưu dữ liệu |
| Process time | Xảy ra **sau ingestion**, khi dữ liệu được xử lý (thường là một transformation) |
| Processing time | Dữ liệu **mất bao lâu** để xử lý, đo bằng giây, phút, giờ, v.v. |

Sau khi được tạo, dữ liệu được ingest ở đâu đó. Sau ingestion, dữ liệu có thể được xử lý **ngay lập tức**, hoặc trong vòng **vài phút, vài giờ, vài ngày**, hoặc đơn giản là **tồn tại trong storage vô thời hạn**.

Lời khuyên: hãy **ghi lại các loại thời gian này**, tốt nhất là theo cách **tự động**. Thiết lập **monitoring dọc theo data workflow** để bắt được khi event xảy ra, khi nó được ingest và xử lý, và mất bao lâu để xử lý. Luôn gắn timestamp cho **từng giai đoạn** mà một event đi qua: ghi log event khi chúng xảy ra và ở mỗi mốc thời gian — khi được tạo, khi được ingest, khi được xử lý. Dùng các timestamp log này để **theo dõi chính xác** dòng di chuyển của dữ liệu qua data pipeline.

## Liên kết
- [[#ACID và atomic transactions]] **DETAILS** → [[#Application databases (OLTP)]] — OLTP được gọi là transactional nhưng không chắc hỗ trợ atomic transaction
- [[#OLTP và analytics: data application]] **CONTRASTS_WITH** → [[#OLAP]] — OLTP không scale cho analytics, OLAP kém ở lookup từng record
- [[#Change Data Capture (CDC)]] **USES** → [[#Database logs (write-ahead log)]] — RDBMS sinh event log để tạo stream cho CDC
- [[#Log encoding]] **DETAILS** → [[#Logs: nguồn và nội dung tối thiểu]] — các cách mã hóa log
- [[#Log resolution, log level và latency]] **DETAILS** → [[#Logs: nguồn và nội dung tối thiểu]] — mức chi tiết, điều kiện ghi và độ trễ của log
- [[#Database logs (write-ahead log)]] **EXAMPLE_OF** → [[#Log encoding]] — database log là ví dụ chuẩn của binary-encoded log
- [[#Insert-only]] **CONTRASTS_WITH** → [[#CRUD]] — chèn version mới thay vì update record
- [[#CRUD]] **USES** → [[#Change Data Capture (CDC)]] — event extraction bằng CDC từ DB kiểu CRUD
- [[#Các loại thời gian]] **APPLIES_RULE** → [[#Messages và streams]] — thời gian đặc biệt quan trọng trong streaming

## Key Takeaways
- Hiểu cách source system sinh dữ liệu (đọc docs, quirks, cách write/commit) trước khi ingest.
- OLTP phục vụ app (low latency, high concurrency, thường ACID); OLAP phục vụ scan lớn; chạy analytics trên OLTP không scale.
- CDC dựa trên database log cho lịch sử thay đổi đầy đủ, gần real time; snapshot là lựa chọn còn lại.
- Insert-only giữ lịch sử trong bảng nhưng làm bảng phình và lookup đắt.
- Message: rời rạc, bị xóa sau khi giao; stream: append-only log, lưu lâu, có thể replay.
- Ghi event time, ingestion time, process time và processing time ở mọi bước.

## Liên quan
- [[source-systems-practical-details]] — cùng Chương 5: chi tiết database, API, message queue/event-streaming và undercurrents cho source systems
- [[storage-raw-ingredients-and-systems]] — sách chuyển chi tiết kỹ thuật về file và nơi lưu sau ingestion sang Chương 6

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 5
