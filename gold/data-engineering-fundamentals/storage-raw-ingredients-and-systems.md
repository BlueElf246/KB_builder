---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s349-s390]
updated: 2026-12-02
---

# Storage: nguyên liệu thô và các hệ thống lưu trữ

Chương 6 coi storage là nền móng của toàn bộ data engineering lifecycle và chia nó thành ba tầng: raw ingredients (HDD, SSD, RAM, network/CPU, serialization, compression, caching), storage systems (file, block, object, cache, HDFS, streaming storage) và storage abstractions (warehouse, lake, lakehouse...). Bài này ghi lại hai tầng đầu cùng phần indexes/partitioning/clustering; tầng abstraction nằm ở [[storage-abstractions-and-trends]].

## Vai trò của storage trong lifecycle   ^[fundamentals-of-data-engineering#s349]

Storage là **hòn đá tảng** của data engineering lifecycle (Figure 6-1 của sách: storage giữ vai trò trung tâm trong lifecycle) và nằm bên dưới các stage chính của nó — ingestion, transformation và serving. Dữ liệu được lưu trữ nhiều lần khi đi qua lifecycle; mượn lại một câu nói cũ, tác giả gọi đó là "storage all the way down" — storage ở mọi tầng. Dù dữ liệu cần dùng sau vài giây, vài phút, vài ngày, vài tháng hay vài năm, nó đều phải được lưu bền vững cho tới khi hệ thống sẵn sàng tiêu thụ nó để xử lý tiếp và truyền đi. Vì vậy, **biết use case của dữ liệu và cách bạn sẽ truy xuất nó trong tương lai là bước đầu tiên** để chọn giải pháp storage phù hợp cho data architecture.

Storage cũng đã được bàn ở Chương 5, nhưng với trọng tâm và phạm vi kiểm soát khác. Source system nói chung không do data engineer duy trì hay kiểm soát. Còn storage mà data engineer trực tiếp xử lý — trọng tâm của chương này — trải dài các stage của lifecycle, từ lúc ingest dữ liệu từ source system tới lúc serve dữ liệu để tạo giá trị bằng analytics, data science, v.v. Nhiều dạng storage cắt ngang toàn bộ data engineering lifecycle theo cách này hay cách khác.

Chương được trình bày theo ba tầng (Figure 6-2: raw ingredients, storage systems và storage abstractions):

1. **Raw ingredients** — các "nguyên liệu thô" cấu thành storage system: ổ cứng, solid state drive, system memory. Hiểu đặc tính cơ bản của các công nghệ lưu trữ vật lý là điều thiết yếu để đánh giá trade-off vốn có trong mọi storage architecture. Phần này cũng bàn serialization và compression — hai yếu tố phần mềm then chốt của storage trong thực tế (phần thảo luận kỹ thuật sâu hơn về serialization và compression được dời sang Appendix A) — và *caching*, thứ rất quan trọng khi lắp ráp storage system.
2. **Storage systems** — trong thực tế ta không truy cập trực tiếp system memory hay ổ cứng. Các thành phần lưu trữ vật lý này nằm bên trong server và cluster, những hệ thống có thể ingest và truy xuất dữ liệu theo nhiều access paradigm khác nhau.
3. **Storage abstractions** — các storage system được lắp ráp thành cloud data warehouse, data lake, v.v. Khi xây data pipeline, kỹ sư chọn abstraction phù hợp để lưu dữ liệu khi nó đi qua các stage ingestion, transformation và serving.

## Raw ingredients: tổng quan   ^[fundamentals-of-data-engineering#s350]

Storage phổ biến tới mức người ta dễ coi nó là hiển nhiên. Tác giả thường ngạc nhiên vì số lượng software engineer và data engineer dùng storage hằng ngày nhưng gần như không biết nó hoạt động thế nào phía sau, hay những trade-off vốn có của các loại storage medium khác nhau. Hệ quả là họ thấy storage được dùng theo những cách khá... "thú vị". Dù các managed service hiện nay có thể giải phóng data engineer khỏi sự phức tạp của việc quản lý server, data engineer vẫn cần nắm các đặc tính cốt lõi của thành phần bên dưới: cân nhắc về hiệu năng, durability và chi phí.

Trong hầu hết data architecture, dữ liệu thường xuyên đi qua magnetic storage, SSD và memory khi nó lần lượt qua các phase xử lý của data pipeline. Các hệ thống lưu trữ và query dữ liệu nói chung đi theo những "công thức" phức tạp gồm distributed system, nhiều service và nhiều tầng phần cứng lưu trữ. Những hệ thống này cần đúng raw ingredients để vận hành đúng.

Các raw ingredients của data storage được xem xét lần lượt: **disk drive, memory, networking và CPU, serialization, compression, và caching**.

## Magnetic disk drive (HDD)   ^[fundamentals-of-data-engineering#s351]

**Cơ chế.** *Magnetic disk* dùng các đĩa quay (platter) phủ một lớp màng sắt từ (Figure 6-3). Khi ghi, đầu đọc/ghi từ hóa lớp màng này để mã hóa dữ liệu nhị phân một cách vật lý; khi đọc, đầu đọc/ghi phát hiện từ trường và xuất ra một bitstream. Magnetic disk drive đã tồn tại từ rất lâu, và chúng vẫn là xương sống của các hệ thống lưu trữ dữ liệu khối lượng lớn vì **rẻ hơn SSD đáng kể tính theo mỗi gigabyte** dữ liệu lưu.

Một mặt, loại đĩa này đã có những cải thiện phi thường về hiệu năng, mật độ lưu trữ và chi phí; mặt khác, SSD vượt xa magnetic disk ở nhiều chỉ số. Hiện tại, magnetic disk drive thương mại có giá khoảng **3 cent mỗi gigabyte** dung lượng. (Sách dùng viết tắt *HDD* cho ổ đĩa từ quay và *SSD* cho solid-state drive.) Figure 6-3 minh họa rằng chuyển động của đầu đọc và vòng quay của đĩa là yếu tố cốt lõi trong latency truy cập ngẫu nhiên.

**Lịch sử.** IBM phát triển công nghệ magnetic disk drive vào thập niên 1950. Từ đó dung lượng đĩa từ tăng đều: ổ đĩa từ thương mại đầu tiên, **IBM 350**, có dung lượng **3,75 megabyte**; tại thời điểm viết sách, ổ đĩa từ **20 TB** đã có bán. Đĩa từ vẫn tiếp tục đổi mới nhanh, với các phương pháp như heat-assisted magnetic recording (**HAMR**), shingled magnetic recording (**SMR**) và **vỏ đĩa bơm helium** để đạt mật độ lưu trữ ngày càng cao. Dù dung lượng tiếp tục tăng, các mặt khác của hiệu năng HDD bị **vật lý** cản trở.

**Bốn giới hạn vật lý:**

| Giới hạn | Nội dung |
| --- | --- |
| Transfer speed | *Disk transfer speed* — tốc độ đọc và ghi dữ liệu — không tăng tỉ lệ với dung lượng. Dung lượng tăng theo *areal density* (gigabit trên mỗi inch vuông), còn transfer speed tăng theo *linear density* (bit trên mỗi inch): dung lượng ×4 thì transfer speed chỉ ×2. Ổ data center hiện hỗ trợ tốc độ truyền tối đa 200–300 MB/s; nói cách khác, đọc toàn bộ một ổ đĩa từ 30 TB ở 300 MB/s mất hơn 20 giờ |
| Seek time | Để truy cập dữ liệu, ổ đĩa phải dịch chuyển vật lý đầu đọc/ghi tới đúng track trên đĩa |
| Rotational latency | Để tìm một mẩu dữ liệu cụ thể, disk controller phải chờ dữ liệu đó quay tới dưới đầu đọc/ghi. Với ổ thương mại thông dụng quay 7.200 vòng/phút (RPM), seek time cộng rotational latency dẫn tới latency trung bình tổng thể (thời gian truy cập một mẩu dữ liệu được chọn) trên 4 mili giây |
| IOPS | Số thao tác input/output mỗi giây — rất quan trọng với transactional database. Một ổ đĩa từ chỉ đạt từ 50 tới 500 IOPS |

**Các mẹo cải thiện và giới hạn của chúng.** Có nhiều mẹo để cải thiện latency và transfer speed. Tăng tốc độ quay có thể tăng transfer rate và giảm rotational latency. Giới hạn bán kính platter, hoặc chỉ ghi dữ liệu vào một dải hẹp trên đĩa, sẽ giảm seek time. Nhưng không kỹ thuật nào trong số này làm ổ đĩa từ có thể cạnh tranh, dù chỉ phần nào, với SSD ở việc lookup truy cập ngẫu nhiên. SSD trả dữ liệu với latency thấp hơn đáng kể, IOPS cao hơn và transfer speed cao hơn — một phần vì không có đĩa quay hay đầu từ vật lý nào phải chờ.

**Điểm mạnh: giá rẻ và song song hóa.** Như đã nói, đĩa từ vẫn được các data center đánh giá cao nhờ chi phí lưu trữ thấp. Ngoài ra, ổ đĩa từ có thể duy trì transfer rate cực kỳ cao nhờ **song song hóa**. Đây là ý tưởng then chốt đằng sau cloud object storage: dữ liệu có thể được phân tán trên hàng nghìn đĩa trong các cluster. Đọc đồng thời từ nhiều đĩa làm tốc độ truyền dữ liệu tăng vọt, khi đó giới hạn chủ yếu nằm ở **hiệu năng mạng** chứ không phải transfer rate của đĩa. Vì vậy các thành phần mạng và CPU cũng là raw ingredient then chốt của storage system — chủ đề được bàn ngay sau đây.

## Solid-state drive (SSD)   ^[fundamentals-of-data-engineering#s352]

