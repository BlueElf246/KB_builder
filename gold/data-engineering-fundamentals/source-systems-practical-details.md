---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s296-s347]
updated: 2026-12-03
---

# Source systems: chi tiết thực hành, stakeholders và undercurrents

Nửa sau Chương 5 đi vào chi tiết thực hành khi làm việc với source systems hiện đại: các loại database (relational và NoSQL), API (REST, GraphQL, webhooks, gRPC), data sharing, dữ liệu bên thứ ba, message queue và event-streaming platform. Bài cũng trình bày cách làm việc với stakeholders thượng nguồn (data contract, SLA/SLO) và tác động của các undercurrents lên source systems.

## Tổng quan phần practical details   ^[fundamentals-of-data-engineering#s296]

Phần này bàn các chi tiết thực hành khi tương tác với source system hiện đại: đi sâu vào những database, API và khía cạnh khác mà data engineer thường gặp. Những thông tin này có "hạn sử dụng" ngắn hơn các ý chính đã bàn trước đó (xem [[source-systems-main-ideas]]): các framework API phổ biến, database và nhiều chi tiết khác sẽ tiếp tục thay đổi nhanh. Dù vậy, đây là kiến thức then chốt với một data engineer đang đi làm. Sách khuyên học phần này như **kiến thức nền (baseline)**, đồng thời đọc rộng để theo kịp các diễn biến mới.

## Database: các cân nhắc chính   ^[fundamentals-of-data-engineering#s297-s305]

Mục này xem xét các công nghệ database thường gặp ở source system và những cân nhắc tổng quát khi làm việc với chúng. Có bao nhiêu use case dữ liệu thì có bấy nhiêu loại database. Sách nêu các ý lớn xuất hiện ở nhiều công nghệ database khác nhau — cả loại làm backend cho ứng dụng phần mềm lẫn loại phục vụ analytics:

| Khía cạnh | Câu hỏi cần trả lời |
| --- | --- |
| DBMS | Hệ lưu và phục vụ dữ liệu, gồm storage engine, query optimizer, disaster recovery và các thành phần quản lý khác |
| Lookups | DB tìm dữ liệu thế nào? Có index không, thiết kế/bảo trì index ra sao, tận dụng để extract hiệu quả; nên biết B-tree và LSM (log-structured merge-tree) |
| Query optimizer | Có optimizer không, đặc điểm thế nào? |
| Scaling và distribution | Scale theo nhu cầu không? Horizontal (thêm node) hay vertical (thêm tài nguyên một máy)? |
| Modeling patterns | Pattern nào hợp (normalization hay wide table) — xem Chương 8 |
| CRUD | Query/create/update/delete thế nào — mỗi loại DB xử lý CRUD khác nhau |
| Consistency | Fully consistent hay mô hình nới lỏng (eventual consistency)? Có tùy chọn consistency cho read/write (strongly consistent reads)? |

Diễn giải thêm:
- **Database management system (DBMS)** là hệ database dùng để lưu và phục vụ dữ liệu, gồm storage engine, query optimizer, disaster recovery và các thành phần then chốt khác để quản lý hệ database.
- **Lookups**: index giúp tăng tốc lookup, nhưng không phải database nào cũng có index. Cần biết database của mình có dùng index không; nếu có, đâu là pattern tốt nhất để thiết kế và bảo trì chúng, và cách tận dụng index để extract hiệu quả. Hiểu cơ bản các loại index chính — B-tree và log-structured merge-tree (LSM) — cũng có ích.
- **Scaling và distribution**: database có scale theo nhu cầu không, dùng chiến lược scale nào — theo chiều ngang (thêm node database) hay chiều dọc (thêm tài nguyên trên một máy)?
- **Modeling patterns**: pattern modeling nào hợp nhất với database (vd. normalization hay wide table) — bàn ở [[data-modeling]] (Chương 8).
- **Consistency**: database fully consistent, hay hỗ trợ mô hình consistency nới lỏng (vd. eventual consistency)? Có hỗ trợ chế độ consistency tuỳ chọn cho đọc và ghi (vd. strongly consistent reads)?

Sách chia database thành hai nhóm relational và nonrelational. Thực ra nhóm nonrelational đa dạng hơn nhiều, nhưng relational database vẫn chiếm chỗ đáng kể trong backend ứng dụng.

## Relational databases (RDBMS)   ^[fundamentals-of-data-engineering#s306]

**Lịch sử.** *Relational database management system* (RDBMS) là một trong những backend ứng dụng phổ biến nhất. Relational database được phát triển tại IBM trong thập niên 1970 và được Oracle phổ biến hoá trong thập niên 1980. Sự phát triển của internet kéo theo sự trỗi dậy của LAMP stack (Linux, Apache web server, MySQL, PHP) và sự bùng nổ các lựa chọn RDBMS thương mại lẫn open source. Ngay cả khi NoSQL nổi lên, relational database vẫn cực kỳ phổ biến.

**Cấu trúc dữ liệu.** Dữ liệu được lưu trong bảng gồm các *relation* (row), mỗi relation chứa nhiều *field* (column) — sách dùng *column* và *field* thay thế nhau trong toàn cuốn. Mọi relation trong bảng có cùng *schema*: một dãy cột với kiểu tĩnh được gán, như string, integer hay float. Row thường được lưu thành một dãy byte liên tục trên đĩa (Figure 5-7: RDBMS lưu và truy xuất dữ liệu ở mức row).

**Primary key và foreign key.** Bảng thường được index theo *primary key* — một field duy nhất cho mỗi row; chiến lược index của primary key gắn chặt với cách bố trí bảng trên đĩa. Bảng còn có thể có nhiều *foreign key* — field có giá trị liên kết với giá trị primary key của bảng khác — giúp join và cho phép các schema phức tạp trải dữ liệu qua nhiều bảng. Đặc biệt, có thể thiết kế một **normalized schema**. Normalization là chiến lược đảm bảo dữ liệu trong record không bị nhân bản ở nhiều nơi, nhờ đó không phải cập nhật trạng thái ở nhiều chỗ cùng lúc và tránh mâu thuẫn (Chương 8).

**ACID và application state.** Hệ RDBMS thường ACID compliant. Kết hợp normalized schema, ACID compliance và khả năng chịu transaction rate cao khiến relational database lý tưởng để lưu **application state thay đổi nhanh**. Thách thức cho data engineer là xác định cách **bắt được thông tin state theo thời gian**.

Bàn đầy đủ lý thuyết, lịch sử và công nghệ RDBMS nằm ngoài phạm vi sách. Tác giả khuyến khích tự học các hệ RDBMS, relational algebra và chiến lược normalization vì chúng phổ biến và sẽ gặp thường xuyên (sách gợi ý ở "Additional Resources", trang 188).

## Nonrelational databases (NoSQL)   ^[fundamentals-of-data-engineering#s307]

**Bối cảnh.** Relational database tuyệt vời cho nhiều use case, nhưng không phải giải pháp một-cỡ-cho-tất-cả. Tác giả thường thấy người ta bắt đầu với relational database với ấn tượng đó là "thiết bị vạn năng" và nhồi vô số use case, workload vào. Khi yêu cầu dữ liệu và query thay đổi, relational database sụp đổ dưới chính sức nặng của nó; lúc đó cần một database phù hợp với workload cụ thể đang chịu áp lực. Đó là chỗ của nonrelational hay NoSQL database. *NoSQL* — viết tắt *not only SQL* — chỉ cả một lớp database từ bỏ paradigm relational. Một mặt, bỏ ràng buộc relational có thể cải thiện performance, scalability và schema flexibility. Nhưng như mọi thứ trong kiến trúc, luôn có đánh đổi: NoSQL thường bỏ nhiều đặc tính của RDBMS như strong consistency, join hay fixed schema.

