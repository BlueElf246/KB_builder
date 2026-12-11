---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s391-s429]
updated: 2026-12-10
---

# Storage abstractions, xu hướng lớn và undercurrents của storage

Nửa sau Chương 6 bàn về những *storage abstraction* dựng trên storage systems — data warehouse, data lake, lakehouse, data platform, stream-to-batch — cùng các ý tưởng lớn phải cân nhắc khi thiết kế storage (data catalog, data sharing, schema, colocation hay separation of compute and storage, zero-copy cloning, vòng đời và retention của dữ liệu, single- vs multitenant), những người data engineer làm việc cùng, và các undercurrent áp lên storage. Xuyên suốt chương là một chủ đề: storage có mặt ở mọi stage của data engineering lifecycle nên quyết định về storage luôn là quyết định về kiến trúc, chi phí và cách tổ chức làm việc.

## Tiêu chí chọn storage abstraction   ^[fundamentals-of-data-engineering#s391-s393]

*Data engineering storage abstractions* là các pattern tổ chức và truy vấn dữ liệu nằm ở trung tâm data engineering lifecycle, được xây trên các data storage system đã bàn trước đó (sách tham chiếu Figure 6-3). Chương 3 đã giới thiệu nhiều abstraction trong số này và chương 6 quay lại chi tiết hơn. Những abstraction được bàn ở đây là loại phục vụ data science, analytics và reporting: **data warehouse, data lake, data lakehouse, data platform và data catalog**. Source system không nằm trong phạm vi phần này vì đã được bàn ở Chương 5.

Việc chọn storage abstraction rút lại thành vài cân nhắc then chốt:

| Cân nhắc | Câu hỏi phải trả lời |
| --- | --- |
| Purpose and use case (mục đích, use case) | Trước hết phải xác định mục đích lưu dữ liệu: dữ liệu được dùng để làm gì? |
| Update patterns (pattern cập nhật) | Abstraction này được tối ưu cho bulk update, streaming insert hay upsert? |
| Cost (chi phí) | Chi phí tài chính trực tiếp và gián tiếp là bao nhiêu? Time to value bao lâu? Opportunity cost là gì? |
| Separate storage and compute (tách storage khỏi compute) | Xu hướng là tách, nhưng hầu hết hệ thống lai giữa tách và colocate; điều này ảnh hưởng tới purpose, tốc độ và chi phí (sách dẫn "Separation of Compute from Storage", trang 220) |

Điều đáng biết: vì việc tách storage khỏi compute ngày càng phổ biến, ranh giới giữa OLAP database và data lake đang mờ dần. Các cloud data warehouse lớn và data lake lớn đang trên đường "va chạm" nhau; trong tương lai khác biệt giữa hai loại có thể chỉ còn ở cái tên, vì về chức năng và kỹ thuật chúng có thể rất giống nhau bên dưới.

## Data warehouse   ^[fundamentals-of-data-engineering#s394]

Data warehouse là một kiến trúc dữ liệu OLAP chuẩn. Như Chương 3 đã nói, thuật ngữ *data warehouse* chỉ ba thứ cùng lúc: một nền tảng công nghệ (ví dụ Google BigQuery và Teradata), một kiến trúc để tập trung dữ liệu, và một pattern tổ chức bên trong một công ty.

Nhìn theo xu hướng storage, ngành đã đi từ việc dựng data warehouse trên các database giao dịch thông thường, rồi trên các hệ MPP dạng hàng (row-based) như Teradata và IBM Netezza, rồi các hệ MPP dạng cột (columnar) như Vertica và Teradata Columnar, cho tới cloud data warehouse và data platform hiện nay (chi tiết về MPP nằm ở phần data warehousing của Chương 3).

Trên thực tế, cloud data warehouse thường được dùng để tổ chức dữ liệu thành một **data lake** — vùng lưu trữ cho lượng lớn dữ liệu thô chưa xử lý, đúng như khái niệm ban đầu của James Dixon. Cloud data warehouse xử lý được lượng lớn text thô và các document JSON phức tạp. Giới hạn là nó **không xử lý được dữ liệu thực sự unstructured** như ảnh, video hay audio — điều mà một data lake thực thụ làm được. Vì vậy cloud data warehouse có thể được ghép với object storage để tạo thành một giải pháp data lake hoàn chỉnh.

## Data lake   ^[fundamentals-of-data-engineering#s395]

*Data lake* ban đầu được hình dung như một kho khổng lồ giữ dữ liệu ở dạng thô, chưa xử lý. Thời đầu, data lake được dựng chủ yếu trên các hệ Hadoop, nơi storage rẻ cho phép giữ lượng dữ liệu khổng lồ mà không phải chịu chi phí overhead của một hệ MPP độc quyền.

Năm năm gần đây có hai phát triển lớn trong quá trình tiến hóa của storage ở data lake. Thứ nhất là một cuộc di chuyển lớn sang **tách compute khỏi storage**: trên thực tế là rời Hadoop để dùng cloud object storage cho việc lưu giữ dữ liệu dài hạn. Thứ hai, data engineer nhận ra rằng nhiều chức năng của hệ MPP — quản lý schema; khả năng update, merge và delete — từng bị gạt đi trong cơn sốt đổ về data lake, hóa ra lại cực kỳ hữu ích. Chính nhận ra này dẫn tới khái niệm **data lakehouse**.

## Data lakehouse   ^[fundamentals-of-data-engineering#s396]

*Data lakehouse* là một kiến trúc kết hợp các khía cạnh của data warehouse và data lake. Theo cách hiểu phổ biến, lakehouse lưu dữ liệu trên object storage giống như lake. Nhưng nó thêm vào đó những tính năng giúp việc quản lý dữ liệu gọn gàng và tạo trải nghiệm kỹ thuật giống data warehouse: hỗ trợ table và schema mạnh, cùng các tính năng quản lý incremental update và delete. Lakehouse thường cũng hỗ trợ **table history và rollback**, làm được bằng cách giữ lại các version cũ của file và metadata.

