---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s142-s176]
updated: 2026-12-02
---

# Khái niệm kiến trúc chính và các loại data architecture

Phần sau của chương 3 trình bày các khái niệm nền khi thiết kế data architecture (domain/service, distributed system, coupling qua tier/monolith/microservice, multitenancy, event-driven, brownfield/greenfield), rồi đi qua các ví dụ và loại kiến trúc phổ biến: data warehouse, data mart, data lake, lakehouse/data platform, modern data stack, Lambda, Kappa, Dataflow model, IoT và data mesh. Cuối chương nói ai tham gia thiết kế data architecture và kết luận chương.

## Domains và services   ^[fundamentals-of-data-engineering#s142-s143]

Nếu theo dõi các xu hướng hiện nay trong ngành dữ liệu, có cảm giác tuần nào cũng xuất hiện loại tool và kiến trúc dữ liệu mới. Giữa vòng xoáy đó, không được quên mục tiêu chính của mọi kiến trúc này: **lấy dữ liệu và biến nó thành thứ hữu ích cho việc tiêu thụ ở downstream**.

Sách mở phần bằng định nghĩa của Eric Evans (*Domain-Driven Design Reference*, 2015): domain là một lĩnh vực tri thức, ảnh hưởng hoặc hoạt động; lĩnh vực mà người dùng áp dụng một chương trình chính là domain của phần mềm đó.

Trước khi đi vào các thành phần của kiến trúc, cần nắm hai thuật ngữ sẽ gặp rất thường xuyên:

- **Domain** là lĩnh vực thực tế (real-world subject area) mà ta đang thiết kế kiến trúc cho nó.
- **Service** là một tập chức năng có mục tiêu hoàn thành một nhiệm vụ. Ví dụ: một service xử lý đơn bán hàng (sales order-processing service) có nhiệm vụ xử lý đơn khi đơn được tạo. Việc duy nhất của nó là xử lý đơn; nó không cung cấp chức năng khác như quản lý tồn kho hay cập nhật user profile.

Một domain có thể chứa nhiều service. Ví dụ domain **sales** có ba service: orders, invoicing và products; mỗi service có những nhiệm vụ riêng hỗ trợ domain sales. Các domain khác cũng có thể **chia sẻ service** (Figure 3-3): domain **accounting** chịu trách nhiệm các chức năng kế toán cơ bản — invoicing, payroll và accounts receivable (AR). Domain accounting dùng chung service invoice với domain sales, vì một lần bán hàng sinh ra một hóa đơn, và bộ phận kế toán phải theo dõi hóa đơn để đảm bảo đã thu được tiền. Sales và accounting mỗi bên sở hữu domain của mình (Figure 3-3: hai domain sales và accounting dùng chung service invoices, mỗi bên sở hữu domain riêng).

Khi nghĩ xem điều gì tạo nên một domain, hãy tập trung vào **domain đại diện cho điều gì trong thực tế rồi làm ngược lại** (work backward). Trong ví dụ trên, domain sales phải phản ánh những gì xảy ra với chức năng bán hàng trong công ty của bạn. Khi thiết kế domain sales, tránh sao chép rập khuôn (cookie-cutter copying and pasting) từ cách công ty khác làm: chức năng sales của công ty bạn nhiều khả năng có những điểm riêng, cần những service cụ thể để vận hành đúng cách mà đội sales kỳ vọng.

Xác định cái gì nên nằm trong domain: khi quyết định domain bao gồm gì và gồm những service nào, lời khuyên tốt nhất đơn giản là **đi nói chuyện với user và stakeholder**, lắng nghe họ nói gì, và xây những service giúp họ làm việc. Tránh cái bẫy kinh điển là **thiết kế kiến trúc trong chân không** (architecting in a vacuum).

## Distributed systems, scalability và thiết kế cho failure   ^[fundamentals-of-data-engineering#s144-s148]

Phần này gắn với nguyên tắc thứ hai và thứ ba của kiến trúc data engineering đã bàn trước đó: **plan for failure** và **architect for scalability**. Data engineer quan tâm tới bốn đặc tính liên quan chặt với nhau của hệ thống dữ liệu (availability và reliability đã được nhắc trước, nhắc lại ở đây cho đủ):

| Đặc tính | Nghĩa |
| --- | --- |
| **Scalability** | Tăng capacity để cải thiện hiệu năng, đáp ứng nhu cầu (tốc độ query cao, data set lớn) |
| **Elasticity** | Scalable system scale động; elastic cao thì tự scale lên/xuống theo workload; scale down tiết kiệm tiền trên cloud; có hệ thống scale to zero khi idle |
| **Availability** | % thời gian service/component hoạt động được |
| **Reliability** | Xác suất đạt chuẩn đã định khi thực hiện chức năng trong một khoảng thời gian (xem thêm trang của PagerDuty) |

Diễn giải từng đặc tính:

- **Scalability** cho phép tăng capacity của hệ thống để cải thiện hiệu năng và đáp ứng nhu cầu — ví dụ scale một hệ thống để chịu được tốc độ query cao hoặc xử lý một data set khổng lồ.
- **Elasticity** là khả năng một hệ thống scalable scale **động**; hệ thống elastic cao có thể tự động scale lên và xuống theo workload hiện tại. Scale up rất quan trọng khi nhu cầu tăng, còn scale down giúp tiết kiệm tiền trong môi trường cloud. Hệ thống hiện đại đôi khi **scale to zero**, tức tự tắt khi idle.
- **Availability** là tỷ lệ phần trăm thời gian một IT service hay component ở trạng thái vận hành được.
- **Reliability** là xác suất hệ thống đạt các chuẩn đã định khi thực hiện chức năng dự kiến trong một khoảng thời gian xác định. Sách gợi ý trang "Why Are Availability and Reliability Crucial?" của PagerDuty để xem định nghĩa và bối cảnh về availability và reliability.

**Các đặc tính liên quan thế nào?** Nếu hệ thống không đạt yêu cầu hiệu năng trong một khoảng thời gian, nó có thể trở nên không phản hồi — vậy **reliability thấp có thể dẫn tới availability thấp**. Ngược lại, scale động giúp đảm bảo hiệu năng đủ mà không cần engineer can thiệp tay — **elasticity cải thiện reliability**.

Scalability có thể đạt bằng nhiều cách. Với service và domain của bạn, có phải một máy xử lý mọi thứ? Một máy có thể **scale theo chiều dọc (vertical)**: tăng tài nguyên (CPU, disk, memory, I/O). Nhưng tài nguyên của một máy có **giới hạn cứng**. Thêm nữa, nếu máy này chết thì sao? Cho đủ thời gian, một số component rồi sẽ hỏng. Kế hoạch backup và failover của bạn là gì? Một máy đơn nói chung không thể cung cấp high availability và reliability.

Ta dùng **distributed system** để có capacity scale tổng thể cao hơn, cùng availability và reliability cao hơn. **Horizontal scaling** cho phép thêm máy để đáp ứng tải và yêu cầu tài nguyên (Figure 3-4: một hệ phân tán ngang đơn giản dùng kiến trúc leader-follower, một leader node và ba worker node). Các hệ scale ngang phổ biến có một **leader node** đóng vai trò điểm liên lạc chính cho việc khởi tạo, theo dõi tiến độ và hoàn tất workload. Khi một workload bắt đầu, leader node phân task cho các worker node trong hệ; worker hoàn thành task và trả kết quả về leader. Kiến trúc phân tán hiện đại điển hình còn tích hợp **redundancy**: dữ liệu được replicate để nếu một máy chết, các máy khác có thể tiếp tục từ chỗ server bị mất dừng lại; cluster có thể thêm máy để khôi phục capacity.

