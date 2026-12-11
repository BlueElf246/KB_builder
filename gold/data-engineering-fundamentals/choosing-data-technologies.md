---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s178-s201]
updated: 2026-12-02
---

# Chọn công nghệ dữ liệu: tiêu chí, chi phí và vị trí triển khai

Chương 4 đưa ra kế hoạch "chiến thuật" để chọn công nghệ sau khi đã có bản thiết kế kiến trúc "chiến lược". Bài này gom nửa đầu các tiêu chí của chương: quy mô và năng lực đội, speed to market, interoperability, chi phí (TCO, TOCO, FinOps), công nghệ immutable vs transitory, và vị trí chạy hệ thống (on premises, cloud, hybrid cloud, multicloud, decentralized) kèm tranh luận về cloud repatriation.

## Kiến trúc trước, công nghệ sau   ^[fundamentals-of-data-engineering#s178]

Data engineering ngày nay khổ vì "thừa của": không thiếu công nghệ để giải đủ loại bài toán dữ liệu, và công nghệ dữ liệu có sẵn dưới dạng turnkey theo gần như mọi kiểu tiêu thụ — open source, managed open source, proprietary software, proprietary service, v.v. Nhưng rất dễ bị cuốn vào việc chạy theo công nghệ bleeding-edge mà quên mất mục đích cốt lõi của data engineering: **thiết kế hệ thống bền vững và tin cậy** để đưa dữ liệu đi qua toàn bộ lifecycle và phục vụ nó theo nhu cầu của người dùng cuối. Giống như kỹ sư kết cấu cẩn thận chọn công nghệ và vật liệu để hiện thực hóa tầm nhìn của kiến trúc sư cho một tòa nhà, data engineer có nhiệm vụ chọn công nghệ phù hợp để "chăn dắt" dữ liệu qua lifecycle, phục vụ ứng dụng dữ liệu và người dùng.

Chương 3 đã bàn kiến trúc dữ liệu "tốt" là gì và vì sao nó quan trọng; chương 4 giải thích cách chọn đúng công nghệ để phục vụ kiến trúc đó. Data engineer phải chọn công nghệ tốt để làm ra data product tốt nhất có thể. Theo tác giả, tiêu chí chọn một công nghệ dữ liệu tốt rất đơn giản: **nó có thêm giá trị cho data product và cho doanh nghiệp rộng hơn không?**

Nhiều người nhầm lẫn kiến trúc với công cụ. **Architecture là strategic; tools là tactical.** Tác giả đôi khi nghe câu "kiến trúc dữ liệu của chúng tôi là tool *X*, *Y* và *Z*" — đó là cách nghĩ sai về kiến trúc. Kiến trúc là thiết kế cấp cao, roadmap và blueprint của các hệ thống dữ liệu đáp ứng mục tiêu chiến lược của doanh nghiệp; kiến trúc là *what*, *why* và *when*. Tools dùng để biến kiến trúc thành hiện thực; tools là *how*.

Tác giả thường thấy các đội "trật đường ray" và chọn công nghệ trước khi vạch ra kiến trúc. Lý do khác nhau: shiny object syndrome (mê đồ mới sáng bóng), resume-driven development (chọn công nghệ để làm đẹp CV) và thiếu chuyên môn về kiến trúc. Trong thực tế, ưu tiên công nghệ như vậy thường khiến họ chắp vá ra một kiểu "cỗ máy tưởng tượng của Dr. Seuss" thay vì một kiến trúc dữ liệu thật sự. Tác giả khuyên mạnh mẽ không chọn công nghệ trước khi làm đúng kiến trúc: **architecture first, technology second**.

Chương này bàn kế hoạch chiến thuật để chọn công nghệ một khi đã có blueprint kiến trúc chiến lược. Các cân nhắc khi chọn công nghệ dữ liệu xuyên suốt data engineering lifecycle:

- Team size and capabilities (quy mô và năng lực đội)
- Speed to market
- Interoperability
- Cost optimization and business value
- Today versus the future: immutable versus transitory technologies
- Location (cloud, on prem, hybrid cloud, multicloud)
- Build versus buy
- Monolith versus modular
- Serverless versus servers
- Optimization, performance, and the benchmark wars
- Các undercurrents của data engineering lifecycle

(Bài này bao gồm các mục tới Location; phần còn lại nằm ở [[build-buy-monolith-serverless]].)

## Quy mô và năng lực đội   ^[fundamentals-of-data-engineering#s179]

Điều đầu tiên cần đánh giá là quy mô đội và năng lực công nghệ của đội. Bạn ở trong một đội nhỏ (có khi chỉ một người) mà mỗi người phải kiêm nhiều vai, hay đội đủ lớn để mọi người làm vai trò chuyên biệt? Một vài người sẽ chịu trách nhiệm nhiều stage của data engineering lifecycle, hay mỗi người phụ trách một mảng ngách riêng? Quy mô đội sẽ ảnh hưởng tới loại công nghệ bạn áp dụng.

Có một dải liên tục từ công nghệ đơn giản tới phức tạp, và quy mô đội gần như quyết định lượng "băng thông" mà đội có thể dành cho giải pháp phức tạp. Tác giả đôi khi thấy các đội dữ liệu nhỏ đọc blog về một công nghệ tiên tiến mới ở một công ty công nghệ khổng lồ rồi cố bắt chước đúng những công nghệ và thực hành cực kỳ phức tạp đó. Tác giả gọi hiện tượng này là **cargo-cult engineering**, và nhìn chung đó là sai lầm lớn, tiêu tốn nhiều thời gian và tiền bạc quý giá, thường gần như không đem lại gì. Đặc biệt với đội nhỏ hoặc đội có năng lực kỹ thuật yếu hơn, hãy dùng **càng nhiều managed tool và SaaS tool càng tốt**, và dồn phần băng thông hạn chế vào giải các bài toán phức tạp tạo thêm giá trị trực tiếp cho doanh nghiệp.

Hãy kiểm kê kỹ năng của đội. Mọi người nghiêng về low-code tool hay ưa cách tiếp cận code-first? Họ mạnh ở ngôn ngữ nào như Java, Python hay Go? Có công nghệ đáp ứng mọi sở thích trên dải từ low-code tới code-heavy. Một lần nữa, tác giả khuyên bám vào công nghệ và workflow mà đội đã quen. Tác giả từng thấy các đội dữ liệu đầu tư rất nhiều thời gian để học công nghệ, ngôn ngữ hay tool dữ liệu mới sáng bóng, rồi không bao giờ dùng nó ở production. Học công nghệ, ngôn ngữ và tool mới là khoản đầu tư thời gian đáng kể, nên hãy đầu tư một cách khôn ngoan.

## Speed to market   ^[fundamentals-of-data-engineering#s180]

Trong công nghệ, **speed to market thắng**. Điều này nghĩa là chọn đúng công nghệ giúp giao tính năng và dữ liệu nhanh hơn trong khi vẫn giữ tiêu chuẩn chất lượng và bảo mật cao. Nó cũng nghĩa là làm việc trong một vòng phản hồi chặt: launch, học, iterate và cải tiến.

"Perfect is the enemy of good" — hoàn hảo là kẻ thù của tốt. Một số đội dữ liệu cân nhắc lựa chọn công nghệ hàng tháng hoặc hàng năm mà không đi đến quyết định nào. Quyết định chậm và đầu ra chậm là "nụ hôn tử thần" với đội dữ liệu. Tác giả đã thấy không ít đội dữ liệu bị giải tán vì đi quá chậm và không giao được giá trị mà họ được thuê để tạo ra.