Về bản chất, một hệ lakehouse là **một lớp metadata và quản lý file** được triển khai cùng các công cụ quản lý và transformation dữ liệu. Databricks đã quảng bá mạnh khái niệm này với Delta Lake, một hệ quản lý storage mã nguồn mở.

Sách cũng lưu ý kiến trúc data lakehouse giống kiến trúc mà các data platform thương mại dùng, gồm cả BigQuery và Snowflake: các hệ này cũng lưu dữ liệu trên object storage và cung cấp quản lý metadata tự động, table history và khả năng update/delete — chỉ khác là toàn bộ độ phức tạp khi quản lý file và storage bên dưới được giấu hoàn toàn khỏi người dùng.

Ưu điểm then chốt của data lakehouse so với các công cụ độc quyền là **interoperability** (khả năng tương tác). Trao đổi dữ liệu giữa các công cụ dễ hơn nhiều khi dữ liệu nằm ở một open file format; còn reserialize dữ liệu từ format database độc quyền thì phát sinh overhead về xử lý, thời gian và chi phí. Trong kiến trúc lakehouse, nhiều công cụ khác nhau có thể nối vào lớp metadata và đọc trực tiếp dữ liệu từ object storage.

Cần nhấn mạnh: phần lớn dữ liệu trong lakehouse có thể **không** bị áp một cấu trúc bảng. Ta áp các tính năng kiểu data warehouse ở đúng nơi cần, còn dữ liệu khác vẫn để ở dạng thô hoặc thậm chí unstructured.

Công nghệ lakehouse đang tiến hóa rất nhanh. Nhiều đối thủ mới của Delta Lake đã xuất hiện, trong đó có Apache Hudi và Apache Iceberg (xem thêm Appendix A).

## Data platforms   ^[fundamentals-of-data-engineering#s397]

Ngày càng nhiều vendor gọi sản phẩm của mình là *data platform*. Các vendor này đã tạo ra hệ sinh thái công cụ tương tác được với nhau và tích hợp chặt vào lớp storage lõi. Khi đánh giá một platform, data engineer phải chắc chắn bộ công cụ nó cung cấp đáp ứng nhu cầu của mình. Những công cụ không do platform cung cấp trực tiếp vẫn có thể tương tác được, nhưng phải trả thêm overhead dữ liệu cho việc trao đổi qua lại. Các platform cũng nhấn mạnh tích hợp chặt với object storage cho các use case unstructured, như đã nói ở phần cloud data warehouse.

Ở thời điểm này, khái niệm data platform thành thật mà nói vẫn chưa được định hình đầy đủ. Tuy vậy, cuộc đua đang diễn ra để tạo ra một "walled garden" (khu vườn có tường bao) gồm các công cụ dữ liệu: vừa đơn giản hóa công việc của data engineering, vừa tạo ra vendor lock-in đáng kể.

## Stream-to-batch storage architecture   ^[fundamentals-of-data-engineering#s398]

Kiến trúc storage stream-to-batch có nhiều nét giống Lambda architecture, dù một số người có thể tranh luận về các chi tiết kỹ thuật. Về cơ bản, dữ liệu chảy qua một topic trong hệ thống streaming storage được ghi ra cho nhiều consumer. Một số consumer có thể là hệ xử lý real-time, sinh ra các thống kê trên stream. Ngoài ra còn có một consumer kiểu batch storage ghi dữ liệu để lưu giữ dài hạn và phục vụ các query batch.

Consumer batch đó có thể là AWS Kinesis Firehose, công cụ có khả năng sinh ra các object S3 theo những trigger cấu hình được (ví dụ theo thời gian và theo kích thước batch). Các hệ như BigQuery thì ingest dữ liệu streaming vào một **streaming buffer**; buffer này được tự động reserialize sang columnar object storage. Query engine hỗ trợ truy vấn liền mạch cả streaming buffer lẫn object data, nhờ đó người dùng có được cái nhìn hiện tại, gần như real-time, về bảng.

## Big ideas và xu hướng storage   ^[fundamentals-of-data-engineering#s399]

Phần này bàn những ý tưởng lớn về storage — các cân nhắc then chốt cần giữ trong đầu khi xây kiến trúc storage. Nhiều cân nhắc trong số đó là một phần của các xu hướng lớn hơn. Ví dụ, data catalog nằm trong xu hướng đưa data engineering và data management trở nên "enterprisey" (kiểu doanh nghiệp lớn); tách compute khỏi storage đến nay gần như đã là thực tế đã hoàn thành trong các hệ dữ liệu cloud; còn data sharing ngày càng là cân nhắc quan trọng khi doanh nghiệp áp dụng công nghệ dữ liệu.

## Data catalog   ^[fundamentals-of-data-engineering#s400-s404]

*Data catalog* là một kho metadata tập trung cho toàn bộ dữ liệu trong một tổ chức. Nói chặt chẽ thì data catalog không phải một storage abstraction cấp cao nhất, nhưng nó tích hợp với nhiều hệ thống và abstraction khác nhau. Data catalog thường hoạt động xuyên cả nguồn dữ liệu operational lẫn analytics, tích hợp data lineage và việc thể hiện các quan hệ dữ liệu, đồng thời cho phép người dùng sửa mô tả dữ liệu.

Data catalog thường được dùng để cung cấp một nơi trung tâm cho mọi người xem dữ liệu, query và storage của mình. Với vai trò data engineer, bạn nhiều khả năng sẽ chịu trách nhiệm thiết lập và duy trì các tích hợp giữa pipeline, storage system với data catalog, cũng như tính toàn vẹn của chính catalog.

Các cơ chế và thành phần của một data catalog:

