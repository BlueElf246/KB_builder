---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s653-s665]
updated: 2026-12-02
---

# Tương lai của data engineering

Chương 11 trình bày quan sát và dự đoán của tác giả: lifecycle sẽ còn, công cụ ngày càng đơn giản, cloud trở thành một "data OS" với interoperability tốt hơn, data engineering trở nên "enterprisey", vai trò hòa trộn, và dịch chuyển từ Modern Data Stack sang **live data stack** dựa trên streaming. Một số dự đoán đứng trên nền khá chắc chắn, số khác mang tính suy đoán.

## Lifecycle vẫn tồn tại   ^[fundamentals-of-data-engineering#s653-s654]

**Vì sao có cuốn sách và vì sao tập trung vào lifecycle.** Cuốn sách ra đời từ việc tác giả nhận ra rằng những thay đổi với tốc độ "warp speed" trong lĩnh vực đã tạo ra một khoảng trống kiến thức lớn cho nhiều nhóm người: data engineer hiện tại, những người muốn chuyển sang nghề data engineering, các technology manager, và các executive muốn hiểu rõ hơn data engineering khớp vào công ty của họ như thế nào. Khi bắt đầu nghĩ cách tổ chức cuốn sách, tác giả nhận khá nhiều phản đối từ bạn bè, kiểu: "Sao dám viết về một lĩnh vực thay đổi nhanh như vậy?!" Tác giả thừa nhận ở nhiều mặt họ đúng: cảm giác như lĩnh vực data engineering — và thực ra mọi thứ liên quan tới dữ liệu — đang thay đổi mỗi ngày. Việc sàng lọc nhiễu để tìm ra tín hiệu về _những gì ít có khả năng thay đổi_ là một trong những phần khó nhất khi tổ chức và viết cuốn sách.

Vì vậy sách tập trung vào những ý tưởng lớn mà tác giả cho là sẽ hữu ích trong vài năm tới — chính là chuỗi liên tục của **data engineering lifecycle và các undercurrent** của nó. Thứ tự các thao tác, tên của các best practice và công nghệ có thể thay đổi, nhưng **các stage chính của lifecycle nhiều khả năng sẽ giữ nguyên trong nhiều năm tới**. Tác giả ý thức rõ rằng công nghệ vẫn tiếp tục thay đổi với tốc độ đến kiệt sức; làm việc trong ngành công nghệ ở thời đại hiện nay có thể giống như đi tàu lượn siêu tốc, hoặc như lạc trong một căn phòng gương.

Vài năm trước, data engineering thậm chí còn chưa tồn tại như một lĩnh vực hay một chức danh công việc. Giờ đây người đọc đang cầm một cuốn sách tên _Fundamentals of Data Engineering_ và đã học về các nền tảng của nó — lifecycle, undercurrents, công nghệ và best practice. Câu hỏi tự nhiên tiếp theo là: data engineering sẽ đi về đâu? Không ai đoán trước được tương lai, nhưng tác giả có góc nhìn tốt về quá khứ, hiện tại và các xu hướng đang diễn ra, vì đã may mắn được theo dõi sự ra đời và tiến hóa của data engineering từ "hàng ghế đầu". Chương cuối này trình bày suy nghĩ của họ về tương lai, gồm cả **quan sát những diễn biến đang xảy ra** lẫn **những suy đoán "hoang dã"** về tương lai.

**Lifecycle không biến mất.** Dù data science nhận phần lớn sự chú ý trong những năm gần đây, data engineering đang nhanh chóng trưởng thành thành một lĩnh vực riêng biệt và dễ thấy. Đây là một trong những nghề tăng trưởng nhanh nhất trong ngành công nghệ, và chưa có dấu hiệu chững lại. Khi các công ty nhận ra rằng họ cần **xây nền móng dữ liệu trước** rồi mới chuyển sang những thứ "hấp dẫn hơn" như AI và ML, data engineering sẽ tiếp tục tăng về độ phổ biến và tầm quan trọng. Tiến trình này xoay quanh data engineering lifecycle.

Có người đặt câu hỏi liệu công cụ và thực hành ngày càng đơn giản có dẫn tới việc data engineer biến mất hay không. Tác giả gọi lối nghĩ này là **nông cạn, lười biếng và thiển cận**. Lý do: khi tổ chức khai thác dữ liệu theo những cách mới, họ sẽ cần những nền móng, hệ thống và workflow mới để đáp ứng nhu cầu đó — và data engineer chính là người đứng ở trung tâm của việc thiết kế, kiến trúc, xây dựng và duy trì các hệ thống này. Nếu công cụ trở nên dễ dùng hơn, data engineer sẽ **dịch chuyển lên chuỗi giá trị** để tập trung vào công việc ở cấp cao hơn. Data engineering lifecycle sẽ không sớm biến mất.

## Công cụ đơn giản hơn, độ phức tạp giảm   ^[fundamentals-of-data-engineering#s655]

**Rào cản gia nhập thấp hơn.** Các công cụ được đơn giản hóa, dễ dùng tiếp tục hạ thấp rào cản gia nhập data engineering. Đây là điều rất tốt, nhất là trong bối cảnh thiếu data engineer mà sách đã bàn, và xu hướng hướng tới sự đơn giản sẽ còn tiếp diễn. Data engineering không phụ thuộc vào một công nghệ hay một kích thước dữ liệu cụ thể, và cũng không chỉ dành cho công ty lớn. Vào thập niên 2000, triển khai các công nghệ "big data" đòi hỏi một đội lớn và túi tiền rủng rỉnh. Sự lên ngôi của các dịch vụ SaaS managed đã phần lớn gỡ bỏ độ phức tạp của việc phải hiểu "ruột gan" của các hệ thống "big data" khác nhau. Giờ đây data engineering là việc mà _mọi_ công ty đều có thể làm.

