---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s505-s525]
updated: 2026-12-02
---

# Query: cách hoạt động, tối ưu hiệu năng và query trên dữ liệu streaming

Chương 8 mở đầu bằng query: query là gì (DDL/DML/DCL/TCL), vòng đời của một câu SQL trong database, vai trò của query optimizer, các kỹ thuật cải thiện hiệu năng (join, explain plan, pruning, commit, vacuum, cache) và các pattern query trên stream (fast follower, Kappa, window, watermark, join stream). Đây là nền tảng trước khi bàn data modeling và transformation.

## Phạm vi chương 8 và quy ước thuật ngữ   ^[fundamentals-of-data-engineering#s505-s506]

Tới đây, các stage của data engineering lifecycle chủ yếu là chuyển dữ liệu từ nơi này sang nơi khác hoặc lưu trữ nó. Chương 8 bàn cách **làm cho dữ liệu hữu ích**: hiểu query, data modeling và transformation (Figure 8-1 của sách: transformation giúp tạo giá trị từ dữ liệu) cho ta công cụ biến "nguyên liệu" dữ liệu thô thành thứ mà stakeholder downstream dùng được. Thứ tự trình bày của chương:

1. **Query** và các pattern quan trọng nằm bên dưới.
2. **Data modeling**: các pattern chính để đưa business logic vào dữ liệu.
3. **Transformation**: lấy logic của data model và kết quả của query, biến chúng thành thứ dễ dùng hơn cho downstream.
4. Những người data engineer làm việc cùng và các undercurrent liên quan tới chương này.

Có nhiều kỹ thuật để query, model và transform dữ liệu trong cả database SQL lẫn NoSQL. Phần này tập trung vào query trên **hệ OLAP** như data warehouse hay data lake. Dù có nhiều ngôn ngữ query, phần lớn chương dùng **SQL** vì đây là ngôn ngữ query phổ biến và phổ quát nhất; đa số khái niệm về OLAP database và SQL chuyển được sang các loại database và ngôn ngữ query khác. Sách giả định người đọc đã hiểu SQL và các khái niệm liên quan như primary key, foreign key; nếu chưa quen thì có vô số tài liệu để bắt đầu.

**Quy ước thuật ngữ.** Để tiện, chương dùng chữ *database* làm cách gọi tắt cho **một query engine cùng storage mà nó query**: có thể là một cloud data warehouse, hoặc Apache Spark query dữ liệu lưu trên S3. Sách giả định database có một storage engine tổ chức dữ liệu bên dưới. Quy ước này mở rộng sang cả query dựa trên file (nạp một file CSV vào Python notebook) và query trên các định dạng file như Parquet.

Chương cũng chủ yếu bàn query, pattern modeling và transformation cho **dữ liệu structured và semistructured** — loại data engineer dùng thường xuyên — nhưng nhiều thực hành áp dụng được cho dữ liệu unstructured như ảnh, video và văn bản thô.

Trước khi vào modeling và transform, chương xem xét query: chúng là gì, hoạt động ra sao, những điều cần cân nhắc để cải thiện hiệu năng query, và query trên dữ liệu streaming.

## Query là gì và các nhóm lệnh SQL   ^[fundamentals-of-data-engineering#s507-s511]

Query là phần nền tảng của data engineering, data science và phân tích. Trước khi học các pattern và công nghệ cho transformation, cần hiểu query là gì, chúng chạy thế nào trên các loại dữ liệu, và các kỹ thuật cải thiện hiệu năng. Phần này chủ yếu bàn query trên dữ liệu dạng bảng (tabular) và semistructured — loại mà data engineer query và transform thường xuyên nhất.

Tác giả hay gặp người biết viết SQL nhưng không quen với cách một query chạy bên dưới; phần nhập môn này có thể quen thuộc với data engineer giàu kinh nghiệm và họ có thể bỏ qua.

**Query** cho phép truy xuất và thao tác trên dữ liệu. Nhắc lại CRUD ở Chương 5: khi query truy xuất dữ liệu, nó gửi một yêu cầu **đọc** một mẫu record — chữ **R** (read) trong CRUD. Ví dụ lấy mọi record của bảng `foo` bằng `SELECT * FROM foo`, hoặc áp một predicate (điều kiện logic) để chỉ lấy record có `id` bằng `1` bằng `SELECT * FROM foo WHERE id=1`. Nhiều database còn cho phép tạo, sửa và xoá dữ liệu — chữ **CUD** trong CRUD: query sẽ tạo mới, thay đổi hoặc huỷ record đang có.