- **Catalog application integration.** Lý tưởng nhất là các ứng dụng dữ liệu được thiết kế để tích hợp với catalog API, xử lý metadata và cập nhật trực tiếp qua API. Catalog càng được dùng rộng trong tổ chức thì càng dễ tiến tới trạng thái lý tưởng này.
- **Automated scanning.** Trên thực tế, hệ cataloging thường phải dựa vào một lớp quét tự động để thu metadata từ nhiều hệ thống như data lake, data warehouse và database operational. Data catalog có thể thu metadata đã có sẵn, và cũng có thể dùng công cụ quét để suy ra metadata như quan hệ khóa (key relationships) hay sự hiện diện của dữ liệu nhạy cảm.
- **Data portal và social layer.** Data catalog cũng thường cung cấp một lớp truy cập cho con người qua giao diện web, nơi người dùng tìm dữ liệu và xem quan hệ giữa dữ liệu. Catalog có thể được tăng cường thêm một social layer với chức năng kiểu Wiki: người dùng đăng thông tin về dataset của mình, hỏi thông tin từ người dùng khác và đăng cập nhật khi có.

Data catalog có cả use case về tổ chức lẫn kỹ thuật. Về kỹ thuật, catalog giúp metadata dễ dàng đến được các hệ thống; ví dụ data catalog là một thành phần then chốt của data lakehouse, cho phép khám phá bảng để query. Về tổ chức, catalog cho business user, analyst, data scientist và engineer tìm dữ liệu để trả lời câu hỏi; nó cũng giảm ma sát trong giao tiếp và cộng tác giữa các bộ phận.

## Data sharing   ^[fundamentals-of-data-engineering#s405]

*Data sharing* cho phép các tổ chức và cá nhân chia sẻ một tập dữ liệu cụ thể, với quyền hạn được định nghĩa cẩn thận, cho những thực thể cụ thể. Data sharing cho phép data scientist chia sẻ dữ liệu từ sandbox của mình với cộng sự trong cùng tổ chức. Giữa các tổ chức, data sharing tạo điều kiện cộng tác giữa các doanh nghiệp đối tác; ví dụ một công ty ad tech có thể chia sẻ dữ liệu quảng cáo với khách hàng của mình.

Một môi trường cloud multitenant làm cộng tác giữa các tổ chức dễ hơn nhiều. Tuy nhiên nó cũng đặt ra thách thức bảo mật mới: tổ chức phải kiểm soát cẩn thận các chính sách quy định ai được chia sẻ dữ liệu với ai, để tránh lộ lọt ngoài ý muốn hoặc bị exfiltration (tuồn dữ liệu ra ngoài) có chủ đích.

Data sharing là một tính năng lõi của nhiều cloud data platform; Chương 5 bàn về data sharing kỹ hơn.

## Schema   ^[fundamentals-of-data-engineering#s406]

Những câu hỏi cần đặt ra về schema: dạng dữ liệu kỳ vọng là gì? File format là gì? Dữ liệu là structured, semistructured hay unstructured? Những kiểu dữ liệu nào được kỳ vọng? Dữ liệu nằm ở đâu trong một hierarchy lớn hơn? Nó có nối với dữ liệu khác qua các shared key hay quan hệ nào không?

Cần lưu ý schema **không nhất thiết phải relational**. Dữ liệu trở nên hữu ích hơn khi ta càng có nhiều thông tin về cấu trúc và cách tổ chức của nó. Với những bức ảnh lưu trong data lake, thông tin schema đó có thể giải thích format ảnh, độ phân giải và cách các ảnh nằm trong một hierarchy lớn hơn.

Schema có thể hoạt động như một loại "Rosetta stone" — bản chỉ dẫn cho ta biết cách đọc dữ liệu. Có hai pattern schema lớn:

| | Schema on write | Schema on read |
| --- | --- | --- |
| Cơ chế | Pattern data warehouse truyền thống: bảng có schema tích hợp sẵn, mọi lần ghi vào bảng đều phải tuân theo. Để hỗ trợ schema on write, data lake phải tích hợp một schema metastore. | Schema được tạo động khi dữ liệu được ghi; người đọc phải tự xác định schema lúc đọc. |
| File format | — | Lý tưởng là dùng những file format có schema tích hợp sẵn như Parquet hay JSON. CSV nổi tiếng là thiếu nhất quán về schema và không được khuyến nghị trong tình huống này. |
| Ưu điểm | Ép chuẩn dữ liệu, khiến dữ liệu dễ tiêu thụ và dễ dùng hơn trong tương lai | Nhấn mạnh tính linh hoạt: gần như mọi loại dữ liệu đều ghi được |
| Nhược điểm | — | Đánh đổi bằng việc tiêu thụ dữ liệu trong tương lai khó hơn |

## Colocation vs separation of compute and storage   ^[fundamentals-of-data-engineering#s407-s409]

Tách compute khỏi storage đã trở thành một pattern truy cập và truy vấn chuẩn trong thời đại cloud hiện nay. Data lake, như đã nói, lưu dữ liệu trong object store rồi bật lên compute capacity tạm thời để đọc và xử lý. Phần lớn các sản phẩm OLAP được quản lý hoàn toàn (fully managed) hiện dùng object storage ở phía sau. Muốn hiểu động lực của việc tách này, trước hết phải nhìn lại việc **colocation** compute và storage.

**Colocation of compute and storage.** Colocation từ lâu là một cách chuẩn để cải thiện hiệu năng database. Với database giao dịch, việc đặt dữ liệu gần nhau cho phép đọc disk nhanh, latency thấp và bandwidth cao. Kể cả khi ảo hóa storage (ví dụ dùng Amazon EBS), dữ liệu vẫn nằm tương đối gần máy chủ.

Ý tưởng cơ bản đó cũng áp cho các hệ query analytics chạy trên một cluster máy. Ví dụ với HDFS và MapReduce, cách làm chuẩn là xác định các block dữ liệu cần scan nằm ở đâu trong cluster rồi đẩy các job *map* tới đúng các block đó. Việc scan và xử lý dữ liệu ở bước map diễn ra hoàn toàn cục bộ. Bước *reduce* phải shuffle dữ liệu qua cluster, nhưng giữ cho bước map cục bộ giúp bảo toàn nhiều bandwidth hơn cho shuffle và cho hiệu năng tổng thể tốt hơn; thêm nữa, các bước map lọc mạnh cũng làm giảm đáng kể lượng dữ liệu phải shuffle.