**Big data là nạn nhân của chính thành công phi thường của nó.** Ví dụ, Google **BigQuery** — một hậu duệ của GFS và MapReduce — có thể query hàng petabyte dữ liệu. Công nghệ mạnh mẽ "điên rồ" này từng chỉ dành cho nội bộ Google, nay có sẵn cho bất kỳ ai có tài khoản GCP. Người dùng chỉ trả tiền cho dữ liệu họ lưu và query, thay vì phải tự xây một stack hạ tầng khổng lồ. **Snowflake**, **Amazon EMR** và nhiều giải pháp dữ liệu cloud siêu mở rộng khác cạnh tranh trong mảng này và cung cấp năng lực tương tự.

**Managed open source.** Cloud chịu trách nhiệm cho một sự dịch chuyển đáng kể trong cách dùng công cụ open source. Ngay cả đầu thập niên 2010, dùng open source thường có nghĩa là tự tải code về và tự cấu hình. Ngày nay nhiều công cụ dữ liệu open source có sẵn dưới dạng **dịch vụ cloud managed**, cạnh tranh trực tiếp với các dịch vụ proprietary:

- **Linux** có sẵn, cấu hình và cài đặt sẵn trên server instance của mọi cloud lớn.
- Các nền tảng **serverless** như **AWS Lambda** và **Google Cloud Functions** cho phép deploy ứng dụng event-driven trong vài phút, dùng các ngôn ngữ phổ biến như Python, Java và Go, chạy trên Linux ở phía sau.
- Kỹ sư muốn dùng **Apache Airflow** có thể chọn **Cloud Composer** của Google hoặc dịch vụ **managed Airflow của AWS**.
- **Managed Kubernetes** cho phép xây kiến trúc microservice có khả năng mở rộng cao.
- Và còn nhiều nữa.

Điều này thay đổi tận gốc cuộc thảo luận quanh code open source. Trong nhiều trường hợp, managed open source dễ dùng không kém các đối thủ dịch vụ proprietary. Công ty có nhu cầu rất chuyên biệt cũng có thể triển khai managed open source trước, rồi sau đó chuyển sang **self-managed open source** nếu cần tùy biến code bên dưới.

**Off-the-shelf data connectors.** Một xu hướng đáng kể khác là sự phổ biến ngày càng tăng của data connector có sẵn (lúc sách được viết, các connector phổ biến gồm **Fivetran** và **Airbyte**). Theo truyền thống, data engineer tốn rất nhiều thời gian và nguồn lực để xây và duy trì "đường ống" (plumbing) kết nối tới các nguồn dữ liệu bên ngoài. Thế hệ managed connector mới rất hấp dẫn, ngay cả với những kỹ sư có trình độ kỹ thuật cao, khi họ bắt đầu nhận ra giá trị của việc **giành lại thời gian và "băng thông tinh thần"** cho các dự án khác. API connector sẽ trở thành một bài toán được outsource, để data engineer tập trung vào những vấn đề đặc thù thúc đẩy doanh nghiệp của họ.

**Cạnh tranh và số lượng DE tăng.** Sự giao thoa giữa cuộc cạnh tranh "nóng bỏng" trong mảng công cụ dữ liệu với số lượng data engineer ngày càng đông nghĩa là công cụ dữ liệu sẽ tiếp tục giảm độ phức tạp, đồng thời bổ sung thêm chức năng và tính năng. Sự đơn giản hóa này chỉ làm thực hành data engineering lớn mạnh thêm, khi ngày càng nhiều công ty tìm ra cơ hội khám phá giá trị trong dữ liệu.

## Cloud-scale data OS và interoperability   ^[fundamentals-of-data-engineering#s656]

**Phép so sánh với hệ điều hành (trên một thiết bị).** Dù là smartphone, laptop, application server hay một chiếc smart thermostat, các thiết bị này đều dựa vào một hệ điều hành để cung cấp các service thiết yếu và orchestrate các tác vụ, tiến trình. Ví dụ, tác giả thấy khoảng **300 process** đang chạy trên chiếc MacBook Pro mà ông đang gõ; trong đó có các service như **WindowServer** (cung cấp cửa sổ trong giao diện đồ họa) và **CoreAudio** (cung cấp năng lực âm thanh cấp thấp).

Khi chạy một ứng dụng trên máy này, ứng dụng không truy cập trực tiếp phần cứng âm thanh và đồ họa. Thay vào đó, nó gửi lệnh tới các service của hệ điều hành để vẽ cửa sổ và phát âm thanh. Các lệnh này được gửi tới **API chuẩn**; một đặc tả cho lập trình viên biết cách giao tiếp với service của hệ điều hành. Hệ điều hành _orchestrate_ quá trình boot để cung cấp các service này, khởi động từng service theo đúng thứ tự dựa trên dependency giữa chúng; nó cũng duy trì các service bằng cách giám sát và khởi động lại chúng theo đúng thứ tự khi có lỗi.

**Quay lại dữ liệu trên cloud.** Các dịch vụ dữ liệu đơn giản hóa mà sách đã nhắc xuyên suốt (ví dụ Google Cloud BigQuery, Azure Blob Storage, Snowflake và AWS Lambda) giống như các service của hệ điều hành, nhưng ở quy mô lớn hơn nhiều — chạy trên nhiều máy thay vì một server duy nhất.

