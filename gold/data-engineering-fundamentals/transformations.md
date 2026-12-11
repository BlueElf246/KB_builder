---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s551-s584]
updated: 2026-12-02
---

# Transformation: batch, view và virtualization, streaming, stakeholders và undercurrents

Transformation biến đổi, làm giàu và lưu dữ liệu cho downstream, tăng giá trị một cách scalable, tin cậy và tiết kiệm. Bài này tóm tắt phần Transformations của chương 8 — batch (distributed join, ETL/ELT, SQL vs code, update pattern, schema update, wrangling, business logic, MapReduce), materialized view / federation / virtualization, streaming transformation — cùng người làm việc cùng, các undercurrent và kết luận chương.

## Transformation là gì và khác query thế nào   ^[fundamentals-of-data-engineering#s551]

Phần này mở đầu bằng một ý của **Bill Inmon**: kết quả ròng của việc transform dữ liệu là khả năng **hợp nhất và tích hợp** dữ liệu; một khi đã transform, dữ liệu có thể được nhìn như một thực thể duy nhất, còn nếu không transform thì không thể có góc nhìn thống nhất về dữ liệu trên toàn tổ chức.

**Vì sao cần transformation khi đã có query và data model?** Sau khi đã bàn query và data modeling, người đọc có thể tự hỏi: nếu đã model được dữ liệu, query được và có kết quả, tại sao còn phải nghĩ tới transformation? Câu trả lời: transformation **thao tác, làm giàu và lưu** dữ liệu cho downstream sử dụng, tăng giá trị của nó một cách scalable, tin cậy và tiết kiệm chi phí.

Hãy tưởng tượng phải chạy một query mỗi khi muốn xem kết quả từ một dataset cụ thể — chạy cùng một query hàng chục hay hàng trăm lần mỗi ngày. Giả sử query đó gồm parse, cleanse, join, union và aggregate trên **20 dataset**. Tệ hơn nữa, query mất **30 phút** để chạy, tiêu tốn tài nguyên đáng kể và phát sinh chi phí cloud lớn qua nhiều lần lặp. Cả bạn lẫn stakeholder có lẽ sẽ phát điên. May mắn là ta có thể **lưu kết quả của query** thay vì chạy lại, hoặc ít nhất chỉ chạy phần tốn compute nhất một lần, để các query sau được đơn giản hóa.

**Hai điểm khác biệt giữa transformation và query:**

1. **Persistence.** *Query* truy xuất dữ liệu từ nhiều nguồn dựa trên logic filter và join. *Transformation* **lưu (persist) kết quả** để các transformation hoặc query khác tiêu thụ. Kết quả này có thể được lưu tạm thời (ephemeral) hoặc vĩnh viễn.
2. **Độ phức tạp.** Data engineer thường xây những pipeline phức tạp kết hợp dữ liệu từ nhiều nguồn và tái sử dụng kết quả trung gian cho nhiều output cuối cùng. Các pipeline này có thể normalize, model, aggregate hoặc featurize dữ liệu. Dù có thể dựng dataflow phức tạp trong một query duy nhất bằng common table expression (CTE), script hoặc DAG, cách đó nhanh chóng trở nên cồng kềnh, thiếu nhất quán và khó kiểm soát. Đó là lúc transformation vào cuộc.

**Phụ thuộc vào orchestration.** Transformation dựa chặt vào một trong những undercurrent lớn của sách: **orchestration**. Orchestration kết hợp nhiều thao tác rời rạc — chẳng hạn các transformation trung gian — lưu dữ liệu tạm thời hoặc vĩnh viễn để các transformation downstream hoặc tầng serving tiêu thụ. Ngày càng nhiều transformation pipeline trải không chỉ qua nhiều bảng và dataset mà còn qua **nhiều hệ thống**.

## Batch transformation và distributed join   ^[fundamentals-of-data-engineering#s552-s553]

*Batch transformation* chạy trên các **khối dữ liệu rời rạc**, trái với streaming transformation, nơi dữ liệu được xử lý liên tục khi nó tới. Batch transformation có thể chạy theo lịch cố định (vd. hằng ngày, hằng giờ hoặc mỗi 15 phút) để hỗ trợ báo cáo, analytics và ML model liên tục. Phần này trình bày nhiều pattern và công nghệ batch transformation.

**Distributed join.** Ý tưởng cơ bản là tách một *logical join* (join được định nghĩa bởi logic của query) thành nhiều *node join* nhỏ hơn nhiều, chạy trên từng server trong cluster. Các pattern distributed join cơ bản áp dụng chung dù đang dùng MapReduce, BigQuery, Snowflake hay Spark, chỉ khác ở chi tiết lưu trữ trung gian giữa các bước xử lý (trên disk hay trong memory). Trường hợp tốt nhất là dữ liệu ở một phía của join đủ nhỏ để nằm gọn trên một node (*broadcast join*); thường thì phải dùng *shuffle hash join*, tốn tài nguyên hơn.

| Kiểu | Khi nào | Cách làm | Chi phí |
| --- | --- | --- | --- |
| Broadcast join | Một bảng đủ nhỏ để nằm trên một node (bất đối xứng) | Engine "broadcast" bảng nhỏ A tới mọi node để join với từng phần của bảng lớn B | Nhẹ hơn nhiều |
| Shuffle hash join | Không bảng nào đủ nhỏ | Phân vùng ban đầu không liên quan join key; dùng hashing để repartition theo join key (vd. chia 3 phần cho 3 node), reshuffle rồi join từng phần trên mỗi node | Tốn tài nguyên hơn |

**Broadcast join** nói chung là **bất đối xứng**: một bảng lớn được phân tán trên các node và một bảng nhỏ có thể dễ dàng nằm trên một node (Figure 8-17). Query engine "broadcast" bảng nhỏ (bảng A) tới mọi node, nơi nó được join với các phần của bảng lớn (bảng B). Broadcast join tốn compute ít hơn shuffle hash join rất nhiều. Figure 8-17 minh họa: trong broadcast join, query engine gửi bảng A tới mọi node của cluster để join với các phần khác nhau của bảng B.

Trong thực tế, bảng A thường là **một bảng lớn hơn đã được lọc bớt** mà query engine thu gom lại rồi broadcast. Một trong những ưu tiên hàng đầu của query optimizer là **join reordering**. Nhờ áp filter sớm và chuyển bảng nhỏ sang bên trái (với left join), thường có thể giảm mạnh lượng dữ liệu được xử lý trong mỗi join. **Prefilter dữ liệu để tạo được broadcast join** khi có thể sẽ cải thiện hiệu năng đáng kể và giảm tiêu thụ tài nguyên.

**Shuffle hash join** được dùng khi không bảng nào đủ nhỏ để nằm trên một node. Trong Figure 8-18, cùng các node được vẽ ở trên và dưới một đường chấm: vùng phía trên biểu diễn cách phân vùng ban đầu của bảng A và B trên các node — nói chung việc phân vùng này **không liên quan gì tới join key**. Một hashing scheme được dùng để **repartition dữ liệu theo join key**. Trong ví dụ, hashing scheme chia join key thành ba phần, mỗi phần giao cho một node; dữ liệu sau đó được reshuffle tới node tương ứng, và các partition mới của bảng A và B trên mỗi node được join với nhau. Shuffle hash join nói chung tốn tài nguyên hơn broadcast join.

## ETL, ELT và data pipeline   ^[fundamentals-of-data-engineering#s554]

**ETL truyền thống.** Như đã bàn ở Chương 3, một pattern transformation phổ biến có từ thời đầu của relational database là **batch ETL**. ETL truyền thống dựa vào một hệ transformation bên ngoài để kéo, transform và làm sạch dữ liệu, đồng thời chuẩn bị nó cho một schema đích như data mart hay **Kimball star schema**. Dữ liệu đã transform sau đó được load vào hệ thống đích, chẳng hạn data warehouse, nơi thực hiện business analytics.

Bản thân pattern ETL được thúc đẩy bởi **giới hạn của cả hệ nguồn lẫn hệ đích**. Phase extract thường là nút thắt lớn, vì ràng buộc của RDBMS nguồn giới hạn tốc độ kéo dữ liệu. Còn transformation được xử lý trong một hệ thống chuyên biệt vì hệ đích cực kỳ hạn chế về cả storage lẫn năng lực CPU.

**ELT.** Một bước tiến hóa hiện rất phổ biến của ETL là ELT. Khi các hệ data warehouse tăng về hiệu năng và dung lượng lưu trữ, việc chỉ đơn giản extract dữ liệu thô từ source system, import vào data warehouse với rất ít transformation, rồi làm sạch và transform trực tiếp trong warehouse đã trở nên phổ biến. (Chương 3 bàn chi tiết hơn sự khác biệt giữa ETL và ELT trong data warehouse.)

**Biến thể ELT thứ hai và data swamp.** Một khái niệm ELT thứ hai, hơi khác, được phổ biến cùng sự xuất hiện của **data lake**. Trong phiên bản này, dữ liệu không được transform lúc load. Thực tế, lượng dữ liệu khổng lồ có thể được load mà không hề chuẩn bị và không có bất kỳ kế hoạch nào; giả định là bước transformation sẽ diễn ra vào một thời điểm chưa xác định trong tương lai. Ingest dữ liệu không có kế hoạch là **công thức hoàn hảo để tạo ra data swamp**. Inmon nói rằng ông luôn ủng hộ ETL vì ETL buộc ta transform dữ liệu trước khi đưa nó vào dạng làm việc được; một số tổ chức muốn chỉ lấy dữ liệu, đưa vào database rồi mới transform, và ông đã thấy quá nhiều trường hợp tổ chức nói "cứ đưa dữ liệu vào rồi transform sau" — và sáu tháng sau, dữ liệu đó chưa từng được ai đụng tới.

