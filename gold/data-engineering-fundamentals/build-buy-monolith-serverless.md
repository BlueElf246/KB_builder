---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s202-s268]
updated: 2026-12-02
---

# Build vs buy, monolith vs modular, serverless vs servers và benchmark

Nửa sau chương 4 bàn các đánh đổi khi chọn công nghệ: tự xây hay mua (OSS cộng đồng, commercial OSS, proprietary), monolith hay modular (và bẫy distributed monolith), serverless hay server/container, cách đọc benchmark của vendor. Chương khép lại bằng tác động của các undercurrents (data management, DataOps, architecture, orchestration với ví dụ Airflow, software engineering) lên việc chọn công nghệ.

## Build versus buy   ^[fundamentals-of-data-engineering#s202]

Build versus buy là một cuộc tranh luận lâu đời trong công nghệ. Lập luận ủng hộ **build** là bạn có quyền kiểm soát end-to-end giải pháp, không phải phụ thuộc vào một vendor hay một cộng đồng open source. Lập luận ủng hộ **buy** quy về giới hạn nguồn lực và chuyên môn: bạn có đủ chuyên môn để xây một giải pháp tốt hơn thứ đã có sẵn không? Dù chọn bên nào, quyết định cuối cùng đều quy về **TCO, TOCO** và việc giải pháp đó có mang lại **lợi thế cạnh tranh** cho tổ chức của bạn hay không.

Nếu người đọc đã nhận ra một chủ đề xuyên suốt cuốn sách tới đây, thì đó là: tác giả khuyên đầu tư vào việc build và tùy biến *khi việc đó tạo ra lợi thế cạnh tranh* cho doanh nghiệp. Còn lại, hãy "đứng trên vai người khổng lồ" và *dùng những gì đã có sẵn* trên thị trường. Với số lượng dịch vụ open source và trả phí hiện có — cả hai đều có thể có cộng đồng tình nguyện viên hoặc những đội kỹ sư xuất sắc được trả lương cao — tự xây mọi thứ là việc dại dột.

Tác giả hay hỏi: "Khi cần lốp mới cho xe, bạn có tự đi lấy nguyên liệu thô, tự làm lốp từ đầu rồi tự lắp không?" Như phần lớn mọi người, có lẽ bạn mua lốp và nhờ người lắp. Lập luận build versus buy cũng y như vậy. Tác giả đã thấy những đội tự xây database từ đầu; khi xem xét kỹ, một RDBMS open source đơn giản lẽ ra đã đáp ứng nhu cầu của họ tốt hơn nhiều. Hãy hình dung lượng thời gian và tiền bạc đã đổ vào database "tự trồng" đó — ROI thấp cả xét về TCO lẫn opportunity cost.

Đây là lúc sự phân biệt giữa **type A và type B data engineer** trở nên hữu ích. Như đã nói trước đó, vai trò type A và type B thường cùng nằm trong một kỹ sư, nhất là ở tổ chức nhỏ. Bất cứ khi nào có thể, hãy nghiêng về hành vi type A: tránh undifferentiated heavy lifting và đón nhận abstraction. Dùng framework open source, hoặc nếu việc đó quá phiền thì xem xét mua một giải pháp managed hoặc proprietary phù hợp. Trong cả hai trường hợp đều có rất nhiều dịch vụ modular tốt để chọn.

Cũng đáng nhắc tới thực tế đang thay đổi trong cách công ty áp dụng phần mềm. Trước đây, IT thường đưa ra phần lớn quyết định mua và áp dụng phần mềm theo kiểu **top-down**; ngày nay xu hướng là áp dụng phần mềm **bottom-up**, do developer, data engineer, data scientist và các vai trò kỹ thuật khác dẫn dắt. Việc áp dụng công nghệ trong công ty đang trở thành một quá trình tự nhiên, liên tục. Các phần sau xem xét một số lựa chọn open source và proprietary.

## Open source software (OSS)   ^[fundamentals-of-data-engineering#s203]

*Open source software* (OSS) là một mô hình phân phối phần mềm, trong đó phần mềm và codebase bên dưới được công khai để dùng chung, thường theo những điều khoản license cụ thể. OSS thường được tạo và bảo trì bởi một nhóm cộng tác phân tán. Phần lớn thời gian OSS miễn phí để dùng, sửa và phân phối, nhưng có những ràng buộc cụ thể — ví dụ, nhiều license yêu cầu phải kèm source code của phần mềm dẫn xuất từ open source khi phân phối phần mềm đó.

Động cơ tạo và bảo trì OSS rất khác nhau. Đôi khi OSS nảy sinh tự nhiên, xuất phát từ ý tưởng của một cá nhân hay một nhóm nhỏ tạo ra một giải pháp mới và chọn công bố ra ngoài cho công chúng dùng. Lúc khác, một công ty công khai một tool hay công nghệ cụ thể dưới một license OSS.

OSS có hai dạng chính: **community-managed OSS** và **commercial OSS**.

## Community-managed OSS: tiêu chí đánh giá   ^[fundamentals-of-data-engineering#s204-s214]

Dự án OSS thành công nhờ một cộng đồng mạnh và một lượng người dùng sôi nổi. *Community-managed OSS* là con đường phổ biến của các dự án OSS: với những dự án được ưa chuộng, cộng đồng mở ra tốc độ đổi mới cao và đóng góp từ developer khắp thế giới. Các yếu tố cần cân nhắc với một dự án community-managed OSS:

| Yếu tố | Câu hỏi / dấu hiệu |
| --- | --- |
| Mindshare | Tránh dự án ít traction. Xem GitHub stars, forks, khối lượng và độ mới của commit, hoạt động chat/forum. Cộng đồng mạnh → vòng xoáy tích cực, dễ được hỗ trợ và tuyển người |
| Maturity | Dự án bao lâu, còn active không, có dùng được ở production không |
| Troubleshooting | Tự xử lý sự cố hay cộng đồng giúp được |
| Project management | Git issues được xử lý nhanh không, quy trình submit và giải quyết issue |
| Team | Có công ty tài trợ không, ai là core contributor |
| Developer relations & community | Dự án làm gì để thúc đẩy áp dụng; có chat community sôi nổi (vd Slack) |
| Contributing | Có nhận pull request không, quy trình/thời gian merge |
| Roadmap | Có roadmap rõ ràng, minh bạch không |
| Self-hosting & maintenance | Có nguồn lực host/bảo trì không; TCO và TOCO so với mua managed service từ vendor OSS |
| Giving back | Nếu dùng tích cực: đóng góp code, sửa issue, tư vấn trên forum, donate — nhiều maintainer làm không công bên cạnh việc chính |

Diễn giải từng yếu tố:

