---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s9-s15, fundamentals-of-data-engineering#s23-s60]
updated: 2026-12-02
---

# Data engineering là gì: định nghĩa, lịch sử, kỹ năng và vị trí trong tổ chức

Lời nói đầu và chương 1 của *Fundamentals of Data Engineering*: cuốn sách tập trung vào khái niệm nền tảng (data engineering lifecycle) thay vì một công cụ cụ thể, theo hướng cloud-first. Chương 1 định nghĩa data engineering và data engineer, kể lại quá trình tiến hóa từ data warehousing qua big data tới "data lifecycle engineer", mô tả kỹ năng theo mức data maturity của công ty, hai kiểu data engineer (Type A / Type B) và các bên liên quan — kỹ thuật lẫn lãnh đạo business — mà data engineer làm việc cùng.

## Bối cảnh và phạm vi cuốn sách   ^[fundamentals-of-data-engineering#s9-s11]

**Cuốn sách ra đời thế nào.** Nguồn gốc của sách nằm ở chính hành trình của hai tác giả đi từ data science sang data engineering. Họ hay đùa gọi mình là *recovering data scientists* ("những data scientist đang hồi phục"): cả hai đều từng được giao các dự án data science, rồi chật vật để thực hiện chúng vì thiếu một nền móng đúng đắn. Hành trình vào data engineering của họ bắt đầu khi họ nhận làm các việc data engineering để xây chính nền móng và hạ tầng đó.

Khi data science lên ngôi, các công ty chi tiêu rất mạnh tay để tuyển nhân tài data science với hy vọng thu về lợi ích lớn. Nhưng rất thường xuyên, data scientist lại vật lộn với những vấn đề cơ bản mà nền tảng và quá trình đào tạo của họ không hề đề cập: **thu thập dữ liệu (data collection), làm sạch dữ liệu (data cleansing), truy cập dữ liệu (data access), biến đổi dữ liệu (data transformation) và hạ tầng dữ liệu (data infrastructure)**. Đây chính là những vấn đề mà data engineering hướng tới giải quyết.

**Sách *không* phải là gì.** Đây không phải là sách về làm data engineering bằng một tool, công nghệ hay platform cụ thể. Có nhiều sách rất tốt tiếp cận các công nghệ data engineering theo góc nhìn đó, nhưng chúng có "hạn sử dụng" ngắn. Thay vào đó, sách tập trung vào các **khái niệm nền tảng** đằng sau data engineering.

**Sách nói về điều gì.** Sách muốn lấp một khoảng trống trong nội dung và tài liệu data engineering hiện có. Tài liệu kỹ thuật về từng tool, từng công nghệ thì không thiếu, nhưng người làm nghề lại khó hiểu cách **ghép các thành phần đó thành một tổng thể mạch lạc** áp dụng được trong thực tế. Sách "nối các điểm" (connects the dots) của toàn bộ data lifecycle end-to-end: chỉ ra cách khâu nối nhiều công nghệ lại với nhau để phục vụ nhu cầu của các data consumer downstream như analyst, data scientist và machine learning engineer. Sách đóng vai trò **bổ trợ** cho các sách O'Reilly đi vào chi tiết từng công nghệ, platform và ngôn ngữ lập trình.

**Ý tưởng lớn** của sách là *data engineering lifecycle*: data generation, storage, ingestion, transformation và serving. Từ buổi bình minh của dữ liệu, vô số công nghệ cụ thể và sản phẩm của vendor đã lên rồi xuống, nhưng các giai đoạn của data engineering lifecycle về cơ bản vẫn giữ nguyên. Với khung này, người đọc sẽ có hiểu biết vững để áp dụng công nghệ vào các bài toán business thực tế.

**Hai trục nguyên tắc.** Mục tiêu của tác giả là vạch ra các nguyên tắc trải theo hai trục:

1. Chưng cất data engineering thành những nguyên tắc bao trùm được *mọi công nghệ liên quan* (any relevant technology).
2. Đưa ra những nguyên tắc chịu được *thử thách của thời gian*. Tác giả hy vọng các ý tưởng này phản ánh bài học rút ra qua những biến động công nghệ dữ liệu của **hai mươi năm qua**, và khung tư duy của họ sẽ còn hữu ích **một thập kỷ hoặc lâu hơn** trong tương lai.

**Cloud-first, không ngại ngần.** Tác giả nói rõ họ chọn cách tiếp cận cloud-first một cách "không xin lỗi". Họ coi cloud là một bước phát triển mang tính chuyển đổi căn bản, sẽ tồn tại hàng thập kỷ; phần lớn hệ thống và workload dữ liệu on-premises rồi sẽ chuyển sang cloud hosting. Sách giả định hạ tầng và hệ thống là *ephemeral* (tạm thời) và *scalable* (mở rộng được), và data engineer sẽ nghiêng về triển khai các managed service trên cloud. Dù vậy, phần lớn khái niệm trong sách vẫn chuyển được sang môi trường không phải cloud.

## Độc giả và kiến thức tiên quyết   ^[fundamentals-of-data-engineering#s12-s13]

| Nhóm | Ai |
| --- | --- |
| Chính | Người làm kỹ thuật: software engineer mid/senior, data scientist, analyst muốn chuyển sang data engineering; data engineer đang đi sâu một công nghệ muốn có góc nhìn toàn diện |
| Phụ | Stakeholder cạnh đội kỹ thuật: trưởng nhóm data có nền kỹ thuật, giám đốc data warehousing muốn chuyển on-prem lên cloud |

Cụ thể hơn: độc giả chính là những người làm kỹ thuật — software engineer từ mức mid tới senior, data scientist hoặc analyst đang muốn chuyển sang data engineering; hoặc những data engineer đang làm sâu bên trong "ruột" của một vài công nghệ cụ thể nhưng muốn phát triển góc nhìn toàn diện hơn. Độc giả phụ là các data stakeholder làm việc sát cạnh người làm kỹ thuật — ví dụ một trưởng nhóm data có nền kỹ thuật đang quản lý một đội data engineer, hay một giám đốc data warehousing muốn chuyển từ công nghệ on-premises sang giải pháp trên cloud.

Lý tưởng nhất, người đọc là người tò mò và muốn học. Họ cập nhật công nghệ và xu hướng dữ liệu bằng cách đọc sách, bài viết về data warehousing/data lake, hệ thống batch và streaming, orchestration, modeling, management, analysis, các bước phát triển của công nghệ cloud… Sách sẽ giúp họ đan những gì đã đọc thành một bức tranh hoàn chỉnh về data engineering, xuyên qua các công nghệ và paradigm.

**Kiến thức tiên quyết.** Sách giả định người đọc khá quen thuộc với các loại hệ thống dữ liệu gặp trong môi trường doanh nghiệp; có hiểu biết nhất định về SQL và Python (hoặc một ngôn ngữ lập trình khác); và có kinh nghiệm với dịch vụ cloud. Gợi ý của tác giả:

- **Luyện Python và SQL**: có rất nhiều tài nguyên cho người muốn trở thành data engineer — tài liệu trực tuyến miễn phí (blog post, trang tutorial, video YouTube), và mỗi năm có nhiều sách Python mới được xuất bản.
- **Thực hành trên cloud**: cloud mang lại cơ hội chưa từng có để thực hành với data tool. Nên mở tài khoản các dịch vụ như AWS, Azure, Google Cloud Platform, Snowflake, Databricks… Nhiều platform có lựa chọn *free tier*, nhưng người đọc cần theo dõi chi phí sát sao, làm việc với lượng dữ liệu nhỏ và cluster một node khi học.
- **Vượt rào cản "chưa có việc data đầu tiên"**: làm quen với hệ thống dữ liệu doanh nghiệp khi không ở trong doanh nghiệp vẫn là việc khó, tạo ra rào cản cho người chưa có công việc data đầu tiên; sách có thể giúp phần này. Người mới (data novice) nên đọc lần đầu để nắm ý tưởng ở mức cao, rồi xem tài liệu trong mục **Additional Resources** cuối mỗi chương. Ở lần đọc thứ hai, ghi lại mọi thuật ngữ và công nghệ còn lạ, rồi dùng Google, Wikipedia, blog post, video YouTube và site của vendor để làm quen với thuật ngữ mới và lấp các lỗ hổng hiểu biết.

## Mục tiêu học tập và cấu trúc sách   ^[fundamentals-of-data-engineering#s14-s15]

Sách nhằm giúp người đọc xây một nền móng vững để giải các bài toán data engineering thực tế. Đọc xong, người đọc sẽ **hiểu**:

- Data engineering tác động thế nào tới vai trò hiện tại của mình (data scientist, software engineer hay data team lead).
- Cách vượt qua marketing hype để chọn đúng công nghệ, data architecture và quy trình.
- Cách dùng data engineering lifecycle để thiết kế và xây một kiến trúc robust.
- Best practice cho từng giai đoạn của data lifecycle.

Và sẽ **làm được**:

- Đưa các nguyên tắc data engineering vào vai trò hiện tại (data scientist, analyst, software engineer, data team lead…).
- Ghép nối nhiều công nghệ cloud để phục vụ nhu cầu của data consumer downstream.
- Đánh giá các bài toán data engineering bằng một framework best practice end-to-end.
- Đưa data governance và security vào xuyên suốt data engineering lifecycle.

**Cấu trúc sách** gồm bốn phần:

| Phần | Nội dung |
| --- | --- |
| Part I — Foundation and Building Blocks | Ch1 định nghĩa; Ch2 lifecycle; Ch3 *good architecture*; Ch4 framework chọn công nghệ (công nghệ và kiến trúc là hai chủ đề khác nhau, hay bị lẫn) |
| Part II — Lifecycle in Depth | Mỗi giai đoạn (generation, storage, ingestion, transformation, serving) một chương — "trái tim" của sách |
| Part III — Security, Privacy, Future | Ch10 security & privacy (hacking vì lợi nhuận, tấn công do nhà nước bảo trợ; GDPR, CCPA — thời "privacy nihilism" đã hết); Ch11 dự đoán (mang tính suy đoán) về tương lai |
| Appendix A, B | Serialization & compression; cloud networking |

- **Part I, "Foundation and Building Blocks"**: Chương 1 định nghĩa data engineering, Chương 2 vạch ra data engineering lifecycle, Chương 3 bàn về *good architecture*, Chương 4 giới thiệu framework để chọn đúng công nghệ — tác giả thường thấy công nghệ và kiến trúc bị đánh đồng, trong khi thực ra đây là hai chủ đề rất khác nhau.
- **Part II, "The Data Engineering Lifecycle in Depth"**: xây trên Chương 2 để trình bày sâu lifecycle; mỗi giai đoạn — data generation, storage, ingestion, transformation và serving — có một chương riêng. Part II được coi là trái tim của cuốn sách, các chương khác tồn tại để hỗ trợ những ý tưởng cốt lõi ở đây.
- **Part III, "Security, Privacy, and the Future of Data Engineering"**: các chủ đề bổ sung. Chương 10 bàn *security và privacy*. Security luôn là phần quan trọng của nghề data engineering, nhưng càng trở nên then chốt với sự trỗi dậy của hacking vì lợi nhuận và tấn công mạng do nhà nước bảo trợ. Còn privacy: thời kỳ "privacy nihilism" (coi nhẹ quyền riêng tư) của doanh nghiệp đã chấm dứt — không công ty nào muốn thấy tên mình xuất hiện trên tiêu đề một bài báo về cách xử lý privacy cẩu thả. Xử lý dữ liệu cá nhân thiếu cẩn trọng còn có thể kéo theo hậu quả pháp lý lớn khi có GDPR, CCPA và các quy định khác. Tóm lại, security và privacy phải là ưu tiên hàng đầu trong mọi công việc data engineering. Trong quá trình làm data engineering, nghiên cứu cho sách và phỏng vấn nhiều chuyên gia, tác giả đã suy nghĩ nhiều về hướng đi của lĩnh vực trong ngắn và dài hạn; Chương 11 trình bày những ý tưởng *mang tính suy đoán cao* của họ về tương lai data engineering. Tương lai vốn khó nắm bắt; thời gian sẽ trả lời ý nào đúng, và tác giả muốn nghe độc giả thấy tầm nhìn của mình giống hay khác.
- **Appendix A và B**: một vài chủ đề kỹ thuật cực kỳ liên quan tới công việc hằng ngày nhưng không vừa với phần thân sách. Kỹ sư cần hiểu serialization và compression (Appendix A) để vừa làm việc trực tiếp với file dữ liệu, vừa đánh giá các yếu tố hiệu năng trong hệ thống dữ liệu; còn cloud networking (Appendix B) là chủ đề then chốt khi data engineering chuyển dịch lên cloud.

## Data engineering được mô tả thế nào   ^[fundamentals-of-data-engineering#s23-s24]

Chương 1 mở đầu: nếu làm trong lĩnh vực dữ liệu hay phần mềm, có lẽ bạn đã thấy data engineering bước ra khỏi bóng tối và nay đứng chung sân khấu với data science. Data engineering là một trong những lĩnh vực "nóng" nhất của dữ liệu và công nghệ, và có lý do chính đáng: nó **xây nền móng cho data science và analytics chạy production**. Chương này tìm hiểu data engineering là gì, lĩnh vực ra đời và tiến hóa ra sao, kỹ năng của data engineer, và họ làm việc với ai.