**Separation of compute and storage.** Nếu colocation cho hiệu năng cao, tại sao lại chuyển sang tách? Có nhiều động lực:

- **Ephemerality và scalability.** Trên cloud đã có một sự dịch chuyển mạnh sang tính tạm thời (ephemerality). Nói chung, mua và tự host một server rẻ hơn thuê từ cloud provider — *với điều kiện là bạn chạy nó 24 giờ mỗi ngày, không ngừng, trong nhiều năm*. Trên thực tế workload biến động rất mạnh, và nếu server có thể scale lên xuống thì mô hình pay-as-you-go mang lại hiệu quả đáng kể. Điều này đúng với web server trong bán lẻ online, và cũng đúng với các batch job big data chỉ chạy định kỳ.
- Compute tạm thời cho phép engineer bật lên những cluster khổng lồ để hoàn thành job đúng hạn rồi xóa cluster khi xong. Lợi ích hiệu năng của việc tạm thời vận hành ở quy mô cực lớn có thể vượt qua giới hạn bandwidth của object storage.
- **Data durability và availability.** Cloud object store giảm đáng kể rủi ro mất dữ liệu và thường có uptime (availability) cực cao. Ví dụ S3 lưu dữ liệu qua nhiều zone; nếu thiên tai phá hủy một zone, dữ liệu vẫn còn lấy được từ các zone khác. Có nhiều zone cũng giảm khả năng xảy ra gián đoạn dữ liệu: nếu tài nguyên ở một zone sập, engineer có thể bật cùng loại tài nguyên ở zone khác.
- Khả năng một misconfiguration phá hủy dữ liệu trong object storage vẫn còn đáng sợ, nhưng có những cách giảm thiểu đơn giản để triển khai. Copy dữ liệu sang nhiều region giảm rủi ro này vì thay đổi cấu hình thường chỉ được triển khai tới một region tại một thời điểm. Replicate dữ liệu sang nhiều storage provider có thể giảm rủi ro hơn nữa.

## Hybrid separation và colocation   ^[fundamentals-of-data-engineering#s410]

Thực tế của việc tách compute khỏi storage phức tạp hơn những gì đã mô tả. Trên thực tế, ta liên tục lai giữa colocation và separation để có lợi ích của cả hai. Việc lai này thường diễn ra theo hai cách: **multitier caching** và **hybrid object storage**.

Với *multitier caching*, ta dùng object storage cho việc lưu giữ và truy cập dữ liệu dài hạn, nhưng bật lên local storage để dùng trong lúc query và ở các stage khác nhau của data pipeline. Cả Google và Amazon đều cung cấp các phiên bản hybrid object storage (object storage tích hợp chặt với compute).

Ví dụ về cách một số processing engine phổ biến lai giữa tách và colocate:

| Engine | Cách lai |
| --- | --- |
| AWS EMR với S3 và HDFS | Các dịch vụ big data như Amazon EMR bật lên những cluster HDFS tạm thời để xử lý dữ liệu. Engineer có thể tham chiếu cả S3 lẫn HDFS như một filesystem. Pattern phổ biến là dựng HDFS trên ổ SSD, kéo dữ liệu từ S3, và lưu dữ liệu của các bước xử lý trung gian trên HDFS cục bộ — làm vậy có thể đạt mức tăng hiệu năng đáng kể so với xử lý trực tiếp từ S3. Kết quả đầy đủ được ghi lại về S3 khi cluster chạy xong các bước, rồi cluster và HDFS bị xóa; các consumer khác đọc dữ liệu đầu ra trực tiếp từ S3. |
| Apache Spark | Spark thường chạy job trên HDFS hoặc một distributed filesystem tạm thời khác để lưu dữ liệu giữa các bước xử lý với hiệu năng tốt. Ngoài ra Spark dựa rất nhiều vào việc giữ dữ liệu trong bộ nhớ để cải thiện xử lý. Vấn đề khi tự sở hữu hạ tầng chạy Spark là DRAM (dynamic RAM) cực kỳ đắt; tách compute khỏi storage trên cloud cho phép thuê một lượng lớn bộ nhớ rồi trả lại khi job hoàn thành. |
| Apache Druid | Druid dựa nhiều vào SSD để đạt hiệu năng cao. Vì SSD đắt hơn đáng kể so với đĩa từ, Druid chỉ giữ **một** bản dữ liệu trong cluster, giảm chi phí storage "live" xuống ba lần. Tất nhiên độ bền dữ liệu vẫn then chốt, nên Druid dùng object store làm lớp durability: khi dữ liệu được ingest, nó được xử lý, serialize thành các cột nén, rồi ghi vào SSD của cluster và vào object storage. Nếu một node hỏng hoặc dữ liệu cluster bị hỏng, dữ liệu có thể được tự động phục hồi sang node mới; cluster cũng có thể bị tắt hẳn rồi phục hồi hoàn toàn từ storage SSD. |
| Hybrid object storage | Hệ file storage Colossus của Google hỗ trợ kiểm soát chi tiết vị trí block dữ liệu, dù chức năng này không được mở ra công khai. BigQuery dùng tính năng đó để colocate bảng của khách hàng ở một vị trí, cho bandwidth cực cao khi query ở vị trí đó. Sách gọi đây là *hybrid object storage* vì nó kết hợp sự trừu tượng gọn gàng của object storage với một số lợi ích của việc colocate compute và storage. Amazon cũng có một dạng hybrid object storage qua S3 Select, tính năng cho phép người dùng lọc dữ liệu S3 ngay trong các cluster S3 trước khi dữ liệu được trả về qua mạng. |

Tác giả suy đoán các public cloud sẽ áp dụng hybrid object storage rộng hơn để cải thiện hiệu năng sản phẩm và dùng tài nguyên mạng hiệu quả hơn; một số có thể đang làm vậy mà không công bố. Khái niệm hybrid object storage làm nổi bật một điều: truy cập mức thấp vào phần cứng vẫn có thể có lợi thay vì chỉ dựa vào public cloud của người khác. Các dịch vụ public cloud không mở ra chi tiết phần cứng và hệ thống cấp thấp (như vị trí block dữ liệu của Colossus), nhưng những chi tiết đó lại cực kỳ hữu ích cho tối ưu hiệu năng (sách dẫn phần cloud economics ở Chương 4). Trong khi hiện có một cuộc di chuyển lớn của dữ liệu lên public cloud, tác giả tin rằng nhiều vendor dịch vụ dữ liệu hyper-scale đang chạy trên public cloud của vendor khác có thể sẽ tự xây data center trong tương lai, dù vẫn tích hợp mạng sâu với public cloud.