Hãy giao giá trị sớm và thường xuyên. Như đã nói, dùng cái gì chạy được. Thành viên trong đội nhiều khả năng sẽ có đòn bẩy tốt hơn với tool họ đã biết. Tránh **undifferentiated heavy lifting** — kiểu việc nặng nhọc không tạo khác biệt, kéo đội vào công việc phức tạp không cần thiết mà gần như không thêm giá trị. Chọn tool giúp bạn đi nhanh, tin cậy, an toàn và bảo mật.

## Interoperability   ^[fundamentals-of-data-engineering#s181]

Hiếm khi bạn chỉ dùng một công nghệ hay một hệ thống. Khi chọn công nghệ hay hệ thống, bạn cần bảo đảm nó tương tác và vận hành được với các công nghệ khác. **Interoperability** mô tả cách các công nghệ hay hệ thống khác nhau kết nối, trao đổi thông tin và tương tác với nhau.

Giả sử bạn đang đánh giá hai công nghệ A và B. Về interoperability, công nghệ A tích hợp với B dễ đến đâu? Đây thường là một phổ độ khó, từ seamless (liền mạch) tới tốn nhiều thời gian. Tích hợp liền mạch đã được dựng sẵn trong từng sản phẩm, khiến việc setup rất nhẹ nhàng? Hay bạn phải cấu hình thủ công rất nhiều để tích hợp các công nghệ này?

Thường thì vendor và dự án open source sẽ nhắm sẵn tới các nền tảng và hệ thống cụ thể để tương tác. Hầu hết tool data ingestion và visualization có tích hợp sẵn với các data warehouse và data lake phổ biến. Hơn nữa, các tool data ingestion phổ biến sẽ tích hợp với các API và dịch vụ thông dụng như CRM, phần mềm kế toán, v.v.

Đôi khi có chuẩn cho interoperability. Gần như mọi database đều cho phép kết nối qua **Java Database Connectivity (JDBC)** hoặc **Open Database Connectivity (ODBC)**, nghĩa là bạn có thể dễ dàng kết nối tới database bằng các chuẩn này. Trong trường hợp khác, interoperability diễn ra khi không có chuẩn. **Representational state transfer (REST)** không thực sự là một chuẩn cho API; mỗi REST API có những "tật" riêng. Trong các trường hợp này, việc bảo đảm tích hợp trơn tru với công nghệ và hệ thống khác là trách nhiệm của vendor hoặc của dự án open source software (OSS).

Luôn để ý việc kết nối các công nghệ của bạn xuyên suốt data engineering lifecycle sẽ đơn giản đến đâu. Như đã nhắc ở các chương khác, tác giả khuyên thiết kế theo hướng **modularity** và cho mình khả năng dễ dàng thay công nghệ khi có thực hành và lựa chọn mới.

## Cost optimization: TCO, capex và opex   ^[fundamentals-of-data-engineering#s182-s183]

Trong một thế giới hoàn hảo, bạn được thử nghiệm mọi công nghệ mới nhất, "ngầu" nhất mà không cần tính tới chi phí, thời gian đầu tư hay giá trị thêm cho doanh nghiệp. Thực tế thì ngân sách và thời gian là hữu hạn, và chi phí là ràng buộc lớn khi chọn kiến trúc và công nghệ dữ liệu phù hợp. Tổ chức kỳ vọng các dự án dữ liệu có **ROI dương**, nên bạn phải hiểu các chi phí cơ bản mà mình kiểm soát được. Công nghệ là một động lực chi phí lớn, vì vậy lựa chọn công nghệ và chiến lược quản lý của bạn sẽ ảnh hưởng đáng kể tới ngân sách. Sách nhìn chi phí qua ba lăng kính chính: total cost of ownership, opportunity cost và FinOps.

**Total cost of ownership (TCO)** là tổng chi phí ước tính của một sáng kiến (initiative), gồm chi phí trực tiếp và gián tiếp của các sản phẩm và dịch vụ được sử dụng.

| Loại | Ý nghĩa | Ví dụ |
| --- | --- | --- |
| Direct cost | Gắn trực tiếp với sáng kiến | Lương đội làm dự án, hóa đơn AWS |
| Indirect cost (overhead) | Độc lập với sáng kiến, phải trả dù phân bổ đâu | — |

Ngoài direct và indirect cost, **cách mua một thứ** cũng ảnh hưởng tới cách hạch toán chi phí. Chi phí chia thành hai nhóm lớn: capital expenses và operational expenses.

**Capital expenses (capex)** đòi hỏi đầu tư trả trước — phải trả *hôm nay*. Trước khi có cloud, các công ty thường mua phần cứng và phần mềm trả trước qua các hợp đồng mua sắm lớn. Ngoài ra cần đầu tư đáng kể để đặt phần cứng trong server room, data center và colocation facility. Các khoản đầu tư trả trước này — thường từ hàng trăm nghìn tới hàng triệu đô la hoặc hơn — được coi là tài sản và khấu hao dần theo thời gian. Về mặt ngân sách, cần có vốn để chi trả toàn bộ khoản mua. Đó là capex: một khoản chi vốn lớn, kèm kế hoạch dài hạn để đạt ROI dương trên công sức và chi phí bỏ ra.

**Operational expenses (opex)** ở một số khía cạnh là ngược lại của capex. Opex chi dần và trải ra theo thời gian. Capex hướng dài hạn, opex hướng ngắn hạn. Opex có thể là pay-as-you-go hoặc tương tự, và cho phép rất nhiều linh hoạt. Opex gần với direct cost hơn, nên dễ gán cho một dự án dữ liệu hơn. Cho tới gần đây, opex không phải là lựa chọn cho các dự án dữ liệu lớn — hệ thống dữ liệu thường đòi hợp đồng hàng triệu đô la. Điều này đã thay đổi khi cloud xuất hiện, vì các dịch vụ data platform cho phép kỹ sư trả tiền theo mô hình tiêu thụ (consumption-based). Nói chung, opex cho đội kỹ thuật khả năng tự chọn phần mềm và phần cứng lớn hơn nhiều. Dịch vụ cloud cho phép data engineer iterate nhanh với nhiều cấu hình phần mềm và công nghệ khác nhau, thường với chi phí thấp.

| | Capex | Opex |
| --- | --- | --- |
| Bản chất | Đầu tư trả trước, trả "hôm nay" | Trả dần theo thời gian, pay-as-you-go |
| Thời gian | Dài hạn; tài sản khấu hao dần | Ngắn hạn, linh hoạt |
| Bối cảnh | Trước cloud: mua phần cứng/phần mềm bằng hợp đồng lớn + server room, data center, colocation (hàng trăm nghìn tới hàng triệu USD) | Nhờ cloud, trả theo mức tiêu thụ; trước đây hệ thống dữ liệu lớn cần hợp đồng hàng triệu USD |
| Quy về dự án | Khó | Gần với direct cost, dễ gán cho dự án |

Data engineer cần thực dụng về sự linh hoạt. Bối cảnh dữ liệu thay đổi quá nhanh để đầu tư vào phần cứng dài hạn — thứ chắc chắn sẽ lỗi thời, không dễ scale và có thể cản trở sự linh hoạt của data engineer khi thử cái mới. Với lợi thế về linh hoạt và chi phí ban đầu thấp, tác giả kêu gọi data engineer theo cách tiếp cận **opex-first**, xoay quanh cloud và các công nghệ pay-as-you-go linh hoạt.

## Total Opportunity Cost of Ownership (TOCO)   ^[fundamentals-of-data-engineering#s184]