- **Mindshare**: tránh áp dụng dự án OSS không có traction và độ phổ biến. Hãy xem số GitHub stars, số forks, khối lượng và độ gần đây của commit. Một điều nữa cần để ý là hoạt động cộng đồng trên các nhóm chat và forum liên quan: dự án có ý thức cộng đồng mạnh không? Cộng đồng mạnh tạo ra một vòng xoáy tích cực của việc áp dụng rộng rãi; nó cũng có nghĩa bạn sẽ dễ được hỗ trợ kỹ thuật hơn và dễ tìm người có năng lực làm việc với framework đó.
- **Maturity**: dự án đã tồn tại bao lâu, hôm nay còn active tới đâu, và người ta thấy nó dùng được ở production đến mức nào? Độ trưởng thành của dự án cho thấy người ta thấy nó hữu ích và sẵn sàng đưa nó vào workflow production.
- **Troubleshooting**: khi có vấn đề, bạn sẽ phải xử lý thế nào? Bạn tự troubleshoot một mình, hay cộng đồng có thể giúp giải quyết?
- **Project management**: xem các Git issue và cách chúng được xử lý. Chúng có được giải quyết nhanh không? Nếu có, quy trình submit một issue và được giải quyết là gì?
- **Team**: có công ty nào tài trợ dự án OSS không? Ai là core contributor?
- **Developer relations and community management**: dự án đang làm gì để khuyến khích việc dùng và áp dụng? Có cộng đồng chat sôi nổi (ví dụ trên Slack) mang lại sự khích lệ và hỗ trợ không?
- **Contributing**: dự án có khuyến khích và chấp nhận pull request không? Quy trình và thời gian để pull request được chấp nhận và đưa vào codebase chính là gì?
- **Roadmap**: dự án có roadmap không? Nếu có, nó có rõ ràng và minh bạch không?
- **Self-hosting and maintenance**: bạn có nguồn lực để host và bảo trì giải pháp OSS không? Nếu có, TCO và TOCO là bao nhiêu so với việc mua managed service từ vendor OSS?
- **Giving back to the community**: nếu thích dự án và đang dùng tích cực, hãy cân nhắc đầu tư vào nó. Bạn có thể đóng góp vào codebase, giúp sửa issue, và tư vấn trên forum và các kênh chat của cộng đồng. Nếu dự án nhận donate, hãy cân nhắc ủng hộ. Nhiều dự án OSS về bản chất là dự án phục vụ cộng đồng, và maintainer thường có việc làm toàn thời gian bên cạnh việc giúp dự án OSS. Đáng buồn là đó thường là một công việc vì đam mê, không đem lại cho maintainer mức thu nhập đủ sống. Nếu có khả năng donate, hãy làm.

## Commercial OSS (COSS)   ^[fundamentals-of-data-engineering#s215-s223]

OSS đôi khi có nhược điểm: bạn phải tự host và bảo trì giải pháp trong môi trường của mình. Việc này có thể rất đơn giản hoặc cực kỳ phức tạp và cồng kềnh, tùy ứng dụng OSS. Các vendor thương mại cố giải quyết cơn đau đầu quản lý này bằng cách host và quản lý giải pháp OSS giúp bạn, thường dưới dạng một sản phẩm cloud SaaS. Ví dụ các vendor như vậy: Databricks (Spark), Confluent (Kafka), DBT Labs (dbt), và còn rất, rất nhiều vendor khác.

Mô hình này gọi là *commercial OSS* (COSS). Thường vendor cung cấp miễn phí phần "core" của OSS, rồi thu phí cho các enhancement, các bản phân phối code được tuyển chọn (curated code distributions) hoặc managed service đầy đủ.

Vendor thường có liên hệ với dự án OSS cộng đồng. Khi một dự án OSS trở nên phổ biến hơn, các maintainer có thể lập một doanh nghiệp riêng cho bản managed của OSS; doanh nghiệp này thường trở thành một nền tảng cloud SaaS xây quanh bản managed của code open source. Đây là một xu hướng phổ biến: một dự án OSS nổi tiếng, một công ty liên quan gọi được "hàng xe tải" vốn venture capital (VC) để thương mại hóa dự án, và công ty scale như một con tàu tên lửa.

Tới lúc này, data engineer có hai lựa chọn. Một là tiếp tục dùng bản community-managed OSS và tự tiếp tục bảo trì (cập nhật, bảo trì server/container, gửi pull request sửa bug...). Hai là trả tiền cho vendor và để vendor lo phần quản trị sản phẩm COSS. Các yếu tố cần cân nhắc với một dự án commercial OSS:

| Yếu tố | Câu hỏi |
| --- | --- |
| Value | Vendor có giá trị hơn tự quản lý không; các tính năng thêm có hấp dẫn không |
| Delivery model | Truy cập qua download, API hay web/mobile UI; dễ lấy bản đầu và các bản sau |
| Support | Mô hình support, có tính thêm phí không, cái gì được/không được cover (phần không cover là trách nhiệm của bạn) |
| Releases & bug fixes | Vendor có minh bạch lịch release, cải tiến, bug fix không |
| Sales cycle & pricing | On-demand vs giảm giá khi cam kết dài hạn; trả dần hay trả trọn gói |
| Company finances | Công ty còn sống được không; tra funding (vd Crunchbase), runway |
| Logos vs revenue | Công ty chạy theo số khách hàng/GitHub stars/thành viên Slack hay doanh thu thật |
| Community support | Công ty có thực sự đóng góp lại cho bản cộng đồng; bản OSS còn sống nếu công ty đóng cửa không (đã có tranh cãi về vendor "chiếm" dự án OSS) |

Diễn giải từng yếu tố:

- **Value**: vendor có mang lại giá trị tốt hơn so với việc bạn tự quản lý công nghệ OSS không? Một số vendor thêm rất nhiều "chuông và còi" (bells and whistles) vào bản managed mà bản OSS cộng đồng không có. Những phần thêm đó có thực sự hấp dẫn với bạn không?
- **Delivery model**: bạn truy cập dịch vụ thế nào? Sản phẩm có sẵn qua download, API, hay web/mobile UI? Hãy chắc rằng bạn dễ dàng truy cập bản đầu tiên và các bản release tiếp theo.
- **Support**: không thể xem nhẹ support, và nó thường không minh bạch với người mua. Mô hình support của sản phẩm là gì, support có tốn thêm phí không? Vendor thường bán support với một khoản phí riêng. Hãy hiểu rõ chi phí để có support, đồng thời hiểu cái gì được support cover và cái gì không. Bất cứ thứ gì không được support cover sẽ là trách nhiệm của bạn phải sở hữu và quản lý.
- **Releases and bug fixes**: vendor có minh bạch về lịch release, các cải tiến và bug fix không? Những bản cập nhật đó có dễ dàng đến tay bạn không?
- **Sales cycle and pricing**: vendor thường đưa giá on-demand, nhất là với sản phẩm SaaS, và giảm giá nếu bạn cam kết một thỏa thuận dài hạn. Hãy hiểu đánh đổi giữa trả theo mức dùng (pay as you go) và trả trước. Trả một khoản trọn gói có đáng không, hay tiền của bạn nên dùng vào chỗ khác?
- **Company finances**: công ty có sống được không? Nếu công ty đã gọi vốn VC, bạn có thể tra funding của họ trên các trang như Crunchbase. Công ty còn bao nhiêu runway, và vài năm nữa còn hoạt động không?
- **Logos versus revenue**: công ty tập trung tăng số khách hàng (logos) hay cố tăng doanh thu? Bạn có thể bất ngờ về số công ty chủ yếu quan tâm tới tăng số khách hàng, số GitHub stars hay số thành viên kênh Slack mà không có doanh thu để tạo nền tài chính vững.
- **Community support**: công ty có thực sự hỗ trợ bản cộng đồng của dự án OSS không? Công ty đóng góp bao nhiêu vào codebase OSS cộng đồng? Đã có những tranh cãi về việc một số vendor "chiếm" (co-opt) dự án OSS rồi đóng góp lại rất ít giá trị cho cộng đồng. Nếu công ty đóng cửa, khả năng sản phẩm vẫn sống được dưới dạng open source do cộng đồng hỗ trợ là bao nhiêu?

Cũng lưu ý rằng các cloud cũng bán sản phẩm open source managed của riêng họ. Nếu một cloud vendor thấy một sản phẩm hay dự án nào có traction, hãy chờ đợi vendor đó đưa ra phiên bản của mình. Việc này trải từ ví dụ đơn giản (Linux open source chạy trên VM) đến các managed service cực kỳ phức tạp (Kafka fully managed). Động cơ rất đơn giản: cloud kiếm tiền từ consumption. Càng nhiều dịch vụ trong một hệ sinh thái cloud thì càng có nhiều khả năng khách hàng bị "dính" (stickiness) và chi tiêu nhiều hơn.

