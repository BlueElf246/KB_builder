---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s113-s141]
updated: 2026-12-02
---

# Data architecture: định nghĩa và 9 nguyên tắc của kiến trúc tốt

Chương 3 mở đầu bằng việc định nghĩa enterprise architecture và data architecture (so sánh TOGAF, Gartner, EABOK, DAMA với định nghĩa riêng của tác giả), rồi mô tả thế nào là data architecture "tốt". Phần chính là 9 nguyên tắc thiết kế data engineering architecture, lấy cảm hứng từ AWS Well-Architected Framework và Five Principles for Cloud-Native Architecture của Google Cloud.

## Enterprise architecture: các định nghĩa tham khảo   ^[fundamentals-of-data-engineering#s113-s118]

**Phạm vi chương 3.** Một data architecture tốt cung cấp năng lực liền mạch xuyên suốt mọi bước của data lifecycle và mọi undercurrent. Chương bắt đầu bằng việc định nghĩa *data architecture*, sau đó bàn các thành phần và các điều cần cân nhắc; tiếp theo đi qua các pattern batch cụ thể (data warehouse, data lake), các pattern streaming, và các pattern hợp nhất batch với streaming. Xuyên suốt chương, tác giả nhấn mạnh việc tận dụng năng lực của cloud để đạt scalability, availability và reliability.

**Data architecture là gì?** Data engineering thành công được xây trên một data architecture vững như đá. Chương này điểm qua vài cách tiếp cận và framework kiến trúc phổ biến, rồi đưa ra định nghĩa mang tính quan điểm riêng (opinionated) về thế nào là data architecture "tốt". Tác giả thừa nhận sẽ không làm vừa lòng tất cả mọi người, nhưng vẫn đặt ra một định nghĩa làm việc (working definition) thực dụng, đặc thù cho lĩnh vực, mà họ cho là dùng được cho các công ty có quy mô, quy trình kinh doanh và nhu cầu rất khác nhau.

Khi dừng lại để mổ xẻ, chủ đề này khá mù mờ: tìm hiểu về data architecture sẽ gặp rất nhiều định nghĩa không nhất quán và thường đã lỗi thời. Tình huống giống hệt khi định nghĩa *data engineering* ở Chương 1 — không có đồng thuận. Trong một lĩnh vực liên tục thay đổi, điều này là đương nhiên. Vậy cuốn sách dùng chữ *data architecture* với nghĩa nào? Trước khi định nghĩa, cần hiểu bối cảnh mà thuật ngữ nằm trong đó, nên tác giả điểm qua enterprise architecture trước — đây là khung để định nghĩa data architecture.

**Enterprise architecture (EA)** có nhiều tập con, gồm business, technical, application và data (Figure 3-1: data architecture là một tập con của enterprise architecture). Vì thế có rất nhiều framework và tài liệu dành riêng cho enterprise architecture. Thực ra, kiến trúc là một chủ đề gây tranh cãi đến bất ngờ.

Chữ *enterprise* nhận phản ứng lẫn lộn: nó gợi tới những văn phòng công ty vô hồn, lối lập kế hoạch command-and-control/waterfall, văn hóa kinh doanh trì trệ và những khẩu hiệu rỗng. Dù vậy, vẫn có những điều đáng học ở đây. Trước khi định nghĩa và mô tả *enterprise architecture*, tác giả xem cách một số "thought leader" lớn định nghĩa nó: TOGAF, Gartner và EABOK.

| Nguồn | Ý chính của định nghĩa EA |
| --- | --- |
| **TOGAF** (The Open Group Architecture Framework, framework được dùng rộng nhất) | "Enterprise" có thể là toàn bộ doanh nghiệp (mọi dịch vụ thông tin/công nghệ, quy trình, hạ tầng) hoặc một domain trong đó; kiến trúc luôn vắt qua nhiều hệ thống và nhiều nhóm chức năng. |
| **Gartner** (hãng nghiên cứu/tư vấn, tác giả Gartner Hype Cycle) | EA là một discipline dẫn dắt chủ động, toàn diện phản ứng của doanh nghiệp trước các lực gây xáo trộn, bằng cách xác định và phân tích việc thực thi thay đổi hướng tới tầm nhìn kinh doanh; tạo giá trị qua các khuyến nghị sẵn sàng ký duyệt cho lãnh đạo business và IT. |
| **EABOK** (Enterprise Architecture Book of Knowledge, của MITRE; bản nháp chưa hoàn chỉnh từ 2004, không cập nhật nhưng vẫn hay được trích) | EA là một mô hình tổ chức — biểu diễn trừu tượng của doanh nghiệp, căn chỉnh chiến lược, vận hành và công nghệ để tạo lộ trình thành công. |

Chi tiết từng định nghĩa:

- **TOGAF** là *The Open Group Architecture Framework*, một chuẩn của The Open Group, được quảng bá là framework kiến trúc được dùng rộng rãi nhất hiện nay (nguồn: *TOGAF Version 9.1*). Định nghĩa: chữ "enterprise" trong "enterprise architecture" có thể chỉ toàn bộ một doanh nghiệp — bao gồm mọi dịch vụ thông tin và công nghệ, quy trình và hạ tầng của nó — hoặc một domain cụ thể bên trong doanh nghiệp. Trong cả hai trường hợp, kiến trúc đều đi qua nhiều hệ thống và nhiều nhóm chức năng trong doanh nghiệp.
- **Gartner** là một công ty nghiên cứu và tư vấn toàn cầu, xuất bản các bài nghiên cứu và báo cáo về xu hướng liên quan tới doanh nghiệp; trong số đó, Gartner chịu trách nhiệm cho Gartner Hype Cycle "(khét) tiếng". Định nghĩa của Gartner (Gartner Glossary): EA là một discipline để chủ động và toàn diện dẫn dắt phản ứng của doanh nghiệp trước các lực gây xáo trộn (disruptive forces), bằng cách xác định và phân tích việc thực thi thay đổi hướng tới tầm nhìn và kết quả kinh doanh mong muốn. EA tạo ra giá trị bằng cách trình cho lãnh đạo business và IT những khuyến nghị sẵn sàng để ký duyệt (signature-ready) về việc điều chỉnh chính sách và dự án, nhằm đạt kết quả kinh doanh mục tiêu, tận dụng được các xáo trộn kinh doanh liên quan.
- **EABOK** là *Enterprise Architecture Book of Knowledge*, một tài liệu tham chiếu về enterprise architecture do MITRE Corporation soạn. EABOK được phát hành dưới dạng bản nháp chưa hoàn chỉnh năm 2004 và từ đó không được cập nhật. Dù có vẻ đã lỗi thời, EABOK vẫn thường được trích dẫn khi mô tả enterprise architecture, và tác giả thấy nhiều ý tưởng của nó hữu ích khi viết sách. Định nghĩa: Enterprise Architecture (EA) là một mô hình tổ chức; một biểu diễn trừu tượng của Enterprise, căn chỉnh chiến lược, vận hành và công nghệ để tạo ra một lộ trình (roadmap) dẫn tới thành công.