Distributed system có mặt khắp nơi trong các công nghệ dữ liệu bạn sẽ dùng trong kiến trúc. Gần như mọi cloud data warehouse và hệ object storage đều có một dạng phân tán bên dưới. Chi tiết quản lý hệ phân tán thường được trừu tượng hóa, cho phép bạn tập trung vào kiến trúc cấp cao thay vì "ống nước" cấp thấp. Tuy vậy, tác giả rất khuyên học thêm về distributed system, vì các chi tiết này cực kỳ hữu ích để hiểu và cải thiện hiệu năng pipeline; *Designing Data-Intensive Applications* của Martin Kleppmann (O'Reilly) là tài liệu xuất sắc.

## Tight vs loose coupling   ^[fundamentals-of-data-engineering#s149]

Khi thiết kế một data architecture, bạn chọn mức độ phụ thuộc lẫn nhau muốn đưa vào giữa các domain, service và resource. Ở một đầu của phổ, bạn có thể chọn phụ thuộc và workflow **cực kỳ tập trung**: mọi phần của một domain và service đều phụ thuộc sống còn vào mọi domain và service khác. Pattern này gọi là **tightly coupled**.

Ở đầu kia của phổ là các domain và service **phi tập trung**, không phụ thuộc chặt vào nhau — pattern gọi là **loose coupling**. Trong kịch bản loosely coupled, các team phi tập trung rất dễ xây những hệ thống mà dữ liệu không dùng được bởi các team ngang hàng. Vì vậy phải gán **chuẩn chung, ownership, trách nhiệm (responsibility) và accountability** cho các team sở hữu domain và service tương ứng. Thiết kế data architecture "tốt" dựa vào trade-off giữa tight và loose coupling của domain và service.

Nhiều ý tưởng trong phần này bắt nguồn từ software development. Sách cố giữ bối cảnh, ý định và tinh thần gốc của các ý tưởng lớn này — giữ chúng trung lập với dữ liệu (agnostic of data) — rồi sau đó mới giải thích những khác biệt cần biết khi áp các khái niệm này riêng cho dữ liệu.

## Architecture tiers   ^[fundamentals-of-data-engineering#s150]

Khi phát triển kiến trúc, nên biết về **architecture tier**. Kiến trúc của bạn có các tầng — data, application, business logic, presentation, v.v. — và bạn cần biết cách decouple các tầng này. Vì coupling chặt giữa các phương thức (modality) bộc lộ những điểm yếu hiển nhiên, hãy lưu ý cách cấu trúc các tầng để đạt reliability và flexibility tối đa. Sách xét single-tier và multitier.

| | Single-tier | Multitier (n-tier) |
| --- | --- | --- |
| Cấu trúc | Database và application tightly coupled trên một server (laptop hoặc một VM) (Figure 3-5) | Các tầng tách riêng, phân cấp từ dưới lên: tầng trên phụ thuộc tầng dưới, không ngược lại; tách data khỏi app, app khỏi presentation |
| Ưu | Đơn giản, tốt cho prototype/dev/test local | Separation of concerns; mỗi tier tự chọn công nghệ |
| Nhược | Server/DB/app hỏng là cả kiến trúc hỏng; kể cả có failover replica, chạy analytics query trên database production có thể làm app sập; data và logic tranh tài nguyên (disk, CPU, memory) | Phải tính cách tách layer và chia tài nguyên |

**Single tier.** Trong single-tier architecture, database và application tightly coupled, nằm trên một server duy nhất (Figure 3-5: single-tier architecture). Server này có thể là laptop của bạn hoặc một virtual machine (VM) trên cloud. Bản chất coupling chặt nghĩa là nếu server, database hoặc application hỏng thì **cả kiến trúc hỏng**. Single-tier tốt cho prototyping và development, nhưng không được khuyên dùng cho production vì rủi ro hỏng hóc hiển nhiên.

Kể cả khi single-tier có redundancy (ví dụ một failover replica), nó vẫn có những giới hạn đáng kể theo cách khác. Chẳng hạn, chạy analytics query trên database của ứng dụng production thường là không thực tế (và không nên): làm vậy có nguy cơ làm database quá tải và khiến ứng dụng không còn khả dụng. Single-tier ổn để test hệ thống trên máy local nhưng không nên dùng cho production.

**Multitier.** Thách thức của single-tier coupling chặt được giải bằng cách **decouple data và application**. Kiến trúc **multitier** (còn gọi là **n-tier**) gồm các tầng tách riêng: data, application, business logic, presentation, v.v. Các tầng này đi từ dưới lên và phân cấp: tầng dưới không nhất thiết phụ thuộc tầng trên, còn tầng trên phụ thuộc tầng dưới. Ý tưởng là tách data khỏi application, và application khỏi presentation.

Một kiến trúc multitier phổ biến là **three-tier architecture**, một thiết kế client-server được dùng rộng rãi, gồm ba tier: data, application logic và presentation (Figure 3-6: a three-tier architecture). Mỗi tier cô lập với tier khác, cho phép separation of concerns. Với three-tier, bạn được tự do dùng công nghệ mình thích trong từng tier mà không bị bó buộc theo hướng monolithic.

Tác giả đã thấy nhiều single-tier architecture chạy production. Single-tier đơn giản nhưng có giới hạn nghiêm trọng. Đến một lúc, tổ chức hoặc ứng dụng sẽ vượt quá cách sắp xếp này; nó **chạy tốt cho đến khi không còn tốt** (it works well until it doesn't). Ví dụ, trong single-tier, tầng data và logic chia sẻ và tranh giành tài nguyên (disk, CPU, memory) theo những cách mà multitier đơn giản là tránh được — tài nguyên được trải ra trên các tier. Data engineer nên dùng tier để đánh giá kiến trúc phân tầng của mình và cách xử lý phụ thuộc. Một lần nữa: **bắt đầu đơn giản và dự trù tiến hóa thêm tier** khi kiến trúc phức tạp hơn.

Trong kiến trúc multitier, khi làm việc với distributed system, cần cân nhắc cách tách các layer và cách chia sẻ tài nguyên trong layer. Distributed system chạy ngầm bên dưới nhiều công nghệ bạn sẽ gặp khắp data engineering lifecycle. Trước hết, nghĩ xem bạn có chấp nhận resource contention giữa các node không:

- Nếu không, dùng **shared-nothing architecture**: mỗi request do một node xử lý, nghĩa là các node khác không chia sẻ tài nguyên như memory, disk hay CPU với node này hay với nhau. Dữ liệu và tài nguyên được cô lập theo node.
- Hoặc, nhiều node có thể xử lý nhiều request và chia sẻ tài nguyên, nhưng chịu rủi ro resource contention.
- Một cân nhắc khác là các node có nên dùng chung cùng disk và memory mà mọi node truy cập được không. Đó là **shared disk architecture**, phổ biến khi bạn muốn có tài nguyên dùng chung phòng khi một node ngẫu nhiên hỏng.

## Monolith và microservices   ^[fundamentals-of-data-engineering#s151-s152]

**Monolith.** Khái niệm chung về monolith là gom càng nhiều càng tốt dưới một mái nhà; ở phiên bản cực đoan nhất, monolith là **một codebase duy nhất chạy trên một máy duy nhất**, cung cấp cả application logic lẫn user interface.

Coupling trong monolith có thể nhìn theo hai cách:

- **Technical coupling**: nói về các architectural tier.
- **Domain coupling**: nói về cách các domain gắn với nhau.

Một monolith có mức coupling khác nhau giữa công nghệ và domain. Bạn có thể có một ứng dụng với các layer được decouple trong kiến trúc multitier nhưng vẫn chia sẻ nhiều domain; hoặc có một single-tier architecture chỉ phục vụ một domain.

Coupling chặt của monolith hàm ý **thiếu modularity** giữa các component. Thay thế hay nâng cấp component trong monolith thường là bài tập **đổi nỗi đau này lấy nỗi đau khác**. Vì coupling chặt, việc tái dùng component trong kiến trúc là khó hoặc không thể. Khi đánh giá cách cải thiện một kiến trúc monolithic, đó thường là trò **whack-a-mole**: cải thiện một component, thường phải trả giá bằng những hậu quả không lường trước ở các vùng khác của monolith.

Các team dữ liệu thường bỏ qua việc giải quyết độ phức tạp ngày càng tăng của monolith, để nó thoái hóa thành một **"big ball of mud"**. Chương 4 bàn rộng hơn, so sánh monolith với các công nghệ phân tán, và nói về **distributed monolith** — một dạng lai kỳ lạ xuất hiện khi engineer xây hệ thống phân tán nhưng coupling chặt quá mức.

**Microservices.** So với các thuộc tính của monolith — service đan xen nhau, tập trung hóa và coupling chặt giữa các service — microservices là **thái cực ngược lại**. Kiến trúc microservices gồm các service tách rời, phi tập trung và loosely coupled. Mỗi service có một chức năng cụ thể và được decouple khỏi các service khác hoạt động trong domain của nó. Nếu một service tạm thời sập, nó không ảnh hưởng tới khả năng tiếp tục hoạt động của các service khác.

Một câu hỏi hay gặp là làm sao chuyển monolith thành nhiều microservice (Figure 3-7: một kiến trúc cực kỳ monolithic chạy mọi chức năng trong một codebase duy nhất, có thể đặt chung database trên cùng host server). Điều này hoàn toàn tùy vào monolith phức tạp tới đâu và tốn bao nhiêu công để bắt đầu tách service ra. Hoàn toàn có thể là monolith **không tách được**; khi đó bạn nên bắt đầu tạo một **kiến trúc song song mới** có các service được decouple theo cách thân thiện với microservices. Tác giả không đề nghị refactor toàn bộ mà là **tách dần từng service** ra. Monolith không xuất hiện sau một đêm, và nó là vấn đề tổ chức không kém vấn đề công nghệ. Nếu định tách monolith, phải có được sự ủng hộ (buy-in) của các stakeholder của monolith đó.

Muốn tìm hiểu thêm về tách monolith, sách gợi ý cuốn hướng dẫn thực dụng, xuất sắc *Software Architecture: The Hard Parts* của Neal Ford và cộng sự (O'Reilly).

## Coupling trong data architecture   ^[fundamentals-of-data-engineering#s153]

Như đã nói đầu phần, khái niệm tight và loose coupling bắt nguồn từ software development, một số khái niệm đã có từ **hơn 20 năm**. Dù thực hành kiến trúc trong mảng dữ liệu đang tiếp nhận các thực hành từ software development, vẫn rất thường gặp data architecture **rất monolithic, coupling chặt**. Một phần là do bản chất của các công nghệ dữ liệu hiện có và cách chúng tích hợp với nhau.

Ví dụ: data pipeline có thể tiêu thụ dữ liệu từ nhiều nguồn được ingest vào một **central data warehouse**. Central data warehouse vốn dĩ monolithic. Một bước tiến về phía tương đương microservices với data warehouse là decouple workflow bằng các **data pipeline theo domain** nối vào các **data warehouse theo domain** tương ứng. Ví dụ, sales data pipeline nối vào data warehouse riêng của sales; domain inventory và product theo pattern tương tự.

Thay vì giáo điều rao giảng microservices hơn monolith (cùng các tranh luận khác), tác giả khuyên **thực dụng dùng loose coupling như một lý tưởng**, đồng thời nhận thức trạng thái và giới hạn của các công nghệ dữ liệu bạn đang dùng trong data architecture. Hãy đưa vào các lựa chọn công nghệ **đảo ngược được** (reversible), cho phép modularity và loose coupling bất cứ khi nào có thể.

Như Figure 3-7 cho thấy, bạn tách các component của kiến trúc thành các tầng mối quan tâm khác nhau **theo chiều dọc**. Multitier architecture giải quyết thách thức kỹ thuật của việc decouple tài nguyên dùng chung, nhưng **không giải quyết độ phức tạp của việc chia sẻ domain**. Song song với câu hỏi single hay multitier, bạn cũng nên cân nhắc cách tách các domain trong data architecture. Ví dụ, team analyst có thể dựa vào dữ liệu từ sales và inventory. Domain sales và inventory khác nhau và nên được xem là tách biệt.

Có hai cách tiếp cận bài toán này:

- **Centralization**: một team duy nhất chịu trách nhiệm thu thập dữ liệu từ mọi domain và đối soát (reconcile) nó để toàn tổ chức tiêu thụ. Đây là cách phổ biến trong data warehousing truyền thống.
- **Data mesh**: mỗi software team chịu trách nhiệm chuẩn bị dữ liệu của mình để phần còn lại của tổ chức tiêu thụ. Data mesh được bàn kỹ hơn ở cuối chương (xem [[#Data mesh]]).

Lời khuyên của tác giả: monolith **không nhất thiết xấu**, và có thể hợp lý khi bắt đầu bằng một monolith trong một số điều kiện. Đôi khi bạn cần đi nhanh, và bắt đầu bằng monolith đơn giản hơn nhiều. Chỉ cần sẵn sàng tách nó thành các mảnh nhỏ hơn về sau; đừng quá thoải mái với nó.

## Single vs multitenant   ^[fundamentals-of-data-engineering#s154]

Là data engineer, bạn phải ra quyết định về việc chia sẻ hệ thống giữa nhiều team, tổ chức và khách hàng (user access). Theo một nghĩa nào đó, **mọi cloud service đều multitenant**, dù multitenancy diễn ra ở các mức độ chi tiết (grain) khác nhau. Ví dụ, một cloud compute instance thường nằm trên một server dùng chung, nhưng bản thân VM cung cấp một mức cô lập nhất định. Object storage là hệ multitenant, nhưng cloud vendor đảm bảo bảo mật và cô lập miễn là khách hàng cấu hình permission đúng.

Engineer thường phải quyết multitenancy ở **quy mô nhỏ hơn nhiều**. Ví dụ: nhiều phòng ban trong một công ty lớn có dùng chung một data warehouse không? Tổ chức có để dữ liệu của nhiều khách hàng lớn trong cùng một bảng không?

Có hai yếu tố cần cân nhắc trong multitenancy:

- **Performance**: với nhiều tenant lớn trong một hệ cloud, hệ thống có đảm bảo hiệu năng nhất quán cho mọi tenant, hay sẽ có vấn đề **noisy neighbor** — mức dùng cao của một tenant làm giảm hiệu năng của các tenant khác?
- **Security**: dữ liệu của các tenant khác nhau phải được cô lập đúng cách. Khi công ty có nhiều tenant là khách hàng bên ngoài, các tenant này không được biết về nhau, và engineer phải ngăn rò rỉ dữ liệu (data leakage). Chiến lược cô lập dữ liệu khác nhau tùy hệ thống. Chẳng hạn, dùng **bảng multitenant và cô lập dữ liệu qua view** thường hoàn toàn chấp nhận được; tuy nhiên phải chắc chắn các view đó không thể làm lộ dữ liệu. Hãy đọc tài liệu của vendor hoặc project để hiểu chiến lược phù hợp và rủi ro.

## Event-driven architecture   ^[fundamentals-of-data-engineering#s155]

Doanh nghiệp hiếm khi tĩnh. Trong doanh nghiệp thường có chuyện xảy ra, như có khách hàng mới, khách đặt một đơn mới, hay một đơn đặt sản phẩm hoặc dịch vụ. Đây đều là ví dụ của **event**, định nghĩa rộng là **một điều đã xảy ra, thường là sự thay đổi *state* của một thứ gì đó**. Ví dụ, khách hàng tạo một đơn mới, hoặc sau đó khách cập nhật đơn này.

**Event-driven workflow** (Figure 3-8: trong event-driven workflow, một event được tạo ra, được định tuyến rồi được tiêu thụ) bao gồm khả năng tạo, cập nhật và **di chuyển event bất đồng bộ** qua các phần khác nhau của data engineering lifecycle. Workflow này quy về ba vùng chính: **event production, routing và consumption**. Một event phải được tạo ra và định tuyến tới thứ tiêu thụ nó **mà không có phụ thuộc coupling chặt** giữa producer, event router và consumer.

**Event-driven architecture** (Figure 3-9: trong event-driven architecture, event được chuyển giữa các service loosely coupled) đón nhận event-driven workflow và dùng nó để giao tiếp giữa các service. Lợi thế của event-driven architecture là nó **phân tán state của một event qua nhiều service**. Điều này hữu ích nếu một service offline, một node hỏng trong distributed system, hoặc bạn muốn nhiều consumer hay service truy cập cùng các event. Bất cứ khi nào có các service loosely coupled, đó là ứng viên cho event-driven architecture. Nhiều ví dụ mô tả sau trong chương có kết hợp một dạng event-driven architecture. Chương 5 nói thêm về các hệ streaming và messaging hướng event.

## Brownfield và greenfield   ^[fundamentals-of-data-engineering#s156-s158]

Trước khi thiết kế một dự án data architecture, bạn cần biết mình bắt đầu từ trang trắng hay thiết kế lại một kiến trúc có sẵn. Mỗi loại dự án đều đòi hỏi đánh giá trade-off, dù với những cân nhắc và cách tiếp cận khác nhau. Các dự án đại khái rơi vào hai nhóm: brownfield và greenfield.

**Brownfield** — dự án brownfield thường liên quan tới refactor và tổ chức lại một kiến trúc hiện có, và bị ràng buộc bởi các lựa chọn của hiện tại và quá khứ.
- Vì một phần cốt lõi của kiến trúc là **change management**, bạn phải tìm cách vượt qua các giới hạn này và thiết kế một con đường đi tới các mục tiêu kinh doanh và kỹ thuật mới.
- Dự án brownfield đòi hỏi hiểu thấu đáo kiến trúc legacy và sự tương tác giữa các công nghệ cũ và mới. Rất dễ chỉ trích công việc và quyết định của team trước, nhưng tốt hơn nhiều là đào sâu, đặt câu hỏi và hiểu **vì sao** các quyết định đó được đưa ra. Sự thấu cảm (empathy) và bối cảnh giúp rất nhiều trong việc chẩn đoán vấn đề của kiến trúc hiện có, nhận ra cơ hội và nhận diện cạm bẫy.
- Đến một lúc nào đó bạn sẽ phải giới thiệu kiến trúc và công nghệ mới, và deprecate những thứ cũ. Nhiều team lao đầu vào một cuộc **đại tu toàn bộ một lần (all-at-once hay big-bang overhaul)** kiến trúc cũ, thường vừa làm vừa tính chuyện deprecate. Dù phổ biến, tác giả không khuyên cách này vì rủi ro đi kèm và thiếu kế hoạch; con đường này thường dẫn tới thảm họa với nhiều quyết định tốn kém và không đảo ngược được. Việc của bạn là đưa ra quyết định **đảo ngược được, ROI cao**.
- Một lựa chọn phổ biến thay cho viết lại trực tiếp là **strangler pattern** (Martin Fowler, "StranglerFigApplication", 2004): hệ thống mới thay thế dần dần, từng bước các component của kiến trúc legacy, cho tới khi kiến trúc legacy bị thay hoàn toàn. Sức hút của strangler pattern là cách tiếp cận **nhắm mục tiêu và "phẫu thuật"**: deprecate từng mảnh của hệ thống một lúc. Điều này cho phép quyết định linh hoạt, đảo ngược được, đồng thời đánh giá tác động của việc deprecate lên các hệ thống phụ thuộc.
- Lưu ý: deprecate có thể là lời khuyên kiểu **"tháp ngà" (ivory tower)**, không thực tế hoặc không đạt được. Ở một tổ chức lớn, xóa bỏ công nghệ hay kiến trúc legacy có thể là bất khả thi — ai đó, ở đâu đó, vẫn đang dùng các component legacy này. Như ai đó từng nói: "Legacy is a condescending way to describe something that makes money."
- Nếu deprecate được, hãy hiểu rằng có nhiều cách deprecate kiến trúc cũ. Điều then chốt là **chứng minh giá trị trên nền tảng mới** bằng cách tăng dần độ trưởng thành của nó để có bằng chứng thành công, rồi theo một **exit plan** để tắt các hệ thống cũ.

**Greenfield** — ở đầu kia của phổ, dự án greenfield cho phép bạn tiên phong một khởi đầu mới, không bị ràng buộc bởi lịch sử hay legacy của kiến trúc trước. Dự án greenfield thường dễ hơn brownfield, và nhiều data architect và engineer thấy chúng vui hơn. Bạn có cơ hội thử những tool và architectural pattern mới nhất, "ngầu" nhất.
- Cần cảnh giác vài điều trước khi bị cuốn đi. Tác giả thấy các team hào hứng thái quá với **shiny object syndrome**: cảm thấy buộc phải với lấy trào lưu công nghệ mới nhất mà không hiểu nó sẽ tác động thế nào tới giá trị của dự án.
- Cũng có cám dỗ làm **resume-driven development** (Mike Loukides, *O'Reilly Radar*, 2004): chồng chất các công nghệ mới ấn tượng mà không ưu tiên mục tiêu cuối cùng của dự án.
- Luôn **ưu tiên yêu cầu (requirements) hơn việc xây một thứ gì đó hay ho**.

Dù làm brownfield hay greenfield, luôn tập trung vào các nguyên tắc của data architecture "tốt": đánh giá trade-off, ra quyết định linh hoạt và đảo ngược được, và hướng tới ROI dương.

Sau đó sách chuyển sang các ví dụ và loại kiến trúc: có loại đã tồn tại hàng chục năm (data warehouse), có loại hoàn toàn mới (data lakehouse), và có loại đến rồi đi nhanh nhưng vẫn ảnh hưởng tới các pattern kiến trúc hiện nay (Lambda architecture).

## Data warehouse   ^[fundamentals-of-data-engineering#s159-s160]

Vì data architecture là một lĩnh vực trừu tượng, lập luận qua ví dụ sẽ có ích. Phần ví dụ này phác họa các ví dụ và loại data architecture nổi bật, phổ biến hiện nay. Tập ví dụ này hoàn toàn không đầy đủ; mục đích là cho người đọc tiếp xúc với một số pattern data architecture phổ biến nhất và khơi gợi tư duy về sự linh hoạt và phân tích trade-off cần có khi thiết kế một kiến trúc tốt cho use case của mình.

**Data warehouse** là một **hub dữ liệu trung tâm dùng cho báo cáo và phân tích**. Dữ liệu trong data warehouse thường được format và cấu trúc cao cho các use case analytics. Đây là một trong những data architecture lâu đời và vững chắc nhất.

Năm **1989**, **Bill Inmon** khởi xướng khái niệm data warehouse, mô tả nó là "a subject-oriented, integrated, nonvolatile, and time-variant collection of data in support of management's decisions" — một tập dữ liệu hướng chủ đề, tích hợp, không biến đổi và theo thời gian, hỗ trợ ra quyết định quản lý (H. W. Inmon, *Building the Data Warehouse*, Wiley 2005). Dù khía cạnh kỹ thuật của data warehouse đã tiến hóa rất nhiều, tác giả cho rằng định nghĩa gốc này vẫn giữ nguyên giá trị.

Trước đây, data warehouse được dùng rộng rãi ở các doanh nghiệp có **ngân sách lớn (thường hàng triệu USD)** để mua hệ thống dữ liệu và trả lương cho các team nội bộ hỗ trợ, duy trì data warehouse liên tục — tốn kém và tốn nhân lực. Từ đó, mô hình **scalable, pay-as-you-go** khiến cloud data warehouse tiếp cận được cả với công ty rất nhỏ. Vì nhà cung cấp bên thứ ba quản lý hạ tầng data warehouse, công ty có thể làm nhiều hơn với ít người hơn, kể cả khi độ phức tạp dữ liệu tăng lên.

Có hai loại data warehouse architecture:

- **Organizational data warehouse architecture**: tổ chức dữ liệu gắn với các cấu trúc team và quy trình kinh doanh nhất định.
- **Technical data warehouse architecture**: phản ánh bản chất kỹ thuật của data warehouse, như **MPP**.

Một công ty có thể có data warehouse mà không có hệ MPP, hoặc chạy hệ MPP mà không tổ chức thành data warehouse. Tuy vậy, kiến trúc kỹ thuật và kiến trúc tổ chức đã tồn tại trong một vòng tuần hoàn tích cực (virtuous cycle) và thường được đồng nhất với nhau.

Organizational data warehouse architecture có hai đặc điểm chính:

1. **Tách online analytical processing (OLAP) khỏi database production (online transaction processing)**. Sự tách biệt này then chốt khi doanh nghiệp lớn lên: chuyển dữ liệu sang một hệ vật lý riêng giúp đẩy tải ra khỏi hệ production và cải thiện hiệu năng analytics.
2. **Tập trung và tổ chức dữ liệu**. Truyền thống, data warehouse kéo dữ liệu từ các hệ ứng dụng bằng **ETL**:
   - pha **extract** kéo dữ liệu từ source system;
   - pha **transform** làm sạch và chuẩn hóa dữ liệu, tổ chức và áp business logic ở dạng mô hình hóa cao (Chương 8 bàn transformation và data model);
   - pha **load** đẩy dữ liệu vào hệ database đích của data warehouse. Dữ liệu được load vào nhiều **data mart** phục vụ nhu cầu phân tích của từng mảng kinh doanh và phòng ban cụ thể.

   Figure 3-10 (basic data warehouse with ETL) cho thấy workflow chung. Data warehouse và ETL đi cùng với những cấu trúc kinh doanh cụ thể, gồm các team **DBA** và **ETL developer** thực hiện định hướng của lãnh đạo doanh nghiệp, để đảm bảo dữ liệu cho báo cáo và analytics tương ứng với quy trình kinh doanh.

Về technical data warehouse architecture: các hệ **MPP đầu tiên cuối thập niên 1970** trở nên phổ biến trong **thập niên 1980**. MPP hỗ trợ về cơ bản cùng SQL semantics như database ứng dụng quan hệ, nhưng được tối ưu để **scan song song lượng dữ liệu khổng lồ**, nhờ đó cho phép aggregation và tính toán thống kê hiệu năng cao. Những năm gần đây, hệ MPP ngày càng chuyển từ kiến trúc **row-based sang columnar** để hỗ trợ dữ liệu và query lớn hơn nữa, đặc biệt trong cloud data warehouse. MPP không thể thiếu để chạy query hiệu năng cao cho doanh nghiệp lớn khi dữ liệu và nhu cầu báo cáo tăng.

Một biến thể của ETL là **ELT**. Với ELT data warehouse architecture, dữ liệu được chuyển gần như trực tiếp từ hệ production vào một **staging area** trong data warehouse; "staging" ở đây nghĩa là dữ liệu ở dạng raw. Thay vì dùng một hệ bên ngoài, transformation được xử lý ngay trong data warehouse. Ý định là tận dụng sức mạnh tính toán khổng lồ của cloud data warehouse và các tool xử lý dữ liệu. Dữ liệu được xử lý theo batch, và output đã transform được ghi vào table và view cho analytics. Figure 3-11 (ELT — extract, load, and transform) cho thấy quy trình chung. ELT cũng phổ biến trong bố trí streaming: event được stream từ một quy trình **CDC**, lưu trong staging area, rồi sau đó được transform trong data warehouse.

Một phiên bản thứ hai của ELT được phổ biến trong giai đoạn big data phát triển ở hệ sinh thái Hadoop: **transform-on-read ELT**, được bàn ở phần Data lake (xem [[#Data lake]]).

## Cloud data warehouse   ^[fundamentals-of-data-engineering#s161]

**Cloud data warehouse** là một bước tiến hóa đáng kể so với kiến trúc data warehouse on-premises, và vì thế đã dẫn tới thay đổi đáng kể trong organizational architecture.

- **Amazon Redshift** khởi đầu cuộc cách mạng cloud data warehouse. Thay vì phải định cỡ một hệ MPP cho vài năm tới và ký một hợp đồng hàng triệu USD để mua hệ thống, các công ty có lựa chọn dựng một Redshift cluster theo nhu cầu (on demand), scale nó dần theo thời gian khi dữ liệu và nhu cầu analytics tăng. Họ thậm chí có thể dựng Redshift cluster mới theo nhu cầu để phục vụ các workload cụ thể và nhanh chóng xóa cluster khi không còn cần.
- **Google BigQuery, Snowflake** và các đối thủ khác phổ biến hóa ý tưởng **tách compute khỏi storage**. Trong kiến trúc này, dữ liệu nằm trong object storage, cho phép lưu trữ gần như vô hạn. Điều này cũng cho người dùng lựa chọn dựng sức mạnh tính toán theo nhu cầu, cung cấp năng lực big data ad hoc mà không phải gánh chi phí dài hạn của hàng nghìn node.
- Cloud data warehouse mở rộng năng lực của hệ MPP để bao phủ nhiều use case big data mà cách đây không lâu còn cần tới một Hadoop cluster. Chúng có thể dễ dàng xử lý **petabyte dữ liệu trong một query**. Chúng thường hỗ trợ cấu trúc dữ liệu cho phép lưu **hàng chục MB text raw mỗi row**, hoặc các tài liệu JSON cực kỳ phong phú và phức tạp. Khi cloud data warehouse (và data lake) trưởng thành, **ranh giới giữa data warehouse và data lake sẽ tiếp tục mờ đi**.
- Tác động của các năng lực mới mà cloud data warehouse mang lại lớn tới mức có thể cân nhắc **bỏ hẳn thuật ngữ *data warehouse***. Thay vào đó, các service này đang tiến hóa thành một **data platform** mới với năng lực rộng hơn nhiều so với những gì một hệ MPP truyền thống cung cấp.

## Data marts   ^[fundamentals-of-data-engineering#s162]

**Data mart** là một tập con tinh chỉnh hơn của warehouse, được thiết kế để phục vụ analytics và báo cáo, tập trung vào **một tổ chức con, một phòng ban hoặc một mảng kinh doanh**; mỗi phòng ban có data mart riêng, đặc thù theo nhu cầu của mình. Điều này trái với data warehouse đầy đủ, vốn phục vụ toàn bộ tổ chức hay doanh nghiệp.

Data mart tồn tại vì hai lý do:

1. Data mart giúp dữ liệu **dễ truy cập hơn** cho analyst và report developer.
2. Data mart cung cấp **thêm một giai đoạn transformation** ngoài những gì pipeline ETL hoặc ELT ban đầu làm. Điều này có thể cải thiện đáng kể hiệu năng nếu báo cáo hay analytics query cần join và aggregation phức tạp, nhất là khi dữ liệu raw lớn. Các quy trình transform có thể populate data mart bằng dữ liệu **đã join và aggregate** để cải thiện hiệu năng cho live query.

Figure 3-12 (ETL or ELT plus data marts) cho thấy workflow chung. Data mart và việc mô hình hóa dữ liệu cho data mart được bàn ở Chương 8.

## Data lake   ^[fundamentals-of-data-engineering#s163]

Một trong những kiến trúc phổ biến nhất xuất hiện trong thời big data là **data lake**. Thay vì áp những giới hạn cấu trúc chặt lên dữ liệu, sao không đơn giản đổ mọi dữ liệu — structured và unstructured — vào một nơi trung tâm? Data lake hứa hẹn là một lực lượng **"dân chủ hóa"**, giải phóng doanh nghiệp để uống từ một dòng suối dữ liệu vô tận. Data lake thế hệ đầu, **"data lake 1.0"**, có những đóng góp vững chắc nhưng nói chung **không giữ được lời hứa**.

Data lake 1.0 bắt đầu với **HDFS**. Khi cloud trở nên phổ biến, các data lake này chuyển sang **cloud object storage**, với chi phí lưu trữ cực rẻ và capacity gần như vô hạn. Thay vì dựa vào một data warehouse monolithic nơi storage và compute coupling chặt, data lake cho phép lưu một lượng khổng lồ dữ liệu ở mọi kích cỡ và loại. Khi cần query hay transform dữ liệu này, bạn có sức mạnh tính toán gần như vô hạn bằng cách dựng cluster on demand, và có thể chọn công nghệ xử lý dữ liệu yêu thích cho việc trước mắt — **MapReduce, Spark, Ray, Presto, Hive**, v.v.

Dù hứa hẹn và được thổi phồng, data lake 1.0 có những thiếu sót nghiêm trọng:

- **Thành bãi rác**: data lake trở thành nơi đổ bỏ; các thuật ngữ như **data swamp**, **dark data** và **WORN** ra đời khi những dự án dữ liệu từng đầy hứa hẹn thất bại. Dữ liệu phình tới kích thước không quản lý nổi, với rất ít công cụ schema management, data cataloging và discovery.
- **Gần như write-only**: khái niệm data lake gốc về bản chất là write-only, gây đau đầu lớn khi các quy định như **GDPR** ra đời, đòi hỏi xóa có mục tiêu bản ghi của người dùng.
- **Xử lý dữ liệu khó**: những transformation khá tầm thường như join lại là một cơn đau đầu khi phải code thành job MapReduce. Các framework sau như **Pig** và **Hive** phần nào cải thiện việc xử lý dữ liệu nhưng làm được rất ít cho các vấn đề cơ bản của data management. Các thao tác **DML** đơn giản phổ biến trong SQL — xóa hay update row — rất khó hiện thực, thường phải tạo các bảng hoàn toàn mới. Trong khi big data engineer tỏ ra coi thường đồng nghiệp làm data warehousing, phe sau có thể chỉ ra rằng data warehouse cung cấp sẵn năng lực data management cơ bản, và SQL là công cụ hiệu quả để viết query và transformation phức tạp, hiệu năng cao.
- **Không rẻ như hứa**: data lake 1.0 cũng không giữ được một lời hứa cốt lõi khác của phong trào big data. Phần mềm open source trong hệ sinh thái Apache được quảng bá là cách tránh các hợp đồng hàng triệu USD cho hệ MPP proprietary; phần cứng phổ thông, giá rẻ sẽ thay các giải pháp riêng của vendor. Trên thực tế, chi phí big data **phình to** vì độ phức tạp của việc quản lý Hadoop cluster buộc công ty thuê những đội engineer lớn với lương cao. Các công ty thường chọn mua phiên bản Hadoop có license, được tùy biến từ vendor để tránh "dây điện hở và cạnh sắc" của codebase Apache thô, và để có bộ tool hỗ trợ giúp Hadoop thân thiện hơn. Kể cả các công ty tránh quản lý Hadoop cluster bằng cách dùng cloud storage vẫn phải chi lớn cho nhân lực viết job MapReduce.

Cần cẩn thận để không đánh giá thấp tiện ích và sức mạnh của data lake thế hệ đầu. Nhiều tổ chức tìm thấy giá trị đáng kể trong data lake — đặc biệt là các công ty công nghệ khổng lồ ở Silicon Valley, tập trung nặng vào dữ liệu như **Netflix** và **Facebook**. Các công ty này có nguồn lực để xây dựng thực hành dữ liệu thành công và tạo các tool, cải tiến tùy biến dựa trên Hadoop. Nhưng với nhiều tổ chức, data lake biến thành một **"superfund site"** nội bộ của lãng phí, thất vọng và chi phí leo thang.

## Convergence, data lakehouse và data platform   ^[fundamentals-of-data-engineering#s164]

Đáp lại các giới hạn của data lake thế hệ đầu, nhiều bên đã tìm cách nâng cấp khái niệm này để hiện thực đầy đủ lời hứa của nó (next-generation data lakes).

- Ví dụ, **Databricks** đưa ra khái niệm **data lakehouse**. Lakehouse kết hợp các control, data management và cấu trúc dữ liệu có trong data warehouse, trong khi vẫn lưu dữ liệu trong object storage và hỗ trợ nhiều query engine và transformation engine. Đặc biệt, data lakehouse hỗ trợ **ACID transactions** (atomicity, consistency, isolation, durability) — một bước rời xa lớn so với data lake gốc, nơi bạn chỉ đổ dữ liệu vào và không bao giờ update hay delete. Thuật ngữ *data lakehouse* gợi ý sự **hội tụ** giữa data lake và data warehouse.
- Theo chiều ngược lại, technical architecture của cloud data warehouse đã tiến hóa để **rất giống kiến trúc data lake**: cloud data warehouse tách compute khỏi storage, hỗ trợ query quy mô petabyte, lưu nhiều loại dữ liệu unstructured và object semistructured, và tích hợp với các công nghệ xử lý nâng cao như **Spark** hay **Beam**.

Tác giả tin rằng **xu hướng hội tụ sẽ chỉ tiếp tục**. Data lake và data warehouse vẫn sẽ tồn tại như các kiến trúc khác nhau, nhưng trong thực tế năng lực của chúng sẽ hội tụ tới mức ít người dùng nhận ra ranh giới giữa chúng trong công việc hằng ngày. Hiện đã có nhiều vendor cung cấp **data platform** kết hợp năng lực data lake và data warehouse. Theo góc nhìn của tác giả, **AWS, Azure, Google Cloud, Snowflake và Databricks** là các class leader, mỗi bên cung cấp một chòm tool tích hợp chặt để làm việc với dữ liệu, trải từ quan hệ (relational) tới hoàn toàn unstructured. Thay vì phải chọn giữa kiến trúc data lake hay data warehouse, data engineer tương lai sẽ có lựa chọn một data platform hội tụ dựa trên nhiều yếu tố, gồm **vendor, hệ sinh thái và mức độ mở** tương đối.

## Modern data stack   ^[fundamentals-of-data-engineering#s165]

**Modern data stack** (Figure 3-13: basic components of the modern data stack) hiện là một kiến trúc analytics thời thượng, làm nổi bật kiểu trừu tượng hóa mà tác giả kỳ vọng được dùng rộng rãi hơn trong vài năm tới.

- Trong khi các data stack trước đây dựa vào bộ tool **monolithic, đắt tiền**, mục tiêu chính của modern data stack là dùng các component **cloud-based, plug-and-play, dễ dùng, off-the-shelf** để tạo một data architecture **modular và tiết kiệm chi phí**.
- Các component gồm: data pipeline, storage, transformation, data management/governance, monitoring, visualization và exploration.
- Lĩnh vực này vẫn đang biến động, các tool cụ thể thay đổi và tiến hóa nhanh, nhưng mục tiêu cốt lõi sẽ giữ nguyên: **giảm độ phức tạp và tăng modular hóa**. Khái niệm modern data stack ăn khớp tốt với ý tưởng data platform hội tụ ở phần trước.

Các kết quả chính của modern data stack là **self-service** (analytics và pipeline), **agile data management**, và dùng **tool open source hoặc tool proprietary đơn giản với cấu trúc giá rõ ràng**. **Cộng đồng** cũng là một khía cạnh trung tâm: khác với sản phẩm trước đây có release và roadmap phần lớn bị giấu khỏi người dùng, các project và công ty trong mảng modern data stack thường có nền tảng người dùng mạnh và cộng đồng tích cực, tham gia phát triển bằng cách dùng sản phẩm sớm, đề xuất tính năng và gửi pull request để cải thiện code.

Bất kể "modern" sẽ đi về đâu (tác giả chia sẻ ý tưởng ở Chương 11), tác giả cho rằng khái niệm cốt lõi — **modularity kiểu plug-and-play với giá và cách triển khai dễ hiểu** — là con đường của tương lai. Đặc biệt trong **analytics engineering**, modern data stack đang và sẽ tiếp tục là lựa chọn data architecture mặc định. Xuyên suốt sách, kiến trúc được tham chiếu chứa các mảnh của modern data stack, như các component modular cloud-based và plug-and-play.

## Lambda architecture   ^[fundamentals-of-data-engineering#s166]

Trong "ngày xưa" (đầu đến giữa thập niên 2010), việc làm với dữ liệu streaming bùng nổ nhờ sự xuất hiện của **Kafka** như một message queue scale rất cao, cùng các framework như **Apache Storm** và **Samza** cho streaming/real-time analytics. Các công nghệ này cho phép công ty thực hiện những loại analytics và modeling mới trên lượng lớn dữ liệu, user aggregation và ranking, và product recommendation. Data engineer cần tìm cách **dung hòa dữ liệu batch và streaming vào một kiến trúc duy nhất**. Lambda architecture là một trong những phản hồi phổ biến sớm cho bài toán này.

Trong **Lambda architecture** (Figure 3-14: Lambda architecture), có các hệ thống hoạt động **độc lập** với nhau — batch, streaming và serving:

- Source system lý tưởng là **immutable và append-only**, gửi dữ liệu tới hai đích để xử lý: stream và batch.
- Xử lý in-stream nhằm phục vụ dữ liệu với **latency thấp nhất có thể** trong một tầng **"speed"**, thường là một **NoSQL database**.
- Trong **batch layer**, dữ liệu được xử lý và transform trong một hệ như data warehouse, tạo ra các view **precomputed và aggregated** của dữ liệu.
- **Serving layer** cung cấp một view kết hợp bằng cách aggregate kết quả query từ hai tầng.

Lambda architecture có những thách thức và chỉ trích riêng. Quản lý nhiều hệ thống với các codebase khác nhau **khó đúng như nghe**, tạo ra hệ thống dễ lỗi, với code và dữ liệu cực kỳ khó đối soát.

Sách nhắc tới Lambda architecture vì nó vẫn được chú ý và phổ biến trong kết quả công cụ tìm kiếm về data architecture. Lambda **không phải khuyến nghị đầu tiên** của tác giả nếu bạn đang cố kết hợp dữ liệu streaming và batch cho analytics — công nghệ và thực hành đã tiến lên. Phần tiếp theo xét một phản ứng với Lambda: Kappa architecture.

## Kappa architecture   ^[fundamentals-of-data-engineering#s167]

Để đáp lại những thiếu sót của Lambda architecture, **Jay Kreps** đề xuất một phương án thay thế gọi là **Kappa architecture** (Figure 3-15: Kappa architecture; bài gốc "Questioning the Lambda Architecture", *O'Reilly Radar*, 2/7/2014). Luận điểm trung tâm: sao không dùng một **stream-processing platform làm xương sống cho mọi khâu xử lý dữ liệu** — ingestion, storage và serving? Điều này tạo điều kiện cho một kiến trúc **event-based thật sự**. Xử lý real-time và batch có thể áp liền mạch lên cùng dữ liệu bằng cách đọc trực tiếp live event stream, và **replay** những khối dữ liệu lớn để xử lý batch.

Dù bài viết gốc về Kappa architecture ra đời năm **2014**, tác giả chưa thấy nó được áp dụng rộng rãi. Có thể có vài lý do:

1. Streaming bản thân nó vẫn còn khá **"bí ẩn"** với nhiều công ty; nói thì dễ nhưng thực hiện khó hơn dự kiến.
2. Kappa architecture hóa ra **phức tạp và đắt** trong thực tế. Dù một số hệ streaming có thể scale tới khối lượng dữ liệu khổng lồ, chúng phức tạp và đắt; còn batch storage và processing vẫn **hiệu quả và tiết kiệm chi phí hơn nhiều** cho các dataset lịch sử khổng lồ.

## Dataflow model và unified batch/streaming   ^[fundamentals-of-data-engineering#s168]

Cả Lambda và Kappa đều tìm cách xử lý các giới hạn của hệ sinh thái Hadoop thập niên 2010 bằng cách cố **"dán băng keo" (duct-tape)** những tool phức tạp vốn có lẽ ngay từ đầu đã không hợp nhau. Thách thức trung tâm của việc hợp nhất dữ liệu batch và streaming vẫn còn đó, và Lambda lẫn Kappa đều cung cấp cảm hứng và nền móng cho tiến bộ tiếp theo trên hướng này.

Một trong những vấn đề trung tâm khi quản lý xử lý batch và stream là **hợp nhất nhiều code path**. Dù Kappa architecture dựa vào một lớp queuing và storage hợp nhất, người ta vẫn phải đối mặt với việc dùng các tool khác nhau để thu thập thống kê real-time hay chạy job aggregation batch. Ngày nay engineer tìm cách giải bài toán này theo nhiều hướng. **Google** ghi dấu ấn bằng việc phát triển **Dataflow model** và framework **Apache Beam** hiện thực mô hình này.

Ý tưởng cốt lõi của Dataflow model là **coi mọi dữ liệu là event**, với aggregation được thực hiện trên nhiều loại **window**:

- Các event stream real-time đang diễn ra là **unbounded data**.
- Các batch dữ liệu đơn giản là **event stream bị giới hạn (bounded)**, và các biên (boundary) cung cấp một window tự nhiên.
- Engineer có thể chọn nhiều loại window cho aggregation real-time, như **sliding** hoặc **tumbling**.
- Xử lý real-time và batch diễn ra **trong cùng một hệ thống với code gần như giống hệt**.

Triết lý **"batch là trường hợp đặc biệt của streaming"** (batch as a special case of streaming) giờ đã phổ biến hơn. Nhiều framework như **Flink** và **Spark** đã áp dụng cách tiếp cận tương tự.

## Architecture cho IoT   ^[fundamentals-of-data-engineering#s169-s172]

**Internet of Things (IoT)** là tập hợp phân tán các thiết bị, còn gọi là *things* — máy tính, sensor, thiết bị di động, thiết bị smart home, và bất cứ thứ gì có kết nối internet. Thay vì sinh dữ liệu từ input trực tiếp của con người (ví dụ nhập liệu bằng bàn phím), dữ liệu IoT được sinh từ các thiết bị **thu thập dữ liệu định kỳ hoặc liên tục từ môi trường xung quanh** và truyền nó tới một đích. Thiết bị IoT thường **low-power** và hoạt động trong môi trường **ít tài nguyên/băng thông thấp**.

Dù khái niệm thiết bị IoT đã có từ ít nhất vài thập kỷ, **cuộc cách mạng smartphone** đã tạo ra một "bầy" IoT khổng lồ gần như chỉ sau một đêm. Từ đó, nhiều nhóm IoT mới xuất hiện, như smart thermostat, hệ giải trí trên xe hơi, smart TV và smart speaker. IoT đã tiến hóa từ một tưởng tượng viễn tưởng thành **một domain data engineering khổng lồ**. Tác giả kỳ vọng IoT trở thành **một trong những cách chủ đạo để sinh và tiêu thụ dữ liệu**, nên phần này đi sâu hơn các phần khác một chút. Hiểu sơ lược về IoT architecture sẽ giúp hiểu các xu hướng data architecture rộng hơn.

**Devices.** Device (còn gọi là *things*) là phần cứng vật lý nối internet, cảm nhận môi trường xung quanh, thu thập và truyền dữ liệu tới một đích downstream.
- Thiết bị có thể dùng trong ứng dụng tiêu dùng như **camera chuông cửa, smartwatch hay thermostat**. Thiết bị có thể là một **camera chạy AI giám sát dây chuyền lắp ráp** để tìm component lỗi, một **GPS tracker** ghi vị trí xe, hay một **Raspberry Pi** được lập trình để tải những tweet mới nhất và pha cà phê cho bạn. Bất kỳ thiết bị nào có khả năng thu thập dữ liệu từ môi trường đều là thiết bị IoT.
- Tối thiểu, thiết bị phải có khả năng **thu thập và truyền dữ liệu**. Tuy nhiên, thiết bị cũng có thể xử lý dữ liệu hoặc chạy ML trên dữ liệu nó thu thập trước khi gửi downstream — lần lượt gọi là **edge computing** và **edge machine learning**.
- Data engineer không nhất thiết cần biết chi tiết bên trong thiết bị IoT, nhưng nên biết: thiết bị làm gì, thu thập dữ liệu gì, có chạy edge computation hay ML nào trước khi truyền dữ liệu không, và **tần suất gửi dữ liệu**. Cũng nên biết hậu quả khi thiết bị hoặc internet bị gián đoạn, các yếu tố môi trường hay yếu tố bên ngoài khác ảnh hưởng tới việc thu thập dữ liệu, và những điều này có thể tác động thế nào tới việc thu thập dữ liệu downstream từ thiết bị.

**Interfacing with devices.** Một thiết bị không có ích nếu bạn không lấy được dữ liệu của nó. Các component then chốt để giao tiếp với thiết bị IoT ngoài thực địa:

- **IoT gateway**: một hub để kết nối thiết bị và định tuyến thiết bị một cách an toàn tới đích phù hợp trên internet. Dù có thể nối thiết bị trực tiếp vào internet không qua IoT gateway, gateway cho phép thiết bị kết nối với **rất ít điện năng**. Nó đóng vai trò một **trạm trung chuyển lưu giữ dữ liệu** (way station for data retention) và quản lý kết nối internet tới đích dữ liệu cuối. Các chuẩn WiFi low-power mới được thiết kế để khiến IoT gateway bớt quan trọng trong tương lai, nhưng chúng chỉ mới bắt đầu được triển khai. Thông thường, một bầy thiết bị sẽ dùng nhiều IoT gateway, **mỗi địa điểm vật lý có thiết bị một gateway** (Figure 3-16: một bầy thiết bị (hình tròn), các IoT gateway, và message queue chứa message (hình chữ nhật trong queue)).
- **Ingestion**: bắt đầu từ IoT gateway như trên; từ đó, event và measurement có thể chảy vào một kiến trúc event ingestion. Tất nhiên các pattern khác cũng có thể: ví dụ gateway có thể tích lũy dữ liệu và upload theo batch để xử lý analytics sau. Ở các môi trường vật lý xa xôi, gateway có thể không có kết nối mạng phần lớn thời gian; chúng có thể chỉ upload toàn bộ dữ liệu khi được mang vào vùng phủ sóng cellular hoặc WiFi. Điểm chính là sự đa dạng của các hệ thống và môi trường IoT gây ra những phức tạp — như **late-arriving data, khác biệt cấu trúc dữ liệu và schema, data corruption, và gián đoạn kết nối** — mà engineer phải tính tới trong kiến trúc và analytics downstream.
- **Storage**: yêu cầu storage phụ thuộc rất nhiều vào **yêu cầu latency** của các thiết bị IoT trong hệ thống. Ví dụ, với sensor từ xa thu dữ liệu khoa học để phân tích sau, **batch object storage** có thể hoàn toàn chấp nhận được. Tuy nhiên, có thể cần phản hồi gần real-time từ một backend liên tục phân tích dữ liệu trong giải pháp home monitoring và automation; khi đó **message queue hoặc time-series database** phù hợp hơn. Storage system được bàn chi tiết hơn ở Chương 6.
- **Serving**: các pattern serving cực kỳ đa dạng. Trong một ứng dụng khoa học batch, dữ liệu có thể được phân tích bằng cloud data warehouse rồi phục vụ trong một báo cáo. Trong ứng dụng home monitoring, dữ liệu được trình bày và phục vụ theo nhiều cách: dữ liệu được phân tích gần real-time bằng một **stream-processing engine** hoặc query trong **time-series database** để tìm các sự kiện nghiêm trọng như **cháy, mất điện hay đột nhập**. Phát hiện một anomaly sẽ kích hoạt alert tới chủ nhà, sở cứu hỏa hoặc đơn vị khác. Cũng có một component batch analytics — ví dụ một báo cáo hằng tháng về tình trạng ngôi nhà.
- Một pattern serving quan trọng cho IoT trông giống **reverse ETL** (Figure 3-17: IoT serving pattern for downstream use cases), dù tác giả thường không dùng thuật ngữ này trong bối cảnh IoT. Kịch bản: dữ liệu từ sensor trên thiết bị sản xuất được thu thập và phân tích; kết quả đo được xử lý để tìm các tối ưu giúp thiết bị vận hành hiệu quả hơn; dữ liệu được **gửi ngược lại để cấu hình lại và tối ưu thiết bị**.

**Scratching the surface of the IoT.** Các kịch bản IoT cực kỳ phức tạp, và kiến trúc cùng hệ thống IoT cũng ít quen thuộc với những data engineer đã dành cả sự nghiệp làm việc với dữ liệu kinh doanh. Tác giả hy vọng phần giới thiệu này khuyến khích các data engineer quan tâm tìm hiểu thêm về chuyên ngành hấp dẫn, tiến hóa nhanh này.

## Data mesh   ^[fundamentals-of-data-engineering#s173]

**Data mesh** là một phản ứng gần đây với các data platform monolithic dàn trải, như data lake và data warehouse tập trung, và với **"the great divide of data"** — tình trạng bức tranh dữ liệu bị chia đôi giữa **operational data** và **analytical data** (Zhamak Dehghani, "Data Mesh Principles and Logical Architecture", MartinFowler.com, 3/12/2020). Data mesh cố **đảo ngược các thách thức của data architecture tập trung**, lấy các khái niệm của **domain-driven design** (thường dùng trong kiến trúc phần mềm) và áp chúng vào data architecture. Vì data mesh đã thu hút nhiều chú ý gần đây, data engineer nên biết về nó.

Một phần lớn của data mesh là **phi tập trung hóa**, như Zhamak Dehghani nêu trong bài viết đột phá về chủ đề này ("How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh", MartinFowler.com, 20/5/2019): để phi tập trung hóa data platform monolithic, cần đảo ngược cách nghĩ về dữ liệu, vị trí (locality) và ownership của nó; thay vì cho dữ liệu chảy từ các domain vào một data lake hay platform do trung tâm sở hữu, **các domain cần host và serve dataset của domain mình theo cách dễ tiêu thụ**.

Sau đó Dehghani xác định bốn thành phần chính của data mesh:

1. Domain-oriented decentralized data ownership and architecture
2. Data as a product
3. Self-serve data infrastructure as a platform
4. Federated computational governance

Figure 3-18 cho thấy phiên bản đơn giản hóa của một kiến trúc data mesh (nguồn: sách *Data Mesh* của Zhamak Dehghani, O'Reilly 2022, dùng có phép). Có thể tìm hiểu thêm về data mesh trong cuốn *Data Mesh* của Dehghani (O'Reilly).

## Các kiến trúc khác   ^[fundamentals-of-data-engineering#s174]

Data architecture còn vô số biến thể khác, như **data fabric, data hub, scaled architecture, metadata-first architecture, event-driven architecture, live data stack** (Chương 11), và nhiều nữa. Kiến trúc mới sẽ tiếp tục xuất hiện khi các thực hành hợp nhất và trưởng thành, và tooling được đơn giản hóa, cải thiện. Sách tập trung vào một số ít pattern data architecture quan trọng nhất — những pattern cực kỳ vững chắc, đang tiến hóa nhanh, hoặc cả hai.

Là data engineer, hãy chú ý xem các kiến trúc mới có thể giúp tổ chức của bạn thế nào. Theo kịp các phát triển mới bằng cách nuôi dưỡng nhận thức ở mức cao về sự phát triển của hệ sinh thái data engineering. Hãy cởi mở và **đừng gắn bó cảm xúc với một cách tiếp cận**. Khi đã nhận ra giá trị tiềm năng, hãy đào sâu việc học và ra quyết định cụ thể. Nếu làm đúng, những điều chỉnh nhỏ — hay những cuộc đại tu lớn — trong data architecture có thể tác động tích cực đến doanh nghiệp.

## Ai thiết kế data architecture   ^[fundamentals-of-data-engineering#s175-s176]

Data architecture **không được thiết kế trong chân không**. Các công ty lớn có thể vẫn thuê data architect, nhưng những architect đó sẽ cần bắt nhịp sát sao và cập nhật với hiện trạng công nghệ và dữ liệu. Thời của **data architecture kiểu tháp ngà** (ivory tower) đã qua. Trước đây, architecture phần lớn tách biệt (orthogonal) với engineering. Tác giả kỳ vọng sự phân biệt này sẽ biến mất khi data engineering, và engineering nói chung, tiến hóa nhanh, trở nên agile hơn, với ít tách biệt hơn giữa engineering và architecture.

Lý tưởng là data engineer làm việc cùng một **data architect chuyên trách**. Tuy nhiên, nếu công ty nhỏ hoặc có **mức data maturity thấp**, data engineer có thể phải kiêm luôn vai trò architect. Vì data architecture là một **undercurrent** của data engineering lifecycle, data engineer nên hiểu kiến trúc "tốt" và các loại data architecture khác nhau.

Khi thiết kế kiến trúc, bạn sẽ làm việc cùng **business stakeholder** để đánh giá trade-off. Những trade-off vốn có khi chọn cloud data warehouse thay vì data lake là gì? Trade-off giữa các cloud platform khác nhau là gì? Khi nào một framework **unified batch/streaming (Beam, Flink)** là lựa chọn phù hợp? Nghiên cứu các lựa chọn này ở mức trừu tượng sẽ chuẩn bị cho bạn ra những quyết định cụ thể, có giá trị.

**Kết luận chương.** Chương 3 đã cho thấy data architecture nằm ở đâu trong data engineering lifecycle, điều gì tạo nên data architecture "tốt", và một số ví dụ data architecture. Vì kiến trúc là **nền móng then chốt cho thành công**, tác giả khuyến khích đầu tư thời gian nghiên cứu sâu và hiểu các trade-off vốn có trong mọi kiến trúc. Khi đó bạn sẽ sẵn sàng vạch ra kiến trúc tương ứng với yêu cầu riêng của tổ chức mình. Chương tiếp theo xét các cách chọn công nghệ phù hợp để dùng trong data architecture và xuyên suốt data engineering lifecycle.

## Liên kết
- [[#Domains và services]] **PREREQUISITE_OF** → [[#Tight vs loose coupling]] — mức phụ thuộc được chọn giữa domain và service
- [[#Tight vs loose coupling]] **DETAILS** → [[#Architecture tiers]] — tier là một dạng decouple (technical coupling)
- [[#Architecture tiers]] **PREREQUISITE_OF** → [[#Monolith và microservices]] — technical coupling của monolith chính là các tier
- [[#Monolith và microservices]] **CONTRASTS_WITH** → [[#Coupling trong data architecture]] — áp khái niệm software vào thực tế dữ liệu vẫn monolithic
- [[#Coupling trong data architecture]] **USES** → [[#Data mesh]] — data mesh là một cách tách domain thay cho centralization
- [[#Event-driven architecture]] **USES** → [[#Tight vs loose coupling]] — mọi service loosely coupled là ứng viên event-driven
- [[#Data marts]] **DETAILS** → [[#Data warehouse]] — mart là tập con nhận dữ liệu sau ETL/ELT của warehouse
- [[#Cloud data warehouse]] **DETAILS** → [[#Data warehouse]] — tiến hóa của technical architecture MPP
- [[#Convergence, data lakehouse và data platform]] **CONTRASTS_WITH** → [[#Data lake]] — lakehouse thêm ACID, data management mà lake 1.0 thiếu
- [[#Convergence, data lakehouse và data platform]] **USES** → [[#Cloud data warehouse]] — cloud warehouse tiến gần kiến trúc lake
- [[#Modern data stack]] **USES** → [[#Convergence, data lakehouse và data platform]] — modern data stack ăn khớp với data platform hội tụ
- [[#Kappa architecture]] **CONTRASTS_WITH** → [[#Lambda architecture]] — Kappa ra đời để khắc phục Lambda
- [[#Dataflow model và unified batch/streaming]] **CONTRASTS_WITH** → [[#Kappa architecture]] — Kappa vẫn cần nhiều tool; Dataflow hợp nhất code path
- [[#Brownfield và greenfield]] **APPLIES_RULE** → [[#Tight vs loose coupling]] — strangler pattern tách dần từng phần, quyết định đảo ngược được

## Key Takeaways
- Domain = lĩnh vực thực tế; service = tập chức năng cho một nhiệm vụ; domain có thể chia sẻ service. Hãy hỏi stakeholder, đừng copy.
- Horizontal scaling (leader-follower, replication) cho scalability, availability, reliability cao hơn vertical scaling; elasticity cải thiện reliability.
- Coupling là trade-off: tier (single vs multitier, shared-nothing vs shared disk), monolith vs microservices; data architecture thực tế vẫn hay monolithic — dùng loose coupling như lý tưởng một cách thực dụng.
- Multitenancy: lo performance (noisy neighbor) và security (cô lập, view không leak).
- Brownfield: tránh big-bang, ưu tiên strangler pattern; greenfield: tránh shiny object syndrome và resume-driven development.
- Tiến hóa kiến trúc: data warehouse (Inmon, ETL, MPP) → cloud warehouse (tách compute/storage) → data lake 1.0 (thất bại một phần) → lakehouse/data platform hội tụ → modern data stack; streaming: Lambda → Kappa → Dataflow model (batch là trường hợp đặc biệt của streaming); thêm IoT và data mesh.

## Liên quan
- [[data-architecture-principles]] — nửa đầu chương 3: nguyên tắc 2-3 (failure, scalability) và 6-7 (loose coupling, reversible decisions) làm nền cho các khái niệm ở đây
- [[build-buy-monolith-serverless]] — chương 4 so sánh monolith với hệ phân tán và nói về distributed monolith
- [[source-systems-practical-details]] — chương 5 nói thêm về event-driven streaming và messaging
- [[storage-raw-ingredients-and-systems]] — chương 6 chi tiết storage system (object storage, time-series) cho IoT
- [[data-modeling]] — chương 8 về transform, data model và mô hình hóa cho data mart
- [[future-of-data-engineering]] — chương 11: tương lai của "modern" data stack và live data stack

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 3