## Proprietary walled gardens: independent offerings   ^[fundamentals-of-data-engineering#s224-s230]

Dù OSS có mặt khắp nơi, vẫn có một thị trường lớn cho công nghệ không phải OSS; một số công ty lớn nhất ngành dữ liệu bán sản phẩm closed source. Sách xét hai loại *proprietary walled garden* chính: công ty độc lập (independent) và dịch vụ của cloud platform.

**Independent offerings.** Bức tranh tool dữ liệu đã tăng trưởng theo cấp số nhân trong vài năm gần đây; mỗi ngày lại có sản phẩm độc lập mới cho tool dữ liệu. Nhờ có thể gọi vốn từ các quỹ VC dư dả tiền, những công ty dữ liệu này scale được và thuê được các đội kỹ sư, sales và marketing giỏi. Kết quả là người dùng có một số lựa chọn sản phẩm rất tốt trên thị trường, nhưng cũng phải lội qua vô số "tạp âm" sales và marketing. Tại thời điểm viết sách, giai đoạn tốt đẹp của nguồn vốn dễ dãi cho các công ty dữ liệu đang kết thúc — nhưng đó là một câu chuyện dài khác mà hệ quả vẫn đang diễn ra.

Thường một công ty bán tool dữ liệu sẽ không công bố nó dưới dạng OSS mà cung cấp một giải pháp proprietary. Dù không có được sự minh bạch của một giải pháp OSS thuần, một giải pháp proprietary độc lập vẫn có thể chạy rất tốt, nhất là dưới dạng fully managed service trên cloud. Những điều cần cân nhắc với một independent offering:

| Yếu tố | Câu hỏi |
| --- | --- |
| Interoperability | Có tương tác với tool đã chọn (OSS, independent khác, cloud) — thử trước khi mua |
| Mindshare & market share | Có phổ biến, hiện diện thị trường, review tốt không |
| Documentation & support | Giải quyết vấn đề qua docs hay support có rõ ràng |
| Pricing | Giá có dễ hiểu; lập kịch bản dùng thấp/trung bình/cao kèm chi phí; đàm phán hợp đồng, giảm giá; mất bao nhiêu linh hoạt khi ký; cam kết giá tương lai |
| Longevity | Công ty có sống đủ lâu; xem funding, review, hỏi bạn bè và mạng xã hội |

Diễn giải từng yếu tố:

- **Interoperability**: đảm bảo tool tương tác được với các tool khác bạn đã chọn (OSS, các sản phẩm độc lập khác, dịch vụ cloud...). Interoperability là then chốt, nên hãy chắc rằng bạn được dùng thử trước khi mua.
- **Mindshare and market share**: giải pháp có phổ biến không? Nó có chỗ đứng trên thị trường không? Nó có được khách hàng đánh giá tích cực không?
- **Documentation and support**: vấn đề và câu hỏi chắc chắn sẽ nảy sinh. Cách giải quyết vấn đề của bạn — qua tài liệu hoặc qua support — có rõ ràng không?
- **Pricing**: giá có dễ hiểu không? Hãy vạch ra các kịch bản sử dụng có xác suất thấp, trung bình và cao, kèm chi phí tương ứng. Bạn có đàm phán được hợp đồng kèm giảm giá không? Có đáng không? Ký hợp đồng thì bạn mất bao nhiêu linh hoạt, cả trong đàm phán lẫn khả năng thử lựa chọn mới? Bạn có lấy được cam kết trong hợp đồng về giá tương lai không?
- **Longevity**: công ty có sống đủ lâu để bạn thu được giá trị từ sản phẩm không? Nếu công ty đã gọi vốn, hãy tìm hiểu tình hình funding. Xem review của người dùng. Hỏi bạn bè và đăng câu hỏi trên mạng xã hội về trải nghiệm của người dùng với sản phẩm. Hãy chắc rằng bạn biết mình đang dấn thân vào điều gì.

## Cloud platform proprietary services   ^[fundamentals-of-data-engineering#s231-s233]

Cloud vendor phát triển và bán các dịch vụ proprietary của mình cho storage, database và nhiều thứ khác. Nhiều giải pháp trong số này vốn là tool nội bộ được các công ty "anh em" dùng. Ví dụ, Amazon tạo database **DynamoDB** để vượt qua giới hạn của database quan hệ truyền thống và xử lý lượng lớn dữ liệu người dùng và đơn hàng khi Amazon.com lớn thành một gã khổng lồ. Sau đó Amazon cung cấp dịch vụ DynamoDB chỉ trên AWS; nay nó là một sản phẩm được đánh giá rất cao, được các công ty ở mọi quy mô và mức trưởng thành sử dụng. Cloud vendor thường bundle các sản phẩm của mình để chúng chạy tốt với nhau; mỗi cloud có thể tạo "stickiness" với người dùng bằng cách xây một hệ sinh thái tích hợp mạnh.

Các yếu tố cần cân nhắc với một dịch vụ proprietary của cloud:

- **Performance versus price comparisons**: dịch vụ của cloud có tốt hơn hẳn bản độc lập hoặc bản OSS không? TCO của việc chọn dịch vụ của cloud là bao nhiêu?
- **Purchase considerations**: giá on-demand có thể đắt. Bạn có giảm được chi phí bằng cách mua reserved capacity hoặc ký một thỏa thuận cam kết dài hạn không?

## Lời khuyên build vs buy   ^[fundamentals-of-data-engineering#s234]

Build versus buy quay về việc biết lợi thế cạnh tranh của mình và biết chỗ nào đáng đầu tư nguồn lực cho tùy biến. Nhìn chung, tác giả mặc định ưu tiên **OSS và COSS**, điều này giải phóng bạn để tập trung cải thiện những mảng mà các lựa chọn đó chưa đủ. Hãy tập trung vào vài mảng mà việc tự build sẽ thêm giá trị đáng kể hoặc giảm ma sát đáng kể.

Đừng coi overhead vận hành nội bộ là sunk cost. Có giá trị rất lớn trong việc nâng kỹ năng đội dữ liệu hiện có để xây các hệ thống tinh vi trên managed platform, thay vì "trông trẻ" server on-premises. Ngoài ra, hãy nghĩ về cách một công ty kiếm tiền, nhất là đội sales và đội customer experience của họ — điều này thường cho thấy bạn sẽ được đối xử thế nào trong chu kỳ bán hàng và khi đã là khách hàng trả tiền.

Cuối cùng: ai chịu trách nhiệm ngân sách trong công ty bạn? Người đó quyết định dự án và công nghệ nào được cấp tiền ra sao? Trước khi làm business case cho COSS hay managed service, có nên thử dùng OSS trước không? Điều bạn không muốn nhất là lựa chọn công nghệ bị treo lơ lửng trong khi chờ duyệt ngân sách. Như câu nói cũ, *time kills deals* — thời gian giết chết thương vụ. Trong trường hợp của bạn, càng treo lâu thì khả năng việc duyệt ngân sách "chết" càng cao. Hãy biết trước ai kiểm soát ngân sách và cái gì sẽ được duyệt thành công.

## Monolith   ^[fundamentals-of-data-engineering#s235-s236]

Monolith versus modular là một cuộc tranh luận lâu đời khác trong kiến trúc phần mềm. Hệ thống monolith là hệ tự chứa, thường thực hiện nhiều chức năng trong một hệ thống duy nhất. Phe monolith chuộng sự đơn giản của việc có mọi thứ ở một chỗ: dễ suy luận về một thực thể duy nhất, và đi nhanh hơn vì ít thành phần chuyển động. Phe **modular** nghiêng về các công nghệ decoupled, best-of-breed, mỗi thứ làm thật giỏi việc riêng của nó. Nhất là khi sản phẩm trong thế giới dữ liệu thay đổi rất nhanh, lập luận của họ là nên nhắm tới interoperability giữa một tập giải pháp luôn thay đổi. Vậy nên chọn cách nào cho data engineering stack? Phần này xem xét các đánh đổi.

