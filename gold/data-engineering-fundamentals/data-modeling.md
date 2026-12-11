---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s526-s550]
updated: 2026-12-03
---

# Data modeling: từ conceptual model tới Inmon, Kimball, Data Vault, wide table và streaming

Data modeling là chọn có chủ đích một cấu trúc dữ liệu nhất quán phản ánh mục tiêu và business logic của tổ chức. Bài này trình bày phần Data Modeling của chương 8: định nghĩa data model, ba mức conceptual/logical/physical và grain, normalization (1NF-3NF), các kỹ thuật batch (Inmon, Kimball với fact/dimension/SCD/star schema, Data Vault, wide table), hệ quả của việc không model, và hiện trạng modeling dữ liệu streaming.

## Vì sao data modeling quan trọng   ^[fundamentals-of-data-engineering#s526]

Tác giả thấy data modeling bị bỏ qua thường xuyên tới mức đáng lo. Nhiều data team lao vào xây hệ thống dữ liệu mà không có "game plan" nào để tổ chức dữ liệu theo cách hữu ích cho business — và đó là một sai lầm. Một kiến trúc dữ liệu được xây dựng tốt phải phản ánh mục tiêu và business logic của tổ chức đang dựa vào dữ liệu đó. Data modeling chính là việc **chọn có chủ đích một cấu trúc nhất quán** cho dữ liệu, và là bước then chốt để dữ liệu trở nên hữu ích cho business.

