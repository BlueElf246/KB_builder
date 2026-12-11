---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s666-s689]
updated: 2026-12-10
---

# Serialization, compression và cloud networking

Hai phụ lục của sách: Appendix A đi vào chi tiết serialization format (row-based, columnar, in-memory, hybrid), database storage engine và compression; Appendix B bàn cloud network topology (zone, region, multiregion), direct connect, CDN và data egress fee. Đây là những kiến thức nền mà data engineer làm trên cloud vẫn phải nắm dù đã được miễn việc quản lý object storage.

## Serialization formats tổng quan   ^[fundamentals-of-data-engineering#s666-s667]

Data engineer làm việc trên cloud nói chung được giải phóng khỏi độ phức tạp của việc quản lý object storage system. Nhưng họ vẫn cần hiểu chi tiết của các format serialization và deserialization. Như đã nói ở Chương 6 về storage raw ingredients, thuật toán serialization và compression luôn đi đôi với nhau.

Có rất nhiều thuật toán và format serialization cho data engineer. Sự phong phú lựa chọn vừa là nguồn đau đầu, vừa là cơ hội lớn để cải thiện hiệu năng: tác giả đã có lần thấy hiệu năng job tăng **gấp 100 lần** chỉ nhờ chuyển từ serialization CSV sang Parquet. Khi dữ liệu đi qua pipeline, engineer còn phải quản lý **reserialization** — chuyển format này sang format khác. Đôi khi data engineer buộc phải nhận dữ liệu ở dạng cũ kỹ, khó chịu; khi đó họ phải thiết kế quy trình deserialize format đó, xử lý ngoại lệ, rồi làm sạch và chuyển đổi dữ liệu để downstream xử lý và tiêu thụ nhất quán, nhanh chóng.

## Row-based serialization: CSV, XML, JSON/JSONL, Avro   ^[fundamentals-of-data-engineering#s668-s672]

*Row-based serialization*, đúng như tên gọi, tổ chức dữ liệu theo dòng. CSV là format row-based điển hình. Với dữ liệu semistructured (các object dữ liệu hỗ trợ lồng nhau và schema thay đổi), serialization hướng dòng nghĩa là lưu mỗi object như một đơn vị trọn vẹn.

| Format | Đặc điểm | Khuyến nghị |
| --- | --- | --- |
| **CSV** — "nonstandard standard" | Thực chất là tên gọi chung cho text phân tách; quy ước escape, quote, delimiter rất linh hoạt | Tránh trong pipeline (dễ lỗi, chậm). Thường bắt buộc khi trao đổi với hệ thống/quy trình bên ngoài và phổ biến để archival — khi đó kèm mô tả kỹ thuật đầy đủ cấu hình serialization để người sau ingest được |
| **XML** | Phổ biến thời HTML/internet mới ra; nay là legacy, serialize/deserialize chậm | Gặp khi trao đổi với hệ thống cũ; JSON đã thay phần lớn cho plain-text object serialization |
| **JSON** | Chuẩn trao đổi qua API, cũng phổ biến để lưu trữ; phát triển cùng MongoDB và document store; Snowflake, BigQuery, SQL Server hỗ trợ native | — |
| **JSONL** (JSON Lines) | Chuỗi JSON object, mỗi object một dòng; dùng cho dữ liệu semistructured khối lớn trong file | Rất hữu ích ngay sau khi ingest từ API/ứng dụng; chuyển sang format khác (columnar nhanh hơn nhiều) cho stage trung gian và serving |
| **Avro** | Row-oriented, thiết kế cho RPC và serialization; dữ liệu nhị phân, schema metadata bằng JSON | Phổ biến trong hệ Hadoop, được nhiều tool cloud hỗ trợ |

**CSV — "standard không chuẩn".** Sách đã bàn CSV ở Chương 7. CSV là format serialization mà data engineer "yêu thì ít, ghét thì nhiều". Thuật ngữ *CSV* thực chất là một cái tên gom chung cho text phân tách (delimited text), nhưng lại rất linh hoạt về quy ước escaping, ký tự quote, delimiter và nhiều thứ khác. Data engineer nên tránh dùng file CSV trong pipeline vì chúng rất dễ lỗi và hiệu năng kém. Tuy vậy, engineer thường vẫn buộc phải dùng CSV để trao đổi dữ liệu với những hệ thống và quy trình nghiệp vụ nằm ngoài tầm kiểm soát của mình. CSV cũng là format phổ biến để archive dữ liệu; nếu dùng CSV để archive, hãy kèm theo một mô tả kỹ thuật đầy đủ về cấu hình serialization của file để người tiêu thụ về sau có thể ingest được dữ liệu.