Khi các dịch vụ đơn giản hóa này đã sẵn có, biên giới tiến hóa tiếp theo của khái niệm **cloud data operating system** sẽ diễn ra ở một **tầng trừu tượng cao hơn**. Các dự đoán của tác giả:

| Thành phần | Dự đoán |
| --- | --- |
| Data API chuẩn | Benn Stancil kêu gọi data API chuẩn hóa; DE sẽ hội tụ quanh vài chuẩn interoperability |
| Object storage | Quan trọng hơn như lớp giao tiếp batch giữa các dịch vụ |
| File format | Parquet, Avro thay thế cho trao đổi dữ liệu cloud, khắc phục interoperability tệ của CSV và hiệu năng kém của JSON thô |
| Metadata catalog | Vai trò hiện do Hive Metastore (legacy) đảm nhận; sẽ có đối thủ mới. Metadata là chìa khóa interoperability giữa app, hệ thống, cloud → thúc đẩy tự động hóa |
| Orchestration | Airflow — nền tảng orchestration cloud-oriented thực sự đầu tiên — tiếp tục lớn mạnh; Dagster, Prefect xây lại từ đầu. Thế hệ mới data-aware hơn (tích hợp catalog, lineage), có IaC (như Terraform) và code deployment (như GitHub Actions, Jenkins): viết pipeline rồi giao cho orchestrator tự build, test, deploy, monitor; khai báo hạ tầng ngay trong pipeline, hạ tầng thiếu (Snowflake database, Databricks cluster, Kinesis stream) được tạo ở lần chạy đầu |
| Live data | Streaming DAG từng rất phức tạp và nặng vận hành (chương 8); Apache Pulsar hướng tới streaming DAG phức tạp viết bằng code đơn giản; đã có managed stream processor (Kinesis Data Analytics, Cloud Dataflow) và sẽ có thế hệ orchestration mới để ghép nối, giám sát chúng |

Diễn giải từng dòng của bảng:

- **Data API chuẩn và chuẩn interoperability.** Benn Stancil đã kêu gọi sự ra đời của các **data API chuẩn hóa** để xây data pipeline và data application (chú thích của sách: Benn Stancil, "The Data OS", _benn.substack_, 3/9/2021). Tác giả dự đoán data engineering sẽ dần hội tụ quanh **một số ít chuẩn data interoperability**.
- **Object storage** trên cloud sẽ ngày càng quan trọng như một **lớp giao tiếp batch** giữa các dịch vụ dữ liệu khác nhau.
- **File format thế hệ mới** (như **Parquet** và **Avro**) đã và đang chiếm lĩnh việc trao đổi dữ liệu trên cloud, cải thiện đáng kể so với khả năng interoperability "tệ hại" của CSV và hiệu năng kém của JSON thô.
- **Metadata catalog.** Một thành phần then chốt khác của hệ sinh thái data API là metadata catalog mô tả schema và cấu trúc phân cấp của dữ liệu. Hiện nay vai trò này phần lớn do **Hive Metastore** (legacy) đảm nhận; tác giả kỳ vọng sẽ có những tay chơi mới xuất hiện để thay thế. Metadata sẽ đóng vai trò cốt yếu trong data interoperability — cả giữa các ứng dụng, hệ thống lẫn giữa các cloud và mạng — thúc đẩy tự động hóa và đơn giản hóa.
- **"Giàn giáo" quản lý dịch vụ dữ liệu cloud (orchestration).** Sẽ có cải tiến lớn ở phần scaffolding quản lý các dịch vụ dữ liệu cloud. **Apache Airflow** đã nổi lên như nền tảng data orchestration thực sự hướng cloud đầu tiên, nhưng ta đang ở ngưỡng của những nâng cấp đáng kể. Airflow sẽ tăng thêm năng lực, dựa trên lượng người biết đến khổng lồ của nó. Những tay chơi mới như **Dagster** và **Prefect** sẽ cạnh tranh bằng cách xây lại kiến trúc orchestration từ đầu. Thế hệ nền tảng orchestration kế tiếp sẽ có khả năng tích hợp dữ liệu và **data awareness** tốt hơn: chúng sẽ tích hợp với data cataloging và lineage, và nhờ đó "hiểu dữ liệu" hơn nhiều. Ngoài ra, nền tảng orchestration sẽ xây năng lực **IaC** (tương tự Terraform) và tính năng **code deployment** (như GitHub Actions và Jenkins). Điều này cho phép kỹ sư viết code một pipeline rồi giao nó cho nền tảng orchestration để tự động build, test, deploy và monitor. Kỹ sư sẽ có thể viết đặc tả hạ tầng ngay trong pipeline; hạ tầng và dịch vụ còn thiếu (ví dụ Snowflake database, Databricks cluster và Amazon Kinesis stream) sẽ được deploy ở lần chạy đầu tiên của pipeline.
- **Live data.** Cũng sẽ có cải tiến lớn trong lĩnh vực _live data_ — ví dụ streaming pipeline và database có khả năng ingest và query dữ liệu streaming. Trước đây, xây một streaming DAG là quá trình cực kỳ phức tạp với gánh nặng vận hành liên tục rất cao (xem chương 8). Những công cụ như **Apache Pulsar** chỉ ra hướng tới một tương lai trong đó streaming DAG có thể được deploy với các transformation phức tạp bằng code tương đối đơn giản. Đã có sự xuất hiện của các managed stream processor (như **Amazon Kinesis Data Analytics** và **Google Cloud Dataflow**), nhưng sẽ có một thế hệ công cụ orchestration mới để quản lý các dịch vụ này, ghép nối chúng với nhau và giám sát chúng. Live data được bàn tiếp ở phần "The Live Data Stack" (trang 385 của sách).