**Monolith** (Figure 4-4: monolith gắn chặt các service của nó) đã là trụ cột công nghệ trong nhiều thập kỷ. Thời waterfall, các bản release phần mềm rất lớn, coupling chặt và đi với nhịp chậm; những đội lớn cùng làm để giao một codebase duy nhất chạy được. Hệ thống dữ liệu monolith vẫn còn tới ngày nay, với các vendor phần mềm lâu đời như **Informatica** và framework open source như **Spark**.

Ưu điểm của monolith là dễ suy luận, gánh nặng nhận thức và context switching thấp hơn vì mọi thứ tự chứa. Thay vì làm việc với hàng chục công nghệ, bạn làm việc với "một" công nghệ và thường chỉ một ngôn ngữ lập trình chính. Monolith là lựa chọn tuyệt vời nếu bạn muốn sự đơn giản khi suy luận về kiến trúc và quy trình của mình.

Tất nhiên monolith có nhược điểm:

- **Brittle (dễ vỡ)**: vì số thành phần chuyển động khổng lồ, việc update và release lâu hơn và có xu hướng gom cả "bồn rửa bát" (the kitchen sink) vào. Nếu hệ thống có bug — hy vọng phần mềm đã được test kỹ trước khi release! — bug đó có thể gây hại cho toàn hệ thống.
- **Sự cố do người dùng gây ra**: tác giả từng thấy một pipeline ETL monolith mất **48 giờ** để chạy. Hỏng ở bất cứ đâu trong pipeline thì toàn bộ quy trình phải chạy lại từ đầu. Trong khi đó, người dùng nghiệp vụ sốt ruột chờ báo cáo — vốn mặc định đã trễ hai ngày và thường tới còn muộn hơn nhiều. Sự cố xảy ra thường xuyên tới mức hệ thống monolith đó cuối cùng bị vứt bỏ.
- **Multitenancy**: trong hệ monolith, multitenancy có thể là vấn đề lớn vì khó cô lập workload của nhiều người dùng. Trong một data warehouse on-prem, một user-defined function có thể ngốn đủ CPU để làm chậm hệ thống cho người dùng khác. Xung đột giữa các dependency và tranh chấp tài nguyên là nguồn đau đầu thường xuyên.
- **Khó thoát**: nếu vendor hay dự án open source chết, chuyển sang hệ mới sẽ rất đau đớn. Vì mọi quy trình của bạn nằm trong monolith, việc rút ra khỏi hệ thống đó và chuyển lên nền tảng mới sẽ tốn kém cả thời gian lẫn tiền bạc.

## Modularity   ^[fundamentals-of-data-engineering#s237]

*Modularity* (Figure 4-5: với modularity, mỗi service decoupled khỏi service khác) là một khái niệm cũ trong software engineering, nhưng các hệ phân tán modular chỉ thực sự thịnh hành cùng sự trỗi dậy của **microservices**. Thay vì dựa vào một monolith khổng lồ để đáp ứng mọi nhu cầu, sao không tách hệ thống và quy trình thành các vùng quan tâm tự chứa? Microservices có thể giao tiếp qua API, cho phép developer tập trung vào domain của mình trong khi vẫn để ứng dụng của họ được các microservice khác truy cập. Đây là xu hướng trong software engineering và ngày càng thấy nhiều trong các hệ thống dữ liệu hiện đại.

Các công ty công nghệ lớn là động lực chính của phong trào microservices. **Bezos API mandate** nổi tiếng giảm coupling giữa các ứng dụng, cho phép refactor và phân rã chúng. Bezos cũng áp đặt **two-pizza rule**: không đội nào được lớn tới mức hai chiếc pizza không đủ cho cả nhóm ăn. Trên thực tế, điều này nghĩa là một đội có nhiều nhất năm thành viên. Giới hạn này cũng giới hạn độ phức tạp của phạm vi trách nhiệm của đội — nhất là codebase mà đội quản lý được. Một ứng dụng monolith lớn có thể cần một nhóm một trăm người; chia developer thành các nhóm nhỏ năm người buộc ứng dụng phải được tách thành những mảnh nhỏ, quản lý được, loosely coupled.

Trong môi trường microservice modular, các thành phần có thể hoán đổi, và có thể tạo ứng dụng **polyglot** (nhiều ngôn ngữ lập trình): một service Java có thể thay một service viết bằng Python. Khách hàng của service chỉ cần quan tâm tới đặc tả kỹ thuật của API service, không cần biết chi tiết hiện thực phía sau.

Công nghệ xử lý dữ liệu đã chuyển sang mô hình modular bằng cách hỗ trợ mạnh interoperability. Dữ liệu được lưu ở object storage theo một định dạng chuẩn như **Parquet** trong data lake và lakehouse. Bất kỳ tool xử lý nào hỗ trợ định dạng đó đều đọc được dữ liệu và ghi kết quả đã xử lý trở lại lake để một tool khác xử lý tiếp. Cloud data warehouse hỗ trợ tương tác với object storage qua import/export bằng định dạng chuẩn và **external tables** — tức query chạy trực tiếp trên dữ liệu trong data lake.

Trong hệ sinh thái dữ liệu hôm nay, công nghệ mới xuất hiện với tốc độ chóng mặt, và phần lớn nhanh chóng cũ kỹ, lỗi thời — rồi lặp lại. Khả năng thay tool khi công nghệ thay đổi là vô giá. Tác giả xem data modularity là một paradigm mạnh hơn data engineering kiểu monolith: modularity cho phép kỹ sư chọn công nghệ tốt nhất cho từng việc hay từng bước trong pipeline.

Nhược điểm của modularity là có nhiều thứ hơn phải suy luận. Thay vì xử lý một hệ thống duy nhất, giờ bạn có thể có vô số hệ thống phải hiểu và vận hành. Interoperability là một nguồn đau đầu tiềm tàng; hy vọng các hệ thống này "chơi đẹp" với nhau.

Chính vấn đề này khiến tác giả tách **orchestration** thành một undercurrent riêng thay vì đặt nó dưới data management. Orchestration cũng quan trọng với kiến trúc dữ liệu monolith — hãy xem thành công của các tool như **Control-M của BMC Software** trong mảng data warehousing truyền thống. Nhưng điều phối năm hay mười tool phức tạp hơn nhiều so với điều phối một tool. Orchestration trở thành chất "keo" gắn các module của data stack lại với nhau.

## Distributed monolith pattern   ^[fundamentals-of-data-engineering#s238]

*Distributed monolith pattern* là một kiến trúc phân tán nhưng vẫn chịu nhiều hạn chế của kiến trúc monolith. Ý tưởng cơ bản: ta chạy một hệ phân tán với các service khác nhau làm các việc khác nhau, nhưng các service và node vẫn dùng chung một tập dependency hoặc một codebase chung.

Một ví dụ tiêu chuẩn là **cluster Hadoop truyền thống**. Một cluster Hadoop có thể đồng thời host nhiều framework như Hive, Pig hay Spark. Cluster cũng có nhiều dependency nội bộ, và chạy các thành phần lõi của Hadoop: Hadoop common libraries, HDFS, YARN và Java. Trên thực tế, một cluster thường chỉ cài một phiên bản cho mỗi thành phần. Một hệ Hadoop on-prem tiêu chuẩn đòi hỏi quản lý một môi trường chung phải chạy được cho mọi người dùng và mọi job. Quản lý nâng cấp và cài đặt là thách thức lớn: buộc các job nâng cấp dependency thì có nguy cơ làm hỏng chúng; còn giữ hai phiên bản của một framework thì thêm độ phức tạp.