## Zero-copy cloning   ^[fundamentals-of-data-engineering#s411]

Các hệ thống cloud dựa trên object storage hỗ trợ *zero-copy cloning*. Điều này thường có nghĩa là một bản sao ảo mới của object được tạo ra (ví dụ một bảng mới) mà không nhất thiết phải copy dữ liệu bên dưới. Thông thường các pointer mới được tạo tới các file dữ liệu thô, và những thay đổi sau đó trên bảng mới sẽ không được ghi vào bảng cũ. Với người quen cơ chế bên trong của các ngôn ngữ hướng đối tượng như Python, kiểu copy "shallow" này đã quen thuộc ở nhiều ngữ cảnh khác.

Zero-copy cloning là một tính năng hấp dẫn, nhưng engineer phải hiểu điểm mạnh và giới hạn của nó. Ví dụ, clone một object trong môi trường data lake rồi xóa các file của object gốc có thể cũng xóa luôn object mới. Với các hệ fully managed dựa trên object store (như Snowflake và BigQuery), engineer cần cực kỳ quen với giới hạn chính xác của shallow copying. Ở các hệ data lake như Databricks, engineer có nhiều quyền truy cập vào object storage bên dưới hơn — đó vừa là may vừa là rủi ro. Data engineer nên hết sức cẩn trọng trước khi xóa bất kỳ file thô nào trong object store bên dưới. Databricks và các công nghệ quản lý data lake khác đôi khi cũng hỗ trợ khái niệm *deep copying*, trong đó toàn bộ object dữ liệu bên dưới được copy: quá trình này đắt hơn nhưng bền vững hơn khi file bị mất hoặc bị xóa ngoài ý muốn.

## Data storage lifecycle: hot, warm, cold data   ^[fundamentals-of-data-engineering#s412-s413]

Lưu dữ liệu không đơn giản là cất vào object storage hay ổ đĩa rồi quên đi. Phải nghĩ về **data storage lifecycle** và **data retention**. Khi nghĩ về tần suất truy cập và use case, câu hỏi là: "Dữ liệu này quan trọng thế nào với người dùng downstream, và họ cần truy cập nó thường xuyên ra sao?" — đó là storage lifecycle. Một câu hỏi khác cần đặt: "Tôi nên giữ dữ liệu này bao lâu?" Bạn cần giữ vô thời hạn, hay có thể bỏ đi sau một khoảng thời gian nhất định? — đó là data retention.

**Dữ liệu có "nhiệt độ".** Tùy tần suất được truy cập, có thể chia cách lưu trữ dữ liệu thành ba nhóm persistence: hot, warm và cold (sách minh họa ở Figure 6-9, biểu diễn chi phí theo tần suất truy cập). Pattern truy cập query khác nhau với từng dataset, và thường dữ liệu mới được query nhiều hơn dữ liệu cũ.

| Nhiệt độ | Tần suất truy cập | Storage phù hợp | Chi phí |
| --- | --- | --- | --- |
| Hot | Tức thời hoặc thường xuyên; ví dụ product recommendation và kết quả trang sản phẩm | SSD hoặc memory, phù hợp đọc nhanh | Lưu đắt nhất trong ba tier, nhưng truy xuất thường rẻ |
| Warm | Bán định kỳ, ví dụ mỗi tháng một lần; không có quy tắc cứng nào về tần suất | Tier object storage của cloud provider: S3 có Infrequently Accessed Tier, Google Cloud có tier tương tự tên Nearline | Lưu rẻ hơn hot, truy xuất đắt hơn một chút |
| Cold | Hiếm khi truy cập; chủ yếu để archival dài hạn | Phần cứng rẻ và bền: HDD, tape storage, các hệ archival trên cloud | Lưu rẻ, nhưng truy xuất thường đắt |

**Query results cache** là một ví dụ khác của hot data: khi một query được chạy, một số query engine giữ kết quả lại trong cache; trong một khoảng thời gian giới hạn, nếu chạy lại đúng query đó, engine trả kết quả trong cache thay vì chạy lại query trên storage, nhờ đó thời gian phản hồi nhanh hơn nhiều so với việc lặp lại cùng một query. Query results cache được bàn kỹ hơn ở các chương sau.

Các vendor đưa ra mô hình tần suất truy cập khuyến nghị cho từng tier, và engineer cũng có thể tự làm cost modeling và monitoring.

**Cân nhắc chọn storage tier.** Khi chọn tier cho dữ liệu, phải xét chi phí của từng tier. Nếu lưu toàn bộ dữ liệu ở hot storage, mọi dữ liệu đều truy cập nhanh — nhưng cái giá là cực lớn. Ngược lại, nếu lưu tất cả ở cold storage để tiết kiệm, chi phí lưu chắc chắn giảm, nhưng đánh đổi bằng thời gian truy xuất kéo dài và chi phí truy xuất cao khi cần lấy dữ liệu. Giá storage giảm dần từ loại nhanh, hiệu năng cao xuống loại thấp hơn.

Cold storage phổ biến để archive dữ liệu. Trong quá khứ, cold storage là backup vật lý và thường phải gửi dữ liệu đó tới một bên thứ ba để họ archive trong một cái kho thật. Cold storage ngày càng phổ biến trên cloud: mọi vendor cloud đều có giải pháp cold data, và cần cân chi phí đẩy dữ liệu vào cold storage với chi phí và thời gian lấy dữ liệu ra.