**Lịch sử.** Một chủ đề lớn của sách là đổi mới dữ liệu diễn ra liên tục; nhìn nhanh lịch sử NoSQL giúp hiểu vì sao và bằng cách nào các đổi mới ảnh hưởng tới công việc data engineer. Đầu những năm 2000, các công ty tech như Google và Amazon bắt đầu vượt quá khả năng của relational database và tiên phong các database phân tán, phi quan hệ mới để scale nền tảng web. Thuật ngữ *NoSQL* xuất hiện lần đầu năm 1998, nhưng phiên bản hiện đại do **Eric Evans** đặt ra trong những năm 2000 (theo Keith D. Foote, "A Brief History of Non-Relational Databases", Dataversity, 2018). Evans kể trong một blog năm 2009: ông vừa dự nosqleast, nơi một chủ đề nóng là chính cái tên "nosql" — nhiều người lo cái tên gửi đi thông điệp không phù hợp hoặc không chính xác. Ông không nhận ý tưởng là của mình nhưng phải nhận một phần lỗi về cái tên: Johan Oskarsson khi tổ chức meetup đầu tiên đã hỏi trên IRC "tên nào hay?", và đó là một trong ba, bốn gợi ý ông buột ra trong khoảng 45 giây mà không suy nghĩ. Điều ông tiếc không phải ở những gì cái tên nói mà ở những gì nó không nói: khi Johan nghĩ ra meetup, có vẻ anh nghĩ tới Big Data và các hệ phân tán scale tuyến tính, nhưng cái tên mơ hồ tới mức mở cửa cho bài nói về bất cứ thứ gì lưu dữ liệu mà không phải RDBMS. Tới năm 2022 NoSQL vẫn mơ hồ, nhưng đã được dùng rộng rãi để chỉ cả một vũ trụ database "new school" thay thế relational.

Có rất nhiều loại NoSQL cho gần như mọi use case có thể tưởng tượng; vì quá nhiều để bàn hết, sách xét sáu loại: **key-value, document, wide-column, graph, search và time series**. Tất cả đều rất phổ biến; data engineer nên hiểu chúng, gồm các cân nhắc khi dùng, cấu trúc dữ liệu chúng lưu, và cách tận dụng từng loại trong data engineering lifecycle.

### Key-value stores
- *Key-value database* là database phi quan hệ truy xuất record bằng một key xác định duy nhất mỗi record — giống cấu trúc hash map hay dictionary trong nhiều ngôn ngữ lập trình nhưng có thể scale hơn. Key-value store bao trùm nhiều loại NoSQL khác, ví dụ document store và wide-column database.
- Các loại key-value database khác nhau có đặc tính hiệu năng khác nhau cho các nhu cầu ứng dụng khác nhau. Ví dụ **in-memory key-value** phổ biến để cache dữ liệu session cho ứng dụng web và mobile, nơi cần lookup siêu nhanh và concurrency cao. Storage ở các hệ này thường tạm thời — database tắt là dữ liệu biến mất. Những cache này giảm áp lực cho database chính của ứng dụng và trả lời nhanh.
- Key-value store cũng phục vụ được ứng dụng cần persistence bền vững cao. Một ứng dụng ecommerce có thể cần lưu và cập nhật lượng khổng lồ thay đổi event state của user và đơn hàng: user đăng nhập, click qua nhiều màn hình, thêm hàng vào giỏ rồi checkout — mỗi event phải được lưu bền để truy xuất. Key-value store thường persist dữ liệu xuống đĩa và qua nhiều node để hỗ trợ use case như vậy.

### Document stores
- *Document store* là một key-value store chuyên biệt. Ở đây *document* là một object lồng nhau — thực tế có thể coi mỗi document là một object JSON. Document được lưu trong collection và truy xuất theo key; *collection* gần tương đương một table trong relational database (Table 5-2):

| RDBMS | Document database |
| --- | --- |
| Table | Collection |
| Row | Document, items, entity |

- **Không có join.** Khác biệt then chốt: document store không hỗ trợ join, nên dữ liệu không dễ *normalize* (tách ra nhiều bảng). Ứng dụng vẫn có thể join thủ công: code tra một document, lấy một thuộc tính, rồi truy xuất document khác. Lý tưởng là mọi dữ liệu liên quan nằm trong cùng một document. Trong nhiều trường hợp, cùng một dữ liệu phải lưu ở nhiều document trải qua nhiều collection, và software engineer phải cẩn thận cập nhật thuộc tính ở mọi nơi nó được lưu (nhiều document store hỗ trợ khái niệm transaction để làm việc này dễ hơn).
- **Schema linh hoạt — phúc và hoạ.** Document database thường đón nhận toàn bộ sự linh hoạt của JSON và không ép schema hay type. Một mặt, schema rất linh hoạt, biểu đạt tốt và tiến hoá theo ứng dụng. Mặt khác, tác giả đã thấy document database trở thành "ác mộng" để quản lý và query: nếu developer không cẩn thận quản lý schema evolution, dữ liệu có thể trở nên mâu thuẫn và phình to theo thời gian. Schema evolution còn có thể làm vỡ ingestion downstream và gây đau đầu cho data engineer nếu không được thông báo kịp thời (trước khi deploy).
- **Ví dụ**: dữ liệu lưu trong collection `users`, key của collection là `id`; mỗi document có `name` (với hai phần tử con `first` và `last`) và một mảng các ban nhạc yêu thích của user (`favorite_bands`). Để query, truy xuất record theo key. Hầu hết document database cũng hỗ trợ tạo index và lookup table để truy xuất document theo thuộc tính cụ thể — thường vô giá khi phát triển ứng dụng cần tìm document theo nhiều cách; ví dụ có thể đặt index trên `name`.

Document ví dụ trong sách (nguyên văn; bản clip mất khoảng trắng và tách làm hai khối):

```
{
"users":[
{
"id":1234,
"name":{
"first":"Joe",
"last":"Reis"
},
"favorite_bands":[
"AC/DC",
"Slayer",
"WuTang Clan",
"Action Bronson"
]
},
{
"id":1235,
"name":{
"first":"Matt",
"last":"Housley"
},
"favorite_bands":[
"Dave Matthews Band",
"Creed",
"Nickelback"
```

```
]
}
]
}
```

- **Không ACID, eventually consistent.** Một chi tiết kỹ thuật then chốt khác: khác relational database, document store nói chung không ACID compliant. Cần chuyên môn sâu về document store cụ thể để hiểu performance, tuning, cấu hình, tác động lên ghi, consistency, durability… Ví dụ nhiều document store là *eventually consistent*. Cho phép phân tán dữ liệu trên cluster là lợi thế cho scale và hiệu năng, nhưng có thể dẫn tới thảm hoạ khi kỹ sư và developer không hiểu hệ quả (sách dẫn loạt bài xuất sắc của Nemil Dalal về lịch sử MongoDB, kể những câu chuyện rùng mình về lạm dụng database và hậu quả với các startup non trẻ).
- **Analytics trên document store.** Kỹ sư thường phải chạy full scan để extract toàn bộ dữ liệu của một collection, hoặc dùng chiến lược CDC để gửi event tới một stream đích. Full scan có hệ quả cả về hiệu năng lẫn chi phí: scan thường làm chậm database khi chạy, và nhiều dịch vụ cloud serverless tính phí đáng kể cho mỗi lần full scan. Trong document database, tạo index thường giúp tăng tốc query (index và query pattern bàn ở Chương 8, [[queries]]).