Một số công nghệ orchestration hiện đại dựa trên Python — ví dụ **Apache Airflow** — cũng gặp vấn đề này. Dù dùng kiến trúc decoupled và bất đồng bộ cao, mọi service chạy cùng codebase với cùng dependency. Executor nào cũng có thể chạy task nào, nên một client library cho một task duy nhất chạy trong một DAG phải được cài trên toàn cluster. Điều phối nhiều tool đồng nghĩa với cài client library cho hàng loạt API, và xung đột dependency là vấn đề thường trực.

Giải pháp thứ nhất cho các vấn đề của distributed monolith là **ephemeral infrastructure** trong môi trường cloud: mỗi job có server hoặc cluster tạm riêng được cài dependency của nó. Mỗi cluster vẫn rất monolith, nhưng tách các job ra làm giảm xung đột đáng kể. Pattern này nay khá phổ biến với Spark, qua các dịch vụ như **Amazon EMR** và **Google Cloud Dataproc**.

Giải pháp thứ hai là phân rã distributed monolith một cách đúng đắn thành nhiều môi trường phần mềm bằng **container** (sách bàn thêm về container ở phần "Serverless Versus Servers" — xem [[#Containers]]).

## Lời khuyên monolith vs modular   ^[fundamentals-of-data-engineering#s239-s242]

Monolith hấp dẫn vì dễ hiểu và giảm độ phức tạp, nhưng cái giá phải trả rất cao: có thể mất linh hoạt, mất opportunity cost, và chu kỳ phát triển nhiều ma sát. Một số điều cần cân nhắc khi đánh giá monolith so với các lựa chọn modular:

- **Interoperability**: thiết kế kiến trúc để chia sẻ và tương tác (architect for sharing and interoperability).
- **Tránh "bear trap"**: thứ dễ bước vào có thể đau đớn hoặc không thể thoát ra.
- **Flexibility**: mọi thứ trong lĩnh vực dữ liệu hiện đang chuyển động rất nhanh. Cam kết với một monolith làm giảm linh hoạt và giảm khả năng đưa ra quyết định reversible.

## Serverless   ^[fundamentals-of-data-engineering#s243-s244]

Một xu hướng lớn của các nhà cung cấp cloud là *serverless*, cho phép developer và data engineer chạy ứng dụng mà không phải quản lý server phía sau. Serverless cho time to value nhanh với các use case phù hợp; với trường hợp khác, nó có thể không hợp. Phần này xem cách đánh giá serverless có hợp với bạn không.

Dù serverless đã tồn tại khá lâu, xu hướng serverless chỉ thực sự bùng nổ với **AWS Lambda năm 2014**. Với lời hứa chạy những đoạn code nhỏ khi cần mà không phải quản lý server, serverless bùng nổ về độ phổ biến. Lý do chính là chi phí và sự tiện lợi: thay vì trả chi phí cho một server, sao không chỉ trả tiền khi code của bạn được gọi?

Serverless có nhiều dạng. Dù function as a service (**FaaS**) cực kỳ phổ biến, các hệ serverless có trước cả AWS Lambda. Ví dụ, **BigQuery** của Google Cloud là serverless theo nghĩa data engineer không cần quản lý hạ tầng backend, và hệ thống scale về 0 rồi tự động scale lên để xử lý các query lớn. Chỉ cần nạp dữ liệu vào hệ thống và bắt đầu query. Bạn trả tiền theo lượng dữ liệu query tiêu thụ cộng một khoản nhỏ để lưu dữ liệu. Mô hình thanh toán này — trả cho consumption và storage — ngày càng phổ biến.

Khi nào serverless hợp lý? Như nhiều dịch vụ cloud khác, câu trả lời là "tùy"; data engineer nên hiểu chi tiết cách tính giá của cloud để dự đoán khi nào triển khai serverless sẽ trở nên đắt. Xét riêng trường hợp AWS Lambda, nhiều kỹ sư đã tìm ra mẹo để chạy batch workload với chi phí rất thấp — chú thích của sách dẫn bài "Running FFmpeg on AWS Lambda for 1.9% the Cost of AWS Elastic Transcoder" (Evan Sangaline, Intoli blog, 2018). Mặt khác, serverless function chịu một sự kém hiệu quả cố hữu do overhead. Xử lý một event cho mỗi lần gọi function ở tần suất event cao có thể **đắt một cách thảm họa**, nhất là khi các cách đơn giản hơn như multithreading hay multiprocessing là lựa chọn thay thế rất tốt.

Như các mảng ops khác, điều cốt yếu là **monitor và model**. *Monitor* để xác định chi phí mỗi event trong môi trường thực tế và thời gian chạy tối đa của serverless; *model* bằng chi phí mỗi event đó để xác định tổng chi phí khi tần suất event tăng. Việc model cũng nên gồm các kịch bản xấu nhất — điều gì xảy ra nếu site bị một bầy bot (bot swarm) hay một cuộc tấn công DDoS đánh vào?

## Containers   ^[fundamentals-of-data-engineering#s245]

Cùng với serverless và microservices, *container* là một trong những công nghệ vận hành đang lên mạnh nhất tại thời điểm viết sách. Container đóng vai trò trong cả serverless lẫn microservices.

Container thường được gọi là *lightweight virtual machine* (VM nhẹ). Một VM truyền thống bọc cả một hệ điều hành, còn container đóng gói một user space cô lập (như một filesystem và vài process); nhiều container như vậy có thể cùng tồn tại trên một hệ điều hành host. Cách này mang lại một số lợi ích chính của ảo hóa (cô lập dependency và code) mà không phải mang theo overhead của cả một kernel hệ điều hành.

Một node phần cứng có thể host nhiều container với phân bổ tài nguyên chi tiết. Tại thời điểm viết sách, container tiếp tục phổ biến hơn, cùng với **Kubernetes** — một hệ thống quản lý container. Môi trường serverless thường chạy trên container phía sau. Thực ra, Kubernetes là một dạng môi trường serverless, vì nó cho developer và đội ops deploy microservices mà không phải lo chi tiết về các máy nơi chúng được deploy.

Container cung cấp lời giải một phần cho các vấn đề của distributed monolith đã nhắc ở trên. Ví dụ, Hadoop nay hỗ trợ container, cho phép mỗi job có dependency cô lập riêng.

Cluster container không cung cấp mức bảo mật và cô lập bằng VM đầy đủ. **Container escape** — nói rộng là một lớp exploit trong đó code trong container giành được quyền ở mức hệ điều hành, bên ngoài container — đủ phổ biến để được xem là rủi ro với multitenancy. Trong khi **Amazon EC2** là một môi trường thực sự multitenant, với VM của nhiều khách hàng được host trên cùng phần cứng, thì một cluster Kubernetes chỉ nên host code trong một môi trường tin cậy lẫn nhau (ví dụ bên trong tường rào của một công ty). Ngoài ra, quy trình code review và vulnerability scanning là cốt yếu để đảm bảo developer không đưa vào lỗ hổng bảo mật.

Nhiều dạng container platform bổ sung thêm tính năng serverless. Các nền tảng containerized function chạy container như những đơn vị ephemeral được kích hoạt bởi event thay vì như service chạy thường trực (chú thích của sách nêu ví dụ: **OpenFaaS, Knative và Google Cloud Run**). Cách này cho người dùng sự đơn giản của AWS Lambda cùng toàn bộ sự linh hoạt của môi trường container, thay vì runtime rất hạn chế của Lambda. Còn các dịch vụ như **AWS Fargate** và **Google App Engine** chạy container mà không cần quản lý compute cluster như Kubernetes đòi hỏi; các dịch vụ này cũng cô lập hoàn toàn container, ngăn các vấn đề bảo mật gắn với multitenancy.

Abstraction sẽ tiếp tục lan khắp data stack. Hãy xem tác động của Kubernetes lên việc quản lý cluster: bạn có thể tự quản lý cluster Kubernetes — và nhiều đội kỹ sư làm vậy — nhưng ngay cả Kubernetes nay cũng có sẵn rộng rãi dưới dạng managed service. Sau Kubernetes sẽ là gì? Tác giả cũng háo hức như người đọc để biết.

## Đánh giá server vs serverless   ^[fundamentals-of-data-engineering#s246-s249]

Vì sao bạn lại muốn tự chạy server thay vì dùng serverless? Có vài lý do. **Chi phí** là yếu tố lớn: serverless kém hợp lý khi mức dùng và chi phí vượt chi phí liên tục để chạy và bảo trì một server (Figure 4-6: chi phí serverless so với dùng một server). Ở một quy mô nhất định, lợi ích kinh tế của serverless có thể giảm và việc chạy server trở nên hấp dẫn hơn.

**Tùy biến, sức mạnh và kiểm soát** là những lý do lớn khác để chọn server thay vì serverless: một số framework serverless có thể yếu hoặc bị hạn chế với một số use case. Những điều cần cân nhắc khi dùng server, đặc biệt trên cloud, nơi tài nguyên server là ephemeral:

- **Expect servers to fail (chờ đợi server hỏng)**: server sẽ hỏng. Tránh dùng một server "special snowflake" được tùy biến quá mức và dễ vỡ, vì nó tạo ra một điểm yếu rõ rệt trong kiến trúc. Thay vào đó, coi server là tài nguyên ephemeral mà bạn tạo khi cần rồi xóa. Nếu ứng dụng cần cài code cụ thể trên server, hãy dùng boot script hoặc build một image. Deploy code lên server qua một pipeline CI/CD.
- **Use clusters and autoscaling**: tận dụng khả năng của cloud để tăng giảm tài nguyên compute theo nhu cầu. Khi mức dùng ứng dụng tăng, hãy cluster hóa các application server và dùng khả năng autoscaling để tự động scale ngang ứng dụng khi nhu cầu tăng.
- **Treat your infrastructure as code**: tự động hóa không chỉ áp dụng cho server mà nên mở rộng sang hạ tầng bất cứ khi nào có thể. Deploy hạ tầng (server hoặc thứ khác) bằng các deployment manager như **Terraform, AWS CloudFormation và Google Cloud Deployment Manager**.
- **Use containers**: với workload tinh vi hơn hoặc nặng, có dependency cài đặt phức tạp, hãy cân nhắc dùng container trên một server đơn hoặc trên Kubernetes.

## Lời khuyên serverless   ^[fundamentals-of-data-engineering#s250-s256]

Một số cân nhắc chính để quyết định serverless có hợp với bạn không:

| Yếu tố | Hướng dẫn |
| --- | --- |
| Workload size & complexity | Serverless hợp task đơn giản, rời rạc; nhiều thành phần hoặc cần nhiều compute/memory → container + Kubernetes |
| Execution frequency & duration | Nền tảng giới hạn tần suất, concurrency, thời gian chạy; không vừa giới hạn → container |
| Requests & networking | Mạng đơn giản hóa, không hỗ trợ đủ VPC, firewall |
| Language | Ngôn ngữ không được hỗ trợ chính thức → container |
| Runtime limitations | Không có abstraction OS đầy đủ, bị giới hạn ở runtime image cụ thể |
| Cost | Ít event thì rẻ, chi phí tăng nhanh theo số event — nguồn hóa đơn bất ngờ thường gặp |

Diễn giải từng yếu tố:

- **Workload size and complexity**: serverless hợp nhất với các task và workload đơn giản, rời rạc. Nó không phù hợp bằng nếu bạn có nhiều thành phần chuyển động hoặc cần nhiều "mã lực" compute hay memory; khi đó hãy cân nhắc container và một framework orchestration workflow container như Kubernetes.
- **Execution frequency and duration**: ứng dụng serverless của bạn sẽ xử lý bao nhiêu request mỗi giây? Mỗi request mất bao lâu để xử lý? Các nền tảng serverless trên cloud có giới hạn về tần suất thực thi, concurrency và thời gian chạy. Nếu ứng dụng không vận hành gọn trong các giới hạn này, đã đến lúc cân nhắc cách tiếp cận hướng container.
- **Requests and networking**: nền tảng serverless thường dùng một dạng mạng đơn giản hóa và không hỗ trợ mọi tính năng mạng ảo của cloud, như VPC và firewall.
- **Language**: bạn thường dùng ngôn ngữ gì? Nếu nó không thuộc các ngôn ngữ được nền tảng serverless hỗ trợ chính thức, nên cân nhắc container.
- **Runtime limitations**: nền tảng serverless không cho bạn abstraction hệ điều hành đầy đủ; bạn bị giới hạn trong một runtime image cụ thể.
- **Cost**: serverless function cực kỳ tiện nhưng có thể đắt. Khi function chỉ xử lý vài event, chi phí thấp; chi phí tăng nhanh khi số event tăng. Kịch bản này là nguồn thường gặp của những hóa đơn cloud bất ngờ.

Cuối cùng, abstraction thường thắng. Tác giả khuyên xem xét dùng **serverless trước**, rồi chuyển sang server — kèm container và orchestration nếu được — khi đã vượt quá khả năng của các lựa chọn serverless.

## Benchmark wars   ^[fundamentals-of-data-engineering#s257-s261]

Hãy tưởng tượng bạn là một tỷ phú đang chọn phương tiện di chuyển mới và đã thu hẹp còn hai lựa chọn:

- **787 Business Jet**: tầm bay 9,945 hải lý (với 25 hành khách); tốc độ tối đa 0.90 Mach; tốc độ cruise 0.85 Mach; sức chứa nhiên liệu 101,323 kg; trọng lượng cất cánh tối đa (MTOW) 227,930 kg; lực đẩy tối đa 128,000 pound.
- **Tesla Model S Plaid**: tầm đi 560 km; tốc độ tối đa 322 km/h; 0–100 km/h trong 2.1 giây; dung lượng pin 100 kWh; thời gian một vòng Nurburgring 7 phút 30.9 giây; 1020 mã lực; mô-men xoắn 1050 lb-ft.

Lựa chọn nào có hiệu năng tốt hơn? Không cần biết nhiều về xe hay máy bay cũng thấy đây là một phép so sánh ngớ ngẩn: một bên là máy bay riêng thân rộng thiết kế cho bay liên lục địa, bên kia là siêu xe điện.

Những so sánh "táo với cam" như vậy xuất hiện liên tục trong mảng database. Benchmark hoặc so sánh các database được tối ưu cho những use case hoàn toàn khác nhau, hoặc dùng kịch bản test chẳng giống gì nhu cầu thực tế. Gần đây, tác giả thấy một đợt benchmark wars mới bùng lên giữa các vendor lớn trong mảng dữ liệu. Tác giả hoan nghênh benchmark và mừng khi thấy nhiều vendor database cuối cùng đã bỏ **DeWitt clause** khỏi hợp đồng khách hàng (chú thích dẫn bài của Justin Olsson và Reynold Xin trên blog Databricks, 2021, về việc loại bỏ DeWitt clause phản cạnh tranh). Dù vậy, người mua hãy cẩn trọng: mảng dữ liệu đầy những benchmark vô nghĩa (chú thích nêu "một kinh điển của thể loại này": "Data Warehouse in the Cloud Benchmark" của William McKnight và Jake Dolezal, GigaOm, 2019). Dưới đây là vài mánh thường dùng để "đặt ngón tay lên bàn cân" benchmark:

| Mánh | Mô tả | Cách đối phó |
| --- | --- | --- |
| Big data... cho thập niên 1990 | Tuyên bố petabyte nhưng dataset benchmark vừa bộ nhớ điện thoại; dữ liệu nằm hết trong SSD/RAM, query lặp lại cùng dữ liệu → hiệu năng ảo; dataset nhỏ còn giảm chi phí RAM/SSD khi so giá | Mô phỏng kích thước dữ liệu và query thực tế; đánh giá hiệu năng và chi phí theo nhu cầu chi tiết |
| So sánh chi phí vô nghĩa | Nhiều hệ MPP không tạo/xóa nhanh được dù trên cloud, chạy nhiều năm; DB khác tính theo query hoặc theo giây. So hệ ephemeral và non-ephemeral theo cost-per-second là vô nghĩa | — |
| Asymmetric optimization | Vd so MPP row-based với columnar DB bằng join phức tạp trên dữ liệu chuẩn hóa cao (tối ưu cho row-based, columnar cần đổi schema); thêm tối ưu join (pre-indexing join) cho hệ mình mà không tuning tương đương cho đối thủ (vd materialized view) | — |

Diễn giải từng mánh:

- **Big Data... for the 1990s**: các sản phẩm tuyên bố hỗ trợ "big data" ở quy mô petabyte thường dùng dataset benchmark nhỏ tới mức vừa gọn trong bộ nhớ smartphone của bạn. Với các hệ dựa vào tầng caching để có hiệu năng, dataset test nằm trọn trong SSD hoặc memory, và benchmark có thể cho thấy hiệu năng siêu cao bằng cách query lặp đi lặp lại cùng một dữ liệu. Dataset test nhỏ cũng giảm tối đa chi phí RAM và SSD khi so giá. Để benchmark cho use case thực tế, bạn phải mô phỏng kích thước dữ liệu và query thực tế dự kiến, và đánh giá hiệu năng query cùng chi phí tài nguyên dựa trên đánh giá chi tiết nhu cầu của mình.
- **Nonsensical cost comparisons**: so sánh chi phí vô nghĩa là mánh tiêu chuẩn khi phân tích price/performance hay TCO. Ví dụ, nhiều hệ MPP không thể tạo và xóa dễ dàng ngay cả khi nằm trên cloud; một khi đã cấu hình, chúng chạy nhiều năm liền. Các database khác hỗ trợ mô hình compute động và tính phí theo query hoặc theo giây sử dụng. So sánh hệ ephemeral và non-ephemeral trên cơ sở chi phí mỗi giây là vô nghĩa, nhưng tác giả thấy điều này liên tục trong benchmark.
- **Asymmetric optimization**: trò lừa tối ưu bất đối xứng xuất hiện dưới nhiều dạng; một ví dụ: vendor thường so một hệ MPP row-based với một columnar database bằng benchmark chạy các query join phức tạp trên dữ liệu chuẩn hóa cao. Mô hình dữ liệu chuẩn hóa là tối ưu cho hệ row-based, còn hệ columnar chỉ phát huy hết tiềm năng khi có một số thay đổi schema. Tệ hơn nữa, vendor còn "tiếp thêm" cho hệ của mình một liều tối ưu join (ví dụ pre-indexing join) mà không áp dụng tuning tương đương cho database đối thủ (ví dụ đưa join vào một materialized view).

**Caveat emptor** — người mua hãy cẩn trọng: như mọi thứ trong công nghệ dữ liệu, hãy tự làm bài tập trước khi mù quáng dựa vào benchmark của vendor để đánh giá và chọn công nghệ.

## Undercurrents: data management, DataOps, data architecture   ^[fundamentals-of-data-engineering#s262-s265]

Như chương này cho thấy, data engineer có rất nhiều điều phải cân nhắc khi đánh giá công nghệ. Dù chọn công nghệ gì, hãy hiểu nó hỗ trợ các undercurrent của data engineering lifecycle thế nào. Sách điểm lại ngắn gọn từng undercurrent.

**Data management** là một lĩnh vực rộng, và với các công nghệ, không phải lúc nào cũng rõ một công nghệ có coi data management là mối quan tâm chính hay không. Ví dụ, phía sau, một vendor bên thứ ba có thể dùng các best practice về data management — regulatory compliance, security, privacy, data quality và governance — nhưng giấu các chi tiết này sau một lớp UI hạn chế. Trong trường hợp đó, khi đánh giá sản phẩm, nên hỏi công ty về thực hành data management của họ. Vài câu hỏi mẫu nên hỏi:

- Bạn bảo vệ dữ liệu khỏi breach thế nào, cả từ bên ngoài lẫn từ bên trong?
- Sản phẩm của bạn tuân thủ GDPR, CCPA và các quy định data privacy khác ra sao?
- Bạn có cho phép tôi tự host dữ liệu để tuân thủ các quy định này không?
- Bạn đảm bảo data quality thế nào, và đảm bảo tôi đang xem đúng dữ liệu trong giải pháp của bạn ra sao?

Còn nhiều câu hỏi khác; đây chỉ là vài cách nghĩ về data management liên quan tới việc chọn đúng công nghệ. Những câu hỏi này cũng nên áp dụng cho các giải pháp OSS bạn đang cân nhắc.

**DataOps**: sự cố sẽ xảy ra — chắc chắn vậy. Một server hay database có thể chết, một region của cloud có thể bị outage, bạn có thể deploy code lỗi, dữ liệu xấu có thể lọt vào data warehouse, và những vấn đề khó lường khác có thể xảy ra. Khi đánh giá một công nghệ mới: bạn kiểm soát việc deploy code mới tới đâu, bạn sẽ được cảnh báo thế nào khi có sự cố, và bạn sẽ phản ứng ra sao? Câu trả lời phụ thuộc phần lớn vào loại công nghệ đang cân nhắc. Nếu là OSS, nhiều khả năng bạn chịu trách nhiệm dựng monitoring, hosting và deploy code — bạn sẽ xử lý sự cố thế nào, incident response của bạn là gì? Nếu dùng sản phẩm managed, phần lớn việc vận hành nằm ngoài tầm kiểm soát của bạn. Hãy xem SLA của vendor, cách họ cảnh báo bạn về sự cố, và họ có minh bạch về cách xử lý trường hợp đó không, kể cả việc đưa ra ETA cho bản sửa.

**Data architecture**: như đã bàn ở chương 3, data architecture tốt nghĩa là đánh giá đánh đổi và chọn tool tốt nhất cho việc cần làm, đồng thời giữ cho quyết định reversible. Khi bức tranh dữ liệu biến đổi với tốc độ chóng mặt, *best tool* cho một việc là một mục tiêu di động. Mục tiêu chính là tránh lock-in không cần thiết, đảm bảo interoperability trên toàn data stack, và tạo ROI cao. Hãy chọn công nghệ theo đó.

## Orchestration: ví dụ Airflow   ^[fundamentals-of-data-engineering#s266]

Trong phần lớn chương này, tác giả chủ động tránh bàn quá sâu về bất kỳ công nghệ cụ thể nào. Orchestration là ngoại lệ, vì mảng này hiện bị một công nghệ open source thống trị: **Apache Airflow**.

**Lịch sử**: Maxime Beauchemin khởi xướng dự án Airflow tại Airbnb năm 2014. Airflow được phát triển ngay từ đầu như một dự án open source phi thương mại. Framework nhanh chóng có mindshare đáng kể bên ngoài Airbnb, trở thành dự án Apache Incubator năm 2016 và dự án được Apache bảo trợ đầy đủ năm 2019.

**Ưu điểm** — phần lớn nhờ vị thế thống trị trên thị trường open source:
1. Dự án open source Airflow cực kỳ active, tần suất commit cao và phản hồi nhanh với bug và vấn đề bảo mật; dự án vừa phát hành **Airflow 2**, một đợt refactor lớn của codebase.
2. Airflow có mindshare khổng lồ, với cộng đồng sôi nổi, active trên nhiều nền tảng giao tiếp như Slack, Stack Overflow và GitHub; người dùng dễ tìm câu trả lời cho câu hỏi và vấn đề.
3. Airflow có sẵn dưới dạng thương mại — managed service hoặc bản phân phối phần mềm — qua nhiều vendor, gồm GCP, AWS và Astronomer.io.

**Nhược điểm**: Airflow dựa vào vài thành phần lõi không scale được (scheduler và backend database), có thể thành nút cổ chai về hiệu năng, quy mô và độ tin cậy; các phần scale được của Airflow vẫn theo distributed monolith pattern (xem [[#Distributed monolith pattern]]). Cuối cùng, Airflow thiếu hỗ trợ cho nhiều construct data-native như schema management, lineage và cataloging; và việc phát triển, test workflow Airflow là thách thức.

Sách không bàn đầy đủ các lựa chọn thay thế Airflow, chỉ nhắc vài đối thủ orchestration chính tại thời điểm viết: **Prefect** và **Dagster** nhắm giải quyết một số vấn đề nêu trên bằng cách nghĩ lại các thành phần của kiến trúc Airflow. Liệu có framework và công nghệ orchestration khác chưa được bàn ở đây không? Hãy chắc chắn là có. Tác giả rất khuyên ai đang chọn công nghệ orchestration nghiên cứu các lựa chọn đã nêu, đồng thời làm quen với hoạt động trong mảng này, vì chắc chắn sẽ có diễn biến mới vào lúc bạn đọc sách.

## Software engineering   ^[fundamentals-of-data-engineering#s267]

Là data engineer, bạn nên hướng tới đơn giản hóa và abstraction trên toàn data stack. Mua hoặc dùng giải pháp open source dựng sẵn bất cứ khi nào có thể. Loại bỏ undifferentiated heavy lifting nên là mục tiêu lớn của bạn. Hãy dồn nguồn lực — custom code và tooling — vào những mảng mang lại lợi thế cạnh tranh vững chắc.

Ví dụ: tự tay code kết nối database giữa production database và cloud data warehouse có phải lợi thế cạnh tranh của bạn không? Có lẽ không. Đây là một bài toán đã được giải rất kỹ. Hãy chọn một giải pháp off-the-shelf (open source hoặc managed SaaS) thay vào đó. Thế giới không cần connector database-to-cloud data warehouse thứ một triệu lẻ một.

Mặt khác, vì sao khách hàng mua từ bạn? Doanh nghiệp của bạn nhiều khả năng có điều gì đó đặc biệt trong cách làm việc — có thể là một thuật toán riêng vận hành nền tảng fintech của bạn. Bằng cách abstract đi phần lớn workflow và quy trình dư thừa, bạn có thể tiếp tục mài giũa, tinh chỉnh và tùy biến những thứ thực sự tạo khác biệt cho doanh nghiệp.

## Kết luận chương 4   ^[fundamentals-of-data-engineering#s268]

Chọn đúng công nghệ không phải việc dễ, nhất là khi công nghệ và pattern mới xuất hiện hằng ngày. Hôm nay có lẽ là thời điểm khó hiểu nhất trong lịch sử để đánh giá và chọn công nghệ. Chọn công nghệ là cân bằng giữa use case, chi phí, build versus buy và modularization. Hãy luôn tiếp cận công nghệ giống như cách tiếp cận kiến trúc: đánh giá đánh đổi và nhắm tới quyết định reversible.

## Liên kết
- [[#Open source software (OSS)]] **DETAILS** → [[#Build versus buy]] — các lựa chọn "buy" bắt đầu từ OSS
- [[#Community-managed OSS: tiêu chí đánh giá]] **CONTRASTS_WITH** → [[#Commercial OSS (COSS)]] — tự host bản cộng đồng vs trả vendor quản lý
- [[#Proprietary walled gardens: independent offerings]] **CONTRASTS_WITH** → [[#Cloud platform proprietary services]] — hai dạng proprietary walled garden
- [[#Lời khuyên build vs buy]] **APPLIES_RULE** → [[#Build versus buy]] — mặc định OSS/COSS, chỉ build nơi có lợi thế cạnh tranh
- [[#Monolith]] **CONTRASTS_WITH** → [[#Modularity]] — đơn giản, coupling chặt vs decoupled, best-of-breed
- [[#Distributed monolith pattern]] **EXAMPLE_OF** → [[#Monolith]] — hệ phân tán vẫn mang hạn chế monolith do chung dependency
- [[#Containers]] **DETAILS** → [[#Distributed monolith pattern]] — container cô lập dependency từng job, giải quyết một phần
- [[#Lời khuyên monolith vs modular]] **APPLIES_RULE** → [[#Modularity]] — ưu tiên interoperability và flexibility, tránh bear trap
- [[#Serverless]] **USES** → [[#Containers]] — serverless thường chạy trên container phía sau
- [[#Đánh giá server vs serverless]] **CONTRASTS_WITH** → [[#Serverless]] — khi nào server rẻ và linh hoạt hơn
- [[#Lời khuyên serverless]] **APPLIES_RULE** → [[#Đánh giá server vs serverless]] — serverless trước, server + container khi vượt giới hạn
- [[#Orchestration: ví dụ Airflow]] **EXAMPLE_OF** → [[#Distributed monolith pattern]] — phần scale được của Airflow vẫn là distributed monolith
- [[#Software engineering]] **APPLIES_RULE** → [[#Build versus buy]] — chỉ custom code ở nơi tạo lợi thế cạnh tranh
- [[#Kết luận chương 4]] **EXPLAINS** → [[#Undercurrents: data management, DataOps, data architecture]] — đánh giá đánh đổi, quyết định reversible

## Key Takeaways
- Build chỉ khi tạo lợi thế cạnh tranh; còn lại mặc định OSS/COSS, cân nhắc TCO/TOCO, và biết ai duyệt ngân sách ("time kills deals").
- Đánh giá OSS cộng đồng qua mindshare, maturity, roadmap, chi phí tự host; đánh giá COSS/proprietary qua value, support, pricing, sức khỏe tài chính và longevity của vendor.
- Modular (Parquet trên object storage, external tables, microservices) linh hoạt hơn monolith; cảnh giác distributed monolith (Hadoop, Airflow) — giải bằng ephemeral cluster hoặc container.
- Serverless trước, server + container + orchestration khi vượt giới hạn; luôn monitor/model chi phí mỗi event, kể cả kịch bản DDoS.
- Không tin mù quáng benchmark vendor: dataset quá nhỏ, so chi phí ephemeral vs non-ephemeral, tối ưu bất đối xứng.
- Hỏi vendor về data management và DataOps (SLA, cảnh báo); Airflow thống trị orchestration nhưng có giới hạn scale, đối thủ Prefect, Dagster.

## Liên quan
- [[choosing-data-technologies]] — nửa đầu chương 4: TCO, TOCO, bear trap, cloud vs on-prem được dùng làm cơ sở cho build vs buy và serverless
- [[data-architecture-principles]] — chương 3: kiến trúc tốt, quyết định reversible được nhắc ở phần undercurrent Data Architecture
- [[de-lifecycle-undercurrents]] — chương 2: các undercurrent (data management, DataOps, orchestration, software engineering) được áp vào việc chọn công nghệ
- [[data-engineering-described]] — chương 1: phân biệt type A / type B data engineer dùng trong build vs buy

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 4