**XML.** Extensible Markup Language (XML) phổ biến vào thời HTML và internet còn mới, nhưng nay bị xem là legacy; với data engineering, nó thường chậm cả khi serialize lẫn deserialize. XML là một chuẩn khác mà data engineer thường buộc phải tương tác khi trao đổi dữ liệu với hệ thống và phần mềm cũ; JSON đã thay thế phần lớn XML cho serialization object dạng plain text.

**JSON và JSONL.** JavaScript Object Notation (JSON) đã trở thành chuẩn mới cho trao đổi dữ liệu qua API và là format cực kỳ phổ biến để lưu trữ dữ liệu. Trong bối cảnh database, mức độ phổ biến của JSON tăng song song với sự lên ngôi của MongoDB và các document store khác; Snowflake, BigQuery và SQL Server cũng hỗ trợ native rộng rãi, giúp trao đổi dữ liệu dễ dàng giữa ứng dụng, API và hệ database.

JSON Lines (JSONL) là phiên bản chuyên dụng của JSON để lưu dữ liệu semistructured khối lớn trong file: một chuỗi JSON object phân tách bằng dấu xuống dòng. Theo tác giả, JSONL cực kỳ hữu ích để lưu dữ liệu ngay sau khi ingest từ API hoặc ứng dụng, nhưng nhiều format columnar cho hiệu năng tốt hơn đáng kể, nên hãy cân nhắc chuyển format cho các stage trung gian của pipeline và cho serving.

**Avro.** Avro là một format dữ liệu hướng dòng, được thiết kế cho RPC và serialization dữ liệu. Avro mã hóa dữ liệu thành format nhị phân, với schema metadata được mô tả bằng JSON. Avro phổ biến trong hệ sinh thái Hadoop và cũng được nhiều công cụ dữ liệu trên cloud hỗ trợ.

## Columnar serialization: Parquet, ORC   ^[fundamentals-of-data-engineering#s673-s675]

Các format đã bàn tới đây đều hướng dòng. Dữ liệu được mã hóa thành những relation trọn vẹn (CSV) hoặc document (XML và JSON), và được ghi vào file một cách tuần tự.

Với *columnar serialization*, việc tổ chức dữ liệu về cơ bản bị "xoay" (pivot) lại bằng cách lưu mỗi cột vào một tập file riêng.

**Ưu điểm**

- Chỉ đọc dữ liệu từ một tập con các field thay vì đọc nguyên cả dòng một lúc — kịch bản phổ biến trong ứng dụng analytics, giúp giảm mạnh lượng dữ liệu phải scan để thực thi query.
- Lưu theo cột đặt những giá trị tương tự cạnh nhau, cho phép encode hiệu quả; một kỹ thuật phổ biến là tokenize các giá trị lặp lại — nén đơn giản nhưng rất hiệu quả với cột có nhiều giá trị lặp.
- Cột cũng có thể có độ dư thừa cao kể cả khi không lặp nhiều: giả sử gom các tin nhắn hỗ trợ khách hàng vào một cột, nhiều khả năng thấy cùng chủ đề và cách diễn đạt lặp lại, cho phép nén đạt tỷ lệ cao. Vì vậy columnar storage thường đi kèm compression để tận dụng tối đa disk và network bandwidth.

**Nhược điểm**

- Không thể truy cập từng record dễ dàng; phải tái dựng record bằng cách đọc từ nhiều file cột.
- Update khó: muốn sửa một field phải giải nén file cột, sửa, nén lại rồi ghi trở lại storage. Để tránh viết lại toàn bộ cột, người ta chia cột thành nhiều file bằng partitioning và clustering theo pattern query/update của bảng; dù vậy chi phí update một dòng vẫn rất khủng khiếp. Columnar database rất tệ với workload giao dịch, nên database giao dịch thường dùng lưu trữ hướng dòng hoặc hướng record.