### Wide-column
- *Wide-column database* được tối ưu để lưu lượng dữ liệu khổng lồ với transaction rate cao và latency cực thấp; có thể scale tới tốc độ ghi cực cao và lượng dữ liệu rất lớn. Cụ thể, wide-column database hỗ trợ **petabytes dữ liệu, hàng triệu request mỗi giây và latency dưới 10 ms**. Các đặc tính này khiến chúng phổ biến trong ecommerce, fintech, ad tech, IoT và ứng dụng cá nhân hoá real-time.
- Data engineer phải nắm đặc tính vận hành của wide-column database đang dùng để thiết lập cấu hình phù hợp, thiết kế schema và chọn **row key** thích hợp nhằm tối ưu hiệu năng và tránh các vấn đề vận hành thường gặp.
- Các database này hỗ trợ scan nhanh lượng dữ liệu khổng lồ nhưng **không hỗ trợ query phức tạp**: chỉ có một index duy nhất (row key) để lookup. Để vượt giới hạn này, data engineer thường phải extract dữ liệu và gửi sang một hệ analytics thứ cấp để chạy query phức tạp — bằng cách chạy scan lớn để extract hoặc dùng CDC để bắt một event stream.

### Graph databases
- *Graph database* lưu dữ liệu tường minh theo cấu trúc đồ thị toán học — một tập node và edge (sách dẫn Martin Kleppmann, *Designing Data-Intensive Applications*). Neo4j tỏ ra cực kỳ phổ biến, còn Amazon, Oracle và các vendor khác có sản phẩm graph database riêng. Nói đại khái, graph database hợp khi muốn phân tích **mức độ kết nối giữa các phần tử**.
- **Ví dụ vì sao cần graph.** Có thể dùng document database lưu mỗi user một document mô tả thuộc tính, thêm một phần tử mảng *connections* chứa ID các user kết nối trực tiếp trong bối cảnh mạng xã hội. Đếm số kết nối trực tiếp của một user khá dễ; nhưng nếu muốn biết có bao nhiêu user đến được bằng cách đi qua hai kết nối trực tiếp, ta có thể viết code phức tạp để trả lời, song mỗi query sẽ chạy chậm và tốn nhiều tài nguyên — document store đơn giản là không được tối ưu cho use case này. Graph database được thiết kế cho đúng loại query đó: cấu trúc dữ liệu cho phép query dựa trên kết nối giữa các phần tử, nên graph database được chỉ định khi cần hiểu các phép duyệt (traversal) phức tạp giữa các phần tử. Theo ngôn ngữ đồ thị, ta lưu *node* (user trong ví dụ) và *edge* (kết nối giữa user); graph database hỗ trợ data model phong phú cho cả node lẫn edge.
- Tuỳ engine bên dưới, graph database dùng ngôn ngữ query chuyên biệt như SPARQL, Resource Description Framework (RDF), Graph Query Language (GQL) và Cypher.
- Ví dụ một đồ thị gồm mạng bốn user (Figure 5-8: social network graph): User 1 follow User 2; User 2 follow User 3 và User 4; User 3 cũng follow User 4.
- **Triển vọng.** Tác giả dự đoán ứng dụng graph database sẽ tăng mạnh bên ngoài các công ty tech; các phân tích thị trường cũng dự báo tăng trưởng nhanh (sách dẫn báo cáo MarketsandMarkets: thị trường graph database đạt 5,1 tỷ USD vào 2026). Graph database có lợi từ góc độ vận hành, hỗ trợ các quan hệ xã hội phức tạp then chốt với ứng dụng hiện đại; cấu trúc đồ thị cũng hấp dẫn từ góc độ data science và ML, có thể hé lộ insight sâu về tương tác và hành vi con người.
- **Thách thức cho data engineer** vốn quen với relation có cấu trúc, document hay dữ liệu unstructured. Kỹ sư phải chọn: (1) map dữ liệu graph của source system sang một paradigm quen thuộc mình đang ưa dùng; (2) phân tích dữ liệu graph ngay trong source system; hoặc (3) áp dụng công cụ analytics chuyên cho graph. Dữ liệu graph có thể được reencode thành row trong relational database — có thể là giải pháp phù hợp tuỳ use case analytics. Graph database transactional cũng được thiết kế cho analytics, dù query lớn có thể làm quá tải hệ production. Các graph database hiện đại trên cloud hỗ trợ graph analytics đọc nặng trên lượng dữ liệu khổng lồ.

### Search
- *Search database* là database phi quan hệ dùng để tìm kiếm theo các đặc tính ngữ nghĩa và cấu trúc — từ phức tạp tới đơn giản — của dữ liệu. Có hai use case nổi bật: **text search** và **log analysis**.
- *Text search* là tìm trong một khối văn bản các từ khoá hoặc cụm từ, khớp exact, fuzzy hoặc gần nghĩa về ngữ nghĩa. *Log analysis* thường dùng cho anomaly detection, real-time monitoring, security analytics và operational analytics. Query có thể được tối ưu và tăng tốc bằng index.
- Tuỳ loại công ty, bạn có thể dùng search database thường xuyên hoặc hoàn toàn không; dù sao cũng nên biết chúng tồn tại để nhận ra khi gặp. Search database phổ biến cho tìm kiếm và truy xuất nhanh và có mặt trong nhiều ứng dụng — vd. một site ecommerce dùng search database cho tìm kiếm sản phẩm. Data engineer có thể được yêu cầu đưa dữ liệu từ một search database (như Elasticsearch, Apache Solr hay Lucene, Algolia) vào báo cáo KPI downstream hoặc tương tự.

### Time series
- *Time series* là chuỗi giá trị được tổ chức theo thời gian — vd. giá cổ phiếu biến động khi lệnh được khớp trong ngày, hay cảm biến thời tiết đo nhiệt độ khí quyển mỗi phút. Mọi event được ghi theo thời gian — đều đặn hay thất thường — đều là dữ liệu time series. *Time-series database* được tối ưu để truy xuất và xử lý thống kê loại dữ liệu này.
- Dữ liệu time series như đơn hàng, giao hàng, log… đã được lưu trong relational database từ lâu, nhưng kích thước và khối lượng khi đó thường rất nhỏ. Khi dữ liệu tăng nhanh và lớn hơn, cần database chuyên dụng mới. Time-series database đáp ứng khối lượng dữ liệu tốc độ cao, ngày càng lớn từ IoT, event và application log, ad tech, fintech và nhiều use case khác. Workload này thường **write-heavy**, nên time-series database hay dùng **memory buffering** để hỗ trợ ghi và đọc nhanh.
- Cần phân biệt hai loại dữ liệu thường gặp: **measurement data** được sinh đều đặn (vd. cảm biến nhiệt độ hay chất lượng không khí); **event-based data** không đều, được tạo mỗi khi có event (vd. cảm biến chuyển động phát hiện chuyển động).
- Schema của time series thường gồm một timestamp và một tập nhỏ field. Vì dữ liệu phụ thuộc thời gian, nó được sắp theo timestamp — khiến time-series database hợp với operational analytics nhưng không tốt cho BI. Join không phổ biến, dù một số database gần-time-series như Apache Druid hỗ trợ join. Có nhiều time-series database, cả open source lẫn trả phí.

## APIs và REST   ^[fundamentals-of-data-engineering#s308-s309]