## Định nghĩa enterprise architecture của tác giả   ^[fundamentals-of-data-engineering#s119]

Tác giả rút ra vài sợi chỉ chung trong các định nghĩa trên: thay đổi (change), căn chỉnh (alignment), tổ chức (organization), cơ hội (opportunities), giải quyết vấn đề (problem-solving) và migration. Từ đó họ đưa ra định nghĩa enterprise architecture mà họ cho là phù hợp hơn với bối cảnh dữ liệu biến đổi nhanh ngày nay: **EA là thiết kế hệ thống để hỗ trợ thay đổi trong doanh nghiệp, đạt được bằng các quyết định linh hoạt và đảo ngược được, đưa ra sau khi đánh giá kỹ trade-off.**

Định nghĩa này chạm tới vài vùng then chốt mà sách sẽ quay lại nhiều lần: quyết định linh hoạt và đảo ngược được (flexible and reversible decisions), change management, và đánh giá trade-off. Phần này bàn kỹ từng chủ đề, rồi nửa sau chương làm định nghĩa cụ thể hơn bằng nhiều ví dụ về data architecture.

- **Quyết định linh hoạt, đảo ngược được** quan trọng vì hai lý do. (1) Thế giới luôn thay đổi và không thể đoán trước tương lai; quyết định đảo ngược được cho phép điều chỉnh hướng đi khi thế giới đổi và khi ta thu thập được thông tin mới. (2) Khi tổ chức lớn lên, có một xu hướng tự nhiên là doanh nghiệp "hóa đá" (enterprise ossification); xây dựng văn hóa quyết định đảo ngược được giúp vượt qua xu hướng này vì nó giảm rủi ro gắn với mỗi quyết định.
- **One-way door vs two-way door** (ý tưởng được gán cho Jeff Bezos). *One-way door* là quyết định gần như không thể đảo ngược. Ví dụ, Amazon từng có thể quyết định bán hoặc đóng cửa AWS; sau hành động như vậy, Amazon gần như không thể dựng lại một public cloud với vị thế thị trường tương đương. Ngược lại, *two-way door* là quyết định dễ đảo ngược: bạn bước qua cửa, thấy căn phòng ưng ý thì đi tiếp, không ưng thì bước lùi lại qua cửa. Ví dụ Amazon có thể quyết định bắt buộc dùng DynamoDB làm database cho các microservice mới; nếu chính sách này không hiệu quả, Amazon có lựa chọn đảo ngược nó và refactor một số service sang database khác. Vì cái giá gắn với mỗi quyết định đảo ngược được (two-way door) là thấp, tổ chức có thể ra nhiều quyết định hơn, lặp, cải tiến và thu thập dữ liệu nhanh chóng.
- **Change management** gắn chặt với quyết định đảo ngược được và là chủ đề trung tâm của các framework enterprise architecture. Ngay cả khi nhấn mạnh quyết định đảo ngược được, doanh nghiệp vẫn thường phải tiến hành những sáng kiến lớn. Lý tưởng là chia các sáng kiến này thành nhiều thay đổi nhỏ hơn, mỗi thay đổi tự nó là một quyết định đảo ngược được. Quay lại Amazon: có một khoảng cách 5 năm (2007 đến 2012) từ khi công bố paper về khái niệm DynamoDB đến khi Werner Vogels công bố dịch vụ DynamoDB trên AWS. Phía sau hậu trường, các team đã thực hiện vô số hành động nhỏ để biến DynamoDB thành hiện thực cụ thể cho khách hàng AWS. Quản lý những hành động nhỏ như vậy chính là cốt lõi của change management.
- **Kiến trúc sư giải quyết vấn đề kinh doanh**: architect không chỉ vẽ bản đồ quy trình IT và mơ hồ hướng tới một tương lai không tưởng xa xôi; họ chủ động giải quyết vấn đề kinh doanh và tạo ra cơ hội mới. Architect xác định vấn đề ở trạng thái hiện tại (chất lượng dữ liệu kém, giới hạn về scalability, các mảng kinh doanh thua lỗ), định nghĩa trạng thái tương lai mong muốn (cải thiện data quality một cách agile, giải pháp dữ liệu cloud scale được, quy trình kinh doanh tốt hơn), và hiện thực hóa các sáng kiến bằng cách thực thi những bước nhỏ, cụ thể. Thông điệp được nhắc lại vì đáng nhắc lại: *giải pháp kỹ thuật tồn tại không vì chính nó mà để hỗ trợ mục tiêu kinh doanh.*
- **Trade-off** (tác giả lấy nhiều cảm hứng từ *Fundamentals of Software Architecture* của Mark Richards và Neal Ford, O'Reilly): Richards và Ford nhấn mạnh trade-off là tất yếu và có mặt ở khắp nơi trong kỹ thuật. Đôi khi bản chất tương đối "mềm" của phần mềm và dữ liệu khiến ta tưởng mình thoát khỏi những ràng buộc mà kỹ sư gặp trong thế giới vật lý khắc nghiệt. Điều này đúng một phần: vá một bug phần mềm dễ hơn nhiều so với thiết kế lại và thay một cánh máy bay. Tuy vậy, hệ thống số cuối cùng vẫn bị giới hạn bởi các giới hạn vật lý như latency, reliability, mật độ (density) và tiêu thụ năng lượng. Kỹ sư còn đối mặt nhiều giới hạn phi vật lý, như đặc điểm của ngôn ngữ lập trình và framework, và các ràng buộc thực tế khi quản lý độ phức tạp, ngân sách, v.v. Tư duy "phép màu" (magical thinking) rốt cuộc dẫn tới kỹ thuật tồi. Data engineer phải tính tới trade-off ở mọi bước để thiết kế hệ thống tối ưu trong khi giảm thiểu technical debt "lãi suất cao".

Nhắc lại điểm trung tâm của định nghĩa: enterprise architecture cân bằng giữa sự linh hoạt và trade-off. Đây không phải lúc nào cũng là sự cân bằng dễ dàng; architect phải liên tục đánh giá và đánh giá lại, với nhận thức rằng thế giới luôn biến động. Với tốc độ thay đổi mà doanh nghiệp đang đối mặt, tổ chức — và kiến trúc của nó — không thể đứng yên.

## Định nghĩa data architecture   ^[fundamentals-of-data-engineering#s120-s123]

Sau khi đã hiểu enterprise architecture, tác giả đi vào data architecture bằng một định nghĩa làm việc làm nền cho phần còn lại của sách. *Data architecture* là tập con của enterprise architecture, thừa hưởng các thuộc tính của nó: quy trình, chiến lược, change management và đánh giá trade-off. Hai định nghĩa sau ảnh hưởng tới định nghĩa của tác giả:

- **TOGAF** (*TOGAF Version 9.1*): data architecture là bản mô tả cấu trúc và sự tương tác giữa các loại và nguồn dữ liệu chính của doanh nghiệp, các data asset logic, data asset vật lý, và các tài nguyên data management.
- **DAMA DMBOK** (*DAMA - DMBOK: Data Management Body of Knowledge*, ấn bản 2, Technics Publications, 2017): data architecture là việc xác định nhu cầu dữ liệu của doanh nghiệp (bất kể cấu trúc) và thiết kế, duy trì các "master blueprint" để đáp ứng những nhu cầu đó; dùng các master blueprint để dẫn dắt data integration, kiểm soát data asset và căn chỉnh đầu tư dữ liệu với chiến lược kinh doanh.
- **Định nghĩa của tác giả** (rút từ hai định nghĩa trên cộng kinh nghiệm của họ): data architecture là thiết kế hệ thống để hỗ trợ nhu cầu dữ liệu luôn thay đổi (evolving) của doanh nghiệp, đạt được bằng quyết định linh hoạt, đảo ngược được, qua đánh giá kỹ trade-off.

**Data architecture nằm ở đâu trong data engineering?** Cũng như data engineering lifecycle là một tập con của data lifecycle, data engineering architecture là tập con của data architecture nói chung. **Data engineering architecture** là các hệ thống và framework tạo nên những phần chính của data engineering lifecycle. Xuyên suốt sách, tác giả dùng *data architecture* và *data engineering architecture* thay thế cho nhau.

Hai khía cạnh khác của data architecture cần biết là operational và technical (Figure 3-2: operational và technical data architecture). *Operational architecture* bao gồm các yêu cầu chức năng về những gì cần xảy ra liên quan tới con người, quy trình và công nghệ. *Technical architecture* phác thảo cách dữ liệu được ingest, store, transform và serve dọc theo data engineering lifecycle. Nói gọn: operational architecture mô tả *cái gì* cần làm, technical architecture chi tiết hóa *làm thế nào* để nó xảy ra.

| | Operational architecture | Technical architecture |
| --- | --- | --- |
| Trả lời | *Cái gì* cần xảy ra (yêu cầu chức năng về người, quy trình, công nghệ) | *Làm thế nào* dữ liệu được ingest, store, transform, serve |
| Ví dụ câu hỏi | Dữ liệu phục vụ quy trình kinh doanh nào? Quản lý data quality ra sao? Yêu cầu latency từ lúc sinh dữ liệu đến lúc query được? | Làm sao chuyển 10 TB mỗi giờ từ database nguồn vào data lake? |

Đã có định nghĩa làm việc về data architecture, phần tiếp theo bàn các yếu tố của một data architecture "tốt".

## Data architecture "tốt"   ^[fundamentals-of-data-engineering#s124]

- **Mở đầu bằng trích dẫn** của Mark Richards và Neal Ford (*Fundamentals of Software Architecture*, O'Reilly, 2020): đừng bao giờ nhắm tới kiến trúc tốt nhất, mà hãy nhắm tới kiến trúc "ít tệ nhất" (the least worst architecture).
- **Grady Booch**: "Kiến trúc biểu diễn những quyết định thiết kế quan trọng định hình một hệ thống, trong đó *quan trọng* được đo bằng chi phí của sự thay đổi." Data architect nhắm tới việc đưa ra những quyết định quan trọng dẫn tới một kiến trúc tốt ở mức cơ bản.
- **Thế nào là "tốt"?** Diễn lại một câu sáo cũ: thấy cái tốt là nhận ra ngay. **Kiến trúc tốt** phục vụ yêu cầu kinh doanh bằng một bộ building block chung, tái sử dụng rộng rãi, đồng thời giữ được sự linh hoạt và đưa ra các trade-off phù hợp. **Kiến trúc tồi** thì độc đoán (authoritarian), cố nhồi một mớ quyết định one-size-fits-all vào một "big ball of mud".
- **Agility là nền móng** của data architecture tốt; nó thừa nhận thế giới luôn trôi chảy. *Data architecture tốt thì linh hoạt và dễ bảo trì.* Nó tiến hóa để đáp lại thay đổi bên trong doanh nghiệp, cùng những công nghệ và thực hành mới có thể mở khóa thêm giá trị trong tương lai. Doanh nghiệp và các use case dữ liệu của họ luôn tiến hóa; thế giới động, và tốc độ thay đổi trong lĩnh vực dữ liệu đang tăng nhanh. Data architecture năm ngoái từng phục vụ tốt có thể không đủ cho hôm nay, càng chưa nói tới năm sau.
- **Kiến trúc tồi** thì tightly coupled, cứng nhắc, quá tập trung (overly centralized), hoặc dùng sai công cụ cho công việc, gây cản trở phát triển và change management. Lý tưởng là thiết kế kiến trúc với tính đảo ngược trong đầu, khi đó các thay đổi sẽ ít tốn kém hơn.
- **Undercurrent là nền**: các undercurrent của data engineering lifecycle tạo nên nền tảng của data architecture tốt cho công ty ở bất kỳ giai đoạn trưởng thành dữ liệu nào. Nhắc lại, các undercurrent là security, data management, DataOps, data architecture, orchestration và software engineering.
- **Kiến trúc tốt là thứ "sống", đang thở**, không bao giờ hoàn tất. Thực ra, theo định nghĩa của tác giả, thay đổi và tiến hóa là trung tâm của ý nghĩa và mục đích của data architecture. Từ đây chương chuyển sang các nguyên tắc của data architecture tốt.

## Tổng quan các nguyên tắc   ^[fundamentals-of-data-engineering#s125]

Phần này nhìn kiến trúc tốt "từ độ cao 10,000 feet" (10,000-foot view) bằng cách tập trung vào các nguyên tắc — những ý tưởng then chốt hữu ích khi đánh giá các quyết định và thực hành kiến trúc lớn. Tác giả mượn cảm hứng cho các nguyên tắc kiến trúc từ nhiều nguồn, đặc biệt là AWS Well-Architected Framework và Five Principles for Cloud-Native Architecture của Google Cloud:

| AWS Well-Architected Framework (6 pillar) | Google Cloud: Five Principles for Cloud-Native Architecture |
| --- | --- |
| Operational excellence; Security; Reliability; Performance efficiency; Cost optimization; Sustainability | Design for automation; Be smart with state; Favor managed services; Practice defense in depth; Always be architecting |

AWS Well-Architected Framework gồm sáu pillar: operational excellence, security, reliability, performance efficiency, cost optimization và sustainability. Five Principles for Cloud-Native Architecture của Google Cloud gồm: design for automation, be smart with state, favor managed services, practice defense in depth, always be architecting.

Tác giả khuyên nghiên cứu kỹ cả hai framework, xác định các ý tưởng có giá trị và xác định những điểm mình không đồng ý. Họ muốn mở rộng hoặc diễn giải thêm các pillar này thành 9 nguyên tắc data engineering architecture:

1. Choose common components wisely (chọn common components khôn ngoan).
2. Plan for failure.
3. Architect for scalability.
4. Architecture is leadership.
5. Always be architecting.
6. Build loosely coupled systems.
7. Make reversible decisions.
8. Prioritize security.
9. Embrace FinOps.

## Nguyên tắc 1: Chọn common components khôn ngoan   ^[fundamentals-of-data-engineering#s126]

- **Vai trò**: một trong những việc chính của data engineer là chọn các component và thực hành dùng chung (common components and practices) có thể dùng rộng rãi trong tổ chức. Khi architect chọn tốt và dẫn dắt hiệu quả, common components trở thành một "tấm vải" (fabric) giúp các team cộng tác và phá bỏ silo. Common components tạo ra agility bên trong từng team và giữa các team, đi cùng với kiến thức và kỹ năng được chia sẻ.
- **Common component là gì**: bất cứ thứ gì có khả năng áp dụng rộng trong tổ chức. Ví dụ gồm object storage, hệ thống version control, observability, các hệ thống monitoring và orchestration, và processing engine. Common components nên truy cập được bởi mọi người có use case phù hợp, và các team được khuyến khích dựa vào common components đang dùng thay vì "phát minh lại bánh xe". Common components phải hỗ trợ permission và security chặt chẽ để cho phép chia sẻ asset giữa các team trong khi ngăn truy cập trái phép.
- **Cloud là nơi lý tưởng** để áp dụng common components. Ví dụ, việc tách compute và storage trong các hệ thống dữ liệu trên cloud cho phép người dùng truy cập một lớp storage dùng chung (phổ biến nhất là object storage) bằng các công cụ chuyên biệt để truy cập và query đúng dữ liệu cần cho từng use case cụ thể.
- **Là một hành động cân bằng**. Một mặt, cần tập trung vào nhu cầu xuyên suốt data engineering lifecycle và các team, dùng những common components hữu ích cho từng dự án, đồng thời tạo điều kiện cho khả năng tương tác (interoperation) và cộng tác. Mặt khác, architect nên tránh những quyết định làm giảm năng suất của engineer đang giải các bài toán đặc thù domain bằng cách ép họ vào giải pháp công nghệ one-size-fits-all. Chương 4 cung cấp thêm chi tiết.

## Nguyên tắc 2: Plan for failure   ^[fundamentals-of-data-engineering#s127-s131]

"Everything fails, all the time" — mọi thứ đều hỏng, lúc nào cũng vậy (Werner Vogels, CTO của Amazon Web Services). Phần cứng hiện đại rất bền và chắc chắn, nhưng dù vậy, cho đủ thời gian thì bất kỳ component phần cứng nào cũng sẽ hỏng. Để xây hệ thống dữ liệu thật sự bền vững, phải tính tới failure ngay trong thiết kế. Dưới đây là vài thuật ngữ then chốt để đánh giá các kịch bản failure; chúng được mô tả chi tiết hơn trong chương này và xuyên suốt sách:

| Thuật ngữ | Nghĩa | Ghi chú/ví dụ |
| --- | --- | --- |
| **Availability** | % thời gian service/component ở trạng thái hoạt động được | |
| **Reliability** | Xác suất hệ thống đạt chuẩn đã định khi thực hiện chức năng trong một khoảng thời gian xác định | |
| **RTO** (recovery time objective) | Thời gian ngừng dịch vụ tối đa chấp nhận được, thường đặt theo tác động kinh doanh | RTO 1 ngày có thể ổn cho hệ thống báo cáo nội bộ; website bán lẻ online sập 5 phút đã gây thiệt hại lớn |
| **RPO** (recovery point objective) | Trạng thái chấp nhận được sau phục hồi — với data system là lượng dữ liệu mất tối đa chấp nhận được | |

- **Availability**: tỉ lệ phần trăm thời gian mà một IT service hoặc component ở trạng thái có thể hoạt động (operable).
- **Reliability**: xác suất hệ thống đáp ứng các chuẩn đã định nghĩa khi thực hiện chức năng dự kiến của nó trong một khoảng thời gian xác định.
- **Recovery time objective (RTO)**: thời gian ngừng hoạt động (outage) tối đa chấp nhận được của một service hay hệ thống. RTO thường được đặt bằng cách xác định tác động kinh doanh của một lần outage. RTO một ngày có thể ổn với một hệ thống báo cáo nội bộ; trong khi chỉ năm phút website sập cũng có thể gây tác động bất lợi đáng kể cho một nhà bán lẻ online.
- **Recovery point objective (RPO)**: trạng thái chấp nhận được sau khi phục hồi. Trong hệ thống dữ liệu, dữ liệu thường bị mất trong lúc outage; trong bối cảnh này, RPO là lượng dữ liệu mất tối đa có thể chấp nhận.

Engineer cần cân nhắc mức reliability, availability, RTO và RPO chấp nhận được khi thiết kế cho failure. Các chỉ số này sẽ dẫn dắt quyết định kiến trúc khi họ đánh giá các kịch bản failure có thể xảy ra.

## Nguyên tắc 3: Architect for scalability   ^[fundamentals-of-data-engineering#s132]

Scalability trong hệ thống dữ liệu gồm hai năng lực chính:

- **Scale up**: hệ thống scale được có thể *scale up* để xử lý lượng dữ liệu lớn. Ta có thể cần dựng một cluster lớn để train model trên một petabyte dữ liệu khách hàng, hoặc scale out một hệ thống streaming ingestion để xử lý một đợt tải tăng đột biến tạm thời (transient load spike). Khả năng scale up cho phép xử lý tạm thời những mức tải cực lớn.
- **Scale down**: hệ thống scale được cũng có thể *scale down*. Khi đợt spike qua đi, ta nên tự động bỏ bớt capacity để cắt giảm chi phí (điều này liên quan tới nguyên tắc 9). Một **elastic system** có thể scale động theo tải, lý tưởng là một cách tự động.
- **Scale to zero**: một số hệ thống scale được còn có thể *scale to zero* — tắt hoàn toàn khi không dùng. Khi job train model lớn hoàn tất, ta có thể xóa cluster. Nhiều hệ thống serverless (ví dụ serverless function và serverless online analytical processing — OLAP — database) có thể tự động scale về 0.
- **Cảnh báo**: triển khai chiến lược scaling không phù hợp có thể dẫn tới hệ thống phức tạp quá mức và chi phí cao. Một relational database đơn giản với một failover node có thể phù hợp cho một ứng dụng hơn là một cấu hình cluster phức tạp. Hãy đo tải hiện tại, ước lượng các đợt spike, và ước tính tải trong vài năm tới để xác định kiến trúc database của mình có phù hợp không. Nếu startup tăng trưởng nhanh hơn nhiều so với dự kiến, sự tăng trưởng này cũng sẽ mang lại thêm tài nguyên để kiến trúc lại (rearchitect) cho scalability.

## Nguyên tắc 4: Architecture is leadership   ^[fundamentals-of-data-engineering#s133]

- **Trách nhiệm**: data architect chịu trách nhiệm về các quyết định công nghệ và mô tả kiến trúc, và lan tỏa những lựa chọn này thông qua lãnh đạo và đào tạo hiệu quả. Data architect nên có năng lực kỹ thuật rất cao nhưng giao phần lớn công việc individual contributor cho người khác. Kỹ năng lãnh đạo mạnh kết hợp năng lực kỹ thuật cao là hiếm và cực kỳ giá trị; những data architect giỏi nhất coi trọng tính hai mặt này.
- **Lãnh đạo không phải command-and-control** về công nghệ. Trong quá khứ, chuyện architect chọn một công nghệ database độc quyền (proprietary) rồi ép mọi team đặt dữ liệu vào đó không hề hiếm. Tác giả phản đối cách làm này vì nó có thể cản trở đáng kể các dự án dữ liệu hiện tại. Môi trường cloud cho phép architect cân bằng giữa việc chọn common component và sự linh hoạt tạo điều kiện đổi mới trong từng dự án.
- **Hình mẫu của Martin Fowler** (bài "Who Needs an Architect?", *IEEE Software*, tháng 7/8 năm 2003): Fowler mô tả một archetype cụ thể của software architect lý tưởng, thể hiện rõ ở đồng nghiệp của ông là Dave Rice. Theo nhiều cách, hoạt động quan trọng nhất của *Architectus Oryzus* là mentor đội phát triển, nâng trình độ của họ để họ có thể đảm nhận những vấn đề phức tạp hơn. Nâng cao năng lực đội phát triển tạo cho architect đòn bẩy lớn hơn nhiều so với việc làm người ra quyết định duy nhất và vì thế có nguy cơ trở thành nút thắt cổ chai về kiến trúc (architectural bottleneck).
- **Data architect lý tưởng** có những đặc điểm tương tự: có kỹ năng kỹ thuật của một data engineer nhưng không còn làm data engineering hằng ngày; mentor các data engineer hiện tại, lựa chọn công nghệ cẩn thận có tham vấn tổ chức, và lan tỏa chuyên môn qua đào tạo và lãnh đạo. Họ đào tạo engineer về best practice và tập hợp nguồn lực kỹ thuật của công ty để theo đuổi các mục tiêu chung về cả công nghệ lẫn kinh doanh.
- **Với data engineer**: nên thực hành lãnh đạo kiến trúc và tìm sự mentor từ các architect. Rốt cuộc, chính bạn rất có thể sẽ đảm nhận vai trò architect.

## Nguyên tắc 5: Always be architecting   ^[fundamentals-of-data-engineering#s134]

Nguyên tắc này được mượn trực tiếp từ Five Principles for CloudNative Architecture của Google Cloud. Data architect không đảm nhận vai trò chỉ để duy trì hiện trạng; thay vào đó, họ liên tục thiết kế những thứ mới và thú vị để đáp lại thay đổi trong kinh doanh và công nghệ. Theo EABOK, công việc của architect là phát triển hiểu biết sâu về **baseline architecture** (trạng thái hiện tại), phát triển một **target architecture**, và vạch ra một **sequencing plan** để xác định ưu tiên và thứ tự các thay đổi kiến trúc.

Tác giả bổ sung: kiến trúc hiện đại không nên theo kiểu command-and-control hay waterfall mà phải cộng tác và agile. Data architect duy trì một target architecture và các sequencing plan thay đổi theo thời gian. Target architecture trở thành một mục tiêu di động, được điều chỉnh để đáp lại thay đổi về kinh doanh và công nghệ cả trong nội bộ lẫn trên toàn thế giới. Sequencing plan xác định các ưu tiên giao hàng trước mắt.

## Nguyên tắc 6: Build loosely coupled systems   ^[fundamentals-of-data-engineering#s135]

Trích hướng dẫn kiến trúc DevOps của Google ("DevOps Tech: Architecture", Google Cloud Architecture Center): khi kiến trúc của hệ thống được thiết kế để các team có thể test, deploy và thay đổi hệ thống mà không phụ thuộc vào team khác, các team chỉ cần rất ít giao tiếp để hoàn thành công việc. Nói cách khác, cả kiến trúc lẫn các team đều loosely coupled.

**Bezos API Mandate (2002)** — năm 2002, Bezos gửi một email cho nhân viên Amazon, về sau được biết tới với tên Bezos API Mandate. Năm điểm:
1. Mọi team từ nay sẽ expose dữ liệu và chức năng của mình qua service interface.
2. Các team phải giao tiếp với nhau qua những interface này.
3. Không cho phép bất kỳ hình thức giao tiếp liên tiến trình (interprocess communication) nào khác: không link trực tiếp, không đọc thẳng data store của team khác, không mô hình shared memory, không bất kỳ cửa sau nào. Giao tiếp duy nhất được phép là gọi service interface qua mạng.
4. Dùng công nghệ gì không quan trọng: HTTP, Corba, Pubsub, protocol tự chế — đều được.
5. Mọi service interface, không có ngoại lệ, phải được thiết kế từ gốc để có thể expose ra bên ngoài (externalizable); tức là team phải lên kế hoạch và thiết kế để có thể expose interface cho developer ở thế giới bên ngoài. Không ngoại lệ.

Sự ra đời của Bezos API Mandate được nhìn nhận rộng rãi như một bước ngoặt (watershed moment) của Amazon. Đặt dữ liệu và service sau API đã tạo ra loose coupling và rốt cuộc dẫn tới AWS như ngày nay. Việc Google theo đuổi loose coupling đã cho phép họ phát triển hệ thống tới quy mô phi thường.

Với software architecture, một hệ thống loosely coupled có các đặc tính sau; nhưng đó mới là *hệ thống kỹ thuật* — cần nghĩ lớn hơn, nên tác giả "dịch" từng đặc tính kỹ thuật sang đặc tính tổ chức:

| Đặc tính hệ thống kỹ thuật loosely coupled | Đặc tính tổ chức tương ứng |
| --- | --- |
| 1. Chia thành nhiều component nhỏ | 1. Nhiều team nhỏ cùng xây hệ thống lớn, mỗi team lo một số component |
| 2. Giao tiếp qua abstraction layer (message bus, API) che giấu chi tiết nội bộ (database backend, class, method) | 2. Team publish chi tiết trừu tượng (API definition, message schema); team khác chỉ dùng spec đó, không quan tâm nội bộ — "loosely coupled communication" |
| 3. Thay đổi nội bộ không buộc phần khác thay đổi; mỗi phần tiến hóa riêng sau API ổn định | 3. Mỗi team cải tiến component độc lập, nhanh |
| 4. Không có release cycle waterfall toàn cục; mỗi component cập nhật riêng | 4. Team release liên tục, downtime tối thiểu, trong giờ làm việc |

Diễn giải từng cặp:

1. **Kỹ thuật**: hệ thống được chia thành nhiều component nhỏ. **Tổ chức**: nhiều team nhỏ cùng xây một hệ thống lớn, phức tạp; mỗi team được giao xây dựng, bảo trì và cải tiến một số component của hệ thống.
2. **Kỹ thuật**: các hệ thống giao tiếp với service khác qua abstraction layer như messaging bus hay API; các lớp trừu tượng này che giấu và bảo vệ chi tiết nội bộ của service, như database backend hay các class và method call nội bộ. **Tổ chức**: các team publish chi tiết trừu tượng của component mình cho team khác qua API definition, message schema, v.v. Team không cần bận tâm tới component của team khác; họ chỉ dùng đặc tả API hoặc message đã publish để gọi các component này. Họ lặp trên phần của mình để cải thiện hiệu năng và năng lực theo thời gian, có thể publish năng lực mới khi bổ sung hoặc yêu cầu thứ mới từ team khác — cũng mà không cần lo về chi tiết kỹ thuật nội bộ của tính năng được yêu cầu. Các team làm việc với nhau qua *loosely coupled communication*.
3. **Kỹ thuật**: hệ quả của đặc tính 2 — thay đổi nội bộ của một component không đòi hỏi thay đổi ở các phần khác; chi tiết cập nhật code được giấu sau API ổn định; mỗi phần có thể tiến hóa và cải tiến riêng. **Tổ chức**: hệ quả của đặc tính 2 — mỗi team có thể nhanh chóng tiến hóa và cải tiến component của mình độc lập với công việc của team khác.
4. **Kỹ thuật**: hệ quả của đặc tính 3 — không có chu kỳ release waterfall toàn cục cho cả hệ thống; mỗi component được cập nhật riêng khi có thay đổi và cải tiến. **Tổ chức**: cụ thể, đặc tính 3 hàm ý các team có thể release bản cập nhật cho component với downtime tối thiểu; team release liên tục trong giờ làm việc bình thường để thay đổi code và test.

Loose coupling của cả công nghệ lẫn hệ thống con người sẽ cho phép các team data engineering cộng tác hiệu quả hơn với nhau và với các bộ phận khác của công ty. Nguyên tắc này cũng trực tiếp tạo điều kiện cho nguyên tắc 7.

## Nguyên tắc 7: Make reversible decisions   ^[fundamentals-of-data-engineering#s136]

Bối cảnh dữ liệu đang thay đổi nhanh. Công nghệ hay stack "hot" hôm nay là thứ bị gạt sang bên ngày mai; quan điểm phổ biến thay đổi rất nhanh. Nên nhắm tới các quyết định đảo ngược được, vì chúng có xu hướng làm kiến trúc đơn giản hơn và giữ nó agile.

Như Fowler viết: "Một trong những nhiệm vụ quan trọng nhất của architect là loại bỏ kiến trúc bằng cách tìm cách loại bỏ tính không đảo ngược trong thiết kế phần mềm." Điều đúng khi Fowler viết năm 2003 vẫn đúng y như vậy ngày nay.

Như đã nói ở trên, Bezos gọi quyết định đảo ngược được là "two-way door". Theo lời ông: nếu bạn bước qua và không thích những gì thấy ở phía bên kia, bạn không thể quay lại như trước — có thể gọi đó là quyết định Type 1; nhưng phần lớn quyết định không như vậy, chúng thay đổi được, đảo ngược được — chúng là two-way door. Hãy nhắm tới two-way door bất cứ khi nào có thể.

Với tốc độ thay đổi như vậy — và với việc các công nghệ trong data architecture được decouple/modular hóa — hãy luôn cố chọn những giải pháp best-of-breed phù hợp cho hôm nay, đồng thời sẵn sàng nâng cấp hoặc áp dụng thực hành tốt hơn khi bối cảnh tiến hóa.

## Nguyên tắc 8: Prioritize security   ^[fundamentals-of-data-engineering#s137-s140]

Mọi data engineer phải nhận trách nhiệm về bảo mật của các hệ thống mình xây dựng và duy trì. Phần này tập trung vào hai ý chính: zero-trust security và shared responsibility security model. Cả hai gắn chặt với kiến trúc cloud-native.

- **Hardened perimeter vs zero-trust**: để định nghĩa *zero-trust security*, nên bắt đầu từ mô hình bảo mật vành đai cứng (hard-perimeter) truyền thống và các giới hạn của nó, như mô tả trong Five Principles của Google Cloud (bài của Tom Grey trên Google Cloud blog, 19/6/2019): kiến trúc truyền thống đặt nhiều niềm tin vào bảo mật vành đai — nói thô là một vành đai mạng được gia cố, với "thứ tin cậy" ở trong và "thứ không tin cậy" ở ngoài. Đáng tiếc, cách tiếp cận này luôn dễ tổn thương trước tấn công nội bộ, cũng như các mối đe dọa từ ngoài như spear phishing.
  - Phim *Mission Impossible* (1996) là ví dụ hoàn hảo về mô hình hard-perimeter và giới hạn của nó: CIA lưu dữ liệu cực kỳ nhạy cảm trên một hệ thống lưu trữ đặt trong một căn phòng có an ninh vật lý cực chặt. Ethan Hunt xâm nhập trụ sở CIA và khai thác một mục tiêu con người để có quyền truy cập vật lý vào hệ thống lưu trữ. Một khi đã vào trong phòng bảo mật, anh ta lấy dữ liệu ra (exfiltrate) tương đối dễ dàng.
  - Ít nhất một thập kỷ qua, các bản tin đáng báo động đã cho thấy mối đe dọa ngày càng lớn của các vụ xâm phạm bảo mật khai thác mục tiêu con người bên trong vành đai bảo mật đã gia cố của tổ chức. Ngay cả khi nhân viên làm việc trên mạng công ty bảo mật cao, họ vẫn kết nối với thế giới bên ngoài qua email và thiết bị di động. Mối đe dọa bên ngoài thực chất trở thành mối đe dọa bên trong.
  - Trong môi trường cloud-native, khái niệm vành đai gia cố càng bị xói mòn thêm: mọi asset đều kết nối với thế giới bên ngoài ở một mức độ nào đó. Dù mạng virtual private cloud (VPC) có thể được định nghĩa không có kết nối ra ngoài, API control plane mà engineer dùng để định nghĩa các mạng này vẫn hướng ra internet.
- **Shared responsibility model**: Amazon nhấn mạnh shared responsibility model, chia bảo mật thành security *of* the cloud và security *in* the cloud (nguồn: tài liệu AWS WAF, "Security in AWS WAF").
  - AWS chịu trách nhiệm security of the cloud: AWS bảo vệ hạ tầng chạy các dịch vụ AWS trong AWS Cloud, và cung cấp cho bạn các dịch vụ có thể dùng một cách an toàn.
  - Người dùng AWS chịu trách nhiệm security in the cloud: trách nhiệm của bạn được xác định bởi dịch vụ AWS bạn dùng; bạn cũng chịu trách nhiệm về các yếu tố khác gồm độ nhạy cảm của dữ liệu, yêu cầu của tổ chức, và luật cùng quy định áp dụng.
  - Nói chung, mọi cloud provider đều vận hành theo một dạng nào đó của mô hình shared responsibility. Họ bảo mật dịch vụ của mình theo đặc tả đã công bố. Tuy vậy, rốt cuộc người dùng vẫn chịu trách nhiệm thiết kế security model cho ứng dụng và dữ liệu của mình, và tận dụng năng lực của cloud để hiện thực hóa mô hình đó.
- **Data engineer là security engineer**: trong thế giới doanh nghiệp hiện nay, cách tiếp cận command-and-control về bảo mật khá phổ biến — các team security và networking quản lý vành đai và các thực hành bảo mật chung. Cloud đẩy trách nhiệm này ra cho cả những engineer không giữ vai trò security một cách tường minh. Vì trách nhiệm này, cộng với sự xói mòn chung của vành đai bảo mật cứng, mọi data engineer nên coi mình là security engineer. Không nhận lấy những trách nhiệm ngầm định mới này có thể dẫn tới hậu quả nghiêm trọng: nhiều vụ lộ dữ liệu (data breach) đã xảy ra chỉ vì lỗi đơn giản là cấu hình Amazon S3 bucket cho truy cập public (nguồn: "Leaky Buckets: 10 Worst Amazon S3 Breaches", Bitdefender, 2018). Những ai xử lý dữ liệu phải coi rằng rốt cuộc chính họ chịu trách nhiệm bảo vệ nó.

## Nguyên tắc 9: Embrace FinOps   ^[fundamentals-of-data-engineering#s141]

- **Định nghĩa**. FinOps Foundation ("What Is FinOps"): FinOps là một discipline quản lý tài chính cloud đang tiến hóa và một thực hành văn hóa, giúp tổ chức đạt giá trị kinh doanh tối đa bằng cách giúp các team engineering, finance, technology và business cộng tác ra các quyết định chi tiêu dựa trên dữ liệu. J. R. Storment và Mike Fuller (*Cloud FinOps*, O'Reilly, 2019): thuật ngữ "FinOps" thường chỉ phong trào nghề nghiệp mới nổi, cổ vũ một quan hệ làm việc cộng tác giữa DevOps và Finance, dẫn tới việc quản lý chi tiêu hạ tầng theo cách lặp và dựa trên dữ liệu (tức là hạ unit economics của cloud), đồng thời tăng hiệu quả chi phí và rốt cuộc là lợi nhuận của môi trường cloud.
- **Cấu trúc chi phí dữ liệu đã thay đổi mạnh trong kỷ nguyên cloud.** Ở môi trường **on-prem**, hệ thống dữ liệu thường được mua bằng capital expenditure (capex, mô tả kỹ hơn ở Chương 4) cho một hệ thống mới sau vài năm một lần. Người chịu trách nhiệm phải cân ngân sách với năng lực compute và storage mong muốn. Mua thừa nghĩa là lãng phí tiền; mua thiếu nghĩa là cản trở các dự án dữ liệu tương lai và tốn rất nhiều thời gian nhân sự để kiểm soát tải hệ thống và kích thước dữ liệu; mua thiếu còn có thể đòi hỏi chu kỳ refresh công nghệ nhanh hơn, kèm chi phí phát sinh.
- **Cloud**: trong kỷ nguyên cloud, phần lớn hệ thống dữ liệu là pay-as-you-go và dễ scale. Hệ thống có thể chạy theo mô hình cost-per-query, cost-per-processing-capacity, hoặc một biến thể khác của pay-as-you-go. Cách này có thể hiệu quả hơn nhiều so với cách capex: giờ đây có thể scale up để có hiệu năng cao rồi scale down để tiết kiệm tiền. Tuy nhiên, pay-as-you-go làm chi tiêu trở nên biến động hơn nhiều; thách thức mới với lãnh đạo dữ liệu là quản lý ngân sách, ưu tiên và hiệu quả.
- **Từ performance engineering sang tư duy cấu trúc chi phí**: công cụ cloud đòi hỏi một bộ quy trình để quản lý chi tiêu và tài nguyên. Trước đây data engineer nghĩ theo hướng performance engineering — tối đa hiệu năng của các quy trình dữ liệu trên một tập tài nguyên cố định và mua đủ tài nguyên cho nhu cầu tương lai. Với FinOps, engineer cần học cách nghĩ về cấu trúc chi phí của hệ thống cloud. Ví dụ: tỉ lệ AWS spot instance phù hợp khi chạy một distributed cluster là bao nhiêu? Cách phù hợp nhất để chạy một job lớn hằng ngày xét về hiệu quả chi phí và hiệu năng là gì? Khi nào công ty nên chuyển từ mô hình pay-per-query sang reserved capacity?
- **Monitoring chi tiêu liên tục**: FinOps phát triển mô hình operational monitoring thành theo dõi chi tiêu một cách liên tục. Thay vì chỉ theo dõi request và CPU utilization của một web server, FinOps có thể theo dõi chi phí liên tục của các serverless function đang xử lý traffic, và các đợt tăng vọt chi tiêu sẽ kích hoạt alert. Cũng như hệ thống được thiết kế để fail một cách "graceful" khi traffic quá mức, công ty có thể cân nhắc đặt giới hạn cứng (hard limit) cho chi tiêu, với failure mode graceful khi chi tiêu tăng vọt.
- **Cost attack**: team Ops cũng nên nghĩ theo hướng tấn công vào chi phí. Cũng như tấn công distributed denial-of-service (DDoS) có thể chặn truy cập vào web server, nhiều công ty đã ngậm ngùi phát hiện rằng lượng download quá mức từ S3 bucket có thể đẩy chi tiêu lên trời và đe dọa đẩy một startup nhỏ tới phá sản. Khi chia sẻ dữ liệu công khai, team dữ liệu có thể xử lý vấn đề bằng cách đặt chính sách requester-pays, hoặc đơn giản là theo dõi chi tiêu truy cập dữ liệu quá mức và nhanh chóng gỡ quyền truy cập nếu chi tiêu bắt đầu tăng tới mức không chấp nhận được.
- **FinOps còn mới**: tại thời điểm viết sách, FinOps là thực hành mới được chính thức hóa; FinOps Foundation chỉ mới được thành lập năm 2019. Dù vậy, tác giả rất khuyến khích bắt đầu nghĩ về FinOps sớm, trước khi gặp những hóa đơn cloud lớn. Hãy bắt đầu hành trình với FinOps Foundation và cuốn *Cloud FinOps* của O'Reilly. Tác giả cũng gợi ý data engineer tham gia vào quá trình cộng đồng xây dựng các thực hành FinOps cho data engineering — trong một lĩnh vực thực hành mới như vậy, còn rất nhiều vùng chưa được vẽ bản đồ.

Với hiểu biết ở mức cao về các nguyên tắc của data architecture tốt, phần tiếp theo của chương đi sâu hơn vào các khái niệm chính cần thiết để thiết kế và xây dựng data architecture tốt.

## Liên kết
- [[#Định nghĩa enterprise architecture của tác giả]] **PREREQUISITE_OF** → [[#Định nghĩa data architecture]] — data architecture thừa hưởng định nghĩa và thuộc tính của EA
- [[#Enterprise architecture: các định nghĩa tham khảo]] **PREREQUISITE_OF** → [[#Định nghĩa enterprise architecture của tác giả]] — định nghĩa riêng rút từ các sợi chỉ chung của TOGAF, Gartner, EABOK
- [[#Data architecture "tốt"]] **DETAILS** → [[#Định nghĩa data architecture]] — làm rõ tiêu chí kiến trúc tốt/tồi theo định nghĩa
- [[#Tổng quan các nguyên tắc]] **DETAILS** → [[#Data architecture "tốt"]] — 9 nguyên tắc cụ thể hóa kiến trúc tốt
- [[#Nguyên tắc 7: Make reversible decisions]] **DETAILS** → [[#Định nghĩa enterprise architecture của tác giả]] — one-way/two-way door, Type 1 decisions
- [[#Nguyên tắc 6: Build loosely coupled systems]] **PREREQUISITE_OF** → [[#Nguyên tắc 7: Make reversible decisions]] — loose coupling trực tiếp tạo điều kiện cho quyết định đảo ngược
- [[#Nguyên tắc 3: Architect for scalability]] **USES** → [[#Nguyên tắc 9: Embrace FinOps]] — scale down để cắt chi phí
- [[#Nguyên tắc 4: Architecture is leadership]] **CONTRASTS_WITH** → [[#Nguyên tắc 1: Chọn common components khôn ngoan]] — chọn common component nhưng không ép one-size-fits-all/command-and-control

## Key Takeaways
- Data architecture = thiết kế hệ thống phục vụ nhu cầu dữ liệu luôn thay đổi, bằng quyết định linh hoạt, đảo ngược được, sau khi cân trade-off.
- Operational architecture nói *cái gì*, technical architecture nói *làm thế nào*.
- Kiến trúc tốt: building block chung, linh hoạt, dễ bảo trì, luôn tiến hóa; kiến trúc tồi: tightly coupled, cứng, quá tập trung, "big ball of mud".
- 9 nguyên tắc: common components, plan for failure (availability, reliability, RTO, RPO), scalability (kể cả scale to zero), leadership qua mentor, always be architecting (baseline → target → sequencing plan), loose coupling (Bezos API Mandate), reversible decisions (two-way door), security (zero-trust, shared responsibility), FinOps (chi phí là một chỉ số vận hành).

## Liên quan
- [[data-architecture-concepts-and-types]] — phần tiếp theo của chương 3: distributed systems/scalability nối trực tiếp nguyên tắc 2-3, coupling, các loại kiến trúc
- [[data-engineering-described]] — chương 1: định nghĩa data engineering cũng thiếu đồng thuận, tương tự data architecture
- [[de-lifecycle-undercurrents]] — các undercurrent (security, data management, DataOps, architecture, orchestration, software engineering) là nền của kiến trúc tốt
- [[choosing-data-technologies]] — chương 4 chi tiết hơn về common components và capex/FinOps

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 3