**Parquet.** Parquet lưu dữ liệu ở format columnar và được thiết kế để đạt hiệu năng đọc/ghi tuyệt vời trong môi trường data lake. Parquet giải quyết vài vấn đề thường xuyên làm khổ data engineer. Dữ liệu được encode bằng Parquet có sẵn thông tin schema và hỗ trợ native dữ liệu lồng nhau, khác với CSV. Hơn nữa, Parquet **portable**: trong khi những database như BigQuery và Snowflake serialize dữ liệu bằng format columnar độc quyền và cho hiệu năng query tuyệt vời với dữ liệu lưu nội bộ, thì khi tương tác với công cụ bên ngoài lại bị giảm hiệu năng rất lớn. Dữ liệu phải được deserialize, reserialize sang một format trao đổi được rồi export ra để dùng các công cụ data lake như Spark và Presto. Với môi trường nhiều công cụ (polyglot), file Parquet trong data lake có thể là lựa chọn tốt hơn cloud data warehouse độc quyền.

Format Parquet được dùng cùng nhiều thuật toán nén; các thuật toán tối ưu tốc độ như Snappy (bàn ở phần sau của phụ lục này) đặc biệt phổ biến.

**ORC (Optimized Row Columnar)** là một format columnar tương tự Parquet. ORC rất phổ biến khi dùng với Apache Hive; dù vẫn được dùng rộng rãi, nhìn chung ta thấy nó ít hơn nhiều so với Apache Parquet và nó được hỗ trợ ít hơn trong các công cụ hệ sinh thái cloud hiện đại. Ví dụ Snowflake và BigQuery hỗ trợ import và export file Parquet; chúng đọc được file ORC nhưng cả hai đều không export ra ORC.

## Apache Arrow: in-memory serialization   ^[fundamentals-of-data-engineering#s676]

Khi giới thiệu serialization như một storage raw ingredient ở đầu chương, sách đã nhắc rằng phần mềm có thể lưu dữ liệu trong những object phức tạp rải rác trong memory nối bằng pointer, hoặc trong cấu trúc xếp dày đặc như mảng của Fortran và C. Cấu trúc xếp dày đặc thường bị giới hạn ở kiểu đơn giản (ví dụ INT64) hoặc độ rộng cố định; cấu trúc phức tạp hơn (ví dụ JSON document) phải serialize để lưu và truyền giữa các hệ thống.

Ý tưởng của Apache Arrow là nghĩ lại serialization bằng một format dữ liệu nhị phân phù hợp cho **cả** xử lý in-memory lẫn export, nhờ vậy tránh được overhead serialization/deserialization: dùng cùng một format cho xử lý in-memory, export qua network và lưu trữ dài hạn. Arrow dựa trên columnar storage, mỗi cột có những chunk memory riêng; với dữ liệu lồng nhau, Arrow dùng kỹ thuật *shredding*, ánh xạ mỗi vị trí trong schema JSON document thành một cột riêng.

Nhờ đó có thể lưu file dữ liệu trên đĩa, swap trực tiếp vào address space của chương trình bằng virtual memory và chạy query mà không có overhead deserialize; thậm chí swap từng chunk vào memory khi scan rồi swap ra để tránh hết memory với dataset lớn.

Vấn đề đau đầu là các ngôn ngữ lập trình serialize dữ liệu theo cách khác nhau. Arrow Project đã tạo thư viện cho nhiều ngôn ngữ (gồm C, Go, Java, JavaScript, MATLAB, Python, R và Rust) để chúng tương tác được với dữ liệu Arrow trong memory; đôi khi thư viện dùng interface tới code cấp thấp ở ngôn ngữ khác (ví dụ C). Nhờ vậy khả năng tương tác giữa các ngôn ngữ cao mà không tốn thêm chi phí serialization — ví dụ chương trình Scala dùng thư viện Java ghi dữ liệu Arrow rồi truyền như một message cho chương trình Python.

Arrow đang được áp dụng nhanh trong nhiều framework phổ biến như Apache Spark, và đã sinh ra một sản phẩm data warehouse mới: Dremio là query engine và data warehouse xây quanh serialization Arrow để hỗ trợ query nhanh.

## Hybrid serialization: Hudi, Iceberg   ^[fundamentals-of-data-engineering#s677-s679]

Sách dùng thuật ngữ *hybrid serialization* để chỉ những công nghệ kết hợp nhiều kỹ thuật serialization, hoặc tích hợp serialization với các lớp trừu tượng bổ sung như quản lý schema. Hai ví dụ được nêu là Apache Hudi và Apache Iceberg.