**Ranh giới mờ trong lakehouse.** Tác giả cũng thấy ranh giới giữa ETL và ELT có thể trở nên khá mờ trong môi trường **data lakehouse**. Với object storage là tầng nền, không còn rõ cái gì nằm trong database và cái gì nằm ngoài. Sự mơ hồ này càng tăng khi xuất hiện data federation, virtualization và live tables (bàn ở phần sau).

**Quan điểm của tác giả.** Ngày càng nhiều, tác giả cho rằng các thuật ngữ *ETL* và *ELT* chỉ nên áp dụng ở **mức micro** (bên trong từng transformation pipeline) chứ không phải ở mức macro (để mô tả pattern transformation cho cả tổ chức). Tổ chức không còn cần chuẩn hóa toàn bộ theo ETL hay ELT, mà có thể tập trung áp dụng kỹ thuật phù hợp **theo từng trường hợp** khi xây data pipeline.

## Công cụ transformation dựa trên SQL và code   ^[fundamentals-of-data-engineering#s555]

Tới lúc này, việc phân biệt hệ transformation dựa trên SQL và không dựa trên SQL có cảm giác khá giả tạo. Từ khi **Hive** ra đời trên nền tảng Hadoop, SQL đã trở thành "công dân hạng nhất" trong hệ sinh thái big data. Ví dụ, Spark SQL là một tính năng có từ sớm của Apache Spark. Các framework ưu tiên streaming như **Kafka, Flink và Beam** cũng hỗ trợ SQL, với mức tính năng khác nhau. Phù hợp hơn là nghĩ theo hướng **công cụ chỉ-SQL** so với các công cụ hỗ trợ những paradigm lập trình đa năng, mạnh hơn. Công cụ transformation chỉ-SQL trải rộng từ các lựa chọn proprietary tới open source.

**SQL là declarative... nhưng vẫn xây được workflow dữ liệu phức tạp.** SQL hay bị gạt đi vì "không phải thủ tục" (not procedural). Về kỹ thuật điều này đúng: SQL là ngôn ngữ declarative — thay vì code một thủ tục xử lý dữ liệu, người viết SQL quy định đặc tính của dữ liệu cuối cùng bằng ngôn ngữ lý thuyết tập hợp; SQL compiler và optimizer quyết định các bước cần để đưa dữ liệu về trạng thái đó. Người ta đôi khi ngụ ý rằng vì SQL không thủ tục nên nó không xây được pipeline phức tạp — **điều này sai**. SQL có thể được dùng hiệu quả để xây DAG phức tạp bằng CTE, SQL script hoặc một orchestration tool. Nói rõ, SQL có giới hạn, nhưng tác giả thường thấy kỹ sư làm bằng Python và Spark những việc mà lẽ ra làm bằng SQL dễ và hiệu quả hơn.

**Ví dụ: khi nào tránh SQL cho batch transformation trong Spark.** Khi cân nhắc dùng Spark native hoặc PySpark thay vì Spark SQL hay một SQL engine khác, hãy tự hỏi:

1. Viết transformation này bằng SQL khó đến đâu?
2. Code SQL thu được sẽ dễ đọc và dễ bảo trì tới mức nào?
3. Có nên đưa một phần code transformation vào một thư viện custom để tái sử dụng trên toàn tổ chức về sau không?

Về câu 1, nhiều transformation viết bằng Spark có thể hiện thực bằng các câu SQL khá đơn giản. Ngược lại, nếu transformation không hiện thực được bằng SQL, hoặc làm bằng SQL sẽ cực kỳ vụng về, thì Spark native là lựa chọn tốt hơn. Ví dụ, có thể hiện thực **word stemming** bằng SQL: đặt các hậu tố từ vào một bảng, join với bảng đó, dùng hàm parse để tìm hậu tố trong từ, rồi rút gọn từ về gốc bằng hàm substring. Nhưng nghe đã thấy đây là quy trình cực kỳ phức tạp với vô số edge case cần xét; một ngôn ngữ lập trình thủ tục mạnh hơn phù hợp hơn ở đây. Câu 2 liên quan chặt: query word-stemming đó sẽ vừa khó đọc vừa khó bảo trì.

Về câu 3, một giới hạn lớn của SQL là nó **không có khái niệm tự nhiên về thư viện hay code tái sử dụng**. Một ngoại lệ là một số SQL engine cho phép duy trì user-defined function (UDF) như các object bên trong database; tuy nhiên chúng không được commit vào Git repository nếu không có một hệ CI/CD bên ngoài quản lý việc deploy. Hơn nữa, SQL không có khái niệm tốt về tái sử dụng cho các thành phần query phức tạp hơn. Đương nhiên, thư viện tái sử dụng rất dễ tạo trong Spark và PySpark. (Chú thích của sách nhắc dùng UDF có trách nhiệm: SQL UDF thường chạy khá ổn, nhưng tác giả từng thấy JavaScript UDF làm thời gian query tăng từ vài phút lên vài giờ.)

Có thể tái sử dụng SQL theo **hai cách**. Thứ nhất, dễ dàng tái dùng *kết quả* của một query SQL bằng cách commit vào một bảng hoặc tạo view; việc này thường được xử lý tốt nhất trong một orchestration tool như **Airflow**, để query downstream có thể bắt đầu ngay khi query nguồn hoàn tất. Thứ hai, **Data Build Tool (dbt)** hỗ trợ tái sử dụng các câu SQL và cung cấp một ngôn ngữ templating giúp tùy biến dễ hơn.

**Ví dụ: tối ưu Spark và các framework xử lý khác.** Những người "sùng" Spark hay phàn nàn rằng SQL không cho họ quyền kiểm soát việc xử lý dữ liệu: SQL engine nhận câu lệnh, tối ưu và compile chúng thành các bước xử lý của nó (trên thực tế, tối ưu có thể diễn ra trước hoặc sau khi compile, hoặc cả hai). Đây là lời phàn nàn công bằng, nhưng có một hệ quả đi kèm: với Spark và các framework xử lý nặng về code, **người viết code phải chịu trách nhiệm cho phần lớn việc tối ưu** vốn được xử lý tự động trong engine dựa trên SQL. Spark API mạnh và phức tạp, nghĩa là không dễ nhận ra các ứng viên để reorder, kết hợp hay phân rã. Khi chọn Spark, team data engineering cần chủ động xử lý các vấn đề tối ưu Spark, nhất là cho các job đắt và chạy lâu — tức là xây dựng chuyên môn tối ưu trong team và dạy từng kỹ sư cách tối ưu.

Vài điều cấp cao cần nhớ khi code bằng Spark native:

1. **Filter sớm và thường xuyên.** Khuyến nghị này cũng áp dụng cho tối ưu SQL, khác biệt là Spark có thể không tự reorder được những thứ mà SQL sẽ tự xử lý. Spark là framework xử lý big data, nhưng càng ít dữ liệu phải xử lý thì code càng nhẹ tài nguyên và càng nhanh.
2. **Dựa nhiều vào core Spark API** và học cách hiểu lối làm "native" của Spark; nếu API native không hỗ trợ use case thì cố dựa vào các thư viện public được bảo trì tốt. Code Spark tốt về cơ bản là declarative. Nếu thấy mình viết code custom cực kỳ phức tạp, hãy dừng lại và xem có cách native hơn để làm điều đó không. Học Spark "đúng kiểu" bằng cách đọc các ví dụ public và làm tutorial: có gì trong Spark API làm được việc đang cố làm không? Có thư viện public được bảo trì và tối ưu tốt nào giúp được không?
3. **Cẩn thận với UDF.** Khuyến nghị này đặc biệt quan trọng với **PySpark**. Nói chung, PySpark là một API wrapper của Scala Spark: code gọi API để đẩy việc xuống code Scala native chạy trong JVM. Chạy Python UDF buộc dữ liệu phải được chuyển sang Python, nơi xử lý kém hiệu quả hơn. Nếu thấy mình dùng Python UDF, hãy tìm cách làm native hơn với Spark — quay lại khuyến nghị trước: có làm được bằng core API hoặc một thư viện được bảo trì tốt không? Nếu buộc phải dùng UDF, cân nhắc viết lại chúng bằng **Scala hoặc Java** để cải thiện hiệu năng.
4. **Cân nhắc xen kẽ SQL.** Dùng SQL cho phép tận dụng **Spark Catalyst optimizer**, thứ có thể vắt ra nhiều hiệu năng hơn code Spark native. SQL thường dễ viết và dễ bảo trì hơn cho các thao tác đơn giản. Kết hợp Spark native với SQL cho ta tốt nhất của cả hai: chức năng mạnh, đa năng cộng với sự đơn giản khi phù hợp.

Phần lớn lời khuyên tối ưu ở đây khá chung chung và cũng áp dụng tốt cho, ví dụ, **Apache Beam**. Điểm chính: các API xử lý dữ liệu lập trình được đòi hỏi kỹ năng tối ưu tinh tế hơn một chút so với SQL — thứ có lẽ kém mạnh hơn nhưng dễ dùng hơn.

## Update patterns   ^[fundamentals-of-data-engineering#s556]

Vì transformation lưu dữ liệu, ta thường phải **cập nhật tại chỗ** dữ liệu đã lưu. Cập nhật dữ liệu là một **điểm đau lớn** của team data engineering, nhất là khi chuyển đổi giữa các công nghệ data engineering. Đây là DML trong SQL, đã được giới thiệu ở đầu chương.

Sách đã nhắc nhiều lần rằng khái niệm data lake ban đầu **không thực sự tính tới việc update dữ liệu**. Giờ điều này có vẻ vô lý vì nhiều lý do. Update dữ liệu từ lâu đã là phần then chốt của việc xử lý kết quả transformation, dù cộng đồng big data đã gạt nó đi. Thật ngớ ngẩn khi phải chạy lại lượng công việc đáng kể chỉ vì không có khả năng update. Vì vậy khái niệm **data lakehouse** giờ đã tích hợp update. Ngoài ra, **GDPR** và các chuẩn xóa dữ liệu khác giờ *bắt buộc* tổ chức xóa dữ liệu một cách có mục tiêu, kể cả trong dataset thô.