**Spillover.** Data engineer cần tính tới việc dữ liệu tràn từ hot sang warm/cold. Memory đắt và hữu hạn: nếu hot data được giữ trong memory, nó có thể bị spill ra disk khi có quá nhiều dữ liệu mới cần lưu mà không đủ memory. Một số database có thể tự chuyển dữ liệu ít được truy cập sang tier warm hoặc cold, đẩy dữ liệu sang HDD hoặc object storage; cách sau ngày càng phổ biến nhờ object storage rẻ. Nếu đang ở cloud và dùng managed service, spillover ra disk sẽ diễn ra tự động.

**Lifecycle policy tự động.** Nếu dùng cloud object storage, hãy tạo các lifecycle policy tự động cho dữ liệu — việc này giảm mạnh chi phí storage. Ví dụ, nếu dữ liệu chỉ cần được truy cập mỗi tháng một lần, chuyển nó sang một tier truy cập không thường xuyên; nếu dữ liệu đã 180 ngày tuổi và không còn được truy cập cho các query hiện tại, chuyển sang tier archival. Trong cả hai trường hợp, có thể tự động hóa việc chuyển dữ liệu ra khỏi object storage thông thường và tiết kiệm tiền. Tuy vậy, phải tính chi phí truy xuất — cả thời gian lẫn tiền — khi dùng tier truy cập không thường xuyên hoặc archival: thời gian và chi phí truy cập, truy xuất có thể khác nhau tùy cloud provider. Một số provider cho phép chuyển dữ liệu vào archive storage dễ và rẻ, nhưng lấy dữ liệu ra thì đắt và chậm.

## Data retention   ^[fundamentals-of-data-engineering#s414]

Trở lại thời kỳ đầu của "big data", người ta có xu hướng tích trữ mọi mẩu dữ liệu có thể, bất kể nó có hữu ích hay không, với kỳ vọng "có thể sau này cần đến". Việc tích trữ đó chắc chắn trở nên cồng kềnh và bẩn, sinh ra data swamp và những đợt siết quy định về retention, cùng nhiều hậu quả và cơn ác mộng khác. Ngày nay data engineer phải cân nhắc data retention: dữ liệu nào *cần* giữ, và giữ *bao lâu*? Một số điều cần nghĩ về retention:

- **Value (giá trị).** Dữ liệu là tài sản, nên phải biết giá trị của dữ liệu mình đang lưu. Tất nhiên giá trị là chủ quan và phụ thuộc vào use case trước mắt và tổ chức rộng hơn. Dữ liệu này có phải loại không thể tái tạo, hay có thể tạo lại dễ dàng bằng cách query các hệ thống upstream? Tác động tới người dùng downstream là gì nếu có dữ liệu này so với không có?
- **Time (thời gian).** Giá trị với người dùng downstream cũng phụ thuộc vào tuổi dữ liệu. Dữ liệu mới thường giá trị hơn và được truy cập thường xuyên hơn dữ liệu cũ. Giới hạn kỹ thuật có thể quyết định việc giữ dữ liệu trong những tier nhất định được bao lâu: ví dụ nếu giữ hot data trong cache hay memory, nhiều khả năng phải đặt TTL (time to live) để dữ liệu hết hạn sau một mốc hoặc được chuyển sang warm/cold storage; nếu không, hot storage sẽ đầy và query trên hot data sẽ bị chậm.
- **Compliance (tuân thủ).** Một số quy định (ví dụ HIPAA và Payment Card Industry, gọi tắt PCI) có thể buộc giữ dữ liệu trong một khoảng thời gian nhất định. Trong tình huống đó, dữ liệu đơn giản là phải truy cập được khi có yêu cầu, dù xác suất có yêu cầu truy cập là thấp. Những quy định khác có thể chỉ cho phép giữ dữ liệu trong một thời gian giới hạn, và phải có khả năng xóa thông tin cụ thể đúng hạn trong khuôn khổ tuân thủ. Cần một quy trình lưu trữ và archival — cùng khả năng tìm kiếm dữ liệu — phù hợp với yêu cầu retention của quy định cụ thể, và tất nhiên phải cân bằng giữa tuân thủ với chi phí.
- **Cost (chi phí).** Dữ liệu là tài sản mà (hy vọng) có ROI. Về phía chi phí của ROI, có một khoản chi phí storage hiển nhiên gắn với dữ liệu. Cần xem timeline phải giữ dữ liệu; với hiểu biết về hot/warm/cold data, hãy áp dụng quản lý vòng đời dữ liệu tự động và chuyển dữ liệu sang cold storage nếu không cần dùng quá ngày retention bắt buộc, hoặc xóa hẳn nếu thực sự không cần.

## Single-tenant vs multitenant storage   ^[fundamentals-of-data-engineering#s415]

Chương 3 đã bàn đánh đổi giữa kiến trúc single-tenant và multitenant. Nhắc lại: với kiến trúc *single-tenant*, mỗi nhóm tenant (ví dụ người dùng riêng lẻ, nhóm người dùng, account hay khách hàng) có bộ tài nguyên riêng như networking, compute và storage. Kiến trúc *multitenant* đảo lại và chia sẻ những tài nguyên này giữa các nhóm người dùng. Cả hai kiến trúc đều được dùng rộng rãi; phần này xem hệ quả của chúng với storage.

Dùng **single-tenant storage** nghĩa là mỗi tenant có storage dành riêng. Ví dụ trong Figure 6-10 của sách, mỗi tenant có một database; không dữ liệu nào được chia sẻ giữa các database này và storage hoàn toàn cô lập. Một ví dụ dùng single-tenant storage là khi dữ liệu của từng khách hàng phải được lưu tách biệt và không thể trộn với dữ liệu của khách hàng khác; trong trường hợp đó mỗi khách hàng có database riêng.

Storage tách riêng kéo theo schema, cấu trúc bucket và mọi thứ liên quan tới storage cũng tách riêng và độc lập. Điều này cho tự do thiết kế môi trường storage của từng tenant theo kiểu đồng nhất, hoặc để chúng tiến hóa tùy ý. Sự khác biệt schema giữa các khách hàng vừa là lợi thế vừa là phức tạp; như mọi khi, hãy cân nhắc đánh đổi. Nếu schema của mỗi tenant không đồng nhất trên mọi tenant, sẽ có hệ quả lớn khi cần query bảng của nhiều tenant để tạo một view thống nhất của toàn bộ dữ liệu tenant.

