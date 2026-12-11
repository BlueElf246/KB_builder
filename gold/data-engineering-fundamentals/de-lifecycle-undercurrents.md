---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s83-s111]
updated: 2026-12-02
---

# Các undercurrents của vòng đời data engineering

Sáu undercurrents — security, data management, DataOps, data architecture, orchestration, software engineering — là nền tảng cắt ngang và hỗ trợ mọi stage của vòng đời data engineering. Bài này trình bày từng undercurrent cùng các thành phần chính của nó theo chương 2 của sách, kèm phần kết luận chương.

## Tổng quan undercurrents   ^[fundamentals-of-data-engineering#s83]

Data engineering đang trưởng thành rất nhanh. Các chu kỳ trước của data engineering chỉ tập trung vào lớp công nghệ, nhưng việc công cụ và thực hành liên tục được trừu tượng hóa và đơn giản hóa đã làm dịch chuyển trọng tâm đó. Ngày nay data engineering bao gồm nhiều thứ hơn hẳn công cụ và công nghệ: nghề này đang "đi lên chuỗi giá trị", kết hợp cả các thực hành doanh nghiệp truyền thống như data management và tối ưu chi phí, lẫn các thực hành mới hơn như DataOps.

Tác giả gọi các thực hành này là **undercurrents** — security, data management, DataOps, data architecture, orchestration và software engineering — những thứ hỗ trợ mọi khía cạnh của vòng đời data engineering (Figure 2-7, "The major undercurrents of data engineering"). Phần này của chương chỉ điểm qua các undercurrents và thành phần chính của chúng; chúng sẽ được bàn chi tiết hơn xuyên suốt cuốn sách.

## Security   ^[fundamentals-of-data-engineering#s84]

Security phải luôn được data engineer đặt lên hàng đầu, và ai bỏ qua nó thì tự chuốc lấy rủi ro. Đó là lý do security là undercurrent đầu tiên.

- **Principle of least privilege**: data engineer phải hiểu cả data security lẫn access security, và thực hành nguyên tắc least privilege. Nguyên tắc này nghĩa là chỉ cấp cho một user hay một hệ thống quyền truy cập vào đúng những dữ liệu và tài nguyên thiết yếu để thực hiện chức năng dự định.
- **Antipattern hay gặp**: ở các data engineer ít kinh nghiệm về security, tác giả thường thấy kiểu cấp quyền admin cho tất cả user — "một thảm họa chờ xảy ra!".
- Chỉ cấp cho user quyền họ cần để làm việc của *hôm nay*, không hơn. Tự áp least privilege cho chính mình: đừng thao tác từ root shell khi chỉ cần tìm các file nhìn thấy được bằng quyền user thông thường; khi query bảng bằng một role thấp hơn là đủ thì đừng dùng role superuser trong database. Tự áp nguyên tắc này lên bản thân giúp tránh thiệt hại do vô ý và giữ bạn trong tư duy security-first.
- **Con người và cấu trúc tổ chức** luôn là lỗ hổng security lớn nhất ở bất kỳ công ty nào. Khi báo chí đưa tin về các vụ vi phạm security lớn, thường hóa ra có ai đó trong công ty đã bỏ qua các biện pháp phòng ngừa cơ bản, bị dính phishing, hoặc hành động thiếu trách nhiệm theo cách nào đó. Vì vậy tuyến phòng thủ đầu tiên cho data security là tạo ra một văn hóa security thấm khắp tổ chức: mọi cá nhân có quyền truy cập dữ liệu phải hiểu trách nhiệm của mình trong việc bảo vệ dữ liệu nhạy cảm của công ty và của khách hàng.
- Data security còn là chuyện **thời gian**: cấp quyền truy cập dữ liệu cho đúng những người và hệ thống cần nó, và *chỉ trong khoảng thời gian cần thiết để làm xong việc của họ*.
- Dữ liệu cần được bảo vệ khỏi việc bị nhìn thấy ngoài ý muốn, cả khi in flight lẫn at rest, bằng encryption, tokenization, data masking, obfuscation, và các access control đơn giản, chắc chắn.
- Data engineer phải là security administrator có năng lực, vì security nằm trong phạm vi việc của họ. Data engineer nên hiểu best practice về security cho cả cloud và on-prem. Kiến thức về user và identity access management (IAM) — role, policy, group —, network security, password policy và encryption là những điểm khởi đầu tốt.
- Xuyên suốt cuốn sách, tác giả đánh dấu những chỗ trong vòng đời cần đặt security lên hàng đầu; chi tiết hơn về security nằm ở chương 10.

## Data management   ^[fundamentals-of-data-engineering#s85]

Có thể bạn nghĩ data management nghe rất… "corporate". Nhưng các thực hành data management "kiểu cũ" đang tìm đường vào data engineering và ML engineering — cái cũ lại thành cái mới. Data management đã tồn tại hàng chục năm nhưng mãi gần đây mới được chú ý nhiều trong data engineering. Công cụ dữ liệu ngày càng đơn giản, data engineer phải quản lý ít độ phức tạp hơn, nên họ leo lên chuỗi giá trị, tới bậc best practice tiếp theo. Các best practice về dữ liệu từng chỉ dành cho công ty khổng lồ — data governance, master data management, data-quality management, metadata management — nay đang lan xuống công ty ở mọi quy mô và mọi mức trưởng thành. Như tác giả hay nói, data engineering đang trở nên **"enterprisey"**, và rốt cuộc đó là điều rất tốt.

**Định nghĩa**: DAMA International (Data Management Association International) có cuốn *Data Management Body of Knowledge* (*DMBOK*) — cuốn tác giả coi là sách chuẩn mực về enterprise data management — định nghĩa: data management là việc phát triển, thực thi và giám sát các kế hoạch, chính sách, chương trình và thực hành nhằm cung cấp, kiểm soát, bảo vệ và nâng cao giá trị của tài sản dữ liệu và thông tin suốt vòng đời của chúng.

**Gắn với data engineering**: định nghĩa trên hơi dài, nên tác giả nối nó với DE như sau. Data engineer quản lý vòng đời dữ liệu, còn data management bao gồm tập best practice mà data engineer sẽ dùng để làm việc đó, cả về kỹ thuật lẫn chiến lược. Không có một framework để quản lý dữ liệu thì data engineer chỉ là "kỹ thuật viên làm việc trong chân không". Data engineer cần một góc nhìn rộng hơn về tính hữu dụng của dữ liệu trong cả tổ chức, từ source system tới C-suite và mọi chỗ ở giữa.

**Vì sao quan trọng**: data management cho thấy dữ liệu là thiết yếu với vận hành hằng ngày, giống như doanh nghiệp coi nguồn lực tài chính, hàng thành phẩm hay bất động sản là tài sản. Các thực hành data management tạo thành một framework gắn kết mà mọi người có thể áp dụng để bảo đảm tổ chức thu được giá trị từ dữ liệu và xử lý dữ liệu đúng cách.

Data management có khá nhiều mặt, gồm:
  1. Data governance, bao gồm discoverability và accountability
  2. Data modeling and design
  3. Data lineage
  4. Storage and operations
  5. Data integration and interoperability
  6. Data lifecycle management
  7. Data systems cho advanced analytics và ML
  8. Ethics and privacy

Cuốn sách không hề là tài liệu đầy đủ về data management; phần dưới chỉ điểm qua những ý nổi bật của từng mảng khi chúng liên quan tới data engineering.

## Data governance   ^[fundamentals-of-data-engineering#s86]