**Ý nghĩa với data engineer.** Như chương đã lập luận, vai trò của data engineer sẽ không mất đi mà sẽ tiến hóa đáng kể. Để so sánh: hệ điều hành và framework di động ngày càng tinh vi đã không xóa bỏ lập trình viên ứng dụng di động; thay vào đó, họ giờ có thể tập trung xây những ứng dụng chất lượng tốt hơn, tinh vi hơn. Tác giả kỳ vọng diễn biến tương tự với data engineering khi mô hình cloud-scale data OS tăng interoperability và sự đơn giản trên nhiều ứng dụng và hệ thống.

## Enterprisey data engineering và các vai trò biến đổi   ^[fundamentals-of-data-engineering#s657-s658]

**"Enterprisey" data engineering.** Việc công cụ dữ liệu ngày càng đơn giản cùng sự xuất hiện và được ghi chép lại của các best practice có nghĩa là data engineering sẽ trở nên **"enterprisey"** hơn (sách dẫn bài của Ben Rogojan, "Three Data Engineering Experts Share Their Thoughts on Where Data Is Headed", _Better Programming_, 27/5/2021). Tác giả biết chữ này sẽ khiến nhiều người đọc "nhăn mặt dữ dội": với một số người, chữ _enterprise_ gợi lên những cơn ác mộng kiểu Kafka về các ủy ban vô danh mặc áo sơ mi xanh hồ cứng và quần kaki, thủ tục hành chính bất tận (red tape), và các dự án phát triển quản lý theo waterfall với tiến độ liên tục trễ và ngân sách phình to. Tóm lại, có người đọc "enterprise" và hình dung một nơi vô hồn, nơi đổi mới tới để chết.

May mắn là tác giả không nói về điều đó; họ nói về những điều _tốt_ mà các công ty lớn làm với dữ liệu — **management, operations, governance** và những thứ "nhàm chán" khác. Ta đang sống trong **thời hoàng kim của các công cụ data management "enterprisey"**. Các công nghệ và thực hành từng chỉ dành cho những tổ chức khổng lồ đang dần "chảy xuống" phía dưới. Những phần từng khó của big data và streaming data giờ phần lớn đã được trừu tượng hóa, và trọng tâm chuyển sang sự dễ dùng, interoperability và các cải tiến khác.

Điều này cho phép data engineer làm việc trên tooling mới tìm thấy cơ hội trong các abstraction của **data management, DataOps** và mọi undercurrent khác của data engineering. Data engineer sẽ trở nên "enterprisey" — và điều này dẫn sang ý tiếp theo.

**Chức danh và trách nhiệm sẽ biến đổi.** Dù data engineering lifecycle sẽ không đi đâu trong tương lai gần, ranh giới giữa **software engineering, data engineering, data science và ML engineering** ngày càng mờ nhạt.

- **Data scientist thành data engineer một cách tự nhiên.** Giống chính các tác giả, nhiều data scientist được biến thành data engineer qua một quá trình tự nhiên: được giao làm "data science" nhưng thiếu công cụ để làm việc, họ nhận luôn việc thiết kế và xây hệ thống phục vụ data engineering lifecycle.
- **Sự đơn giản đi lên stack.** Khi sự đơn giản dịch chuyển lên trên stack, data scientist sẽ dành phần thời gian nhỏ hơn cho việc thu thập và "munging" dữ liệu. Nhưng xu hướng này không dừng ở data scientist: đơn giản hóa cũng có nghĩa là data engineer sẽ dành ít thời gian hơn cho các tác vụ cấp thấp trong lifecycle (quản lý server, cấu hình, v.v.), và data engineering "enterprisey" sẽ ngày càng phổ biến.
- **Vai trò mới giữa ML engineering và data engineering.** Khi dữ liệu gắn chặt hơn vào quy trình của mọi doanh nghiệp, sẽ xuất hiện những vai trò mới trong lĩnh vực dữ liệu và thuật toán. Một khả năng là một vai trò nằm giữa ML engineering và data engineering. Khi bộ công cụ ML dễ dùng hơn và các dịch vụ ML managed trên cloud tăng năng lực, ML đang chuyển từ khám phá ad hoc và phát triển model sang trở thành một **kỷ luật vận hành** (operational discipline). Người kỹ sư thiên về ML đứng giữa ranh giới này sẽ biết thuật toán, kỹ thuật ML, tối ưu model, giám sát model và giám sát dữ liệu. Tuy nhiên vai trò chính của họ là tạo ra hoặc sử dụng các hệ thống **tự động train model, giám sát hiệu năng và vận hành hóa toàn bộ quy trình ML** cho những loại model đã được hiểu rõ. Họ cũng sẽ giám sát data pipeline và chất lượng dữ liệu, chồng lấn sang phạm vi hiện tại của data engineering. Trong khi đó, ML engineer sẽ chuyên hóa hơn để làm các loại model gần với nghiên cứu và chưa được hiểu rõ.
- **Giao thoa software engineering — data engineering.** Một vùng khác mà chức danh có thể biến đổi là giao điểm giữa software engineering và data engineering. Động lực của xu hướng này là **data applications** — các ứng dụng pha trộn phần mềm truyền thống với analytics. Software engineer sẽ cần hiểu data engineering sâu hơn nhiều, phát triển chuyên môn về streaming, data pipeline, data modeling và data quality. Ta sẽ vượt qua cách làm **"ném qua tường"** (throw it over the wall) đang phổ biến hiện nay. Data engineer sẽ được tích hợp vào các đội phát triển ứng dụng, còn lập trình viên phần mềm sẽ có thêm kỹ năng data engineering. Ranh giới giữa hệ thống backend của ứng dụng và công cụ data engineering cũng sẽ được hạ thấp, với sự tích hợp sâu thông qua **streaming và event-driven architecture**.