Các update pattern cơ bản:

| Pattern | Cách làm | Lưu ý |
| --- | --- | --- |
| Truncate and reload | Xoá sạch bảng, chạy lại transformation và load — thực chất tạo phiên bản bảng mới | Không "update" gì cả |
| Insert only | Chèn bản ghi mới, không sửa/xoá cũ; query/view tìm bản mới nhất theo primary key để ra trạng thái hiện tại | Columnar DB thường không enforce PK — PK là quy ước do engineer duy trì; tìm bản mới nhất lúc query rất tốn → có thể dùng materialized view, hoặc bảng insert-only giữ mọi bản ghi + bảng đích truncate-and-reload giữ trạng thái hiện tại |
| Delete | Hard delete (xoá vĩnh viễn — vì hiệu năng hoặc pháp lý/compliance) vs soft delete (đánh dấu "deleted", lọc khỏi kết quả) vs **insert deletion** (chèn bản ghi mới có cờ `deleted`) | Ở columnar/data lake, delete đắt hơn insert; insert deletion khiến query trạng thái mới nhất phải dedupe, lấy bản mới nhất theo key và ẩn bản có cờ deleted |
| Upsert/merge | Upsert so khớp bản ghi nguồn với bảng đích theo PK hoặc điều kiện logic: khớp thì update (thay thế), không khớp thì insert; merge thêm khả năng delete | Gây rắc rối nhất, nhất là khi chuyển từ warehouse row-based sang cloud columnar |

**Truncate and reload.** *Truncate* là một update pattern không update gì cả — nó chỉ xóa sạch dữ liệu cũ. Trong pattern truncate-and-reload, một bảng bị xóa sạch dữ liệu, các transformation được chạy lại và load vào bảng này, thực chất tạo ra một phiên bản bảng mới.

**Insert only.** *Insert only* chèn bản ghi mới mà không thay đổi hay xóa bản ghi cũ. Pattern này có thể dùng để duy trì góc nhìn hiện tại của dữ liệu — ví dụ khi các phiên bản mới của bản ghi được chèn vào mà không xóa bản cũ: một query hoặc view có thể trình bày trạng thái dữ liệu hiện tại bằng cách tìm bản ghi mới nhất theo primary key. Lưu ý rằng columnar database thường **không enforce primary key**; primary key là một cấu trúc do kỹ sư dùng để duy trì khái niệm trạng thái hiện tại của bảng. Nhược điểm của cách này là việc tìm bản ghi mới nhất lúc query có thể **cực kỳ tốn compute**. Một lựa chọn khác là dùng materialized view (bàn ở phần sau), hoặc kết hợp một bảng insert-only giữ mọi bản ghi với một bảng đích truncate-and-reload giữ trạng thái hiện tại để serve dữ liệu.

**Anti-pattern insert từng dòng.** Khi chèn dữ liệu vào một OLAP database hướng cột, vấn đề thường gặp là kỹ sư chuyển từ hệ row-oriented cố dùng **insert từng dòng một**. Anti-pattern này đặt tải khổng lồ lên hệ thống, đồng thời khiến dữ liệu bị ghi thành rất nhiều file riêng lẻ — cực kỳ kém hiệu quả cho các lần đọc về sau, và dữ liệu phải được recluster sau đó. Thay vào đó, tác giả khuyên load dữ liệu theo kiểu **micro-batch hoặc batch định kỳ**. Một ngoại lệ cho lời khuyên không insert thường xuyên là **enhanced Lambda architecture** mà BigQuery và Apache Druid dùng, kết hợp một streaming buffer với columnar storage. Dù vậy, delete và update tại chỗ vẫn có thể đắt, như phần tiếp theo bàn.

**Delete.** Xóa dữ liệu là việc then chốt khi source system xóa dữ liệu và để đáp ứng các thay đổi quy định gần đây. Trong hệ columnar và data lake, delete **đắt hơn insert**. Khi xóa dữ liệu, cân nhắc cần hard delete hay soft delete:

- *Hard delete* xóa vĩnh viễn một bản ghi khỏi database; hữu ích khi cần xóa dữ liệu vì lý do hiệu năng (chẳng hạn bảng quá lớn), hoặc khi có lý do pháp lý hay compliance.
- *Soft delete* đánh dấu bản ghi là "deleted"; có thể dùng khi không muốn xóa vĩnh viễn một bản ghi nhưng vẫn muốn lọc nó khỏi kết quả query.
- Cách thứ ba liên quan chặt tới soft delete: *insert deletion* chèn một bản ghi mới có cờ `deleted` mà không sửa phiên bản trước của bản ghi. Cách này cho phép đi theo pattern insert-only mà vẫn tính tới việc xóa. Chỉ lưu ý rằng query để lấy trạng thái mới nhất của bảng phức tạp hơn một chút: giờ phải deduplicate, tìm phiên bản mới nhất của mỗi bản ghi theo key, và không hiển thị bản ghi nào mà phiên bản mới nhất có cờ `deleted`.

**Upsert/merge.** Trong các update pattern, upsert và merge là những pattern **liên tục gây nhiều rắc rối nhất** cho team data engineering, đặc biệt với những người chuyển từ data warehouse row-based sang hệ cloud column-based. *Upsert* lấy một tập bản ghi nguồn và tìm bản khớp trong bảng đích bằng primary key hoặc một điều kiện logic khác (một lần nữa, team data engineering có trách nhiệm quản lý primary key này bằng các query phù hợp; hầu hết hệ columnar không enforce tính duy nhất). Khi key khớp, bản ghi đích được update (thay bằng bản ghi mới); khi không khớp, database chèn bản ghi mới. Pattern merge bổ sung thêm khả năng xóa bản ghi.

**Vì sao upsert/merge khó?** Pattern upsert/merge ban đầu được thiết kế cho database row-based, nơi update là một quá trình tự nhiên: database tìm bản ghi cần sửa và thay đổi nó tại chỗ. Ngược lại, các hệ dựa trên file thực ra **không hỗ trợ update file tại chỗ**. Tất cả các hệ này dùng **copy on write (COW)**: nếu một bản ghi trong file bị thay đổi hay xóa, toàn bộ file phải được ghi lại với những thay đổi mới.

Đây là một phần lý do những người dùng big data và data lake đời đầu **từ chối update**: quản lý file và update có vẻ quá phức tạp, nên họ chỉ dùng pattern insert-only và giả định rằng người tiêu thụ dữ liệu sẽ tự xác định trạng thái hiện tại của dữ liệu lúc query hoặc trong các transformation downstream. Thực tế, các columnar database như **Vertica** từ lâu đã hỗ trợ update tại chỗ bằng cách che giấu độ phức tạp của COW khỏi người dùng: chúng scan file, thay đổi các bản ghi liên quan, ghi file mới và đổi file pointer của bảng. Các cloud data warehouse columnar lớn đều hỗ trợ update và merge, dù kỹ sư nên tìm hiểu kỹ khả năng update nếu định áp dụng một công nghệ "lạ".

**Những điều then chốt cần hiểu:**

- Dù các hệ dữ liệu columnar phân tán hỗ trợ lệnh update native, merge có giá: tác động hiệu năng của việc update hay xóa **một bản ghi đơn lẻ** có thể khá cao. Mặt khác, merge có thể **cực kỳ hiệu quả với tập update lớn**, thậm chí vượt cả transactional database.
- COW **hiếm khi phải ghi lại toàn bộ bảng**. Tùy hệ database, COW có thể hoạt động ở nhiều mức độ phân giải (partition, cluster, block). Để update hiệu quả, hãy tập trung xây một **chiến lược partitioning và clustering** phù hợp dựa trên nhu cầu và cấu trúc bên trong của database đang dùng.
- Như với insert, hãy **cẩn thận với tần suất update hay merge**. Tác giả đã thấy nhiều team kỹ sư chuyển giữa các hệ database và cố chạy merge gần real-time từ **CDC** y như trên hệ cũ — cách đó đơn giản là không hoạt động. Dù hệ CDC tốt tới đâu, cách này sẽ khiến hầu hết columnar data warehouse **quỵ gối**. Tác giả từng thấy hệ thống bị trễ update **hàng tuần**, trong khi một cách tiếp cận chỉ merge **mỗi giờ** sẽ hợp lý hơn nhiều.

**Đưa columnar database gần real-time hơn.** Có nhiều cách. Ví dụ, BigQuery cho phép **stream insert** bản ghi mới vào bảng, rồi hỗ trợ các **materialized view chuyên biệt** trình bày một view bảng đã deduplicate, gần real-time và hiệu quả. **Druid** dùng storage hai tầng và SSD để hỗ trợ query real-time cực nhanh.

## Schema updates   ^[fundamentals-of-data-engineering#s557]

Dữ liệu có **entropy** và có thể thay đổi mà không cần sự kiểm soát hay đồng ý của bạn. Nguồn dữ liệu bên ngoài có thể đổi schema, hoặc team phát triển ứng dụng có thể thêm field mới vào schema. Một lợi thế của hệ columnar so với hệ row-based là: dù **update dữ liệu khó hơn**, **update schema lại dễ hơn** — cột thường có thể được thêm, xóa và đổi tên.

**Khó khăn ở mức tổ chức.** Bất chấp các cải tiến công nghệ này, quản lý schema thực tế ở mức tổ chức khó hơn. Một số schema update có được tự động hóa không? (Đây là cách **Fivetran** làm khi replicate từ nguồn.) Nghe thì tiện, nhưng có rủi ro làm **hỏng các transformation downstream**.

Có một quy trình yêu cầu thay đổi schema rõ ràng không? Giả sử team data science muốn thêm một cột từ một nguồn chưa từng được ingest. Quy trình review sẽ thế nào? Các quy trình downstream có bị hỏng không? (Có query nào chạy `SELECT *` thay vì chọn cột tường minh không? Đây nói chung là thực hành xấu trong columnar database.) Mất bao lâu để thực hiện thay đổi? Có thể tạo một **table fork** — tức một phiên bản bảng mới dành riêng cho dự án này — không?