Mọi lựa chọn tự thân đều loại trừ các khả năng khác. **Total opportunity cost of ownership (TOCO)** là chi phí của những cơ hội bị mất mà ta gánh khi chọn một công nghệ, một kiến trúc hay một quy trình (chi tiết hơn trong bài "Total Opportunity Cost of Ownership" của Joseph Reis trong *97 Things Every Data Engineer Should Know*, O'Reilly). Lưu ý "ownership" ở đây không đòi hỏi mua phần cứng hay license dài hạn. Ngay cả trong môi trường cloud, ta thực chất "sở hữu" một công nghệ, một stack hay một pipeline một khi nó đã thành phần lõi của các quy trình dữ liệu production và khó rời bỏ. Data engineer thường không đánh giá TOCO khi bắt đầu dự án mới; theo tác giả, đây là một **điểm mù khổng lồ**.

Nếu chọn data stack A, bạn đã chọn lợi ích của A thay vì mọi lựa chọn khác, thực chất loại trừ data stack B, C và D. Bạn cam kết với data stack A và mọi thứ đi kèm — đội ngũ để hỗ trợ nó, đào tạo, setup và bảo trì. Chuyện gì xảy ra nếu A là một lựa chọn tồi? Chuyện gì xảy ra khi A trở nên lỗi thời? Bạn có còn chuyển sang data stack khác được không?

Bạn có thể chuyển sang thứ mới hơn, tốt hơn nhanh và rẻ đến đâu? Đây là câu hỏi then chốt trong lĩnh vực dữ liệu, nơi công nghệ và sản phẩm mới dường như xuất hiện với tốc độ ngày càng nhanh. Kinh nghiệm bạn tích lũy với data stack A có chuyển được sang làn sóng tiếp theo không? Hay bạn có thể thay từng thành phần của data stack A để mua thêm thời gian và lựa chọn?

Bước đầu tiên để giảm thiểu opportunity cost là đánh giá nó với đôi mắt mở to. Tác giả đã thấy vô số đội dữ liệu bị mắc kẹt với những công nghệ có vẻ tốt vào thời điểm chọn nhưng hoặc không đủ linh hoạt cho tăng trưởng tương lai, hoặc đơn giản là đã lỗi thời. Công nghệ dữ liệu cứng nhắc rất giống **bẫy gấu (bear trap)**: dễ sa vào và cực kỳ đau đớn để thoát ra.

## FinOps: kiếm tiền chứ không chỉ tiết kiệm   ^[fundamentals-of-data-engineering#s185]

FinOps đã được nhắc ở "Principle 9: Embrace FinOps" (trang 85, chương 3). Như đã bàn, chi tiêu cloud điển hình vốn là opex: công ty trả tiền cho dịch vụ để chạy các quy trình dữ liệu quan trọng thay vì mua trả trước rồi thu hồi giá trị dần theo thời gian. Mục tiêu của FinOps là vận hành hóa hoàn toàn trách nhiệm tài chính và giá trị kinh doanh bằng cách áp dụng các thực hành kiểu DevOps: giám sát và điều chỉnh hệ thống một cách động.

Trong chương này, tác giả muốn nhấn mạnh một điều về FinOps được thể hiện rõ trong một trích dẫn từ *Cloud FinOps* của J. R. Storment và Mike Fuller (O'Reilly, 2019, trang 6). Ý trích: nếu bạn tưởng FinOps là về tiết kiệm tiền thì hãy nghĩ lại — FinOps là về **kiếm tiền**. Chi tiêu cloud có thể kéo thêm doanh thu, báo hiệu tăng trưởng tệp khách hàng, cho phép tăng tốc độ phát hành sản phẩm và tính năng, hoặc thậm chí giúp đóng cửa một data center.

Trong bối cảnh data engineering, khả năng iterate nhanh và scale động là vô giá để tạo giá trị kinh doanh. Đây là một trong những động lực lớn để chuyển workload dữ liệu lên cloud.

## Immutable vs transitory technologies   ^[fundamentals-of-data-engineering#s186-s187]

Trong một lĩnh vực thú vị như data engineering, rất dễ tập trung vào một tương lai thay đổi nhanh mà bỏ qua nhu cầu cụ thể của hiện tại. Ý định xây một tương lai tốt hơn là cao quý, nhưng thường dẫn tới **overarchitecting** và **overengineering**. Tool được chọn cho tương lai có thể đã cũ và lỗi thời khi tương lai đó tới; tương lai thường ít giống với điều ta hình dung nhiều năm trước.

Như nhiều life coach sẽ nói: hãy tập trung vào hiện tại. Bạn nên chọn công nghệ tốt nhất cho lúc này và tương lai gần, nhưng theo cách hỗ trợ được những điều chưa biết và sự tiến hóa trong tương lai. Hãy tự hỏi: hôm nay bạn đang ở đâu, và mục tiêu tương lai là gì? Câu trả lời nên định hướng quyết định về kiến trúc, và qua đó là các công nghệ dùng trong kiến trúc đó. Việc này được làm bằng cách hiểu cái gì có khả năng thay đổi và cái gì có xu hướng giữ nguyên.

Có hai lớp tool cần cân nhắc: immutable và transitory.

**Immutable technologies** có thể là các thành phần làm nền cho cloud, hoặc các ngôn ngữ và paradigm đã đứng vững qua thử thách thời gian.
- Trong cloud, ví dụ về công nghệ immutable là object storage, networking, server và security. Object storage như **Amazon S3** và **Azure Blob Storage** sẽ tồn tại từ hôm nay tới cuối thập kỷ, và có lẽ còn lâu hơn nhiều. Lưu dữ liệu trong object storage là lựa chọn khôn ngoan. Object storage tiếp tục cải thiện theo nhiều cách và liên tục đưa ra tùy chọn mới, nhưng dữ liệu của bạn sẽ an toàn và dùng được trong object storage bất kể công nghệ nói chung tiến hóa nhanh thế nào.
- Về ngôn ngữ, **SQL** và **bash** đã tồn tại nhiều thập kỷ, và tác giả không thấy chúng sớm biến mất.
- Công nghệ immutable hưởng lợi từ **Lindy effect**: một công nghệ đã được thiết lập càng lâu thì sẽ còn được dùng càng lâu. Hãy nghĩ tới lưới điện, relational database, ngôn ngữ lập trình C hay kiến trúc vi xử lý x86. Tác giả đề nghị dùng Lindy effect như một phép thử (litmus test) để xác định một công nghệ có tiềm năng là immutable hay không.

**Transitory technologies** là những công nghệ đến rồi đi. Quỹ đạo điển hình bắt đầu bằng rất nhiều hype, tiếp theo là tăng trưởng độ phổ biến như sao băng, rồi chìm dần vào quên lãng.
- Bối cảnh JavaScript frontend là ví dụ kinh điển. Có bao nhiêu framework JavaScript frontend đã đến rồi đi trong khoảng 2010–2020? Backbone.js, Ember.js và Knockout phổ biến đầu thập niên 2010; React và Vue.js chiếm lĩnh tâm trí người dùng ngày nay. Framework frontend JavaScript phổ biến ba năm tới là gì? Không ai biết.
- Mỗi ngày đều có những người chơi mới được rót vốn mạnh và dự án open source mới xuất hiện ở mặt trận dữ liệu. Vendor nào cũng nói sản phẩm của họ sẽ thay đổi ngành và "make the world a better place". Phần lớn các công ty và dự án này không có được sức kéo dài hạn và từ từ chìm vào quên lãng. Các quỹ VC hàng đầu đang đặt cược số tiền lớn, biết rằng phần lớn khoản đầu tư vào data tooling của họ sẽ thất bại. Nếu các VC đổ hàng triệu (hoặc hàng tỷ) đô vào data tooling còn không đoán đúng, làm sao bạn biết nên đầu tư công nghệ nào cho kiến trúc dữ liệu của mình? Rất khó. Hãy nhìn số lượng công nghệ trong bức tranh ML, AI và data (MAD) landscape — "nổi tiếng" (hay "tai tiếng") — của Matt Turck đã giới thiệu ở chương 1 (Figure 4-1: MAD data landscape 2021 của Matt Turck).
- Ngay cả những công nghệ tương đối thành công cũng thường nhanh chóng chìm vào quên lãng sau vài năm được áp dụng nhanh — nạn nhân của chính thành công của mình. Ví dụ, đầu thập niên 2010, **Hive** được đón nhận nhanh vì nó cho phép cả analyst lẫn engineer query các dataset khổng lồ mà không phải viết tay các job MapReduce phức tạp. Lấy cảm hứng từ thành công của Hive nhưng muốn khắc phục các nhược điểm của nó, các kỹ sư đã phát triển **Presto** và các công nghệ khác. Hive giờ chủ yếu xuất hiện trong các triển khai legacy. Gần như mọi công nghệ đều đi theo con đường suy tàn tất yếu này.

**Lời khuyên của tác giả (Our Advice).** Với tốc độ thay đổi nhanh của tooling và best practice, tác giả đề nghị **đánh giá lại tool mỗi hai năm** (Figure 4-2: dùng chân trời thời gian hai năm để đánh giá lại lựa chọn công nghệ). Bất cứ khi nào có thể, hãy tìm các công nghệ immutable dọc theo data engineering lifecycle và dùng chúng làm nền; xây các tool transitory xung quanh các thứ immutable đó.

Với xác suất thất bại đáng kể của nhiều công nghệ dữ liệu, bạn cần cân nhắc việc chuyển đi khỏi một công nghệ đã chọn dễ đến đâu. Rào cản để rời bỏ là gì? Như đã nói ở phần opportunity cost, hãy tránh "bear trap". Bước vào một công nghệ mới với đôi mắt mở to, biết rằng dự án có thể bị bỏ rơi, công ty có thể không trụ được, hoặc công nghệ đơn giản là không còn phù hợp nữa.

## On premises   ^[fundamentals-of-data-engineering#s188-s189]

**Location.** Các công ty giờ có rất nhiều lựa chọn khi quyết định chạy technology stack ở đâu. Một sự dịch chuyển chậm rãi lên cloud đã lên tới đỉnh điểm thành một cuộc "tháo chạy" thực sự của các công ty dựng workload trên AWS, Azure và Google Cloud Platform (GCP). Trong thập kỷ qua, nhiều CTO đã coi quyết định về nơi host công nghệ là có ý nghĩa **sống còn** với tổ chức. Nếu đi quá chậm, họ có nguy cơ bị các đối thủ nhanh nhẹn hơn bỏ lại; mặt khác, một cuộc di chuyển lên cloud được lên kế hoạch kém có thể dẫn tới thất bại công nghệ và chi phí thảm họa. Bốn nơi chính để chạy technology stack: on premises, cloud, hybrid cloud và multicloud.

**On premises.** Trong khi các startup mới ngày càng "sinh ra trên cloud", hệ thống on-premises vẫn là mặc định của các công ty lâu đời. Về cơ bản, các công ty này sở hữu phần cứng, đặt trong data center của chính họ hoặc trong không gian colocation thuê. Trong cả hai trường hợp, công ty chịu trách nhiệm vận hành phần cứng và phần mềm chạy trên đó:
- Nếu phần cứng hỏng, họ phải sửa hoặc thay.
- Họ phải quản lý chu kỳ nâng cấp vài năm một lần khi phần cứng mới ra đời và phần cứng cũ già đi, kém tin cậy hơn.
- Họ phải bảo đảm có đủ phần cứng để chịu các đỉnh tải; với một nhà bán lẻ online, điều đó nghĩa là host đủ năng lực để chịu các cú tăng tải của Black Friday. Với data engineer phụ trách hệ thống on-premises, điều này nghĩa là mua hệ thống đủ lớn để có hiệu năng tốt cho peak load và các job lớn mà không mua thừa và chi quá tay.

Một mặt, các công ty lâu đời có những quy trình vận hành đã được thiết lập và phục vụ họ tốt. Giả sử một công ty dựa vào công nghệ thông tin đã kinh doanh một thời gian — nghĩa là nó đã xoay xở được chi phí và yêu cầu nhân sự để chạy phần cứng, quản lý môi trường phần mềm, deploy code từ các đội dev, và chạy database cùng các hệ thống big data.

Mặt khác, các công ty lâu đời thấy những đối thủ trẻ hơn, nhanh nhẹn hơn scale nhanh chóng và tận dụng các managed service trên cloud. Họ cũng thấy các đối thủ lâu đời khác bắt đầu thử cloud, cho phép tạm thời scale lên năng lực tính toán khổng lồ cho các job dữ liệu lớn hoặc cho đỉnh mua sắm Black Friday.

Các công ty trong ngành cạnh tranh nhìn chung không có lựa chọn đứng yên. Cạnh tranh khốc liệt, và luôn có mối đe dọa bị "disrupt" bởi đối thủ nhanh nhẹn hơn, thường được hậu thuẫn bởi một đống lớn tiền venture capital. Mọi công ty phải giữ hệ thống hiện có chạy hiệu quả trong khi quyết định bước đi tiếp theo. Điều này có thể là áp dụng các thực hành DevOps mới hơn như container, Kubernetes, microservices và continuous deployment trong khi vẫn chạy phần cứng on premises. Hoặc có thể là di chuyển hoàn toàn lên cloud, như bàn ở phần tiếp theo.

## Cloud: IaaS, PaaS, SaaS, serverless   ^[fundamentals-of-data-engineering#s190]

Cloud lật ngược mô hình on-premises. Thay vì mua phần cứng, bạn chỉ việc thuê phần cứng và managed service từ một cloud provider (như AWS, Azure hay Google Cloud). Các tài nguyên này thường có thể được giữ chỗ trong thời gian cực ngắn; VM khởi động trong chưa đầy một phút, và việc sử dụng sau đó được tính tiền theo từng giây. Điều này cho phép người dùng cloud scale tài nguyên một cách động ở mức không thể tưởng tượng với server on-premises.

Trong môi trường cloud, kỹ sư có thể nhanh chóng khởi động dự án và thử nghiệm mà không phải lo việc lên kế hoạch phần cứng với lead time dài. Họ có thể bắt đầu chạy server ngay khi code sẵn sàng deploy. Điều này khiến mô hình cloud cực kỳ hấp dẫn với các startup eo hẹp về ngân sách và thời gian.

Thời kỳ đầu của cloud bị thống trị bởi các sản phẩm **infrastructure as a service (IaaS)** — như VM và virtual disk, về cơ bản là những lát phần cứng cho thuê. Dần dần, có sự dịch chuyển sang **platform as a service (PaaS)**, trong khi các sản phẩm **SaaS** tiếp tục tăng trưởng với tốc độ nhanh.

| Lớp | Nội dung | Ví dụ |
| --- | --- | --- |
| IaaS | Lát phần cứng cho thuê (VM, virtual disk) — thống trị thời kỳ đầu | — |
| PaaS | IaaS + managed service phức tạp, bỏ qua chi tiết vận hành máy | Amazon RDS, Google Cloud SQL; Amazon Kinesis, SQS; GKE, AKS |
| SaaS | Nền tảng phần mềm doanh nghiệp đầy đủ, ít quản trị | Salesforce, Google Workspace, Microsoft 365, Zoom, Fivetran |

- **PaaS** bao gồm các sản phẩm IaaS nhưng thêm các managed service tinh vi hơn để hỗ trợ ứng dụng: managed database như Amazon Relational Database Service (RDS) và Google Cloud SQL; managed streaming platform như Amazon Kinesis và Simple Queue Service (SQS); managed Kubernetes như Google Kubernetes Engine (GKE) và Azure Kubernetes Service (AKS). Dịch vụ PaaS cho phép kỹ sư bỏ qua chi tiết vận hành của việc quản lý từng máy và deploy framework trên hệ phân tán; chúng cho truy cập kiểu turnkey tới các hệ thống phức tạp, tự autoscale, với overhead vận hành tối thiểu.
- **SaaS** tiến thêm một bậc trên thang trừu tượng. SaaS thường cung cấp một nền tảng phần mềm doanh nghiệp hoạt động đầy đủ với rất ít quản trị vận hành. Ví dụ: Salesforce, Google Workspace, Microsoft 365, Zoom và Fivetran. Cả các public cloud lớn lẫn bên thứ ba đều cung cấp nền tảng SaaS. SaaS phủ cả một dải lĩnh vực doanh nghiệp: hội nghị video, quản lý dữ liệu, ad tech, ứng dụng văn phòng và hệ thống CRM.
- **Serverless** — chương này cũng bàn tới, ngày càng quan trọng trong các sản phẩm PaaS và SaaS. Sản phẩm serverless nhìn chung cung cấp khả năng scale tự động từ 0 tới mức sử dụng cực cao. Chúng được tính tiền theo kiểu pay-as-you-go và cho phép kỹ sư vận hành mà không cần biết tới các server bên dưới. Nhiều người bắt bẻ chữ *serverless* — dù sao code cũng phải chạy ở đâu đó. Trong thực tế, serverless thường nghĩa là **"nhiều server vô hình"**.

Dịch vụ cloud ngày càng hấp dẫn cả các doanh nghiệp lâu đời đã có data center và hạ tầng IT. Scale động, liền mạch cực kỳ có giá trị với các doanh nghiệp có tính mùa vụ (ví dụ nhà bán lẻ đối phó tải Black Friday) và các đột biến traffic web. Sự xuất hiện của COVID-19 năm 2020 là một động lực lớn cho việc áp dụng cloud: các công ty nhận ra giá trị của việc scale nhanh các quy trình dữ liệu để có insight trong một môi trường kinh doanh rất bất định; doanh nghiệp cũng phải đối phó với tải tăng đáng kể do mua sắm online, sử dụng web app và làm việc từ xa tăng vọt.

Trước khi bàn các sắc thái của việc chọn công nghệ trên cloud, cần hiểu vì sao di chuyển lên cloud đòi hỏi một sự thay đổi tư duy mạnh mẽ, đặc biệt ở mặt giá cả; điều này liên quan chặt tới FinOps (mục "FinOps", trang 120). Các doanh nghiệp di chuyển lên cloud thường mắc lỗi triển khai lớn vì không điều chỉnh thực hành của mình cho phù hợp với mô hình giá của cloud.

## Cloud economics: dịch vụ cloud như credit default swap   ^[fundamentals-of-data-engineering#s191-s192]

**Một chuyến rẽ ngang về kinh tế học cloud.** Để hiểu cách dùng dịch vụ cloud hiệu quả qua kiến trúc cloud native, bạn cần biết cloud kiếm tiền thế nào. Đây là một khái niệm cực kỳ phức tạp và cloud provider rất ít minh bạch về nó. Sidebar này chỉ nên được coi là điểm khởi đầu cho việc tự nghiên cứu, khám phá và xây dựng quy trình của bạn.

**Dịch vụ cloud và credit default swap.** Sách rẽ sang chuyện credit default swap — điều này sẽ có nghĩa ngay sau đây. Credit default swap trở nên "khét tiếng" sau khủng hoảng tài chính toàn cầu năm 2007. Một credit default swap là cơ chế bán các tầng rủi ro khác nhau gắn với một tài sản (ví dụ một khoản thế chấp). Tác giả không định trình bày chi tiết ý tưởng này, mà chỉ đưa ra một phép so sánh: nhiều dịch vụ cloud giống các **phái sinh tài chính**; cloud provider không chỉ chia tài sản phần cứng thành các mảnh nhỏ bằng ảo hóa, mà còn bán những mảnh đó với các đặc tính kỹ thuật và rủi ro khác nhau đi kèm. Dù provider cực kỳ kín tiếng về chi tiết hệ thống nội bộ, vẫn có những cơ hội rất lớn để tối ưu và scale bằng cách hiểu cách định giá của cloud và trao đổi kinh nghiệm với những người dùng khác.

**Ví dụ archival cloud storage.** Vào thời điểm viết sách, GCP công khai thừa nhận rằng storage lớp archival của họ chạy trên cùng các cluster với cloud storage tiêu chuẩn, vậy mà giá mỗi gigabyte mỗi tháng của archival storage chỉ khoảng **1/17** so với storage tiêu chuẩn. Làm sao có thể như vậy?

Đây là phỏng đoán có cơ sở của tác giả. Khi mua cloud storage, mỗi đĩa trong một storage cluster có ba "tài sản" mà cloud provider và người dùng sử dụng:
1. Một dung lượng lưu trữ nhất định — ví dụ 10 TB.
2. Một số lượng thao tác input/output mỗi giây (IOPs) nhất định — ví dụ 100.
3. Một bandwidth tối đa nhất định, tức tốc độ đọc tối đa với các file được tổ chức tối ưu — một ổ từ có thể đọc ở 200 MB/s.

Bất kỳ giới hạn nào trong số này (IOPs, dung lượng, bandwidth) đều có thể là nút cổ chai với cloud provider. Chẳng hạn, provider có thể có một đĩa đang chứa 3 TB dữ liệu nhưng đã chạm IOPs tối đa. Thay vì để trống 7 TB còn lại, một cách khác là bán chỗ trống đó mà không bán IOPs. Hay cụ thể hơn: bán dung lượng lưu trữ rẻ và IOPs đắt để hạn chế việc đọc.

Giống như các nhà giao dịch phái sinh tài chính, cloud vendor cũng kinh doanh rủi ro. Với archival storage, vendor đang bán một loại bảo hiểm — nhưng là loại chi trả cho **bên bảo hiểm** chứ không phải cho người mua bảo hiểm khi có thảm họa. Chi phí lưu dữ liệu mỗi tháng cực kỳ rẻ, nhưng tác giả có nguy cơ phải trả giá cao nếu có lúc cần lấy dữ liệu ra. Dù vậy, đó là cái giá mà tác giả sẵn lòng trả trong một tình huống khẩn cấp thực sự.

Những cân nhắc tương tự áp dụng cho gần như mọi dịch vụ cloud. Trong khi server on-premises về cơ bản được bán như phần cứng hàng hóa (commodity hardware), mô hình chi phí trên cloud tinh tế hơn. Thay vì chỉ tính tiền theo CPU core, bộ nhớ và tính năng, cloud vendor còn kiếm tiền từ các đặc tính như **durability, reliability, longevity và predictability**; nhiều nền tảng compute giảm giá cho các workload ephemeral hoặc có thể bị ngắt tùy ý khi cần năng lực ở nơi khác.

## Cloud ≠ On premises và data gravity   ^[fundamentals-of-data-engineering#s193-s194]

Tiêu đề "Cloud ≠ On Premises" có vẻ như một câu lặp lại hiển nhiên ngớ ngẩn, nhưng niềm tin rằng dịch vụ cloud cũng giống như các server on-premises quen thuộc là một lỗi nhận thức phổ biến, gây khó khăn cho các cuộc di chuyển lên cloud và dẫn tới những hóa đơn kinh hoàng. Điều này thể hiện một vấn đề rộng hơn trong công nghệ mà tác giả gọi là **the curse of familiarity** (lời nguyền của sự quen thuộc). Nhiều sản phẩm công nghệ mới được cố ý thiết kế cho trông giống một thứ quen thuộc để dễ dùng và tăng tốc độ áp dụng. Nhưng mọi sản phẩm công nghệ mới đều có những điểm tinh tế và "nếp gấp" mà người dùng phải học cách nhận ra, thích nghi và tối ưu.

Chuyển từng server on-premises một sang VM trên cloud — gọi là **lift and shift** đơn thuần — là chiến lược hoàn toàn hợp lý cho giai đoạn đầu của di chuyển lên cloud, đặc biệt khi công ty đang đối mặt một kiểu "vách đá tài chính", như phải ký một hợp đồng thuê hay hợp đồng phần cứng mới đáng kể nếu không tắt phần cứng hiện có. Tuy nhiên, các công ty để tài sản cloud của mình ở trạng thái ban đầu này sẽ gặp một cú sốc khó chịu: so sánh trực tiếp, **server chạy dài hạn trên cloud đắt hơn đáng kể** so với server on-premises tương ứng.

Chìa khóa để tìm thấy giá trị trên cloud là hiểu và tối ưu theo mô hình giá cloud. Thay vì deploy một tập server chạy dài hạn đủ sức chịu toàn bộ peak load, hãy dùng **autoscaling** để workload co về hạ tầng tối thiểu khi tải nhẹ và phình ra thành các cluster khổng lồ vào giờ cao điểm. Để hưởng giảm giá nhờ các workload ephemeral, kém bền hơn, hãy dùng **reserved instance** hoặc **spot instance**, hoặc dùng **serverless function** thay cho server.

Ta thường nghĩ tối ưu kiểu này dẫn tới chi phí thấp hơn, nhưng cũng nên phấn đấu **tăng giá trị kinh doanh** bằng cách khai thác tính động của cloud (đây là điểm được Storment và Fuller nhấn mạnh trong *Cloud FinOps*). Data engineer có thể tạo giá trị mới trên cloud bằng cách làm những việc không thể làm trong môi trường on-premises. Ví dụ, có thể nhanh chóng dựng các compute cluster khổng lồ để chạy các transformation phức tạp ở quy mô mà phần cứng on-premises không kham nổi về chi phí.

**Data gravity.** Ngoài các lỗi cơ bản như áp dụng thực hành vận hành on-premises lên cloud, data engineer cần cảnh giác với các khía cạnh khác của giá và động cơ trên cloud thường khiến người dùng bị bất ngờ. Vendor muốn **lock-in** bạn vào sản phẩm của họ. Đưa dữ liệu lên nền tảng rẻ hoặc miễn phí trên hầu hết cloud, nhưng lấy dữ liệu ra có thể cực kỳ đắt. Hãy nắm rõ **data egress fee** và tác động dài hạn của chúng tới doanh nghiệp trước khi bị một hóa đơn lớn đánh úp. Data gravity là có thật: một khi dữ liệu đã "đáp" xuống một cloud, chi phí để rút nó ra và di chuyển các quy trình có thể rất cao.

## Hybrid cloud   ^[fundamentals-of-data-engineering#s195]

Khi ngày càng nhiều doanh nghiệp lâu đời di chuyển lên cloud, mô hình hybrid cloud ngày càng quan trọng. Gần như không doanh nghiệp nào có thể di chuyển toàn bộ workload chỉ trong một đêm. Mô hình hybrid cloud giả định tổ chức sẽ **duy trì vô thời hạn** một số workload bên ngoài cloud.

Có nhiều lý do để cân nhắc mô hình hybrid cloud. Tổ chức có thể tin rằng mình đã đạt sự xuất sắc vận hành ở một số mảng, như application stack và phần cứng đi kèm. Vì vậy họ có thể chỉ di chuyển những workload cụ thể nơi họ thấy lợi ích tức thì trong môi trường cloud. Ví dụ, một Spark stack on-premises được chuyển sang các cluster cloud ephemeral, giảm gánh nặng vận hành quản lý phần mềm và phần cứng cho đội data engineering và cho phép scale nhanh cho các job dữ liệu lớn.

Pattern **đặt analytics trên cloud** này rất đẹp vì dữ liệu chảy chủ yếu theo một chiều, giảm thiểu chi phí data egress (Figure 4-3: mô hình luồng dữ liệu hybrid cloud giảm thiểu chi phí egress). Tức là: các ứng dụng on-premises sinh event data có thể được đẩy lên cloud gần như miễn phí. Phần lớn dữ liệu ở lại trên cloud để được phân tích, trong khi một lượng nhỏ hơn được đẩy ngược về on premises để deploy model vào ứng dụng, làm reverse ETL, v.v.

Một thế hệ mới các dịch vụ managed hybrid cloud còn cho phép khách hàng đặt các server do cloud quản lý ngay trong data center của mình (ví dụ Google Cloud Anthos và AWS Outposts). Điều này cho người dùng khả năng kết hợp những tính năng tốt nhất của mỗi cloud cùng với hạ tầng on-premises.

## Multicloud   ^[fundamentals-of-data-engineering#s196]

**Multicloud** đơn giản là deploy workload lên nhiều public cloud. Công ty có thể có nhiều động cơ để triển khai multicloud:

- **Phục vụ gần khách hàng.** Các nền tảng SaaS thường muốn cung cấp dịch vụ gần các workload cloud sẵn có của khách hàng. Snowflake và Databricks cung cấp dịch vụ SaaS của họ trên nhiều cloud vì lý do này. Điều đó đặc biệt quan trọng với các ứng dụng nặng dữ liệu, nơi latency mạng và giới hạn bandwidth làm giảm hiệu năng, và chi phí data egress có thể cao tới mức không chấp nhận nổi.
- **Tận dụng dịch vụ tốt nhất của nhiều cloud.** Ví dụ, một công ty có thể muốn xử lý dữ liệu Google Ads và Analytics trên Google Cloud và deploy Kubernetes qua GKE. Công ty đó cũng có thể dùng Azure riêng cho các workload Microsoft. Và công ty có thể thích AWS vì nó có nhiều dịch vụ best-in-class (ví dụ AWS Lambda) và có độ phủ tâm trí rất lớn, khiến việc tuyển kỹ sư thạo AWS tương đối dễ. Mọi kiểu kết hợp dịch vụ của các cloud provider đều có thể. Với cạnh tranh khốc liệt giữa các cloud provider lớn, hãy kỳ vọng họ đưa ra thêm nhiều dịch vụ best-of-breed, khiến multicloud càng hấp dẫn.

Phương pháp multicloud có nhiều nhược điểm. Như vừa nói, chi phí data egress và nút cổ chai mạng là vấn đề then chốt. Đi multicloud có thể đưa vào độ phức tạp đáng kể: công ty giờ phải quản lý một loạt dịch vụ chóng mặt trên nhiều cloud; tích hợp và bảo mật xuyên cloud là thách thức lớn; networking multicloud có thể **phức tạp "quỷ quái"**.

Một thế hệ mới các dịch vụ **"cloud of clouds"** nhằm tạo điều kiện cho multicloud với độ phức tạp thấp hơn, bằng cách cung cấp dịch vụ xuyên các cloud và replicate dữ liệu liền mạch giữa các cloud, hoặc quản lý workload trên nhiều cloud qua một "single pane of glass" (một màn hình điều khiển duy nhất). Một ví dụ: một account **Snowflake** chạy trong một cloud region duy nhất, nhưng khách hàng có thể dễ dàng dựng các account khác trên GCP, AWS hay Azure. Snowflake cung cấp replication dữ liệu theo lịch đơn giản giữa các cloud account này. Giao diện Snowflake về cơ bản giống nhau ở tất cả các account đó, loại bỏ gánh nặng đào tạo khi chuyển qua lại giữa các dịch vụ dữ liệu cloud-native.

Mảng "cloud of clouds" đang tiến hóa nhanh; trong vài năm sau khi sách xuất bản, sẽ có thêm nhiều dịch vụ kiểu này. Data engineer và architect nên luôn theo dõi bối cảnh cloud đang thay đổi nhanh này.

## Decentralized: blockchain và edge   ^[fundamentals-of-data-engineering#s197]

Dù hiện chưa được dùng rộng rãi, đáng nhắc ngắn gọn một xu hướng mới có thể trở nên phổ biến trong thập kỷ tới: **decentralized computing**. Trong khi ứng dụng ngày nay chủ yếu chạy on premises và trên cloud, sự trỗi dậy của blockchain, Web 3.0 và edge computing có thể đảo ngược paradigm này. Hiện tại, các nền tảng decentralized đã chứng tỏ là cực kỳ phổ biến nhưng chưa có tác động đáng kể trong mảng dữ liệu; dù vậy, vẫn đáng để mắt tới các nền tảng này khi bạn đánh giá các quyết định công nghệ.

## Lời khuyên về location   ^[fundamentals-of-data-engineering#s198-s199]

**Our Advice.** Theo góc nhìn của tác giả, ta vẫn đang ở **giai đoạn đầu** của quá trình chuyển lên cloud. Vì vậy các bằng chứng và lập luận về workload placement (đặt workload ở đâu) và migration còn đang biến động. Bản thân cloud cũng đang thay đổi: dịch chuyển từ mô hình IaaS xây quanh Amazon EC2 — thứ đã thúc đẩy giai đoạn tăng trưởng đầu của AWS — sang các sản phẩm managed service nhiều hơn như AWS Glue, Google BigQuery và Snowflake.

Tác giả cũng thấy sự xuất hiện của các lớp trừu tượng mới cho workload placement. Các dịch vụ on-premises đang trở nên giống cloud hơn và trừu tượng hơn. Dịch vụ hybrid cloud cho phép khách hàng chạy managed service hoàn toàn bên trong "tường nhà" của mình, đồng thời tạo điều kiện tích hợp chặt giữa môi trường local và remote. Hơn nữa, "cloud of clouds" đang bắt đầu thành hình, được thúc đẩy bởi các dịch vụ bên thứ ba và các public cloud vendor.

**Chọn công nghệ cho hiện tại, nhưng nhìn về tương lai.** Như đã nói ở mục "Today Versus the Future: Immutable Versus Transitory Technologies" (trang 120), bạn cần giữ một mắt ở hiện tại trong khi lên kế hoạch cho những điều chưa biết. Lúc này là thời điểm khó để lên kế hoạch workload placement và migration. Do tốc độ cạnh tranh và thay đổi nhanh trong ngành cloud, không gian quyết định sẽ trông rất khác sau **5–10 năm**. Rất dễ bị cám dỗ tính tới mọi hoán vị kiến trúc có thể có trong tương lai.

Tác giả tin rằng điều then chốt là tránh cái bẫy phân tích vô tận này. Thay vào đó, hãy lên kế hoạch cho hiện tại: chọn công nghệ tốt nhất cho nhu cầu hiện tại và các kế hoạch cụ thể cho tương lai gần. Chọn nền tảng triển khai dựa trên nhu cầu kinh doanh thực, tập trung vào **sự đơn giản và linh hoạt**.

Đặc biệt, đừng chọn chiến lược multicloud hay hybrid-cloud phức tạp trừ khi có lý do thuyết phục. Bạn có cần phục vụ dữ liệu gần khách hàng trên nhiều cloud không? Quy định ngành có yêu cầu bạn giữ một số dữ liệu trong data center của mình không? Bạn có nhu cầu công nghệ thuyết phục với những dịch vụ cụ thể trên hai cloud khác nhau không? Nếu các kịch bản này không áp dụng với bạn, hãy chọn chiến lược **single-cloud**.

Mặt khác, hãy có một **escape plan**. Như đã nhấn mạnh trước đó, mọi công nghệ — kể cả open source software — đều đi kèm một mức lock-in nhất định. Chiến lược single-cloud có lợi thế đáng kể về sự đơn giản và tích hợp nhưng đi kèm lock-in đáng kể. Ở đây tác giả nói về sự linh hoạt tư duy: khả năng đánh giá tình trạng hiện tại của thế giới và hình dung các phương án thay thế. Lý tưởng nhất, escape plan của bạn sẽ mãi "khóa sau lớp kính", nhưng việc chuẩn bị kế hoạch này sẽ giúp bạn ra quyết định tốt hơn ở hiện tại và cho bạn một lối thoát nếu mọi thứ trục trặc trong tương lai.

## Cloud repatriation: bạn không phải Dropbox   ^[fundamentals-of-data-engineering#s200-s201]

**Các lập luận về cloud repatriation.** Trong lúc tác giả viết sách, Sarah Wang và Martin Casado công bố bài "The Cost of Cloud, A Trillion Dollar Paradox", gây nhiều ồn ào trong giới công nghệ. Người đọc rộng rãi hiểu bài viết như một lời kêu gọi **repatriation** — đưa workload từ cloud về server on-premises. Thực ra họ đưa ra một lập luận tinh tế hơn: các công ty nên bỏ nguồn lực đáng kể để kiểm soát chi tiêu cloud, và nên cân nhắc repatriation như một lựa chọn khả dĩ.

Tác giả muốn mổ xẻ một phần trong thảo luận đó. Wang và Casado dẫn việc **Dropbox** chuyển các workload đáng kể từ AWS về server do Dropbox sở hữu như một case study cho các công ty đang cân nhắc bước repatriation tương tự.

**Bạn không phải Dropbox, cũng không phải Cloudflare.** Tác giả tin rằng case study này thường bị dùng thiếu bối cảnh phù hợp và là ví dụ điển hình của ngụy biện logic **false equivalence** (đánh đồng sai). Dropbox cung cấp những dịch vụ đặc thù, nơi việc sở hữu phần cứng và data center có thể đem lại lợi thế cạnh tranh. Các công ty không nên dựa quá nhiều vào ví dụ Dropbox khi đánh giá các lựa chọn triển khai cloud và on-premises:

1. **Dữ liệu khổng lồ.** Dropbox lưu lượng dữ liệu cực lớn. Công ty kín tiếng về con số chính xác nhưng nói là nhiều exabyte và vẫn tiếp tục tăng.
2. **Traffic mạng khổng lồ.** Lượng băng thông tiêu thụ năm 2017 của Dropbox lớn tới mức công ty phải thêm "hàng trăm gigabit kết nối internet với các transit provider (ISP khu vực và toàn cầu), và hàng trăm peering partner mới (nơi trao đổi traffic trực tiếp thay vì qua ISP)" (nguồn: Raghav Bhargava, "Evolution of Dropbox's Edge Network", Dropbox.Tech, 19/6/2017). Chi phí data egress sẽ cực kỳ cao trong môi trường public cloud.
3. **Sản phẩm storage chuyên biệt.** Dropbox về bản chất là một vendor cloud storage, nhưng với một sản phẩm storage rất chuyên biệt, kết hợp đặc tính của object storage và block storage. Năng lực lõi của Dropbox là một hệ thống cập nhật file vi sai (differential file-update) có thể đồng bộ hiệu quả các file đang được sửa giữa người dùng, đồng thời tối thiểu hóa việc dùng mạng và CPU. Sản phẩm này không hợp với object storage, block storage hay các sản phẩm cloud tiêu chuẩn khác. Thay vào đó, Dropbox được lợi từ việc xây một stack phần mềm và phần cứng tùy biến, tích hợp cao (nguồn: Akhil Gupta, "Scaling to Exabytes and Beyond", Dropbox.Tech, 14/3/2016).
4. **Vẫn dùng AWS cho phần khác.** Dù chuyển sản phẩm lõi về phần cứng của mình, Dropbox vẫn tiếp tục xây thêm các workload khác trên AWS. Điều này cho phép Dropbox tập trung xây một dịch vụ cloud được tinh chỉnh cao ở quy mô phi thường, thay vì cố thay thế nhiều dịch vụ. Dropbox có thể tập trung vào năng lực lõi về cloud storage và đồng bộ dữ liệu, trong khi giao việc quản lý phần mềm và phần cứng ở các mảng khác, như data analytics, cho bên ngoài (nguồn: "Dropbox Migrates 34 PB of Data to an Amazon S3 Data Lake for Analytics", AWS website, 2020).

Các câu chuyện thành công khác thường được dẫn về việc công ty xây dựng bên ngoài cloud gồm **Backblaze** và **Cloudflare**, nhưng chúng đem lại bài học tương tự. Backblaze khởi đầu là một sản phẩm backup dữ liệu cloud cá nhân, nhưng sau đó bắt đầu cung cấp B2 — một dịch vụ object storage tương tự Amazon S3. Backblaze hiện lưu hơn một exabyte dữ liệu. Cloudflare tuyên bố cung cấp dịch vụ cho hơn 25 triệu internet property, với điểm hiện diện (point of presence) ở hơn 200 thành phố và tổng năng lực mạng 51 terabit mỗi giây (Tbps).

**Netflix** là một ví dụ hữu ích khác. Công ty nổi tiếng vì chạy tech stack trên AWS, nhưng điều này chỉ đúng một phần. Netflix có chạy video transcoding trên AWS, chiếm khoảng **70%** nhu cầu compute của họ năm 2017. Netflix cũng chạy application backend và data analytics trên AWS. Tuy nhiên, thay vì dùng mạng phân phối nội dung (CDN) của AWS, Netflix đã xây một **CDN tùy biến** hợp tác với các nhà cung cấp dịch vụ internet, dùng một tổ hợp phần mềm và phần cứng rất chuyên biệt. Với một công ty tiêu thụ một phần đáng kể toàn bộ traffic internet, việc xây hạ tầng then chốt này cho phép họ phân phối video chất lượng cao tới một lượng khách hàng khổng lồ một cách hiệu quả về chi phí.

Các case study này cho thấy việc công ty tự quản lý phần cứng và kết nối mạng là hợp lý **trong những hoàn cảnh cụ thể**. Những câu chuyện thành công hiện đại lớn nhất về việc công ty tự xây và duy trì phần cứng đều có **quy mô phi thường** (exabyte dữ liệu, terabit mỗi giây băng thông, v.v.) và các use case hẹp, nơi công ty có thể đạt lợi thế cạnh tranh nhờ thiết kế các stack phần cứng-phần mềm tích hợp cao. Thêm vào đó, tất cả các công ty này đều tiêu thụ băng thông mạng khổng lồ, gợi ý rằng phí data egress sẽ là một chi phí lớn nếu họ chọn vận hành hoàn toàn trên public cloud.

Hãy cân nhắc tiếp tục chạy workload on premises hoặc repatriation workload từ cloud **nếu bạn chạy một dịch vụ thực sự ở cloud scale**. Cloud scale là gì? Bạn có thể đang ở cloud scale nếu đang lưu một exabyte dữ liệu hoặc xử lý terabit mỗi giây traffic **ra và vào internet**. (Đạt một terabit mỗi giây traffic mạng *nội bộ* thì khá dễ.) Ngoài ra, hãy cân nhắc sở hữu server nếu chi phí data egress là yếu tố lớn với doanh nghiệp của bạn. Một ví dụ cụ thể về workload cloud scale có thể hưởng lợi từ repatriation: Apple có thể có lợi thế đáng kể về tài chính và hiệu năng nếu chuyển iCloud storage về server của chính mình.

## Liên kết
- [[#Kiến trúc trước, công nghệ sau]] **PREREQUISITE_OF** → [[#Quy mô và năng lực đội]] — các tiêu chí chọn tool chỉ áp dụng sau khi có kiến trúc
- [[#Cost optimization: TCO, capex và opex]] **CONTRASTS_WITH** → [[#Total Opportunity Cost of Ownership (TOCO)]] — chi phí trực tiếp/gián tiếp vs chi phí cơ hội bị mất
- [[#FinOps: kiếm tiền chứ không chỉ tiết kiệm]] **DETAILS** → [[#Cost optimization: TCO, capex và opex]] — chi tiêu cloud là opex, cần vận hành hóa trách nhiệm tài chính
- [[#Immutable vs transitory technologies]] **APPLIES_RULE** → [[#Total Opportunity Cost of Ownership (TOCO)]] — tránh bear trap khi công nghệ transitory lụi tàn
- [[#Cloud ≠ On premises và data gravity]] **CONTRASTS_WITH** → [[#On premises]] — server chạy dài hạn trên cloud đắt hơn on-prem
- [[#Cloud economics: dịch vụ cloud như credit default swap]] **EXPLAINS** → [[#Cloud ≠ On premises và data gravity]] — hiểu cách cloud định giá để tối ưu thay vì lift and shift
- [[#Hybrid cloud]] **USES** → [[#Cloud ≠ On premises và data gravity]] — luồng dữ liệu một chiều để giảm egress
- [[#Multicloud]] **CONTRASTS_WITH** → [[#Lời khuyên về location]] — multicloud phức tạp chỉ khi có lý do thuyết phục, mặc định single-cloud
- [[#Lời khuyên về location]] **APPLIES_RULE** → [[#Immutable vs transitory technologies]] — chọn cho hiện tại nhưng hỗ trợ tương lai chưa biết
- [[#Cloud repatriation: bạn không phải Dropbox]] **EXAMPLE_OF** → [[#Cloud ≠ On premises và data gravity]] — egress là chi phí chính khiến công ty cloud-scale tự sở hữu hạ tầng

## Key Takeaways
- Architecture first, technology second; tiêu chí cốt lõi: công nghệ có thêm giá trị cho data product và doanh nghiệp.
- Đội nhỏ nên dùng managed/SaaS tối đa, tránh cargo-cult engineering; ưu tiên speed to market và tool đội đã quen.
- Xét chi phí qua TCO (direct/indirect, capex/opex — ưu tiên opex-first), TOCO (tránh bear trap) và FinOps (tạo giá trị, không chỉ tiết kiệm).
- Lấy công nghệ immutable (object storage, SQL, bash — Lindy effect) làm nền; đánh giá lại tool mỗi hai năm.
- Cloud ≠ on-prem: lift and shift chỉ là bước đầu; phải autoscale, dùng spot/reserved/serverless, cảnh giác egress và data gravity.
- Mặc định single-cloud kèm escape plan; hybrid/multicloud chỉ khi có lý do rõ; repatriation chỉ hợp lý ở cloud scale (exabyte, Tbps traffic internet).

## Liên quan
- [[build-buy-monolith-serverless]] — nửa sau chương 4: build vs buy (dựa trên TCO/TOCO), monolith vs modular, serverless, benchmark, undercurrents
- [[data-architecture-principles]] — chương 3: kiến trúc tốt và Principle 9 "Embrace FinOps" mà chương này dựa vào
- [[data-engineering-described]] — chương 1 giới thiệu MAD landscape của Matt Turck được nhắc lại ở đây

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 4