*Solid-state drive* (SSD) lưu dữ liệu dưới dạng điện tích trong các flash memory cell. SSD loại bỏ các bộ phận cơ khí của ổ đĩa từ; dữ liệu được đọc hoàn toàn bằng phương tiện điện tử. SSD có thể lookup dữ liệu ngẫu nhiên trong **chưa tới 0,1 ms (100 micro giây)**. Ngoài ra, SSD có thể tăng cả tốc độ truyền dữ liệu lẫn IOPS bằng cách chia storage thành các partition với nhiều storage controller chạy song song. SSD thương mại hỗ trợ tốc độ truyền **nhiều gigabyte mỗi giây** và **hàng chục nghìn IOPS**.

**Chuẩn mực cho OLTP.** Nhờ những đặc tính hiệu năng vượt trội này, SSD đã cách mạng hóa transactional database và là chuẩn được chấp nhận cho các triển khai thương mại của hệ OLTP. SSD cho phép relational database như **PostgreSQL, MySQL và SQL Server** xử lý **hàng nghìn transaction mỗi giây**.

**Chưa phải mặc định cho analytics quy mô lớn.** Tuy vậy, SSD hiện chưa phải lựa chọn mặc định để lưu dữ liệu analytics ở quy mô lớn — một lần nữa vì chi phí. SSD thương mại thường có giá **20–30 cent (USD) mỗi gigabyte** dung lượng (tức $0.20–0.30), gần **10 lần** giá theo dung lượng của ổ đĩa từ. Do đó, object storage trên đĩa từ đã trở thành lựa chọn hàng đầu để lưu dữ liệu quy mô lớn trong data lake và cloud data warehouse.

**Vai trò trong OLAP.** SSD vẫn giữ vai trò đáng kể trong các hệ OLAP: một số OLAP database tận dụng **SSD caching** để hỗ trợ query hiệu năng cao trên dữ liệu được truy cập thường xuyên. Khi OLAP latency thấp ngày càng phổ biến, tác giả dự đoán việc dùng SSD trong các hệ thống này cũng sẽ tăng theo.

## Random access memory (RAM)   ^[fundamentals-of-data-engineering#s353]

Người ta thường dùng lẫn lộn hai chữ *random access memory* (RAM) và *memory*. Nói chặt chẽ, ổ đĩa từ và SSD cũng là "memory" lưu dữ liệu để truy xuất ngẫu nhiên về sau, nhưng RAM có một số đặc tính riêng:

- **Gắn với CPU** và được ánh xạ vào address space của CPU.
- Lưu **code mà CPU thực thi** và **dữ liệu mà code đó trực tiếp xử lý**.
- **Volatile**, trong khi ổ đĩa từ và SSD là *nonvolatile*. Dù ổ đĩa đôi khi có thể hỏng và làm hư hay mất dữ liệu, nhìn chung chúng giữ được dữ liệu khi tắt nguồn; còn RAM mất dữ liệu trong **chưa tới một giây** khi mất điện.
- **Nhanh hơn SSD đáng kể** cả về tốc độ truyền lẫn thời gian truy xuất. DDR5 — chuẩn RAM phổ biến mới nhất — có latency truy xuất dữ liệu cỡ **100 ns**, nhanh hơn SSD khoảng **1.000 lần**. Một CPU điển hình hỗ trợ băng thông **100 GB/s** tới memory gắn kèm và **hàng triệu IOPS**. (Số liệu thay đổi rất nhiều tùy số memory channel và các chi tiết cấu hình khác.)
- **Đắt hơn SSD đáng kể**, khoảng **$10/GB** tại thời điểm viết sách.
- **Giới hạn về lượng RAM gắn với một CPU và memory controller**, điều này càng làm tăng độ phức tạp và chi phí. Server nhiều memory thường dùng nhiều CPU liên kết với nhau trên một board, mỗi CPU có một khối RAM gắn kèm.
- **Vẫn chậm hơn CPU cache đáng kể** — một loại memory nằm trực tiếp trên die của CPU hoặc trong cùng package. Cache lưu dữ liệu được truy cập thường xuyên và gần đây để truy xuất cực nhanh trong lúc xử lý; thiết kế CPU tích hợp nhiều tầng cache với kích thước và đặc tính hiệu năng khác nhau.

**Dynamic RAM và static RAM.** Khi nói tới system memory, gần như luôn là *dynamic RAM* — dạng memory mật độ cao, giá thấp. Dynamic RAM lưu dữ liệu dưới dạng điện tích trong tụ điện; các tụ này rò điện theo thời gian, nên dữ liệu phải được *refresh* thường xuyên (đọc ra và ghi lại) để không bị mất. Hardware memory controller lo các chi tiết kỹ thuật này; data engineer chỉ cần quan tâm tới đặc tính băng thông và latency truy xuất. Các dạng memory khác như *static RAM* được dùng trong ứng dụng chuyên biệt như CPU cache.

**Von Neumann và Harvard.** CPU hiện nay gần như luôn dùng *von Neumann architecture*, trong đó code và dữ liệu được lưu chung một không gian memory. Tuy vậy, CPU thường cũng hỗ trợ tùy chọn **cấm thực thi code trên một số page memory** để tăng bảo mật — tính năng này gợi nhớ tới *Harvard architecture*, kiến trúc tách riêng code và dữ liệu.

**Ứng dụng và lưu ý.** RAM được dùng trong nhiều hệ thống lưu trữ và xử lý, cho **caching, xử lý dữ liệu hoặc index**. Một số database coi RAM là tầng lưu trữ chính, cho phép hiệu năng đọc và ghi cực nhanh. Trong các ứng dụng này, data engineer phải luôn nhớ tính volatile của RAM: dù dữ liệu trong memory được replicate trên cả cluster, một sự cố mất điện làm sập vài node vẫn có thể gây mất dữ liệu. Các kiến trúc nhằm lưu dữ liệu bền vững có thể dùng **pin dự phòng** và tự động **dump toàn bộ dữ liệu xuống đĩa** khi mất điện.

## Networking và CPU   ^[fundamentals-of-data-engineering#s354]

Vì sao networking và CPU lại được xếp vào raw ingredients để lưu dữ liệu? Bởi storage system ngày càng **phân tán** để tăng hiệu năng, durability và availability. Như đã nói, từng đĩa từ riêng lẻ có hiệu năng truyền tương đối thấp, nhưng một cluster đĩa song song hóa việc đọc để tăng hiệu năng đáng kể. Các chuẩn lưu trữ như redundant arrays of independent disks (RAID) song song hóa trên một server; còn các cluster cloud object storage hoạt động ở quy mô lớn hơn nhiều, với đĩa phân tán trên mạng, thậm chí trên nhiều data center và nhiều availability zone.

*Availability zone* là một khái niệm chuẩn của cloud: các môi trường compute có nguồn điện, nước và tài nguyên khác độc lập với nhau. Storage đa zone (multizonal) tăng cả availability lẫn durability của dữ liệu.

CPU lo các chi tiết phục vụ request, gom các lần đọc (aggregating reads) và phân phối các lần ghi. Storage trở thành **một web application** có API, các thành phần backend service và load balancing. Hiệu năng của thiết bị mạng và topology mạng là các yếu tố then chốt để đạt hiệu năng cao.

Data engineer cần hiểu networking sẽ ảnh hưởng thế nào tới các hệ thống họ xây và dùng. Kỹ sư liên tục phải cân bằng giữa **durability và availability** đạt được nhờ rải dữ liệu theo địa lý, với **lợi ích về hiệu năng và chi phí** khi giữ storage trong một vùng địa lý nhỏ, gần data consumer hoặc writer. Appendix B bàn về cloud networking và các ý tưởng chính liên quan.

## Serialization và compression   ^[fundamentals-of-data-engineering#s355-s356]

**Serialization**

*Serialization* là một raw ingredient khác của storage và là yếu tố then chốt trong thiết kế database. Các quyết định về serialization sẽ quyết định query chạy tốt tới đâu qua mạng, CPU overhead, query latency, v.v. Ví dụ, thiết kế một data lake bao gồm chọn một storage system nền (vd. Amazon S3) và các chuẩn serialization cân bằng giữa interoperability và hiệu năng.

Serialization chính xác là gì? Dữ liệu mà phần mềm lưu trong system memory nói chung không ở định dạng phù hợp để lưu xuống đĩa hay truyền qua mạng. Serialization là quá trình **"làm phẳng và đóng gói" dữ liệu thành một định dạng chuẩn** mà reader có thể giải mã. Các định dạng serialization cung cấp một chuẩn trao đổi dữ liệu: ta có thể mã hóa dữ liệu theo kiểu row-based thành file XML, JSON hoặc CSV và chuyển cho người khác, người đó giải mã bằng một thư viện chuẩn. Một thuật toán serialization có logic xử lý kiểu dữ liệu, áp đặt quy tắc lên cấu trúc dữ liệu, và cho phép trao đổi giữa các ngôn ngữ lập trình và giữa các CPU. Thuật toán serialization cũng có quy tắc xử lý ngoại lệ — ví dụ Python object có thể chứa cyclic reference; khi gặp vòng lặp, thuật toán serialization có thể báo lỗi hoặc giới hạn độ sâu nesting.

Storage cấp thấp của database cũng là một dạng serialization. Relational database hướng dòng (row-oriented) tổ chức dữ liệu thành các dòng trên đĩa để hỗ trợ lookup nhanh và update tại chỗ. Columnar database tổ chức dữ liệu thành các file theo cột để tối ưu cho nén hiệu quả cao và hỗ trợ scan nhanh khối dữ liệu lớn. Mỗi lựa chọn serialization đi kèm một tập trade-off, và data engineer tinh chỉnh các lựa chọn này để tối ưu hiệu năng theo yêu cầu.