| Công nghệ | Cơ chế |
| --- | --- |
| **Hudi** (Hadoop Update Delete Incremental) | Table management kết hợp nhiều kỹ thuật để có hiệu năng columnar cho analytics và vẫn hỗ trợ update giao dịch atomic. Điển hình: bảng cập nhật từ CDC stream của database ứng dụng — stream ghi vào file row-oriented, phần lớn bảng giữ columnar; query đọc cả hai để trả trạng thái hiện tại; định kỳ chạy repacking gộp row + columnar thành file columnar mới |
| **Iceberg** | Table management theo dõi mọi file của bảng và file của từng snapshot theo thời gian → time travel trên data lake; hỗ trợ schema evolution; quản lý bảng cỡ petabyte |

Cụ thể hơn, *Hudi* là viết tắt của *Hadoop Update Delete Incremental*. Công nghệ quản lý bảng này kết hợp nhiều kỹ thuật serialization để cho hiệu năng kiểu columnar database với các query analytics, đồng thời vẫn hỗ trợ update giao dịch atomic. Một ứng dụng Hudi điển hình là một bảng được cập nhật từ một CDC stream của database ứng dụng giao dịch: stream được capture vào một format serialization hướng dòng, trong khi phần lớn bảng được giữ ở format columnar. Một query chạy trên cả file columnar lẫn file row-oriented để trả kết quả cho trạng thái hiện tại của bảng. Định kỳ, một quy trình repacking chạy để gộp các file row và columnar thành những file columnar đã cập nhật, nhằm tối đa hiệu quả query.

*Iceberg*, giống Hudi, là một công nghệ quản lý bảng. Iceberg có thể theo dõi mọi file tạo nên một bảng. Nó cũng có thể theo dõi các file trong từng snapshot của bảng theo thời gian, cho phép time travel bảng trong môi trường data lake. Iceberg hỗ trợ schema evolution và có thể quản lý bảng ở quy mô petabyte một cách dễ dàng.

## Database storage engines   ^[fundamentals-of-data-engineering#s680]

Để khép lại phần serialization, sách bàn ngắn về database storage engine. Mọi database đều có storage engine bên dưới; nhiều hệ không mở nó ra như một abstraction riêng (ví dụ BigQuery, Snowflake). Một số hệ (đáng chú ý là MySQL) hỗ trợ storage engine cắm được hoàn toàn; những hệ khác (ví dụ SQL Server) có tùy chọn cấu hình lớn (columnar so với row-based) ảnh hưởng mạnh tới hành vi database.

Thông thường storage engine là lớp phần mềm tách biệt với query engine, quản lý mọi khía cạnh của việc dữ liệu được lưu trên đĩa: serialization, bố trí vật lý và các index. Storage engine đã đổi mới đáng kể trong thập niên 2000 và 2010: từ chỗ tối ưu cho truy cập trực tiếp trên đĩa quay, nay tối ưu tốt hơn nhiều cho đặc tính hiệu năng của SSD, hỗ trợ tốt hơn kiểu dữ liệu hiện đại (string độ dài thay đổi, array, dữ liệu lồng nhau), và dịch chuyển sang columnar storage cho analytics/warehouse — SQL Server, PostgreSQL và MySQL đều hỗ trợ columnar vững chắc.

## Compression   ^[fundamentals-of-data-engineering#s681]

Phần toán học đằng sau các thuật toán nén thì phức tạp, nhưng ý tưởng cơ bản dễ hiểu: thuật toán nén tìm phần dư thừa và lặp lại trong dữ liệu, rồi mã hóa lại dữ liệu để giảm phần dư thừa đó. Khi muốn đọc dữ liệu gốc, ta *decompress* bằng cách đảo ngược thuật toán và đặt phần dư thừa trở lại.

Ví dụ, bạn hẳn nhận ra một số từ xuất hiện lặp lại khi đọc cuốn sách này. Chạy analytics nhanh trên văn bản, có thể xác định những từ xuất hiện thường xuyên nhất và tạo token ngắn cho chúng: để nén thì thay từ phổ biến bằng token, để giải nén thì thay token trở lại bằng từ tương ứng. Kỹ thuật ngây thơ này đã có thể đạt tỷ lệ nén **2:1** hoặc hơn; thuật toán nén thật dùng kỹ thuật toán học tinh vi hơn để nhận diện và loại bỏ dư thừa nên thường đạt tỷ lệ nén **10:1** trên dữ liệu văn bản.