**API.** API giờ là cách trao đổi dữ liệu chuẩn và phổ biến trên cloud, cho các nền tảng SaaS và giữa các hệ thống nội bộ công ty. Có nhiều loại giao diện API trên web, nhưng sách quan tâm chủ yếu tới API xây quanh **HTTP** — loại phổ biến nhất trên web và cloud.

**REST.** REST — *representational state transfer* (đã nhắc ở Chương 4) — hiện là paradigm API thống trị. Bộ thực hành và triết lý xây HTTP web API này được **Roy Fielding** đặt ra năm 2000 trong luận án tiến sĩ. REST xây quanh các HTTP verb như GET và PUT; thực tế REST hiện đại chỉ dùng vài mapping trong số các verb mà luận án gốc vạch ra.
- **Stateless.** Một ý chính của REST là tương tác stateless. Khác một phiên terminal Linux, không có khái niệm session với biến trạng thái đi kèm như working directory; mỗi REST call là độc lập. REST call có thể thay đổi state của hệ thống, nhưng thay đổi đó là toàn cục — áp cho cả hệ thống chứ không cho một session hiện tại.
- **Phê bình.** Giới phê bình chỉ ra REST hoàn toàn không phải một đặc tả đầy đủ (sách dẫn "RESTful APIs: The Big Lie" của Michael S. Mikowski). REST quy định các thuộc tính cơ bản của tương tác, nhưng developer dùng API phải có rất nhiều domain knowledge để xây ứng dụng hay kéo dữ liệu hiệu quả.
- **Mức abstraction khác nhau rất nhiều.** Có trường hợp API chỉ là lớp vỏ mỏng bọc phần bên trong, cung cấp chức năng tối thiểu để bảo vệ hệ thống khỏi request của user; có trường hợp REST data API là một kiệt tác kỹ thuật, chuẩn bị dữ liệu cho ứng dụng analytics và hỗ trợ báo cáo nâng cao.

**Hai phát triển giúp ingest từ REST API dễ hơn.** Thứ nhất, nhà cung cấp dữ liệu thường cung cấp **client library** ở nhiều ngôn ngữ, đặc biệt Python; client library bỏ được phần lớn việc boilerplate khi viết code tương tác API, xử lý các chi tiết then chốt như authentication và map các method cơ bản thành class dễ dùng. Thứ hai, nhiều dịch vụ và thư viện open source xuất hiện để tương tác với API và quản lý đồng bộ dữ liệu; nhiều vendor SaaS và open source cung cấp **connector có sẵn** cho các API phổ biến, và các nền tảng cũng đơn giản hoá việc build custom connector khi cần.

**Vẫn phải viết code.** Có rất nhiều data API không có client library hay connector dựng sẵn. Như sách nhấn mạnh xuyên suốt, kỹ sư nên giảm *undifferentiated heavy lifting* bằng công cụ off-the-shelf; tuy nhiên các việc *plumbing* cấp thấp vẫn tiêu tốn nhiều tài nguyên. Ở gần như mọi công ty lớn, data engineer sẽ phải viết và bảo trì code tuỳ biến để kéo dữ liệu từ API: hiểu cấu trúc dữ liệu được cung cấp, phát triển code extract phù hợp và xác định chiến lược đồng bộ dữ liệu thích hợp.

## GraphQL   ^[fundamentals-of-data-engineering#s310]

*GraphQL* được tạo ra tại Facebook như một ngôn ngữ query cho application data và là lựa chọn thay thế REST API chung chung. Trong khi REST API thường giới hạn query trong một data model cụ thể, GraphQL mở ra khả năng **lấy nhiều data model trong một request**, cho phép query linh hoạt và biểu đạt hơn REST. GraphQL xây quanh JSON và trả dữ liệu có hình dạng giống query JSON. Có một kiểu "thánh chiến" giữa REST và GraphQL: vài team kỹ thuật theo phe này hoặc phe kia, có team dùng cả hai. Thực tế, kỹ sư sẽ gặp cả hai khi tương tác với source system.

## Webhooks   ^[fundamentals-of-data-engineering#s311]

- *Webhooks* là một pattern truyền dữ liệu đơn giản dựa trên event. Nguồn dữ liệu có thể là backend ứng dụng, một trang web hay một mobile app. Khi các event xác định xảy ra ở source system, chúng kích hoạt một lời gọi tới HTTP endpoint do bên tiêu thụ dữ liệu host. Chiều kết nối đi từ source system tới data sink — ngược với API thông thường — nên webhook thường được gọi là **reverse API**.
- Endpoint có thể làm nhiều việc với dữ liệu event được POST tới: kích hoạt một tiến trình downstream hoặc lưu dữ liệu để dùng sau. Với mục đích analytics, ta quan tâm tới việc thu các event này. Kỹ sư thường dùng **message queue** để ingest dữ liệu với tốc độ và khối lượng cao (bàn ở phần message queue và event stream bên dưới).

## RPC và gRPC   ^[fundamentals-of-data-engineering#s312]

- **RPC** (*remote procedure call*) thường dùng trong distributed computing, cho phép chạy một procedure trên một hệ thống từ xa.
- **gRPC** là thư viện remote procedure call được Google phát triển nội bộ năm 2015 và sau đó phát hành thành chuẩn mở. Riêng việc Google dùng nó đã đủ để đưa vào thảo luận; nhiều dịch vụ Google như Google Ads và GCP cung cấp gRPC API. gRPC xây quanh chuẩn serialization dữ liệu mở **Protocol Buffers**, cũng do Google phát triển.
- gRPC nhấn mạnh trao đổi dữ liệu **hai chiều hiệu quả qua HTTP/2**; *hiệu quả* ở đây nói về các khía cạnh như mức dùng CPU, tiêu thụ điện, thời lượng pin và bandwidth. Giống GraphQL, gRPC áp đặt chuẩn kỹ thuật cụ thể hơn nhiều so với REST, nhờ vậy dùng được các client library chung và kỹ sư có thể phát triển một bộ kỹ năng áp dụng cho mọi code tương tác gRPC.

## Data sharing   ^[fundamentals-of-data-engineering#s313]

- **Ý cốt lõi**: một hệ thống multitenant hỗ trợ các chính sách bảo mật để chia sẻ dữ liệu giữa các tenant. Cụ thể, bất kỳ hệ object storage public cloud nào có hệ thống phân quyền chi tiết đều có thể làm nền tảng data sharing; các nền tảng cloud data warehouse phổ biến cũng hỗ trợ khả năng data sharing. Dĩ nhiên vẫn có thể chia sẻ dữ liệu bằng cách download hoặc trao đổi qua email, nhưng hệ multitenant làm quy trình dễ hơn nhiều.
- Nhiều nền tảng chia sẻ hiện đại (đặc biệt cloud data warehouse) hỗ trợ lọc theo row, column và dữ liệu nhạy cảm. Data sharing cũng giúp hiện thực khái niệm **data marketplace**, có trên nhiều cloud và nền tảng dữ liệu phổ biến: data marketplace là nơi tập trung cho thương mại dữ liệu, nơi nhà cung cấp quảng bá và bán dữ liệu mà không phải lo chi tiết quản lý quyền truy cập mạng vào hệ thống dữ liệu.
- Trong nội bộ tổ chức, data sharing cũng giúp đơn giản hoá data pipeline: cho phép các đơn vị tự quản dữ liệu của mình và chia sẻ có chọn lọc với đơn vị khác, trong khi mỗi đơn vị vẫn tự quản chi phí compute và query riêng — thúc đẩy phi tập trung hoá dữ liệu, hỗ trợ các pattern quản lý dữ liệu phi tập trung như **data mesh** (sách dẫn bài của Martin Fowler về chuyển từ data lake nguyên khối sang data mesh phân tán).
- Data sharing và data mesh khớp chặt với triết lý về common architecture components của sách: chọn các thành phần chung (Chương 3, [[data-architecture-principles]]) cho phép trao đổi dữ liệu và chuyên môn đơn giản, hiệu quả, thay vì chạy theo công nghệ hấp dẫn và tinh vi nhất.