Appendix A có danh mục chi tiết hơn về các kỹ thuật và định dạng serialization thông dụng. Tác giả khuyên data engineer làm quen với các thực hành và định dạng serialization phổ biến, đặc biệt là các định dạng phổ biến nhất hiện nay (vd. **Apache Parquet**), hybrid serialization (vd. **Apache Hudi**) và in-memory serialization (vd. **Apache Arrow**).

**Compression**

*Compression* là một thành phần then chốt khác của storage engineering. Ở mức cơ bản, compression làm dữ liệu nhỏ đi, nhưng thuật toán nén tương tác với các chi tiết khác của storage system theo những cách phức tạp.

Nén hiệu quả cao có ba lợi ích chính trong storage system:

1. **Dữ liệu nhỏ hơn**, do đó chiếm ít dung lượng đĩa hơn.
2. **Tăng tốc độ scan thực tế trên mỗi đĩa**: với tỉ lệ nén 10:1, ta đi từ scan 200 MB/s mỗi đĩa từ lên tốc độ hiệu dụng 2 GB/s mỗi đĩa.
3. **Hiệu năng mạng**: với kết nối mạng giữa một Amazon EC2 instance và S3 có băng thông 10 gigabit mỗi giây (Gbps), tỉ lệ nén 10:1 nâng băng thông mạng hiệu dụng lên 100 Gbps.

Compression cũng có nhược điểm: nén và giải nén dữ liệu tốn thêm thời gian và tài nguyên khi đọc hoặc ghi. Phần thảo luận chi tiết hơn về thuật toán nén và trade-off nằm ở Appendix A.

## Caching và cache hierarchy   ^[fundamentals-of-data-engineering#s357]

Caching đã được nhắc khi bàn về RAM. Ý tưởng cốt lõi của caching là **lưu dữ liệu được truy cập thường xuyên hoặc gần đây vào một tầng truy cập nhanh**. Cache càng nhanh thì chi phí càng cao và dung lượng càng ít; dữ liệu ít được truy cập hơn được lưu ở storage rẻ hơn, chậm hơn. Cache rất quan trọng cho việc serve, xử lý và transform dữ liệu.

Khi phân tích storage system, nên đặt mọi loại storage đang dùng vào một **cache hierarchy** (Table 6-1). Hầu hết các hệ thống dữ liệu thực tế dựa vào nhiều tầng cache lắp ráp từ các storage có đặc tính hiệu năng khác nhau. Chuỗi này bắt đầu ngay bên trong CPU — bộ xử lý có thể triển khai tới **bốn tầng cache**; đi xuống hierarchy là RAM và SSD. Cloud object storage là một tầng thấp hơn, hỗ trợ lưu giữ dữ liệu dài hạn và durability, đồng thời cho phép serve dữ liệu và di chuyển dữ liệu linh hoạt trong pipeline.

Table 6-1 — một cache hierarchy mang tính heuristic, với giá và đặc tính hiệu năng xấp xỉ (một micro giây là 1.000 nano giây, một mili giây là 1.000 micro giây):

| Storage | Fetch latency | Bandwidth | Giá |
| --- | --- | --- | --- |
| CPU cache | 1 ns | 1 TB/s | N/A |
| RAM | 0,1 µs | 100 GB/s | $10/GB |
| SSD | 0,1 ms | 4 GB/s | $0,20/GB |
| HDD | 4 ms | 300 MB/s | $0,03/GB |
| Object storage | 100 ms | 10 GB/s | $0,02/GB/tháng |
| Archival storage | 12 giờ | như object storage khi đã restore | $0,004/GB/tháng |

Có thể coi archival storage là một **reverse cache** (cache ngược): nó cung cấp đặc tính truy cập kém hơn để đổi lấy chi phí thấp. Archival storage thường được dùng cho backup dữ liệu và để đáp ứng yêu cầu compliance về thời gian lưu giữ dữ liệu. Trong các kịch bản điển hình, dữ liệu này chỉ được truy cập khi khẩn cấp — vd. dữ liệu trong một database bị mất và cần khôi phục, hoặc công ty cần xem lại dữ liệu lịch sử cho legal discovery.

## Storage systems: single machine vs distributed   ^[fundamentals-of-data-engineering#s358-s359]

Phần này bàn các storage system chính mà data engineer sẽ gặp. Storage system nằm ở một mức trừu tượng **cao hơn raw ingredients**: ví dụ, đĩa từ là một raw ingredient, còn các nền tảng cloud object storage lớn và HDFS là các storage system dùng đĩa từ. Còn có những mức trừu tượng cao hơn nữa như data lake và lakehouse (được bàn ở phần "Data Engineering Storage Abstractions" của sách).

**Single machine vs distributed storage.** Khi việc lưu trữ và các access pattern trở nên phức tạp và vượt quá khả năng hữu ích của một server, việc phân tán dữ liệu ra nhiều server trở nên cần thiết. Dữ liệu được lưu trên nhiều server được gọi là *distributed storage* — một distributed system với mục đích lưu dữ liệu theo cách phân tán (Figure 6-4: single machine so với distributed storage trên nhiều server).

Distributed storage phối hợp hoạt động của nhiều server để lưu, truy xuất và xử lý dữ liệu nhanh hơn và ở quy mô lớn hơn, đồng thời cung cấp redundancy phòng khi một server không khả dụng. Distributed storage phổ biến trong các kiến trúc muốn có sẵn redundancy và khả năng mở rộng cho lượng dữ liệu lớn. Ví dụ: **object storage, Apache Spark và cloud data warehouse** đều dựa trên kiến trúc distributed storage.

Data engineer phải luôn nắm **consistency paradigm** của các distributed system — chủ đề của phần tiếp theo.

## Eventual vs strong consistency   ^[fundamentals-of-data-engineering#s360-s362]

Một thách thức của distributed system là dữ liệu bị rải trên nhiều server. Hệ thống giữ dữ liệu nhất quán bằng cách nào? Thật không may, distributed system đặt ra một thế lưỡng nan cho độ chính xác của lưu trữ và query: việc replicate thay đổi qua các node của hệ thống cần thời gian, nên trong một distributed database thường phải cân bằng giữa lấy dữ liệu hiện tại và lấy dữ liệu "gần như" hiện tại ("sorta" current). Hai consistency pattern phổ biến trong distributed system là eventual và strong.

**BASE.** Sách đã bàn ACID compliance từ Chương 5. Một từ viết tắt khác là *BASE* — *basically available, soft-state, eventual consistency* — có thể coi là **đối lập với ACID**. BASE là nền tảng của eventual consistency. Các thành phần của nó:

- *Basically available*: consistency không được đảm bảo, nhưng việc đọc và ghi database được thực hiện theo kiểu best-effort, nghĩa là dữ liệu nhất quán sẵn có trong phần lớn thời gian.
- *Soft-state*: trạng thái của transaction là mơ hồ, không chắc transaction đã được commit hay chưa.
- *Eventual consistency*: tới *một* thời điểm nào đó, việc đọc dữ liệu sẽ trả về giá trị nhất quán.

**Vì sao vẫn dùng eventual consistency?** Nếu đọc dữ liệu trong một hệ eventually consistent là không đáng tin cậy, tại sao lại dùng nó? Eventual consistency là một trade-off phổ biến trong các distributed system quy mô lớn. Nếu muốn scale ngang (trên nhiều node) để xử lý dữ liệu khối lượng lớn, eventual consistency thường là cái giá phải trả. Nó cho phép truy xuất dữ liệu nhanh mà không cần xác minh rằng ta có phiên bản mới nhất trên mọi node.

**Strong consistency** là đối lập của eventual consistency. Với strong consistency, distributed database đảm bảo rằng các lần ghi vào bất kỳ node nào đều được phân phối qua **consensus** trước, và mọi lần đọc database đều trả về giá trị nhất quán. Dùng strong consistency khi có thể chấp nhận query latency cao hơn và cần dữ liệu đúng mỗi lần đọc.

**Ba chỗ ra quyết định về consistency.** Nói chung, data engineer quyết định consistency ở ba nơi:

1. **Bản thân công nghệ database** đặt nền cho một mức consistency nhất định.
2. **Tham số cấu hình** của database ảnh hưởng tới consistency.
3. Database thường hỗ trợ cấu hình consistency **ở mức từng query**. Ví dụ, DynamoDB hỗ trợ eventually consistent read và strongly consistent read. Strongly consistent read chậm hơn và tốn nhiều tài nguyên hơn, nên tốt nhất là dùng tiết kiệm, nhưng chúng sẵn có khi cần consistency.

Data engineer cần hiểu database của mình xử lý consistency như thế nào. Một lần nữa, data engineer có nhiệm vụ hiểu công nghệ thật sâu và dùng nó để giải quyết vấn đề một cách phù hợp. Data engineer có thể cần **thương lượng yêu cầu consistency** với các stakeholder kỹ thuật và nghiệp vụ khác. Đây vừa là vấn đề công nghệ vừa là vấn đề tổ chức: hãy đảm bảo đã thu thập yêu cầu từ stakeholder và chọn công nghệ cho phù hợp.

## File storage   ^[fundamentals-of-data-engineering#s363-s365]

Ta làm việc với file mỗi ngày, nhưng khái niệm file khá tinh tế. *File* là một thực thể dữ liệu có các đặc tính đọc, ghi và tham chiếu cụ thể, được phần mềm và hệ điều hành sử dụng. Sách định nghĩa file có các đặc tính sau:

- **Finite length**: file là một luồng byte có độ dài hữu hạn.
- **Append operations**: có thể nối thêm byte vào file, tới giới hạn của storage system chứa nó.
- **Random access**: có thể đọc từ bất kỳ vị trí nào trong file hoặc ghi update vào bất kỳ vị trí nào.