Cần lưu ý là ta đang nói về *lossless compression algorithm*. Giải nén dữ liệu được mã hóa bằng thuật toán lossless cho ra một bản sao chính xác từng bit của dữ liệu gốc. *Lossy compression algorithm* cho audio, ảnh và video nhắm tới độ trung thực cảm nhận; giải nén cho ra thứ gì đó nghe giống hoặc trông giống bản gốc nhưng không phải bản sao chính xác. Data engineer có thể gặp thuật toán nén lossy trong các pipeline xử lý media, nhưng không gặp trong serialization cho analytics, nơi cần độ chính xác dữ liệu tuyệt đối.

Các compression engine truyền thống như gzip và bzip2 nén dữ liệu văn bản cực tốt và thường được áp cho JSON, JSONL, XML, CSV cùng các format text khác. Trong những năm gần đây, engineer tạo ra thế hệ thuật toán nén mới ưu tiên tốc độ và hiệu quả CPU hơn tỷ lệ nén, ví dụ chính là Snappy, Zstandard, LZFSE và LZ4; chúng thường được dùng để nén dữ liệu trong data lake hoặc columnar database nhằm tối ưu hiệu năng query nhanh.

| Nhóm | Ví dụ | Dùng cho |
| --- | --- | --- |
| Truyền thống, tỷ lệ nén cao | gzip, bzip2 | Text: JSON, JSONL, XML, CSV… |
| Thế hệ mới, ưu tiên tốc độ và CPU hơn tỷ lệ nén | Snappy, Zstandard, LZFSE, LZ4 | Dữ liệu trong data lake, columnar database để query nhanh |

## Cloud network topology và egress charges   ^[fundamentals-of-data-engineering#s682-s683]

Appendix B bàn những yếu tố data engineer nên cân nhắc về networking trên cloud — lĩnh vực họ thường gặp nhưng hay bỏ qua dù nó quan trọng.

*Cloud network topology* mô tả cách các thành phần trong cloud được bố trí và kết nối: cloud service, network, location (zone, region)… Data engineer luôn phải biết topology ảnh hưởng thế nào tới khả năng kết nối giữa các hệ thống dữ liệu mình xây. Microsoft Azure, Google Cloud Platform (GCP) và Amazon Web Services (AWS) đều dùng resource hierarchy của availability zone và region giống nhau một cách đáng ngạc nhiên; ở thời điểm viết sách GCP có thêm một tầng bổ sung (bàn ở phần "GCP-Specific Networking and Multiregional Redundancy", trang 401).

**Data egress charges.** Chương 4 đã bàn kinh tế cloud và việc chi phí thực tế của provider không nhất thiết quyết định giá cloud. Về networking, cloud cho traffic inbound miễn phí nhưng tính phí traffic outbound ra internet — không phải vì outbound đắt hơn về bản chất mà để tạo một cái hào (moat) quanh dịch vụ và tăng độ dính của dữ liệu đã lưu, một thực hành bị chỉ trích rộng rãi (sách dẫn bài "AWS's Egregious Egress" của Cloudflare). Egress charge cũng có thể áp cho dữ liệu đi giữa các availability zone và region trong cùng một cloud.

## Availability zones và regions   ^[fundamentals-of-data-engineering#s684-s685]

**Availability zone.** *Availability zone* là đơn vị nhỏ nhất của network topology mà public cloud hiển thị cho khách hàng (Figure B-1 minh họa các availability zone trong hai region riêng biệt). Một zone có thể gồm nhiều data center, nhưng khách hàng không kiểm soát được vị trí tài nguyên ở mức này.

Cloud hỗ trợ network bandwidth cao nhất và latency thấp nhất giữa các hệ thống, dịch vụ trong cùng một zone. Vì hiệu năng và chi phí, workload dữ liệu throughput cao nên chạy trên cluster nằm trong một zone — ví dụ một cluster Amazon EMR tạm thời thường nên nằm trong một availability zone.