**Multitenant storage** cho phép lưu nhiều tenant trong một database duy nhất. Ví dụ thay vì mỗi khách hàng có database riêng như tình huống single-tenant, nhiều khách hàng có thể nằm trong cùng schema hoặc cùng bảng của một database multitenant. Lưu dữ liệu multitenant nghĩa là dữ liệu của mỗi tenant được lưu ở cùng một nơi (Figure 6-11: bốn tenant cùng nằm trong một database). Cần biết cách query cả storage single-tenant lẫn multitenant; Chương 8 bàn kỹ hơn.

## Làm việc với ai   ^[fundamentals-of-data-engineering#s416]

Storage nằm ở trung tâm hạ tầng data engineering. Bạn sẽ làm việc với những người sở hữu hạ tầng IT — thường là DevOps, security và cloud architect. Định rõ ranh giới trách nhiệm giữa data engineering và các team khác là điều then chốt: data engineer có quyền triển khai hạ tầng trong một AWS account hay phải để team khác xử lý những thay đổi này? Hãy làm việc với các team khác để định ra quy trình tinh gọn, giúp các team phối hợp nhanh và hiệu quả.

Việc phân chia trách nhiệm với data storage phụ thuộc đáng kể vào mức trưởng thành của tổ chức. Nếu công ty còn sớm trên đường trưởng thành dữ liệu, data engineer nhiều khả năng quản lý storage system và workflow. Nếu công ty đã trưởng thành hơn, data engineer có thể chỉ quản lý một phần của storage system, và nhiều khả năng làm việc với các kỹ sư ở hai bên của storage — ingestion và transformation.

Data engineer cần đảm bảo storage mà người dùng downstream dùng được an toàn, có dữ liệu chất lượng cao, có đủ dung lượng và đạt hiệu năng khi query và transformation chạy.

## Undercurrents: security và data management   ^[fundamentals-of-data-engineering#s417-s422]

Undercurrent của storage đặc biệt quan trọng vì storage là hub then chốt cho mọi stage của data engineering lifecycle. Khác với các undercurrent khác nơi dữ liệu đang di chuyển (ingestion) hay đang được query và transform, undercurrent của storage khác ở chỗ storage có mặt khắp nơi đến vậy.

**Security.** Dù engineer thường coi security là vật cản cho công việc, hãy chấp nhận ý tưởng rằng security là yếu tố thúc đẩy then chốt. Bảo mật mạnh at rest và in motion, cùng kiểm soát truy cập dữ liệu chi tiết, cho phép dữ liệu được chia sẻ và tiêu thụ rộng hơn trong doanh nghiệp; khi điều đó xảy ra, giá trị của dữ liệu tăng lên đáng kể. Như mọi khi, hãy áp dụng principle of least privilege: không cấp full database access cho ai trừ khi thật cần — nghĩa là trên thực tế phần lớn data engineer không cần full quyền truy cập database. Cũng cần chú ý các kiểm soát truy cập ở mức column, row và cell trong database; chỉ cấp cho người dùng thông tin họ cần và không hơn.

**Data management.** Data management là then chốt khi ta đọc và ghi dữ liệu với storage system. Các mảng chính:

- *Data catalog và metadata management.* Dữ liệu được tăng cường nhờ metadata vững chắc. Cataloging giúp data scientist, analyst và ML engineer làm việc tốt hơn bằng cách cho phép data discovery. Data lineage rút ngắn thời gian truy tìm vấn đề dữ liệu và cho người tiêu thụ định vị được nguồn thô upstream. Khi xây storage system, hãy đầu tư vào metadata: tích hợp data dictionary với các công cụ khác cho phép người dùng chia sẻ và ghi lại tri thức của tổ chức một cách vững chắc. Metadata management cũng tăng cường đáng kể data governance; ngoài việc chỉ cho phép cataloging và lineage thụ động, hãy xem xét chạy analytics trên chính các hệ thống đó để có bức tranh rõ ràng, chủ động về những gì đang xảy ra với dữ liệu.
- *Data versioning trong object storage.* Các hệ cloud object storage lớn hỗ trợ versioning dữ liệu. Versioning giúp phục hồi lỗi khi process thất bại và dữ liệu bị hỏng; nó cũng hữu ích để theo dõi lịch sử các dataset dùng để xây model. Giống như version control code cho phép developer tìm ra những commit gây bug, data version control giúp ML engineer truy ra những thay đổi dẫn tới hiệu năng model giảm sút.
- *Privacy.* GDPR và các quy định về riêng tư khác đã ảnh hưởng đáng kể tới thiết kế storage system. Mọi dữ liệu có yếu tố riêng tư đều có một lifecycle mà data engineer phải quản lý. Data engineer phải sẵn sàng đáp ứng yêu cầu xóa dữ liệu và xóa chọn lọc theo yêu cầu. Ngoài ra, engineer có thể đáp ứng yêu cầu riêng tư và bảo mật thông qua anonymization và masking.

## Undercurrents: DataOps   ^[fundamentals-of-data-engineering#s423-s425]

DataOps không tách rời data management; hai mảng chồng lấn đáng kể. DataOps quan tâm tới việc giám sát vận hành truyền thống các storage system, và cả việc giám sát chính dữ liệu — điều không tách rời metadata và chất lượng.

- **Systems monitoring.** Data engineer phải giám sát storage theo nhiều cách, gồm giám sát các thành phần hạ tầng storage ở nơi chúng tồn tại, và cả giám sát object storage cùng những hệ "serverless" khác. Data engineer nên dẫn dắt FinOps (quản lý chi phí), security monitoring và access monitoring.
- **Observing and monitoring data.** Dù các hệ metadata đã mô tả là then chốt, kỹ thuật tốt còn phải tính tới bản chất entropic của dữ liệu: chủ động tìm hiểu các đặc tính của dữ liệu và theo dõi những thay đổi lớn. Engineer có thể giám sát thống kê dữ liệu, áp dụng các phương pháp anomaly detection hoặc quy tắc đơn giản, và chủ động test, validate để phát hiện những mâu thuẫn logic.