**Lựa chọn mới cho dữ liệu semistructured.** Một lựa chọn thú vị đã xuất hiện: mượn ý tưởng từ document store, nhiều cloud data warehouse giờ hỗ trợ kiểu dữ liệu mã hóa **JSON tùy ý**. Một cách tiếp cận là lưu JSON thô trong một field, đồng thời lưu các dữ liệu hay được truy cập ở các **field phẳng bên cạnh**. Cách này tốn thêm dung lượng lưu trữ nhưng cho sự tiện lợi của dữ liệu phẳng, cùng sự linh hoạt của dữ liệu semistructured cho người dùng nâng cao. Dữ liệu hay được truy cập trong field JSON có thể dần được đưa thẳng vào schema theo thời gian.

Cách này hoạt động cực tốt khi data engineer phải ingest dữ liệu từ **document store của ứng dụng có schema thay đổi thường xuyên**. Dữ liệu semistructured trở thành công dân hạng nhất trong data warehouse là cực kỳ linh hoạt và mở ra cơ hội mới cho data analyst và data scientist, vì dữ liệu không còn bị gò bó trong hàng và cột.

## Data wrangling   ^[fundamentals-of-data-engineering#s558]

*Data wrangling* lấy dữ liệu lộn xộn, sai định dạng và biến nó thành dữ liệu sạch, hữu ích. Đây nói chung là một quá trình **batch transformation**.

Data wrangling từ lâu đã là nguồn đau đầu lớn — và cũng là "bảo đảm việc làm" — cho data engineer. Ví dụ, giả sử developer nhận dữ liệu **EDI** (xem Chương 7) từ một doanh nghiệp đối tác về giao dịch và hóa đơn, có thể là hỗn hợp dữ liệu structured và text. Quy trình wrangling điển hình bắt đầu bằng việc cố ingest dữ liệu. Thường dữ liệu sai định dạng tới mức phải tiền xử lý text khá nhiều. Developer có thể chọn ingest dữ liệu thành một bảng chỉ có một field text — **cả một dòng được ingest thành một field**. Rồi họ bắt đầu viết query để parse và tách dữ liệu ra. Theo thời gian, họ phát hiện các bất thường và edge case trong dữ liệu. Cuối cùng, dữ liệu mới có được hình dạng tạm ổn. Chỉ khi đó quá trình transformation downstream mới có thể bắt đầu.

**Công cụ wrangling.** Các công cụ data wrangling nhằm đơn giản hóa phần lớn quá trình này. Chúng thường khiến data engineer e ngại vì tự quảng cáo là **"no code"**, nghe có vẻ thiếu tinh tế. Tác giả thích nghĩ về công cụ data wrangling như **IDE (integrated development environment) cho dữ liệu sai định dạng**. Thực tế, data engineer tốn quá nhiều thời gian parse dữ liệu "bẩn"; công cụ tự động hóa cho phép họ dành thời gian cho những việc thú vị hơn. Công cụ wrangling cũng có thể cho phép kỹ sư giao một phần việc parse và ingestion cho analyst.

Công cụ data wrangling dạng đồ họa thường hiển thị **một mẫu dữ liệu** trong giao diện trực quan, kèm kiểu dữ liệu suy luận được, thống kê gồm phân phối, dữ liệu bất thường, outlier và null. Người dùng sau đó thêm các **bước xử lý** để sửa vấn đề dữ liệu — một bước có thể chỉ dẫn cách xử lý dữ liệu sai kiểu, tách một field text thành nhiều phần, hoặc join với một bảng lookup. Khi job đầy đủ đã sẵn sàng, người dùng chạy các bước trên **toàn bộ dataset**; với dataset lớn, job thường được đẩy xuống một hệ xử lý dữ liệu có khả năng mở rộng như **Spark**. Sau khi chạy, job trả về lỗi và các ngoại lệ chưa xử lý; người dùng tiếp tục tinh chỉnh "**recipe**" để xử lý các outlier này.

Tác giả **rất khuyên** cả kỹ sư mới vào nghề lẫn kỹ sư dày dạn thử nghiệm các công cụ wrangling; các cloud provider lớn đều bán phiên bản công cụ data wrangling của mình, và có nhiều lựa chọn bên thứ ba. Data engineer có thể thấy các công cụ này giúp tinh gọn đáng kể một số phần công việc. Về mặt tổ chức, team data engineering có thể cân nhắc **đào tạo chuyên gia data wrangling** nếu họ thường xuyên ingest từ các nguồn dữ liệu mới, lộn xộn.

## Ví dụ: transformation trong Spark   ^[fundamentals-of-data-engineering#s559]

Một ví dụ cụ thể, thực tế về data transformation. Giả sử ta xây một pipeline ingest dữ liệu từ **ba nguồn API** ở định dạng JSON:

1. **Ingest bằng Airflow.** Bước ingestion ban đầu do Airflow xử lý. Mỗi nguồn dữ liệu có **prefix (filepath) riêng** trong một S3 bucket.
2. **Airflow trigger Spark job.** Airflow sau đó trigger một Spark job bằng cách gọi API. Spark job ingest từng nguồn trong ba nguồn vào một dataframe, chuyển dữ liệu sang **định dạng quan hệ**, với một số cột có cấu trúc lồng (nesting). Spark job gộp ba nguồn thành **một bảng duy nhất** rồi lọc kết quả bằng **một câu SQL**. Kết quả cuối cùng được ghi ra một **bảng Delta Lake định dạng Parquet** lưu trên S3.
3. **Bên trong Spark.** Trên thực tế, Spark tạo một **DAG các bước** dựa trên code ta viết để ingest, join và ghi dữ liệu. Việc ingest cơ bản diễn ra trong memory của cluster, dù một trong các nguồn dữ liệu đủ lớn tới mức phải **spill to disk** trong lúc ingest (dữ liệu này được ghi xuống storage của cluster và sẽ được nạp lại vào memory cho các bước xử lý sau). Bước join cần một thao tác **shuffle**: một key được dùng để phân phối lại dữ liệu trên cluster; một lần nữa lại xảy ra spill to disk khi dữ liệu được ghi xuống từng node. SQL transformation lọc các dòng trong memory và bỏ những dòng không dùng. Cuối cùng, Spark chuyển dữ liệu sang định dạng Parquet, nén và ghi lại về S3.
4. **Airflow theo dõi hoàn tất.** Airflow định kỳ gọi lại Spark để xem job đã xong chưa; khi xác nhận job hoàn tất, nó đánh dấu toàn bộ Airflow DAG là hoàn thành.

Lưu ý ở đây có **hai cấu trúc DAG**: một DAG của Airflow và một DAG riêng của Spark job.

## Business logic và derived data   ^[fundamentals-of-data-engineering#s560]

Một trong những use case phổ biến nhất của transformation là **hiện thực business logic**. Phần này được đặt dưới batch transformation vì đó là nơi loại transformation này diễn ra thường xuyên nhất, nhưng nó cũng có thể xảy ra trong một streaming pipeline.

**Ví dụ: tính lợi nhuận.** Giả sử một công ty dùng nhiều cách tính lợi nhuận nội bộ chuyên biệt: một phiên bản xét lợi nhuận *trước* chi phí marketing, một phiên bản khác xét lợi nhuận *sau* khi trừ chi phí marketing. Dù trông như một bài tập kế toán đơn giản, mỗi metric này đều rất phức tạp để hiện thực.

- **Lợi nhuận trước chi phí marketing** có thể phải tính tới **đơn hàng gian lận**. Xác định một ước tính lợi nhuận hợp lý cho ngày làm việc trước đó đòi hỏi ước lượng bao nhiêu phần trăm doanh thu và lợi nhuận cuối cùng sẽ mất do các đơn bị hủy trong những ngày tới khi team fraud điều tra các đơn đáng ngờ. Có cờ đặc biệt nào trong database đánh dấu đơn có xác suất gian lận cao, hay đơn đã bị tự động hủy không? Doanh nghiệp có giả định một tỉ lệ đơn nhất định sẽ bị hủy vì gian lận ngay cả trước khi quy trình đánh giá rủi ro gian lận cho từng đơn hoàn tất không?
- **Lợi nhuận sau chi phí marketing** phải tính mọi sự phức tạp của metric trước, cộng thêm **chi phí marketing được phân bổ cho đơn hàng cụ thể**. Công ty có dùng một attribution model ngây thơ không — vd. chi phí marketing phân bổ cho item theo trọng số giá? Chi phí marketing cũng có thể được phân bổ theo phòng ban, theo nhóm hàng, hoặc — ở những tổ chức tinh vi nhất — theo từng item dựa trên click quảng cáo của người dùng. Transformation business logic tạo ra phiên bản lợi nhuận tinh tế này phải tích hợp mọi sắc thái của **attribution** — tức một mô hình liên kết đơn hàng với quảng cáo cụ thể và chi phí quảng cáo. Dữ liệu attribution được lưu "trong ruột" các ETL script, hay được kéo từ một bảng sinh tự động từ dữ liệu của nền tảng quảng cáo?

**Derived data.** Loại dữ liệu báo cáo này là ví dụ điển hình của *derived data* — dữ liệu được tính từ dữ liệu khác lưu trong một hệ thống dữ liệu. Những người phê bình derived data chỉ ra rằng ETL **khó duy trì sự nhất quán** của các metric dẫn xuất. Ví dụ, nếu công ty cập nhật attribution model, thay đổi này có thể cần được merge vào **nhiều ETL script** báo cáo. (ETL script nổi tiếng hay vi phạm nguyên tắc **DRY**.) Cập nhật các ETL script này là quy trình thủ công và tốn công, đòi hỏi chuyên môn domain về logic xử lý và các thay đổi trước đó; các script đã cập nhật cũng phải được kiểm chứng về tính nhất quán và chính xác.