Network traffic gửi tới VM trong cùng zone là miễn phí, với một điều kiện quan trọng: phải gửi tới private IP address. Các cloud lớn dùng virtual network gọi là *virtual private cloud* (VPC); máy ảo có private IP trong VPC và có thể được gán public IP để giao tiếp với bên ngoài, nhưng liên lạc qua external IP có thể phát sinh data egress charge.

**Region.** *Region* là tập hợp từ hai availability zone trở lên. Data center cần nhiều tài nguyên để vận hành (điện, nước…), và tài nguyên của các zone độc lập nhau để một lần mất điện cục bộ không làm sập nhiều zone; engineer có thể xây hạ tầng chịu lỗi cao ngay trong một region bằng cách chạy server ở nhiều zone hoặc tạo failover tự động giữa các zone.

Nhiều region cho phép đặt tài nguyên gần người dùng: *gần* nghĩa là khoảng cách vật lý tối thiểu trên đường mạng và số hop qua router tối thiểu — cả hai đều làm tăng latency, giảm hiệu năng. Các cloud provider lớn vẫn tiếp tục thêm region mới.

Mạng giữa các zone trong một region nhanh nhưng kém hơn trong một zone và có phí egress nhỏ giữa các VM; giữa các region còn chậm hơn và phí cao hơn. Object storage nói chung là tài nguyên cấp region: dữ liệu có thể đi qua zone để tới VM nhưng gần như vô hình và không có phí mạng trực tiếp (vẫn trả chi phí truy cập object).

Dù được thiết kế geo-redundant, nhiều sự cố cloud lớn đã ảnh hưởng cả region — một ví dụ của *correlated failure*, thường bắt nguồn từ vấn đề code hoặc cấu hình được deploy ở cấp region.

## GCP multiregion, direct connect và CDN   ^[fundamentals-of-data-engineering#s686-s688]

**GCP-specific networking.** GCP có một số abstraction độc đáo engineer nên biết. Đầu tiên là *multiregion*, một tầng trong resource hierarchy chứa nhiều region; các multiregion hiện tại là US (data center ở Hoa Kỳ), EU (data center ở các nước thành viên Liên minh châu Âu) và ASIA.

Cloud Storage và BigQuery là những tài nguyên GCP hỗ trợ multiregion: dữ liệu lưu ở nhiều zone trong multiregion theo kiểu geo-redundant nên vẫn sẵn sàng khi một region gặp sự cố, và được phân phối hiệu quả tới người dùng trong multiregion mà không cần quy trình replication phức tạp giữa các region. Không có phí data egress cho VM trong một multiregion truy cập Cloud Storage cùng multiregion. Khách hàng vẫn có thể tự dựng hạ tầng đa region trên AWS hoặc Azure; với database hoặc object storage, việc này đòi hỏi nhân bản dữ liệu giữa các region.

Google cũng sở hữu nhiều tài nguyên mạng quy mô toàn cầu hơn đáng kể so với các cloud provider khác và cung cấp cho khách hàng dưới tên *premium-tier networking*: traffic giữa các zone và region đi hoàn toàn trên mạng của Google, không qua internet công cộng.

**Direct network connections to the clouds.** Mỗi public cloud lớn đều cung cấp tùy chọn kết nối tăng cường để khách hàng tích hợp mạng của mình trực tiếp với một region hoặc VPC — ví dụ AWS Direct Connect. Ngoài bandwidth cao hơn và latency thấp hơn, các tùy chọn này thường giảm giá mạnh trên data egress: phí egress của AWS giảm từ **9 cent mỗi gigabyte** (0.09 USD) qua internet công cộng xuống **2 cent mỗi gigabyte** (0.02 USD) qua direct connect.

**CDN.** *Content delivery network* (CDN) mang lại cải thiện hiệu năng và giảm giá đáng kể khi phân phối tài nguyên dữ liệu cho công chúng hoặc khách hàng; cloud provider và nhiều nhà cung cấp khác như Cloudflare đều có CDN. CDN tốt nhất khi phân phối lặp lại cùng một dữ liệu, nhưng phải đọc kỹ điều khoản chi tiết: CDN không hoạt động ở mọi nơi, và một số quốc gia có thể chặn internet traffic cũng như phân phối qua CDN.

## Tương lai của egress fees   ^[fundamentals-of-data-engineering#s689]