## Từ Modern Data Stack đến Live Data Stack   ^[fundamentals-of-data-engineering#s659-s660]

**MDS không thực sự "modern".** Tác giả nói thẳng: modern data stack (MDS) không hiện đại đến thế. Họ ghi nhận MDS vì đã mang một loạt công cụ dữ liệu mạnh tới số đông, hạ giá thành, và trao quyền cho data analyst tự kiểm soát data stack của mình. Sự lên ngôi của ELT, cloud data warehouse và việc trừu tượng hóa các SaaS data pipeline chắc chắn đã thay đổi cuộc chơi cho nhiều công ty, mở ra năng lực mới cho BI, analytics và data science.

Dù vậy, về cơ bản MDS là **đóng gói lại các thực hành data warehouse cũ** bằng công nghệ cloud và SaaS hiện đại; vì MDS được xây quanh mô hình cloud data warehouse, nó có một số **hạn chế nghiêm trọng** khi so với tiềm năng của các ứng dụng dữ liệu real-time thế hệ mới. Theo quan điểm của tác giả, thế giới đang đi xa hơn việc dùng analytics và data science nội bộ dựa trên data warehouse, tiến tới **vận hành toàn bộ doanh nghiệp và ứng dụng theo real-time** bằng các real-time database thế hệ mới.

**Động lực của sự tiến hóa.** Trong nhiều trường hợp, analytics (BI và operational analytics) sẽ bị thay thế bởi **automation**. Hiện nay đa số dashboard và report trả lời các câu hỏi về _what_ (cái gì) và _when_ (khi nào). Hãy tự hỏi: "Nếu tôi đang hỏi một câu _what_ hay _when_, tôi sẽ làm hành động gì tiếp theo?" Nếu hành động đó lặp đi lặp lại, nó là ứng viên để tự động hóa. Tại sao phải nhìn một report để quyết định có hành động hay không, khi ta có thể tự động hóa hành động dựa trên các sự kiện ngay khi chúng xảy ra?

**Real-time data application thực thụ.** Và chuyện còn đi xa hơn thế. Vì sao dùng các sản phẩm như **TikTok, Uber, Google hay DoorDash** lại có cảm giác như phép màu? Với người dùng, chỉ là một cú click để xem video ngắn, gọi xe hay đặt đồ ăn, hoặc tìm một kết quả tìm kiếm, nhưng phía sau có rất nhiều thứ đang diễn ra. Các sản phẩm này là ví dụ của **ứng dụng dữ liệu real-time thực thụ**, đưa ra hành động người dùng cần chỉ bằng một cú click trong khi thực hiện xử lý dữ liệu và ML cực kỳ tinh vi ở phía sau với độ trễ rất nhỏ. Hiện nay mức độ tinh vi này bị "khóa" sau các công nghệ tự xây của các công ty công nghệ lớn, nhưng sự tinh vi và sức mạnh này đang được **dân chủ hóa**, tương tự cách MDS đã mang cloud-scale data warehouse và pipeline tới số đông. Thế giới dữ liệu sẽ sớm trở nên **"live"**.

**The Live Data Stack.** Sự dân chủ hóa các công nghệ real-time sẽ dẫn tới **người kế nhiệm của MDS**: _live data stack_ sẽ sớm trở nên dễ tiếp cận và phổ biến khắp nơi. Live data stack, minh họa ở **Figure 11-1** (chú thích hình: trong live data stack, dữ liệu và "trí thông minh" di chuyển real-time giữa ứng dụng và các hệ thống hỗ trợ), sẽ **hợp nhất real-time analytics và ML vào ứng dụng** bằng công nghệ streaming, bao trùm toàn bộ data lifecycle — từ source system của ứng dụng, tới xử lý dữ liệu, tới ML, rồi quay trở lại.

Giống như MDS đã tận dụng cloud và mang công nghệ data warehouse và pipeline on-premises tới số đông, live data stack lấy các công nghệ ứng dụng dữ liệu real-time đang được dùng ở các công ty công nghệ hàng đầu và đưa chúng tới **công ty mọi quy mô** dưới dạng các dịch vụ cloud dễ dùng. Điều này sẽ mở ra một thế giới khả năng mới để tạo trải nghiệm người dùng tốt hơn nữa và giá trị kinh doanh.

## Streaming pipelines và real-time analytical databases   ^[fundamentals-of-data-engineering#s661]

**Bounded và unbounded.** MDS tự giới hạn ở các kỹ thuật batch coi dữ liệu là **bounded** (có giới hạn). Ngược lại, ứng dụng dữ liệu real-time coi dữ liệu là một dòng **unbounded**, liên tục. **Streaming pipelines** và **real-time analytical databases** là hai công nghệ lõi sẽ hỗ trợ cuộc chuyển dịch từ MDS sang live data stack. Các công nghệ này đã có từ lâu, nhưng các dịch vụ cloud managed đang trưởng thành nhanh chóng sẽ khiến chúng được triển khai rộng rãi hơn nhiều.