## Third-party data sources   ^[fundamentals-of-data-engineering#s314]

- **Consumerization của công nghệ** khiến về cơ bản mọi công ty nay đều là công ty công nghệ. Hệ quả là các công ty này — và ngày càng nhiều cơ quan chính phủ — muốn cung cấp dữ liệu cho khách hàng và người dùng, hoặc như một phần dịch vụ, hoặc như gói subscription riêng. Ví dụ: US Bureau of Labor Statistics công bố nhiều thống kê về thị trường lao động Mỹ; NASA (National Aeronautics and Space Administration) công bố nhiều dữ liệu từ các chương trình nghiên cứu; Facebook chia sẻ dữ liệu với doanh nghiệp quảng cáo trên nền tảng của mình.
- **Vì sao công ty muốn mở dữ liệu?** Dữ liệu có tính "dính" (sticky), và một **flywheel** hình thành khi cho phép người dùng tích hợp và mở rộng ứng dụng của nhà cung cấp vào ứng dụng của họ. Người dùng áp dụng và sử dụng nhiều hơn nghĩa là nhiều dữ liệu hơn, nghĩa là người dùng tích hợp được nhiều dữ liệu hơn vào ứng dụng và hệ thống dữ liệu của mình. Hệ quả phụ: giờ có gần như vô hạn nguồn dữ liệu bên thứ ba.
- **Cách truy cập**: truy cập trực tiếp dữ liệu bên thứ ba thường qua API, qua data sharing trên nền tảng cloud, hoặc qua download dữ liệu. API thường cung cấp khả năng tích hợp sâu, cho phép khách hàng cả pull lẫn push dữ liệu. Ví dụ nhiều CRM có API để người dùng tích hợp vào hệ thống và ứng dụng của họ. Một workflow phổ biến: lấy dữ liệu từ CRM, trộn dữ liệu CRM qua customer scoring model, rồi dùng **reverse ETL** gửi dữ liệu đó trở lại CRM để nhân viên sales liên hệ các lead đủ điều kiện hơn.

## Message queues và event-streaming platforms: tổng quan   ^[fundamentals-of-data-engineering#s315]

- **Event-driven architecture** phổ biến trong ứng dụng phần mềm và sẵn sàng phổ biến hơn nữa, vì hai lý do. Thứ nhất, message queue và event-streaming platform — các tầng then chốt của event-driven architecture — dễ dựng và quản lý hơn trong môi trường cloud. Thứ hai, **data apps** — ứng dụng tích hợp trực tiếp real-time analytics — đang ngày càng lớn mạnh. Event-driven architecture lý tưởng trong bối cảnh này vì event vừa kích hoạt công việc trong ứng dụng vừa nuôi analytics gần real time.
- **Ranh giới mờ.** Dữ liệu streaming (ở đây là message và stream) cắt ngang nhiều stage của data engineering lifecycle. Khác RDBMS thường gắn trực tiếp với một ứng dụng, ranh giới của dữ liệu streaming đôi khi không rạch ròi. Các hệ này được dùng như source system, nhưng do bản chất tạm thời (transient) chúng thường cắt ngang cả lifecycle. Ví dụ có thể dùng một event-streaming platform để truyền message trong ứng dụng event-driven — tức một source system — và cũng chính platform đó được dùng ở stage ingestion và transformation để xử lý dữ liệu cho real-time analytics.
- Với vai trò source system, message queue và event-streaming platform được dùng theo nhiều cách: từ định tuyến message giữa các microservice tới ingest hàng triệu event mỗi giây từ ứng dụng web, mobile và IoT.

## Message queues   ^[fundamentals-of-data-engineering#s316]

- **Định nghĩa.** *Message queue* là cơ chế gửi dữ liệu bất đồng bộ (thường là các message nhỏ riêng lẻ, cỡ kilobyte) giữa các hệ thống rời rạc theo mô hình publish và subscribe. Dữ liệu được publish vào message queue và giao tới một hoặc nhiều subscriber (Figure 5-9: một message queue đơn giản). Subscriber xác nhận (acknowledge) đã nhận message, và message bị xoá khỏi queue.
- **Vai trò.** Message queue cho phép ứng dụng và hệ thống **decouple** khỏi nhau và được dùng rộng rãi trong kiến trúc microservices. Queue buffer message để xử lý các đợt tải tăng đột biến tạm thời và làm message bền vững nhờ kiến trúc phân tán có replication. Message queue là thành phần then chốt cho microservices decoupled và event-driven architecture. Ba điều cần lưu ý: tần suất giao, thứ tự message và scalability.
- **Thứ tự và giao nhận.** Thứ tự message được tạo, gửi và nhận có thể ảnh hưởng lớn tới subscriber downstream. Nói chung thứ tự trong message queue phân tán là bài toán khó; message queue thường áp dụng khái niệm thứ tự và FIFO (first in, first out) "mờ". Strict FIFO nghĩa là nếu message A được ingest trước message B thì A luôn được giao trước B. Thực tế message có thể được publish và nhận sai thứ tự, nhất là trong hệ message phân tán cao. Ví dụ Amazon SQS standard queue chỉ cố gắng hết sức (best effort) giữ thứ tự; SQS cũng có FIFO queue với đảm bảo mạnh hơn nhiều, đổi lại thêm overhead. Quy tắc chung: đừng giả định message được giao đúng thứ tự trừ khi công nghệ queue đảm bảo điều đó — thường phải **thiết kế cho việc giao sai thứ tự**.
- **Tần suất giao.** Message có thể được gửi *exactly once* hoặc *at least once*. Với exactly once, sau khi subscriber acknowledge thì message biến mất và không được giao lại. Message gửi at least once có thể bị nhiều subscriber, hoặc cùng một subscriber, tiêu thụ nhiều lần — tốt khi trùng lặp hay dư thừa không quan trọng. Chú thích của sách: exactly once có khả thi hay không là tranh luận ngữ nghĩa; về kỹ thuật, không thể đảm bảo giao exactly once, như Two Generals Problem minh hoạ.
- **Idempotent.** Lý tưởng là hệ thống *idempotent*: kết quả xử lý một message một lần giống hệt kết quả xử lý nhiều lần. Điều này giúp xử lý nhiều kịch bản tinh vi — ví dụ ngay cả khi hệ thống đảm bảo exactly-once delivery, một consumer có thể xử lý xong message nhưng hỏng ngay trước khi acknowledge; message thực tế bị xử lý hai lần, nhưng hệ idempotent xử lý tình huống này êm thấm.
- **Scalability.** Các message queue phổ biến nhất trong ứng dụng event-driven scale ngang, chạy trên nhiều server. Nhờ đó queue có thể co giãn động, buffer message khi hệ thống bị tụt lại, và lưu message bền vững để chống lỗi. Tuy nhiên điều này gây ra các phức tạp đã nêu (giao nhiều lần và thứ tự mờ).

## Event-streaming platforms   ^[fundamentals-of-data-engineering#s317]