**Quan điểm của tác giả.** Đây là những phê bình chính đáng nhưng **không hẳn mang tính xây dựng**, vì phương án thay thế cho derived data trong trường hợp này cũng khó chịu không kém. Nếu dữ liệu lợi nhuận — bao gồm logic lợi nhuận — không được lưu trong data warehouse, analyst sẽ phải tự chạy các query báo cáo. Cập nhật các ETL script phức tạp để phản ánh chính xác thay đổi business logic là việc quá tải và tốn công, nhưng khiến analyst cập nhật query báo cáo của họ một cách nhất quán thì **gần như bất khả**.

**Metrics layer.** Một phương án thú vị là đẩy business logic vào một *metrics layer*, nhưng vẫn tận dụng data warehouse hay công cụ khác để làm phần **tính toán nặng**. Metrics layer mã hóa business logic và cho phép analyst cùng người dùng dashboard xây phân tích phức tạp từ một **thư viện metric đã định nghĩa**. Metrics layer sinh query từ các metric và gửi chúng tới database. Semantic layer và metrics layer được bàn chi tiết hơn ở Chương 9.

## MapReduce và thời hậu MapReduce   ^[fundamentals-of-data-engineering#s561-s562]

**MapReduce.** Không thảo luận nào về batch transformation trọn vẹn nếu không nhắc tới MapReduce — không phải vì ngày nay data engineer dùng MapReduce rộng rãi, mà vì MapReduce là **pattern batch transformation định hình kỷ nguyên big data**, nó vẫn ảnh hưởng tới nhiều distributed system mà data engineer dùng hôm nay, và data engineer nên hiểu nó ở mức cơ bản. MapReduce được Google giới thiệu trong một bài báo tiếp nối bài báo về **GFS**. Ban đầu nó là pattern xử lý mặc định trên thực tế của **Hadoop** — công nghệ open source tương tự GFS đã giới thiệu ở Chương 6.

Một MapReduce job đơn giản gồm một tập **map task** đọc từng data block rải rác trên các node, tiếp theo là một bước **shuffle** phân phối lại dữ liệu kết quả trên cluster, và một bước **reduce** tổng hợp dữ liệu trên từng node. Ví dụ, giả sử muốn chạy query SQL sau:

Query ví dụ (bản clip mất khoảng trắng):

```
SELECTCOUNT(*), user_id
FROMuser_events
GROUPBYuser_id;
```

- **map**: dữ liệu bảng được rải trên các node thành các data block; MapReduce job sinh **một map task cho mỗi block**. Về cơ bản mỗi map task chạy query trên một block duy nhất — tức sinh ra số đếm cho mỗi user ID xuất hiện trong block. Một block có thể chứa vài trăm megabyte, trong khi cả bảng có thể lớn tới hàng petabyte. Tuy nhiên, phần map của job là ví dụ gần như hoàn hảo của ***embarrassing parallelism***: tốc độ scan dữ liệu trên toàn cluster về cơ bản tăng tuyến tính theo số node.
- **shuffle**: sau đó cần tổng hợp (reduce) để gom kết quả từ toàn cluster. Không phải gom kết quả về một node duy nhất; thay vào đó, kết quả được **phân phối lại theo key** để mỗi key nằm ở **một và chỉ một node**. Đây là bước shuffle, thường được thực hiện bằng một thuật toán **hash** trên key.
- **reduce**: khi kết quả map đã được shuffle, ta cộng kết quả cho mỗi key. Các cặp key/count có thể được ghi xuống disk cục bộ của node nơi chúng được tính. Gom các kết quả lưu trên các node để xem kết quả query đầy đủ.

MapReduce job trong thực tế có thể phức tạp hơn nhiều so với mô tả này: một query phức tạp lọc bằng mệnh đề `WHERE`, join ba bảng và áp một window function sẽ gồm **nhiều stage map và reduce**.

**Sau MapReduce.** Mô hình MapReduce gốc của Google cực kỳ mạnh nhưng giờ bị coi là **quá cứng nhắc**. Nó dùng rất nhiều task ephemeral ngắn hạn đọc từ và ghi xuống disk. Đặc biệt, **không có trạng thái trung gian nào được giữ trong memory**: mọi dữ liệu được chuyển giữa các task bằng cách lưu xuống disk hoặc đẩy qua mạng. Điều này đơn giản hóa việc quản lý state và workflow, đồng thời giảm tối đa tiêu thụ memory, nhưng cũng có thể khiến băng thông disk bị dùng rất cao và tăng thời gian xử lý.

Paradigm MapReduce được xây quanh ý tưởng rằng dung lượng và băng thông đĩa từ rẻ tới mức hợp lý khi chỉ việc "ném" một lượng disk khổng lồ vào dữ liệu để có query siêu nhanh. Điều này hiệu quả tới một mức: MapReduce liên tục **lập kỷ lục xử lý dữ liệu** trong những ngày đầu của Hadoop.

Tuy nhiên, ta đã sống trong thế giới hậu MapReduce khá lâu rồi. Xử lý hậu MapReduce (sách: "PostMapReduce processing") **không thực sự loại bỏ MapReduce**: nó vẫn gồm các yếu tố map, shuffle và reduce, nhưng **nới lỏng ràng buộc** của MapReduce để cho phép **cache trong memory**. Nhắc lại rằng RAM nhanh hơn SSD và HDD rất nhiều về tốc độ truyền và seek time. Giữ lại trong memory dù chỉ một lượng nhỏ dữ liệu được chọn lọc khéo léo cũng có thể tăng tốc đáng kể những tác vụ xử lý dữ liệu cụ thể và **vượt xa hoàn toàn** hiệu năng của MapReduce.

Ví dụ, **Spark, BigQuery** và nhiều framework xử lý dữ liệu khác được thiết kế quanh việc xử lý trong memory. Các framework này coi dữ liệu là một **tập phân tán nằm trong memory**. Nếu dữ liệu tràn quá memory khả dụng, sẽ xảy ra ***spill to disk***. Disk được coi là tầng lưu trữ dữ liệu **hạng hai** cho việc xử lý, dù vẫn rất có giá trị.

**Cloud** là một trong những động lực cho việc áp dụng memory caching rộng rãi hơn: **thuê memory trong thời gian một job xử lý cụ thể hiệu quả hơn nhiều so với sở hữu nó 24 giờ mỗi ngày**. Các tiến bộ trong việc tận dụng memory cho transformation sẽ tiếp tục mang lại lợi ích trong tương lai gần.

## View và materialized view   ^[fundamentals-of-data-engineering#s563-s566]

Phần "Materialized Views, Federation, and Query Virtualization" xem xét một số kỹ thuật **ảo hóa kết quả query** bằng cách trình bày chúng như các object giống bảng. Các kỹ thuật này có thể trở thành một phần của transformation pipeline hoặc nằm ngay trước điểm người dùng cuối tiêu thụ dữ liệu.

**View.** Trước tiên, ôn lại view để dọn đường cho materialized view. *View* là một object của database mà ta có thể select từ nó như từ bất kỳ bảng nào khác. Trên thực tế, view chỉ là **một query tham chiếu tới các bảng khác**. Khi select từ một view, database tạo một query mới kết hợp subquery của view với query của ta; query optimizer sau đó tối ưu và chạy toàn bộ query. View đóng nhiều vai trò trong database:

1. **Bảo mật.** View có thể chỉ chọn một số cột cụ thể và lọc dòng, nhờ đó cung cấp quyền truy cập dữ liệu hạn chế. Có thể tạo các view khác nhau cho từng vai trò công việc tùy quyền truy cập dữ liệu của người dùng.
2. **Ảnh dữ liệu hiện tại đã deduplicate.** Nếu đang dùng pattern insert-only, có thể dùng view để trả về phiên bản đã deduplicate của bảng, chỉ hiển thị phiên bản mới nhất của mỗi bản ghi.
3. **Đóng gói các pattern truy cập dữ liệu chung.** Giả sử marketing analyst thường xuyên phải chạy một query join **năm bảng**. Có thể tạo một view join năm bảng này thành một **wide table**; analyst sau đó viết query filter và aggregate trên view đó.

**Materialized view.** Materialized view đã được nhắc khi bàn về query caching ở phần trước của chương. Một nhược điểm tiềm tàng của view (không materialized) là chúng **không tính toán trước gì cả**. Trong ví dụ view join năm bảng, phép join này phải chạy mỗi khi một marketing analyst chạy query trên view, và phép join có thể cực kỳ đắt.

Materialized view thực hiện **một phần hoặc toàn bộ phép tính của view từ trước**. Trong ví dụ, một materialized view có thể lưu kết quả join năm bảng mỗi khi có thay đổi ở các bảng nguồn; khi người dùng tham chiếu view, họ query trên dữ liệu đã được join sẵn. Materialized view thực chất là **một bước transformation**, nhưng database quản lý việc thực thi cho tiện.

Tùy database, materialized view cũng có thể đóng vai trò tối ưu query đáng kể, ngay cả với các query **không tham chiếu trực tiếp** tới chúng. Nhiều query optimizer có thể nhận ra các query "trông giống" một materialized view: một analyst có thể chạy query dùng một filter xuất hiện trong một materialized view, và optimizer sẽ viết lại query để select từ các kết quả đã tính sẵn.

**Composable materialized view.** Nói chung, materialized view **không cho phép composition** — tức một materialized view không thể select từ một materialized view khác. Tuy nhiên, gần đây đã xuất hiện các công cụ hỗ trợ khả năng này. Ví dụ, Databricks đã giới thiệu khái niệm ***live tables***: mỗi bảng được cập nhật khi dữ liệu tới từ nguồn, và dữ liệu chảy xuống các bảng tiếp theo **một cách bất đồng bộ**.

## Federated query và data virtualization   ^[fundamentals-of-data-engineering#s567-s568]