## Undercurrents: data architecture, orchestration, software engineering   ^[fundamentals-of-data-engineering#s426-s428]

**Data architecture.** Chương 3 đã bàn những điều cơ bản về data architecture, vì storage là phần nền then chốt của data engineering lifecycle. Một số lời khuyên về kiến trúc: thiết kế theo mức reliability và durability cần thiết; hiểu các source system upstream và cách dữ liệu, sau khi ingest, sẽ được lưu và truy cập; hiểu các kiểu data model và query sẽ diễn ra ở downstream. Nếu dự kiến dữ liệu sẽ tăng, có thể thương lượng storage với cloud provider; hãy tiếp cận FinOps một cách chủ động và coi đó là phần trung tâm của các cuộc thảo luận kiến trúc. Đừng tối ưu quá sớm, nhưng hãy chuẩn bị cho quy mô nếu có cơ hội kinh doanh khi vận hành trên khối lượng dữ liệu lớn. Hãy nghiêng về các hệ fully managed và hiểu SLA của provider: hệ fully managed nói chung bền và scale tốt hơn nhiều so với những hệ bạn phải "trông nom" từng chút.

**Orchestration.** Orchestration gắn chặt với storage. Storage cho dữ liệu chảy qua pipeline, còn orchestration là cái máy bơm. Orchestration cũng giúp engineer đối phó với độ phức tạp của các hệ dữ liệu, khi có thể phải kết hợp nhiều storage system và query engine.

**Software engineering.** Có thể nghĩ về software engineering trong bối cảnh storage theo hai cách. Thứ nhất, code bạn viết phải chạy hiệu quả với storage system của mình: đảm bảo code lưu dữ liệu đúng và không vô tình gây mất dữ liệu, rò rỉ memory hay vấn đề hiệu năng. Thứ hai, hãy định nghĩa storage infrastructure dưới dạng code và dùng ephemeral compute resource khi tới lúc xử lý dữ liệu; vì storage ngày càng tách khỏi compute, có thể tự động bật và tắt tài nguyên trong khi dữ liệu vẫn ở object storage — cách này giữ hạ tầng gọn và tránh ghép chặt (coupling) storage với query layer.

## Kết luận   ^[fundamentals-of-data-engineering#s429]

Storage có mặt ở khắp nơi và nằm dưới nhiều stage của data engineering lifecycle. Chương này đã đi qua các raw ingredient, các loại storage, các abstraction và những ý tưởng lớn quanh storage system. Hãy nắm sâu cơ chế bên trong và giới hạn của những storage system mình sẽ dùng, và biết loại dữ liệu, hoạt động cũng như workload nào phù hợp với storage đó.

## Liên kết
- [[#Data lake]] **PREREQUISITE_OF** → [[#Data lakehouse]] — nhu cầu schema/update/delete trên lake dẫn tới lakehouse
- [[#Data lakehouse]] **CONTRASTS_WITH** → [[#Data platforms]] — open format/interoperability vs walled garden, vendor lock-in
- [[#Data warehouse]] **CONTRASTS_WITH** → [[#Data lake]] — warehouse không xử lý được dữ liệu thực sự unstructured
- [[#Data catalog]] **DETAILS** → [[#Data lakehouse]] — catalog giúp query khám phá bảng trong lakehouse
- [[#Tiêu chí chọn storage abstraction]] **USES** → [[#Colocation vs separation of compute and storage]] — tách storage/compute là một tiêu chí chọn
- [[#Hybrid separation và colocation]] **DETAILS** → [[#Colocation vs separation of compute and storage]] — cách thực tế lai hai hướng
- [[#Zero-copy cloning]] **USES** → [[#Colocation vs separation of compute and storage]] — tính năng của hệ dựa trên object storage
- [[#Data retention]] **USES** → [[#Data storage lifecycle: hot, warm, cold data]] — lifecycle tự động chuyển dữ liệu sang cold hoặc xóa
- [[#Undercurrents: security và data management]] **USES** → [[#Data catalog]] — metadata management và lineage dựa trên catalog
- [[#Undercurrents: DataOps]] **APPLIES_RULE** → [[#Data storage lifecycle: hot, warm, cold data]] — FinOps giám sát chi phí lưu trữ theo tier

## Key Takeaways
- Chọn storage abstraction theo purpose, update pattern, cost và mức tách storage–compute; ranh giới warehouse và lake đang mờ dần.
- Lakehouse = object storage + lớp metadata/quản lý file (Delta Lake, Hudi, Iceberg); lợi thế chính là interoperability nhờ open format.
- Separation of compute from storage được thúc đẩy bởi ephemerality, scalability, durability và availability, nhưng thực tế luôn lai qua multitier caching và hybrid object storage (EMR, Spark, Druid, BigQuery/Colossus, S3 Select).
- Quản lý chi phí bằng hot/warm/cold tier, lifecycle policy tự động và retention theo value, time, compliance, cost.
- Undercurrents: least privilege, metadata/lineage, data versioning, privacy (xóa theo yêu cầu), giám sát hạ tầng và dữ liệu, FinOps, IaC với ephemeral compute.

## Liên quan
- [[storage-raw-ingredients-and-systems]] — nửa đầu Chương 6: raw ingredients và storage systems làm nền cho các abstraction
- [[data-architecture-concepts-and-types]] — Chương 3 giới thiệu warehouse, lake, lakehouse, MPP và single/multitenant mà chương này nhắc lại
- [[source-systems-practical-details]] — Chương 5 bàn kỹ hơn về data sharing
- [[choosing-data-technologies]] — kinh tế học cloud ở Chương 4 được tham chiếu khi bàn hybrid object storage
- [[queries]] — Chương 8 bàn cách query storage single- và multitenant
- [[serialization-compression-network]] — Appendix A về Hudi, Iceberg và các format lakehouse

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 6