Các từ viết tắt thường gặp khi làm việc với ngôn ngữ query:

| Nhóm | Mục đích | Lệnh tiêu biểu |
| --- | --- | --- |
| DDL (data definition language) | Định nghĩa trạng thái đối tượng: database, schema, table, user | `CREATE`, `DROP`, `UPDATE` (vd. `CREATE DATABASE bar`, tạo bảng `CREATE table bar_table`, xoá bảng `DROP table bar_table`) |
| DML (data manipulation language) | Thêm và thay đổi dữ liệu trong các đối tượng | `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `COPY`, `MERGE` |
| DCL (data control language) | Kiểm soát ai được truy cập gì | `GRANT`, `DENY`, `REVOKE` |
| TCL (transaction control language) | Điều khiển chi tiết transaction: commit checkpoint, điều kiện rollback | `COMMIT`, `ROLLBACK` |

**DDL.** Ở mức cao, trước hết phải tạo các đối tượng database rồi mới thêm dữ liệu. DDL thực hiện thao tác trên đối tượng database — bản thân database, schema, table hay user — tức là định nghĩa trạng thái của các đối tượng trong database. Ví dụ tạo database bằng `CREATE DATABASE bar`, sau đó tạo bảng mới (`CREATE table bar_table`) hoặc xoá bảng (`DROP table bar_table`).

**DML.** Sau khi dùng DDL định nghĩa đối tượng, cần thêm và sửa dữ liệu bên trong — mục đích chính của DML. Các lệnh DML thường dùng (sách liệt kê):

```
SELECT
INSERT
UPDATE
DELETE
COPY
MERGE
```

Ví dụ: `INSERT` record mới vào bảng, `UPDATE` record đang có, `SELECT` các record cụ thể.

**DCL.** Thường ta muốn giới hạn truy cập vào đối tượng database và kiểm soát chi tiết *ai* được truy cập *cái gì*. DCL kiểm soát truy cập đối tượng hoặc dữ liệu bằng các lệnh SQL như `GRANT`, `DENY`, `REVOKE`.

Ví dụ DCL trong sách: data scientist mới (Sarah) cần quyền chỉ đọc trên database `data_science_db`:

```sql
GRANT SELECT ON data_science_db TO user_name Sarah;
```

Thị trường việc làm đang nóng, Sarah mới làm vài tháng thì bị một công ty công nghệ lớn "câu" mất. Là data engineer có ý thức bảo mật, ta thu hồi quyền đọc database của Sarah:

```sql
REVOKE SELECT ON data_science_db TO user_name Sarah;
```

Yêu cầu và sự cố về quyền truy cập rất phổ biến; hiểu DCL giúp giải quyết khi bạn hoặc đồng đội không truy cập được dữ liệu cần, đồng thời ngăn truy cập vào dữ liệu không cần.

**TCL.** Đúng như tên gọi, TCL hỗ trợ các lệnh điều khiển chi tiết của transaction: định nghĩa commit checkpoint, điều kiện khi nào hành động bị rollback, và hơn nữa. Hai lệnh TCL phổ biến là `COMMIT` và `ROLLBACK`.

## Vòng đời của một query   ^[fundamentals-of-data-engineering#s512]

Chạy query trông đơn giản — viết code, chạy, nhận kết quả — nhưng bên dưới có rất nhiều việc diễn ra (Figure 8-2 của sách: vòng đời của một câu SQL trong database). Khi thực thi một câu SQL:

1. Database engine **compile** SQL: parse code để kiểm tra ngữ nghĩa đúng, bảo đảm các đối tượng database được tham chiếu có tồn tại và user hiện tại có quyền truy cập phù hợp vào các đối tượng đó.
2. Code SQL được chuyển thành **bytecode**. Bytecode diễn tả các bước phải thực thi trên database engine ở dạng hiệu quả, máy đọc được.
3. **Query optimizer** của database phân tích bytecode để quyết định cách thực thi query, sắp xếp lại và refactor các bước để dùng tài nguyên sẵn có hiệu quả nhất.
4. Query được thực thi và tạo ra kết quả.

## Query optimizer   ^[fundamentals-of-data-engineering#s513]

Query có thể có thời gian chạy chênh lệch rất lớn tuỳ cách được thực thi. Nhiệm vụ của query optimizer là tối ưu hiệu năng và giảm chi phí bằng cách chia query thành các bước thích hợp theo thứ tự hiệu quả. Optimizer đánh giá join, index, kích thước dữ liệu scan và các yếu tố khác, cố gắng thực thi query theo cách ít tốn kém nhất.

Optimizer là nền tảng quyết định query chạy tốt hay không. Mỗi database khác nhau và thực thi query theo những cách khác nhau, có cái rõ ràng, có cái tinh tế. Ta không làm việc trực tiếp với optimizer, nhưng hiểu một phần chức năng của nó giúp viết query hiệu năng tốt hơn. Cần biết cách phân tích hiệu năng query bằng những thứ như explain plan hay query analysis (phần dưới).

## Cải thiện hiệu năng query   ^[fundamentals-of-data-engineering#s514-s521]

Trong data engineering, chắc chắn sẽ gặp query chạy kém; biết cách nhận ra và sửa chúng là vô giá. Nguyên tắc chung: **đừng chống lại database** — học cách tận dụng điểm mạnh và bù điểm yếu của nó. Các cách cải thiện:

**Tối ưu chiến lược join và schema.** Một dataset đơn lẻ (bảng hay file) hiếm khi tự nó hữu ích; giá trị đến từ việc kết hợp với dataset khác, và join là một trong những cách phổ biến nhất để kết hợp và tạo dataset mới. Sách giả định người đọc đã quen các loại join chính (inner, outer, left, cross) và các loại quan hệ join (one-to-one, one-to-many, many-to-one, many-to-many). Join rất quan trọng trong data engineering và được hỗ trợ tốt, hiệu năng cao ở nhiều database; ngay cả columnar database — từng mang tiếng join chậm — nay nhìn chung đã cho hiệu năng rất tốt.

- **Prejoin**: nếu thấy query phân tích cứ join lặp lại cùng một dữ liệu, thường nên join trước một lần và cho query đọc bản đã join, để không lặp lại công việc tính toán nặng. Việc này có thể nghĩa là đổi schema và nới điều kiện chuẩn hoá để làm bảng rộng hơn, dùng cấu trúc dữ liệu mới (array, struct) thay cho các quan hệ entity hay bị join. Chiến lược khác: giữ schema chuẩn hoá hơn nhưng prejoin các bảng cho những use case analytics và data science phổ biến nhất — đơn giản là tạo bảng prejoin và hướng dẫn user dùng chúng, hoặc join bên trong materialized view (xem [[transformations]]).
- **Join condition phức tạp**: logic join phức tạp có thể tốn nhiều tài nguyên tính toán. Nhiều row-oriented database cho phép index một kết quả tính từ row — vd. PostgreSQL cho tạo index trên một trường chuỗi đã chuyển về chữ thường; khi optimizer gặp query có hàm `lower()` trong predicate, nó áp dụng được index đó. Cũng có thể tạo một cột dẫn xuất mới để join, nhưng phải hướng dẫn user join trên cột này.

**Row explosion.** Một vấn đề khó thấy nhưng gây bực bội: xảy ra khi có số lượng lớn match many-to-many, do lặp ở join key hoặc do hệ quả của logic join. Giả sử join key ở bảng A có giá trị `this` lặp 5 lần, ở bảng B lặp 10 lần: các dòng này bị cross-join — mọi dòng `this` của A ghép với mọi dòng `this` của B — tạo 5 × 10 = 50 dòng đầu ra. Nếu còn nhiều giá trị lặp khác trong join key, row explosion thường sinh đủ dòng để ngốn khối lượng tài nguyên database khổng lồ, thậm chí làm query fail.

- Cần biết optimizer xử lý join thế nào: một số database sắp xếp lại được join và predicate, số khác thì không. Row explosion ở stage sớm có thể làm query fail dù một predicate ở stage sau lẽ ra đã loại đúng nhiều dòng lặp. **Predicate reordering** giảm đáng kể tài nguyên tính toán cần cho query.
- Dùng **common table expression (CTE)** thay cho subquery lồng nhau hay bảng tạm: CTE cho phép ghép các query phức tạp một cách dễ đọc, giúp hiểu luồng của query — tầm quan trọng của tính dễ đọc với query phức tạp không thể xem nhẹ. Trong nhiều trường hợp CTE còn cho hiệu năng tốt hơn một script tạo các bảng trung gian; nếu buộc phải tạo bảng trung gian thì cân nhắc dùng temporary table. Muốn tìm hiểu thêm về CTE thì tìm nhanh trên web là có nhiều tài liệu.

**Dùng explain plan và hiểu hiệu năng query.** Optimizer ảnh hưởng tới cách thực thi query; **explain plan** của optimizer cho thấy nó xác định query tối ưu, chi phí thấp nhất ra sao, các đối tượng database được dùng (table, index, cache…), và các thống kê tiêu thụ tài nguyên, hiệu năng ở từng stage. Một số database hiển thị trực quan các stage của query; số khác cung cấp explain plan qua SQL bằng lệnh `EXPLAIN`, hiển thị chuỗi bước database sẽ làm để thực thi query.

Ngoài dùng `EXPLAIN` để hiểu query *sẽ* chạy thế nào, nên theo dõi hiệu năng query qua metric tiêu thụ tài nguyên database:
- mức dùng tài nguyên chính: disk, memory, network;
- thời gian load dữ liệu so với thời gian xử lý;
- thời gian thực thi query, số record, kích thước dữ liệu scan và lượng dữ liệu shuffle;
- các query cạnh tranh có thể gây tranh chấp tài nguyên trong database;
- số kết nối đồng thời đang dùng so với số kết nối khả dụng — oversubscribe kết nối đồng thời gây ảnh hưởng xấu tới user, có thể khiến họ không kết nối được database.

**Tránh full table scan.** Query nào cũng scan dữ liệu, nhưng không phải scan nào cũng như nhau. Quy tắc chung: chỉ query dữ liệu cần. Chạy `SELECT *` không có predicate là scan toàn bảng, lấy mọi dòng và mọi cột — rất kém về hiệu năng và tốn tiền, nhất là với database trả tiền theo mức dùng, tính phí theo byte scan hoặc tài nguyên compute dùng trong lúc query chạy. Khi có thể, dùng **pruning** để giảm lượng dữ liệu scan; columnar và row-oriented database cần chiến lược pruning khác nhau:
- **Column-oriented**: chỉ chọn các cột cần. Đa số OLAP database dạng cột có thêm công cụ tối ưu bảng: với bảng rất lớn (vài terabyte trở lên), Snowflake và BigQuery cho định nghĩa **cluster key** trên bảng, sắp xếp dữ liệu để query truy cập phần của dataset rất lớn hiệu quả hơn; BigQuery còn cho **partition** bảng thành các đoạn nhỏ hơn để chỉ query các partition cụ thể thay vì cả bảng. (Lưu ý: chiến lược clustering và phân phối key không phù hợp có thể làm giảm hiệu năng.)
- **Row-oriented**: pruning thường xoay quanh index của bảng (Chương 6). Chiến lược chung là tạo index cải thiện hiệu năng cho các query nhạy cảm về hiệu năng nhất, nhưng không nhồi quá nhiều index vào bảng tới mức làm giảm hiệu năng.

**Hiểu cách database xử lý commit.** *Commit* là một thay đổi trong database: tạo, sửa hoặc xoá record, table hay đối tượng database khác. Nhiều database hỗ trợ *transaction* — khái niệm commit nhiều thao tác cùng lúc theo cách giữ trạng thái nhất quán (lưu ý chữ "transaction" bị dùng với nhiều nghĩa, xem Chương 5). Mục đích của transaction là giữ trạng thái nhất quán của database cả khi đang hoạt động lẫn khi có lỗi; transaction cũng xử lý isolation khi nhiều sự kiện đồng thời cùng đọc, ghi, xoá trên một đối tượng database. Không có transaction, user có thể nhận thông tin mâu thuẫn khi query.

Cần hiểu rõ database xử lý commit và transaction thế nào, và xác định mức nhất quán mong đợi của kết quả query. Database có xử lý ghi và cập nhật theo kiểu **ACID** không? Không có ACID, query có thể trả kết quả bất ngờ, vd. do **dirty read** — một dòng được đọc trong khi một transaction chưa commit đã thay đổi dòng đó. Dirty read có phải hành vi được chấp nhận của database không, và nếu có thì xử lý thế nào? Cũng lưu ý: trong transaction update và delete, một số database tạo file mới đại diện trạng thái mới và giữ file cũ làm checkpoint tham chiếu khi có lỗi; ở các database này, chạy rất nhiều commit nhỏ gây lộn xộn và tốn nhiều storage, có thể phải vacuum định kỳ.

Ba database ví dụ (đúng tại thời điểm viết sách):

| Database | Mô hình commit | Hệ quả |
| --- | --- | --- |
| PostgreSQL | ACID transaction: mỗi transaction là một gói thao tác cùng thành công hoặc cùng thất bại; query phân tích trên nhiều dòng thấy một bức tranh nhất quán của database tại một thời điểm | Cần **row locking** (chặn đọc và ghi trên một số dòng), làm giảm hiệu năng theo nhiều cách; không tối ưu cho scan lớn hay khối lượng dữ liệu khổng lồ của analytics quy mô lớn |
| BigQuery | Point-in-time full table commit: query đọc lấy snapshot đã commit gần nhất của bảng; dù chạy 1 giây hay 2 giờ cũng chỉ đọc snapshot đó, không thấy thay đổi sau; không khoá bảng khi đọc — thao tác ghi sau tạo commit và snapshot mới trong khi query vẫn chạy trên snapshot ban đầu | Để tránh trạng thái không nhất quán, chỉ cho **một thao tác ghi tại một thời điểm** — theo nghĩa đó không có write concurrency nào; nhiều client ghi cùng lúc thì query ghi xếp hàng theo thứ tự đến. (Bên trong *một* query ghi thì ghi song song khối lượng rất lớn, nên rất concurrent.) Mô hình tương tự Snowflake, Spark và các hệ khác |
| MongoDB | **Variable-consistency database**: nhiều tuỳ chọn consistency cấu hình được ở mức database và từng query | Nổi tiếng về khả năng scale và write concurrency phi thường, nhưng cũng tai tiếng vì các sự cố khi bị lạm dụng (sách dẫn vụ Flexcoin và Poloniex). Ở một số mode, write performance cực cao đổi lại database sẽ âm thầm, không báo, bỏ các write khi quá tải — hợp ứng dụng chịu mất một phần dữ liệu như IoT (muốn nhiều số đo nhưng không cần đủ mọi số đo), không hợp ứng dụng cần dữ liệu và thống kê chính xác |

Không có nghĩa các database này tệ: tất cả đều tuyệt vời khi được chọn cho ứng dụng phù hợp và cấu hình đúng — điều này đúng với hầu như mọi công nghệ database. Công ty không thuê kỹ sư chỉ để ngồi code một mình; để xứng danh, kỹ sư phải hiểu sâu vấn đề cần giải quyết và công cụ công nghệ — kể cả commit và consistency model cùng mọi khía cạnh hiệu năng khác. Lựa chọn và cấu hình công nghệ phù hợp cuối cùng có thể là khác biệt giữa thành công vượt trội và thất bại nặng nề (xem thêm về consistency ở Chương 6).

**Vacuum dead record.** Như trên, transaction tốn thêm chi phí tạo record mới trong một số thao tác (update, delete, thao tác index) và giữ record cũ làm con trỏ về trạng thái trước của database. Khi các record cũ này tích tụ trong filesystem của database, tới lúc chúng không còn cần tham chiếu nữa; cần xoá chúng bằng quá trình **vacuuming**. Có thể vacuum một bảng, nhiều bảng hoặc mọi bảng. Dù vacuum cách nào, xoá dead record quan trọng vì:
1. Giải phóng chỗ cho record mới → bảng ít phình (table bloat) hơn, query nhanh hơn.
2. Record mới và còn liên quan giúp query plan chính xác hơn; record lỗi thời có thể khiến optimizer lập kế hoạch kém và sai.
3. Vacuum dọn các index kém, giúp index hoạt động tốt hơn.

Vacuum được xử lý khác nhau tuỳ loại database:
- Database dựa trên object storage (BigQuery, Snowflake, Databricks): bất lợi duy nhất của việc giữ dữ liệu cũ là tốn chỗ lưu, có thể tốn tiền tuỳ mô hình giá storage. Snowflake không cho user vacuum trực tiếp mà cho kiểm soát khoảng "time-travel" — snapshot bảng được giữ bao lâu trước khi tự động vacuum. BigQuery dùng cửa sổ lịch sử cố định 7 ngày. Databricks nhìn chung giữ dữ liệu vô thời hạn cho tới khi vacuum thủ công; vacuum quan trọng để kiểm soát chi phí storage S3 trực tiếp.
- Amazon Redshift quản lý disk của cluster theo nhiều cấu hình (một số cấu hình Redshift dùng object storage), và vacuum có thể ảnh hưởng hiệu năng và dung lượng khả dụng. `VACUUM` chạy tự động phía sau, nhưng đôi khi user muốn chạy tay để tuning.
- Với relational database như PostgreSQL và MySQL, vacuum càng quan trọng: lượng lớn thao tác transaction làm dead record tích tụ nhanh, kỹ sư làm việc với các hệ này cần nắm chi tiết và tác động của vacuum.

**Tận dụng cache kết quả query.** Giả sử có một query nặng chạy thường xuyên trên database tính tiền theo lượng dữ liệu query: mỗi lần chạy là tốn tiền. Thay vì chạy lại đi chạy lại và chịu phí lớn, sẽ tốt hơn nếu kết quả được lưu lại và lấy ra tức thì — may mắn là nhiều cloud OLAP database có cache kết quả query. Lần chạy đầu, query lấy dữ liệu từ nhiều nguồn, lọc, join và trả kết quả; query đầu tiên này là **cold query**, tương tự khái niệm cold data ở Chương 6. Giả sử nó mất 40 giây; nếu database cache kết quả, chạy lại cùng query có thể trả kết quả trong 1 giây hoặc ít hơn vì không phải chạy "nguội". Khi có thể, hãy tận dụng cache để giảm áp lực cho database và cho trải nghiệm tốt hơn với các query chạy thường xuyên. *Materialized view* cũng là một dạng cache query (xem [[transformations]]).

## Query trên dữ liệu streaming   ^[fundamentals-of-data-engineering#s522-s523]

Dữ liệu streaming luôn "đang bay", nên query trên nó khác với dữ liệu batch. Để tận dụng trọn vẹn một data stream, phải điều chỉnh pattern query cho phản ánh tính real-time; các hệ như Kafka và Pulsar giúp query nguồn dữ liệu streaming dễ hơn. Một số cách phổ biến:

**Pattern query cơ bản trên stream — fast follower.** Nhắc lại continuous CDC ở Chương 7: CDC ở dạng này về bản chất biến một analytics database thành **fast follower** của production database. Một trong những pattern query streaming lâu đời nhất chỉ đơn giản là query analytics database, lấy kết quả thống kê và aggregation trễ một chút so với production database.

- Vì sao đây là pattern streaming — sao không chạy thẳng query trên production database? Về nguyên tắc thì được, thực tế thì không: production database thường không đủ sức vừa chạy workload production vừa chạy scan phân tích lớn trên khối lượng dữ liệu đáng kể; chạy những query như vậy có thể làm chậm ứng dụng production, thậm chí làm nó sập. Tác giả biết một sự cố: một analyst mới ở một chuỗi siêu thị lớn chạy `SELECT *` trên production database và làm sập một inventory database quan trọng trong 3 ngày. Pattern CDC cơ bản cho phép phục vụ analytics real-time với tác động tối thiểu lên hệ production.
- Follower có thể là một transactional database thông thường, nhưng dùng một hệ hướng OLAP đúng nghĩa có lợi thế đáng kể (Figure 8-3: CDC với fast-follower analytics database). Cả Druid và BigQuery kết hợp streaming buffer với columnar storage dài hạn, theo cách phần nào giống Lambda architecture (Chương 3) — rất hợp để tính thống kê trailing trên lượng dữ liệu lịch sử khổng lồ với cập nhật gần real-time.
- Hạn chế quan trọng: fast follower không nghĩ lại tận gốc pattern query batch. Ta vẫn chạy `SELECT` trên trạng thái hiện tại của bảng và bỏ lỡ cơ hội trigger sự kiện một cách động từ các thay đổi trong stream.

**Kappa architecture.** Nhắc lại Kappa architecture ở Chương 3: ý chính là xử lý mọi dữ liệu như event và lưu event dưới dạng **stream thay vì table** (Figure 8-4: Kappa architecture xây quanh streaming storage và hệ ingest). Khi nguồn là database ứng dụng production, Kappa lưu event từ CDC; event stream cũng có thể đến thẳng từ backend ứng dụng, từ một "bầy" thiết bị IoT, hay bất kỳ hệ nào sinh event và đẩy qua mạng được.

- Thay vì chỉ coi streaming storage là buffer, Kappa giữ event trong storage với retention dài hơn, và dữ liệu có thể query trực tiếp từ storage này. Retention có thể khá dài (tháng hoặc năm) — dài hơn nhiều so với retention của các hệ thuần real-time, thường tối đa một tuần.
- "Ý tưởng lớn" của Kappa: coi streaming storage vừa là **tầng vận chuyển real-time** vừa là **database để truy xuất và query dữ liệu lịch sử**. Việc này diễn ra hoặc qua khả năng query trực tiếp của streaming storage, hoặc nhờ công cụ bên ngoài. Ví dụ Kafka KSQL hỗ trợ aggregation, tính thống kê, thậm chí sessionization. Nếu yêu cầu query phức tạp hơn hoặc cần kết hợp với nguồn dữ liệu khác, một công cụ ngoài như Spark đọc một khoảng thời gian dữ liệu từ Kafka và tính kết quả query. Streaming storage cũng có thể feed ứng dụng khác hoặc một stream processor như Flink hay Beam.

## Window, trigger, emitted statistics và late-arriving data   ^[fundamentals-of-data-engineering#s524]

Hạn chế cơ bản của query batch truyền thống: mô hình này thường coi query engine là **người quan sát bên ngoài** — một tác nhân bên ngoài dữ liệu khiến query chạy, có thể là cron job hằng giờ hoặc một product manager mở dashboard. Ngược lại, đa số hệ streaming phổ biến hỗ trợ khái niệm **tính toán được trigger trực tiếp từ chính dữ liệu**: phát thống kê mean và median mỗi khi buffer gom đủ một số record nhất định, hoặc xuất bản tóm tắt khi một user session đóng.

**Window** là tính năng thiết yếu trong query và xử lý streaming: window là những batch nhỏ được xử lý dựa trên trigger động, và ở một số cách được sinh ra động theo thời gian. Các loại window phổ biến (cùng watermark):

| Loại window | Cách hoạt động | Ví dụ trong sách |
| --- | --- | --- |
| Session | Gom các event xảy ra gần nhau, lọc bỏ các khoảng không hoạt động; window tính **theo key** (mỗi user có tập window riêng), có thể chừa chỗ cho dữ liệu đến trễ | User session = mọi khoảng thời gian không có khoảng trống không hoạt động từ 5 phút trở lên; hệ thống tích luỹ dữ liệu theo user, gặp khoảng trống 5 phút thì đóng window, gửi tính toán và flush dữ liệu; event mới của user mở session window mới. Cho dữ liệu đến trễ tới 5 phút (do điều kiện mạng, độ trễ hệ thống): mở lại window nếu event trễ cho thấy có hoạt động chưa tới 5 phút sau event cuối. Figure 8-5: ba session window cách nhau 5 phút không hoạt động |
| Fixed-time (tumbling) | Khoảng thời gian cố định, chạy theo lịch cố định, xử lý mọi dữ liệu kể từ khi window trước đóng; thống kê phát ra ngay khi tính xong sau khi window đóng | Đóng window mỗi 20 giây, xử lý mọi dữ liệu đến từ window trước để ra mean và median (Figure 8-6). Giống xử lý batch ETL truyền thống (job cập nhật mỗi ngày hay mỗi giờ), nhưng streaming cho sinh window thường xuyên hơn và giao kết quả với latency thấp hơn — "batch là trường hợp đặc biệt của streaming" |
| Sliding | Event được chia vào các window độ dài cố định, các window có thể chồng lên nhau; "trượt" có thể thay đổi — window trượt liên tục nhưng chỉ phát thống kê khi thoả điều kiện (trigger) | Tạo window 60 giây mới mỗi 30 giây, phát mean và median (Figure 8-7). Hoặc window trượt liên tục 30 giây nhưng chỉ tính thống kê khi user click một banner cụ thể: output cực nhiều khi nhiều user click, không tính gì khi vắng |

- **Session window trong batch và streaming**: hệ batch gom dữ liệu theo user ID, sắp xếp event, xác định khoảng trống và ranh giới session rồi tính thống kê cho từng session; data engineer thường sessionize dữ liệu *hồi tố* bằng cách áp điều kiện thời gian lên hoạt động của user trên web và desktop app. Trong streaming, việc này diễn ra **động**.
- Làm sessionization động và gần real-time thay đổi căn bản giá trị của nó: với sessionization hồi tố, ta tự động hoá được hành động một ngày hay một giờ sau khi session đóng (vd. email theo dõi kèm coupon cho sản phẩm user đã xem); với sessionization động, user có thể nhận ngay cảnh báo hữu ích trong mobile app dựa trên hoạt động 15 phút gần nhất.
- **Watermark** (Figure 8-8): như Chương 7, dữ liệu đôi khi được ingest không theo thứ tự phát sinh. Watermark là ngưỡng window dùng để quyết định dữ liệu trong window nằm trong khoảng thời gian đã định hay bị coi là trễ. Dữ liệu mới tới window nhưng cũ hơn timestamp của watermark được coi là **late-arriving data**.

## Kết hợp stream với dữ liệu khác   ^[fundamentals-of-data-engineering#s525]

Như đã nói, giá trị thường đến từ việc kết hợp dữ liệu với dữ liệu khác, và dữ liệu streaming cũng vậy: có thể kết hợp nhiều stream với nhau, hoặc kết hợp stream với dữ liệu lịch sử batch.

- **Conventional table joins**: một số bảng có thể được stream feed (Figure 8-9: join hai bảng được stream feed). Cách cơ bản nhất là join hai bảng này trong database; stream có thể feed một hoặc cả hai bảng.
- **Enrichment**: join một stream với dữ liệu khác (Figure 8-10: stream được làm giàu bằng dữ liệu trên object storage, ra dataset mới đã enrich), thường để đưa dữ liệu đã làm giàu vào một stream khác. Ví dụ: một retailer online nhận event stream từ đối tác chứa product ID và user ID, muốn bổ sung chi tiết sản phẩm và thông tin nhân khẩu học của user. Retailer đưa event vào một serverless function tra sản phẩm và user trong in-memory database (vd. một cache), thêm thông tin cần vào event, rồi xuất event đã làm giàu sang stream khác. Thực tế nguồn enrichment có thể ở gần như bất cứ đâu — bảng trong cloud data warehouse hay RDBMS, hoặc file trên object storage; chỉ là đọc từ nguồn và lưu dữ liệu enrichment cần thiết ở chỗ phù hợp để stream truy xuất.
- **Stream-to-stream join**: ngày càng nhiều hệ streaming hỗ trợ join trực tiếp stream với stream. Ví dụ retailer online muốn join dữ liệu web event của mình với dữ liệu streaming từ một ad platform: có thể đưa cả hai stream vào Spark, nhưng nảy sinh nhiều phức tạp. Các stream có thể có latency đến điểm join trong hệ streaming khác nhau đáng kể — ad platform có thể cung cấp dữ liệu trễ 5 phút. Ngoài ra một số event bị trễ rất nhiều, vd. event đóng session của user, hoặc event xảy ra trên điện thoại khi offline và chỉ xuất hiện trong stream sau khi user có lại sóng mạng di động.
- Vì vậy kiến trúc streaming join điển hình dựa vào **streaming buffer**: retention của buffer cấu hình được, retention dài hơn cần nhiều storage và tài nguyên hơn; event được join với dữ liệu trong buffer và cuối cùng bị evict khi hết retention (Figure 8-11: kiến trúc join stream buffer từng stream và join event nếu tìm thấy event liên quan trong thời gian retention).

Sau khi đã hiểu query chạy thế nào với dữ liệu batch và streaming, phần tiếp theo của chương bàn cách làm dữ liệu hữu ích bằng modeling ([[data-modeling]]).

## Liên kết
- [[#Vòng đời của một query]] **USES** → [[#Query optimizer]] — bước 3 của vòng đời là optimizer lập kế hoạch thực thi
- [[#Cải thiện hiệu năng query]] **DETAILS** → [[#Query optimizer]] — explain plan và reorder predicate là cách đọc/tận dụng optimizer
- [[#Query là gì và các nhóm lệnh SQL]] **PREREQUISITE_OF** → [[#Vòng đời của một query]] — cần biết các loại lệnh trước khi xem cách chúng được thực thi
- [[#Window, trigger, emitted statistics và late-arriving data]] **CONTRASTS_WITH** → [[#Query trên dữ liệu streaming]] — tính toán trigger từ dữ liệu khác với fast follower vẫn chạy SELECT kiểu batch
- [[#Kết hợp stream với dữ liệu khác]] **USES** → [[#Window, trigger, emitted statistics và late-arriving data]] — join stream-to-stream phải xử lý dữ liệu đến trễ bằng buffer retention

## Key Takeaways
- Query đi qua compile → bytecode → optimizer → execute; hiểu optimizer và explain plan là chìa khoá tối ưu.
- Các đòn bẩy hiệu năng chính: prejoin/schema, tránh row explosion, CTE, pruning (cột, cluster key, partition, index), hiểu commit model, vacuum, cache kết quả.
- Commit/consistency model khác nhau lớn giữa PostgreSQL, BigQuery, MongoDB; chọn và cấu hình đúng ứng dụng.
- Streaming query: fast follower (CDC), Kappa (stream là database), window (session/tumbling/sliding) + watermark, và ba cách kết hợp stream (table join, enrichment, stream-to-stream qua buffer).

## Liên quan
- [[data-modeling]] — phần tiếp theo của chương 8, mô hình hoá dữ liệu sau khi hiểu query
- [[transformations]] — materialized view (được nhắc như cách prejoin và cache query) nằm ở phần transformations
- [[source-systems-main-ideas]] — CRUD và nghĩa của "transaction" được giới thiệu ở chương 5
- [[storage-raw-ingredients-and-systems]] — index, cold data và consistency được bàn ở chương 6
- [[ways-to-ingest-data]] — continuous CDC từ chương 7
- [[ingestion-considerations]] — dữ liệu đến sai thứ tự / late data từ chương 7
- [[data-architecture-concepts-and-types]] — Lambda và Kappa architecture từ chương 3

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 8