*Object storage* hoạt động khá giống file storage nhưng có những khác biệt then chốt. Dù file storage được bàn trước để dọn đường cho object storage, object storage có thể nói là **quan trọng hơn nhiều** với kiểu data engineering ngày nay; phần sau sẽ tham chiếu tới object storage nhiều lần.

**Cây thư mục.** File storage system tổ chức file thành một cây thư mục. Tham chiếu thư mục của một file có thể trông như sau:

```
/Users/matthewhousley/output.txt
```

Khi tham chiếu file này được chuyển cho hệ điều hành, nó bắt đầu từ thư mục gốc `/`, tìm `Users`, rồi `matthewhousley`, cuối cùng là `output.txt`. Đi từ trái sang, mỗi thư mục nằm trong một thư mục cha, cho tới khi gặp file `output.txt`. Ví dụ này dùng ngữ nghĩa Unix, ngữ nghĩa tham chiếu file trên Windows cũng tương tự. Filesystem lưu mỗi thư mục dưới dạng **metadata về các file và thư mục nó chứa**; metadata này gồm tên của mỗi thực thể, thông tin quyền liên quan, và một pointer tới thực thể thật. Để tìm một file trên đĩa, hệ điều hành xem metadata ở mỗi tầng của cây và lần theo pointer tới thực thể thư mục con kế tiếp, cho tới khi tới chính file đó.

Các thực thể dữ liệu giống file khác không nhất thiết có đủ các đặc tính trên. Ví dụ, *object* trong object storage **chỉ hỗ trợ đặc tính đầu tiên — finite length** — nhưng vẫn cực kỳ hữu ích (bàn ở phần Object storage).

**Khuyến nghị.** Trong trường hợp pipeline buộc phải dùng file storage paradigm, hãy **cẩn thận với state** và cố gắng dùng **ephemeral environment** càng nhiều càng tốt. Ngay cả khi phải xử lý file trên một server có đĩa gắn kèm, hãy dùng **object storage cho storage trung gian giữa các bước xử lý**. Cố gắng chỉ dành việc xử lý file thủ công, cấp thấp cho các bước ingestion một lần hoặc giai đoạn khám phá khi phát triển pipeline.

## Local disk, NAS và cloud filesystem   ^[fundamentals-of-data-engineering#s366-s368]

Ba dạng file storage thường gặp:

| Loại | Đặc điểm chính |
| --- | --- |
| **Local disk storage** | Filesystem do OS quản lý trên partition SSD/HDD (NTFS trên Windows, ext4 trên Linux). Thiết kế để dễ phục hồi khi mất điện lúc ghi (dữ liệu chưa ghi vẫn mất). Thường có read-after-write consistency đầy đủ, locking cho ghi đồng thời; có thể có journaling, snapshot, redundancy, mở rộng nhiều đĩa, mã hóa toàn đĩa, nén |
| **Network-attached storage (NAS)** | Cung cấp filesystem qua mạng; có penalty hiệu năng nhưng được lợi từ storage virtualization: redundancy, kiểm soát tài nguyên chi tiết, gộp nhiều đĩa thành volume lớn, chia sẻ file giữa máy. Cần biết consistency model khi nhiều client cùng truy cập. Thay thế phổ biến là SAN (block-level, không có filesystem abstraction) |
| **Cloud filesystem services** | Filesystem fully managed dùng chung cho nhiều VM/ứng dụng (kể cả ngoài cloud); khác với block storage gắn VM. Ví dụ Amazon EFS: giao thức NFS 4, auto-scale, trả theo dung lượng không cần đặt trước, *local* read-after-write consistency và open-after-close consistency trên toàn filesystem |

**Local disk storage.** Dạng file storage quen thuộc nhất là một filesystem do hệ điều hành quản lý trên một partition đĩa cục bộ, SSD hoặc đĩa từ. New Technology File System (**NTFS**) và **ext4** lần lượt là các filesystem phổ biến trên Windows và Linux. Hệ điều hành lo chi tiết lưu các thực thể thư mục, file và metadata. Filesystem được thiết kế để ghi dữ liệu sao cho dễ phục hồi nếu mất điện giữa lúc ghi, dù mọi dữ liệu chưa được ghi vẫn sẽ mất. Local filesystem nói chung hỗ trợ **read after write consistency** đầy đủ: đọc ngay sau khi ghi sẽ trả về dữ liệu vừa ghi. Hệ điều hành cũng dùng nhiều chiến lược **locking** để quản lý các lần ghi đồng thời vào một file. Local disk filesystem cũng có thể hỗ trợ các tính năng nâng cao như journaling, snapshot, redundancy, mở rộng filesystem qua nhiều đĩa, mã hóa toàn bộ đĩa và nén; RAID được bàn ở phần Block storage.

**Network-attached storage (NAS).** Hệ NAS cung cấp một file storage system cho client qua mạng. NAS là giải pháp thịnh hành cho server, và server khá thường được bán kèm phần cứng giao tiếp NAS chuyên dụng. Dù truy cập filesystem qua mạng có penalty về hiệu năng, storage virtualization cũng mang lại những lợi thế đáng kể: redundancy và độ tin cậy, kiểm soát tài nguyên chi tiết, gộp storage từ nhiều đĩa thành volume ảo lớn, và chia sẻ file giữa nhiều máy. Kỹ sư cần nắm **consistency model** mà giải pháp NAS cung cấp, đặc biệt khi nhiều client có thể cùng truy cập một dữ liệu. Một lựa chọn thay thế phổ biến cho NAS là storage area network (SAN), nhưng SAN cung cấp truy cập ở mức block mà không có filesystem abstraction (bàn ở phần Block storage).

**Cloud filesystem services.** Các dịch vụ này cung cấp một filesystem fully managed để dùng với nhiều cloud VM và ứng dụng, có thể gồm cả client nằm ngoài môi trường cloud. Không nên nhầm cloud filesystem với storage chuẩn gắn vào VM — thường là block storage với filesystem do hệ điều hành của VM quản lý. Cloud filesystem hoạt động khá giống giải pháp NAS, nhưng các chi tiết về mạng, quản lý cluster đĩa, sự cố và cấu hình đều do cloud vendor lo hoàn toàn. Amazon Elastic File System (**EFS**) là một ví dụ cực kỳ phổ biến: storage được cung cấp qua giao thức **NFS 4** (cũng được hệ NAS dùng). EFS tự động scale và tính giá theo dung lượng lưu, không cần đặt trước storage. Dịch vụ cung cấp **local read-after-write consistency** (khi đọc từ chính máy đã thực hiện lần ghi) và **open-after-close consistency** trên toàn filesystem — nói cách khác, khi một ứng dụng đóng một file, các reader sau đó sẽ thấy những thay đổi đã lưu vào file đó.

## Block storage, RAID và SAN   ^[fundamentals-of-data-engineering#s369-s372]

Về cơ bản, *block storage* là loại raw storage do SSD và đĩa từ cung cấp. Trong cloud, **virtualized block storage là chuẩn cho VM**. Các abstraction block storage này cho phép kiểm soát chi tiết kích thước storage, khả năng mở rộng và durability của dữ liệu, vượt hơn những gì đĩa thô cung cấp.

**Block là gì.** Khi bàn SSD và đĩa từ ở trên, sách đã nói rằng với các thiết bị random access này, hệ điều hành có thể seek, đọc và ghi bất kỳ dữ liệu nào trên đĩa. Một *block* là **đơn vị dữ liệu nhỏ nhất có thể đánh địa chỉ** mà đĩa hỗ trợ. Trên đĩa cũ, block thường là 512 byte dữ liệu dùng được; nay phần lớn đĩa hiện hành đã tăng lên **4.096 byte**, khiến việc ghi kém mịn hơn nhưng giảm mạnh overhead quản lý block. Block thường chứa thêm các bit để phát hiện/sửa lỗi và metadata khác.

Block trên đĩa từ được bố trí hình học trên platter vật lý. Hai block trên cùng một track có thể đọc mà không cần di chuyển đầu đọc, còn đọc hai block trên hai track khác nhau thì cần một lần seek. Seek time cũng có thể xảy ra giữa các block trên SSD, nhưng nhỏ không đáng kể so với seek time giữa các track của đĩa từ.

**Ứng dụng của block storage.** Transactional database system nói chung truy cập đĩa ở **mức block** để bố trí dữ liệu cho hiệu năng tối ưu. Với row-oriented database, ban đầu điều này có nghĩa là các dòng dữ liệu được ghi thành luồng liên tục; tình hình phức tạp hơn khi SSD xuất hiện cùng cải thiện về seek time, nhưng transactional database vẫn dựa vào hiệu năng random access cao mà việc truy cập trực tiếp một block storage device mang lại. Block storage cũng vẫn là lựa chọn mặc định cho **boot disk** của hệ điều hành trên cloud VM. Block device được định dạng gần như cách làm trực tiếp trên một đĩa vật lý, nhưng storage thường được ảo hóa (xem Cloud virtualized block storage).

**RAID.** *RAID* là viết tắt của *redundant array of independent disks*. RAID điều khiển đồng thời nhiều đĩa để **tăng durability, tăng hiệu năng và gộp dung lượng** từ nhiều ổ. Một array có thể hiện ra với hệ điều hành như **một block device duy nhất**. Có nhiều scheme encoding và parity, tùy mức cân bằng mong muốn giữa tăng băng thông hiệu dụng và khả năng chịu lỗi cao hơn (chịu được nhiều đĩa hỏng).

**Storage area network (SAN).** Hệ SAN cung cấp các block storage device ảo hóa qua mạng, thường từ một storage pool. SAN abstraction có thể cho phép scale storage chi tiết và tăng hiệu năng, availability và durability. Bạn có thể gặp SAN khi làm việc với hệ thống lưu trữ on-premises; cũng có thể gặp phiên bản cloud của SAN, như phần tiếp theo.

## Cloud virtualized block storage và local instance volumes   ^[fundamentals-of-data-engineering#s373-s374]