**Federated query.** *Federated query* là một tính năng database cho phép một OLAP database **select từ một nguồn dữ liệu bên ngoài**, như object storage hay RDBMS. Ví dụ, giả sử cần kết hợp dữ liệu từ object storage với nhiều bảng trong các database MySQL và PostgreSQL: data warehouse có thể phát một federated query tới các nguồn này và trả về kết quả đã gộp (Figure 8-19: một OLAP database phát federated query lấy dữ liệu từ object storage, MySQL và PostgreSQL rồi trả về kết quả query với dữ liệu kết hợp).

Một ví dụ khác: **Snowflake** hỗ trợ khái niệm **external table** định nghĩa trên S3 bucket. Một vị trí dữ liệu bên ngoài và một định dạng file được khai báo khi tạo bảng, nhưng dữ liệu **chưa được ingest** vào bảng. Khi external table được query, Snowflake đọc từ S3 và xử lý dữ liệu theo các tham số đặt lúc tạo bảng. Thậm chí có thể **join dữ liệu S3 với bảng nội bộ** của database. Điều này khiến Snowflake và các database tương tự tương thích hơn với môi trường data lake.

Một số hệ OLAP có thể **chuyển federated query thành materialized view**. Điều này cho ta phần lớn hiệu năng của một bảng native mà không cần ingest dữ liệu thủ công mỗi khi nguồn bên ngoài thay đổi; materialized view được cập nhật mỗi khi dữ liệu bên ngoài thay đổi.

**Data virtualization.** *Data virtualization* liên quan chặt chẽ tới federated query, nhưng thường chỉ một hệ xử lý và query dữ liệu **không lưu dữ liệu nội bộ**. Hiện tại, **Trino** (vd. Starburst) và **Presto** là những ví dụ tiêu biểu nhất. Bất kỳ query/processing engine nào hỗ trợ external table đều có thể đóng vai data virtualization engine. Những cân nhắc quan trọng nhất với data virtualization là **các nguồn bên ngoài được hỗ trợ** và **hiệu năng**.

- **Query pushdown.** Một khái niệm liên quan chặt là *query pushdown*. Giả sử muốn query dữ liệu từ Snowflake, join với dữ liệu từ một database MySQL và lọc kết quả. Query pushdown nhằm **chuyển càng nhiều việc càng tốt xuống các database nguồn**; engine có thể tìm cách đẩy các predicate filter vào query trên source system. Việc này có hai mục đích: thứ nhất, giảm tải compute khỏi tầng virtualization, tận dụng hiệu năng query của nguồn; thứ hai, có thể giảm lượng dữ liệu phải đẩy qua mạng — một **nút thắt then chốt** của hiệu năng virtualization.
- **Không dùng tùy tiện.** Data virtualization là giải pháp tốt cho tổ chức có dữ liệu lưu trên nhiều nguồn khác nhau, nhưng không nên dùng bừa. Ví dụ, virtualize một database MySQL production **không giải quyết vấn đề cốt lõi** là các analytics query gây ảnh hưởng xấu tới hệ production — vì Trino không lưu dữ liệu nội bộ, nó sẽ kéo từ MySQL **mỗi lần chạy query**.
- **Dùng như một thành phần pipeline.** Ngược lại, data virtualization có thể được dùng như một thành phần của pipeline ingestion và xử lý dữ liệu. Chẳng hạn, có thể dùng Trino để select từ MySQL **mỗi ngày một lần vào nửa đêm**, khi tải trên hệ production thấp. Kết quả có thể được lưu vào S3 cho các transformation downstream và query hằng ngày tiêu thụ, bảo vệ MySQL khỏi analytics query trực tiếp.
- **Mở rộng data lake và data mesh.** Data virtualization có thể được xem như một công cụ **mở rộng data lake ra nhiều nguồn hơn** bằng cách trừu tượng hóa những rào cản dùng để cô lập (silo) dữ liệu giữa các đơn vị tổ chức. Một tổ chức có thể lưu dữ liệu đã transform, hay được truy cập trong S3 và ảo hóa việc truy cập giữa các bộ phận khác nhau của công ty. Điều này khớp chặt với khái niệm **data mesh** (bàn ở Chương 3), trong đó các team nhỏ chịu trách nhiệm chuẩn bị dữ liệu của mình cho analytics và chia sẻ với phần còn lại của công ty; virtualization có thể đóng vai trò **lớp truy cập then chốt** để việc chia sẻ khả thi trong thực tế.

## Streaming transformation và processing   ^[fundamentals-of-data-engineering#s569-s572]

Stream processing đã được bàn trong bối cảnh query. Khác biệt giữa streaming transformation và streaming query khá tinh tế và cần giải thích thêm.

**Basics.** Streaming query chạy động để trình bày **góc nhìn hiện tại** của dữ liệu, như đã bàn. *Streaming transformation* nhằm **chuẩn bị dữ liệu cho downstream** tiêu thụ. Ví dụ, một team data engineering có một stream đến mang event từ một nguồn **IoT**; các event IoT mang **device ID** và dữ liệu event. Ta muốn làm giàu động các event này bằng metadata khác của thiết bị, được lưu trong một database riêng. Stream-processing engine query database riêng chứa metadata này theo device ID, sinh ra các event mới có thêm dữ liệu, rồi chuyển chúng sang một stream khác. Live query và triggered metric chạy trên stream đã được làm giàu này (Figure 8-20: một stream đến được một streaming event platform mang theo và đưa vào một stream processor).

**Transformation và query là một dải liên tục.** Ranh giới giữa transformation và query vốn đã mờ trong xử lý batch, nhưng khác biệt còn tinh tế hơn trong lĩnh vực streaming. Ví dụ, nếu ta tính động các **roll-up statistics trên window** rồi gửi output sang một stream đích, đó là transformation hay query? Có thể rốt cuộc sẽ có thuật ngữ mới cho stream processing phản ánh tốt hơn các use case thực tế; còn hiện tại, sách cố gắng hết sức với thuật ngữ đang có.

**Streaming DAG.** Một khái niệm thú vị liên quan chặt tới stream enrichment và join là *streaming DAG* (sách dẫn bài "Why We Moved from Apache Kafka to Apache Pulsar" của Simba Khadder cho một ứng dụng chi tiết). Ý tưởng này đã được nhắc lần đầu khi bàn orchestration ở Chương 2. Orchestration vốn là một **khái niệm batch**, nhưng nếu muốn enrich, merge và split nhiều stream theo thời gian thực thì sao?

Một ví dụ đơn giản mà streaming DAG hữu ích: giả sử muốn kết hợp dữ liệu **clickstream** của website với dữ liệu IoT. Điều này cho phép có **góc nhìn thống nhất về hoạt động của người dùng** bằng cách kết hợp event IoT với click. Hơn nữa, mỗi data stream cần được tiền xử lý về một **định dạng chuẩn** (Figure 8-21: một streaming DAG đơn giản).

Điều này từ lâu đã khả thi bằng cách kết hợp một streaming store (vd. **Kafka**) với một stream processor (vd. **Flink**). Tạo DAG khi đó giống như dựng một **cỗ máy Rube Goldberg** phức tạp, với vô số topic và processing job nối với nhau. **Pulsar** đơn giản hóa đáng kể quy trình này bằng cách coi DAG là **một abstraction lõi của streaming**. Thay vì quản lý các luồng qua nhiều hệ thống, kỹ sư có thể định nghĩa streaming DAG **dưới dạng code bên trong một hệ thống duy nhất**.

## Micro-batch và true streaming   ^[fundamentals-of-data-engineering#s573]

Đã có một cuộc chiến kéo dài giữa cách tiếp cận micro-batch và true streaming. Về cơ bản, điều quan trọng là hiểu use case, yêu cầu hiệu năng và khả năng hiệu năng của framework đang xét.

**Micro-batch** là cách lấy một framework hướng batch và áp dụng nó vào tình huống streaming. Một micro-batch có thể chạy ở bất kỳ tần suất nào **từ mỗi hai phút tới mỗi giây**. Một số framework micro-batch (vd. **Apache Spark Streaming**) được thiết kế cho use case này và sẽ chạy tốt với tài nguyên được cấp phù hợp ở tần suất batch cao. (Thực ra, DBA và kỹ sư từ lâu đã dùng micro-batching với các database truyền thống hơn; việc này thường dẫn tới hiệu năng và mức tiêu thụ tài nguyên **khủng khiếp**.)

**True streaming** — các hệ như **Beam và Flink** — được thiết kế để xử lý **từng event một**. Tuy nhiên, điều này đi kèm **overhead đáng kể**. Cũng cần lưu ý rằng ngay cả trong các hệ true streaming, nhiều quy trình vẫn diễn ra theo batch: một quy trình enrichment cơ bản thêm dữ liệu vào từng event có thể trả từng event với latency thấp, nhưng một **triggered metric trên window** có thể chạy mỗi vài giây, mỗi vài phút, v.v.

**Câu hỏi quyết định.** Khi dùng window và trigger (tức là xử lý batch), tần suất window là bao nhiêu? Latency chấp nhận được là bao nhiêu? Nếu đang thu thập metric doanh số **Black Friday** công bố mỗi vài phút, micro-batch có lẽ là hoàn toàn ổn, miễn là đặt tần suất micro-batch phù hợp. Ngược lại, nếu team ops tính metric **mỗi giây** để phát hiện tấn công **DDoS**, có thể cần tới true streaming.

**Khi nào dùng cái nào?** Thẳng thắn mà nói, **không có câu trả lời phổ quát**. Thuật ngữ *micro-batch* hay bị dùng để hạ thấp các công nghệ đối thủ, nhưng nó có thể hoạt động hoàn toàn ổn cho use case của bạn và có thể **vượt trội ở nhiều khía cạnh** tùy nhu cầu. Nếu team đã có chuyên môn về Spark, bạn sẽ dựng được một giải pháp streaming Spark (micro-batch) cực kỳ nhanh.