Data egress fee là một trở ngại đáng kể cho interoperability, data sharing và việc di chuyển dữ liệu lên cloud. Hiện nay, egress fee là một cái hào được thiết kế để ngăn khách hàng public cloud rời đi hoặc triển khai trên nhiều cloud.

Nhưng có những tín hiệu thú vị cho thấy thay đổi có thể đang đến gần. Năm 2020, gần đầu đại dịch COVID-19, Zoom công bố chọn Oracle làm nhà cung cấp hạ tầng cloud và thu hút sự chú ý của giới theo dõi cloud. Làm sao Oracle thắng được hợp đồng quan trọng cho hạ tầng làm việc từ xa này trước các "ông lớn"? Chuyên gia AWS Corey Quinn trả lời khá đơn giản: theo tính toán nhanh của ông, phí data egress hằng tháng của Zoom trên AWS theo giá niêm yết sẽ vượt **11 triệu USD**, còn trên Oracle dưới **2 triệu USD**.

Tác giả suy đoán rằng GCP, AWS hoặc Azure sẽ công bố cắt giảm đáng kể egress fee trong vài năm tới, dẫn tới một thay đổi lớn (sea change) trong mô hình kinh doanh cloud. Cũng hoàn toàn có thể egress fee sẽ biến mất, giống cách số phút gọi điện thoại di động vốn hạn chế và đắt đỏ đã biến mất cách đây vài thập kỷ.

## Liên kết
- [[#Row-based serialization: CSV, XML, JSON/JSONL, Avro]] **CONTRASTS_WITH** → [[#Columnar serialization: Parquet, ORC]] — row ghi cả record tuần tự, columnar tách mỗi cột thành file riêng
- [[#Columnar serialization: Parquet, ORC]] **USES** → [[#Compression]] — columnar thường đi kèm compression; Parquet hay dùng Snappy
- [[#Hybrid serialization: Hudi, Iceberg]] **USES** → [[#Columnar serialization: Parquet, ORC]] — Hudi giữ phần lớn bảng ở dạng columnar, kết hợp file row-oriented cho CDC
- [[#Hybrid serialization: Hudi, Iceberg]] **USES** → [[#Row-based serialization: CSV, XML, JSON/JSONL, Avro]] — CDC stream của Hudi ghi vào format row-oriented
- [[#Apache Arrow: in-memory serialization]] **CONTRASTS_WITH** → [[#Serialization formats tổng quan]] — Arrow bỏ chi phí serialize/deserialize bằng một format chung
- [[#Availability zones và regions]] **DETAILS** → [[#Cloud network topology và egress charges]] — zone và region là các tầng của topology, quyết định phí egress
- [[#GCP multiregion, direct connect và CDN]] **DETAILS** → [[#Cloud network topology và egress charges]] — tầng multiregion riêng của GCP và các cách giảm phí egress
- [[#Tương lai của egress fees]] **DETAILS** → [[#Cloud network topology và egress charges]] — egress fee là "hào" có thể sẽ bị cắt giảm

## Key Takeaways
- Đổi format có thể tăng hiệu năng ~100 lần (CSV → Parquet); tránh CSV/XML trong pipeline, JSONL tốt ngay sau ingest, Avro là row-oriented nhị phân cho Hadoop/RPC.
- Columnar: đọc ít field, nén tốt nhờ giá trị giống nhau nằm cạnh nhau, nhưng update đơn dòng rất đắt → không hợp OLTP. Parquet portable hơn format proprietary; ORC ít được hỗ trợ export.
- Arrow dùng một format cho memory, network và storage (kèm shredding cho dữ liệu lồng nhau); Hudi và Iceberg là hybrid/table management (CDC, time travel, schema evolution, petabyte).
- gzip/bzip2 nén text tỷ lệ cao; Snappy/Zstandard/LZFSE/LZ4 ưu tiên tốc độ cho lake và columnar DB; analytics chỉ dùng lossless.
- Inbound miễn phí, outbound tính phí; giữ workload throughput cao trong một zone và dùng private IP; region gặp correlated failure; GCP multiregion, direct connect (9 → 2 cent/GB), CDN giúp giảm chi phí.

## Liên quan
- [[storage-raw-ingredients-and-systems]] — serialization và compression là raw ingredients của storage ở chương 6
- [[choosing-data-technologies]] — kinh tế cloud và cách định giá không phản ánh chi phí thật được bàn ở chương 4

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, Appendix A và B