**Cloud virtualized block storage** (ví dụ Amazon EBS)

Các giải pháp *cloud virtualized block storage* tương tự SAN nhưng giải phóng kỹ sư khỏi việc xử lý cluster SAN và chi tiết mạng. Sách lấy Amazon Elastic Block Store (**EBS**) làm ví dụ chuẩn; các public cloud khác có dịch vụ tương tự. EBS là storage mặc định cho máy ảo Amazon EC2; các cloud provider khác cũng coi virtualized object storage là thành phần then chốt trong dịch vụ VM của họ.

- **Tier**: EBS có nhiều tier dịch vụ với đặc tính hiệu năng khác nhau. Nói chung, chỉ số hiệu năng của EBS được tính bằng IOPS và throughput (transfer speed). Các tier hiệu năng cao chạy trên SSD, còn storage chạy trên đĩa từ có IOPS thấp hơn nhưng rẻ hơn theo gigabyte.
- **Durability**: EBS volume lưu dữ liệu **tách khỏi host server của instance nhưng cùng zone**, để hỗ trợ hiệu năng cao và latency thấp (Figure 6-5). Nhờ đó EBS volume tồn tại khi EC2 instance tắt, khi host server hỏng, thậm chí khi instance bị xóa. EBS phù hợp cho các ứng dụng như database, nơi durability của dữ liệu là ưu tiên cao. Ngoài ra, EBS replicate toàn bộ dữ liệu tới **ít nhất hai host** riêng biệt, bảo vệ dữ liệu nếu một đĩa hỏng. Tuy nhiên, như Figure 6-5 ghi, EBS volume **không chịu được sự cố của một availability zone**.
- **Snapshot**: storage virtualization của EBS hỗ trợ nhiều tính năng nâng cao. Ví dụ EBS volume cho phép **snapshot point-in-time tức thời** ngay khi ổ đang được dùng. Dù snapshot vẫn cần thời gian để được replicate lên S3, EBS có thể "đóng băng" trạng thái các data block tại lúc chụp snapshot trong khi vẫn cho máy client tiếp tục dùng đĩa. Ngoài ra, các snapshot sau bản full backup đầu tiên là **differential**: chỉ các block thay đổi được ghi lên S3, để giảm chi phí lưu và thời gian backup.
- **Khả năng mở rộng**: tại thời điểm viết sách, một số class EBS volume có thể scale tới **64 TiB, 256.000 IOPS và 4.000 MiB/s**.

**Local instance volumes** (vd. EC2 instance store)

Cloud provider cũng cung cấp các block storage volume **gắn vật lý vào host server** đang chạy máy ảo. Các volume này nói chung rất rẻ (với EC2 instance store của Amazon thì đã gồm trong giá VM), latency thấp và IOPS cao.

Instance store volume (Figure 6-6) về cơ bản hoạt động như một đĩa gắn vật lý vào server trong data center. Một khác biệt then chốt: khi VM tắt hoặc bị xóa, nội dung của đĩa gắn cục bộ **bị mất**, dù sự kiện đó có do người dùng cố ý hay không. Điều này đảm bảo rằng một máy ảo mới không thể đọc nội dung đĩa của một khách hàng khác. Figure 6-6 ghi: instance store volume cho hiệu năng cao và chi phí thấp nhưng không bảo vệ dữ liệu khi đĩa hỏng hay VM tắt.

Đĩa gắn cục bộ không hỗ trợ tính năng ảo hóa nâng cao nào của các dịch vụ storage ảo hóa như EBS. Đĩa gắn cục bộ **không được replicate**, nên một sự cố đĩa vật lý có thể làm mất hoặc hư dữ liệu dù VM host vẫn chạy. Hơn nữa, volume gắn cục bộ **không hỗ trợ snapshot** hay các tính năng backup khác.

Dù có những hạn chế này, đĩa gắn cục bộ cực kỳ hữu ích. Trong nhiều trường hợp, ta dùng đĩa như một **local cache** nên không cần mọi tính năng ảo hóa nâng cao của một dịch vụ như EBS. Ví dụ, giả sử đang chạy AWS EMR trên các EC2 instance: có thể đang chạy một job ephemeral tiêu thụ dữ liệu từ S3, lưu tạm dữ liệu trên distributed filesystem chạy trên các instance, xử lý dữ liệu rồi ghi kết quả về S3. Filesystem của EMR đã có sẵn replication và redundancy và chỉ đóng vai trò cache chứ không phải storage lâu dài. EC2 instance store hoàn toàn phù hợp trong trường hợp này và có thể tăng hiệu năng vì dữ liệu được đọc và xử lý cục bộ mà không phải đi qua mạng (Figure 6-7: instance store volume có thể dùng làm processing cache trong một Hadoop cluster ephemeral).

Tác giả khuyên kỹ sư nghĩ về storage gắn cục bộ theo **kịch bản xấu nhất**: hậu quả của việc hỏng đĩa cục bộ là gì? Của việc vô tình tắt VM hay cluster? Của một sự cố cloud ở cấp zone hoặc region? Nếu không kịch bản nào trong số đó gây hậu quả thảm khốc khi dữ liệu trên volume gắn cục bộ bị mất, local storage có thể là lựa chọn hiệu quả về chi phí và hiệu năng. Ngoài ra, các chiến lược giảm thiểu đơn giản (backup checkpoint định kỳ lên S3) có thể ngăn mất dữ liệu.

## Object storage   ^[fundamentals-of-data-engineering#s375-s376]

*Object storage* chứa các *object* đủ mọi hình dạng và kích thước (Figure 6-8). Thuật ngữ *object storage* có phần gây nhầm lẫn vì chữ *object* có nhiều nghĩa trong khoa học máy tính; ở đây nó chỉ một cấu trúc chuyên biệt giống file — có thể là bất kỳ loại file nào: TXT, CSV, JSON, ảnh, video hoặc audio. Figure 6-8 ghi rằng object storage chứa object immutable đủ mọi kích cỡ; khác file trên đĩa cục bộ, object không thể sửa tại chỗ.

**Tầm quan trọng.** Object store ngày càng quan trọng và phổ biến cùng với sự lên ngôi của big data và cloud. **Amazon S3, Azure Blob Storage và Google Cloud Storage (GCS)** là các object store được dùng rộng rãi. Ngoài ra, nhiều cloud data warehouse (và ngày càng nhiều database) dùng object storage làm storage layer, và cloud data lake nói chung nằm trên object store.

Dù nhiều hệ object storage on-premises có thể cài trên server cluster, sách tập trung chủ yếu vào cloud object store fully managed. Từ góc độ vận hành, một trong những đặc tính hấp dẫn nhất của cloud object storage là **dễ quản lý và dễ dùng**. Có thể nói object storage là một trong những dịch vụ **"serverless" đầu tiên**: kỹ sư không cần quan tâm tới đặc tính của server cluster hay đĩa bên dưới.

**Bản chất: key-value store cho object immutable.** Trong object store, ta mất phần lớn sự linh hoạt khi ghi mà file storage trên đĩa cục bộ mang lại. Object **không hỗ trợ random write hay append**; thay vào đó, chúng được ghi một lần dưới dạng một luồng byte. Sau lần ghi đầu tiên, object trở thành immutable. Muốn thay đổi dữ liệu trong một object hoặc nối thêm dữ liệu vào nó, phải **ghi lại toàn bộ object**. Object store nói chung hỗ trợ random read qua **range request**, nhưng các lookup này có thể chậm hơn nhiều so với random read trên dữ liệu lưu ở SSD.

**"Less is more".** Với một software developer quen dùng file storage cục bộ truy cập ngẫu nhiên, các đặc tính của object có vẻ là ràng buộc, nhưng ít hơn lại là nhiều hơn: object store **không cần hỗ trợ lock hay đồng bộ thay đổi**, nhờ vậy có thể lưu dữ liệu trên những cluster đĩa khổng lồ. Object store hỗ trợ ghi và đọc stream song song cực kỳ hiệu quả trên nhiều đĩa, và sự song song này được **ẩn khỏi kỹ sư** — họ chỉ cần làm việc với stream thay vì giao tiếp với từng đĩa. Trong môi trường cloud, tốc độ ghi scale theo số stream đang ghi, tới giới hạn quota do vendor đặt. Băng thông đọc có thể scale theo số request song song, số máy ảo dùng để đọc dữ liệu và số CPU core. Những đặc tính này khiến object storage lý tưởng cho việc serve web traffic khối lượng lớn hoặc cung cấp dữ liệu cho các distributed query engine song song cao.

**Durability và availability.** Cloud object store điển hình lưu dữ liệu ở **nhiều availability zone**, giảm mạnh khả năng storage bị offline hoàn toàn hoặc mất theo cách không khôi phục được. Durability và availability này đã được tính vào giá; cloud storage vendor cung cấp các storage class khác với giá chiết khấu để đổi lấy durability hoặc availability thấp hơn (bàn ở phần Storage classes).

**Separation of compute and storage.** Cloud object storage là thành phần then chốt trong việc **tách compute khỏi storage**, cho phép kỹ sư xử lý dữ liệu bằng các **ephemeral cluster** và scale các cluster này lên xuống theo nhu cầu. Đây là yếu tố then chốt giúp big data tiếp cận được các tổ chức nhỏ, những nơi không đủ tiền sở hữu phần cứng cho các data job chỉ thỉnh thoảng mới chạy. Một số công ty công nghệ lớn sẽ tiếp tục chạy các Hadoop cluster cố định trên phần cứng của họ; dù vậy, xu hướng chung là hầu hết tổ chức sẽ chuyển xử lý dữ liệu lên cloud, dùng object store làm storage và serving layer thiết yếu trong khi xử lý dữ liệu trên ephemeral cluster.