Không gì thay thế được **chuyên môn domain và thử nghiệm thực tế**. Hãy nói chuyện với các chuyên gia có thể đưa ra ý kiến khách quan. Cũng có thể dễ dàng thử các phương án bằng cách dựng test trên hạ tầng cloud. Đồng thời, hãy cảnh giác với **benchmark giả tạo do vendor cung cấp**: vendor nổi tiếng hay chọn lọc benchmark và dựng các ví dụ nhân tạo không khớp với thực tế (nhắc lại phần bàn về benchmark ở Chương 4). Vendor thường cho thấy lợi thế khổng lồ trong kết quả benchmark nhưng không đạt được trong thế giới thực cho use case của bạn.

## Làm việc với ai   ^[fundamentals-of-data-engineering#s574-s576]

Query, transformation và modeling ảnh hưởng tới **mọi stakeholder** dọc data engineering lifecycle. Data engineer chịu trách nhiệm nhiều việc ở stage này. Từ góc độ kỹ thuật, data engineer thiết kế, xây và duy trì **integrity** của các hệ thống query và transform dữ liệu, đồng thời hiện thực data model trong hệ thống đó. Đây là stage **"full-contact"** nhất, nơi trọng tâm là tạo nhiều giá trị nhất có thể, cả về hệ thống vận hành tốt lẫn dữ liệu tin cậy, đáng tin.

**Upstream stakeholders.** Với transformation, stakeholder upstream có thể chia thành **hai nhóm lớn**: những người kiểm soát **định nghĩa business** và những người kiểm soát **hệ thống sinh dữ liệu**.

- Khi làm việc với upstream stakeholder về định nghĩa và logic business, cần biết các nguồn dữ liệu — chúng là gì, được dùng thế nào, và business logic cùng định nghĩa liên quan. Data engineer sẽ làm việc với kỹ sư phụ trách các source system này và business stakeholder giám sát các sản phẩm, ứng dụng bổ trợ. Data engineer có thể làm cùng "the business" và các stakeholder kỹ thuật trên một data model.
- Data engineer cần tham gia thiết kế data model và các cập nhật về sau do thay đổi business logic hoặc quy trình mới. Transformation thì **đủ dễ để làm** — chỉ cần viết query và đổ kết quả vào một bảng hay view. Làm cho chúng **vừa hiệu năng vừa có giá trị** với business lại là chuyện khác. Hãy luôn đặt yêu cầu và kỳ vọng của business lên hàng đầu khi transform dữ liệu.
- Stakeholder của hệ upstream muốn đảm bảo query và transformation của bạn **ảnh hưởng tối thiểu** tới hệ thống của họ. Hãy đảm bảo **giao tiếp hai chiều** về các thay đổi data model (vd. thay đổi cột và index) trong source system, vì chúng có thể ảnh hưởng trực tiếp tới query, transformation và analytical data model. Data engineer nên biết về các thay đổi schema, gồm thêm hoặc xóa field, đổi kiểu dữ liệu, và bất cứ thứ gì có thể ảnh hưởng đáng kể tới khả năng query và transform dữ liệu.

**Downstream stakeholders.** Transformation là nơi dữ liệu **bắt đầu mang lại lợi ích** cho downstream stakeholder — gồm nhiều người: data analyst, data scientist, ML engineer và "the business". Hãy cộng tác với họ để đảm bảo data model và transformation mà bạn cung cấp vừa **hiệu năng** vừa **hữu ích**. Về hiệu năng, query nên chạy nhanh nhất có thể theo cách hiệu quả chi phí nhất. *Hữu ích* nghĩa là gì? Analyst, data scientist và ML engineer có thể query một nguồn dữ liệu với niềm tin rằng dữ liệu có **chất lượng và độ đầy đủ cao nhất**, và có thể tích hợp vào workflow và data product của họ. Business có thể tin rằng dữ liệu đã transform là **chính xác và hành động được**.

## Undercurrents của query, modeling và transformation   ^[fundamentals-of-data-engineering#s577-s583]

Stage transformation là nơi dữ liệu biến đổi, chuyển hóa thành thứ hữu ích cho business. Vì có nhiều phần chuyển động, các undercurrent **đặc biệt then chốt** ở stage này.

**Security.** Query và transformation kết hợp các dataset khác biệt thành dataset mới. Ai có quyền truy cập dataset mới này? Nếu ai đó có quyền truy cập một dataset, hãy tiếp tục kiểm soát quyền truy cập ở mức **cột, dòng và cell** của dataset đó. Hãy để ý các **attack vector** nhắm vào database lúc query. Quyền read/write vào database phải được giám sát và kiểm soát chặt; quyền query vào database phải được kiểm soát giống như cách bình thường kiểm soát truy cập vào các hệ thống và môi trường của tổ chức. **Giấu credential**: tránh copy và dán password, access token hay credential khác vào code hoặc file không mã hóa. Thật đáng kinh ngạc khi thấy phổ biến tới mức nào code trong GitHub repository có username và password database dán thẳng vào codebase! Không cần nói cũng biết: đừng chia sẻ password với người khác. Cuối cùng, **không bao giờ để dữ liệu không được bảo vệ hay không mã hóa đi qua internet công cộng**.

**Data management.** Dù data management là thiết yếu ở stage source system (và mọi stage khác của lifecycle), nó **đặc biệt then chốt ở stage transformation**, vì transformation vốn tạo ra các dataset mới cần được quản lý.

- Như các stage khác, cần đưa mọi stakeholder vào data model và transformation và quản lý kỳ vọng của họ. Đảm bảo mọi người thống nhất **naming convention** khớp với định nghĩa business tương ứng của dữ liệu; naming convention đúng nên thể hiện qua tên field dễ hiểu. Người dùng cũng có thể tra **data catalog** để rõ hơn field nghĩa là gì, được tạo khi nào, ai duy trì dataset, và các thông tin liên quan khác.
- **Độ chính xác của định nghĩa** là then chốt ở stage transformation: transformation có tuân theo business logic mong đợi không? Ngày càng phổ biến khái niệm một **semantic layer hay metrics layer nằm độc lập với transformation**. Thay vì áp business logic bên trong transformation lúc runtime, sao không giữ các định nghĩa này thành một stage riêng trước tầng transformation? Dù vẫn còn sớm, hãy chờ đợi semantic layer và metrics layer ngày càng phổ biến trong data engineering và data management.
- Vì transformation liên quan tới việc biến đổi dữ liệu, cần đảm bảo dữ liệu đang dùng **không có lỗi và phản ánh ground truth**. Nếu **MDM** là lựa chọn khả thi ở công ty, hãy theo đuổi việc triển khai nó: conformed dimension và các transformation khác dựa vào MDM để giữ integrity gốc và ground truth của dữ liệu. Nếu không thể có MDM, hãy làm việc với upstream stakeholder kiểm soát dữ liệu để đảm bảo mọi dữ liệu đang transform là đúng và tuân thủ business logic đã thống nhất.
- Transformation có thể khiến khó biết một dataset được dẫn xuất ra sao. Chương 6 đã bàn data catalog; khi transform dữ liệu, công cụ **data lineage** trở nên vô giá. Chúng giúp cả data engineer — người phải hiểu các bước transformation trước khi tạo transformation mới — lẫn analyst — người cần hiểu dữ liệu đến từ đâu khi chạy query và dựng báo cáo.
- Cuối cùng, tuân thủ quy định ảnh hưởng thế nào tới data model và transformation? Các trường nhạy cảm có được **mask hoặc obfuscate** khi cần không? Có khả năng **xóa dữ liệu** theo yêu cầu xóa không? Việc theo dõi data lineage có cho phép thấy dữ liệu được dẫn xuất từ dữ liệu đã xóa, và chạy lại transformation để loại bỏ dữ liệu ở downstream của nguồn thô không?

**DataOps.** Với query và transformation, DataOps có **hai mối quan tâm: dữ liệu và hệ thống**. Cần giám sát và được cảnh báo khi có thay đổi hay bất thường ở hai mặt này. Lĩnh vực **data observability** đang bùng nổ, với trọng tâm lớn vào data reliability; thậm chí có một chức danh mới gọi là ***data reliability engineer***. Phần này nhấn mạnh data observability và data health ở stage query và transformation.

- **Phía dữ liệu.** Khi query dữ liệu, input và output có đúng không? Làm sao biết? Nếu query được lưu vào một bảng, schema có đúng không? Còn hình dạng dữ liệu và các thống kê liên quan như giá trị min/max, số lượng null, v.v.? Cần chạy **data-quality test** trên dataset đầu vào và dataset đã transform, để đảm bảo dữ liệu đáp ứng kỳ vọng của người dùng upstream và downstream. Nếu có vấn đề chất lượng dữ liệu trong transformation, cần có khả năng **gắn cờ vấn đề, rollback thay đổi và điều tra root cause**.
- **Phía Ops.** Hệ thống đang hoạt động thế nào? Giám sát các metric như **độ dài hàng đợi query, query concurrency, mức dùng memory, mức dùng storage, network latency và disk I/O**. Dùng dữ liệu metric để phát hiện nút thắt và các query hiệu năng kém, ứng viên cho refactor và tuning. Nếu query hoàn toàn ổn, bạn sẽ biết rõ cần tune chính database ở đâu (vd. cluster một bảng để lookup nhanh hơn); hoặc có thể cần nâng tài nguyên compute của database. Database cloud và SaaS ngày nay cho rất nhiều linh hoạt để nâng (và hạ) hệ thống nhanh chóng. Hãy tiếp cận dựa trên dữ liệu, dùng metric observability để xác định chính xác vấn đề nằm ở **query hay ở hệ thống**.
- **Chi phí.** Sự chuyển dịch sang analytical database dựa trên SaaS thay đổi **hồ sơ chi phí** của việc tiêu thụ dữ liệu. Thời data warehouse on-premises, hệ thống và license được mua trước, không có chi phí sử dụng thêm; data engineer truyền thống tập trung tối ưu hiệu năng để vắt tối đa giá trị từ khoản mua đắt đỏ. Còn data engineer làm việc với cloud data warehouse tính phí theo mức tiêu thụ cần tập trung vào **quản lý và tối ưu chi phí** — đó là thực hành ***FinOps*** (xem Chương 4).