- **Khác message queue thế nào.** Theo cách nào đó, *event-streaming platform* là phần nối dài của message queue, vì message được chuyển từ producer tới consumer. Như đã bàn trong chương, khác biệt lớn giữa message và stream: message queue chủ yếu dùng để định tuyến message với một số đảm bảo giao nhận; còn event-streaming platform dùng để ingest và xử lý dữ liệu trong một **ordered log** các record. Trong event-streaming platform, dữ liệu được giữ lại một thời gian, và có thể **replay** message từ một thời điểm trong quá khứ.
- **Event.** Như Chương 3 nêu, event là "điều đã xảy ra, thường là thay đổi *state* của một thứ gì đó". Event có key, value và timestamp; một event có thể chứa nhiều bộ key-value-timestamp. Ví dụ event cho một đơn hàng ecommerce: Key "Order # 12345", Value "SKU 123, purchase price of $100", Timestamp "2023-01-02 06:01:00".

Event ví dụ trong sách:

```
{
"Key":"Order # 12345",
"Value":"SKU 123, purchase price of $100",
"Timestamp":"2023-01-02 06:01:00"
}
```

Các đặc tính then chốt của event-streaming platform mà data engineer cần biết:
- **Topics**: producer stream event vào một topic — tập các event liên quan. Topic có thể chứa cảnh báo gian lận (fraud alert), đơn hàng của khách, hay số đo nhiệt độ từ thiết bị IoT. Trên hầu hết event-streaming platform, một topic có thể có 0, 1 hoặc nhiều producer và consumer. Với ví dụ event ở trên, topic có thể là `web orders`, gửi tới hai consumer `fulfillment` và `marketing` — một ví dụ tuyệt vời về ranh giới mờ giữa analytics và hệ event-driven: subscriber `fulfillment` dùng event để kích hoạt quy trình giao hàng, còn `marketing` chạy real-time analytics hoặc train và chạy ML model để tinh chỉnh chiến dịch marketing (Figure 5-10: hệ xử lý đơn hàng sinh event và publish vào topic `web orders`; hai subscriber kéo event từ topic).
- **Stream partitions**: *stream partition* là việc chia một stream thành nhiều stream con. Một phép so sánh tốt là xa lộ nhiều làn: nhiều làn cho phép song song và throughput cao hơn. Message được phân bổ qua các partition theo **partition key**; message cùng partition key luôn vào cùng một partition. Ví dụ Figure 5-11: mỗi message có một ID số (hiển thị trong vòng tròn biểu diễn message) dùng làm partition key; để xác định partition, chia cho 3 lấy số dư — từ dưới lên, các partition có số dư 0, 1 và 2. Đặt partition key sao cho các message cần xử lý cùng nhau có cùng key; ví dụ trong IoT thường muốn mọi message từ một thiết bị tới cùng một server xử lý — làm được bằng cách dùng device ID làm partition key và cho mỗi server tiêu thụ một partition.
- **Hotspotting**: mối lo then chốt khi partition stream là đảm bảo partition key không gây *hotspotting* — một lượng message không cân xứng dồn vào một partition. Ví dụ nếu mỗi thiết bị IoT được biết là nằm ở một bang của Mỹ, ta có thể dùng bang làm partition key; với phân bố thiết bị tỷ lệ theo dân số bang, các partition chứa California, Texas, Florida và New York có thể bị quá tải, trong khi các partition khác tương đối ít dùng. Hãy đảm bảo partition key phân bố message đều qua các partition.
- **Fault tolerance và resilience**: event-streaming platform thường là hệ phân tán, với stream được lưu trên nhiều node. Nếu một node hỏng, node khác thay thế và stream vẫn truy cập được — nghĩa là record không bị mất (bạn có thể chọn xoá record, nhưng đó là chuyện khác). Khả năng chịu lỗi và phục hồi này khiến streaming platform là lựa chọn tốt khi cần một hệ thống sinh, lưu và ingest event data một cách tin cậy.

## Làm việc với ai: stakeholders, data contract, SLA/SLO   ^[fundamentals-of-data-engineering#s318]