**Dung lượng gần như vô hạn.** Trong object storage, dung lượng khả dụng cũng có khả năng mở rộng rất cao — đặc tính lý tưởng cho hệ big data. Dung lượng bị ràng buộc bởi số đĩa mà storage provider sở hữu, nhưng các provider này quản lý hàng exabyte dữ liệu. Trong môi trường cloud, dung lượng khả dụng gần như vô hạn; trên thực tế, giới hạn chính với khách hàng public cloud là **ngân sách**. Về mặt thực tiễn, kỹ sư có thể nhanh chóng lưu lượng dữ liệu khổng lồ cho dự án mà không phải lập kế hoạch trước hàng tháng cho server và đĩa cần thiết.

**Ứng dụng trong data engineering**

- **Batch lớn và OLAP.** Từ góc độ data engineering, object store cho hiệu năng tuyệt vời với batch read và batch write khối lớn, khớp tốt với use case của các hệ OLAP khổng lồ. Một mẩu "truyền thuyết" data engineering nói object store không hợp cho update, nhưng điều này **chỉ đúng một phần**. Object store kém phù hợp với workload transactional có nhiều update nhỏ mỗi giây — các use case này được phục vụ tốt hơn nhiều bởi transactional database hoặc block storage system. Object store hoạt động tốt với tần suất update thấp, khi mỗi thao tác update một khối dữ liệu lớn.
- **Gold standard cho data lake.** Object store giờ là chuẩn vàng của storage cho data lake. Thời đầu của data lake, *write once, read many* (WORM) là chuẩn vận hành, nhưng điều đó liên quan tới độ phức tạp của việc quản lý version dữ liệu và file nhiều hơn là giới hạn của HDFS và object store. Từ đó, các hệ thống như **Apache Hudi và Delta Lake** đã xuất hiện để quản lý độ phức tạp này, và các quy định về quyền riêng tư như **GDPR và CCPA** đã khiến khả năng xóa và update trở thành bắt buộc. Quản lý update cho object storage là **ý tưởng trung tâm đằng sau khái niệm data lakehouse** (đã giới thiệu ở Chương 3).
- **Dữ liệu unstructured.** Ngoài các ứng dụng dữ liệu structured này, object storage là kho lý tưởng cho dữ liệu unstructured ở mọi định dạng. Object storage có thể chứa bất kỳ dữ liệu nhị phân nào, không ràng buộc về kiểu hay cấu trúc, và thường giữ vai trò trong ML pipeline cho text, ảnh, video và audio thô.

## Object lookup   ^[fundamentals-of-data-engineering#s377]

Như đã nói, object store là key-value store. Với kỹ sư, điều này có nghĩa gì? Điều then chốt cần hiểu là, khác với file store, **object store không dùng cây thư mục để tìm object**. Object store dùng một container logic cấp cao nhất (**bucket** trong S3 và GCS) và tham chiếu object bằng **key**. Một ví dụ đơn giản trong S3:

```
S3://oreilly-data-engineering-book/data-example.json
```

Trong trường hợp này, `S3://oreilly-data-engineering-book/` là tên bucket, còn `dataexample.json` (theo cách viết của sách) là key trỏ tới một object cụ thể. Tên bucket S3 phải **duy nhất trên toàn AWS**; key là duy nhất **trong một bucket**.

Dù cloud object store có vẻ hỗ trợ ngữ nghĩa cây thư mục, **không có hierarchy thư mục thật** nào tồn tại. Ta có thể lưu một object với đường dẫn đầy đủ như sau:

```
S3://oreilly-data-engineering-book/project-data/11/23/2021/data.txt
```

Bề ngoài, nó trông giống các thư mục con trong một hệ thư mục file thông thường: `project-data`, `11`, `23` và `2021`. Nhiều giao diện cloud console cho phép người dùng xem các object bên trong một "thư mục", và các công cụ dòng lệnh cloud thường hỗ trợ các lệnh kiểu Unix như `ls` bên trong một "thư mục" của object store. Nhưng phía sau, hệ thống object **không duyệt cây thư mục** để tới object; nó chỉ thấy một key (`project-data/11/23/2021/data.txt`) tình cờ khớp với ngữ nghĩa thư mục.

Đây có vẻ là chi tiết kỹ thuật nhỏ, nhưng kỹ sư cần hiểu rằng một số thao tác ở "cấp thư mục" **tốn kém** trong object store. Để chạy `aws ls S3://oreilly-data-engineering-book/projectdata/11/`, object store phải lọc các key theo prefix `project-data/11/`. Nếu bucket chứa hàng triệu object, thao tác này có thể mất khá nhiều thời gian, dù "thư mục con" đó chỉ chứa vài object.

## Object consistency và versioning   ^[fundamentals-of-data-engineering#s378]

**Consistency.** Như một quy tắc chung, object store không hỗ trợ update tại chỗ hay append. Để update một object, ta ghi một object mới dưới cùng key. Khi dùng update trong các quy trình dữ liệu, data engineer phải nắm **consistency model** của object store đang dùng. Object store có thể eventually consistent hoặc strongly consistent. Ví dụ, cho tới gần đây, S3 là *eventually consistent*: sau khi một phiên bản mới của object được ghi dưới cùng key, object store đôi khi vẫn có thể trả về phiên bản cũ. Phần *eventual* của *eventual consistency* nghĩa là sau khi đủ thời gian trôi qua, storage cluster đạt tới trạng thái chỉ trả về phiên bản mới nhất của object. Điều này trái với mô hình *strong consistency* mà ta kỳ vọng ở đĩa cục bộ gắn vào server: đọc sau khi ghi sẽ trả về dữ liệu vừa ghi gần nhất.

**Áp strong consistency lên object store.** Có thể mong muốn áp strong consistency lên một object store vì nhiều lý do, và có những phương pháp chuẩn để làm điều này. Một cách là thêm một **database strongly consistent** (vd. PostgreSQL) vào hệ thống. Khi đó, việc ghi một object thành quy trình hai bước:

1. Ghi object.
2. Ghi metadata trả về cho phiên bản object đó vào database strongly consistent.

Metadata phiên bản (một hash của object hoặc timestamp của object) kết hợp với key có thể định danh duy nhất một phiên bản object. Để đọc một object, reader làm các bước sau:

1. Lấy metadata object mới nhất từ database strongly consistent.
2. Query metadata của object bằng key; đọc dữ liệu object nếu nó khớp với metadata lấy từ database nhất quán.
3. Nếu metadata không khớp, lặp lại bước 2 cho tới khi phiên bản mới nhất của object được trả về.

Một triển khai thực tế có những ngoại lệ và edge case cần cân nhắc, chẳng hạn khi object bị ghi lại giữa lúc đang query. Các bước này có thể được quản lý phía sau một API, để reader thấy một object store strongly consistent với cái giá là **latency truy cập object cao hơn**.

**Versioning.** Object versioning liên quan chặt chẽ tới object consistency. Khi ghi lại một object dưới một key đã có, về bản chất ta đang ghi một object hoàn toàn mới, đặt tham chiếu từ key hiện có tới object đó, và xóa các tham chiếu tới object cũ. Cập nhật mọi tham chiếu trên cluster cần thời gian — vì vậy có khả năng **stale read**. Cuối cùng, garbage collector của storage cluster giải phóng không gian dành cho dữ liệu không còn được tham chiếu, tái sử dụng dung lượng đĩa cho object mới.

Khi bật object versioning, ta thêm metadata vào object để chỉ định một version. Trong khi tham chiếu key mặc định được cập nhật để trỏ tới object mới, ta **giữ lại các pointer khác tới các phiên bản trước**. Ta cũng duy trì một **version list** để client có thể lấy danh sách mọi phiên bản object rồi kéo về một phiên bản cụ thể. Vì các phiên bản cũ vẫn được tham chiếu, garbage collector không dọn chúng.

Nếu tham chiếu một object kèm version, vấn đề consistency của một số hệ object storage **biến mất**: key và metadata version cùng nhau tạo thành tham chiếu duy nhất tới một data object cụ thể, immutable. Dùng cặp này ta luôn nhận lại cùng một object, miễn là chưa xóa nó. Vấn đề consistency vẫn tồn tại khi client yêu cầu phiên bản "default" hoặc "latest" của object.

**Chi phí của versioning.** Overhead chính mà kỹ sư cần cân nhắc với object versioning là **chi phí lưu trữ**. Các phiên bản lịch sử của object thường có chi phí lưu như phiên bản hiện tại. Chi phí version có thể gần như không đáng kể hoặc đắt một cách thảm họa, tùy nhiều yếu tố: kích thước dữ liệu là một vấn đề, tần suất update cũng vậy — càng nhiều phiên bản object thì kích thước dữ liệu càng lớn đáng kể. Lưu ý rằng đây là versioning kiểu "brute-force": các hệ object storage nói chung lưu **toàn bộ dữ liệu object cho mỗi phiên bản**, không phải snapshot differential.

**Lifecycle policy.** Kỹ sư cũng có thể triển khai storage lifecycle policy. Lifecycle policy cho phép **tự động xóa các phiên bản object cũ** khi thỏa điều kiện nhất định (vd. khi một phiên bản đạt tới một độ tuổi nhất định hoặc đã có nhiều phiên bản mới hơn). Cloud vendor cũng cung cấp nhiều tier dữ liệu archival với giá chiết khấu mạnh, và quá trình đưa vào archival có thể được quản lý bằng lifecycle policy.

## Storage classes, tiers và object store–backed filesystems   ^[fundamentals-of-data-engineering#s379-s380]

**Storage classes và tiers.** Cloud vendor giờ cung cấp các storage class chiết khấu giá lưu trữ để đổi lấy *reduced access* (truy cập giảm) hoặc durability giảm. Sách dùng chữ *reduced access* vì nhiều tier trong số này vẫn giữ dữ liệu ở trạng thái available cao, nhưng với chi phí truy xuất cao để đổi lấy chi phí lưu thấp hơn. Sách lấy ví dụ S3 vì Amazon là chuẩn tham chiếu cho dịch vụ cloud:

| Class | Đặc điểm |
| --- | --- |
| S3 Standard-Infrequent Access | Giảm phí lưu tháng, tăng phí truy xuất |
| S3 One Zone-Infrequent Access | Chỉ một zone; availability dự kiến giảm từ 99,9% xuống 99,5%; mất dữ liệu nếu zone bị phá hủy |
| S3 Glacier | Archival; giảm mạnh chi phí lưu, phí truy xuất cao, tùy chọn tốc độ từ phút tới giờ |
| S3 Glacier Deep Archive | Từ $1/TB/tháng; restore mất 12 giờ; dành cho dữ liệu lưu 7–10 năm, truy cập 1–2 lần/năm |

Chi tiết hơn: S3 Standard-Infrequent Access chiết khấu chi phí lưu hằng tháng để đổi lấy chi phí truy xuất dữ liệu tăng (phần "A Brief Detour on Cloud Economics" của sách bàn lý thuyết về kinh tế học của các tier cloud storage). Amazon S3 One Zone-Infrequent Access chỉ replicate trong **một zone**; availability dự kiến giảm từ 99,9% xuống 99,5% để tính tới khả năng một zone gặp sự cố. Amazon vẫn tuyên bố durability dữ liệu cực cao, kèm lưu ý rằng dữ liệu sẽ mất nếu một availability zone bị phá hủy. Xuống thấp hơn trong các tier reduced access là các tier archival trong **S3 Glacier**, hứa hẹn giảm mạnh chi phí lưu dài hạn để đổi lấy chi phí truy cập cao hơn nhiều; người dùng có nhiều tùy chọn tốc độ truy xuất, từ vài phút tới vài giờ, truy cập nhanh hơn thì phí cao hơn. Ví dụ, tại thời điểm viết sách, **S3 Glacier Deep Archive** chiết khấu chi phí lưu còn sâu hơn nữa: Amazon quảng cáo chi phí lưu bắt đầu từ **$1 mỗi terabyte mỗi tháng**; đổi lại, việc khôi phục dữ liệu mất **12 giờ**. Class này được thiết kế cho dữ liệu sẽ lưu **7–10 năm** và chỉ được truy cập **một tới hai lần mỗi năm**.

Hãy nắm rõ cách định dùng archival storage: đưa dữ liệu vào thì dễ nhưng truy cập lại thường **tốn kém**, đặc biệt nếu cần dữ liệu thường xuyên hơn dự kiến. Chương 4 bàn kỹ hơn về kinh tế học của archival storage.

**Object store–backed filesystems.** Các giải pháp đồng bộ object store ngày càng phổ biến. Các công cụ như **s3fs** và **Amazon S3 File Gateway** cho phép người dùng mount một bucket S3 như storage cục bộ. Người dùng các công cụ này cần nắm đặc tính ghi vào filesystem và cách chúng tương tác với đặc tính và giá của object storage. Ví dụ, File Gateway xử lý thay đổi trên file khá hiệu quả bằng cách gộp các phần của object thành một object mới, dùng các khả năng nâng cao của S3. Tuy nhiên, việc ghi transactional tốc độ cao sẽ **vượt quá khả năng update** của một object store. Mount object storage như filesystem cục bộ hoạt động tốt với các file **ít được cập nhật**.

## Cache và memory-based storage systems   ^[fundamentals-of-data-engineering#s381-s383]

Như đã bàn trong phần Raw ingredients, RAM có latency và tốc độ truyền tuyệt vời. Tuy nhiên, RAM truyền thống cực kỳ dễ mất dữ liệu vì một sự cố mất điện kéo dài dù chỉ một giây cũng có thể xóa sạch dữ liệu. Các storage system dựa trên RAM nói chung tập trung vào **ứng dụng caching**, trình bày dữ liệu để truy cập nhanh với băng thông cao. Nhìn chung, dữ liệu nên được ghi xuống một medium bền hơn nếu cần lưu giữ. Các hệ cache siêu nhanh này hữu ích khi data engineer cần serve dữ liệu với latency truy xuất cực thấp.

**Ví dụ: Memcached và lightweight object caching.** *Memcached* là một key-value store được thiết kế để cache kết quả query database, response của API call, v.v. Memcached dùng cấu trúc dữ liệu đơn giản, hỗ trợ kiểu string hoặc integer. Memcached có thể trả kết quả với latency rất thấp đồng thời **giảm tải cho hệ thống backend**.

**Ví dụ: Redis, memory caching với persistence tùy chọn.** Giống Memcached, *Redis* là một key-value store, nhưng hỗ trợ các kiểu dữ liệu phức tạp hơn một chút (như list hoặc set). Redis cũng có sẵn nhiều cơ chế persistence, gồm **snapshotting và journaling**. Với cấu hình điển hình, Redis ghi dữ liệu khoảng **mỗi hai giây**. Vì vậy Redis phù hợp cho các ứng dụng hiệu năng cực cao nhưng có thể chấp nhận mất một lượng nhỏ dữ liệu.

## Hadoop Distributed File System (HDFS)   ^[fundamentals-of-data-engineering#s384-s385]

Trong quá khứ gần, "Hadoop" gần như đồng nghĩa với "big data". Hadoop Distributed File System dựa trên **Google File System (GFS)** và ban đầu được thiết kế để xử lý dữ liệu theo mô hình lập trình **MapReduce**. Hadoop giống object storage nhưng có một khác biệt then chốt: **Hadoop kết hợp compute và storage trên cùng các node**, trong khi object store thường chỉ hỗ trợ hạn chế việc xử lý nội bộ.

**Block, NameNode và replication.** Hadoop chia file lớn thành các *block* — những khối dữ liệu nhỏ hơn vài trăm megabyte. Filesystem được quản lý bởi *NameNode*, thành phần duy trì thư mục, metadata của file và một catalog chi tiết mô tả vị trí các file block trong cluster. Trong cấu hình điển hình, mỗi block dữ liệu được replicate tới **ba node**, tăng cả durability lẫn availability của dữ liệu. Nếu một đĩa hoặc node hỏng, replication factor của một số file block sẽ rơi xuống dưới 3; NameNode sẽ ra lệnh cho các node khác replicate các block này để chúng đạt lại đúng replication factor. Vì vậy xác suất mất dữ liệu rất thấp, trừ khi có một *correlated failure* (sự cố tương quan — vd. một thiên thạch rơi trúng data center).

Hadoop không đơn thuần là một storage system: nó kết hợp tài nguyên compute với các storage node để cho phép **xử lý dữ liệu tại chỗ**. Ban đầu điều này được thực hiện bằng mô hình lập trình MapReduce (bàn ở Chương 8).

**"Hadoop is dead. Long live Hadoop!"** Người ta hay tuyên bố Hadoop đã chết; điều này **chỉ đúng một phần**. Hadoop không còn là công nghệ nóng hổi, tiên phong nữa. Nhiều công cụ trong hệ sinh thái Hadoop như **Apache Pig** giờ chỉ còn "thở oxy" và chủ yếu dùng để chạy legacy job. Mô hình lập trình MapReduce thuần đã bị bỏ lại phía sau. Nhưng **HDFS vẫn được dùng rộng rãi** trong nhiều ứng dụng và tổ chức.

Hadoop vẫn xuất hiện trong nhiều hệ thống legacy. Nhiều tổ chức đã áp dụng Hadoop vào đỉnh cao của cơn sốt big data và chưa có kế hoạch ngay để chuyển sang công nghệ mới hơn. Đây là lựa chọn tốt cho các công ty chạy Hadoop cluster khổng lồ (hàng nghìn node) và có nguồn lực để duy trì hiệu quả hệ thống on-premises. Các công ty nhỏ hơn có thể muốn cân nhắc lại chi phí overhead và giới hạn scale của việc chạy một Hadoop cluster nhỏ so với chuyển sang giải pháp cloud.

Ngoài ra, HDFS là thành phần then chốt của nhiều big data engine hiện nay, như **Amazon EMR**. Thực tế, **Apache Spark vẫn thường chạy trên HDFS cluster** (bàn chi tiết hơn ở phần "Separation of Compute from Storage" của sách).

## Streaming storage   ^[fundamentals-of-data-engineering#s386]

Dữ liệu streaming có yêu cầu lưu trữ khác với dữ liệu không streaming. Với **message queue**, dữ liệu được lưu mang tính tạm thời và được kỳ vọng sẽ biến mất sau một khoảng thời gian nhất định. Tuy nhiên, các framework streaming phân tán, có khả năng mở rộng như **Apache Kafka** giờ cho phép lưu giữ dữ liệu streaming trong thời gian cực dài. Kafka hỗ trợ **retention vô thời hạn** bằng cách đẩy các message cũ, ít được truy cập xuống object storage. Các đối thủ của Kafka (gồm **Amazon Kinesis, Apache Pulsar và Google Cloud Pub/Sub**) cũng hỗ trợ retention dữ liệu dài.

**Replay.** Liên quan chặt chẽ tới retention trong các hệ thống này là khái niệm replay. *Replay* cho phép một hệ thống streaming trả về một khoảng dữ liệu lịch sử đã lưu. Replay là **cơ chế truy xuất dữ liệu chuẩn** của các streaming storage system. Replay có thể được dùng để chạy batch query trên một khoảng thời gian hoặc để reprocess dữ liệu trong một streaming pipeline. Chương 7 bàn replay sâu hơn.