**Định nghĩa**: theo *Data Governance: The Definitive Guide* (Evren Eryurek et al., O'Reilly 2021), "data governance trước hết là một chức năng data management nhằm bảo đảm chất lượng, tính toàn vẹn, bảo mật và khả năng sử dụng của dữ liệu mà tổ chức thu thập". Tác giả mở rộng: data governance huy động con người, quy trình và công nghệ để tối đa giá trị dữ liệu trong toàn tổ chức, đồng thời bảo vệ dữ liệu bằng các security control phù hợp. Data governance hiệu quả được xây dựng **có chủ đích** và được tổ chức hậu thuẫn. Khi governance diễn ra tình cờ, tùy tiện, tác dụng phụ có thể đi từ dữ liệu không được tin tưởng tới vi phạm security và mọi thứ ở giữa. Làm governance có chủ đích sẽ tối đa năng lực dữ liệu của tổ chức và giá trị sinh ra từ dữ liệu; nó cũng (hy vọng là) giữ công ty khỏi lên báo vì những thực hành dữ liệu đáng ngờ hoặc hoàn toàn liều lĩnh.

**Ví dụ governance kém**: một business analyst nhận yêu cầu làm báo cáo nhưng không biết dùng dữ liệu nào để trả lời câu hỏi. Họ có thể mất hàng giờ đào bới hàng chục bảng trong một transactional database, đoán mò field nào có thể hữu ích. Analyst gom ra một báo cáo "đúng hướng" (directionally correct) nhưng không hoàn toàn chắc dữ liệu nền của báo cáo là chính xác hay đúng đắn. Người nhận báo cáo cũng nghi ngờ tính hợp lệ của dữ liệu. Uy tín của analyst — và của toàn bộ dữ liệu trong hệ thống công ty — bị đặt dấu hỏi. Công ty mù mờ về hiệu quả hoạt động của chính mình, khiến việc lập kế hoạch kinh doanh trở nên bất khả.

**Vai trò**: data governance là nền móng của các thực hành kinh doanh dựa trên dữ liệu và là phần mission-critical của vòng đời data engineering. Khi governance được thực hành tốt, con người, quy trình và công nghệ cùng hướng về việc coi dữ liệu là động lực kinh doanh chính; nếu có sự cố dữ liệu, chúng được xử lý kịp thời.

Các nhóm cốt lõi của data governance là **discoverability, security và accountability** (theo Eryurek). Bên trong có các nhóm con như data quality, metadata và privacy. Lần lượt từng nhóm như sau.

**Discoverability** — trong một công ty data-driven, dữ liệu phải sẵn có và tìm được. Người dùng cuối cần truy cập nhanh và tin cậy vào dữ liệu họ cần để làm việc; họ nên biết dữ liệu đến từ đâu, liên quan thế nào với dữ liệu khác và nghĩa là gì. Một số mảng chính của discoverability là metadata management và master data management.

**Metadata** — metadata là "data about data", là nền của mọi phần trong vòng đời data engineering. Metadata chính xác là thứ dữ liệu cần để làm cho dữ liệu discoverable và governable.
- Tác giả chia metadata thành hai loại lớn: **autogenerated** và **human generated**. Data engineering hiện đại xoay quanh automation, nhưng việc thu thập metadata lại thường thủ công và dễ lỗi.
- Công nghệ có thể hỗ trợ, loại bỏ phần lớn công việc dễ lỗi của thu thập metadata thủ công. Data catalog, hệ thống data-lineage tracking và công cụ metadata management đang nở rộ. Công cụ có thể crawl database để tìm quan hệ và giám sát data pipeline để theo dõi dữ liệu từ đâu tới và đi đâu. Một cách thủ công, low-fidelity, là nỗ lực do nội bộ dẫn dắt, trong đó các stakeholder cùng crowdsource việc thu thập metadata trong tổ chức. Các công cụ data management này được bàn sâu xuyên suốt sách vì chúng chạy ngầm dưới phần lớn vòng đời.
- Metadata trở thành sản phẩm phụ của dữ liệu và các quy trình dữ liệu. Tuy nhiên vẫn còn thách thức lớn, đặc biệt là thiếu interoperability và chuẩn. Công cụ metadata chỉ tốt bằng các connector tới hệ thống dữ liệu và khả năng chia sẻ metadata của nó. Ngoài ra, công cụ metadata tự động không nên loại hẳn con người ra khỏi vòng lặp.
- Dữ liệu có yếu tố xã hội: mỗi tổ chức tích lũy vốn xã hội và tri thức quanh các quy trình, dataset và pipeline. Hệ thống metadata hướng con người tập trung vào khía cạnh xã hội này — điều Airbnb đã nhấn mạnh trong nhiều bài blog về công cụ dữ liệu, đặc biệt là khái niệm **Dataportal** ban đầu ("Democratizing Data at Airbnb", 2017). Các công cụ như vậy nên là nơi công khai data owner, data consumer và domain expert. Tài liệu và wiki nội bộ là nền tảng then chốt cho metadata management, nhưng chúng cũng nên tích hợp với data cataloging tự động — ví dụ công cụ scan dữ liệu có thể sinh trang wiki có link tới các data object liên quan.
- Khi đã có hệ thống và quy trình metadata, data engineer có thể dùng metadata theo nhiều cách hữu ích: metadata trở thành nền cho việc thiết kế pipeline và quản lý dữ liệu suốt vòng đời.

*DMBOK* xác định bốn loại metadata chính hữu ích cho data engineer:

| Loại | Nội dung | DE dùng để |
| --- | --- | --- |
| **Business metadata** | định nghĩa nghiệp vụ/dữ liệu, rule và logic, dữ liệu dùng ở đâu, owner | trả lời câu hỏi phi kỹ thuật. Ví dụ pipeline phân tích doanh số khách hàng: "customer" là người mua trong 90 ngày gần nhất hay bất kỳ lúc nào? → tra data dictionary/data catalog |
| **Technical metadata** | data model và schema, lineage, field mapping, pipeline workflow | tạo, kết nối, giám sát hệ thống |
| **Operational metadata** | thống kê process, job ID, runtime log, dữ liệu dùng trong process, error log | xác định process thành công/thất bại và dữ liệu liên quan |
| **Reference metadata** (lookup data) | dữ liệu phân loại dữ liệu khác: mã nội bộ, mã địa lý, đơn vị đo, chuẩn lịch nội bộ | chuẩn để diễn giải dữ liệu khác; thay đổi chậm theo thời gian; phần lớn quản lý nội bộ, mã địa lý có thể từ chuẩn bên ngoài |

*Business metadata* liên quan tới cách dữ liệu được dùng trong kinh doanh: định nghĩa nghiệp vụ và định nghĩa dữ liệu, rule và logic dữ liệu, dữ liệu được dùng thế nào và ở đâu, ai là data owner. Data engineer dùng nó để trả lời các câu hỏi phi kỹ thuật về ai, cái gì, ở đâu, như thế nào. Trong ví dụ pipeline phân tích doanh số khách hàng ở bảng trên, data engineer sẽ tra business metadata (data dictionary hoặc data catalog) để biết "customer" được định nghĩa thế nào. Business metadata cho data engineer đúng ngữ cảnh và định nghĩa để dùng dữ liệu cho đúng.

*Technical metadata* mô tả dữ liệu được các hệ thống tạo ra và sử dụng trong suốt vòng đời: data model và schema, data lineage, field mapping, pipeline workflow. Data engineer dùng nó để tạo, kết nối và giám sát các hệ thống khắp vòng đời. Các dạng technical metadata phổ biến data engineer sẽ dùng:
- **Pipeline metadata** (thường được sinh ra trong hệ thống orchestration): orchestration là "hub" trung tâm điều phối workflow giữa nhiều hệ thống; pipeline metadata ghi trong đó cho biết chi tiết lịch chạy workflow, dependency về hệ thống và dữ liệu, cấu hình, thông tin kết nối và nhiều thứ khác.
- **Data-lineage metadata**: theo dõi nguồn gốc và các thay đổi của dữ liệu cùng dependency của nó theo thời gian. Khi dữ liệu chảy qua vòng đời, nó tiến hóa qua các phép transformation và kết hợp với dữ liệu khác; data lineage cung cấp audit trail về sự tiến hóa đó khi dữ liệu đi qua các hệ thống và workflow.
- **Schema metadata**: mô tả cấu trúc dữ liệu lưu trong một hệ thống như database, data warehouse, data lake hay filesystem; đây là một trong những điểm khác biệt chính giữa các hệ storage. Ví dụ object store không quản lý schema metadata — phải quản lý nó trong một **metastore**; ngược lại, cloud data warehouse quản lý schema metadata nội bộ.

Đây chỉ là vài ví dụ technical metadata mà data engineer nên biết, không phải danh sách đầy đủ; các khía cạnh khác được bàn xuyên suốt sách.

*Operational metadata* mô tả kết quả vận hành của các hệ thống: thống kê về process, job ID, application runtime log, dữ liệu dùng trong một process, error log. Data engineer dùng nó để xác định một process thành công hay thất bại và dữ liệu nào liên quan. Hệ thống orchestration chỉ cho một bức tranh hạn chế về operational metadata; loại metadata này vẫn có xu hướng nằm rải rác ở nhiều hệ thống. Nhu cầu có operational metadata chất lượng hơn và metadata management tốt hơn là động lực lớn cho thế hệ hệ thống orchestration và metadata management tiếp theo.

*Reference metadata* là dữ liệu dùng để phân loại dữ liệu khác, còn gọi là *lookup data*. Ví dụ tiêu chuẩn: mã nội bộ, mã địa lý, đơn vị đo, chuẩn lịch nội bộ. Phần lớn reference data được quản lý hoàn toàn nội bộ, nhưng những thứ như mã địa lý có thể đến từ các chuẩn tham chiếu bên ngoài. Reference data về bản chất là một chuẩn để diễn giải dữ liệu khác, nên nếu nó thay đổi thì thay đổi diễn ra chậm theo thời gian.

**Data accountability** — nghĩa là giao cho một cá nhân quản trị một phần dữ liệu; người chịu trách nhiệm này điều phối hoạt động governance của các stakeholder khác. Quản lý data quality rất khó nếu không ai chịu trách nhiệm về phần dữ liệu đó.
- Người chịu trách nhiệm dữ liệu không nhất thiết là data engineer: có thể là software engineer, product manager hay một vai trò khác. Hơn nữa, người đó thường không có đủ mọi nguồn lực để duy trì data quality; thay vào đó họ phối hợp với mọi người chạm vào dữ liệu, trong đó có data engineer.
- Accountability có thể ở nhiều mức: mức một bảng hay một log stream, nhưng cũng có thể chi tiết tới một field entity duy nhất xuất hiện ở nhiều bảng — ví dụ một cá nhân chịu trách nhiệm quản lý customer ID trên nhiều hệ thống. Trong enterprise data management, **data domain** là tập mọi giá trị có thể xuất hiện cho một kiểu field nhất định, như trong ví dụ ID này. Điều này có vẻ quan liêu và tỉ mỉ quá mức, nhưng có thể ảnh hưởng đáng kể tới data quality.

## Data quality   ^[fundamentals-of-data-engineering#s87-s90]

> "Can I trust this data?" — Everyone in the business

- **Data quality** là việc tối ưu dữ liệu về trạng thái mong muốn, xoay quanh câu hỏi "bạn nhận được gì so với điều bạn kỳ vọng?". Dữ liệu nên khớp với kỳ vọng trong business metadata: dữ liệu có khớp định nghĩa mà business đã thống nhất không?
- Data engineer bảo đảm data quality suốt toàn bộ vòng đời: thực hiện data-quality test, bảo đảm dữ liệu tuân thủ kỳ vọng về schema, đầy đủ (completeness) và chính xác (precision).
- Theo *Data Governance: The Definitive Guide*, data quality được định nghĩa bởi ba đặc tính chính:

| Đặc tính | Câu hỏi |
| --- | --- |
| **Accuracy** | Dữ liệu đúng sự thật? Có duplicate? Số liệu chính xác? |
| **Completeness** | Record đầy đủ? Mọi field bắt buộc có giá trị hợp lệ? |
| **Timeliness** | Record có sẵn kịp thời? |

- Mỗi đặc tính đều rất nhiều sắc thái. Ví dụ với **accuracy**: khi làm việc với web event data, ta nghĩ thế nào về bot và web scraper? Nếu định phân tích customer journey, ta phải có một quy trình tách con người khỏi traffic do máy sinh ra. Mọi event do bot sinh ra mà bị phân loại nhầm là *human* đều là vấn đề data accuracy, và ngược lại.
- Nhiều bài toán thú vị nảy sinh quanh **completeness và timeliness**. Trong paper của Google giới thiệu Dataflow model (Tyler Akidau et al., VLDB 2015), các tác giả đưa ví dụ một nền tảng video offline có hiển thị quảng cáo. Nền tảng tải video và quảng cáo xuống khi có kết nối, cho người dùng xem khi offline, rồi upload dữ liệu lượt xem quảng cáo khi có kết nối trở lại. Dữ liệu này có thể đến muộn, rất lâu sau khi quảng cáo đã được xem. Vậy nền tảng tính tiền quảng cáo thế nào?
- Về căn bản, bài toán này không giải được bằng phương tiện thuần kỹ thuật. Kỹ sư phải xác định chuẩn của mình cho late-arriving data và áp dụng nó một cách nhất quán, có thể với sự hỗ trợ của nhiều công cụ công nghệ.

## Master Data Management   ^[fundamentals-of-data-engineering#s91]

- **Master data** là dữ liệu về các thực thể nghiệp vụ như nhân viên, khách hàng, sản phẩm và địa điểm. Khi tổ chức lớn hơn và phức tạp hơn qua tăng trưởng tự nhiên và thâu tóm (acquisition), và khi cộng tác với các doanh nghiệp khác, việc giữ một bức tranh nhất quán về thực thể và định danh càng lúc càng khó.
- **Master data management (MDM)** là thực hành xây dựng các định nghĩa thực thể nhất quán gọi là **golden records**. Golden record hài hòa dữ liệu thực thể trong toàn tổ chức và với đối tác. MDM là một quy trình vận hành nghiệp vụ, được hỗ trợ bằng việc xây và triển khai công cụ công nghệ. Ví dụ: một team MDM có thể quyết định một format chuẩn cho địa chỉ, rồi làm việc với data engineer để xây một API trả về địa chỉ nhất quán, và một hệ thống dùng dữ liệu địa chỉ để match record khách hàng giữa các bộ phận của công ty.
- MDM trải suốt chu trình dữ liệu, tới tận operational database. Nó có thể nằm thẳng trong phạm vi của data engineering, nhưng thường được giao cho một team chuyên trách làm việc xuyên tổ chức. Kể cả khi không sở hữu MDM, data engineer luôn phải nắm về nó, vì họ có thể cộng tác trong các sáng kiến MDM.
- Kết lại về data quality: data quality nằm trên ranh giới giữa vấn đề con người và vấn đề công nghệ. Data engineer cần quy trình vững để thu phản hồi của con người về data quality ở dạng có thể hành động được, và dùng công cụ công nghệ để phát hiện vấn đề chất lượng một cách chủ động, trước khi người dùng downstream kịp nhìn thấy. Các quy trình thu thập này được bàn ở các chương phù hợp trong sách.

## Data modeling và design   ^[fundamentals-of-data-engineering#s92]

- Để rút ra business insight từ dữ liệu qua business analytics và data science, dữ liệu phải ở dạng dùng được. Quá trình chuyển dữ liệu thành dạng dùng được gọi là **data modeling and design**. Theo truyền thống ta nghĩ data modeling là việc của DBA (database administrator) và ETL developer, nhưng data modeling có thể xảy ra gần như ở bất cứ đâu trong tổ chức: firmware engineer xây format dữ liệu của một record cho thiết bị IoT, web application developer thiết kế JSON response cho một lời gọi API hay schema một bảng MySQL — tất cả đều là data modeling and design.
- Data modeling trở nên khó hơn vì sự đa dạng của nguồn dữ liệu và use case mới; chẳng hạn normalization chặt chẽ không hợp với event data. May là một thế hệ công cụ dữ liệu mới tăng tính linh hoạt của data model mà vẫn giữ tách biệt logic giữa measure, dimension, attribute và hierarchy. Cloud data warehouse hỗ trợ ingest lượng khổng lồ dữ liệu denormalized và semistructured, trong khi vẫn hỗ trợ các pattern modeling phổ biến như Kimball, Inmon và Data Vault. Framework xử lý dữ liệu như Spark có thể ingest cả một dải dữ liệu, từ record quan hệ phẳng có cấu trúc tới text thô không cấu trúc. Các pattern modeling và transformation này được bàn chi tiết ở chương 8.
- Với sự đa dạng dữ liệu mà kỹ sư phải đương đầu, có cám dỗ buông xuôi và bỏ cuộc với data modeling. Đó là một ý tưởng tồi tệ với hậu quả nặng nề — thể hiện rõ khi người ta xì xào về access pattern **WORN** (write once, read never) hay nhắc tới **data swamp**. Data engineer cần hiểu best practice về modeling, đồng thời phát triển sự linh hoạt để áp mức và kiểu modeling phù hợp với nguồn dữ liệu và use case.

## Data lineage   ^[fundamentals-of-data-engineering#s93]

- Khi dữ liệu đi qua vòng đời của nó, làm sao biết hệ thống nào đã tác động lên dữ liệu, hay dữ liệu được cấu thành từ đâu khi nó được chuyền đi và transform? **Data lineage** mô tả việc ghi lại audit trail của dữ liệu suốt vòng đời, theo dõi cả các hệ thống xử lý dữ liệu lẫn dữ liệu upstream mà nó phụ thuộc.
- Data lineage giúp truy lỗi (error tracking), accountability và debug cả dữ liệu lẫn hệ thống xử lý nó. Lợi ích hiển nhiên là có audit trail cho vòng đời dữ liệu và hỗ trợ compliance. Ví dụ: nếu một user muốn dữ liệu của họ bị xóa khỏi hệ thống của bạn, có lineage cho dữ liệu đó sẽ cho bạn biết dữ liệu đang được lưu ở đâu và các dependency của nó.
- Data lineage đã có từ lâu ở các công ty lớn có chuẩn compliance nghiêm ngặt, nhưng nay đang được áp dụng rộng hơn ở công ty nhỏ khi data management trở thành xu hướng chủ đạo. Tác giả cũng lưu ý khái niệm **Data Observability Driven Development (DODD)** của Andy Petrella liên quan chặt với data lineage: DODD quan sát dữ liệu dọc suốt lineage của nó, và quá trình này được áp dụng trong development, testing rồi cuối cùng là production, để mang lại chất lượng và sự tuân thủ kỳ vọng.

## Data integration và interoperability   ^[fundamentals-of-data-engineering#s94]

- **Data integration and interoperability** là quá trình tích hợp dữ liệu giữa các công cụ và quy trình. Khi ta rời bỏ cách tiếp cận single-stack cho analytics để chuyển sang một môi trường cloud dị thể, nơi nhiều công cụ xử lý dữ liệu theo nhu cầu, integration và interoperability chiếm một phần ngày càng lớn trong công việc của data engineer.
- Tích hợp ngày càng diễn ra qua **API đa dụng** (general-purpose API) thay vì kết nối database tùy biến. Ví dụ một data pipeline có thể: pull dữ liệu từ Salesforce API → lưu vào Amazon S3 → gọi Snowflake API để load vào một bảng → gọi API lần nữa để chạy một query → export kết quả ra S3, nơi Spark có thể tiêu thụ.
- Toàn bộ hoạt động này có thể được quản lý bằng code Python khá đơn giản, "nói chuyện" với các hệ thống dữ liệu thay vì trực tiếp xử lý dữ liệu. Độ phức tạp của việc tương tác với hệ thống dữ liệu đã giảm, nhưng số lượng hệ thống và độ phức tạp của pipeline lại tăng mạnh. Kỹ sư bắt đầu từ con số không sẽ nhanh chóng vượt quá khả năng của script tự viết (bespoke scripting) và vấp phải nhu cầu **orchestration** — một undercurrent khác, được bàn chi tiết ở mục Orchestration bên dưới.

## Data lifecycle management   ^[fundamentals-of-data-engineering#s95]

Sự xuất hiện của data lake đã khuyến khích các tổ chức phớt lờ việc lưu trữ dài hạn (archival) và hủy dữ liệu: sao phải bỏ dữ liệu khi có thể cứ thêm storage mãi mãi? Hai thay đổi đã khiến kỹ sư chú ý hơn tới những gì xảy ra ở cuối vòng đời data engineering:
1. **Dữ liệu ngày càng được lưu trên cloud**: nghĩa là chi phí storage trả theo mức dùng (pay-as-you-go) thay vì khoản chi vốn (capital expenditure) lớn trả trước cho một data lake on-premises. Khi mỗi byte đều hiện trên hóa đơn AWS hàng tháng, CFO thấy cơ hội tiết kiệm. Môi trường cloud khiến archival khá đơn giản: các cloud vendor lớn có storage class object dành riêng cho archival, cho phép giữ dữ liệu dài hạn với chi phí cực thấp, giả định là rất hiếm khi truy cập (cần lưu ý truy xuất dữ liệu thì không rẻ như vậy, nhưng đó là chuyện khác). Các storage class này còn hỗ trợ thêm policy control để ngăn việc xóa nhầm hoặc cố ý các bản archive quan trọng.
2. **Luật privacy và data retention** như GDPR và CCPA buộc data engineer chủ động quản lý việc hủy dữ liệu để tôn trọng "right to be forgotten" của người dùng. Data engineer phải biết mình đang giữ dữ liệu người tiêu dùng nào và phải có quy trình hủy dữ liệu khi có yêu cầu và theo yêu cầu compliance.

Hủy dữ liệu trong cloud data warehouse rất đơn giản: ngữ nghĩa SQL cho phép xóa các row thỏa một mệnh đề `where`. Việc này khó hơn trong data lake, nơi write-once, read-many là pattern lưu trữ mặc định. Các công cụ như Hive ACID và Delta Lake cho phép quản lý dễ dàng các giao dịch xóa ở quy mô lớn. Các thế hệ công cụ metadata management, data lineage và cataloging mới cũng sẽ giúp phần cuối của vòng đời data engineering trơn tru hơn.

## Ethics và privacy   ^[fundamentals-of-data-engineering#s96]

- Vài năm gần đây với các vụ rò rỉ dữ liệu, thông tin sai lệch và xử lý dữ liệu sai cho thấy một điều rõ ràng: dữ liệu tác động tới con người. Dữ liệu từng sống trong thời "Miền Tây hoang dã", được thu thập và trao đổi tự do như thẻ bóng chày; những ngày đó đã qua lâu rồi. Trước kia hệ quả về đạo đức và privacy của dữ liệu được coi là "có thì tốt"; giờ đây, như security, chúng là trung tâm của vòng đời dữ liệu nói chung.
- Data engineer cần làm điều đúng khi không ai nhìn, vì một ngày nào đó mọi người sẽ cùng nhìn. (Tác giả chú thích: quan niệm "hành xử đạo đức là làm điều đúng khi không ai nhìn" xuất hiện trong tác phẩm của C. S. Lewis, Charles Marshall và nhiều tác giả khác.) Tác giả mong nhiều tổ chức hơn sẽ khuyến khích một văn hóa đạo đức và privacy dữ liệu tốt.
- Ethics và privacy tác động tới vòng đời thế nào? Data engineer cần bảo đảm dataset mask **PII** (personally identifiable information) và các thông tin nhạy cảm khác; bias có thể được nhận diện và theo dõi trong dataset khi chúng được transform. Yêu cầu pháp lý và chế tài compliance chỉ ngày càng tăng: hãy bảo đảm tài sản dữ liệu tuân thủ số lượng quy định dữ liệu ngày càng nhiều, như GDPR và CCPA. Tác giả nhấn mạnh cần xem việc này thật nghiêm túc, và đưa mẹo xuyên suốt sách để "nướng" ethics và privacy vào vòng đời data engineering.

## DataOps   ^[fundamentals-of-data-engineering#s97]

- **DataOps** ánh xạ best practice của phương pháp Agile, DevOps và **statistical process control (SPC)** sang dữ liệu. DevOps nhằm cải thiện việc phát hành và chất lượng của software product; DataOps làm điều tương tự cho **data product**.
- Data product khác software product vì cách dữ liệu được dùng. Software product cung cấp chức năng và tính năng kỹ thuật cụ thể cho người dùng cuối. Ngược lại, data product được xây quanh business logic và metric vững chắc; người dùng của nó ra quyết định hoặc xây model thực hiện hành động tự động. Data engineer phải hiểu cả khía cạnh kỹ thuật của việc xây software product lẫn business logic, chất lượng và metric để tạo ra data product xuất sắc.
- Như DevOps, DataOps mượn nhiều từ lean manufacturing và supply chain management, kết hợp con người, quy trình và công nghệ để giảm time to value. Theo mô tả của DataKitchen (chuyên gia về DataOps), DataOps là tập các thực hành kỹ thuật, workflow, chuẩn mực văn hóa và pattern kiến trúc cho phép:
  - Đổi mới và thử nghiệm nhanh, đưa insight mới tới khách hàng với tốc độ ngày càng tăng
  - Chất lượng dữ liệu cực cao và tỉ lệ lỗi rất thấp
  - Cộng tác xuyên qua những tập hợp phức tạp của con người, công nghệ và môi trường
  - Đo lường, giám sát và minh bạch kết quả rõ ràng
- Các thực hành lean (như giảm lead time và giảm tối thiểu defect) cùng những cải thiện về chất lượng và năng suất đi kèm là điều tác giả vui khi thấy đang có đà phát triển cả trong software lẫn data operations.
- Trước hết và trên hết, DataOps là một tập **thói quen văn hóa**: team data engineering cần áp dụng một chu trình giao tiếp và cộng tác với business, phá bỏ silo, liên tục học từ thành công và sai lầm, và lặp nhanh. Chỉ khi những thói quen văn hóa này đã thành nếp thì team mới khai thác được kết quả tốt nhất từ công nghệ và công cụ.
- Tùy mức độ trưởng thành dữ liệu của công ty, data engineer có vài lựa chọn để đưa DataOps vào kết cấu của toàn vòng đời:
  - Công ty chưa có hạ tầng hay thực hành dữ liệu nào: DataOps là cơ hội greenfield, có thể "nướng" vào ngay từ ngày đầu.
  - Dự án hay hạ tầng có sẵn nhưng thiếu DataOps: data engineer có thể bắt đầu thêm DataOps vào workflow. Tác giả gợi ý bắt đầu bằng **observability và monitoring** để có một cửa sổ nhìn vào hiệu năng hệ thống, rồi thêm automation và incident response.
  - Công ty trưởng thành về dữ liệu: data engineer có thể làm việc cùng một team DataOps sẵn có để cải thiện vòng đời.
  - Trong mọi trường hợp, data engineer phải nắm được triết lý và các mặt kỹ thuật của DataOps.
- DataOps có ba yếu tố kỹ thuật cốt lõi: **automation, monitoring & observability, và incident response** (Figure 2-8, "The three pillars of DataOps"). Phần dưới xét từng yếu tố và quan hệ của chúng với vòng đời data engineering.

## Automation   ^[fundamentals-of-data-engineering#s98]

- Automation mang lại độ tin cậy và tính nhất quán cho quy trình DataOps, và cho phép data engineer nhanh chóng deploy tính năng sản phẩm mới và cải tiến cho workflow hiện có. DataOps automation có framework và workflow tương tự DevOps, gồm change management (version control cho environment, code và data), continuous integration/continuous deployment (**CI/CD**) và configuration as code. Như DevOps, thực hành DataOps giám sát và duy trì độ tin cậy của công nghệ và hệ thống (data pipeline, orchestration…), nhưng có thêm chiều kiểm tra data quality, data/model drift, metadata integrity và hơn nữa.
- Tác giả kể sự tiến hóa của DataOps automation trong một tổ chức giả định:

| Giai đoạn | Tình trạng | Vấn đề / cải tiến |
| --- | --- | --- |
| Thấp | lập lịch nhiều bước transformation bằng **cron job** | instance cloud lỗi làm job ngừng; khoảng cách job hẹp → job chạy lâu làm job sau fail hoặc ra dữ liệu cũ; kỹ sư chỉ biết khi analyst báo report lỗi thời |
| Trung bình | dùng orchestration (Airflow hoặc Dagster), dần migrate cron sang Airflow | dependency được kiểm tra trước khi chạy; job khởi động ngay khi upstream sẵn sàng nên xếp được nhiều job hơn; chấp nhận gánh nặng vận hành của Airflow |
| Cao hơn | một data scientist deploy DAG hỏng làm sập Airflow web server, team "mù" | dừng deploy DAG thủ công → **automated DAG deployment**: test DAG trước deploy, monitoring xác nhận DAG mới chạy đúng, chặn Python dependency mới tới khi cài đặt được kiểm chứng |

- Diễn giải câu chuyện: tổ chức có mức trưởng thành DataOps thấp thường cố lập lịch nhiều stage của quy trình transformation bằng cron job. Cách này chạy tốt một thời gian. Khi pipeline phức tạp dần, vài chuyện có khả năng xảy ra: nếu cron job được host trên một cloud instance, instance đó có thể gặp sự cố vận hành khiến job ngừng chạy bất ngờ; khi khoảng cách giữa các job ngày càng sít, sớm muộn một job sẽ chạy lâu, làm job tiếp theo fail hoặc sinh dữ liệu cũ (stale); kỹ sư có thể không biết job hỏng cho tới khi nghe analyst báo report của họ đã lỗi thời.
- Khi mức trưởng thành dữ liệu tăng, data engineer thường áp dụng một orchestration framework, có thể là Airflow hoặc Dagster. Họ biết Airflow tạo gánh nặng vận hành, nhưng lợi ích của orchestration rốt cuộc vượt độ phức tạp. Kỹ sư dần migrate cron job sang job Airflow. Giờ dependency được kiểm tra trước khi job chạy, và có thể xếp được nhiều transformation job hơn trong cùng khoảng thời gian, vì mỗi job khởi động ngay khi dữ liệu upstream sẵn sàng thay vì vào một giờ cố định định trước.
- Team vẫn còn chỗ cải thiện vận hành. Đến một lúc một data scientist deploy một DAG hỏng, làm sập Airflow web server và khiến team dữ liệu "mù" về vận hành. Sau đủ những lần đau đầu như vậy, team nhận ra phải ngừng cho phép deploy DAG thủ công. Ở giai đoạn trưởng thành tiếp theo, họ áp dụng automated DAG deployment: DAG được test trước khi deploy, các quy trình monitoring bảo đảm DAG mới bắt đầu chạy đúng; ngoài ra data engineer chặn việc deploy Python dependency mới cho tới khi việc cài đặt được kiểm chứng. Sau khi áp dụng automation, team dữ liệu vui hơn nhiều và gặp ít đau đầu hơn hẳn.
- Một nguyên lý của DataOps Manifesto là **"Embrace change"** — không phải thay đổi vì thay đổi mà là thay đổi hướng tới mục tiêu. Ở mỗi giai đoạn của hành trình automation đều có cơ hội cải thiện vận hành; kể cả ở mức trưởng thành cao như mô tả trên vẫn còn chỗ cải thiện. Kỹ sư có thể áp dụng một orchestration framework thế hệ mới có sẵn năng lực metadata tốt hơn, hoặc thử phát triển một framework tự build DAG dựa trên đặc tả data lineage. Điểm chính: kỹ sư luôn tìm cách hiện thực các cải tiến automation giúp giảm khối lượng công việc của họ và tăng giá trị họ mang lại cho business.

## Observability và monitoring   ^[fundamentals-of-data-engineering#s99]

- Như tác giả vẫn nói với khách hàng: **"Data is a silent killer."** Họ đã thấy vô số ví dụ dữ liệu xấu nằm lì trong report hàng tháng hay hàng năm. Lãnh đạo có thể ra quyết định quan trọng dựa trên dữ liệu xấu đó và chỉ phát hiện lỗi rất lâu sau. Kết quả thường tệ, có khi là thảm họa với doanh nghiệp: các sáng kiến bị phá hoại và đổ vỡ, nhiều năm công sức bị lãng phí; trong những trường hợp tệ nhất, dữ liệu xấu có thể đẩy công ty tới phá sản.
- Một chuyện kinh dị khác: các hệ thống tạo dữ liệu cho report ngẫu nhiên ngừng hoạt động, khiến report bị trễ vài ngày. Team dữ liệu không biết cho tới khi stakeholder hỏi vì sao report trễ hoặc cho ra thông tin cũ. Dần dần các stakeholder mất niềm tin vào năng lực của team dữ liệu lõi và lập các team "splinter" riêng. Kết quả là nhiều hệ thống không ổn định khác nhau, report không nhất quán, và silo.
- Nếu không observe và monitor dữ liệu cùng các hệ thống tạo ra dữ liệu, chắc chắn bạn sẽ gặp chuyện kinh dị dữ liệu của riêng mình. Observability, monitoring, logging, alerting và tracing đều thiết yếu để đi trước mọi vấn đề dọc vòng đời. Tác giả khuyên đưa **SPC** vào để hiểu event đang được giám sát có lệch chuẩn hay không và incident nào đáng phản hồi.
- Phương pháp **DODD** của Petrella (đã nhắc ở mục Data lineage) là một framework xuất sắc để tư duy về data observability. DODD rất giống test-driven development (TDD) trong software engineering. Theo Petrella, mục đích của DODD là cho mọi người tham gia chuỗi dữ liệu thấy được dữ liệu và các ứng dụng dữ liệu, để mọi người trong chuỗi giá trị dữ liệu có khả năng nhận ra thay đổi của dữ liệu hay ứng dụng dữ liệu ở mọi bước — từ ingestion tới transformation tới analysis — nhằm giúp xử lý hoặc ngăn chặn sự cố dữ liệu. DODD tập trung vào việc biến data observability thành một cân nhắc hạng nhất trong vòng đời data engineering.
- Nhiều khía cạnh của monitoring và observability trong vòng đời được bàn ở các chương sau.

## Incident response   ^[fundamentals-of-data-engineering#s100]

- Một team dữ liệu vận hành tốt nhờ DataOps sẽ ship data product mới nhanh. Nhưng sai sót chắc chắn sẽ xảy ra: hệ thống có thể bị downtime, một data model mới có thể làm vỡ report downstream, một ML model có thể trở nên cũ và cho dự đoán sai — vô số vấn đề có thể làm gián đoạn vòng đời data engineering.
- **Incident response** là việc dùng các năng lực automation và observability đã nói ở trên để nhanh chóng xác định root cause của một sự cố và khắc phục nó một cách tin cậy và nhanh nhất có thể.
- Incident response không chỉ là công nghệ và công cụ, dù chúng hữu ích; nó còn là giao tiếp cởi mở và **blameless**, cả trong team data engineering lẫn xuyên tổ chức. Như câu nổi tiếng của Werner Vogels, CTO của Amazon Web Services: "Everything breaks all the time." Data engineer phải chuẩn bị sẵn cho thảm họa và sẵn sàng phản ứng nhanh và hiệu quả nhất có thể.
- Data engineer nên chủ động tìm ra vấn đề trước khi business báo. Lỗi sẽ xảy ra, và khi stakeholder hay người dùng cuối thấy vấn đề, họ sẽ nêu ra — và sẽ không vui khi phải làm vậy. Cảm giác sẽ khác hẳn khi họ tới báo vấn đề cho một team và thấy vấn đề đó đã đang được xử lý. Là người dùng cuối, bạn sẽ tin trạng thái của team nào hơn? Niềm tin mất nhiều thời gian để xây nhưng có thể mất trong vài phút. Incident response vừa là phản ứng hồi tố với sự cố, vừa là chủ động xử lý trước khi chúng xảy ra.

## DataOps summary   ^[fundamentals-of-data-engineering#s101]

Ở thời điểm này DataOps vẫn đang trong quá trình hình thành. Những người thực hành đã làm tốt việc chuyển các nguyên lý DevOps sang lĩnh vực dữ liệu và phác thảo một tầm nhìn ban đầu qua DataOps Manifesto và các tài liệu khác. Data engineer nên đặt các thực hành DataOps thành ưu tiên cao trong mọi công việc: công sức bỏ ra ban đầu sẽ được đền đáp đáng kể về lâu dài qua việc giao sản phẩm nhanh hơn, dữ liệu tin cậy và chính xác hơn, và giá trị tổng thể lớn hơn cho business.

Tình trạng vận hành trong data engineering vẫn còn khá non so với software engineering. Nhiều công cụ data engineering, nhất là các legacy monolith, không automation-first. Gần đây đã nổi lên một phong trào áp dụng best practice về automation dọc vòng đời data engineering; các công cụ như Airflow đã mở đường cho một thế hệ công cụ automation và data management mới. Các thực hành chung tác giả mô tả cho DataOps là **mục tiêu hướng tới** (aspirational); tác giả gợi ý các công ty cố áp dụng chúng ở mức tối đa có thể, với công cụ và kiến thức sẵn có hôm nay.

## Data architecture   ^[fundamentals-of-data-engineering#s102]

- Một data architecture phản ánh trạng thái hiện tại và tương lai của các hệ thống dữ liệu hỗ trợ nhu cầu dữ liệu và chiến lược dài hạn của tổ chức. Vì yêu cầu dữ liệu của tổ chức có khả năng thay đổi nhanh, và công cụ cùng thực hành mới dường như xuất hiện gần như hằng ngày, data engineer phải hiểu thế nào là data architecture tốt. Chương 3 bàn sâu về data architecture; ở đây tác giả chỉ nhấn mạnh rằng data architecture là một undercurrent của vòng đời.
- Data engineer trước hết nên hiểu nhu cầu của business và thu thập yêu cầu cho các use case mới. Tiếp theo, data engineer cần chuyển các yêu cầu đó thành thiết kế những cách mới để thu thập và phục vụ dữ liệu, cân bằng giữa chi phí và sự đơn giản trong vận hành. Điều này nghĩa là phải biết các trade-off của design pattern, công nghệ và công cụ ở source system, ingestion, storage, transformation và serving dữ liệu.
- Điều này không có nghĩa data engineer là data architect — đây thường là hai vai trò tách biệt. Nếu data engineer làm việc cùng một data architect, data engineer nên có khả năng hiện thực các thiết kế của data architect và đóng góp phản hồi về kiến trúc.

## Orchestration   ^[fundamentals-of-data-engineering#s103]

- Nick Schrock, founder của Elementl, cho rằng orchestration quan trọng vì ông coi nó thực sự là "trọng tâm" (center of gravity) của cả data platform lẫn vòng đời dữ liệu — vòng đời phát triển phần mềm khi áp vào dữ liệu (trích từ buổi giới thiệu Dagster, "An Introduction to Dagster: The Orchestrator for the Full Data Lifecycle", Ternary Data, 2021). Orchestration không chỉ là một quy trình DataOps trung tâm mà còn là phần then chốt của luồng engineering và deploy các data job.
- **Định nghĩa**: orchestration là quá trình điều phối nhiều job chạy nhanh và hiệu quả nhất có thể theo một nhịp đã lên lịch. Người ta thường gọi các công cụ orchestration như Apache Airflow là *scheduler*, nhưng như vậy không hoàn toàn chính xác. Một scheduler thuần như cron chỉ biết về thời gian; một orchestration engine tích hợp metadata về dependency giữa các job, thường ở dạng **DAG** (directed acyclic graph). DAG có thể chạy một lần hoặc được lên lịch chạy theo khoảng cố định: hằng ngày, hằng tuần, mỗi giờ, mỗi năm phút, v.v.
- Xuyên suốt sách, tác giả giả định hệ orchestration luôn online với **high availability**. Điều đó cho phép hệ thống cảm nhận và giám sát liên tục mà không cần con người can thiệp, và chạy job mới bất cứ lúc nào chúng được deploy. Hệ orchestration giám sát các job nó quản lý và khởi động task mới khi các dependency nội bộ trong DAG hoàn thành. Nó cũng có thể giám sát hệ thống và công cụ bên ngoài để chờ dữ liệu đến và các tiêu chí được thỏa. Khi một số điều kiện vượt ngưỡng, hệ thống đặt error condition và gửi alert qua email hay kênh khác. Ví dụ: bạn có thể đặt thời điểm hoàn thành kỳ vọng là 10 giờ sáng cho các daily data pipeline chạy qua đêm; nếu job chưa xong lúc đó, alert sẽ được gửi tới data engineer và người dùng dữ liệu.
- Hệ orchestration còn xây các năng lực job history, visualization và alerting. Orchestration engine nâng cao có thể **backfill** DAG mới hoặc từng task khi chúng được thêm vào một DAG. Chúng cũng hỗ trợ dependency theo một khoảng thời gian — ví dụ một job báo cáo tháng có thể kiểm tra rằng một ETL job đã hoàn thành cho đủ cả tháng trước khi bắt đầu.
- Lịch sử:
  - Orchestration từ lâu đã là năng lực then chốt cho xử lý dữ liệu, nhưng không thường được chú ý và cũng không ai tiếp cận được ngoài các công ty lớn nhất. Doanh nghiệp dùng nhiều công cụ để quản lý luồng job, nhưng chúng đắt, ngoài tầm với của startup nhỏ và nhìn chung không mở rộng được.
  - **Apache Oozie** cực kỳ phổ biến trong thập niên 2010, nhưng được thiết kế để chạy bên trong một Hadoop cluster và khó dùng trong môi trường dị thể hơn.
  - Facebook phát triển **Dataswarm** để dùng nội bộ vào cuối thập niên 2000; nó truyền cảm hứng cho các công cụ phổ biến như **Airflow**, được Airbnb giới thiệu năm 2014. Airflow là open source ngay từ đầu và được áp dụng rộng rãi. Nó được viết bằng Python nên mở rộng được cho gần như mọi use case có thể tưởng tượng. Dù có nhiều dự án orchestration open source thú vị khác như Luigi và Conductor, Airflow có thể nói là đang dẫn đầu về mindshare. Airflow xuất hiện đúng lúc xử lý dữ liệu đang trở nên trừu tượng và dễ tiếp cận hơn, và kỹ sư ngày càng quan tâm tới việc điều phối các luồng phức tạp qua nhiều bộ xử lý và hệ storage, đặc biệt trong môi trường cloud.
  - Ở thời điểm viết sách, vài dự án open source non trẻ nhắm tới việc bắt chước những yếu tố tốt nhất trong thiết kế lõi của Airflow đồng thời cải thiện nó ở các điểm then chốt. Thú vị nhất là **Prefect** và **Dagster**, nhằm cải thiện portability và testability của DAG để kỹ sư chuyển từ local development lên production dễ hơn. **Argo** là orchestration engine xây quanh các primitive của Kubernetes; **Metaflow** là dự án open source của Netflix nhằm cải thiện orchestration cho data science.
- Tác giả lưu ý orchestration là một khái niệm **thuần batch**. Phương án streaming thay cho DAG task được orchestrate là **streaming DAG**. Streaming DAG vẫn khó xây và duy trì, nhưng các nền tảng streaming thế hệ mới như Pulsar nhắm tới giảm mạnh gánh nặng engineering và vận hành. Các phát triển này được bàn thêm ở chương 8.

## Software engineering   ^[fundamentals-of-data-engineering#s104]

Software engineering luôn là kỹ năng trung tâm của data engineer. Trong thời kỳ đầu của data engineering đương đại (2000–2010), data engineer làm việc trên các framework cấp thấp và viết MapReduce job bằng C, C++ và Java. Ở đỉnh của kỷ nguyên big data (giữa thập niên 2010), kỹ sư bắt đầu dùng các framework trừu tượng hóa những chi tiết cấp thấp đó.

Sự trừu tượng hóa này vẫn tiếp diễn hôm nay. Cloud data warehouse hỗ trợ các phép transformation mạnh bằng ngữ nghĩa SQL; công cụ như Spark trở nên thân thiện hơn, rời xa chi tiết code cấp thấp để chuyển sang dataframe dễ dùng. Dù vậy, software engineering vẫn then chốt với data engineering. Phần tiếp theo điểm qua vài mảng software engineering phổ biến áp dụng vào vòng đời data engineering.

## Các mảng software engineering   ^[fundamentals-of-data-engineering#s105-s110]

| Mảng | Nội dung |
| --- | --- |
| **Core data processing code** | Vẫn phải viết code xử lý ở ingestion, transformation, serving; thành thạo Spark, SQL, Beam — tác giả bác bỏ ý "SQL không phải code". Hiểu phương pháp test: unit, regression, integration, end-to-end, smoke. |
| **Phát triển open source framework** | Nhiều DE dùng rồi đóng góp ngược framework. Thời big data có "Cambrian explosion" framework xử lý trong hệ Hadoop (tập trung transform, serving); nay trọng tâm dịch lên cao hơn: công cụ quản lý, tăng cường, kết nối, tối ưu, giám sát dữ liệu. Airflow thống trị orchestration từ 2015 tới đầu thập niên 2020; nay Prefect, Dagster, Metaflow sửa hạn chế (metadata, portability, dependency management). Trước khi tự xây, khảo sát công cụ công khai, tính **TCO** và opportunity cost; nên cộng tác thay vì "phát minh lại bánh xe". |
| **Streaming** | Phức tạp hơn batch, công cụ và paradigm kém trưởng thành hơn; streaming ngày càng phổ biến ở mọi stage nên DE gặp nhiều bài toán software engineering. Join trở nên khó khi real-time; phải viết code **windowing** để tính metric như trailing statistics. Lựa chọn: function platform (OpenFaaS, AWS Lambda, Google Cloud Functions) cho từng event, hoặc stream processor (Spark, Beam, Flink, Pulsar) cho báo cáo và hành động real-time. |
| **Infrastructure as code (IaC)** | Áp thực hành software vào cấu hình/quản lý hạ tầng. Gánh nặng giảm khi chuyển sang managed system (Databricks, Amazon EMR) và cloud data warehouse; khi phải tự quản trên cloud thì dùng framework IaC (đa dụng hoặc riêng cloud) thay vì dựng tay; IaC cho container/Kubernetes với Helm. Cho version control và tính lặp lại của deployment — thiết yếu với DataOps. |
| **Pipelines as code** | Khái niệm cốt lõi của orchestration hiện nay: khai báo task và dependency bằng code (thường Python), engine diễn giải và chạy trên tài nguyên sẵn có. |
| **Giải quyết vấn đề tổng quát** | Luôn có corner case ngoài công cụ: dùng Fivetran, Airbyte, Matillion vẫn gặp source không có connector → phải viết custom; cần hiểu API, pull và transform, xử lý exception. |

Diễn giải từng mảng:

**Core data processing code** — dù đã trừu tượng hơn và dễ quản lý hơn, code xử lý dữ liệu lõi vẫn phải được viết, và nó xuất hiện khắp vòng đời. Dù ở ingestion, transformation hay data serving, data engineer cần rất thành thạo và năng suất với các framework và ngôn ngữ như Spark, SQL hay Beam; tác giả bác bỏ quan niệm cho rằng SQL không phải là code. Data engineer cũng bắt buộc phải hiểu các phương pháp test code đúng đắn: unit, regression, integration, end-to-end và smoke test.

**Phát triển open source framework** — nhiều data engineer tham gia sâu vào phát triển open source framework: họ áp dụng framework để giải các bài toán cụ thể trong vòng đời, rồi tiếp tục phát triển code của framework để cải thiện công cụ cho use case của mình và đóng góp ngược lại cho cộng đồng. Trong kỷ nguyên big data đã có một "Cambrian explosion" (bùng nổ kỷ Cambri) các framework xử lý dữ liệu trong hệ sinh thái Hadoop, chủ yếu tập trung vào phần transform và serving của vòng đời. Sự "phân hóa loài" của công cụ data engineering chưa dừng hay chậm lại, nhưng trọng tâm đã dịch lên các bậc trừu tượng cao hơn, xa việc xử lý dữ liệu trực tiếp: thế hệ công cụ open source mới giúp kỹ sư quản lý, tăng cường, kết nối, tối ưu và giám sát dữ liệu. Ví dụ Airflow thống trị mảng orchestration từ 2015 tới đầu thập niên 2020; giờ một loạt đối thủ open source mới (gồm Prefect, Dagster và Metaflow) đã mọc lên để sửa những hạn chế được nhận thấy của Airflow, cho khả năng xử lý metadata, portability và dependency management tốt hơn. Tương lai của orchestration đi về đâu thì không ai đoán được. Trước khi bắt tay engineering công cụ nội bộ mới, data engineer nên khảo sát toàn cảnh các công cụ công khai sẵn có, để ý **total cost of ownership (TCO)** và opportunity cost gắn với việc triển khai một công cụ. Rất có thể đã có một dự án open source giải đúng bài toán họ muốn giải, và họ nên cộng tác thay vì phát minh lại bánh xe.

**Streaming** — xử lý streaming về bản chất phức tạp hơn batch, công cụ và paradigm có thể nói là kém trưởng thành hơn. Khi dữ liệu streaming ngày càng phổ biến ở mọi stage của vòng đời, data engineer gặp những bài toán software engineering thú vị. Chẳng hạn các tác vụ xử lý dữ liệu như join, vốn được coi là đương nhiên trong thế giới batch, thường trở nên phức tạp hơn khi chạy real-time, đòi hỏi software engineering phức tạp hơn. Kỹ sư còn phải viết code áp dụng nhiều phương pháp *windowing*; windowing cho phép hệ real-time tính các metric giá trị như trailing statistics. Kỹ sư có nhiều framework để chọn: các function platform (OpenFaaS, AWS Lambda, Google Cloud Functions) để xử lý từng event riêng lẻ, hoặc các stream processor chuyên dụng (Spark, Beam, Flink hay Pulsar) để phân tích stream phục vụ báo cáo và hành động real-time.

**Infrastructure as code (IaC)** — IaC áp các thực hành software engineering vào việc cấu hình và quản lý hạ tầng. Gánh nặng quản lý hạ tầng của kỷ nguyên big data đã giảm khi các công ty chuyển sang hệ big data managed — như Databricks và Amazon Elastic MapReduce (EMR) — và cloud data warehouse. Khi data engineer phải tự quản lý hạ tầng trên cloud, họ ngày càng làm việc đó qua các framework IaC thay vì tự tay dựng instance và cài phần mềm. Một số framework đa dụng và framework riêng cho từng cloud platform cho phép deploy hạ tầng tự động dựa trên một bộ đặc tả; nhiều framework trong số đó quản lý được cả cloud service lẫn hạ tầng. Cũng có khái niệm IaC cho container và Kubernetes, dùng công cụ như Helm. Các thực hành này là phần thiết yếu của DevOps, cho phép version control và tính lặp lại của deployment; đương nhiên chúng cũng thiết yếu khắp vòng đời data engineering, nhất là khi áp dụng thực hành DataOps.

**Pipelines as code** — là khái niệm cốt lõi của các hệ orchestration ngày nay, vốn chạm tới mọi stage của vòng đời. Data engineer dùng code (thường là Python) để khai báo các data task và dependency giữa chúng; orchestration engine diễn giải các chỉ thị này để chạy các bước bằng tài nguyên sẵn có.

**Giải quyết vấn đề tổng quát** — trên thực tế, bất kể áp dụng công cụ cấp cao nào, data engineer sẽ gặp các corner case khắp vòng đời buộc họ giải bài toán nằm ngoài ranh giới công cụ đã chọn và viết code custom. Khi dùng framework như Fivetran, Airbyte hay Matillion, data engineer sẽ gặp những data source chưa có connector và cần viết thứ gì đó custom. Họ nên thành thạo software engineering để hiểu API, pull và transform dữ liệu, xử lý exception, v.v.

## Kết luận chương 2   ^[fundamentals-of-data-engineering#s111]

- Phần lớn các cuộc bàn luận về data engineering mà tác giả từng thấy chỉ xoay quanh công nghệ nhưng bỏ lỡ bức tranh lớn hơn là quản lý vòng đời dữ liệu. Khi công nghệ ngày càng trừu tượng và gánh nhiều việc nặng hơn, data engineer có cơ hội suy nghĩ và hành động ở mức cao hơn. Vòng đời data engineering, được các undercurrents hỗ trợ, là một mô hình tư duy cực kỳ hữu ích để tổ chức công việc data engineering.
- Vòng đời được chia thành các stage: generation, storage, ingestion, transformation, serving data.
- Một số chủ đề cũng cắt ngang vòng đời — đó là các undercurrents. Ở mức cao, các undercurrents gồm: security, data management, DataOps, data architecture, orchestration, software engineering.
- Data engineer có vài mục tiêu cấp cao xuyên suốt vòng đời dữ liệu: tạo ROI tối ưu và giảm chi phí (tài chính và cơ hội); giảm rủi ro (security, data quality); tối đa giá trị và tính hữu dụng của dữ liệu.
- Hai chương tiếp theo bàn các yếu tố này tác động thế nào tới thiết kế kiến trúc tốt và việc chọn đúng công nghệ. Ai đã thấy thoải mái với hai chủ đề đó có thể nhảy thẳng tới Part II, nơi từng stage của vòng đời được bàn.

## Liên kết
- [[#Tổng quan undercurrents]] **EXPLAINS** → [[#Security]] — security là undercurrent đầu tiên
- [[#Data governance]] **DETAILS** → [[#Data management]] — governance là mặt đầu tiên của data management
- [[#Data quality]] **DETAILS** → [[#Data governance]] — data quality là nhóm con của governance, kiểm theo business metadata
- [[#Master Data Management]] **DETAILS** → [[#Data governance]] — MDM là mảng then chốt của discoverability
- [[#Data lineage]] **DETAILS** → [[#Data management]] — một mặt của data management
- [[#Data integration và interoperability]] **PREREQUISITE_OF** → [[#Orchestration]] — pipeline nhiều hệ thống làm nảy sinh nhu cầu orchestration
- [[#Data lifecycle management]] **APPLIES_RULE** → [[#Ethics và privacy]] — GDPR/CCPA và right to be forgotten
- [[#Automation]] **DETAILS** → [[#DataOps]] — trụ cột thứ nhất
- [[#Observability và monitoring]] **DETAILS** → [[#DataOps]] — trụ cột thứ hai
- [[#Incident response]] **USES** → [[#Automation]] — dùng automation và observability để tìm root cause
- [[#Incident response]] **USES** → [[#Observability và monitoring]] — phát hiện sự cố trước business
- [[#Observability và monitoring]] **USES** → [[#Data lineage]] — DODD quan sát dữ liệu dọc lineage
- [[#Automation]] **USES** → [[#Orchestration]] — từ cron sang Airflow/Dagster và automated DAG deployment
- [[#Các mảng software engineering]] **DETAILS** → [[#Software engineering]] — sáu mảng cụ thể
- [[#Các mảng software engineering]] **USES** → [[#Orchestration]] — pipelines as code là cốt lõi orchestration
- [[#Kết luận chương 2]] **EXPLAINS** → [[#Tổng quan undercurrents]] — tóm tắt lại sáu undercurrents và mục tiêu DE

## Key Takeaways
- Sáu undercurrents: security, data management, DataOps, data architecture, orchestration, software engineering.
- Security: least privilege, văn hóa security, quyền có thời hạn, bảo vệ in flight/at rest.
- Data management theo DMBOK: governance (discoverability qua metadata 4 loại, accountability), data quality (accuracy, completeness, timeliness), MDM/golden records, modeling, lineage, integration, lifecycle management (archival, GDPR/CCPA), ethics/privacy.
- DataOps = Agile + DevOps + SPC cho data product; văn hóa trước, ba trụ: automation, observability/monitoring (DODD), incident response.
- Orchestration ≠ scheduler: DAG có metadata dependency, HA, alert, backfill; Airflow dẫn đầu, Prefect/Dagster/Argo/Metaflow là thế hệ mới; chỉ dành cho batch.
- Software engineering vẫn cốt lõi: SQL là code, test, streaming windowing, IaC, pipelines as code, custom connector.
- Mục tiêu DE: ROI và chi phí, giảm rủi ro, tối đa giá trị dữ liệu.

## Liên quan
- [[de-lifecycle-stages]] — năm stage mà các undercurrents nằm dưới (cùng chương 2)
- [[security-and-privacy]] — chương 10 đi sâu về security
- [[data-architecture-principles]] — chương 3 bàn data architecture
- [[data-modeling]] — chương 8 bàn data modeling (Kimball, Inmon, Data Vault)

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 2