**Streaming tăng trưởng mạnh, gắn với giá trị kinh doanh.** Công nghệ streaming sẽ tiếp tục tăng trưởng cực mạnh trong tương lai gần, song song với việc tập trung rõ hơn vào tính hữu dụng kinh doanh của dữ liệu streaming. Cho tới nay, hệ thống streaming thường bị đối xử như một **"món đồ mới lạ đắt tiền"** hoặc một **"ống dẫn ngu"** (dumb pipe) để chuyển dữ liệu từ A sang B. Trong tương lai, streaming sẽ biến đổi tận gốc công nghệ của tổ chức và quy trình kinh doanh; data architect và data engineer sẽ dẫn dắt những thay đổi căn bản này.

**Real-time analytical database.** Loại database này cho phép vừa **ingest nhanh** vừa **query dưới một giây** trên dữ liệu đó. Dữ liệu này có thể được làm giàu hoặc kết hợp với các dataset lịch sử. Khi kết hợp với một streaming pipeline và automation, hoặc một dashboard có khả năng real-time analytics, cả một tầng khả năng mới được mở ra. Ta không còn bị trói buộc bởi các quy trình ELT chạy chậm, cập nhật mỗi 15 phút, hay các bộ phận chậm chạp khác; dữ liệu di chuyển thành một dòng liên tục. Khi streaming ingestion ngày càng phổ biến, batch ingestion sẽ ngày càng hiếm. Tại sao phải tạo một nút thắt batch ngay ở đầu data pipeline? Rồi sẽ đến lúc ta nhìn batch ingestion giống như cách ta nhìn **modem dial-up** ngày nay.

**STL — "trở lại tương lai" cho transformation.** Cùng với sự trỗi dậy của stream, tác giả dự đoán một khoảnh khắc **"back-to-the-future"** cho data transformation: ta sẽ rời ELT — transformation bên trong database — để chuyển sang thứ trông giống ETL hơn. Tác giả tạm gọi nó là **_stream, transform, and load_ (STL)**. Trong bối cảnh streaming, extraction là một quá trình liên tục, không ngừng. Tất nhiên batch transformation sẽ không biến mất hoàn toàn: batch vẫn rất hữu ích cho train model, báo cáo hàng quý và nhiều việc khác. Nhưng **streaming transformation sẽ trở thành chuẩn mực**.

**OLAP database chuyên cho streaming.** Data warehouse và data lake rất tốt để chứa lượng lớn dữ liệu và chạy ad hoc query, nhưng chúng không được tối ưu tốt cho data ingestion độ trễ thấp hay query trên dữ liệu di chuyển nhanh. Live data stack sẽ được vận hành bởi các **OLAP database được thiết kế riêng cho streaming**. Ngày nay các database như **Druid, ClickHouse, Rockset và Firebolt** đang dẫn đầu trong việc làm backend cho thế hệ ứng dụng dữ liệu tiếp theo. Tác giả kỳ vọng công nghệ streaming sẽ tiếp tục tiến hóa nhanh và các công nghệ mới sẽ nở rộ.

**Data modeling chín muồi cho đột phá.** Một lĩnh vực khác mà tác giả cho là đã chín muồi để bị phá vỡ là **data modeling**, nơi chưa có đổi mới nghiêm túc nào kể từ đầu những năm 2000. Các kỹ thuật data modeling hướng batch truyền thống học ở chương 8 không phù hợp với dữ liệu streaming. Các kỹ thuật data modeling mới sẽ diễn ra **không phải bên trong data warehouse mà ở chính các hệ thống sinh ra dữ liệu**. Tác giả kỳ vọng data modeling sẽ bao gồm một dạng **upstream definitions layer** — gồm semantics, metrics, lineage và data definitions (xem chương 9) — bắt đầu từ nơi dữ liệu được tạo ra trong ứng dụng. Modeling cũng sẽ diễn ra **ở mọi stage** khi dữ liệu chảy qua và tiến hóa trong toàn bộ lifecycle.

## Hợp nhất dữ liệu, ứng dụng và ML   ^[fundamentals-of-data-engineering#s662-s663]

**The Fusion of Data with Applications.** Tác giả kỳ vọng cuộc cách mạng tiếp theo sẽ là sự **hợp nhất tầng ứng dụng và tầng dữ liệu**. Hiện nay ứng dụng nằm ở một chỗ, còn MDS nằm ở chỗ khác. Tệ hơn, dữ liệu được tạo ra mà không hề tính tới việc nó sẽ được dùng cho analytics thế nào. Hệ quả là cần rất nhiều **"băng keo"** để các hệ thống nói chuyện được với nhau. Cách thiết lập chắp vá, rời rạc theo silo này vừa vụng về vừa cồng kềnh.

Sắp tới, **application stack sẽ là data stack, và ngược lại**. Ứng dụng sẽ tích hợp automation và ra quyết định real-time, được vận hành bởi streaming pipeline và ML. Data engineering lifecycle không nhất thiết thay đổi, nhưng **thời gian giữa các stage của lifecycle sẽ rút ngắn mạnh**. Sẽ có nhiều đổi mới trong các công nghệ và thực hành mới giúp cải thiện trải nghiệm xây dựng live data stack. Nên chú ý tới các công nghệ database mới nổi được thiết kế để xử lý **hỗn hợp use case OLTP và OLAP**; **feature store** cũng có thể đóng vai trò tương tự cho các use case ML.