**Storage engine cho real-time analytics.** Các storage engine khác đã xuất hiện cho ứng dụng real-time analytics. Theo một nghĩa nào đó, transactional database là những **real-time query engine đầu tiên**: dữ liệu hiển thị cho query ngay khi được ghi. Tuy nhiên, các database này có những giới hạn nổi tiếng về scale và locking, đặc biệt với các analytics query chạy trên khối lượng dữ liệu lớn. Dù các phiên bản có khả năng mở rộng của row-oriented transactional database đã vượt qua một số giới hạn này, chúng vẫn chưa thực sự được tối ưu cho analytics ở quy mô lớn.

## Indexes, partitioning và clustering   ^[fundamentals-of-data-engineering#s387-s389]

**Index.** Index cung cấp một **bản đồ của bảng theo các field cụ thể** và cho phép lookup từng bản ghi cực nhanh. Không có index, database sẽ phải scan toàn bộ bảng để tìm các bản ghi thỏa một điều kiện `WHERE`. Trong hầu hết RDBMS, index được dùng cho primary key của bảng (cho phép định danh duy nhất từng dòng) và foreign key (cho phép join với bảng khác). Index cũng có thể áp lên các cột khác để phục vụ nhu cầu của ứng dụng cụ thể. Nhờ index, một RDBMS có thể lookup và update **hàng nghìn dòng mỗi giây**.

Sách không đi sâu vào bản ghi của transactional database — đã có rất nhiều tài liệu kỹ thuật về chủ đề này. Thay vào đó, sách quan tâm tới **sự tiến hóa rời xa index** trong các storage system hướng analytics, và một số phát triển mới về index cho use case analytics.

**Sự tiến hóa từ row sang column.** Data warehouse thời đầu thường được xây trên cùng loại RDBMS dùng cho ứng dụng transactional. Sự phổ biến ngày càng tăng của hệ **MPP** đánh dấu bước chuyển sang xử lý song song, cải thiện đáng kể hiệu năng scan trên lượng dữ liệu lớn cho mục đích analytics. Tuy nhiên, các MPP row-oriented này vẫn dùng index để hỗ trợ join và kiểm tra điều kiện.

Phần Raw ingredients đã bàn columnar serialization. *Columnar serialization* cho phép database **chỉ scan các cột cần cho một query cụ thể**, đôi khi giảm mạnh lượng dữ liệu đọc từ đĩa. Ngoài ra, sắp xếp dữ liệu theo cột sẽ **xếp các giá trị giống nhau cạnh nhau**, cho tỉ lệ nén cao với overhead nén tối thiểu. Điều này cho phép scan dữ liệu nhanh hơn từ đĩa và qua mạng.

Columnar database hoạt động kém cho use case transactional — tức khi cố lookup một lượng lớn dòng riêng lẻ một cách bất đồng bộ. Nhưng chúng hoạt động cực tốt khi cần scan lượng dữ liệu lớn — vd. cho transformation dữ liệu phức tạp, aggregation, tính toán thống kê, hoặc đánh giá điều kiện phức tạp trên dataset lớn.

Trước đây, columnar database join kém, nên lời khuyên cho data engineer là **denormalize** dữ liệu, dùng wide schema, array và nested data bất cứ khi nào có thể. Hiệu năng join của columnar database đã cải thiện đáng kể trong những năm gần đây, nên dù denormalization vẫn có thể có lợi thế về hiệu năng, nó **không còn là điều bắt buộc**. Normalization và denormalization được bàn thêm ở Chương 8.

**Từ index sang partition và clustering.** Dù columnar database cho tốc độ scan nhanh, vẫn nên giảm lượng dữ liệu phải scan càng nhiều càng tốt. Ngoài việc chỉ scan dữ liệu trong các cột liên quan tới query, ta có thể **partition** một bảng thành nhiều subtable bằng cách chia nó theo một field. Trong use case analytics và data science, scan trên một khoảng thời gian là rất phổ biến, nên **partition theo ngày và giờ cực kỳ phổ biến**. Columnar database nói chung cũng hỗ trợ nhiều scheme partition khác.

*Cluster* cho phép tổ chức dữ liệu mịn hơn **bên trong partition**. Một clustering scheme áp trong columnar database sắp xếp dữ liệu theo một hoặc vài field, **colocate các giá trị giống nhau**. Điều này cải thiện hiệu năng cho việc filter, sort và join theo các giá trị đó.

## Ví dụ: Snowflake micro-partitioning   ^[fundamentals-of-data-engineering#s390]

Sách nhắc tới Snowflake micro-partitioning vì đây là ví dụ tốt về các phát triển gần đây và sự tiến hóa trong cách tiếp cận columnar storage.

**Micro-partition** là tập các dòng có kích thước **50 tới 500 megabyte** khi chưa nén. Snowflake dùng một cách tiếp cận **theo thuật toán**, cố gắng cluster các dòng tương tự lại với nhau. Điều này trái với cách tiếp cận "ngây thơ" truyền thống là partition theo một field được chỉ định duy nhất, như ngày. Cụ thể, Snowflake tìm các giá trị **lặp lại trong một field trên nhiều dòng**. Điều này cho phép **pruning** query mạnh tay dựa trên predicate. Ví dụ, một mệnh đề `WHERE` có thể quy định như sau (bản clip mất khoảng trắng):

```
WHEREcreated_date='2022-01-02'
```

Trong query như vậy, Snowflake loại bỏ mọi micro-partition không chứa ngày này, thực chất là "tỉa" (prune) phần dữ liệu đó. Snowflake cũng cho phép các micro-partition **chồng lấn nhau**, có thể partition theo nhiều field có tần suất lặp đáng kể.

Pruning hiệu quả được hỗ trợ bởi **metadata database** của Snowflake, nơi lưu mô tả của từng micro-partition, gồm số dòng và khoảng giá trị của các field. Ở mỗi stage của query, Snowflake phân tích các micro-partition để xác định những partition nào cần scan. Snowflake dùng thuật ngữ *hybrid columnar storage*, một phần để chỉ việc các bảng của nó được chia thành những nhóm dòng nhỏ dù storage về cơ bản là columnar (nguồn được sách trích: bài SIGMOD '16 "The Snowflake Elastic Data Warehouse" của Benoit Dageville). Metadata database đóng vai trò **tương tự một index** trong relational database truyền thống.

## Liên kết
- [[#Raw ingredients: tổng quan]] **DETAILS** → [[#Vai trò của storage trong lifecycle]] — triển khai tầng đầu của mô hình ba tầng
- [[#Magnetic disk drive (HDD)]] **CONTRASTS_WITH** → [[#Solid-state drive (SSD)]] — giá/GB thấp vs latency, IOPS cao
- [[#Random access memory (RAM)]] **CONTRASTS_WITH** → [[#Solid-state drive (SSD)]] — volatile, nhanh ~1.000× nhưng đắt hơn
- [[#Networking và CPU]] **EXPLAINS** → [[#Magnetic disk drive (HDD)]] — song song hóa nhiều đĩa qua mạng bù cho transfer speed thấp
- [[#Caching và cache hierarchy]] **USES** → [[#Random access memory (RAM)]] — các tầng cache được ghép từ CPU cache, RAM, SSD, HDD, object storage
- [[#Eventual vs strong consistency]] **PREREQUISITE_OF** → [[#Object consistency và versioning]] — mô hình consistency áp vào object store
- [[#File storage]] **CONTRASTS_WITH** → [[#Object storage]] — object chỉ có finite length, không append/random write
- [[#Local disk, NAS và cloud filesystem]] **EXAMPLE_OF** → [[#File storage]] — ba dạng triển khai file storage
- [[#Cloud virtualized block storage và local instance volumes]] **DETAILS** → [[#Block storage, RAID và SAN]] — phiên bản cloud của block storage
- [[#Object lookup]] **DETAILS** → [[#Object storage]] — cơ chế bucket + key
- [[#Storage classes, tiers và object store–backed filesystems]] **DETAILS** → [[#Object storage]] — các class giá và cách mount
- [[#Cache và memory-based storage systems]] **USES** → [[#Random access memory (RAM)]] — hệ thống cache dựa trên RAM
- [[#Hadoop Distributed File System (HDFS)]] **CONTRASTS_WITH** → [[#Object storage]] — colocate compute với storage
- [[#Indexes, partitioning và clustering]] **USES** → [[#Serialization và compression]] — columnar serialization làm nền cho analytics storage
- [[#Ví dụ: Snowflake micro-partitioning]] **EXAMPLE_OF** → [[#Indexes, partitioning và clustering]] — partition/cluster theo thuật toán, metadata thay index

## Key Takeaways
- Biết use case và cách truy xuất dữ liệu là bước đầu chọn storage; mọi storage nên đặt vào một cache hierarchy với trade-off latency/bandwidth/giá.
- HDD rẻ nhưng bị vật lý giới hạn; song song hóa qua mạng (object storage) bù lại. SSD là chuẩn OLTP; RAM nhanh nhưng volatile và đắt.
- Hệ phân tán buộc chọn eventual vs strong consistency — ở tầng công nghệ, cấu hình và từng query.
- Object storage (key-value, immutable, không có thư mục thật) là storage trung tâm của data engineering hiện đại; chú ý consistency, chi phí versioning, storage class và lifecycle policy.
- Analytics storage chuyển từ index sang columnar + partition + cluster; Snowflake micro-partitioning là ví dụ pruning dựa trên metadata.

## Liên quan
- [[storage-abstractions-and-trends]] — phần còn lại của Chương 6: abstraction, separation of compute/storage, lifecycle, undercurrents
- [[source-systems-main-ideas]] — Chương 5 bàn về storage phía source system và ACID mà chương này tham chiếu
- [[serialization-compression-network]] — Appendix A/B đào sâu serialization, compression và cloud networking được dời từ chương này
- [[choosing-data-technologies]] — kinh tế học cloud và archival storage ở Chương 4 được tham chiếu
- [[ingestion-considerations]] — replay của streaming storage được bàn kỹ ở Chương 7

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 6