**Data architecture.** Các quy tắc chung về data architecture tốt ở Chương 3 áp dụng cho stage transformation: xây hệ thống vững chắc có thể xử lý và transform dữ liệu mà không sụp đổ. Lựa chọn ingestion và storage sẽ **ảnh hưởng trực tiếp** tới khả năng của kiến trúc chung trong việc chạy query và transformation tin cậy. Nếu ingestion và storage phù hợp với pattern query và transformation, bạn sẽ ở vị thế tốt; ngược lại, nếu query và transformation không hợp với hệ upstream, bạn sẽ gặp "cả một thế giới đau khổ". Ví dụ, tác giả thường thấy team dữ liệu dùng sai data pipeline và database cho công việc: một team có thể nối một **data pipeline real-time vào RDBMS hoặc Elasticsearch** rồi dùng nó làm data warehouse. Các hệ này không được tối ưu cho OLAP query tổng hợp khối lượng lớn và sẽ **sụp đổ** dưới workload đó. Team dữ liệu này rõ ràng không hiểu lựa chọn kiến trúc của họ sẽ ảnh hưởng tới hiệu năng query thế nào. Hãy dành thời gian hiểu trade-off vốn có trong lựa chọn kiến trúc; rõ ràng về cách data model sẽ làm việc với hệ ingestion và storage, và query sẽ chạy ra sao.

**Orchestration.** Team dữ liệu thường quản lý transformation pipeline bằng lịch đơn giản **theo thời gian** — vd. cron job. Cách này chạy khá ổn lúc đầu nhưng trở thành **ác mộng** khi workflow ngày càng phức tạp. Hãy dùng orchestration để quản lý pipeline phức tạp theo cách tiếp cận **dựa trên dependency**. Orchestration cũng là **"keo"** cho phép lắp ráp các pipeline trải qua nhiều hệ thống.

**Software engineering.** Khi viết code transformation, có thể dùng nhiều ngôn ngữ — như SQL, Python và các ngôn ngữ dựa trên JVM — trên các nền tảng từ data warehouse tới cluster tính toán phân tán, và mọi thứ ở giữa. Mỗi ngôn ngữ và nền tảng có điểm mạnh và "tật" riêng, nên cần biết **best practice** của công cụ mình dùng. Ví dụ, có thể viết data transformation bằng Python, chạy trên một hệ phân tán như **Spark hoặc Dask**. Khi chạy transformation, bạn có đang dùng UDF trong khi một hàm native có thể tốt hơn nhiều không? Tác giả đã thấy các trường hợp UDF viết kém, chậm chạp được thay bằng một **lệnh SQL built-in**, cho cải thiện hiệu năng **tức thì và ngoạn mục**.

- **Analytics engineering.** Sự trỗi dậy của analytics engineering mang các thực hành software engineering tới người dùng cuối, với khái niệm ***analytics as code***. Các công cụ transformation của analytics engineering như **dbt** đã bùng nổ về độ phổ biến, cho analyst và data scientist khả năng viết transformation trong database bằng SQL, **không cần DBA hay data engineer can thiệp trực tiếp**. Khi đó, data engineer chịu trách nhiệm dựng **code repository và CI/CD pipeline** mà analyst và data scientist dùng. Đây là một **thay đổi lớn** trong vai trò data engineer — người trước đây xây và quản lý hạ tầng bên dưới và tạo các data transformation. Khi công cụ dữ liệu hạ thấp rào cản gia nhập và ngày càng được dân chủ hóa trong các team dữ liệu, sẽ thú vị khi xem workflow của các team thay đổi thế nào.
- **Công cụ low-code GUI.** Dùng một công cụ low-code dựa trên GUI, bạn sẽ có các hình ảnh trực quan hữu ích về workflow transformation, nhưng vẫn cần hiểu chuyện gì diễn ra bên dưới. Các công cụ transformation GUI này thường sinh SQL hoặc ngôn ngữ khác phía sau. Dù mục đích của công cụ low-code là giảm bớt nhu cầu dính vào chi tiết cấp thấp, hiểu code phía sau sẽ giúp **debug và tối ưu hiệu năng**. Mù quáng giả định công cụ sinh ra code hiệu năng tốt là một **sai lầm**.
- Tác giả gợi ý data engineer đặc biệt chú ý best practice software engineering ở stage query và transformation. Dù rất hấp dẫn khi chỉ việc ném thêm tài nguyên xử lý vào một dataset, biết cách **viết code sạch, hiệu năng tốt** là cách tiếp cận tốt hơn nhiều.

## Kết luận chương 8   ^[fundamentals-of-data-engineering#s584]

Transformation nằm ở **trái tim của data pipeline**. Điều then chốt là luôn nhớ mục đích của transformation. Rốt cuộc, kỹ sư không được thuê để chơi với những "đồ chơi" công nghệ mới nhất mà để **phục vụ khách hàng** của họ. Transformation là nơi dữ liệu tạo ra **giá trị và ROI** cho business.

Quan điểm của tác giả là có thể **vừa** áp dụng các công nghệ transformation hấp dẫn **vừa** phục vụ stakeholder. Chương 11 nói về ***live data stack***, về cơ bản là tái cấu hình data stack quanh streaming data ingestion và đưa workflow transformation lại gần chính các ứng dụng source system. Các team kỹ sư nghĩ về dữ liệu real-time như **công nghệ vì công nghệ** sẽ lặp lại sai lầm của kỷ nguyên big data. Nhưng thực tế, phần lớn tổ chức mà tác giả làm việc cùng đều có use case business sẽ hưởng lợi từ dữ liệu streaming. Then chốt là **xác định các use case này và tập trung vào giá trị trước** khi chọn công nghệ và hệ thống phức tạp.

Khi bước sang stage serving của data engineering lifecycle ở Chương 9, hãy suy ngẫm về công nghệ như một **công cụ để hiện thực mục tiêu tổ chức**. Nếu đang là data engineer, hãy nghĩ xem cải tiến hệ thống transformation có thể giúp phục vụ khách hàng cuối tốt hơn thế nào. Nếu mới bắt đầu con đường data engineering, hãy nghĩ về những loại bài toán business mà bạn muốn giải quyết bằng công nghệ.

## Liên kết
- [[#Transformation là gì và khác query thế nào]] **PREREQUISITE_OF** → [[#Batch transformation và distributed join]] — định nghĩa persist + độ phức tạp trước khi đi vào pattern batch
- [[#Ví dụ: transformation trong Spark]] **EXAMPLE_OF** → [[#Batch transformation và distributed join]] — job Spark có bước shuffle cho join
- [[#Ví dụ: transformation trong Spark]] **EXAMPLE_OF** → [[#Công cụ transformation dựa trên SQL và code]] — kết hợp dataframe Spark với câu SQL filter
- [[#MapReduce và thời hậu MapReduce]] **EXPLAINS** → [[#Batch transformation và distributed join]] — pattern map/shuffle/reduce là nền của distributed join
- [[#View và materialized view]] **USES** → [[#Update patterns]] — view/materialized view trình bày trạng thái dedupe hiện tại cho pattern insert-only
- [[#Update patterns]] **CONTRASTS_WITH** → [[#Schema updates]] — columnar: update dữ liệu khó, update schema dễ
- [[#Federated query và data virtualization]] **CONTRASTS_WITH** → [[#View và materialized view]] — virtualization không lưu dữ liệu nội bộ, kéo từ nguồn mỗi lần query
- [[#Micro-batch và true streaming]] **DETAILS** → [[#Streaming transformation và processing]] — chọn cách hiện thực streaming transformation
- [[#Business logic và derived data]] **APPLIES_RULE** → [[#ETL, ELT và data pipeline]] — derived metric trong ETL script khó giữ nhất quán khi logic đổi
- [[#Undercurrents của query, modeling và transformation]] **APPLIES_RULE** → [[#Business logic và derived data]] — data management đòi độ chính xác định nghĩa, semantic/metrics layer
- [[#Làm việc với ai]] **CONSUMES** → [[#Business logic và derived data]] — upstream cung cấp định nghĩa business mà transformation hiện thực

## Key Takeaways
- Transformation khác query ở chỗ lưu kết quả và quản lý độ phức tạp; dựa vào orchestration.
- Distributed join: ưu tiên broadcast join (prefilter, reorder), shuffle hash join khi cả hai bảng lớn.
- ETL/ELT nên là lựa chọn ở mức từng pipeline; ELT không kế hoạch trên data lake dẫn tới data swamp.
- Dùng SQL khi được, Spark/code khi SQL quá khó/khó đọc hoặc cần thư viện; với Spark: filter sớm, dùng core API, cẩn thận Python UDF, xen SQL.
- Update pattern trên columnar: tránh insert từng row và merge real-time từ CDC; hiểu COW, partitioning/clustering.
- View/materialized view/federation/virtualization ảo hoá kết quả; virtualization không giải quyết tải lên production.
- Micro-batch vs true streaming tuỳ latency và window — thử nghiệm thực tế, đừng tin benchmark vendor.

## Liên quan
- [[queries]] — phần đầu chương 8; materialized view được nhắc ở đó như cách prejoin và cache query
- [[data-modeling]] — phần giữa chương 8; transformation hiện thực logic của data model (star schema, conformed dimension)
- [[serving-data]] — semantic và metrics layer được bàn chi tiết ở chương 9
- [[future-of-data-engineering]] — live data stack ở chương 11
- [[data-architecture-concepts-and-types]] — ETL vs ELT trong data warehouse và data mesh từ chương 3
- [[choosing-data-technologies]] — FinOps từ chương 4
- [[build-buy-monolith-serverless]] — cảnh báo về benchmark vendor ở chương 4
- [[de-lifecycle-undercurrents]] — orchestration được giới thiệu ở chương 2

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 8