**What Is Data Engineering?** Dù đang phổ biến, vẫn còn nhiều nhầm lẫn về ý nghĩa của data engineering và việc data engineer làm. Data engineering đã tồn tại dưới dạng nào đó từ khi các công ty bắt đầu làm gì đó với dữ liệu — như predictive analysis, descriptive analytics và report — và trở nên nổi bật cùng sự trỗi dậy của data science trong thập niên 2010. Với mục đích của sách, việc định nghĩa *data engineering* và *data engineer* là tối quan trọng.

Trước hết, sách nhìn qua bức tranh các cách mô tả data engineering và xây bộ thuật ngữ dùng xuyên suốt. Định nghĩa về *data engineering* thì vô tận: đầu năm 2022, tìm kiếm khớp chính xác (exact-match) "what is data engineering?" trên Google trả về **hơn 91.000 kết quả khác nhau**. Trước khi đưa định nghĩa riêng, sách dẫn vài cách các chuyên gia định nghĩa:

| Nguồn | Ý chính |
| --- | --- |
| AlexSoft | Tập thao tác tạo interface và cơ chế cho luồng và truy cập thông tin; data engineer dựng và vận hành hạ tầng dữ liệu để analyst/scientist phân tích |
| Jesse Anderson | Hai kiểu: *SQL-focused* (lưu trong RDBMS, xử lý bằng SQL hoặc ETL tool) và *Big Data–focused* (Hadoop, Cassandra, HBase; xử lý bằng MapReduce, Spark, Flink, chủ yếu code Java/Scala/Python) |
| Maxime Beauchemin | Superset của BI và data warehousing, thêm yếu tố software engineering, vận hành hệ phân tán "big data", hệ sinh thái Hadoop, stream processing, tính toán quy mô lớn |
| Lewis Gavin | Là việc di chuyển, thao tác và quản lý dữ liệu |

Chi tiết từng định nghĩa:

- **AlexSoft** (bài "Data Engineering and Its Main Concepts", cập nhật lần cuối 26/8/2021): data engineering là tập các thao tác nhằm tạo ra interface và cơ chế cho luồng chảy và việc truy cập thông tin. Cần những chuyên gia riêng — data engineer — để bảo trì dữ liệu sao cho nó luôn sẵn sàng và dùng được bởi người khác. Nói gọn, data engineer dựng và vận hành hạ tầng dữ liệu của tổ chức, chuẩn bị nó cho data analyst và data scientist phân tích tiếp.
- **Jesse Anderson** ("The Two Types of Data Engineering", 27/6/2018): kiểu thứ nhất là data engineering *tập trung vào SQL* — công việc và nơi lưu trữ chính của dữ liệu là relational database; toàn bộ xử lý làm bằng SQL hoặc ngôn ngữ dựa trên SQL, đôi khi bằng một ETL tool. Kiểu thứ hai là *tập trung vào Big Data* — công việc và nơi lưu chính là các công nghệ Big Data như Hadoop, Cassandra và HBase; toàn bộ xử lý làm trong các framework Big Data như MapReduce, Spark và Flink. SQL vẫn được dùng, nhưng xử lý chính làm bằng các ngôn ngữ lập trình như Java, Scala và Python.
- **Maxime Beauchemin** ("The Rise of the Data Engineer", 20/1/2017): so với các vai trò có từ trước, lĩnh vực data engineering có thể xem là một superset của business intelligence và data warehousing, mang thêm nhiều yếu tố từ software engineering. Ngành này còn tích hợp chuyên môn về vận hành các hệ phân tán gọi là "big data", cùng các khái niệm quanh hệ sinh thái Hadoop mở rộng, stream processing và tính toán ở quy mô lớn.
- **Lewis Gavin** (*What Is Data Engineering?*, O'Reilly, 2020): data engineering là tất cả những gì liên quan tới việc di chuyển, thao tác và quản lý dữ liệu.

(ETL = extract, transform, load — một pattern phổ biến mà sách sẽ trình bày.)

Tác giả thốt lên: hoàn toàn dễ hiểu nếu bạn từng bối rối về data engineering — đây mới chỉ là một nhúm định nghĩa, mà chúng đã chứa một biên độ quan điểm khổng lồ về ý nghĩa của *data engineering*.

## Định nghĩa data engineering và data engineer   ^[fundamentals-of-data-engineering#s25]

Khi gỡ các sợi chỉ chung trong cách nhiều người định nghĩa data engineering, một pattern hiển nhiên hiện ra: **data engineer lấy dữ liệu, lưu trữ nó, và chuẩn bị nó để data scientist, analyst và những người khác sử dụng**. Từ đó sách định nghĩa:

- **Data engineering** là việc phát triển, triển khai và bảo trì các hệ thống và quy trình nhận vào raw data và tạo ra thông tin chất lượng cao, nhất quán, hỗ trợ các use case downstream như analysis và machine learning. Data engineering là giao điểm của **security, data management, DataOps, data architecture, orchestration và software engineering**.
- **Data engineer** là người quản lý data engineering lifecycle, bắt đầu từ việc lấy dữ liệu từ source system và kết thúc ở việc serving dữ liệu cho các use case, như analysis hay machine learning.

## Data engineering lifecycle   ^[fundamentals-of-data-engineering#s26]

Rất dễ bị cuốn vào công nghệ và cận thị mà bỏ lỡ bức tranh lớn. Sách xoay quanh một ý tưởng lớn gọi là *data engineering lifecycle* (Figure 1-1), mà tác giả tin rằng cho data engineer bối cảnh toàn diện để nhìn nhận vai trò của mình. Lifecycle **chuyển cuộc thảo luận khỏi công nghệ**, hướng về bản thân dữ liệu và các mục tiêu cuối cùng mà dữ liệu phải phục vụ.

- **Các giai đoạn**: Generation → Storage → Ingestion → Transformation → Serving.
- **Undercurrents** (những ý tưởng then chốt xuyên suốt toàn lifecycle): security, data management, DataOps, data architecture, orchestration, software engineering.
- Lifecycle và undercurrents được trình bày kỹ hơn ở Chương 2; ở đây chỉ giới thiệu vì nó thiết yếu cho định nghĩa data engineering của sách và cho phần thảo luận tiếp theo của chương.

Có định nghĩa làm việc và lời giới thiệu về lifecycle rồi, chương lùi một bước để nhìn lại một chút lịch sử.

## Giai đoạn đầu (1980–2000): từ data warehousing tới web   ^[fundamentals-of-data-engineering#s27-s28]

**Sự tiến hóa của data engineer.** Phần này mở đầu bằng câu ngạn ngữ nổi tiếng thường được gán cho Mark Twain: lịch sử không lặp lại, nhưng nó "vần" với nhau. Muốn hiểu data engineering hôm nay và ngày mai cần bối cảnh về cách lĩnh vực đã tiến hóa. Đây không phải bài học lịch sử, nhưng nhìn lại quá khứ là vô giá để hiểu ta đang ở đâu và mọi thứ đang đi về đâu. Có một chủ đề chung liên tục tái xuất: **cái cũ lại thành mới** (what's old is new again).

**Gốc rễ: data warehousing.** Sự ra đời của data engineer có thể nói bắt rễ từ data warehousing, xa nhất tới **thập niên 1970**; *business data warehouse* thành hình trong **thập niên 1980**, và **Bill Inmon** chính thức đặt ra thuật ngữ *data warehouse* năm **1989**.

- Sau khi các kỹ sư ở **IBM** phát triển relational database và Structured Query Language (SQL), **Oracle** đã phổ biến công nghệ này.
- Khi các hệ thống dữ liệu non trẻ lớn dần, doanh nghiệp cần tool và data pipeline chuyên dụng cho reporting và business intelligence (BI).
- Để giúp mọi người mô hình hóa đúng business logic trong data warehouse, **Ralph Kimball** và **Inmon** phát triển các kỹ thuật và cách tiếp cận data modeling mang tên mình — đến nay vẫn được dùng rộng rãi.

**Thời kỳ analytics scalable đầu tiên.** Data warehousing mở ra thời đại đầu tiên của analytics có thể mở rộng, khi các database **MPP** (massively parallel processing — dùng nhiều processor để xử lý lượng dữ liệu lớn) xuất hiện trên thị trường và hỗ trợ khối lượng dữ liệu chưa từng có. Các vai trò như **BI engineer, ETL developer và data warehouse engineer** đáp ứng các nhu cầu khác nhau của data warehouse. Data warehouse và BI engineering là tiền thân của data engineering ngày nay và vẫn giữ vai trò trung tâm trong ngành.

**Internet và dot-com boom.** Internet trở nên phổ biến khoảng giữa thập niên 1990, tạo ra cả một thế hệ công ty web-first như **AOL, Yahoo và Amazon**. Dot-com boom làm bùng nổ hoạt động về ứng dụng web và các hệ thống backend hỗ trợ chúng — server, database, storage. Phần lớn hạ tầng khi đó **đắt đỏ, monolithic và bị ràng buộc license nặng nề**. Các vendor bán hệ thống backend này nhiều khả năng đã không lường trước được quy mô khổng lồ của dữ liệu mà ứng dụng web sẽ tạo ra.

## Đầu những năm 2000: data engineering hiện đại ra đời   ^[fundamentals-of-data-engineering#s29]

**Sau dot-com bust.** Đầu những năm 2000, dot-com boom cuối thập niên 90 vỡ, chỉ để lại một nhóm nhỏ công ty sống sót. Một số trong đó — như **Yahoo, Google và Amazon** — sẽ lớn thành những "cường quốc" công nghệ. Ban đầu, các công ty này vẫn dựa vào database quan hệ monolithic và data warehouse truyền thống của thập niên 1990, đẩy các hệ thống đó tới giới hạn. Khi các hệ thống này oằn xuống, cần cách tiếp cận mới để xử lý sự tăng trưởng dữ liệu. Thế hệ hệ thống mới phải **cost-effective, scalable, available và reliable** (hiệu quả chi phí, mở rộng được, sẵn sàng và tin cậy).

**Kỷ nguyên big data bắt đầu.** Trùng với sự bùng nổ dữ liệu, phần cứng commodity — server, RAM, disk, flash drive — cũng trở nên rẻ và phổ biến khắp nơi. Nhiều đổi mới cho phép tính toán và lưu trữ phân tán trên các cluster tính toán khổng lồ ở quy mô cực lớn. Các đổi mới này bắt đầu phi tập trung hóa và chia nhỏ các dịch vụ vốn monolithic. Kỷ nguyên "big data" đã bắt đầu.

- *Oxford English Dictionary* định nghĩa big data là các tập dữ liệu cực lớn có thể được phân tích bằng máy tính để làm lộ ra pattern, xu hướng và mối liên hệ, đặc biệt liên quan tới hành vi và tương tác của con người.
- Một mô tả nổi tiếng và ngắn gọn khác là **ba chữ V** của dữ liệu: **velocity, variety và volume**.

**"Big bang" từ Google.** Năm **2003**, Google công bố paper về **Google File System**, và ngay sau đó, năm **2004**, paper về **MapReduce** — một paradigm xử lý dữ liệu siêu scalable. Thực ra big data có những tiền thân sớm hơn trong các MPP data warehouse và việc quản lý dữ liệu cho các dự án vật lý thực nghiệm, nhưng các công bố của Google đã tạo thành một "big bang" cho công nghệ dữ liệu và cho gốc rễ văn hóa của data engineering như ta biết ngày nay. Hệ MPP được nói thêm ở Chương 3, MapReduce ở Chương 8.

**Hadoop.** Các paper của Google truyền cảm hứng cho kỹ sư ở **Yahoo** phát triển và sau đó open source **Apache Hadoop** năm **2006** (nguồn: Cade Metz, "How Yahoo Spawned Hadoop, the Future of Big Data", *Wired*, 18/10/2011). Khó mà nói quá về tác động của Hadoop. Các software engineer quan tâm tới bài toán dữ liệu quy mô lớn bị cuốn hút bởi những khả năng của hệ sinh thái công nghệ open source mới này. Khi các công ty đủ mọi quy mô và loại hình thấy dữ liệu của mình tăng lên nhiều terabyte, thậm chí petabyte, **kỷ nguyên của big data engineer** ra đời.

**AWS và public cloud.** Cùng thời gian đó, Amazon phải theo kịp nhu cầu dữ liệu bùng nổ của chính mình và tạo ra môi trường tính toán co giãn (**Amazon Elastic Compute Cloud — EC2**), hệ lưu trữ scalable vô hạn (**Amazon Simple Storage Service — S3**), database NoSQL scalable cao (**Amazon DynamoDB**) cùng nhiều khối xây dựng dữ liệu cốt lõi khác (nguồn: Ron Miller, "How AWS Came to Be", *TechCrunch*, 2/7/2016). Amazon chọn cung cấp các dịch vụ này cho cả dùng nội bộ lẫn bên ngoài qua **Amazon Web Services (AWS)**, trở thành **public cloud phổ biến đầu tiên**. AWS tạo ra một thị trường tài nguyên pay-as-you-go cực kỳ linh hoạt bằng cách ảo hóa và bán lại những khối phần cứng commodity khổng lồ. Thay vì mua phần cứng cho data center, developer chỉ cần thuê compute và storage từ AWS.

Khi AWS trở thành động cơ tăng trưởng sinh lời cao cho Amazon, các public cloud khác nhanh chóng theo sau, như **Google Cloud, Microsoft Azure và DigitalOcean**. Public cloud được cho là một trong những đổi mới quan trọng nhất của thế kỷ 21, và đã khởi phát một cuộc cách mạng trong cách phát triển và triển khai phần mềm và ứng dụng dữ liệu.

Các tool big data đời đầu và public cloud đã đặt nền móng cho hệ sinh thái dữ liệu ngày nay. Bức tranh dữ liệu hiện đại — và data engineering như ta biết bây giờ — sẽ không tồn tại nếu thiếu những đổi mới này.

## Những năm 2000–2010: big data engineering   ^[fundamentals-of-data-engineering#s30]

**Hadoop lan khắp thế giới.** Các tool big data open source trong hệ sinh thái Hadoop trưởng thành nhanh chóng và lan từ Silicon Valley tới các công ty rành công nghệ trên toàn thế giới. **Lần đầu tiên, bất kỳ doanh nghiệp nào cũng tiếp cận được cùng những data tool tiên tiến nhất mà các công ty công nghệ hàng đầu đang dùng.** Một cuộc cách mạng khác diễn ra với việc chuyển từ batch computing sang **event streaming**, mở ra kỷ nguyên mới của big data "real-time". Batch và event streaming được bàn xuyên suốt cuốn sách.

**Code-first lên ngôi.** Kỹ sư có thể chọn những thứ mới nhất và tốt nhất — Hadoop, Apache Pig, Apache Hive, Dremel, Apache HBase, Apache Storm, Apache Cassandra, Apache Spark, Presto và vô số công nghệ mới khác xuất hiện. Các data tool truyền thống hướng doanh nghiệp, dựa trên GUI đột nhiên trở nên lỗi thời, và engineering kiểu *code-first* thành mốt cùng với sự lên ngôi của MapReduce. Hai tác giả có mặt trong thời kỳ này, và họ kể rằng cảm giác như những giáo điều cũ đã chết bất đắc kỳ tử trên "bàn thờ" big data.

**Big data engineer.** Sự bùng nổ data tool cuối thập niên 2000 và thập niên 2010 sinh ra *big data engineer*. Để dùng hiệu quả các tool và kỹ thuật này — cụ thể là hệ sinh thái Hadoop gồm **Hadoop, YARN, Hadoop Distributed File System (HDFS) và MapReduce** — big data engineer phải thành thạo phát triển phần mềm và "hack" hạ tầng ở mức low-level, nhưng với trọng tâm đã dịch chuyển. Big data engineer thường bảo trì những cluster phần cứng commodity khổng lồ để cung cấp dữ liệu ở quy mô lớn. Dù đôi khi có thể gửi pull request vào code lõi của Hadoop, họ đã chuyển trọng tâm từ **phát triển core technology** sang **data delivery** (cung cấp dữ liệu).

**Nạn nhân của chính thành công.** Big data nhanh chóng trở thành nạn nhân của chính thành công của nó. Là một buzzword, *big data* phổ biến từ đầu những năm 2000 tới giữa thập niên 2010. Big data chiếm lấy trí tưởng tượng của các công ty đang cố hiểu khối dữ liệu không ngừng tăng, cùng làn sóng marketing trơ trẽn bất tận từ các công ty bán tool và dịch vụ big data. Vì cơn hype khổng lồ, thường thấy các công ty dùng tool big data cho bài toán dữ liệu nhỏ, đôi khi dựng cả một Hadoop cluster chỉ để xử lý **vài gigabyte**. Có vẻ ai cũng muốn nhảy vào cuộc chơi big data. Dan Ariely từng tweet một câu đùa so sánh big data với "chuyện người lớn" của tuổi teen: ai cũng nói về nó, không ai thật sự biết làm, ai cũng nghĩ người khác đang làm, nên ai cũng tuyên bố mình đang làm.

Figure 1-2 là ảnh chụp Google Trends cho cụm từ tìm kiếm "big data" (tháng 3/2022), cho thấy sự đi lên rồi đi xuống của big data.

**Vì sao big data hết hơi? Một chữ: đơn giản hóa (simplification).** Bất chấp độ phổ biến của thuật ngữ, big data đã mất đà. Dù các tool big data open source mạnh và tinh vi, việc quản lý chúng tốn rất nhiều công và đòi hỏi chú ý liên tục. Các công ty thường thuê cả đội big data engineer, tốn **hàng triệu đô la mỗi năm**, chỉ để "trông trẻ" các platform này. Big data engineer thường dành quá nhiều thời gian bảo trì tooling phức tạp, và có lẽ không dành đủ thời gian để mang lại insight và giá trị cho business.

Các developer open source, các cloud và bên thứ ba bắt đầu tìm cách trừu tượng hóa, đơn giản hóa và đưa big data tới tay mọi người mà không kèm chi phí và overhead quản trị cao của việc quản lý cluster, cài đặt, cấu hình và nâng cấp code open source. Thuật ngữ *big data* về cơ bản là một **di vật** để mô tả một thời kỳ và một cách tiếp cận cụ thể với việc xử lý lượng dữ liệu lớn.

Ngày nay, dữ liệu di chuyển nhanh hơn bao giờ hết và ngày càng lớn, nhưng xử lý big data đã trở nên dễ tiếp cận tới mức không còn đáng có một thuật ngữ riêng; mọi công ty đều muốn giải bài toán dữ liệu của mình, bất kể kích thước dữ liệu thực tế. Big data engineer nay đơn giản là **data engineer**.

## Những năm 2020: engineering cho data lifecycle   ^[fundamentals-of-data-engineering#s31]

**Xu hướng.** Vào thời điểm viết sách, vai trò data engineering đang tiến hóa nhanh, và tác giả kỳ vọng sự tiến hóa này tiếp tục ở nhịp độ nhanh trong tương lai gần. Trong khi trước đây data engineer phải chăm chút các chi tiết low-level của các framework monolithic như **Hadoop, Spark hay Informatica**, xu hướng nay chuyển sang các tool **phi tập trung, module hóa, managed và trừu tượng hóa cao**.

**Modern data stack và LEGO.** Data tool thực sự đã sinh sôi với tốc độ đáng kinh ngạc (Figure 1-3: Data Landscape của Matt Turck năm 2012 so với 2021). Các xu hướng phổ biến đầu thập niên 2020 có *modern data stack* — một tập hợp các sản phẩm open source và bên thứ ba có sẵn (off-the-shelf), được lắp ghép để làm cuộc sống của analyst dễ dàng hơn. Đồng thời, nguồn dữ liệu và định dạng dữ liệu đều tăng cả về độ đa dạng lẫn kích thước. Data engineering ngày càng là một ngành của **interoperation** — kết nối nhiều công nghệ như ghép **những viên gạch LEGO** để phục vụ mục tiêu business cuối cùng.

**Data lifecycle engineer.** Data engineer mà sách bàn tới có thể được mô tả chính xác hơn là *data lifecycle engineer*. Với mức trừu tượng hóa và đơn giản hóa cao hơn, data lifecycle engineer không còn bị đè nặng bởi những chi tiết "đẫm máu" của các framework big data thời trước. Dù data engineer vẫn giữ kỹ năng lập trình dữ liệu low-level và dùng khi cần, vai trò của họ ngày càng tập trung vào những thứ cao hơn trong chuỗi giá trị: **security, data management, DataOps, data architecture, orchestration và quản lý data lifecycle nói chung**. (*DataOps* là viết tắt của *data operations*, được bàn ở Chương 2; muốn biết thêm, đọc DataOps Manifesto.)

**Thái độ đã đổi.** Khi tool và workflow được đơn giản hóa, tác giả thấy một sự chuyển dịch rõ rệt trong thái độ của data engineer. Thay vì chú ý ai có "dữ liệu lớn nhất", các dự án và dịch vụ open source ngày càng quan tâm tới việc quản lý và govern dữ liệu, giúp dữ liệu dễ dùng và dễ khám phá hơn, và cải thiện chất lượng của nó. Data engineer giờ đã quen thuộc với các từ viết tắt như *CCPA* (California Consumer Privacy Act) và *GDPR* (General Data Protection Regulation); khi xây pipeline, họ quan tâm tới privacy, anonymization, data garbage collection và tuân thủ quy định.

**Cái cũ lại thành mới.** Những thứ "enterprisey" như data management (bao gồm data quality và governance) từng phổ biến ở các doanh nghiệp lớn trong thời tiền big data, nhưng không được áp dụng rộng ở công ty nhỏ hơn. Giờ đây, khi nhiều bài toán khó của các hệ thống dữ liệu ngày trước đã được giải quyết, đóng gói thành sản phẩm gọn gàng, giới công nghệ và các nhà khởi nghiệp đã chuyển trọng tâm trở lại những thứ "enterprisey" đó — nhưng nhấn mạnh **phi tập trung hóa và agility**, trái ngược với cách tiếp cận command-and-control truyền thống của doanh nghiệp.

Tác giả coi hiện tại là **thời kỳ vàng của data lifecycle management**: data engineer quản lý data engineering lifecycle có tool và kỹ thuật tốt hơn bao giờ hết. Lifecycle và undercurrents được bàn chi tiết ở chương kế tiếp.

## Data engineering và data science   ^[fundamentals-of-data-engineering#s32]

**Hai lĩnh vực tách biệt.** Data engineering nằm ở đâu so với data science? Có tranh luận, một số người cho rằng data engineering là một nhánh con của data science. Tác giả tin data engineering **tách biệt** với data science và analytics: chúng bổ trợ nhau nhưng khác nhau rõ rệt. Data engineering nằm **upstream** của data science (Figure 1-4), nghĩa là data engineer cung cấp input mà data scientist (ở downstream của data engineering) dùng và biến thành thứ hữu ích.

**Data Science Hierarchy of Needs** (Figure 1-5). Năm **2017**, **Monica Rogati** công bố hierarchy này trong một bài viết, cho thấy AI và machine learning (ML) nằm ở đâu so với những mảng "tầm thường" hơn như data movement/storage, collection và hạ tầng.

- Dù nhiều data scientist háo hức xây và tinh chỉnh ML model, thực tế ước tính **70% đến 80%** thời gian của họ bị tiêu vào việc nặng nhọc ở **ba tầng dưới cùng** của hierarchy — thu thập dữ liệu, làm sạch dữ liệu, xử lý dữ liệu — và chỉ một phần rất nhỏ cho analysis và ML.
- Rogati lập luận rằng công ty cần xây một nền dữ liệu vững chắc (ba tầng dưới của hierarchy) **trước khi** nhắm tới các mảng như AI và ML.

**Ai nên lo tầng dưới.** Data scientist thường không được đào tạo để kỹ thuật hóa hệ thống dữ liệu production-grade, và rốt cuộc làm việc này một cách tạm bợ vì thiếu sự hỗ trợ và nguồn lực của một data engineer. Trong thế giới lý tưởng, data scientist nên dành **hơn 90%** thời gian cho các tầng trên của kim tự tháp: analytics, experimentation và ML. Khi data engineer tập trung vào các tầng dưới của hierarchy, họ xây nền móng vững cho data scientist thành công.

**Cầu nối giữa có dữ liệu và có giá trị.** Khi data science dẫn dắt advanced analytics và ML, data engineering đứng vắt qua ranh giới giữa *lấy được dữ liệu* và *lấy được giá trị từ dữ liệu* (Figure 1-6: data engineer lấy dữ liệu và mang lại giá trị từ dữ liệu). Tác giả tin data engineering **quan trọng và cần được nhìn thấy ngang với data science**, với data engineer đóng vai trò thiết yếu để data science thành công trong production.

## Kỹ năng và hoạt động của data engineer   ^[fundamentals-of-data-engineering#s33]

**Bộ kỹ năng.** Kỹ năng của data engineer bao trùm các "undercurrents" của data engineering: security, data management, DataOps, data architecture và software engineering. Bộ kỹ năng này đòi hỏi hiểu cách đánh giá data tool và cách chúng khớp với nhau xuyên suốt data engineering lifecycle. Cũng then chốt là biết dữ liệu được tạo ra thế nào trong source system, và analyst, data scientist sẽ tiêu thụ và tạo giá trị ra sao sau khi dữ liệu được xử lý và curate.

**Bài toán cân bằng** (Figure 1-7). Data engineer phải tung hứng nhiều bộ phận chuyển động phức tạp và liên tục tối ưu theo các trục **cost, agility, scalability, simplicity, reuse và interoperability**. Các chủ đề này được bàn chi tiết ở các chương sau.

**Trước đây và bây giờ.**

- *Trong quá khứ gần*: data engineer được kỳ vọng biết và hiểu cách dùng một nhóm nhỏ công nghệ mạnh, monolithic (**Hadoop, Spark, Teradata, Hive** và nhiều thứ khác) để tạo ra giải pháp dữ liệu. Dùng các công nghệ này thường đòi hỏi hiểu biết tinh vi về software engineering, networking, distributed computing, storage hoặc các chi tiết low-level khác. Công việc của họ dành cho quản trị và bảo trì cluster, quản lý overhead, viết pipeline và transformation job, cùng các việc khác.
- *Ngày nay*: bức tranh data tooling ít phức tạp hơn hẳn khi quản lý và triển khai. Data tool hiện đại trừu tượng hóa và đơn giản hóa workflow đáng kể. Vì vậy data engineer giờ tập trung vào việc cân bằng các dịch vụ **best-of-breed đơn giản nhất và hiệu quả chi phí nhất** mang lại giá trị cho business. Data engineer cũng được kỳ vọng tạo ra các data architecture **agile**, tiến hóa khi xu hướng mới xuất hiện.

**Data engineer *không* làm gì?** Data engineer thường **không** trực tiếp xây ML model, tạo report hay dashboard, thực hiện data analysis, xây key performance indicator (KPI) hay phát triển ứng dụng phần mềm. Tuy vậy, data engineer nên có hiểu biết vận dụng được về các mảng này để phục vụ stakeholder tốt nhất.

## Data maturity   ^[fundamentals-of-data-engineering#s34]

- Mức độ phức tạp của data engineering trong một công ty phụ thuộc rất lớn vào **data maturity** của công ty. Điều này ảnh hưởng đáng kể tới trách nhiệm công việc hằng ngày và lộ trình sự nghiệp của data engineer.
- *Data maturity* là quá trình tiến tới mức sử dụng dữ liệu, năng lực dữ liệu và tích hợp dữ liệu cao hơn trong toàn tổ chức. Nhưng data maturity **không đơn thuần phụ thuộc vào tuổi hay doanh thu** của công ty: một startup giai đoạn đầu có thể có data maturity cao hơn một công ty 100 năm tuổi với doanh thu hằng năm hàng tỷ. Điều quan trọng là cách dữ liệu được tận dụng như một **lợi thế cạnh tranh**.
- Mô hình data maturity có nhiều phiên bản, như Data Management Maturity (**DMM**) và các mô hình khác, và khó chọn được một mô hình vừa đơn giản vừa hữu ích cho data engineering. Vì thế sách tự tạo một mô hình data maturity đơn giản hóa (Figure 1-8: mô hình data maturity đơn giản hóa cho một công ty) gồm ba giai đoạn: **starting with data, scaling with data và leading with data**. Phần tiếp theo xem từng giai đoạn và việc data engineer thường làm ở mỗi giai đoạn.

## Ba giai đoạn data maturity   ^[fundamentals-of-data-engineering#s35-s37]

| | Stage 1: Starting with data | Stage 2: Scaling with data | Stage 3: Leading with data |
| --- | --- | --- | --- |
| Tình trạng | Mục tiêu mơ hồ hoặc không có; kiến trúc/hạ tầng mới lên kế hoạch; adoption thấp; team vài người; request ad hoc, report không có cấu trúc | Đã có data practice chính thức, hết ad hoc; thách thức là kiến trúc scalable, hướng tới data-driven thật sự | Công ty data-driven; pipeline tự động cho self-service analytics và ML; thêm nguồn mới trơn tru; dữ liệu luôn sẵn có |
| Vai trò DE | Generalist, kiêm data scientist hoặc software engineer; mục tiêu: đi nhanh, có traction, tạo giá trị | Chuyển từ generalist sang specialist theo từng phần lifecycle | Chuyên môn hóa sâu hơn nữa |

**Stage 1: Starting with data**

Một công ty mới bắt đầu với dữ liệu, theo định nghĩa, đang ở giai đoạn rất sớm của data maturity. Công ty có thể có mục tiêu mờ nhạt, định nghĩa lỏng lẻo, hoặc chẳng có mục tiêu nào. Data architecture và hạ tầng đang ở những bước rất sớm của lập kế hoạch và phát triển. Mức adoption và sử dụng có lẽ thấp hoặc không có. Đội data nhỏ, số người thường chỉ một chữ số. Ở giai đoạn này, data engineer thường là **generalist** và thường kiêm vài vai trò khác, như data scientist hay software engineer. Mục tiêu của data engineer là **đi nhanh, có traction và tạo thêm giá trị**.

Cách thực tế để lấy giá trị từ dữ liệu thường chưa được hiểu rõ, nhưng mong muốn thì có. Report hay analysis thiếu cấu trúc chính thức, và phần lớn request về dữ liệu là ad hoc. Dù rất cám dỗ để lao đầu vào ML ở giai đoạn này, tác giả **không khuyến nghị**: họ đã thấy vô số đội data bị mắc kẹt và hụt hơi khi cố nhảy sang ML mà không xây nền dữ liệu vững. Không phải là không thể thắng nhờ ML ở giai đoạn này — hiếm nhưng có thể. Nhưng thiếu nền dữ liệu vững, nhiều khả năng bạn sẽ không có dữ liệu để train ML model tin cậy, cũng không có phương tiện để deploy các model đó lên production một cách scalable và lặp lại được. Tác giả nửa đùa nửa thật gọi mình là "recovering data scientists", chủ yếu từ trải nghiệm cá nhân khi tham gia những dự án data science quá sớm, thiếu data maturity hoặc thiếu hỗ trợ data engineering tương xứng.

**Stage 1 — nên tập trung**:
- Có buy-in từ stakeholder chính, gồm ban điều hành; lý tưởng có sponsor cho các sáng kiến kiến trúc quan trọng.
- Tự định nghĩa data architecture (thường chưa có data architect): xác định mục tiêu business và lợi thế cạnh tranh mong muốn (xem Ch3).
- Xác định và audit dữ liệu phục vụ các sáng kiến chính.
- Xây nền dữ liệu vững cho analyst/scientist tương lai; trong lúc chờ tuyển có thể phải tự làm report và model.
- Không khuyến nghị nhảy vào ML sớm: nhiều team mắc kẹt vì thiếu nền; không có dữ liệu để train model tin cậy, không có cách deploy lặp lại được (thắng nhờ ML ở giai đoạn này hiếm nhưng có thể).

Diễn giải từng điểm: (1) có được buy-in từ các stakeholder chủ chốt, kể cả ban điều hành; lý tưởng là data engineer có một **sponsor** cho các sáng kiến then chốt nhằm thiết kế và xây data architecture phục vụ mục tiêu công ty. (2) Định nghĩa đúng data architecture — thường là làm **một mình**, vì nhiều khả năng chưa có data architect. Điều này nghĩa là xác định mục tiêu business và lợi thế cạnh tranh mà sáng kiến dữ liệu nhắm tới, rồi hướng tới một data architecture hỗ trợ các mục tiêu đó (lời khuyên về "good" data architecture ở Chương 3). (3) Xác định và audit dữ liệu sẽ hỗ trợ các sáng kiến chính và vận hành bên trong data architecture vừa thiết kế. (4) Xây nền dữ liệu vững để các data analyst và data scientist tương lai tạo report và model mang lại giá trị cạnh tranh; trong lúc chờ tuyển đội này, có thể bạn cũng phải tự tạo các report và model đó.

**Stage 1 — mẹo/cạm bẫy**: cần quick win để giữ ý chí tổ chức, nhưng quick win tạo technical debt → phải có kế hoạch giảm nợ; ra ngoài nói chuyện với người khác, tránh làm việc trong silo; tránh *undifferentiated heavy lifting*, dùng giải pháp off-the-shelf/turnkey; chỉ build custom khi tạo lợi thế cạnh tranh.

Đây là giai đoạn tế nhị, nhiều cạm bẫy:

- **Quick win và technical debt**: ý chí của tổ chức có thể suy giảm nếu không có nhiều thành công nhìn thấy được từ dữ liệu. Quick win sẽ khẳng định tầm quan trọng của dữ liệu trong tổ chức. Chỉ cần nhớ rằng quick win nhiều khả năng sẽ tạo ra technical debt; hãy có kế hoạch giảm nợ này, nếu không nó sẽ tạo ma sát cho việc delivery về sau.
- **Ra ngoài và nói chuyện**: tránh làm việc trong silo. Tác giả thường thấy đội data làm việc trong "bong bóng", không giao tiếp với người ngoài phòng ban, không lấy góc nhìn và phản hồi từ business stakeholder. Nguy cơ là bạn tốn nhiều thời gian cho những thứ ít ai dùng.
- **Tránh undifferentiated heavy lifting** (việc nặng nhọc không tạo khác biệt): đừng tự nhốt mình trong sự phức tạp kỹ thuật không cần thiết; dùng giải pháp off-the-shelf, turnkey (chìa khóa trao tay) ở mọi nơi có thể.
- **Chỉ build giải pháp và code custom** ở những chỗ việc đó tạo ra lợi thế cạnh tranh.

**Stage 2: Scaling with data**

Ở điểm này, công ty đã rời bỏ các request dữ liệu ad hoc và có **data practice chính thức**. Thách thức bây giờ là tạo data architecture scalable và lên kế hoạch cho tương lai mà công ty thật sự data-driven. Các vai trò data engineering chuyển từ generalist sang **specialist**, mỗi người tập trung vào những khía cạnh cụ thể của data engineering lifecycle.

**Stage 2 — mục tiêu**: thiết lập data practice chính thức; kiến trúc scalable, robust; áp dụng DevOps và DataOps; xây hệ thống hỗ trợ ML; tiếp tục tránh heavy lifting không khác biệt.
**Stage 2 — cần coi chừng**: cám dỗ chạy theo công nghệ bleeding-edge vì "Silicon Valley dùng" — quyết định phải dựa trên giá trị cho khách hàng; nút thắt khi scale là **đội data engineering**, không phải node/storage/công nghệ → chọn giải pháp dễ deploy và quản lý; đừng tự coi mình là "thiên tài công nghệ", chuyển sang lãnh đạo thực dụng, dạy tổ chức cách dùng dữ liệu.

Cụ thể, ở tổ chức thuộc stage 2, mục tiêu của data engineer là:

- Thiết lập data practice chính thức.
- Tạo data architecture scalable và robust.
- Áp dụng các practice DevOps và DataOps.
- Xây hệ thống hỗ trợ ML.
- Tiếp tục tránh undifferentiated heavy lifting và chỉ customize khi tạo ra lợi thế cạnh tranh.

Sách quay lại từng mục tiêu này ở các phần sau. Những vấn đề cần coi chừng:

- Khi ngày càng tinh vi với dữ liệu, sẽ có cám dỗ áp dụng các công nghệ bleeding-edge dựa trên "social proof" từ các công ty Silicon Valley. Hiếm khi đây là cách dùng tốt thời gian và công sức. Mọi quyết định công nghệ nên được dẫn dắt bởi **giá trị chúng mang lại cho khách hàng**.
- Nút thắt chính khi scale **không phải** là node cluster, storage hay công nghệ, mà là **đội data engineering**. Hãy tập trung vào các giải pháp đơn giản để deploy và quản lý, nhằm mở rộng throughput của đội.
- Bạn sẽ bị cám dỗ tự định vị mình là một technologist, một "thiên tài dữ liệu" có thể tạo ra sản phẩm thần kỳ. Thay vào đó, hãy chuyển trọng tâm sang **lãnh đạo thực dụng** và bắt đầu chuyển tiếp lên stage kế tiếp; giao tiếp với các đội khác về tính hữu dụng thực tế của dữ liệu; dạy tổ chức cách tiêu thụ và tận dụng dữ liệu.

**Stage 3: Leading with data**

Ở giai đoạn này, công ty đã **data-driven**. Các pipeline và hệ thống tự động do data engineer tạo ra cho phép mọi người trong công ty tự làm **self-service analytics và ML**. Đưa thêm nguồn dữ liệu mới diễn ra trơn tru, và giá trị hữu hình được tạo ra. Data engineer triển khai các kiểm soát và practice đúng đắn để bảo đảm dữ liệu **luôn sẵn sàng** cho con người và hệ thống. Các vai trò data engineering tiếp tục chuyên môn hóa sâu hơn so với stage 2.

**Stage 3 — thêm việc**: tự động hóa việc đưa vào và dùng dữ liệu mới; xây tool/hệ thống custom tận dụng dữ liệu làm lợi thế; tập trung phần "enterprisey" (data management gồm governance, quality; DataOps); triển khai data catalog, data lineage, metadata management; cộng tác hiệu quả với software engineer, ML engineer, analyst; xây cộng đồng nơi mọi người nói chuyện cởi mở bất kể vị trí.
**Stage 3 — cần coi chừng**: tự mãn (phải liên tục bảo trì, cải tiến, nếu không sẽ tụt stage); xao nhãng công nghệ — dự án "sở thích" đắt đỏ không tạo giá trị; chỉ custom-build khi có lợi thế cạnh tranh.

Ở tổ chức stage 3, data engineer tiếp tục xây trên các stage trước, cộng thêm:

- Tạo tự động hóa để đưa vào và sử dụng dữ liệu mới một cách trơn tru.
- Tập trung xây tool và hệ thống custom tận dụng dữ liệu như một lợi thế cạnh tranh.
- Tập trung vào các khía cạnh "enterprisey" của dữ liệu, như data management (gồm data governance và quality) và DataOps.
- Triển khai các tool phơi bày và lan tỏa dữ liệu khắp tổ chức, gồm **data catalog, data lineage tool và metadata management system**.
- Cộng tác hiệu quả với software engineer, ML engineer, analyst và những người khác.
- Tạo một cộng đồng và môi trường nơi mọi người có thể cộng tác và nói chuyện cởi mở, bất kể vai trò hay vị trí.

Những vấn đề cần coi chừng:

- Ở giai đoạn này, **tự mãn** là mối nguy lớn. Khi đã tới stage 3, tổ chức phải liên tục tập trung vào bảo trì và cải tiến, nếu không sẽ có nguy cơ tụt về stage thấp hơn.
- **Xao nhãng công nghệ** là mối nguy lớn hơn ở đây so với các stage khác. Có cám dỗ theo đuổi những dự án "sở thích" đắt đỏ không mang lại giá trị cho business. Chỉ dùng công nghệ custom-built ở chỗ nó mang lại lợi thế cạnh tranh.

## Nền tảng và kỹ năng của data engineer   ^[fundamentals-of-data-engineering#s38]

- **Ít đào tạo chính thức.** Data engineering là lĩnh vực tăng trưởng nhanh, và vẫn còn nhiều câu hỏi về cách trở thành data engineer. Vì là ngành tương đối mới, có rất ít đào tạo chính thức để vào nghề. Các trường đại học chưa có lộ trình data engineering chuẩn. Dù có một nhúm boot camp data engineering và tutorial trực tuyến bàn các chủ đề rời rạc, một giáo trình chung cho môn này vẫn chưa tồn tại.
- **Tự học là bắt buộc.** Người vào data engineering đến từ nhiều nền tảng học vấn, nghề nghiệp và kỹ năng khác nhau. Ai vào lĩnh vực này cũng nên chuẩn bị đầu tư nhiều thời gian tự học. Đọc sách này là điểm khởi đầu tốt; một mục tiêu chính của sách là cho người đọc nền tảng về kiến thức và kỹ năng mà tác giả cho là cần để thành công như một data engineer.
- **Chuyển nghề dễ nhất từ lĩnh vực kề cận.** Nếu bạn đang chuyển hướng sự nghiệp sang data engineering, tác giả thấy chuyển đổi dễ nhất khi đi từ một lĩnh vực lân cận như **software engineering, ETL development, database administration, data science hoặc data analysis**. Các ngành này thường "data aware" và cho bối cảnh tốt về các vai trò dữ liệu trong tổ chức; chúng cũng trang bị kỹ năng kỹ thuật liên quan và bối cảnh để giải các bài toán data engineering.
- **Khối kiến thức cần có.** Dù chưa có lộ trình chính thức, vẫn tồn tại một khối kiến thức cần thiết mà tác giả tin data engineer nên biết để thành công. Theo định nghĩa, data engineer phải hiểu cả **dữ liệu** lẫn **công nghệ**. Về dữ liệu, nghĩa là biết các best practice quanh data management. Về công nghệ, data engineer phải nắm các lựa chọn tool, cách chúng tương tác và trade-off giữa chúng — đòi hỏi hiểu tốt software engineering, DataOps và data architecture.
- **Nhìn rộng hơn.** Lùi ra xa, data engineer còn phải hiểu yêu cầu của data consumer (data analyst và data scientist) và những tác động rộng hơn của dữ liệu trên toàn tổ chức. Data engineering là một practice toàn diện; những data engineer giỏi nhất nhìn trách nhiệm của mình qua cả **lăng kính business lẫn kỹ thuật**.

## Trách nhiệm business   ^[fundamentals-of-data-engineering#s39]

Các trách nhiệm vĩ mô dưới đây không riêng gì data engineer nhưng thiết yếu với bất kỳ ai làm trong lĩnh vực dữ liệu hay công nghệ. Vì chỉ một tìm kiếm Google đơn giản đã ra hàng tấn tài nguyên để học về các mảng này, sách chỉ liệt kê cho gọn:

| Trách nhiệm | Ý chính |
| --- | --- |
| Giao tiếp với người kỹ thuật và phi kỹ thuật | Xây quan hệ và lòng tin; để ý cấu trúc tổ chức, ai báo cáo ai, silo nào tồn tại |
| Scope và thu thập yêu cầu business/product | Biết cần build gì, stakeholder đồng ý; hiểu quyết định dữ liệu/công nghệ ảnh hưởng business |
| Hiểu nền tảng văn hóa của Agile, DevOps, DataOps | Đây là chuyện văn hóa cần buy-in toàn tổ chức, không giải bằng công nghệ |
| Kiểm soát chi phí | Tối ưu time to value, total cost of ownership, opportunity cost; giám sát chi phí để tránh bất ngờ |
| Học liên tục | Lọc cái nào liên quan, cái nào chưa chín, cái nào chỉ là trào lưu; "học cách học" |

- **Biết giao tiếp với người phi kỹ thuật và người kỹ thuật.** Giao tiếp là then chốt; bạn cần tạo được sự gần gũi và lòng tin với mọi người trong tổ chức. Tác giả khuyên chú ý kỹ tới thứ bậc tổ chức, ai báo cáo cho ai, mọi người tương tác ra sao, và những silo nào đang tồn tại. Những quan sát này sẽ vô giá cho thành công của bạn.
- **Hiểu cách scope và thu thập yêu cầu business và product.** Bạn cần biết phải build gì và bảo đảm stakeholder đồng ý với đánh giá của bạn. Ngoài ra, hãy phát triển cảm nhận về cách các quyết định dữ liệu và công nghệ tác động tới business.
- **Hiểu nền tảng văn hóa của Agile, DevOps và DataOps.** Nhiều người làm công nghệ lầm tưởng các practice này được giải quyết bằng công nghệ; tác giả cho rằng đây là sai lầm nguy hiểm. Agile, DevOps và DataOps về bản chất là chuyện **văn hóa**, đòi hỏi buy-in trên toàn tổ chức.
- **Kiểm soát chi phí.** Bạn sẽ thành công khi giữ được chi phí thấp mà vẫn mang lại giá trị vượt trội. Biết cách tối ưu cho **time to value, total cost of ownership và opportunity cost**. Học cách giám sát chi phí để tránh bất ngờ.
- **Học liên tục.** Lĩnh vực dữ liệu có cảm giác thay đổi với tốc độ ánh sáng. Người thành công trong lĩnh vực giỏi tiếp thu cái mới trong khi mài sắc kiến thức nền tảng. Họ cũng giỏi lọc: xác định bước phát triển mới nào liên quan nhất tới công việc, cái nào còn non, cái nào chỉ là trào lưu nhất thời. Hãy theo sát lĩnh vực và **học cách học**.

Một data engineer thành công luôn lùi ra xa để hiểu bức tranh lớn và cách đạt giá trị vượt trội cho business. Giao tiếp là sống còn, cả với người kỹ thuật lẫn phi kỹ thuật. Tác giả thường thấy các đội data thành công dựa trên việc giao tiếp với stakeholder khác; **thành công hay thất bại hiếm khi là vấn đề công nghệ**. Biết cách di chuyển trong tổ chức, scope và thu thập yêu cầu, kiểm soát chi phí và học liên tục sẽ giúp bạn nổi bật so với những data engineer chỉ dựa vào năng lực kỹ thuật để gánh sự nghiệp.

## Trách nhiệm kỹ thuật và ngôn ngữ chính   ^[fundamentals-of-data-engineering#s40-s44]

- Phải biết xây kiến trúc tối ưu hiệu năng và chi phí, bằng component đóng gói sẵn hoặc tự làm, phục vụ lifecycle (generation, storage, ingestion, transformation, serving) cùng undercurrents (security, data management, DataOps, data architecture, orchestration, software engineering).
- **Có cần code không? Có** — cần kỹ năng software engineering mức production. Bản chất đã đổi: managed service, managed open source, SaaS plug-and-play thay nhiều việc low-level; data engineer tập trung vào abstraction cao hoặc viết pipeline-as-code trong orchestration framework. Người không viết được code production sẽ bị hạn chế nặng; data engineer vẫn là software engineer.

**Kiến trúc là khối xây dựng.** Data engineer phải hiểu cách xây kiến trúc tối ưu hiệu năng và chi phí ở mức cao, dùng component đóng gói sẵn (prepackaged) hoặc tự phát triển (homegrown). Rốt cuộc, kiến trúc và các công nghệ cấu thành chỉ là những khối xây dựng để phục vụ data engineering lifecycle. Nhắc lại các giai đoạn: Generation, Storage, Ingestion, Transformation, Serving; và các undercurrents: Security, Data management, DataOps, Data architecture, Orchestration, Software engineering. Phóng gần hơn, phần này bàn một số kỹ năng dữ liệu và công nghệ mang tính chiến thuật mà data engineer cần; chi tiết hơn ở các chương sau.

**Data engineer có cần biết code không?** Người ta hay hỏi vậy. Câu trả lời ngắn: **có**. Data engineer nên có năng lực software engineering ở mức production-grade. Tác giả lưu ý bản chất các dự án phát triển phần mềm mà data engineer đảm nhận đã thay đổi căn bản trong vài năm gần đây. Các dịch vụ fully managed giờ thay thế phần lớn công sức lập trình low-level mà trước đây kỹ sư phải làm; họ nay dùng managed open source và các sản phẩm software-as-a-service (SaaS) plug-and-play đơn giản. Ví dụ, data engineer nay tập trung vào các abstraction ở mức cao hoặc viết pipeline dưới dạng code bên trong một orchestration framework.

Ngay cả trong một thế giới trừu tượng hơn, best practice của software engineering vẫn mang lại lợi thế cạnh tranh, và những data engineer có thể lặn sâu vào chi tiết kiến trúc của một codebase sẽ cho công ty một lợi thế khi phát sinh nhu cầu kỹ thuật cụ thể. Tóm lại, một data engineer không viết được code production-grade sẽ bị cản trở nghiêm trọng, và tác giả không thấy điều này sớm thay đổi. Data engineer **vẫn là software engineer**, bên cạnh nhiều vai trò khác của họ.

**Data engineer nên biết ngôn ngữ nào?** Sách chia ngôn ngữ lập trình của data engineering thành hai nhóm: chính (primary) và phụ (secondary). Tại thời điểm viết sách, các ngôn ngữ **chính** là SQL, Python, một ngôn ngữ Java Virtual Machine (JVM) — thường là Java hoặc Scala — và bash:

| Ngôn ngữ | Vai trò |
| --- | --- |
| SQL | Interface phổ biến nhất cho database và data lake; từng bị gạt bởi MapReduce, nay lại là "lingua franca" của dữ liệu |
| Python | Cầu nối data engineering – data science; nhiều tool viết bằng/có API Python; "second-best language at everything"; nền của pandas, NumPy, Airflow, scikit-learn, TensorFlow, PyTorch, PySpark; là "keo" giữa các component |
| JVM (Java, Scala) | Phổ biến trong dự án Apache (Spark, Hive, Druid); thường nhanh hơn Python và mở được tính năng low-level hơn API Python (ví dụ Spark, Beam) |
| bash | CLI của Linux; dùng để script, thao tác OS, awk/sed xử lý file trong pipeline, gọi từ orchestration; trên Windows có thể thay bằng PowerShell |

- **SQL**: interface phổ biến nhất cho database và data lake. Sau một thời gian ngắn bị gạt sang bên vì nhu cầu viết code MapReduce custom cho xử lý big data, SQL (dưới nhiều dạng) đã tái xuất thành "lingua franca" (ngôn ngữ chung) của dữ liệu.
- **Python**: ngôn ngữ cầu nối giữa data engineering và data science. Ngày càng nhiều tool data engineering được viết bằng Python hoặc có Python API. Nó được biết tới là "ngôn ngữ giỏi thứ nhì ở mọi thứ" (the second-best language at everything). Python nằm bên dưới các data tool phổ biến như pandas, NumPy, Airflow, scikit-learn, TensorFlow, PyTorch và PySpark. Python là "keo" giữa các component bên dưới và thường là ngôn ngữ API hạng nhất để giao tiếp với một framework.
- **Ngôn ngữ JVM như Java và Scala**: phổ biến trong các dự án open source của Apache như Spark, Hive và Druid. JVM nhìn chung có hiệu năng cao hơn Python và có thể mở ra các tính năng ở mức thấp hơn so với Python API (ví dụ trường hợp của Apache Spark và Beam). Hiểu Java hoặc Scala sẽ có lợi nếu bạn dùng một data framework open source phổ biến.
- **bash**: command-line interface của hệ điều hành Linux. Biết lệnh bash và thoải mái dùng CLI sẽ cải thiện đáng kể năng suất và workflow khi cần viết script hoặc thao tác hệ điều hành. Ngay cả ngày nay, data engineer vẫn thường dùng các command-line tool như **awk** hay **sed** để xử lý file trong data pipeline, hoặc gọi lệnh bash từ orchestration framework. Nếu dùng Windows, có thể thay bash bằng **PowerShell**.

## Sức mạnh bất ngờ của SQL   ^[fundamentals-of-data-engineering#s45]

**SQL trở lại.** Sự ra đời của MapReduce và kỷ nguyên big data từng đẩy SQL vào vị trí "lỗi thời". Từ đó, nhiều bước phát triển đã tăng mạnh tính hữu dụng của SQL trong data engineering lifecycle. **Spark SQL, Google BigQuery, Snowflake, Hive** và nhiều data tool khác có thể xử lý lượng dữ liệu khổng lồ bằng ngữ nghĩa SQL **declarative, set-theoretic** (khai báo, dựa trên lý thuyết tập hợp). SQL cũng được nhiều framework streaming hỗ trợ, như **Apache Flink, Beam và Kafka**. Tác giả tin data engineer có năng lực phải **rất thành thạo SQL**.

**Nhưng SQL không phải là tất cả.** Có phải SQL là ngôn ngữ "một cho tất cả"? Hoàn toàn không. SQL là công cụ mạnh, giải nhanh các bài toán analytics và data transformation phức tạp. Vì **thời gian là ràng buộc chính đối với throughput của đội data engineering**, kỹ sư nên đón nhận các tool kết hợp được sự đơn giản và năng suất cao. Data engineer cũng nên phát triển chuyên môn trong việc **kết hợp SQL với các thao tác khác**, hoặc bên trong framework như Spark và Flink, hoặc dùng orchestration để kết hợp nhiều tool. Data engineer cũng nên học ngữ nghĩa SQL hiện đại để xử lý parse JavaScript Object Notation (**JSON**) và dữ liệu lồng nhau (nested data), và cân nhắc tận dụng một framework quản lý SQL như **dbt (Data Build Tool)**.

**Biết khi nào SQL không hợp.** Một data engineer thành thạo cũng nhận ra khi nào SQL không phải công cụ đúng cho việc, và có thể chọn và code bằng một lựa chọn thay thế phù hợp. Một chuyên gia SQL có lẽ viết được query để stem và tokenize văn bản thô trong một pipeline natural language processing (NLP), nhưng cũng sẽ nhận ra rằng code bằng **native Spark** là lựa chọn vượt trội hơn hẳn so với "bài tập tự hành xác" đó.

**Ngôn ngữ phụ.** Data engineer cũng có thể cần thành thạo các ngôn ngữ lập trình phụ, gồm **R, JavaScript, Go, Rust, C/C++, C# và Julia**. Phát triển bằng các ngôn ngữ này thường cần thiết khi chúng phổ biến trong công ty hoặc được dùng với các data tool chuyên ngành. Ví dụ, **JavaScript** đã tỏ ra phổ biến làm ngôn ngữ cho user-defined function (UDF) trong cloud data warehouse. Còn **C# và PowerShell** là thiết yếu ở các công ty tận dụng Azure và hệ sinh thái Microsoft.

## Theo kịp một lĩnh vực thay đổi nhanh   ^[fundamentals-of-data-engineering#s46]

Phần này mở bằng câu của **Stewart Brand**: một khi công nghệ mới cán qua bạn, nếu bạn không phải là một phần của chiếc xe lu, bạn là một phần của mặt đường.

Làm sao giữ kỹ năng sắc bén trong một lĩnh vực thay đổi nhanh như data engineering? Nên tập trung vào tool mới nhất hay đào sâu vào fundamentals? Lời khuyên của tác giả: **tập trung vào fundamentals** để hiểu những gì sẽ không thay đổi; **theo dõi các bước phát triển đang diễn ra** để biết lĩnh vực đang đi về đâu. Paradigm và practice mới được giới thiệu liên tục, và việc cập nhật là trách nhiệm của bạn. Hãy cố gắng hiểu các công nghệ mới sẽ hữu ích thế nào trong lifecycle.

## Type A và Type B data engineer   ^[fundamentals-of-data-engineering#s47-s49]

- Mô tả công việc hay vẽ data engineer như "unicorn" biết mọi kỹ năng; thực tế không phải ai cũng làm cùng loại việc. Data maturity giúp hiểu loại thử thách công ty gặp.
- Mượn từ data science (Robert Chang: type A = *analysis*, tìm insight; type B = *building*, xây hệ thống đưa data science vào production), sách chia:

**Dải vai trò từ A tới B.** Dù các bản mô tả công việc vẽ data engineer như một "unicorn" phải sở hữu mọi kỹ năng dữ liệu có thể tưởng tượng, data engineer không phải ai cũng làm cùng loại việc hay có cùng bộ kỹ năng. Data maturity là kim chỉ nam hữu ích để hiểu các loại thách thức dữ liệu mà công ty sẽ gặp khi phát triển năng lực dữ liệu. Có ích khi nhìn vào vài khác biệt then chốt trong loại công việc data engineer làm. Dù các phân biệt này đơn giản hóa, chúng làm rõ data scientist và data engineer làm gì, và tránh gộp cả hai vai trò vào "thùng unicorn".

Trong data science có khái niệm data scientist type A và type B (Robert Chang, "Doing Data Science at Twitter", *Medium*, 20/6/2015). *Type A data scientist* — *A* là *analysis* — tập trung hiểu và rút insight từ dữ liệu. *Type B data scientist* — *B* là *building* — có nền tảng tương tự type A và có kỹ năng lập trình mạnh; type B xây các hệ thống giúp data science chạy được trong production. Mượn dải liên tục này, sách tạo phân biệt tương tự cho hai kiểu data engineer:

| | Type A — *Abstraction* | Type B — *Build* |
| --- | --- | --- |
| Cách làm | Tránh heavy lifting không khác biệt, giữ kiến trúc trừu tượng và đơn giản, không "phát minh lại bánh xe"; quản lý lifecycle chủ yếu bằng sản phẩm off-the-shelf, managed service | Xây tool và hệ thống dữ liệu scale được, tận dụng năng lực cốt lõi và lợi thế cạnh tranh |
| Ở đâu | Mọi ngành, mọi mức data maturity | Phổ biến ở stage 2–3, hoặc khi use case ban đầu quá đặc thù/mission-critical cần tool custom ngay |

- **Type A data engineer** — *A* là *abstraction*. Data engineer kiểu này tránh undifferentiated heavy lifting, giữ data architecture trừu tượng và đơn giản nhất có thể, không phát minh lại bánh xe. Họ quản lý data engineering lifecycle chủ yếu bằng các sản phẩm, managed service và tool hoàn toàn off-the-shelf. Type A làm ở các công ty thuộc mọi ngành và mọi mức data maturity.
- **Type B data engineer** — *B* là *build*. Họ xây các data tool và hệ thống scale được và tận dụng năng lực cốt lõi cùng lợi thế cạnh tranh của công ty. Trong dải data maturity, type B thường gặp hơn ở công ty stage 2 và 3 (scaling và leading with data), hoặc khi một use case dữ liệu ban đầu độc đáo và mission-critical tới mức cần data tool custom ngay từ đầu.

- Hai kiểu có thể cùng công ty, thậm chí cùng một người. Thường tuyển type A trước để đặt nền, kỹ năng type B được học hoặc tuyển khi cần.

## Internal-facing và external-facing data engineer   ^[fundamentals-of-data-engineering#s50-s51]

**Data engineer bên trong tổ chức.** Data engineer không làm việc trong chân không. Tùy việc đang làm, họ tương tác với người kỹ thuật và phi kỹ thuật và hướng về nhiều phía khác nhau (bên trong và bên ngoài). Phần này xem data engineer làm gì trong tổ chức và tương tác với ai.

Một data engineer phục vụ nhiều end user và hướng về nhiều phía bên trong lẫn bên ngoài (Figure 1-9: các hướng mà data engineer đối mặt). Vì không phải workload và trách nhiệm data engineering nào cũng giống nhau, cần hiểu data engineer phục vụ ai. Tùy use case cuối, trách nhiệm chính của data engineer là external-facing, internal-facing, hoặc pha trộn cả hai.

- **External-facing data engineer**: thường gắn với người dùng của các ứng dụng hướng ra bên ngoài, như ứng dụng social media, thiết bị Internet of Things (IoT) và platform e-commerce. Data engineer này thiết kế kiến trúc, xây và quản lý các hệ thống thu thập, lưu trữ và xử lý dữ liệu transactional và event từ các ứng dụng đó. Hệ thống họ xây có một **vòng phản hồi** từ ứng dụng tới data pipeline, rồi quay lại ứng dụng (Figure 1-10: hệ thống của external-facing data engineer).
  - External-facing data engineering đi kèm một bộ vấn đề riêng. Query engine hướng ngoài thường phải chịu tải **concurrency lớn hơn nhiều** so với hệ thống hướng nội. Kỹ sư cũng cần cân nhắc đặt **giới hạn chặt** lên các query mà user được chạy, để hạn chế tác động hạ tầng của bất kỳ user đơn lẻ nào. Ngoài ra, security là vấn đề phức tạp và nhạy cảm hơn nhiều với query từ bên ngoài, nhất là khi dữ liệu được query là **multitenant** (dữ liệu của nhiều khách hàng nằm chung trong một bảng).
- **Internal-facing data engineer**: thường tập trung vào các hoạt động thiết yếu cho nhu cầu của business và stakeholder nội bộ (Figure 1-11). Ví dụ: tạo và bảo trì data pipeline và data warehouse cho BI dashboard, report, quy trình business, data science và ML model.
- **Pha trộn**: trách nhiệm external-facing và internal-facing thường đan xen. Trong thực tế, dữ liệu internal-facing thường là **điều kiện tiên quyết** cho dữ liệu external-facing. Data engineer có hai nhóm user với yêu cầu rất khác nhau về query concurrency, security và nhiều thứ khác.

## Các vai trò kỹ thuật upstream   ^[fundamentals-of-data-engineering#s52-s53]

**Data engineer và các vai trò kỹ thuật khác.** Trong thực tế, data engineering lifecycle cắt ngang nhiều miền trách nhiệm. Data engineer đứng ở điểm giao của nhiều vai trò, trực tiếp hoặc qua các manager, tương tác với nhiều đơn vị tổ chức. Phần này bàn các vai trò kỹ thuật gắn với data engineering (Figure 1-12: các stakeholder kỹ thuật chủ chốt của data engineering).

Data engineer là một **hub** giữa *data producers* — như software engineer, data architect, DevOps hay site-reliability engineer (SRE) — và *data consumers* — như data analyst, data scientist và ML engineer. Ngoài ra data engineer còn tương tác với người ở các vai trò vận hành, như DevOps engineer. Với tốc độ các vai trò dữ liệu mới thành mốt (analytics engineer và ML engineer là ví dụ), đây hoàn toàn không phải danh sách đầy đủ.

**Upstream stakeholders.** Để thành công, data engineer cần hiểu data architecture đang dùng hoặc đang thiết kế, và các source system tạo ra dữ liệu mình cần. Dưới đây là vài stakeholder upstream quen thuộc: data architect, software engineer và DevOps engineer.

- **Data architect**: làm việc ở mức trừu tượng **cách data engineer một bậc**. Data architect thiết kế bản blueprint cho việc quản lý dữ liệu của tổ chức, vạch ra quy trình và kiến trúc, hệ thống dữ liệu tổng thể (nguồn: Paramita (Guha) Ghosh, "Data Architect vs. Data Engineer", Dataversity, 12/11/2021). Họ cũng là cầu nối giữa phía kỹ thuật và phi kỹ thuật của tổ chức. Data architect thành công thường mang "vết sẹo chiến trận" từ kinh nghiệm engineering dày dặn, giúp họ hướng dẫn, hỗ trợ kỹ sư trong khi truyền đạt thành công các thách thức engineering tới business stakeholder phi kỹ thuật.
  - Data architect triển khai chính sách quản lý dữ liệu xuyên các silo và đơn vị kinh doanh, lèo lái các chiến lược toàn cục như data management và data governance, và dẫn dắt các sáng kiến quan trọng. Họ thường đóng vai trò trung tâm trong **cloud migration** và thiết kế cloud **greenfield**.
  - Sự xuất hiện của cloud đã dịch chuyển ranh giới giữa data architecture và data engineering. Kiến trúc dữ liệu trên cloud linh hoạt hơn nhiều so với hệ on-premises, nên các quyết định kiến trúc vốn đòi hỏi nghiên cứu kỹ, thời gian chờ dài, hợp đồng mua sắm và lắp đặt phần cứng nay thường được đưa ra ngay trong quá trình triển khai — chỉ là một bước trong một chiến lược lớn hơn. Dù vậy, data architect vẫn sẽ là những người có tầm nhìn đầy ảnh hưởng trong doanh nghiệp, làm việc cùng data engineer để xác định bức tranh lớn của thực hành kiến trúc và chiến lược dữ liệu.
  - Tùy data maturity và quy mô công ty, data engineer có thể chồng lấn hoặc đảm nhận trách nhiệm của data architect. Vì thế data engineer nên hiểu tốt các best practice và cách tiếp cận kiến trúc.
  - Sách xếp data architect vào nhóm *upstream stakeholders* vì họ thường giúp thiết kế các tầng dữ liệu ứng dụng — chính là source system cho data engineer. Architect cũng có thể tương tác với data engineer ở nhiều giai đoạn khác của lifecycle. "Good" data architecture được bàn ở Chương 3.
- **Software engineer**: xây phần mềm và hệ thống vận hành business; phần lớn chịu trách nhiệm tạo ra **internal data** mà data engineer sẽ tiêu thụ và xử lý. Hệ thống do software engineer xây thường sinh ra application event data và log — những tài sản đáng kể theo đúng nghĩa của chúng. Dữ liệu nội bộ này tương phản với **external data** kéo về từ các platform SaaS hoặc doanh nghiệp đối tác. Ở tổ chức kỹ thuật vận hành tốt, software engineer và data engineer phối hợp **ngay từ khi khởi đầu** một dự án mới để thiết kế dữ liệu ứng dụng cho analytics và ML tiêu thụ.
  - Data engineer nên làm cùng software engineer để hiểu các ứng dụng sinh dữ liệu; volume, tần suất và format của dữ liệu sinh ra; và bất cứ điều gì khác sẽ tác động tới data engineering lifecycle, như data security và tuân thủ quy định. Ví dụ, việc này có thể là đặt kỳ vọng upstream về dữ liệu mà data engineer cần để làm việc của mình. Data engineer phải làm việc sát với software engineer.
- **DevOps engineer và site-reliability engineer (SRE)**: thường tạo ra dữ liệu qua giám sát vận hành. Sách xếp họ ở upstream của data engineer, nhưng họ cũng có thể ở downstream — tiêu thụ dữ liệu qua dashboard hoặc tương tác trực tiếp với data engineer khi phối hợp vận hành các hệ thống dữ liệu.

## Các bên liên quan downstream   ^[fundamentals-of-data-engineering#s54]

Data engineering tồn tại để phục vụ các data consumer và use case downstream. Phần này bàn cách data engineer tương tác với các vai trò downstream, và giới thiệu vài mô hình phục vụ, gồm đội data engineering tập trung (centralized) và cross-functional team.

**Data scientist.**
- Data scientist xây các model hướng tới tương lai để đưa ra dự báo và gợi ý. Các model này sau đó được đánh giá trên dữ liệu live để tạo giá trị theo nhiều cách. Ví dụ, model scoring có thể quyết định các hành động tự động đáp lại điều kiện real-time, gợi ý sản phẩm cho khách hàng dựa trên lịch sử duyệt web trong phiên hiện tại, hoặc đưa ra dự báo kinh tế live cho trader dùng.
- Theo "folklore" phổ biến trong ngành, data scientist dành **70% đến 80%** thời gian để thu thập, làm sạch và chuẩn bị dữ liệu. Chú thích của sách: có nhiều nguồn cho quan niệm này; dù cliché này phổ biến, đã nảy sinh một cuộc tranh luận lành mạnh về tính đúng đắn của nó trong các bối cảnh thực tế khác nhau (xem Leigh Dodds, "Do Data Scientists Spend 80% of Their Time Cleaning Data? Turns Out, No?", Lost Boy blog, 31/1/2020; và Alex Woodie, "Data Prep Still Dominates Data Scientists' Time, Survey Finds", *Datanami*, 6/7/2020).
- Theo kinh nghiệm của tác giả, các con số này thường phản ánh practice data science và data engineering **non nớt**. Cụ thể: nhiều framework data science phổ biến có thể thành nút thắt nếu không được scale đúng mức. Data scientist chỉ làm trên một workstation buộc mình phải downsample dữ liệu, khiến chuẩn bị dữ liệu phức tạp hơn đáng kể và có thể làm giảm chất lượng model họ tạo ra. Hơn nữa, code và môi trường phát triển local thường khó deploy lên production, và thiếu tự động hóa cản trở nặng workflow data science.
- Nếu data engineer làm tốt việc của mình và cộng tác thành công, data scientist **không nên** phải dành thời gian thu thập, làm sạch và chuẩn bị dữ liệu sau giai đoạn khám phá ban đầu. Data engineer nên tự động hóa việc này nhiều nhất có thể.
- Nhu cầu về data science **production-ready** là động lực đáng kể đằng sau sự ra đời của nghề data engineering. Data engineer nên giúp data scientist mở đường lên production. Thực tế, chính hai tác giả đã chuyển từ data science sang data engineering sau khi nhận ra nhu cầu nền tảng này. Data engineer cung cấp tự động hóa dữ liệu và quy mô giúp data science hiệu quả hơn.

**Data analyst.**
- Data analyst (hay business analyst) tìm cách hiểu hiệu quả và xu hướng kinh doanh. Trong khi data scientist hướng tới tương lai, data analyst thường tập trung vào **quá khứ hoặc hiện tại**.
- Data analyst thường chạy query SQL trên data warehouse hoặc data lake; cũng có thể dùng spreadsheet để tính toán, phân tích và nhiều BI tool như **Microsoft Power BI, Looker hay Tableau**.
- Data analyst là chuyên gia domain về dữ liệu họ làm việc thường xuyên, hiểu rất kỹ định nghĩa, đặc điểm và các vấn đề chất lượng của dữ liệu. Khách hàng downstream điển hình của data analyst là business user, cấp quản lý và lãnh đạo điều hành.
- Data engineer làm cùng data analyst để xây pipeline cho các nguồn dữ liệu mới mà business cần. Chuyên môn nghiệp vụ của data analyst là vô giá trong việc cải thiện data quality, và họ thường cộng tác với data engineer ở vai trò này.

**Machine learning engineer và AI researcher.**
- **ML engineer** chồng lấn với data engineer và data scientist. ML engineer phát triển kỹ thuật ML nâng cao, train model, thiết kế và bảo trì hạ tầng chạy các quy trình ML trong môi trường production có quy mô. ML engineer thường có kiến thức làm việc nâng cao về ML, các kỹ thuật deep learning và framework như **PyTorch hay TensorFlow**.
- ML engineer cũng hiểu phần cứng, dịch vụ và hệ thống cần để chạy các framework này, cả cho model training lẫn model deployment ở quy mô production. ML flow thường chạy trong môi trường cloud, nơi ML engineer có thể dựng và scale tài nguyên hạ tầng theo nhu cầu hoặc dựa vào managed service.
- Ranh giới giữa ML engineering, data engineering và data science **mờ nhạt**. Data engineer có thể có một số trách nhiệm vận hành đối với hệ thống ML, và data scientist có thể làm sát với ML engineering khi thiết kế các quy trình ML nâng cao.
- Thế giới ML engineering đang lớn nhanh như quả cầu tuyết và song song với nhiều bước phát triển đang diễn ra trong data engineering. Trong khi vài năm trước sự chú ý của ML tập trung vào cách xây model, ML engineering nay ngày càng nhấn mạnh việc đưa vào các best practice của machine learning operations (**MLOps**) và các practice trưởng thành khác vốn đã được áp dụng trong software engineering và DevOps.
- **AI researcher** nghiên cứu các kỹ thuật ML mới, tiên tiến. Họ có thể làm trong công ty công nghệ lớn, các startup chuyên về sở hữu trí tuệ (**OpenAI, DeepMind**) hoặc cơ sở học thuật. Một số người nghiên cứu bán thời gian kèm trách nhiệm ML engineering trong công ty; người làm trong các lab ML chuyên biệt thường dành **100%** cho nghiên cứu. Bài toán nghiên cứu có thể nhắm tới ứng dụng thực tế trước mắt hoặc các minh chứng trừu tượng hơn về AI. **DALL-E, Gato AI, AlphaGo và GPT-3/GPT-4** là những ví dụ tuyệt vời về dự án nghiên cứu ML; với tốc độ tiến bộ của ML, tác giả cho rằng các ví dụ này rất có thể sẽ trông cổ lỗ chỉ sau vài năm. Sách có dẫn một số tài liệu tham khảo trong "Additional Resources" (trang 32).
- AI researcher ở các tổ chức nhiều vốn được chuyên môn hóa cao và làm việc với các đội kỹ sư hỗ trợ. ML engineer ở môi trường học thuật thường ít nguồn lực hơn nhưng dựa vào các nhóm nghiên cứu sinh, postdoc và nhân viên trường để hỗ trợ engineering. ML engineer dành một phần cho nghiên cứu thường dựa vào cùng các đội hỗ trợ cho cả nghiên cứu lẫn production.

## Data engineer và lãnh đạo business (C-suite)   ^[fundamentals-of-data-engineering#s55-s56]

**Data engineer và lãnh đạo business.** Ngoài các vai trò kỹ thuật, data engineer còn hoạt động rộng hơn như những **"connector" của tổ chức**, thường ở năng lực phi kỹ thuật. Doanh nghiệp ngày càng dựa vào dữ liệu như phần cốt lõi của nhiều sản phẩm, hoặc chính dữ liệu là sản phẩm. Data engineer nay tham gia lập kế hoạch chiến lược và dẫn dắt các sáng kiến then chốt vượt ra ngoài ranh giới IT. Họ thường hỗ trợ data architect bằng cách làm "keo" giữa business và data science/analytics.

**Dữ liệu trong C-suite.** Lãnh đạo cấp C ngày càng tham gia vào dữ liệu và analytics, vì chúng được thừa nhận là tài sản quan trọng của doanh nghiệp hiện đại. Ví dụ, CEO nay quan tâm tới những sáng kiến từng là "lãnh địa" riêng của IT, như cloud migration hay triển khai một customer data platform mới.

| Vai trò | Quan hệ với dữ liệu / data engineer |
| --- | --- |
| CEO | Ở công ty phi công nghệ không đi vào chi tiết; cùng C-suite kỹ thuật định tầm nhìn. Data engineer cho thấy điều gì khả thi, giữ bản đồ dữ liệu có sẵn (nội bộ, bên thứ ba) theo khung thời gian, nghiên cứu thay đổi kiến trúc lớn (cloud migration, hệ thống mới, streaming) |
| CIO | Phụ trách IT, hướng nội; cần hiểu cả IT lẫn quy trình business. Phối hợp với lãnh đạo data engineering khi văn hóa dữ liệu phát triển; khi maturity thấp thì giúp định hình văn hóa; quyết định thành phần kiến trúc lớn (ERP, CRM, cloud migration, hệ thống dữ liệu) |
| CTO | Giống CIO nhưng hướng ngoại: chiến lược công nghệ cho ứng dụng bên ngoài (mobile, web, IoT — nguồn dữ liệu quan trọng). Nơi không có CIO, CTO hoặc COO kiêm. Data engineer thường báo cáo trực tiếp/gián tiếp qua CTO |
| CDO | Lập ra năm 2002 tại Capital One; chịu trách nhiệm tài sản và chiến lược dữ liệu, data product, master data management, privacy; đôi khi quản lý analytics và data engineering |
| CAO (Chief Analytics Officer) | Biến thể của CDO; khi cả hai cùng có, CDO lo công nghệ/tổ chức cung cấp dữ liệu, CAO lo analytics, chiến lược, ra quyết định; có thể quản data science/ML tùy có CDO/CTO hay không |
| CAO-2 (Chief Algorithms Officer) | Vai trò mới, rất kỹ thuật, tập trung data science/ML; thường từng là IC/lead ML, có nền nghiên cứu và bằng cao; dẫn dắt kỹ thuật, đặt agenda R&D, xây đội nghiên cứu |

Diễn giải từng vai trò:

- **Chief executive officer (CEO)**: CEO ở công ty phi công nghệ nhìn chung không bận tâm tới chi tiết vụn vặt của data framework và phần mềm. Thay vào đó, họ định ra tầm nhìn cùng các vai trò C-suite kỹ thuật và lãnh đạo dữ liệu của công ty. Data engineer cung cấp một "cửa sổ" nhìn vào những gì khả thi với dữ liệu. Data engineer và các manager của họ duy trì một bản đồ về dữ liệu nào tổ chức có — cả nội bộ lẫn từ bên thứ ba — và trong khung thời gian nào. Họ cũng được giao nghiên cứu các thay đổi lớn về data architecture cùng các vai trò engineering khác; ví dụ, data engineer thường tham gia sâu vào cloud migration, chuyển sang hệ thống dữ liệu mới, hoặc triển khai công nghệ streaming.
- **Chief information officer (CIO)**: lãnh đạo cấp cao trong C-suite chịu trách nhiệm về công nghệ thông tin trong tổ chức; đây là vai trò **hướng nội**. CIO phải có kiến thức sâu về cả công nghệ thông tin lẫn quy trình business — chỉ một trong hai là không đủ. CIO điều hành tổ chức IT, đặt chính sách thường trực, đồng thời định nghĩa và thực thi các sáng kiến quan trọng dưới sự chỉ đạo của CEO. CIO thường cộng tác với lãnh đạo data engineering ở tổ chức có văn hóa dữ liệu phát triển tốt; nếu data maturity của tổ chức chưa cao, CIO thường giúp định hình văn hóa dữ liệu. CIO làm với kỹ sư và architect để vạch các sáng kiến lớn và ra quyết định chiến lược về việc áp dụng các thành phần kiến trúc chính, như hệ enterprise resource planning (ERP) và customer relationship management (CRM), cloud migration, hệ thống dữ liệu và IT hướng nội.
- **Chief technology officer (CTO)**: tương tự CIO nhưng **hướng ra ngoài**. CTO sở hữu chiến lược công nghệ và kiến trúc then chốt cho các ứng dụng hướng ngoài, như mobile, web app và IoT — tất cả đều là nguồn dữ liệu quan trọng với data engineer. CTO thường là người giỏi công nghệ, nắm tốt nền tảng software engineering và kiến trúc hệ thống. Ở một số tổ chức không có CIO, CTO hoặc đôi khi chief operating officer (COO) đảm nhận vai trò CIO. Data engineer thường báo cáo trực tiếp hoặc gián tiếp qua CTO.
- **Chief data officer (CDO)**: vị trí CDO được lập ra năm **2002 tại Capital One** để thừa nhận tầm quan trọng ngày càng tăng của dữ liệu như tài sản business. CDO chịu trách nhiệm về tài sản dữ liệu và chiến lược dữ liệu của công ty. CDO tập trung vào tính hữu dụng business của dữ liệu nhưng nên có nền kỹ thuật vững. CDO giám sát data product, chiến lược, các sáng kiến và chức năng cốt lõi như master data management và privacy. Đôi khi CDO quản lý cả business analytics và data engineering.
- **Chief analytics officer (CAO)**: một biến thể của vai trò CDO. Khi cả hai vai trò cùng tồn tại, CDO tập trung vào công nghệ và tổ chức cần để cung cấp dữ liệu; CAO chịu trách nhiệm về analytics, chiến lược và ra quyết định cho business. CAO có thể giám sát data science và ML, nhưng điều này phụ thuộc phần lớn vào việc công ty có vai trò CDO hay CTO.
- **Chief algorithms officer (CAO-2)**: một đổi mới gần đây trong C-suite, vai trò rất kỹ thuật, tập trung cụ thể vào data science và ML. CAO-2 thường có kinh nghiệm làm individual contributor và team lead trong các dự án data science hoặc ML; thường có nền nghiên cứu ML và bằng cấp cao liên quan. CAO-2 được kỳ vọng nắm được nghiên cứu ML hiện tại và có kiến thức kỹ thuật sâu về các sáng kiến ML của công ty. Ngoài việc tạo sáng kiến business, họ cung cấp lãnh đạo kỹ thuật, đặt agenda nghiên cứu và phát triển (R&D), và xây đội nghiên cứu.

## Project manager, product manager và các quản lý khác   ^[fundamentals-of-data-engineering#s57-s59]

- **Project manager**: data engineer làm sáng kiến lớn kéo dài nhiều năm (cloud migration pipeline/warehouse, dự án greenfield). Project manager "điều phối giao thông" và gác cổng, theo Agile/Scrum (đôi khi Waterfall), lọc và ưu tiên backlog dài của business. Data engineer cùng lên kế hoạch sprint, standup; phản hồi hai chiều về tiến độ và blocker.

  Diễn giải: data engineer thường làm các sáng kiến lớn, có thể kéo dài nhiều năm. Vào thời điểm viết sách, nhiều data engineer đang làm cloud migration — chuyển pipeline và warehouse sang thế hệ data tool kế tiếp. Những data engineer khác bắt đầu các dự án greenfield, lắp ráp data architecture mới từ đầu bằng cách chọn trong một số lượng đáng kinh ngạc các lựa chọn kiến trúc và tooling best-of-breed. Các sáng kiến lớn này thường được lợi từ *project management* (khác với product management, bàn ngay sau). Trong khi data engineer hoạt động ở năng lực hạ tầng và cung cấp dịch vụ, project manager điều phối giao thông và làm người gác cổng. Phần lớn project manager làm theo một biến thể nào đó của Agile và Scrum, đôi khi vẫn còn thấy Waterfall. Business không bao giờ ngủ, và business stakeholder thường có một backlog đáng kể những thứ muốn xử lý và sáng kiến mới muốn khởi động. Project manager phải lọc một danh sách dài request và ưu tiên các deliverable then chốt để giữ dự án đúng hướng và phục vụ công ty tốt hơn. Data engineer tương tác với project manager, thường cùng lên kế hoạch sprint cho dự án và các buổi standup đi kèm sprint. Phản hồi đi theo hai chiều: data engineer thông báo cho project manager và stakeholder khác về tiến độ và blocker, còn project manager cân bằng nhịp làm việc của các đội công nghệ với nhu cầu luôn thay đổi của business.
- **Product manager**: sở hữu dòng sản phẩm — với data engineer là **data products** (xây mới hoặc cải tiến dần). Tương tác tăng khi doanh nghiệp ngày càng data-centric; cân bằng hoạt động đội kỹ thuật với nhu cầu khách hàng và business.

  Diễn giải: product manager giám sát việc phát triển sản phẩm, thường sở hữu các dòng sản phẩm. Trong bối cảnh data engineer, các sản phẩm này gọi là *data products*; chúng hoặc được xây từ đầu, hoặc là cải tiến dần trên sản phẩm có sẵn. Data engineer tương tác ngày càng thường xuyên với *product manager* khi giới doanh nghiệp chuyển sang trọng tâm data-centric. Giống project manager, product manager cân bằng hoạt động của các đội công nghệ với nhu cầu của khách hàng và business.
- **Quản lý khác**: tương tác theo mô hình **services** (đội tập trung phục vụ nhiều request) hoặc **cross-functional** (được gán cho một manager, dự án hay sản phẩm). Sách tham khảo về tổ chức data team: *Building Analytics Teams* (John Thompson) và *Data Teams* (Jesse Anderson).

  Diễn giải: data engineer tương tác với nhiều manager khác ngoài project và product manager, nhưng các tương tác này thường theo mô hình services hoặc cross-functional: data engineer hoặc phục vụ nhiều request đến như một đội tập trung, hoặc làm như một nguồn lực được gán cho một manager, dự án hay sản phẩm cụ thể. Để tìm hiểu thêm về data team và cách cấu trúc chúng, tác giả khuyên đọc *Building Analytics Teams* của John Thompson (Packt) và *Data Teams* của Jesse Anderson (Apress). Cả hai sách đưa ra framework và góc nhìn vững về vai trò của lãnh đạo với dữ liệu, nên tuyển ai, và cách dựng đội data hiệu quả nhất cho công ty.
- Kỹ sư cần hiểu sâu vấn đề phải giải, công cụ có trong tay và những người mình làm cùng và phục vụ — không chỉ code một mình. Các công ty không thuê kỹ sư chỉ để "hack" code trong cô lập; để xứng với danh xưng, kỹ sư nên phát triển hiểu biết sâu về bài toán được giao, các công cụ công nghệ trong tay, và những người họ làm việc cùng và phục vụ.

## Kết luận chương 1   ^[fundamentals-of-data-engineering#s60]

Chương 1 cho một cái nhìn tổng quan ngắn về bức tranh data engineering, gồm:

- Định nghĩa data engineering và mô tả việc data engineer làm.
- Mô tả các loại data maturity trong một công ty.
- Type A và type B data engineer.
- Những người mà data engineer làm việc cùng.

Tác giả hy vọng chương đầu đã khơi gợi hứng thú cho người đọc, dù bạn là người làm phát triển phần mềm, data scientist, ML engineer, business stakeholder, nhà khởi nghiệp hay nhà đầu tư mạo hiểm (venture capitalist). Dĩ nhiên còn rất nhiều điều cần làm rõ ở các chương sau: Chương 2 trình bày data engineering lifecycle, tiếp theo là kiến trúc ở Chương 3; các chương sau đi vào chi tiết các quyết định công nghệ cho từng phần của lifecycle. Toàn bộ lĩnh vực dữ liệu đang biến động, và trong chừng mực có thể, mỗi chương tập trung vào các *immutables* — những góc nhìn sẽ còn đúng trong nhiều năm giữa sự thay đổi không ngừng.

## Liên kết
- [[#Bối cảnh và phạm vi cuốn sách]] **USES** → [[#Data engineering lifecycle]] — ý tưởng lớn của sách là lifecycle
- [[#Mục tiêu học tập và cấu trúc sách]] **DETAILS** → [[#Bối cảnh và phạm vi cuốn sách]] — chi tiết các phần và chương của sách
- [[#Data engineering được mô tả thế nào]] **PREREQUISITE_OF** → [[#Định nghĩa data engineering và data engineer]] — định nghĩa của sách rút ra từ điểm chung các định nghĩa chuyên gia
- [[#Định nghĩa data engineering và data engineer]] **USES** → [[#Data engineering lifecycle]] — data engineer được định nghĩa là người quản lý lifecycle
- [[#Đầu những năm 2000: data engineering hiện đại ra đời]] **PREREQUISITE_OF** → [[#Những năm 2000–2010: big data engineering]] — Google papers và Hadoop sinh ra big data engineer
- [[#Những năm 2020: engineering cho data lifecycle]] **CONTRASTS_WITH** → [[#Những năm 2000–2010: big data engineering]] — từ chăm chút framework monolithic sang tool managed, trừu tượng
- [[#Giai đoạn đầu (1980–2000): từ data warehousing tới web]] **CONTRASTS_WITH** → [[#Những năm 2020: engineering cho data lifecycle]] — data management "enterprisey" quay lại nhưng phi tập trung, agile
- [[#Data engineering và data science]] **CONTRASTS_WITH** → [[#Kỹ năng và hoạt động của data engineer]] — data engineer không xây ML model, lo tầng dưới của hierarchy
- [[#Ba giai đoạn data maturity]] **DETAILS** → [[#Data maturity]] — chi tiết từng stage của mô hình 3 giai đoạn
- [[#Type A và Type B data engineer]] **USES** → [[#Ba giai đoạn data maturity]] — Type B phổ biến ở stage 2–3
- [[#Trách nhiệm kỹ thuật và ngôn ngữ chính]] **DETAILS** → [[#Nền tảng và kỹ năng của data engineer]] — kỹ năng công nghệ cụ thể
- [[#Trách nhiệm business]] **DETAILS** → [[#Nền tảng và kỹ năng của data engineer]] — kỹ năng business cụ thể
- [[#Sức mạnh bất ngờ của SQL]] **DETAILS** → [[#Trách nhiệm kỹ thuật và ngôn ngữ chính]] — đi sâu SQL và ngôn ngữ phụ
- [[#Các vai trò kỹ thuật upstream]] **CONTRASTS_WITH** → [[#Các bên liên quan downstream]] — producer vs consumer dữ liệu
- [[#Các bên liên quan downstream]] **EXPLAINS** → [[#Data engineering và data science]] — vì sao data scientist mất 70–80% thời gian chuẩn bị dữ liệu
- [[#Kết luận chương 1]] **DETAILS** → [[#Định nghĩa data engineering và data engineer]] — tóm tắt các ý chính của chương

## Key Takeaways
- Data engineering = phát triển, triển khai, bảo trì hệ thống biến raw data thành thông tin chất lượng cao cho analysis/ML; giao điểm của security, data management, DataOps, data architecture, orchestration, software engineering.
- Lifecycle 5 giai đoạn (generation, storage, ingestion, transformation, serving) + 6 undercurrents là khung bền vững hơn mọi công nghệ.
- Lịch sử: data warehouse (Inmon 1989, Kimball, MPP) → Google GFS/MapReduce, Hadoop 2006, AWS → big data engineer → đơn giản hóa → data lifecycle engineer (2020s).
- Data engineering nằm upstream data science; nền dữ liệu vững phải có trước AI/ML.
- Công việc phụ thuộc data maturity (starting → scaling → leading); nút thắt khi scale là con người, không phải công nghệ; tránh undifferentiated heavy lifting, chỉ custom khi tạo lợi thế cạnh tranh.
- Ngôn ngữ chính: SQL, Python, JVM, bash; SQL cực kỳ quan trọng nhưng không phải mọi thứ.
- Type A (abstraction) vs Type B (build); internal- vs external-facing; data engineer là hub giữa producer và consumer, và làm việc cả với C-suite, project/product manager.

## Liên quan
- [[de-lifecycle-stages]] — Chương 2 trình bày chi tiết các giai đoạn lifecycle giới thiệu ở đây
- [[de-lifecycle-undercurrents]] — Chương 2 trình bày chi tiết các undercurrents (DataOps…) nêu ở đây
- [[data-architecture-principles]] — Chương 3 bàn "good" data architecture mà stage 1 và data architect được dẫn tới
- [[data-architecture-concepts-and-types]] — MPP được nói thêm ở Chương 3
- [[choosing-data-technologies]] — Chương 4 framework chọn công nghệ (Preface nhắc công nghệ khác kiến trúc)
- [[transformations]] — MapReduce được nói thêm ở Chương 8
- [[security-and-privacy]] — Chương 10 security và privacy (GDPR, CCPA)
- [[future-of-data-engineering]] — Chương 11 dự đoán tương lai lĩnh vực
- [[serialization-compression-network]] — Appendix A, B về serialization/compression và cloud networking

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, Preface và chương 1