**Một thực hành có từ nhiều thập kỷ.** Data modeling đã tồn tại dưới dạng này hay dạng khác từ lâu. Các kỹ thuật normalization (xem mục [[#Normalization]]) được dùng để model dữ liệu từ những ngày đầu của RDBMS; các kỹ thuật modeling cho data warehouse có từ ít nhất đầu thập niên 1990, có thể còn sớm hơn.

**Con lắc công nghệ.** Như con lắc công nghệ thường dao động, data modeling trở nên hơi "lỗi mốt" vào đầu tới giữa thập niên 2010. Sự trỗi dậy của data lake 1.0, NoSQL và các hệ big data cho phép kỹ sư bỏ qua data modeling truyền thống — đôi khi vì lợi ích hiệu năng chính đáng. Nhưng những lần khác, việc thiếu modeling chặt chẽ tạo ra **data swamp**, kèm rất nhiều dữ liệu dư thừa, lệch nhau, hoặc đơn giản là sai.

**Con lắc đang quay lại.** Ngày nay con lắc có vẻ đang quay về phía data modeling. Sự phổ biến ngày càng tăng của data management — đặc biệt data governance và data quality — đang đẩy nhu cầu về business logic nhất quán. Vị thế của dữ liệu trong công ty tăng vọt khiến người ta ngày càng nhận ra modeling là then chốt để hiện thực hoá giá trị ở các tầng cao của kim tự tháp Data Science Hierarchy of Needs. Dù vậy, tác giả tin rằng cần **paradigm mới** để thực sự đáp ứng nhu cầu của dữ liệu streaming và ML. Phần này khảo sát các kỹ thuật data modeling chủ lưu hiện nay và bàn ngắn về tương lai của data modeling.

## Data model là gì   ^[fundamentals-of-data-engineering#s527]

**Định nghĩa.** Một *data model* thể hiện cách dữ liệu liên hệ với thế giới thực. Nó phản ánh dữ liệu phải được cấu trúc và chuẩn hoá ra sao để phản ánh tốt nhất các quy trình, định nghĩa, workflow và logic của tổ chức. Một data model tốt nắm được cách giao tiếp và công việc chảy tự nhiên trong tổ chức; ngược lại, data model kém (hoặc không có) thì lộn xộn, khó hiểu và thiếu nhất quán.

**Như một thói quen vệ sinh tốt.** Một số người làm dữ liệu coi data modeling là tẻ nhạt và chỉ dành cho "doanh nghiệp lớn". Giống phần lớn thói quen vệ sinh tốt — như dùng chỉ nha khoa hay ngủ đủ giấc — data modeling được thừa nhận là nên làm nhưng thực tế thường bị bỏ qua. Lý tưởng nhất, mọi tổ chức nên model dữ liệu của mình, dù chỉ để đảm bảo business logic và rule được chuyển xuống tầng dữ liệu.

**Gắn với business outcome.** Khi model dữ liệu, điều then chốt là tập trung vào việc chuyển model thành kết quả kinh doanh: data model tốt phải tương quan với các quyết định kinh doanh có tác động. Ví dụ *customer* có thể mang nghĩa khác nhau với các bộ phận khác nhau trong cùng công ty. Người đã mua hàng trong 30 ngày qua có phải là customer? Còn người không mua trong sáu tháng hay một năm qua thì sao? Định nghĩa và model cẩn thận dữ liệu khách hàng này có thể tác động rất lớn tới các báo cáo downstream về hành vi khách hàng, hoặc tới việc xây churn model — nơi thời gian kể từ lần mua cuối là một biến quan trọng.

**Định nghĩa nhất quán.** Một data model tốt chứa các định nghĩa nhất quán. Thực tế, định nghĩa thường rất lộn xộn trong một công ty; sách gợi người đọc tự nghĩ xem trong công ty mình có khái niệm hay thuật ngữ nào mang nghĩa khác nhau với những người khác nhau.

**Phạm vi.** Phần này tập trung chủ yếu vào batch data modeling, vì đó là nơi phần lớn kỹ thuật data modeling ra đời; sách cũng xem xét một số cách tiếp cận để model dữ liệu streaming và các cân nhắc chung khi modeling.

## Conceptual, logical, physical model và grain   ^[fundamentals-of-data-engineering#s528-s531]

Khi model dữ liệu, ý tưởng là đi từ khái niệm modeling trừu tượng tới triển khai cụ thể. Trên dải liên tục này (Figure 8-12 của sách: conceptual → logical → physical) có ba loại data model chính, và chúng là nền tảng cho các kỹ thuật modeling được mô tả trong chương:

| Mức | Nội dung |
| --- | --- |
| Conceptual | Business logic và rule, mô tả dữ liệu của hệ thống (schema, table, field: tên và kiểu). Nên vẽ **ER diagram** (vd. liên hệ customer ID, tên, địa chỉ, orders) |
| Logical | Chi tiết hơn cách conceptual model được hiện thực: kiểu dữ liệu của customer ID, tên, địa chỉ; xác định primary key và foreign key |
| Physical | Cách logical model được triển khai trong một hệ database cụ thể: database, schema, table, chi tiết cấu hình |

Diễn giải thêm từng mức:
- **Conceptual**: khi tạo conceptual model, thường rất hữu ích nếu trực quan hoá nó bằng entity-relationship (ER) diagram — công cụ chuẩn để thể hiện quan hệ giữa các thực thể trong dữ liệu (orders, customers, products…). Ví dụ một ER diagram có thể mã hoá mối liên hệ giữa customer ID, tên khách hàng, địa chỉ khách hàng và các đơn hàng của khách. Sách rất khuyến khích trực quan hoá quan hệ thực thể để thiết kế một conceptual model nhất quán.
- **Logical**: thêm rất nhiều chi tiết về cách conceptual model sẽ được triển khai trong thực tế — vd. thông tin về kiểu dữ liệu của customer ID, tên và địa chỉ khách hàng — và vạch ra primary key, foreign key.
- **Physical**: định nghĩa logical model sẽ được triển khai thế nào trong một hệ database: thêm database, schema và table cụ thể, kèm các chi tiết cấu hình.

**Modeling là "full-contact sport".** Data modeling thành công cần business stakeholder tham gia ngay từ khởi đầu. Kỹ sư cần lấy được định nghĩa và mục tiêu kinh doanh cho dữ liệu. Modeling phải là một môn "đối kháng toàn diện" với mục tiêu cung cấp cho business dữ liệu chất lượng để có insight hành động được và tự động hoá thông minh — một thực hành mà mọi người phải liên tục tham gia.

**Grain.** Một cân nhắc quan trọng khác là *grain* của dữ liệu — độ phân giải mà dữ liệu được lưu và query. Grain thường ở mức primary key của bảng, như customer ID, order ID, product ID; và thường đi kèm date hoặc timestamp để tăng độ chính xác.

**Ví dụ về grain.** Giả sử một công ty vừa bắt đầu triển khai báo cáo BI. Công ty đủ nhỏ để cùng một người vừa làm data engineer vừa làm analyst. Một yêu cầu đến: làm báo cáo tóm tắt đơn hàng của khách theo ngày — liệt kê mọi khách đã đặt hàng, số đơn họ đặt trong ngày và tổng số tiền họ chi.
- Báo cáo này vốn có grain thô: không có chi tiết chi tiêu theo từng đơn hay các item trong mỗi đơn. Người kỹ sư/analyst dễ bị cám dỗ ingest dữ liệu từ database orders production rồi rút gọn thành một bảng báo cáo chỉ có dữ liệu tổng hợp cơ bản mà báo cáo cần. Nhưng khi có yêu cầu báo cáo tổng hợp chi tiết hơn, họ sẽ phải làm lại từ đầu.
- Vì thực ra người kỹ sư khá giàu kinh nghiệm, họ chọn tạo các bảng có dữ liệu chi tiết về đơn hàng: từng đơn, từng item, giá item, item ID… — về cơ bản chứa mọi chi tiết đơn hàng. Grain là mức **customer-order**. Dữ liệu này có thể phân tích nguyên trạng hoặc tổng hợp lên thành thống kê về hoạt động đặt hàng.

**Quy tắc chung**: cố gắng model dữ liệu ở **grain thấp nhất có thể**. Từ đó tổng hợp lên rất dễ; chiều ngược lại thì không — chi tiết đã bị tổng hợp mất thì nói chung không thể khôi phục.

## Normalization   ^[fundamentals-of-data-engineering#s532-s536]

**Định nghĩa.** *Normalization* là một thực hành data modeling trong database, kiểm soát chặt chẽ quan hệ giữa các bảng và cột trong database. Mục tiêu là loại bỏ dư thừa dữ liệu trong database và đảm bảo referential integrity — về cơ bản là nguyên tắc *don't repeat yourself* (DRY) áp dụng cho dữ liệu (sách dẫn *The Pragmatic Programmer* của David Thomas và Andrew Hunt để đọc thêm về DRY). Normalization thường áp dụng cho relational database gồm các bảng có row và column (trong mục này sách dùng *column* và *field* thay thế cho nhau). Nó được nhà tiên phong relational database **Edgar Codd** đưa ra đầu thập niên 1970.

Codd nêu bốn mục tiêu chính của normalization (trích bài "Further Normalization of the Data Base Relational Model", IBM Research Laboratory, 1971):
- giải phóng tập quan hệ khỏi các phụ thuộc không mong muốn khi insert, update và delete;
- giảm nhu cầu tái cấu trúc tập quan hệ khi có loại dữ liệu mới được đưa vào, nhờ đó kéo dài tuổi thọ của chương trình ứng dụng;
- làm relational model mang nhiều thông tin hơn với người dùng;
- làm tập quan hệ trung lập với thống kê query, vì các thống kê này có thể thay đổi theo thời gian.

Codd đưa ra khái niệm *normal form*. Các normal form tuần tự — mỗi form bao gồm điều kiện của các form trước. Sách mô tả ba normal form đầu của Codd:

| Form | Điều kiện |
| --- | --- |
| Denormalized | Không chuẩn hoá; cho phép dữ liệu lồng và dư thừa |
| 1NF | Mỗi cột duy nhất và chỉ chứa một giá trị; bảng có unique primary key |
| 2NF | 1NF + loại bỏ partial dependency |
| 3NF | 2NF + mỗi bảng chỉ chứa field liên quan tới primary key, không có transitive dependency |

**Giải nghĩa thuật ngữ.**
- **Unique primary key** là một field hoặc tập nhiều field xác định duy nhất các row trong bảng. Mỗi giá trị key xuất hiện tối đa một lần — nếu không, một giá trị sẽ ánh xạ tới nhiều row. Vì thế mọi giá trị khác trong một row đều phụ thuộc vào (xác định được từ) key.
- **Partial dependency** xảy ra khi một tập con các field của composite key có thể xác định một cột non-key của bảng; nó chỉ có thể xuất hiện khi primary key là composite.
- **Transitive dependency** xảy ra khi một field non-key phụ thuộc vào một field non-key khác.

**Các bước chuẩn hoá trên ví dụ ecommerce** (đơn hàng của khách, Table 8-1 tới 8-8; bảng nguyên văn ở cuối mục):
1. **Denormalized** — `OrderDetail` (Table 8-1) có năm field, primary key là `OrderID`. Field `OrderItems` chứa một object lồng với hai SKU kèm price, quantity và name.
2. **Lên 1NF** — chuyển `OrderItems` thành bốn field `Sku`, `Price`, `Quantity`, `ProductName` (Table 8-2): giờ không field nào chứa dữ liệu lặp hay lồng. Vấn đề là bảng mất unique primary key: giá trị 100 xuất hiện trong cột `OrderID` ở hai row khác nhau. Một mẫu lớn hơn (Table 8-3) cho thấy rõ tình huống. Để có unique primary (composite) key, đánh số các dòng trong mỗi đơn bằng cột `LineItemNumber` (Table 8-4): composite key (`OrderID`, `LineItemNumber`) giờ là unique primary key.
3. **Lên 2NF** — phải đảm bảo không còn partial dependency, tức cột non-key bị xác định hoàn toàn bởi một tập con của composite key. Ở đây ba cột cuối (`CustomerID`, `CustomerName`, `OrderDate`) được xác định bởi số đơn hàng. Cách sửa: tách `OrderDetail` thành `Orders` (Table 8-5) và `OrderLineItem` (Table 8-6). Composite key (`OrderID`, `LineItemNumber`) là unique primary key của `OrderLineItem`, còn `OrderID` là primary key của `Orders`.
4. **Lên 3NF** — trong `OrderLineItem`, `Sku` quyết định `ProductName`: `Sku` phụ thuộc composite key, và `ProductName` phụ thuộc `Sku` — đây là transitive dependency. Tách `OrderLineItem` thành `OrderLineItem` (Table 8-7) và `Skus` (Table 8-8). Giờ cả `OrderLineItem` và `Skus` đều ở 3NF. Sách để lại câu hỏi cho người đọc: `Orders` **chưa** thoả 3NF — có transitive dependency nào, và sửa thế nào?

**Normal form cao hơn và mức chuẩn hoá nên dùng.** Còn các normal form khác (tới 6NF trong hệ Boyce-Codd) nhưng ít phổ biến hơn nhiều so với ba form đầu. Một database thường được coi là normalized khi ở 3NF — đó cũng là quy ước sách dùng. Mức chuẩn hoá nên áp dụng tuỳ use case; không có giải pháp một-cỡ-cho-tất-cả, đặc biệt ở các database mà một mức denormalization mang lại lợi thế hiệu năng. Dù denormalization có vẻ là antipattern, nó phổ biến trong nhiều hệ OLAP lưu dữ liệu semistructured. Sách khuyên nghiên cứu các quy ước normalization và best practice của database để chọn chiến lược phù hợp.

**Ví dụ chuẩn hoá trong sách (nguyên văn):**

_Table 8-1._ _`OrderDetail`_

|**`OrderID`**|**`OrderItems`**|**`CustomerID`**|**`CustomerName`**|**`OrderDate`**|
|---|---|---|---|---|
|`100`|`[{`<br> **`"sku"`**`: 1,`<br> **`"price"`**`: 50,`<br> **`"quantity"`**`: 1,`<br> **`"name:"`**`: "Thingamajig"`<br>`}, {`<br> **`"sku"`**`: 2,`<br> **`"price"`**`: 25,`<br> **`"quantity"`**`: 2,`<br> **`"name:"`**`: "Whatchamacallit"`<br>`}]`|`5`|`Joe Reis`|`2022-03-01`|

_Table 8-2._ _`OrderDetail` without repeats or nested data_

|**`OrderID`**|**`Sku`**|**`Price`**|**`Quantity`**|**`ProductName`**|**`CustomerID`**|**`CustomerName`**|**`OrderDate`**|
|---|---|---|---|---|---|---|---|
|`100`|`1`|`50`|`1`|`Thingamajig`|`5`|`Joe Reis`|`2022-03-01`|
|`100`|`2`|`25`|`2`|`Whatchamacallit`|`5`|`Joe Reis`|`2022-03-01`|

_Table 8-3._ _`OrderDetail` with a larger sample_

|**`OrderID`**|**`Sku`**|**`Price`**|**`Quantity`**|**`ProductName`**|**`CustomerID`**|**`CustomerName`**|**`OrderDate`**|
|---|---|---|---|---|---|---|---|
|`100`|`1`|`50`|`1`|`Thingamajig`|`5`|`Joe Reis`|`2022-03-01`|
|`100`|`2`|`25`|`2`|`Whatchamacallit`|`5`|`Joe Reis`|`2022-03-01`|
|`101`|`3`|`75`|`1`|`Whozeewhatzit`|`7`|`Matt Housley`|`2022-03-01`|
|`102`|`1`|`50`|`1`|`Thingamajig`|`7`|`Matt Housley`|`2022-03-01`|

_Table 8-4._ _`OrderDetail` with_ _`LineItemNumber` column_

|**`Order`**|**`LineItem`**|**`Sku`**|**`Price`**|**`Quantity`**|**`Product`**|**`Customer`**|**`Customer`**|**`OrderDate`**|
|---|---|---|---|---|---|---|---|---|
|**`ID`**|**`Number`**||||**`Name`**|**`ID`**|**`Name`**||
|`100`|`1`|`1`|`50`|`1`|`Thingama`<br>`jig`|`5`|`Joe Reis`|`2022-03-01`|
|`100`|`2`|`2`|`25`|`2`|`Whatchama`<br>`callit`|`5`|`Joe Reis`|`2022-03-01`|
|`101`|`1`|`3`|`75`|`1`|`Whozee`<br>`whatzit`|`7`|`Matt`<br>`Housley`|`2022-03-01`|
|`102`|`1`|`1`|`50`|`1`|`Thingama`<br>`jig`|`7`|`Matt`<br>`Housley`|`2022-03-01`|

_Table 8-5._ _`Orders`_

|**`OrderID`**|**`CustomerID`**|**`CustomerName`**|**`OrderDate`**|
|---|---|---|---|
|`100`|`5`|`Joe Reis`|`2022-03-01`|
|`101`|`7`|`Matt Housley`|`2022-03-01`|
|`102`|`7`|`Matt Housley`|`2022-03-01`|

_Table 8-6._ _`OrderLineItem`_

|**`OrderID`**|**`LineItemNumber`**|**`Sku`**|**`Price`**|**`Quantity`**|**`ProductName`**|
|---|---|---|---|---|---|
|`100`|`1`|`1`|`50`|`1`|`Thingamajig`|
|`100`|`2`|`2`|`25`|`2`|`Whatchamacallit`|
|`101`|`1`|`3`|`75`|`1`|`Whozeewhatzit`|
|`102`|`1`|`1`|`50`|`1`|`Thingamajig`|

_Table 8-7._ _`OrderLineItem`_

|**`OrderID`**|**`LineItemNumber`**|**`Sku`**|**`Price`**|**`Quantity`**|
|---|---|---|---|---|
|`100`|`1`|`1`|`50`|`1`|
|`100`|`2`|`2`|`25`|`2`|
|`101`|`1`|`3`|`75`|`1`|
|`102`|`1`|`1`|`50`|`1`|

_Table 8-8._ _`Skus`_

|**`Sku`**|**`ProductName`**|
|---|---|
|`1`|`Thingamajig`|
|`2`|`Whatchamacallit`|
|`3`|`Whozeewhatzit`|

## Các kỹ thuật modeling dữ liệu phân tích batch   ^[fundamentals-of-data-engineering#s537]

Khi nói về data modeling cho data lake hay data warehouse, nên giả định rằng dữ liệu thô có nhiều dạng (vd. structured và semistructured), nhưng **output là một data model có cấu trúc gồm row và column**. Trong các môi trường này có nhiều cách tiếp cận modeling; ba cách lớn mà bạn nhiều khả năng sẽ gặp là **Kimball, Inmon và Data Vault**.

Trong thực tế, một số kỹ thuật có thể kết hợp — ví dụ tác giả thấy vài data team bắt đầu với Data Vault rồi thêm một star schema Kimball bên cạnh. Sách cũng xem xét các model rộng và denormalized (wide table) cùng những kỹ thuật batch khác nên có trong "kho vũ khí". Khi bàn mỗi kỹ thuật, ví dụ xuyên suốt là model các giao dịch xảy ra trong một hệ thống đặt hàng ecommerce.

Phần trình bày ba cách đầu — Inmon, Kimball và Data Vault — chỉ là sơ lược và khó nói hết độ phức tạp và sắc thái của từng cách. Cuối mỗi phần sách liệt kê các cuốn kinh điển của người sáng tạo ra chúng; với data engineer, đó là sách **phải đọc**, dù chỉ để hiểu vì sao và bằng cách nào data modeling là trung tâm của dữ liệu phân tích batch.

## Inmon   ^[fundamentals-of-data-engineering#s538-s542]

**Bối cảnh.** "Cha đẻ của data warehouse", **Bill Inmon**, tạo ra cách tiếp cận data modeling của mình năm 1989. Trước khi có data warehouse, việc phân tích thường chạy thẳng trên chính hệ nguồn, với hệ quả hiển nhiên là các query chạy lâu làm nghẽn database giao dịch production. Mục tiêu của data warehouse là **tách hệ nguồn khỏi hệ phân tích**.

**Định nghĩa của Inmon** (trích *Building the Data Warehouse*, Wiley 2005): data warehouse là một tập dữ liệu *subject-oriented, integrated, nonvolatile và time-variant* phục vụ các quyết định của quản lý. Data warehouse chứa dữ liệu doanh nghiệp chi tiết (granular), và dữ liệu trong đó dùng được cho nhiều mục đích khác nhau — kể cả "nằm chờ" những yêu cầu tương lai mà hôm nay chưa ai biết. Bốn phần then chốt:

| Đặc tính | Nghĩa |
| --- | --- |
| Subject-oriented | Tập trung vào một chủ đề (sales, marketing); logical model chứa mọi chi tiết của chủ đề: business key, quan hệ, thuộc tính |
| Integrated | Dữ liệu từ nhiều nguồn được hợp nhất và chuẩn hoá — Inmon coi đây là khía cạnh quan trọng nhất: dữ liệu được chuyển đổi, định dạng lại, sắp xếp lại, tổng hợp để có "một hình ảnh vật lý duy nhất của doanh nghiệp" |
| Nonvolatile | Dữ liệu không đổi sau khi lưu |
| Time-variant | Có thể query nhiều khoảng thời gian; về lý thuyết query được dữ liệu gốc chừng nào lịch sử storage còn |

**Bốn phần ảnh hưởng tới model ra sao.** Trước hết logical model phải tập trung vào một lĩnh vực cụ thể — nếu *subject orientation* là "sales" thì logical model chứa mọi chi tiết liên quan tới sales: business key, quan hệ, thuộc tính… Tiếp theo các chi tiết này được *integrated* vào một data model hợp nhất và chuẩn hoá cao. Cuối cùng dữ liệu được lưu nguyên trạng theo cách *nonvolatile* và *time-variant*, nghĩa là (về lý thuyết) có thể query dữ liệu gốc chừng nào lịch sử storage còn cho phép. Data warehouse Inmon phải tuân thủ nghiêm cả bốn phần này *để phục vụ quyết định của quản lý* — một điểm tinh tế, nhưng nó định vị data warehouse cho **analytics, không phải OLTP**.

**Integration là quan trọng nhất.** Inmon viết rằng đặc tính nổi bật thứ hai của data warehouse là tính tích hợp, và trong mọi khía cạnh, integration là quan trọng nhất: dữ liệu được nạp từ nhiều nguồn rời rạc; khi nạp, nó được chuyển đổi, định dạng lại, sắp xếp lại, tổng hợp…; kết quả là một khi đã nằm trong warehouse, dữ liệu có "một hình ảnh vật lý duy nhất của doanh nghiệp".

**Cách xây warehouse Inmon.** Dữ liệu được tích hợp từ khắp tổ chức vào một ER model chi tiết, chuẩn hoá cao, với sự nhấn mạnh không ngừng vào **ETL**. Do bản chất subject-oriented, warehouse Inmon gồm các database nguồn và hệ thông tin chủ chốt mà tổ chức dùng. Dữ liệu từ các hệ nguồn kinh doanh chính được ingest và tích hợp vào một warehouse chuẩn hoá cao (**3NF**) — thường rất giống cấu trúc chuẩn hoá của chính hệ nguồn; dữ liệu được đưa vào dần dần, bắt đầu từ các vùng nghiệp vụ ưu tiên cao nhất. Yêu cầu chuẩn hoá nghiêm ngặt đảm bảo trùng lặp ít nhất có thể, dẫn tới ít lỗi phân tích downstream hơn vì dữ liệu không bị lệch hay dư thừa. Warehouse là **"single source of truth"**, phục vụ nhu cầu thông tin của toàn business. Dữ liệu được trình bày cho báo cáo và phân tích downstream qua các **data mart** theo business và bộ phận, và các data mart này có thể denormalized.

**Ví dụ ecommerce (Figure 8-13).** Hệ nguồn là orders, inventory và marketing. Dữ liệu từ các hệ này được ETL vào data warehouse và lưu ở 3NF; lý tưởng là warehouse bao quát toàn bộ thông tin của business. Để phục vụ yêu cầu thông tin riêng của từng bộ phận, các tiến trình ETL lấy dữ liệu từ warehouse, transform và đặt vào các data mart downstream để xem trong báo cáo. Một lựa chọn phổ biến để model dữ liệu trong data mart là star schema (xem [[#Kimball: fact, dimension và star schema]]), dù bất kỳ data model nào cung cấp thông tin dễ truy cập cũng phù hợp. Trong ví dụ, sales, marketing và purchasing mỗi bên có star schema riêng, được nạp từ dữ liệu chi tiết trong warehouse ở upstream — cho phép mỗi bộ phận có cấu trúc dữ liệu riêng, tối ưu cho nhu cầu cụ thể của mình.

**Inmon hôm nay.** Inmon tiếp tục đổi mới trong lĩnh vực data warehouse, hiện tập trung vào textual ETL trong data warehouse. Ông viết rất nhiều: hơn 60 cuốn sách và vô số bài báo; sách của ông được liệt kê ở mục "Additional Resources" (trang 335).

## Kimball: fact, dimension và star schema   ^[fundamentals-of-data-engineering#s543]

**Đầu kia của phổ.** Nếu data modeling có các phổ, Kimball nằm hẳn ở đầu đối diện Inmon. Được **Ralph Kimball** tạo ra đầu thập niên 1990, cách tiếp cận này ít nhấn mạnh normalization, và trong một số trường hợp chấp nhận denormalization. Về khác biệt giữa data warehouse và data mart, Inmon nói: "A data mart is never a substitute for a data warehouse."

Trong khi Inmon tích hợp dữ liệu toàn business trong data warehouse rồi phục vụ analytics theo bộ phận qua data mart, model Kimball là **bottom-up**: khuyến khích model và phục vụ analytics của bộ phận hay business ngay trong data warehouse (Inmon cho rằng cách này làm lệch định nghĩa data warehouse). Cách của Kimball thực chất biến data mart thành chính data warehouse. Điều này có thể cho phép lặp và model nhanh hơn Inmon, đổi lại là tích hợp dữ liệu có thể lỏng hơn, dư thừa và trùng lặp.

Trong cách của Kimball, dữ liệu được model bằng hai loại bảng chung: fact và dimension. Có thể nghĩ *fact table* là bảng các con số, còn *dimension table* là dữ liệu định tính tham chiếu tới fact. Các dimension bao quanh một fact table duy nhất trong quan hệ gọi là *star schema* (Figure 8-14). Fact và dimension thường gắn với Kimball, nhưng chúng được dùng lần đầu ở General Mills và Đại học Dartmouth trong thập niên 1960, và được áp dụng sớm ở Nielsen, IRI cùng một số công ty khác.

**Fact table** — loại bảng thứ nhất trong star schema, chứa dữ liệu *factual*, định lượng, gắn với event.
- Dữ liệu trong fact table là **immutable** vì fact gắn với event; do đó fact table không thay đổi và chỉ **append-only**.
- Fact table thường **hẹp và dài**: không nhiều cột nhưng rất nhiều row biểu diễn event. Fact table nên ở **grain thấp nhất có thể**.
- Query trên star schema bắt đầu từ fact table. Mỗi row của fact table nên thể hiện grain của dữ liệu. Tránh tổng hợp hay dẫn xuất dữ liệu bên trong fact table; nếu cần, làm ở query downstream, bảng data mart hoặc view. Cuối cùng, fact table không tham chiếu fact table khác — chỉ tham chiếu dimension.
- **Ví dụ (Table 8-9)**: một câu hỏi thường gặp trong công ty là "Show me gross sales, by each customer order, by date." Fact ở grain thấp nhất có thể — ở đây là orderID của giao dịch bán, khách hàng, ngày và gross sale amount. Kiểu dữ liệu trong fact table đều là số (integer và float), không có chuỗi. `CustomerKey 7` có hai đơn trong cùng một ngày, phản ánh grain của bảng. Thay vì chứa thuộc tính, fact table có các key tham chiếu tới dimension table chứa thuộc tính tương ứng, như thông tin khách hàng và ngày. Gross sales amount là tổng giá trị của *event* bán hàng.

**Dimension table** — loại bảng chính thứ hai trong model Kimball, cung cấp dữ liệu tham chiếu, thuộc tính và ngữ cảnh quan hệ cho các event lưu trong fact table.
- Dimension nhỏ hơn fact table và có hình dạng ngược lại: thường **rộng và ngắn**. Khi join với fact table, dimension mô tả *what, where, when* của event.
- Dimension được **denormalized**, có thể có dữ liệu trùng lặp — điều này chấp nhận được trong model Kimball.
- **Date dimension (Table 8-10)**: trong model Kimball, ngày thường được lưu trong date dimension, cho phép tham chiếu date key (`DateKey`) giữa fact và date dimension. Với date dimension có thể dễ dàng trả lời câu hỏi như "Tổng doanh số quý 1 năm 2022 là bao nhiêu?" hay "Thứ Ba có nhiều khách mua hơn thứ Tư bao nhiêu?". Bảng có năm field ngoài date key; cái hay của date dimension là có thể thêm bao nhiêu field mới tuỳ ý miễn có ích cho phân tích.
- **Customer dimension (Table 8-11)**: fact table còn tham chiếu customer dimension qua field `CustomerKey`. Bảng có các field mô tả khách hàng: họ, tên, zip code và hai field ngày trông khá lạ — chúng minh hoạ một khái niệm khác của Kimball là Type 2 slowly changing dimension (xem [[#Slowly changing dimension (SCD)]]). Cách đọc bảng nằm ngay dưới bảng nguyên văn ở cuối mục; khi cần lấy các bản ghi khách hàng mới nhất, query với điều kiện end date bằng 9999-01-01.

**Star schema.** Khi đã hiểu fact và dimension, ta ghép chúng thành star schema. *Star schema* thể hiện data model của business. Khác các cách modeling chuẩn hoá cao, star schema là một fact table bao quanh bởi các dimension cần thiết. Điều này dẫn tới **ít join hơn** các data model khác, nên query nhanh hơn. Một lợi thế khác: star schema được cho là dễ hiểu và dễ dùng hơn với business user.
- Star schema không nên phản ánh một báo cáo cụ thể — báo cáo có thể model ở data mart downstream hoặc trực tiếp trong BI tool. Star schema phải nắm được fact và thuộc tính của *business logic* và đủ linh hoạt để trả lời các câu hỏi quan trọng tương ứng.
- Vì mỗi star schema có một fact table, đôi khi sẽ có nhiều star schema cho các fact khác nhau của business. Nên cố giảm số dimension khi có thể, vì dữ liệu tham chiếu này có thể dùng lại giữa các fact table. Một dimension được dùng lại qua nhiều star schema, tức chia sẻ cùng các field, gọi là **conformed dimension**; nó cho phép kết hợp nhiều fact table qua nhiều star schema.
- Dư thừa dữ liệu là chấp nhận được với phương pháp Kimball, nhưng tránh nhân bản cùng một dimension table để không làm lệch định nghĩa nghiệp vụ và mất data integrity.

Model Kimball và star schema có rất nhiều sắc thái. Cần biết rằng mô hình này **chỉ phù hợp với dữ liệu batch, không phù hợp với streaming**. Vì model Kimball phổ biến, khả năng cao bạn sẽ gặp nó.

**Ví dụ trong sách (nguyên văn):**

_Table 8-9. A fact table_

|**`OrderID`**|**`CustomerKey`**|**`DateKey`**|**`GrossSalesAmt`**|
|---|---|---|---|
|`100`|`5`|`20220301`|`100.00`|
|`101`|`7`|`20220301`|`75.00`|
|`102`|`7`|`20220301`|`50.00`|

_Table 8-10. A date dimension table_

|**`DateKey`**|**`Date-ISO`**|**`Year`**|**`Quarter`**|**`Month`**|**`Day-of-week`**|
|---|---|---|---|---|---|
|`20220301`|`2022-03-01`|`2022`|`1`|`3`|`Tuesday`|
|`20220302`|`2022-03-02`|`2022`|`1`|`3`|`Wednesday`|
|`20220303`|`2022-03-03`|`2022`|`1`|`3`|`Thursday`|

_Table 8-11. A Type 2 customer dimension table_

|**`CustomerKey`**|**`FirstName`**|**`LastName`**|**`ZipCode`**|**`EFF_StartDate`**|**`EFF_EndDate`**|
|---|---|---|---|---|---|
|`5`|`Joe`|`Reis`|`84108`|`2019-01-04`|`9999-01-01`|
|`7`|`Matt`|`Housley`|`84101`|`2020-05-04`|`2021-09-19`|
|`7`|`Matt`|`Housley`|`84123`|`2021-09-19`|`9999-01-01`|
|`11`|`Lana`|`Belle`|`90210`|`2022-02-04`|`9999-01-01`|

Đọc Table 8-11: `CustomerKey 5` (Joe Reis) có `EFF_StartDate` = `2019-01-04` (*effective start date*) và `EFF_EndDate` = `9999-01-01`, nghĩa là bản ghi tạo ngày 2019-01-04 và vẫn còn hiệu lực, chưa đổi. Bản ghi của Matt Housley (`CustomerKey = 7`) có hai dòng với ngày bắt đầu `2020-05-04` và `2021-09-19`: Housley đổi zip code ngày 2021-09-19 nên bản ghi khách hàng của ông thay đổi.

## Slowly changing dimension (SCD)   ^[fundamentals-of-data-engineering#s544-s546]

Slowly changing dimension (SCD) là cần thiết để theo dõi thay đổi trong dimension. Ví dụ customer dimension ở trên là một **Type 2 SCD**: khi một bản ghi đang có thay đổi, một bản ghi mới được insert. SCD có thể lên tới bảy mức, nhưng ba loại phổ biến nhất là:

| Loại | Cách xử lý thay đổi | Ví dụ |
| --- | --- | --- |
| Type 1 | Ghi đè bản ghi cũ — đơn giản, mất lịch sử | — |
| Type 2 | Giữ toàn bộ lịch sử: đánh dấu bản ghi cũ đã thay đổi (gán effective end date) và tạo bản ghi mới với thuộc tính hiện tại | Housley chuyển zip → dòng cũ có end date 2021-09-19, thêm dòng mới zip 84123 |
| Type 3 | Như Type 2 nhưng tạo **cột mới** thay vì dòng mới; cột cũ được đổi tên | Một dòng key 7 với `Original ZipCode` 84101, `Current ZipCode` 84123, `CurrentDate` 2021-09-19 |

Diễn giải:
- **Type 1** ghi đè bản ghi dimension đang có. Rất đơn giản, nhưng không còn truy cập được các bản ghi lịch sử đã bị xoá.
- **Type 2** giữ lịch sử đầy đủ: khi một bản ghi thay đổi, chính bản ghi đó được đánh dấu là đã đổi, và một bản ghi dimension mới được tạo phản ánh trạng thái hiện tại của các thuộc tính. Trong ví dụ, Housley chuyển tới zip code mới, khiến bản ghi ban đầu của ông nhận effective end date và một bản ghi mới được tạo với zip code mới.
- **Type 3** giống Type 2 nhưng thay vì tạo row mới, thay đổi tạo field mới. Ở Table 8-12, Housley sống ở zip 84101 (một dòng `CustomerKey` 7, `FirstName` Matt, `LastName` Housley, `ZipCode` 84101). Khi ông chuyển tới zip mới, Type 3 SCD tạo hai field mới — một cho zip code mới và một cho ngày thay đổi (Table 8-13) — đồng thời field zip code gốc được đổi tên để cho thấy đó là bản ghi cũ (`Original ZipCode`).

Trong các loại SCD đã mô tả, **Type 1 là hành vi mặc định của hầu hết data warehouse**, còn **Type 2 là loại được dùng phổ biến nhất trong thực tế**. Có rất nhiều điều cần biết về dimension; sách đề nghị dùng phần này làm điểm khởi đầu để làm quen với cách dimension hoạt động và được dùng.

## Data Vault   ^[fundamentals-of-data-engineering#s547]

**Một cách tiếp cận khác.** Trong khi Kimball và Inmon tập trung vào cấu trúc của business logic trong data warehouse, *Data Vault* đưa ra một cách khác. Do **Dan Linstedt** tạo ra vào thập niên 1990, phương pháp Data Vault **tách phần cấu trúc của dữ liệu hệ nguồn khỏi các thuộc tính của nó**. Thay vì biểu diễn business logic bằng fact, dimension hay bảng chuẩn hoá cao, Data Vault chỉ đơn giản nạp dữ liệu từ hệ nguồn trực tiếp vào một số ít bảng chuyên dụng theo kiểu **insert-only**. Khác các cách modeling khác, trong Data Vault **không có khái niệm dữ liệu good, bad hay conformed**. (Data Vault có hai phiên bản 1.0 và 2.0; sách tập trung vào 2.0 nhưng gọi tắt là Data Vault.)

Ngày nay dữ liệu di chuyển nhanh, data model cần agile, linh hoạt và scalable; Data Vault nhắm đáp ứng nhu cầu đó. Mục tiêu của phương pháp là giữ dữ liệu bám sát business nhất có thể, kể cả khi dữ liệu của business thay đổi.

Một model Data Vault gồm ba loại bảng chính: hub, link và satellite (Figure 8-15). Tóm gọn: *hub* lưu business key, *link* duy trì quan hệ giữa các business key, và *satellite* thể hiện thuộc tính và ngữ cảnh của business key. User sẽ query một hub, hub này link tới satellite chứa các thuộc tính liên quan tới query.

**Hub.** Query thường tìm theo business key, như customer ID hay order ID trong ví dụ ecommerce. Hub là thực thể trung tâm của Data Vault, lưu bản ghi của mọi business key duy nhất đã được nạp vào Data Vault. Hub luôn có các field chuẩn:
- *Hash key* — primary key dùng để join dữ liệu giữa các hệ thống; là field hash được tính (MD5 hoặc tương tự).
- *Load date* — ngày dữ liệu được nạp vào hub.
- *Record source* — nguồn mà bản ghi duy nhất được lấy từ đó.
- *Business key(s)* — key dùng để nhận diện một bản ghi duy nhất.

Hub là insert-only, dữ liệu trong hub không bị sửa; một khi đã nạp vào hub thì dữ liệu là vĩnh viễn. Khi thiết kế hub, xác định business key là then chốt. Hãy tự hỏi: *yếu tố business nhận diện được* (identifiable business element) là gì (theo Kent Graziano, "Data Vault 2.0 Modeling Basics", Vertabelo, 2015)? Nói cách khác, user thường tìm dữ liệu theo cái gì? Lý tưởng là phát hiện điều này khi xây conceptual data model của tổ chức, trước khi bắt đầu xây Data Vault.

Ví dụ hub cho product: thiết kế vật lý `HubProduct` (Table 8-14) gồm `ProductHashKey`, `LoadDate`, `RecordSource`, `ProductID`. Khi có dữ liệu (Table 8-15), ba sản phẩm khác nhau được nạp vào hub từ một hệ ERP vào hai ngày riêng (2020-01-02 và 2021-03-09). Sách tạo thêm một hub cho orders (Table 8-16) cùng schema với `HubProduct`, với các order 100, 101, 102 nạp từ Website ngày 2022-03-01.

**Link.** Một *link table* theo dõi quan hệ giữa business key của các hub. Link table nối các hub, lý tưởng ở grain thấp nhất có thể. Vì nối dữ liệu từ nhiều hub, link luôn là **many-to-many**. Quan hệ trong Data Vault đơn giản và được xử lý qua thay đổi ở link — mang lại sự linh hoạt tuyệt vời khi dữ liệu bên dưới chắc chắn sẽ thay đổi: chỉ cần tạo một link mới nối các khái niệm nghiệp vụ (hub) để biểu diễn quan hệ mới, thế là xong. Trong ví dụ ecommerce, ta muốn gắn order với product: `LinkOrderProduct` (Table 8-17) gồm `OrderProductHashKey`, `LoadDate`, `RecordSource`, `ProductHashKey`, `OrderHashKey`. Khi có dữ liệu (Table 8-18), sách dùng record source của order (Website); order 100 gắn với hai product.

**Satellite.** Hub và link mới chỉ gồm key, load date và record source — vậy làm sao hiểu các quan hệ này nghĩa là gì? *Satellite* là các thuộc tính mô tả, cho hub ý nghĩa và ngữ cảnh; satellite có thể nối với hub hoặc link. Field bắt buộc duy nhất của satellite là primary key gồm business key của hub cha và load date; ngoài ra satellite có thể chứa bao nhiêu thuộc tính tuỳ ý miễn có nghĩa. Ví dụ `SatelliteProduct` cho hub Product (Table 8-19) chứa thêm thông tin về sản phẩm như tên và giá; Table 8-20 là bảng với dữ liệu mẫu (Thingamajig 50, Whatchamacallit 25, Whozeewhatzit 75). Ghép hub, link và satellite lại thành Data Vault cho orders và products (Figure 8-16).

**Phần còn lại.** Còn các loại bảng Data Vault khác như point-in-time (PIT) và bridge table; sách không đi sâu, chỉ nhắc để cho thấy Data Vault rất toàn diện — mục tiêu chỉ là cho cái nhìn tổng quan về sức mạnh của nó. Khác các kỹ thuật đã bàn, trong Data Vault **business logic được tạo và diễn giải khi dữ liệu từ các bảng này được query**. Data Vault có thể dùng cùng các kỹ thuật modeling khác: không hiếm khi Data Vault là landing zone cho dữ liệu phân tích, sau đó dữ liệu được model riêng trong data warehouse, thường bằng star schema. Data Vault cũng có thể điều chỉnh cho nguồn NoSQL và streaming. Đây là một chủ đề rất lớn; phần này chỉ để người đọc biết nó tồn tại.

**Ví dụ Data Vault trong sách (nguyên văn; bản clip mất khoảng trắng trong khối code):**

```
HubProduct
ProductHashKey
LoadDate
RecordSource
ProductID
```

_Table 8-15. A product hub populated with data_

|**`ProductHashKey`**|**`LoadDate`**|**`RecordSource`**|**`ProductID`**|
|---|---|---|---|
|`4041fd80ab...`|`2020-01-02`|`ERP`|`1`|
|`de8435530d...`|`2021-03-09`|`ERP`|`2`|
|`cf27369bd8...`|`2021-03-09`|`ERP`|`3`|

_Table 8-16. An order hub populated with data_

|**`OrderHashKey`**|**`LoadDate`**|**`RecordSource`**|**`OrderID`**|
|---|---|---|---|
|`f899139df5...`|`2022-03-01`|`Website`|`100`|
|`38b3eff8ba...`|`2022-03-01`|`Website`|`101`|
|`ec8956637a...`|`2022-03-01`|`Website`|`102`|

```
LinkOrderProduct
OrderProductHashKey
LoadDate
```

```
LinkOrderProduct
RecordSource
ProductHashKey
OrderHashKey
```

_Table 8-18. A link table connecting orders and products_

|**`OrderProductHashKey`**|**`LoadDate`**|**`RecordSource`**|**`ProductHashKey`**|**`OrderHashKey`**|
|---|---|---|---|---|
|`ff64ec193d...`|`2022-03-01`|`Website`|`4041fd80ab...`|`f899139df5...`|
|`ff64ec193d...`|`2022-03-01`|`Website`|`de8435530d...`|`f899139df5...`|
|`e232628c25...`|`2022-03-01`|`Website`|`cf27369bd8...`|`38b3eff8ba...`|
|`26166a5871...`|`2022-03-01`|`Website`|`4041fd80ab...`|`ec8956637a...`|

_Table 8-19._ _`SatelliteProduct`_

|**`SatelliteProduct`**|
|---|
|`ProductHashKey`|
|`LoadDate`|
|`RecordSource`|
|`ProductName`|
|`Price`|

_Table 8-20. A product satellite table with sample data_

|**`ProductHashKey`**|**`LoadDate`**|**`RecordSource`**|**`ProductName`**|**`Price`**|
|---|---|---|---|---|
|`4041fd80ab...`|`2020-01-02`|`ERP`|`Thingamajig`|`50`|
|`de8435530d...`|`2021-03-09`|`ERP`|`Whatchamacallit`|`25`|
|`cf27369bd8...`|`2021-03-09`|`ERP`|`Whozeewhatzit`|`75`|

## Wide denormalized tables   ^[fundamentals-of-data-engineering#s548]

**Vì sao cách tiếp cận lỏng hơn đang phổ biến.** Các cách modeling chặt chẽ đã mô tả, đặc biệt Kimball và Inmon, được phát triển khi data warehouse đắt đỏ, chạy on-premises và rất hạn chế tài nguyên, với compute và storage gắn chặt. Dù batch data modeling theo truyền thống gắn với các cách chặt chẽ này, các cách thoải mái hơn đang ngày càng phổ biến, vì hai lý do. Thứ nhất, cloud phổ biến khiến storage **rẻ như cho** — lưu dữ liệu rẻ hơn là đau đầu tìm cách biểu diễn tối ưu trong storage. Thứ hai, dữ liệu lồng (JSON và tương tự) phổ biến khiến schema linh hoạt ở cả hệ nguồn lẫn hệ phân tích.

**Wide table là gì.** Ta có thể model dữ liệu một cách cứng nhắc như đã mô tả, hoặc chọn dồn toàn bộ dữ liệu vào một wide table duy nhất. *Wide table* đúng như tên gọi: một tập rất rộng gồm nhiều field, denormalized cao, thường được tạo trong columnar database. Một field có thể là giá trị đơn hoặc chứa dữ liệu lồng. Dữ liệu được tổ chức theo một hoặc nhiều key, và các key này gắn chặt với *grain* của dữ liệu.

**Hàng nghìn cột, phần lớn null.** Wide table có thể có tới hàng nghìn cột, trong khi relational database thường dưới 100. Wide table thường **sparse**: phần lớn giá trị trong một field có thể là null. Điều này cực kỳ tốn kém trong relational database truyền thống vì database cấp một lượng chỗ cố định cho mỗi giá trị field; còn trong columnar database, null gần như không chiếm chỗ. Một wide schema trong relational database làm việc đọc chậm đi rất nhiều, vì mỗi row phải cấp toàn bộ chỗ mà wide schema quy định và database phải đọc toàn bộ nội dung mỗi row. Ngược lại, columnar database chỉ đọc các cột được chọn trong query, và đọc null về cơ bản là "miễn phí".

**Hình thành qua schema evolution.** Wide table thường xuất hiện qua schema evolution: kỹ sư thêm dần field theo thời gian. Schema evolution trong relational database là quá trình chậm và tốn tài nguyên; trong columnar database, thêm một field ban đầu chỉ là thay đổi metadata, và khi dữ liệu được ghi vào field mới thì các file mới được thêm vào cột.

**Lợi ích.** Query phân tích trên wide table thường chạy nhanh hơn query tương đương trên dữ liệu chuẩn hoá cao cần nhiều join; bỏ join có thể tác động rất lớn tới hiệu năng scan. Wide table đơn giản là chứa toàn bộ dữ liệu mà một cách modeling chặt chẽ hơn sẽ phải join; fact và dimension nằm chung một bảng. Việc thiếu chặt chẽ cũng nghĩa là không cần suy nghĩ nhiều: nạp dữ liệu vào wide table và bắt đầu query. Đặc biệt khi schema ở hệ nguồn ngày càng linh hoạt, dữ liệu này thường đến từ giao dịch khối lượng lớn, tức là rất nhiều dữ liệu; lưu dạng lồng trong storage phân tích có nhiều lợi ích.

**Phê bình.** Dồn mọi dữ liệu vào một bảng có thể bị coi là dị giáo với người làm modeling "cứng", và tác giả đã thấy nhiều lời phê bình. Phê bình lớn nhất: khi trộn dữ liệu, ta **mất business logic** trong analytics. Nhược điểm khác là hiệu năng khi cập nhật những thứ như một phần tử trong array, có thể rất đau đớn.

**Ví dụ (Table 8-21).** Dùng lại bảng denormalized gốc từ ví dụ normalization, thêm cột `Site` và vùng của site (header hai dòng của sách: Site / Region; giá trị abc.com, US). Bảng có thể có thêm rất nhiều cột — hàng trăm hoặc hơn — sách chỉ đưa vài cột cho gọn và dễ hiểu. Bảng kết hợp nhiều kiểu dữ liệu, biểu diễn theo grain là các đơn hàng của một khách trong một ngày.

**Khi nào dùng.** Sách gợi ý dùng wide table khi không quan tâm tới data modeling, hoặc khi có nhiều dữ liệu cần linh hoạt hơn mức chặt chẽ của data modeling truyền thống. Wide table cũng hợp với dữ liệu streaming (mục sau). Khi dữ liệu chuyển dần sang schema thay đổi nhanh và streaming-first, tác giả dự đoán sẽ có một làn sóng data modeling mới, có thể theo kiểu **"relaxed normalization"**.

**Ví dụ trong sách (nguyên văn):**

_Table 8-21. An example of denormalized data_

|**`OrderID`**|**`OrderItems`**|**`CustomerID`**|**`Customer`**|**`OrderDate`**|**`Site`**|**`Site`**|
|---|---|---|---|---|---|---|
||||**`Name`**|||**`Region`**|
|`100`|`[{`<br> **`"sku"`**`: 1,`<br> **`"price"`**`: 50,`<br> **`"quantity"`**`: 1,`<br> **`"name:"`**`:`<br> `"Thingamajig"`<br>`}, {`<br> **`"sku"`**`: 2,`<br> **`"price"`**`: 25,`<br> **`"quantity"`**`: 2,`<br> **`"name:"`**`:`<br> `"Whatchamacallit"`<br>`}]`|`5`|`Joe Reis`|`2022-03-01`|`abc.com`|`US`|

## Không model dữ liệu thì sao?   ^[fundamentals-of-data-engineering#s549]

Bạn cũng có lựa chọn *không* model dữ liệu — khi đó chỉ việc query thẳng vào nguồn dữ liệu. Pattern này được dùng khá thường xuyên, nhất là khi công ty mới bắt đầu và muốn có insight nhanh hoặc chia sẻ analytics với người dùng của họ. Dù cách này giúp trả lời được nhiều câu hỏi, cần cân nhắc:
- Nếu không model dữ liệu, làm sao biết kết quả query của mình nhất quán?
- Hệ nguồn có định nghĩa business logic đúng không, và query có cho câu trả lời đúng sự thật không?
- Mình đang đặt bao nhiêu tải query lên hệ nguồn, và điều đó ảnh hưởng thế nào tới người dùng của các hệ đó?

Tới một lúc nào đó, bạn có lẽ sẽ chuyển sang một paradigm batch data model chặt chẽ hơn và một kiến trúc dữ liệu chuyên dụng không dựa vào hệ nguồn để làm phần việc nặng.

## Modeling dữ liệu streaming   ^[fundamentals-of-data-engineering#s550]

**Chưa có chuẩn.** Trong khi nhiều kỹ thuật data modeling đã ổn định cho batch, với dữ liệu streaming thì không. Vì dữ liệu streaming là vô hạn và liên tục, chuyển các kỹ thuật batch như Kimball sang paradigm streaming là khó, nếu không nói là bất khả. Ví dụ: với một luồng dữ liệu, làm sao cập nhật liên tục một Type-2 slowly changing dimension mà không làm data warehouse "quỳ gối"?

Thế giới đang chuyển từ batch sang streaming và từ on-premises lên cloud; các ràng buộc của phương pháp batch cũ không còn áp dụng. Dù vậy vẫn còn những câu hỏi lớn về cách model dữ liệu để cân bằng giữa nhu cầu business logic với schema thay đổi liên tục, dữ liệu di chuyển nhanh và self-service. Đâu là tương đương streaming của các cách batch ở trên? **Chưa có cách tiếp cận đồng thuận** cho streaming data modeling. Tác giả đã nói chuyện với nhiều chuyên gia về hệ streaming; nhiều người cho rằng data modeling hướng batch truyền thống không áp dụng được cho streaming, vài người gợi ý Data Vault như một lựa chọn.

**Thách thức: schema payload đổi bất chợt.** Có hai loại stream chính: event stream và CDC. Phần lớn thời gian, dữ liệu trong các stream này ở dạng semistructured như JSON. Thách thức khi model dữ liệu streaming là schema của payload có thể thay đổi bất chợt. Ví dụ một thiết bị IoT vừa nâng firmware và thêm một field mới — data warehouse đích hoặc pipeline xử lý downstream có thể không biết thay đổi này và bị hỏng. Ví dụ khác: một hệ CDC đổi kiểu một field — chẳng hạn thành string thay vì định dạng datetime ISO (International Organization for Standardization). Một lần nữa, đích sẽ xử lý thay đổi có vẻ ngẫu nhiên này ra sao?

**Lời khuyên của chuyên gia.** Các chuyên gia streaming mà tác giả trao đổi áp đảo khuyên **dự đoán trước thay đổi ở dữ liệu nguồn và giữ schema linh hoạt**. Nghĩa là:
- không có data model cứng trong database phân tích; thay vào đó giả định hệ nguồn cung cấp dữ liệu đúng, với định nghĩa và logic nghiệp vụ đúng như hiện tại;
- vì storage rẻ, lưu dữ liệu streaming gần đây và dữ liệu lịch sử đã lưu sao cho query được cùng nhau;
- tối ưu cho analytics toàn diện trên một dataset có schema linh hoạt;
- thay vì phản ứng theo báo cáo, sao không tạo tự động hoá phản ứng với bất thường và thay đổi trong dữ liệu streaming?

**Tương lai.** Thế giới data modeling đang thay đổi, và tác giả tin sắp có một thay đổi lớn trong các paradigm data model. Các cách tiếp cận mới nhiều khả năng sẽ gộp metrics và semantic layer, data pipeline và workflow analytics truyền thống vào một streaming layer nằm ngay trên hệ nguồn. Vì dữ liệu được sinh ra theo thời gian thực, việc tách nhân tạo hệ nguồn và hệ phân tích thành hai nhóm riêng có thể không còn hợp lý như khi dữ liệu di chuyển chậm và dễ đoán hơn. Thời gian sẽ trả lời; sách bàn thêm về tương lai của dữ liệu streaming ở chương 11.

## Liên kết
- [[#Data model là gì]] **PREREQUISITE_OF** → [[#Conceptual, logical, physical model và grain]] — hiểu data model trước khi đi qua ba mức triển khai
- [[#Normalization]] **DETAILS** → [[#Conceptual, logical, physical model và grain]] — normal form là cách kiểm soát quan hệ bảng/cột ở mức logical
- [[#Inmon]] **APPLIES_RULE** → [[#Normalization]] — warehouse Inmon được chuẩn hoá ở 3NF
- [[#Kimball: fact, dimension và star schema]] **CONTRASTS_WITH** → [[#Inmon]] — bottom-up, denormalized so với top-down chuẩn hoá cao
- [[#Inmon]] **USES** → [[#Kimball: fact, dimension và star schema]] — data mart của Inmon thường dùng star schema
- [[#Slowly changing dimension (SCD)]] **DETAILS** → [[#Kimball: fact, dimension và star schema]] — SCD là cách theo dõi thay đổi của dimension
- [[#Data Vault]] **CONTRASTS_WITH** → [[#Kimball: fact, dimension và star schema]] — tách cấu trúc khỏi thuộc tính, business logic diễn giải lúc query
- [[#Wide denormalized tables]] **CONTRASTS_WITH** → [[#Normalization]] — gộp mọi thứ vào một bảng rộng thay vì loại bỏ dư thừa
- [[#Modeling dữ liệu streaming]] **CONTRASTS_WITH** → [[#Slowly changing dimension (SCD)]] — Type 2 SCD khó cập nhật liên tục trên stream
- [[#Conceptual, logical, physical model và grain]] **APPLIES_RULE** → [[#Kimball: fact, dimension và star schema]] — fact table ở grain thấp nhất có thể

## Key Takeaways
- Data model phải gắn với business outcome và định nghĩa nhất quán; model ở grain thấp nhất có thể.
- Normalization (tới 3NF) loại bỏ dư thừa; mức chuẩn hoá tuỳ use case, OLAP thường chấp nhận denormalization.
- Inmon: warehouse 3NF tích hợp toàn doanh nghiệp + data mart; Kimball: star schema (fact/dimension, conformed dimension, SCD Type 1/2/3) ngay trong warehouse; Data Vault: hub/link/satellite insert-only, logic lúc query.
- Wide table hợp cloud/columnar, schema linh hoạt và streaming, nhưng mất business logic và update khó.
- Modeling streaming chưa có chuẩn; lời khuyên là schema linh hoạt và dự đoán thay đổi nguồn.

## Liên quan
- [[queries]] — phần trước của chương 8; prejoin và relax normalization để tăng tốc join
- [[transformations]] — phần sau của chương 8, transformation hiện thực logic của data model
- [[future-of-data-engineering]] — sách hẹn bàn tiếp tương lai của streaming data ở chương 11

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 8