**The Tight Feedback Between Applications and ML.** Một lĩnh vực khác khiến tác giả hào hứng là sự hợp nhất giữa ứng dụng và ML. Hiện nay ứng dụng và ML là các hệ thống rời rạc, giống như ứng dụng và analytics: software engineer làm việc của họ ở bên này, data scientist và ML engineer làm việc của họ ở bên kia.

ML rất hợp với những tình huống mà dữ liệu được sinh ra với tốc độ và khối lượng cao tới mức con người không thể xử lý bằng tay. Khi kích thước và tốc độ (velocity) của dữ liệu tăng, điều này áp dụng cho **mọi tình huống**. Khối lượng lớn dữ liệu di chuyển nhanh, đi kèm workflow và hành động tinh vi, là ứng viên cho ML. Khi các **vòng phản hồi dữ liệu** (data feedback loop) ngắn lại, tác giả dự đoán hầu hết ứng dụng sẽ tích hợp ML. Khi dữ liệu di chuyển nhanh hơn, vòng phản hồi giữa ứng dụng và ML sẽ chặt hơn. Các ứng dụng trong live data stack thông minh và có khả năng thích nghi real-time với thay đổi của dữ liệu. Điều này tạo ra một **vòng lặp các ứng dụng ngày càng thông minh hơn** và giá trị kinh doanh ngày càng tăng.

## Dark matter data: spreadsheet   ^[fundamentals-of-data-engineering#s664]

Sau khi bàn về dữ liệu di chuyển nhanh và cách vòng phản hồi co lại khi ứng dụng, dữ liệu và ML làm việc gần nhau hơn, tác giả thừa nhận phần này có vẻ lạc lõng, nhưng cần nói về một thứ bị phớt lờ rộng rãi trong thế giới dữ liệu hiện nay, đặc biệt là bởi các kỹ sư.

**Nền tảng dữ liệu được dùng rộng rãi nhất là gì?** Đó là **spreadsheet** khiêm tốn. Tùy theo ước tính bạn đọc, cơ sở người dùng của spreadsheet nằm trong khoảng **700 triệu đến 2 tỷ người**. Spreadsheet là **"dark matter" (vật chất tối) của thế giới dữ liệu**: rất nhiều hoạt động data analytics chạy trong spreadsheet và không bao giờ đi vào các hệ thống dữ liệu tinh vi mà sách mô tả. Ở nhiều tổ chức, spreadsheet xử lý báo cáo tài chính, supply-chain analytics, và thậm chí cả CRM.

**Bản chất của spreadsheet.** Về cốt lõi, _spreadsheet_ là một **ứng dụng dữ liệu tương tác hỗ trợ analytics phức tạp**. Khác với các công cụ thuần code như **pandas** (Python Data Analysis Library), spreadsheet tiếp cận được với cả một phổ người dùng — từ người chỉ biết mở file và xem report tới các power user có thể viết script xử lý dữ liệu theo kiểu thủ tục tinh vi. Cho tới nay, các BI tool đã **thất bại trong việc mang mức tương tác tương đương lên database**: người dùng tương tác qua UI thường chỉ giới hạn ở việc slice-and-dice dữ liệu trong những "rào chắn" nhất định, chứ không phải analytics có thể lập trình tổng quát.

**Dự đoán.** Tác giả dự đoán sẽ xuất hiện một lớp công cụ mới kết hợp năng lực analytics tương tác của spreadsheet với sức mạnh backend của các hệ thống **cloud OLAP**. Thực tế đã có một số ứng viên đang tham gia cuộc đua. Người chiến thắng cuối cùng trong hạng mục sản phẩm này có thể tiếp tục dùng mô hình spreadsheet, hoặc có thể định nghĩa những kiểu giao diện hoàn toàn mới để tương tác với dữ liệu.

## Kết luận   ^[fundamentals-of-data-engineering#s665]

**Nhìn lại hành trình.** Tác giả cảm ơn người đọc đã cùng đi qua hành trình data engineering: kiến trúc tốt, các stage của data engineering lifecycle, best practice về security, và các chiến lược chọn công nghệ trong thời kỳ lĩnh vực vẫn thay đổi với tốc độ phi thường. Chương này trình bày những suy đoán "hoang dã" của họ về tương lai gần và trung hạn.

**Dự đoán nào chắc, dự đoán nào suy đoán.**
- Một số khía cạnh trong dự đoán đứng trên nền tương đối vững: **sự đơn giản hóa của công cụ managed** và **sự trỗi dậy của data engineering "enterprisey"** đã diễn ra từng ngày trong lúc tác giả viết sách.
- Các dự đoán khác mang tính suy đoán hơn nhiều: tác giả thấy dấu hiệu của một **live data stack** đang hình thành, nhưng điều này kéo theo một sự thay đổi mô hình (paradigm shift) lớn cho cả từng kỹ sư lẫn tổ chức tuyển dụng họ. Có thể xu hướng hướng tới dữ liệu real-time sẽ **lại chững lần nữa**, và đa số công ty tiếp tục tập trung vào batch processing cơ bản.
- Chắc chắn còn những xu hướng khác mà tác giả hoàn toàn không nhận ra. Sự tiến hóa của công nghệ bao gồm những tương tác phức tạp giữa công nghệ và văn hóa — cả hai đều khó đoán.