- Khi truy cập source system, cần hiểu những người mình sẽ làm việc cùng. Theo kinh nghiệm của tác giả, **ngoại giao và quan hệ tốt với stakeholders của source system** là phần bị đánh giá thấp nhưng then chốt của data engineering thành công.
- **Hai nhóm stakeholder** (Figure 5-12: stakeholders thượng nguồn của data engineer): *systems stakeholder* xây và bảo trì source system — có thể là software engineer, application developer và bên thứ ba; *data stakeholder* sở hữu và kiểm soát quyền truy cập dữ liệu bạn cần — thường do IT, một nhóm data governance hoặc bên thứ ba đảm nhận. Systems và data stakeholder thường là người hoặc team khác nhau; đôi khi là cùng một bên.
- **Phụ thuộc vào kỷ luật của họ.** Data engineer thường phụ thuộc vào khả năng stakeholder tuân thủ đúng thực hành software engineering, quản lý database và phát triển. Lý tưởng là stakeholder làm DevOps và làm việc theo kiểu agile. Sách đề nghị tạo một **feedback loop** giữa data engineer và stakeholders của source system để họ biết dữ liệu được tiêu thụ và sử dụng thế nào — đây là một trong những vùng bị bỏ qua nhiều nhất mà data engineer có thể thu được nhiều giá trị. Khi có chuyện với dữ liệu nguồn thượng nguồn — và chắc chắn sẽ có, dù là thay đổi schema hay dữ liệu, server hay database hỏng, hay event quan trọng khác — bạn muốn đảm bảo mình được báo về tác động của các vấn đề này lên hệ data engineering của mình.
- **Data contract.** Có thể hữu ích nếu có data contract với chủ source system thượng nguồn. Theo định nghĩa của James Denmore (*Data Pipelines Pocket Reference*, O'Reilly), data contract là một thoả thuận bằng văn bản giữa chủ một source system và team ingest dữ liệu từ hệ đó cho một data pipeline. Contract nên nêu dữ liệu nào được extract, bằng phương thức nào (full, incremental), bao lâu một lần, và ai (người, team) là đầu mối liên hệ cho cả source system lẫn phía ingestion. Data contract nên được lưu ở nơi ai cũng biết và dễ tìm như một GitHub repo hay trang tài liệu nội bộ. Nếu được, định dạng data contract theo một dạng chuẩn hoá để tích hợp được vào quy trình phát triển hoặc query bằng chương trình. Sách khuyên đọc cuốn của Denmore để biết thêm cách viết data contract.
- **SLA và SLO.** Ngoài ra nên cân nhắc thiết lập SLA với nhà cung cấp thượng nguồn. SLA đặt kỳ vọng về những gì bạn có thể trông đợi từ source system mình phụ thuộc — ví dụ "dữ liệu từ source system sẽ luôn sẵn sàng tin cậy và có chất lượng cao". Service-level objective (SLO) đo hiệu năng so với những gì đã thoả thuận trong SLA — với SLA ví dụ trên, một SLO có thể là "source system có uptime 99%". Nếu data contract hay SLA/SLO có vẻ quá hình thức, ít nhất hãy thống nhất miệng các kỳ vọng về đảm bảo của source system cho uptime, chất lượng dữ liệu và bất cứ điều gì quan trọng với bạn. Chủ source system thượng nguồn cần hiểu yêu cầu của bạn để cung cấp dữ liệu bạn cần.

## Undercurrents và tác động lên source systems   ^[fundamentals-of-data-engineering#s319]

Khác các phần khác của data engineering lifecycle, source system nói chung nằm ngoài quyền kiểm soát của data engineer. Có một giả định ngầm (có người gọi là *hy vọng*) rằng stakeholders và chủ sở hữu của source system — cùng dữ liệu họ sinh ra — đang tuân thủ best practice về data management, DataOps (và DevOps), DODD (đã nhắc ở Chương 2, [[de-lifecycle-undercurrents]]), data architecture, orchestration và software engineering. Data engineer nên tranh thủ càng nhiều hỗ trợ thượng nguồn càng tốt để đảm bảo các undercurrents được áp dụng ngay khi dữ liệu được sinh ra trong source system; làm vậy giúp các bước còn lại của data engineering lifecycle diễn ra suôn sẻ hơn nhiều. Các mục dưới xem undercurrents tác động lên source system thế nào.

### Security   ^[fundamentals-of-data-engineering#s320]
Security là then chốt; điều cuối cùng bạn muốn là vô tình tạo ra một điểm yếu bảo mật trong source system. Các điểm cần cân nhắc:
- Source system có được thiết kế để dữ liệu an toàn và được mã hoá, cả khi dữ liệu at rest lẫn khi đang truyền (in transit)?
- Bạn phải truy cập source system qua internet công cộng, hay dùng virtual private network (VPN)?
- Giữ password, token và credential của source system được khoá an toàn. Ví dụ nếu dùng Secure Shell (SSH) key, dùng key manager để bảo vệ key; quy tắc tương tự cho password — dùng password manager hoặc một single sign-on (SSO) provider.
- Bạn có tin source system không? Luôn "trust but verify" rằng source system là hợp lệ — bạn không muốn ở đầu nhận dữ liệu từ một kẻ xấu.

### Data management   ^[fundamentals-of-data-engineering#s321-s327]
Quản lý dữ liệu của source system là thách thức với data engineer: trong đa số trường hợp, bạn chỉ có quyền kiểm soát ngoại vi — nếu có — với source system và dữ liệu nó sinh ra. Trong khả năng có thể, nên hiểu cách dữ liệu được quản lý ở source system, vì điều đó ảnh hưởng trực tiếp tới cách bạn ingest, store và transform dữ liệu. Các vùng cần cân nhắc:

| Khía cạnh | Câu hỏi |
| --- | --- |
| Data governance | Dữ liệu/hệ thống upstream có được quản trị tin cậy, dễ hiểu? Ai quản lý? |
| Data quality | Đảm bảo chất lượng/toàn vẹn upstream thế nào? Thống nhất kỳ vọng với team nguồn |
| Schema | Hãy kỳ vọng schema sẽ đổi; cộng tác để được báo trước |
| Master data management | Việc tạo record upstream có được MDM kiểm soát? |
| Privacy và ethics | Có raw data hay dữ liệu bị obfuscate? Hệ quả? Giữ bao lâu? Có đổi vị trí theo retention policy? |
| Regulatory | Theo quy định, có được phép truy cập không? |

Diễn giải: với **data quality**, hãy làm việc với team source system để đặt kỳ vọng về dữ liệu và về giao tiếp. Với **schema**, hãy kỳ vọng schema thượng nguồn sẽ thay đổi; khi có thể, cộng tác với team source system để được báo trước các thay đổi schema sắp tới. Với **privacy và ethics**, cần hỏi cả hệ quả (implications) của dữ liệu nguồn là gì.

### DataOps   ^[fundamentals-of-data-engineering#s328-s331]
- **Operational excellence** — DevOps, DataOps, MLOps, *X*Ops — nên trải từ trên xuống dưới toàn bộ stack và hỗ trợ data engineering và lifecycle; đó là lý tưởng nhưng thường không được hiện thực đầy đủ.
- Vì bạn làm việc với stakeholders kiểm soát cả source system lẫn dữ liệu nó sinh ra, cần đảm bảo có thể quan sát và monitor uptime và mức sử dụng của source system, và phản ứng khi có sự cố. Ví dụ: khi database ứng dụng bạn dựa vào cho CDC vượt quá I/O capacity và phải rescale, điều đó ảnh hưởng thế nào tới khả năng nhận dữ liệu từ hệ này? Bạn vẫn truy cập được dữ liệu, hay dữ liệu không sẵn sàng cho tới khi database được rescale? Báo cáo bị ảnh hưởng ra sao? Ví dụ khác: nếu team software engineering deploy liên tục, một thay đổi code có thể gây lỗi không lường trước trong chính ứng dụng — lỗi đó ảnh hưởng thế nào tới khả năng truy cập các database chạy ứng dụng? Dữ liệu có còn cập nhật?
- Thiết lập một **chuỗi liên lạc rõ ràng** giữa data engineering và các team hỗ trợ source system. Lý tưởng là các team stakeholder đã đưa DevOps vào workflow và văn hoá — điều này giúp rất nhiều để đạt mục tiêu của DataOps (anh em của DevOps): xử lý và giảm lỗi nhanh. Như đã nói, data engineer cần hoà mình vào thực hành DevOps của stakeholders, và ngược lại. DataOps thành công khi mọi người cùng tham gia và tập trung làm cho hệ thống vận hành tổng thể.
- **Automation**: có automation tác động lên source system, như cập nhật code và feature mới; và có automation DataOps bạn đã dựng cho workflow dữ liệu. Sự cố trong automation của source system có ảnh hưởng automation workflow dữ liệu của bạn không? Nếu có, cân nhắc **decouple** các hệ thống này để chúng tự động hoá độc lập.
- **Observability**: làm sao biết khi source system có vấn đề, như outage hay vấn đề chất lượng dữ liệu? Thiết lập monitoring uptime của source system (hoặc dùng monitoring do team sở hữu source system tạo). Thiết lập kiểm tra để đảm bảo dữ liệu từ source system phù hợp kỳ vọng cho việc dùng downstream — ví dụ dữ liệu có chất lượng tốt không? Schema có conformant không? Customer record có nhất quán không? Dữ liệu có được hash theo chính sách nội bộ không?
- **Incident response**: kế hoạch của bạn là gì nếu có chuyện xấu? Ví dụ data pipeline sẽ hành xử thế nào nếu source system offline? Kế hoạch backfill dữ liệu "mất" khi source system online trở lại là gì?

### Data architecture   ^[fundamentals-of-data-engineering#s332-s336]
Tương tự data management, trừ khi tham gia thiết kế và bảo trì kiến trúc source system, bạn sẽ có ít tác động lên kiến trúc thượng nguồn. Dù vậy, cần hiểu kiến trúc upstream được thiết kế thế nào, điểm mạnh và điểm yếu của nó. Hãy trao đổi thường xuyên với các team phụ trách source system để hiểu các yếu tố dưới đây và đảm bảo hệ thống của họ đáp ứng được kỳ vọng của bạn. Biết kiến trúc chạy tốt ở đâu và không tốt ở đâu sẽ ảnh hưởng tới cách bạn thiết kế data pipeline.
- **Reliability**: mọi hệ thống tới lúc nào đó đều chịu entropy, và output sẽ lệch khỏi kỳ vọng; bug được đưa vào, trục trặc ngẫu nhiên xảy ra. Hệ thống có sinh output dự đoán được không? Có thể kỳ vọng hệ thống hỏng bao lâu một lần? Mean time to repair để đưa hệ thống về mức tin cậy đủ là bao lâu?
- **Durability**: mọi thứ đều hỏng — một server có thể chết, một zone hay region của cloud có thể offline, hoặc vấn đề khác xuất hiện. Cần tính tới việc một sự cố hay outage tất yếu sẽ ảnh hưởng hệ thống dữ liệu được quản lý của bạn thế nào. Source system xử lý mất dữ liệu do lỗi phần cứng hay mất mạng ra sao? Kế hoạch xử lý outage kéo dài và hạn chế **blast radius** của outage là gì?
- **Availability**: điều gì đảm bảo source system đang chạy và sẵn sàng vào lúc nó phải sẵn sàng?
- **People**: ai phụ trách thiết kế source system, và làm sao bạn biết khi có breaking change trong kiến trúc? Data engineer cần làm việc với các team bảo trì source system và đảm bảo hệ thống được thiết kế tin cậy. Hãy lập một SLA với team source system để đặt kỳ vọng về khả năng hệ thống bị lỗi.

### Orchestration   ^[fundamentals-of-data-engineering#s337-s339]
Khi orchestrate trong workflow data engineering, mối quan tâm chính là đảm bảo orchestration truy cập được source system, điều đòi hỏi network access, authentication và authorization đúng. Các điểm cần nghĩ tới:
- **Cadence và frequency**: dữ liệu có sẵn theo lịch cố định, hay bạn có thể truy cập dữ liệu mới bất cứ lúc nào?
- **Common frameworks**: software engineer và data engineer có dùng chung container manager, như Kubernetes? Có hợp lý không khi tích hợp workload ứng dụng và workload dữ liệu vào cùng một Kubernetes cluster? Nếu dùng orchestration framework như Airflow, có nên tích hợp nó với team ứng dụng thượng nguồn? Không có đáp án đúng ở đây — cần cân bằng lợi ích của tích hợp với rủi ro của **tight coupling**.

### Software engineering   ^[fundamentals-of-data-engineering#s340-s346]
Dù bức tranh dữ liệu đang chuyển sang các công cụ đơn giản hoá và tự động hoá việc truy cập source system, nhiều khả năng bạn vẫn sẽ phải viết code. Vài cân nhắc khi viết code truy cập source system:
- **Networking**: đảm bảo code truy cập được network nơi source system nằm; luôn nghĩ tới networking an toàn — bạn đang truy cập một URL HTTPS qua internet công cộng, SSH hay VPN?
- **Authentication và authorization**: bạn có đúng credential (token, username/password) để truy cập source system? Sẽ lưu credential ở đâu để chúng không xuất hiện trong code hay version control? Bạn có đúng IAM role để thực hiện các tác vụ đã code?
- **Access patterns**: bạn truy cập dữ liệu thế nào? Nếu dùng API, xử lý REST/GraphQL request, khối lượng dữ liệu response và pagination ra sao? Nếu truy cập qua database driver, driver có tương thích với database đang truy cập? Với cả hai pattern, retry và timeout được xử lý thế nào?
- **Orchestration**: code có tích hợp với orchestration framework, và có chạy được như một workflow được orchestrate không?
- **Parallelization**: bạn quản lý và scale truy cập song song vào source system thế nào?
- **Deployment**: bạn xử lý việc deploy thay đổi source code thế nào?

## Kết luận chương 5   ^[fundamentals-of-data-engineering#s347]

- Source system và dữ liệu của chúng là sống còn trong data engineering lifecycle. Data engineer hay coi source system là "việc của người khác" — làm vậy là tự chuốc rủi ro! Data engineer lạm dụng source system có thể phải đi tìm việc khác khi production sập.
- Có cây gậy thì cũng có củ cà rốt: hợp tác tốt hơn với team source system có thể dẫn tới dữ liệu chất lượng cao hơn, kết quả thành công hơn và data product tốt hơn. Tạo luồng giao tiếp hai chiều với các đồng nghiệp ở các team này; thiết lập quy trình thông báo thay đổi schema và ứng dụng ảnh hưởng tới analytics và ML. Chủ động truyền đạt nhu cầu dữ liệu của mình để giúp team ứng dụng trong quá trình data engineering.
- Cần biết rằng tích hợp giữa data engineer và team source system đang tăng lên. Một ví dụ là **reverse ETL**, vốn sống lâu trong bóng tối nhưng gần đây nổi bật hẳn lên. Chương cũng đã bàn event-streaming platform có thể đóng vai trò trong cả event-driven architecture lẫn analytics; một source system cũng có thể là một hệ data engineering. Hãy xây các hệ thống dùng chung ở những chỗ hợp lý.
- Tìm cơ hội xây **data product hướng tới người dùng**: trao đổi với team ứng dụng về analytics họ muốn trình bày cho người dùng, hoặc những chỗ ML có thể cải thiện trải nghiệm người dùng. Biến team ứng dụng thành stakeholder của data engineering, và tìm cách chia sẻ thành công của bạn.
- Khi đã hiểu các loại source system và dữ liệu chúng sinh ra, chương tiếp theo xem xét các cách lưu trữ dữ liệu này.

## Liên kết
- [[#Database: các cân nhắc chính]] **PREREQUISITE_OF** → [[#Relational databases (RDBMS)]] — các tiêu chí dùng để hiểu mọi loại DB
- [[#Nonrelational databases (NoSQL)]] **CONTRASTS_WITH** → [[#Relational databases (RDBMS)]] — bỏ join/strong consistency/fixed schema để đổi lấy scale và linh hoạt
- [[#GraphQL]] **CONTRASTS_WITH** → [[#APIs và REST]] — nhiều data model trong một request so với REST
- [[#Webhooks]] **USES** → [[#Message queues]] — event webhook thường được ingest qua message queue
- [[#RPC và gRPC]] **CONTRASTS_WITH** → [[#APIs và REST]] — chuẩn kỹ thuật chặt hơn REST
- [[#Message queues]] **DETAILS** → [[#Message queues và event-streaming platforms: tổng quan]] — thứ tự, tần suất giao, scalability
- [[#Event-streaming platforms]] **CONTRASTS_WITH** → [[#Message queues]] — ordered log, giữ dữ liệu và replay được
- [[#Third-party data sources]] **USES** → [[#Data sharing]] — truy cập dữ liệu bên thứ ba qua data sharing trên cloud
- [[#Undercurrents và tác động lên source systems]] **APPLIES_RULE** → [[#Làm việc với ai: stakeholders, data contract, SLA/SLO]] — SLA với team nguồn được khuyến nghị lại ở phần People
- [[#Kết luận chương 5]] **EXPLAINS** → [[#Làm việc với ai: stakeholders, data contract, SLA/SLO]] — nhấn mạnh hợp tác hai chiều với team nguồn

## Key Takeaways
- Hiểu DB qua 7 tiêu chí: DBMS, lookups/index, optimizer, scaling, modeling, CRUD, consistency.
- RDBMS: normalized + ACID, lý tưởng cho state thay đổi nhanh; NoSQL gồm key-value, document, wide-column, graph, search, time series — mỗi loại có cách extract riêng (full scan, CDC, reencode).
- REST thống trị nhưng nhiều API vẫn cần code tự viết; GraphQL, webhooks (reverse API), gRPC là các lựa chọn khác.
- Message queue: thiết kế cho giao sai thứ tự và giao trùng, hệ thống nên idempotent; event-streaming: topic, partition key, tránh hotspotting.
- Có data contract và SLA/SLO với team nguồn; áp dụng undercurrents (security, data management, DataOps, architecture, orchestration, software engineering) ngay từ source.

## Liên quan
- [[source-systems-main-ideas]] — cùng Chương 5: các ý tưởng nền (OLTP/OLAP, CDC, log, CRUD, message vs stream)
- [[data-modeling]] — sách chuyển normalization và modeling patterns sang Chương 8
- [[queries]] — sách chuyển index và query patterns sang Chương 8
- [[data-architecture-principles]] — data sharing gắn với nguyên tắc chọn common components (Chương 3)
- [[de-lifecycle-undercurrents]] — DODD và các undercurrents được giới thiệu ở Chương 2

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 5