**Sách là một "travel guide".** Data engineering là một chủ đề rộng lớn; sách không thể đi sâu kỹ thuật vào từng mảng riêng lẻ, nhưng tác giả hy vọng đã tạo ra một dạng **cẩm nang du lịch** giúp data engineer hiện tại, data engineer tương lai và những người làm việc cạnh lĩnh vực này tìm đường trong một lĩnh vực đang biến động. Lời khuyên để tiếp tục tự khám phá:
- Khi phát hiện chủ đề và ý tưởng thú vị trong sách, hãy tiếp tục cuộc trò chuyện như một phần của **cộng đồng**.
- Tìm các **chuyên gia lĩnh vực** có thể giúp khám phá điểm mạnh và cạm bẫy của các công nghệ, thực hành đang thời thượng.
- Đọc rộng từ các **sách, blog post và paper** mới nhất.
- Tham gia **meetup** và nghe các bài **talk**.
- **Đặt câu hỏi** và **chia sẻ** chuyên môn của chính mình.
- Theo dõi **thông báo của vendor** để cập nhật diễn biến mới nhất, nhưng tiếp nhận mọi tuyên bố với một sự hoài nghi lành mạnh ("a healthy grain of salt").

**Từ chọn công nghệ tới áp dụng.** Qua quá trình đó, bạn có thể chọn công nghệ. Bước tiếp theo là **áp dụng công nghệ và phát triển chuyên môn** — có thể với vai trò individual contributor, có thể là trưởng nhóm trong team, có thể trên toàn bộ một tổ chức công nghệ. Trong lúc làm vậy, đừng quên các mục tiêu lớn hơn của data engineering: tập trung vào lifecycle, vào phục vụ khách hàng — cả nội bộ lẫn bên ngoài — vào doanh nghiệp, vào serving và vào các mục tiêu lớn hơn của bạn.

**Người đọc định hình tương lai.** Về tương lai, nhiều người đọc sẽ góp phần quyết định điều gì đến tiếp theo. Xu hướng công nghệ không chỉ được định hình bởi người tạo ra công nghệ nền tảng mà còn bởi những người **áp dụng và sử dụng nó hiệu quả**: **dùng công cụ thành công quan trọng ngang với tạo ra công cụ**. Hãy tìm cơ hội áp dụng công nghệ real-time để cải thiện trải nghiệm người dùng, tạo giá trị và định nghĩa những loại ứng dụng hoàn toàn mới. Chính kiểu ứng dụng thực tế này sẽ biến _live data stack_ thành một chuẩn mới của ngành — hoặc có lẽ một xu hướng công nghệ mới khác mà tác giả không nhận ra sẽ chiến thắng.

Cuối cùng, tác giả chúc người đọc một sự nghiệp thú vị. Họ chọn làm data engineering, làm tư vấn và viết cuốn sách này không đơn giản vì nó hợp thời, mà vì nó cuốn hút; họ hy vọng đã truyền tải được phần nào niềm vui mà họ tìm thấy khi làm việc trong lĩnh vực này.

## Liên kết
- [[#Công cụ đơn giản hơn, độ phức tạp giảm]] **EXPLAINS** → [[#Lifecycle vẫn tồn tại]] — công cụ dễ hơn khiến DE dịch lên chuỗi giá trị chứ không biến mất
- [[#Công cụ đơn giản hơn, độ phức tạp giảm]] **PREREQUISITE_OF** → [[#Enterprisey data engineering và các vai trò biến đổi]] — đơn giản hóa công cụ dẫn tới DE "enterprisey" và vai trò biến đổi
- [[#Từ Modern Data Stack đến Live Data Stack]] **CONTRASTS_WITH** → [[#Streaming pipelines và real-time analytical databases]] — MDS batch/bounded đối lập streaming/unbounded
- [[#Streaming pipelines và real-time analytical databases]] **DETAILS** → [[#Từ Modern Data Stack đến Live Data Stack]] — hai công nghệ lõi của live data stack
- [[#Hợp nhất dữ liệu, ứng dụng và ML]] **USES** → [[#Streaming pipelines và real-time analytical databases]] — automation real-time trong ứng dụng dựa trên streaming pipeline và ML
- [[#Cloud-scale data OS và interoperability]] **DETAILS** → [[#Công cụ đơn giản hơn, độ phức tạp giảm]] — tầng trừu tượng tiếp theo sau khi các dịch vụ đã đơn giản hóa

## Key Takeaways
- Lifecycle và undercurrents là phần ít thay đổi; DE không biến mất mà làm việc cấp cao hơn.
- Managed services, managed open source và connector (Fivetran, Airbyte) giảm mạnh độ phức tạp.
- Cloud hướng tới "data OS": chuẩn interoperability (object storage, Parquet/Avro, metadata catalog thay Hive Metastore), orchestration data-aware có IaC/CI-CD.
- Data engineering "enterprisey" (management, governance, DataOps); vai trò mới giữa ML và DE; software engineer học DE.
- Live data stack thay MDS: streaming pipeline + real-time OLAP (Druid, ClickHouse, Rockset, Firebolt), STL thay ELT, modeling dời lên upstream.
- Spreadsheet là "dark matter" của dữ liệu; sẽ có công cụ kết hợp spreadsheet với cloud OLAP.

## Liên quan
- [[transformations]] — streaming DAG phức tạp và nặng vận hành được bàn ở chương 8
- [[data-modeling]] — kỹ thuật modeling batch chương 8 được cho là không hợp streaming
- [[serving-data]] — semantics, metrics, lineage, data definitions (chương 9) là nền cho upstream definitions layer

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 11
