---
topic: data-engineering-fundamentals
sources: [fundamentals-of-data-engineering#s623-s651]
updated: 2026-12-02
---

# Security và privacy cho data engineer

Chương 10 nhấn mạnh security là việc đầu tiên data engineer phải nghĩ tới ở mọi khía cạnh công việc và mọi stage của lifecycle, và là thành phần chính của privacy. Sách sắp xếp các thực hành theo thứ tự people → processes → technology, kèm một security policy mẫu ngắn gọn có thể áp dụng ngay.

## Vì sao security là việc đầu tiên của data engineer   ^[fundamentals-of-data-engineering#s623]

Sau khi đã đi hết data engineering lifecycle, tác giả quay lại nhấn mạnh tầm quan trọng của security và chia sẻ một số thực hành đơn giản có thể đưa vào công việc hằng ngày. Security là sống còn với nghề data engineering. Điều này lẽ ra phải hiển nhiên, nhưng tác giả liên tục ngạc nhiên vì data engineer thường coi security là việc làm sau (afterthought).

- **Quan điểm của sách**: security là thứ đầu tiên data engineer cần nghĩ tới trong mọi khía cạnh công việc và ở mọi stage của data engineering lifecycle. Lý do: DE làm việc hằng ngày với dữ liệu, thông tin và quyền truy cập nhạy cảm; tổ chức, khách hàng và đối tác kinh doanh đều kỳ vọng những tài sản giá trị này được xử lý với sự cẩn trọng cao nhất. Chỉ một vụ security breach hay data leak cũng có thể khiến doanh nghiệp "chết đứng" (dead in the water); nếu lỗi do bạn, sự nghiệp và danh tiếng của bạn cũng bị hủy hoại.
- **Security là nguyên liệu then chốt của privacy.** Privacy từ lâu đã là yếu tố quyết định niềm tin trong ngành công nghệ thông tin doanh nghiệp; kỹ sư trực tiếp hoặc gián tiếp xử lý dữ liệu liên quan tới đời sống riêng tư của con người: thông tin tài chính, dữ liệu về liên lạc riêng (email, tin nhắn, cuộc gọi), bệnh sử, hồ sơ học tập và lịch sử việc làm. Một công ty làm lộ hoặc lạm dụng những thông tin này có thể bị tẩy chay (trở thành "pariah") khi vụ việc bị phơi bày.
- **Privacy ngày càng có sức nặng pháp lý.** Sách đưa vài ví dụ:

| Luật | Phạm vi / thời điểm |
| --- | --- |
| FERPA | Mỹ, hiệu lực thập niên 1970 (hồ sơ giáo dục) |
| HIPAA | Mỹ, thập niên 1990 (y tế) |
| GDPR | Châu Âu, giữa thập niên 2010 |

  Nhiều dự luật privacy ở Mỹ đã hoặc sắp được thông qua. Đây chỉ là một mẫu rất nhỏ trong các đạo luật liên quan tới privacy, và theo tác giả mới chỉ là khởi đầu. Mức phạt khi vi phạm bất kỳ luật nào trong số này có thể rất lớn, thậm chí tàn phá doanh nghiệp. Và vì hệ thống dữ liệu đã đan vào giáo dục, y tế và kinh doanh, data engineer xử lý dữ liệu nhạy cảm liên quan tới từng luật này.
- **Trách nhiệm khác nhau theo tổ chức.** Trách nhiệm security và privacy cụ thể của một data engineer khác nhau rất nhiều giữa các tổ chức. Ở startup nhỏ, DE có thể kiêm luôn vai trò data security engineer. Công ty công nghệ lớn có cả "đạo quân" security engineer và security researcher; ngay cả khi đó, DE thường vẫn là người nhận ra các thực hành security và lỗ hổng công nghệ trong chính team và hệ thống của mình, để báo cáo và cùng nhân sự security chuyên trách khắc phục.
- Vì security và privacy là cốt lõi của data engineering (security là một undercurrent), chương này dành thêm thời gian cho chúng, trình bày các điều DE cần cân nhắc về **people, processes và technology (theo đúng thứ tự đó)**. Đây không phải danh sách đầy đủ, mà là những điều chính tác giả mong được cải thiện dựa trên kinh nghiệm của họ.

## People: con người là mắt xích yếu nhất   ^[fundamentals-of-data-engineering#s624-s626]

Mắt xích yếu nhất trong security và privacy chính là **bạn**. Security thường bị phá ở tầng con người, nên hãy hành xử như thể mình luôn là mục tiêu: bất cứ lúc nào cũng có một bot hoặc một con người đang tìm cách xâm nhập để lấy credentials và thông tin nhạy cảm của bạn. Đây là thực tế và nó sẽ không biến mất. Hãy giữ tư thế phòng thủ trong mọi việc bạn làm, cả online lẫn offline, rèn "sức mạnh của tư duy tiêu cực" và luôn đa nghi.

- **The power of negative thinking**: trong một thế giới bị ám ảnh bởi tư duy tích cực, tư duy tiêu cực bị coi là khó chịu. Tuy vậy, bác sĩ phẫu thuật người Mỹ Atul Gawande đã viết một bài op-ed năm 2007 trên *New York Times* về đúng chủ đề này. Luận điểm trung tâm của ông: tư duy tích cực có thể làm ta mù trước khả năng xảy ra tấn công khủng bố hay cấp cứu y tế và cản trở việc chuẩn bị; tư duy tiêu cực cho phép ta cân nhắc các kịch bản thảm họa và hành động để ngăn chúng.
  - Data engineer nên chủ động nghĩ qua các kịch bản sử dụng dữ liệu và chỉ thu thập dữ liệu nhạy cảm khi downstream thực sự cần. Cách tốt nhất để bảo vệ dữ liệu riêng tư và nhạy cảm là **không ingest** nó ngay từ đầu.
  - Hãy nghĩ trước các kịch bản tấn công và rò rỉ với mọi data pipeline hay storage system mình dùng. Khi chọn chiến lược security, đảm bảo cách làm đem lại security thật chứ không chỉ là ảo giác an toàn.
- **Always be paranoid**: luôn thận trọng khi ai đó xin credentials của bạn. Khi nghi ngờ — và bạn nên luôn cực kỳ nghi ngờ khi bị xin credentials — hãy tạm dừng, hỏi ý kiến thứ hai từ đồng nghiệp và bạn bè, xác nhận với người khác rằng yêu cầu đó thực sự hợp lệ. Một cuộc chat nhanh hay một cú điện thoại rẻ hơn nhiều so với một vụ ransomware khởi phát từ một cú click vào email. Đừng tin ai chỉ qua vẻ bề ngoài khi họ xin credentials, dữ liệu nhạy cảm hay thông tin mật, kể cả đồng nghiệp.
- DE cũng là **tuyến phòng thủ đầu tiên** trong việc tôn trọng privacy và đạo đức. Bạn có thấy không thoải mái với dữ liệu nhạy cảm mình được giao thu thập? Bạn có băn khoăn về đạo đức trong cách dữ liệu được xử lý ở một dự án? Hãy nêu mối lo với đồng nghiệp và lãnh đạo. Đảm bảo công việc của bạn vừa tuân thủ pháp luật vừa có đạo đức.

## Processes: biến security thành thói quen   ^[fundamentals-of-data-engineering#s627-s629]

Khi mọi người theo các quy trình security đều đặn, security trở thành một phần của công việc. Sách đề nghị: biến security thành thói quen, thường xuyên thực hành security thật, áp dụng principle of least privilege, và hiểu shared responsibility model trên cloud.

- **Security theater vs security habit**: với các khách hàng doanh nghiệp, tác giả thấy sự tập trung tràn lan vào compliance (với quy định nội bộ, luật, khuyến nghị của các tổ chức tiêu chuẩn) nhưng chưa đủ chú ý tới các kịch bản xấu có thể xảy ra. Điều này tạo ra ảo giác an toàn nhưng thường để hở những lỗ hổng lớn mà chỉ vài phút suy nghĩ là thấy.
  - Security cần đủ đơn giản và hiệu quả để trở thành thói quen khắp tổ chức. Tác giả ngạc nhiên trước số công ty có security policy dài hàng trăm trang không ai đọc, buổi review security policy hằng năm mà mọi người quên ngay, tất cả chỉ để tick một ô cho security audit. Đó là **security theater**: làm security theo câu chữ của compliance (SOC-2, ISO 27001 và các chuẩn liên quan) mà không có _cam kết_ thật.
  - Thay vào đó, hãy theo đuổi tinh thần của security thật và thành thói quen; đưa security mindset vào văn hóa. Security không cần phức tạp. Ví dụ, ở công ty của tác giả, họ chạy security training và policy review **ít nhất mỗi tháng một lần** để khắc nó vào "DNA" của team và cập nhật cho nhau những thực hành security có thể cải thiện. Security không được là việc làm sau của data team. Ai cũng có trách nhiệm và có vai trò; nó phải là ưu tiên của bạn và của mọi người bạn làm việc cùng.
- **Active security**: quay lại ý tư duy tiêu cực, _active security_ là suy nghĩ và nghiên cứu các mối đe dọa security trong một thế giới năng động, liên tục thay đổi. Thay vì chỉ triển khai các đợt simulated phishing attack theo lịch, bạn có thể giữ tư thế active security bằng cách nghiên cứu các vụ phishing đã thành công và nghĩ kỹ về lỗ hổng security của tổ chức mình. Thay vì chỉ áp một checklist compliance chuẩn, hãy nghĩ về các lỗ hổng nội bộ đặc thù của tổ chức và những động cơ (incentives) khiến nhân viên có thể làm lộ hoặc lạm dụng thông tin riêng tư. Sách nói thêm về active security ở phần "Technology" (trang 374) — xem [[#Low-level security và internal security research]].

## Principle of least privilege   ^[fundamentals-of-data-engineering#s630]

- _Principle of least privilege_ nghĩa là một người hoặc một hệ thống chỉ được cấp đúng các quyền và dữ liệu cần để hoàn thành việc trước mắt, không hơn.
- Antipattern hay gặp trên cloud: một user bình thường được cấp quyền admin trên mọi thứ, trong khi người đó có thể chỉ cần vài IAM role để làm việc. Cấp quyền admin toàn quyền (carte blanche) cho ai đó là một sai lầm lớn và không bao giờ nên xảy ra theo nguyên tắc least privilege.
- Thay vào đó, cấp cho user (hoặc group mà họ thuộc về) các IAM role họ cần **vào lúc họ cần**; khi không còn cần nữa thì thu hồi. Quy tắc tương tự áp dụng cho service account. Đối xử với người và máy như nhau: chỉ cấp quyền và dữ liệu cần cho công việc, và chỉ trong khoảng thời gian cần.
- Least privilege cũng là yếu tố then chốt cho privacy: user và khách hàng kỳ vọng người khác chỉ xem dữ liệu nhạy cảm của họ khi thật cần thiết — hãy đảm bảo điều đó.
  - Triển khai access control mức **column, row và cell** quanh dữ liệu nhạy cảm; cân nhắc **masking PII** và các dữ liệu nhạy cảm khác; tạo view chỉ chứa thông tin mà người xem cần truy cập.
  - Có những dữ liệu phải giữ lại nhưng chỉ nên được truy cập khi khẩn cấp. Hãy đặt chúng sau một **broken glass process**: user chỉ được truy cập sau khi đi qua một quy trình phê duyệt khẩn cấp để sửa sự cố, truy vấn thông tin lịch sử quan trọng, v.v. Quyền bị thu hồi ngay khi công việc xong.

## Shared responsibility và backup   ^[fundamentals-of-data-engineering#s631-s632]

- **Shared responsibility trong cloud**: security trên cloud là trách nhiệm chung. Cloud vendor chịu trách nhiệm đảm bảo an ninh vật lý của data center và phần cứng; đồng thời bạn chịu trách nhiệm về security của các ứng dụng và hệ thống mình xây dựng, vận hành trên cloud. Phần lớn các vụ security breach trên cloud vẫn do người dùng cuối gây ra, không phải do cloud: breach xảy ra vì cấu hình sai ngoài ý muốn, nhầm lẫn, sơ suất và cẩu thả.
- **Always back up your data**: dữ liệu có thể biến mất. Đôi khi là ổ cứng hay server chết; trường hợp khác là ai đó lỡ xóa một database hoặc một object storage bucket. Kẻ xấu cũng có thể khóa dữ liệu lại — tấn công ransomware ngày nay rất phổ biến. Một số hãng bảo hiểm đang giảm mức chi trả khi bị tấn công, khiến bạn vừa phải tự phục hồi dữ liệu vừa phải trả tiền cho kẻ đang giữ dữ liệu làm con tin.
  - Cần backup dữ liệu đều đặn, cho cả disaster recovery lẫn tính liên tục của hoạt động kinh doanh, phòng khi một phiên bản dữ liệu bị xâm phạm trong một vụ ransomware. Ngoài ra, **test việc restore từ backup định kỳ**.
  - Backup không hẳn thuộc nhóm thực hành security và privacy; nó nằm dưới tiêu đề lớn hơn là _disaster prevention_, nhưng gắn sát với security, nhất là trong thời đại ransomware.

## Ví dụ một security policy   ^[fundamentals-of-data-engineering#s633-s637]

Phần này đưa một security policy mẫu về credentials, thiết bị và thông tin nhạy cảm. Policy cố ý không phức tạp hóa: nó cho mọi người một danh sách ngắn các hành động thực tế có thể làm ngay.

| Nhóm | Quy tắc |
| --- | --- |
| **Credentials** | SSO cho mọi thứ, tránh password; MFA cùng SSO; không chia sẻ password/credential (kể cả của khách hàng) — nghi ngờ thì hỏi cấp trên, cấp trên nghi ngờ thì tiếp tục tìm câu trả lời; cảnh giác phishing và scam call; vô hiệu hóa hoặc tốt hơn là xóa credential cũ; không để credential trong code — coi secret là configuration, không commit vào version control, dùng secrets manager; luôn least privilege cả cloud lẫn on-prem |
| **Devices** | Device management cho mọi thiết bị nhân viên (xóa từ xa khi nghỉ việc/mất máy); MFA mọi thiết bị; đăng nhập bằng email công ty; mọi policy về credential và hành vi áp dụng cho thiết bị; coi thiết bị như phần cơ thể, không rời mắt; khi share màn hình chỉ share một tài liệu/tab/cửa sổ, không share cả desktop; bật "do not disturb" khi họp video |
| **Software update** | Restart browser khi có update alert; chạy minor OS update trên máy công ty và cá nhân; công ty xác định các major OS update quan trọng và hướng dẫn; không dùng OS beta; chờ 1-2 tuần với bản OS major mới |

Chi tiết từng nhóm trong policy mẫu:

- **Protect your credentials** — bảo vệ credentials bằng mọi giá. Các quy tắc nền:
  - Dùng single-sign-on (SSO) cho mọi thứ. Tránh password bất cứ khi nào có thể, dùng SSO làm mặc định.
  - Dùng multifactor authentication cùng với SSO.
  - Không chia sẻ password hay credentials, kể cả password và credentials của khách hàng. Nếu nghi ngờ, hỏi người bạn báo cáo trực tiếp; nếu người đó cũng không chắc, tiếp tục đào sâu tới khi có câu trả lời.
  - Cảnh giác với phishing và scam call. Không bao giờ đưa password ra ngoài (một lần nữa, ưu tiên SSO).
  - Vô hiệu hóa hoặc xóa credentials cũ — tốt hơn là xóa.
  - Không đặt credentials trong code. Xử lý secret như configuration và không bao giờ commit chúng vào version control. Dùng secrets manager khi có thể.
  - Luôn áp dụng principle of least privilege: không bao giờ cấp nhiều quyền hơn mức công việc cần. Điều này áp dụng cho mọi credentials và quyền trên cloud lẫn on premises.
- **Protect your devices**:
  - Dùng device management cho mọi thiết bị nhân viên sử dụng. Nếu nhân viên rời công ty hoặc thiết bị bị mất, thiết bị có thể được xóa từ xa.
  - Dùng multifactor authentication cho mọi thiết bị.
  - Đăng nhập thiết bị bằng credentials email công ty.
  - Mọi policy về credentials và hành vi đều áp dụng cho thiết bị của bạn.
  - Coi thiết bị như một phần mở rộng của bản thân; không để thiết bị được giao rời khỏi tầm mắt.
  - Khi share màn hình, ý thức chính xác mình đang chia sẻ gì để bảo vệ thông tin và liên lạc nhạy cảm. Chỉ share từng tài liệu, tab trình duyệt hoặc cửa sổ, tránh share toàn bộ desktop; chỉ share đúng phần cần để truyền đạt ý.
  - Bật chế độ "do not disturb" khi gọi video, để tin nhắn không hiện lên trong cuộc gọi hay bản ghi hình.
- **Software update policy**:
  - Restart web browser khi thấy thông báo update.
  - Chạy các bản minor OS update trên cả thiết bị công ty lẫn cá nhân.
  - Công ty sẽ xác định các bản major OS update quan trọng và đưa hướng dẫn.
  - Không dùng bản beta của OS.
  - Chờ một hai tuần với các bản OS major mới phát hành.

Đây là vài ví dụ cơ bản cho thấy security có thể đơn giản mà hiệu quả. Tùy security profile của công ty, bạn có thể cần bổ sung yêu cầu cho mọi người tuân theo. Và một lần nữa, luôn nhớ con người là mắt xích yếu nhất trong security.

## Technology: patch, encryption   ^[fundamentals-of-data-engineering#s638-s642]

Sau khi đã xử lý security ở tầng people và processes, mới đến lúc xem cách tận dụng technology để bảo vệ hệ thống và tài sản dữ liệu. Sau đây là một số vùng quan trọng nên ưu tiên.

- **Patch và update hệ thống**: phần mềm cũ đi, và lỗ hổng security liên tục được phát hiện. Để không bị lộ lỗ hổng của phiên bản cũ trong các công cụ đang dùng, hãy luôn patch và update hệ điều hành và phần mềm khi có bản mới. May là nhiều dịch vụ SaaS và cloud-managed tự động nâng cấp và bảo trì mà không cần bạn can thiệp. Để update code và dependency của chính mình, hoặc tự động hóa build, hoặc đặt alert cho các bản release và vulnerability để được nhắc update thủ công.
- **Encryption không phải viên đạn bạc** (magic bullet): nó giúp rất ít nếu xảy ra một vụ breach do _con người_ làm lộ quyền truy cập credentials. Nhưng encryption là yêu cầu nền tảng với bất kỳ tổ chức nào tôn trọng security và privacy; nó bảo vệ bạn khỏi các tấn công cơ bản, chẳng hạn chặn bắt network traffic. Sách xét riêng encryption at rest và in transit.
- **Encryption at rest** — đảm bảo dữ liệu được mã hóa khi nằm yên trên thiết bị lưu trữ:
  - Laptop công ty bật full-disk encryption để bảo vệ dữ liệu nếu thiết bị bị đánh cắp.
  - Server-side encryption cho mọi dữ liệu lưu trên server, filesystem, database và object storage trên cloud.
  - Mọi bản backup dữ liệu cho mục đích lưu trữ (archival) cũng phải được mã hóa.
  - Cuối cùng, đưa vào application-level encryption khi phù hợp.
- **Encryption over the wire**:
  - Encryption trên đường truyền nay đã là mặc định với các giao thức hiện hành; ví dụ HTTPS thường là bắt buộc với cloud API hiện đại.
  - Data engineer luôn phải nắm cách key được quản lý: quản lý key kém là nguồn rò rỉ dữ liệu đáng kể. Ngoài ra, HTTPS chẳng bảo vệ được gì nếu quyền của bucket bị để public — một nguyên nhân khác của nhiều scandal dữ liệu trong thập kỷ qua.
  - Kỹ sư cũng cần biết giới hạn security của các giao thức cũ. Ví dụ FTP đơn giản là không an toàn trên mạng public. Điều này có vẻ không thành vấn đề khi dữ liệu vốn đã public, nhưng FTP dễ bị tấn công **man-in-the-middle**: kẻ tấn công chặn dữ liệu đang tải xuống và sửa nó trước khi tới client. Tốt nhất là tránh hẳn FTP.
  - Đảm bảo mọi thứ đều được mã hóa trên đường truyền, kể cả với legacy protocol. Khi nghi ngờ, dùng công nghệ vững chắc có sẵn encryption bên trong.

## Logging, monitoring và alerting   ^[fundamentals-of-data-engineering#s643-s647]

Hacker và kẻ xấu thường không báo trước khi xâm nhập hệ thống của bạn; phần lớn công ty chỉ phát hiện sự cố security rất lâu sau khi nó xảy ra. Một phần của DataOps là quan sát, phát hiện và cảnh báo sự cố. Là data engineer, bạn nên thiết lập monitoring, logging và alerting tự động để biết các sự kiện bất thường ngay khi chúng xảy ra trong hệ thống; nếu được, dựng anomaly detection tự động. Các vùng nên giám sát:

| Vùng giám sát | Theo dõi gì |
| --- | --- |
| **Access** | Ai truy cập gì, khi nào, từ đâu; quyền mới cấp; pattern lạ (truy cập hệ thống không thường dùng/không được phép) cho thấy tài khoản bị chiếm; user lạ. Rà soát access log, user, role định kỳ |
| **Resources** | Disk, CPU, memory, I/O bất thường — thay đổi đột ngột có thể là dấu hiệu breach |
| **Billing** | Budget alert cho SaaS/cloud; chi phí tăng vọt bất ngờ có thể do kẻ xấu dùng tài nguyên |
| **Excess permissions** | Công cụ vendor phát hiện quyền *không dùng* trong một khoảng thời gian, tự alert hoặc tự gỡ. Ví dụ: analyst không đụng tới Redshift 6 tháng → gỡ quyền; cần lại thì mở ticket |

- **Access**: ai đang truy cập cái gì, khi nào và từ đâu? Những quyền truy cập mới nào vừa được cấp? Có pattern lạ nào ở các user hiện tại cho thấy tài khoản của họ đã bị chiếm, chẳng hạn cố truy cập hệ thống họ thường không dùng hoặc không được phép dùng? Có user mới không nhận ra đang truy cập hệ thống không? Hãy rà soát đều đặn access log, danh sách user và role của họ để chắc mọi thứ ổn.
- **Resources**: giám sát disk, CPU, memory và I/O để tìm các pattern bất thường. Tài nguyên có thay đổi đột ngột không? Nếu có, đó có thể là dấu hiệu của một vụ security breach.
- **Billing**: đặc biệt với SaaS và cloud-managed service, bạn cần giám sát chi phí. Đặt budget alert để chắc chi tiêu nằm trong kỳ vọng. Nếu hóa đơn tăng vọt bất ngờ, có thể ai đó hoặc thứ gì đó đang dùng tài nguyên của bạn cho mục đích xấu.
- **Excess permissions**: ngày càng nhiều vendor cung cấp công cụ giám sát các quyền _không được dùng_ bởi một user hay service account trong một khoảng thời gian. Các công cụ này thường cấu hình được để tự động alert cho admin hoặc gỡ quyền sau một thời gian định trước. Ví dụ: một analyst không truy cập Redshift trong sáu tháng — có thể gỡ các quyền này, đóng lại một lỗ hổng security tiềm ẩn; nếu sau này analyst cần truy cập Redshift, họ mở ticket để được cấp lại.

Tốt nhất là kết hợp các vùng này trong monitoring để có cái nhìn cắt ngang về profile resource, access và billing. Sách gợi ý dựng một dashboard cho mọi người trong data team xem monitoring và nhận alert khi có gì bất thường. Kèm theo đó là một **incident response plan** hiệu quả để xử lý security breach khi xảy ra, và diễn tập kế hoạch này đều đặn để luôn sẵn sàng.

## Network access   ^[fundamentals-of-data-engineering#s648]

- Tác giả thường thấy data engineer làm những việc khá "điên rồ" với network access. Nhiều lần họ thấy S3 bucket của Amazon để public chứa rất nhiều dữ liệu nhạy cảm; họ cũng từng chứng kiến EC2 instance mở SSH inbound cho cả thế giới với `0.0.0.0/0` (mọi IP), hay database mở cho mọi request inbound qua internet public. Đây chỉ là vài ví dụ về thực hành network security tồi tệ.
- Về nguyên tắc, network security nên để cho các chuyên gia security của công ty (trên thực tế, ở công ty nhỏ DE có thể phải gánh phần lớn trách nhiệm này). Nhưng vì DE gặp database, object storage và server thường xuyên, ít nhất cần biết các biện pháp đơn giản để đi đúng thực hành network access tốt:
  - Hiểu IP và port nào đang mở, mở cho ai, và vì sao.
  - Chỉ cho phép địa chỉ IP inbound của những hệ thống và user sẽ truy cập các port đó (còn gọi là whitelisting IP), và tránh mở rộng kết nối vì bất kỳ lý do gì.
  - Khi truy cập cloud hay công cụ SaaS, dùng kết nối mã hóa — ví dụ không dùng website không mã hóa ở quán cà phê.
- **On-prem**: dù sách gần như tập trung hoàn toàn vào chạy workload trên cloud, tác giả thêm một ghi chú ngắn về host server on-premises. Nhắc lại chương 3 về khác biệt giữa hardened perimeter và zero-trust security: cloud nhìn chung gần với zero-trust hơn — mọi hành động đều cần xác thực. Tác giả tin cloud là lựa chọn an toàn hơn cho đa số tổ chức vì nó áp đặt thực hành zero-trust và cho phép công ty tận dụng "đạo quân" security engineer mà các public cloud thuê.
- Tuy vậy, đôi khi hardened perimeter vẫn hợp lý; tác giả thấy an tâm phần nào khi biết các hầm tên lửa hạt nhân được **air-gapped** (không nối với bất kỳ mạng nào). Server air-gapped là ví dụ tột cùng của hardened security perimeter. Chỉ cần nhớ rằng, kể cả on premises, server air-gapped vẫn dễ tổn thương trước lỗi security của con người.

## Low-level security và internal security research   ^[fundamentals-of-data-engineering#s649-s650]

- **Security cho low-level data engineering**: với kỹ sư làm việc sâu trong "ruột" của hệ thống lưu trữ và xử lý dữ liệu, điều cốt yếu là xét tác động security của mọi thành phần. Bất kỳ software library, storage system hay compute node nào cũng là một lỗ hổng tiềm ẩn. Một lỗi trong một logging library ít người biết có thể cho phép kẻ tấn công vượt qua access control hay encryption. Ngay cả kiến trúc CPU và microcode cũng là lỗ hổng tiềm ẩn; dữ liệu nhạy cảm có thể bị tổn thương khi nằm trong memory hay CPU cache. Không mắt xích nào trong chuỗi được coi là đương nhiên an toàn. Tất nhiên, sách chủ yếu bàn về high-level data engineering — ghép các công cụ để xử lý toàn bộ lifecycle — nên tác giả để người đọc tự đào sâu vào chi tiết kỹ thuật.
- **Internal security research**: sách đã bàn ý _active security_ ở phần "Processes" (trang 371) và rất khuyến nghị áp dụng cách tiếp cận active security cho technology. Cụ thể, mọi nhân viên công nghệ nên suy nghĩ về các vấn đề security.
  - Vì sao quan trọng? Mỗi người đóng góp kỹ thuật đều phát triển một mảng chuyên môn riêng. Ngay cả khi công ty có cả đạo quân security researcher, data engineer sẽ trở nên cực kỳ am hiểu các hệ thống dữ liệu và cloud service trong phạm vi mình phụ trách. Chuyên gia về một công nghệ cụ thể ở vị trí tốt để phát hiện lỗ hổng security trong công nghệ đó.
  - Hãy khuyến khích mọi data engineer tham gia chủ động vào security. Khi phát hiện rủi ro security tiềm ẩn trong hệ thống của mình, họ nên nghĩ ra cách giảm thiểu và đóng vai trò chủ động trong việc triển khai chúng.

## Kết luận   ^[fundamentals-of-data-engineering#s651]

Security cần là một thói quen trong suy nghĩ và hành động — hãy đối xử với dữ liệu như với ví tiền hay smartphone của bạn. Dù nhiều khả năng bạn không phụ trách security cho công ty, việc nắm các thực hành security cơ bản và luôn để security ở hàng đầu trong suy nghĩ sẽ giúp giảm rủi ro breach dữ liệu trong tổ chức.

## Liên kết
- [[#People: con người là mắt xích yếu nhất]] **PREREQUISITE_OF** → [[#Processes: biến security thành thói quen]] — sách đi theo thứ tự people → processes → technology
- [[#Processes: biến security thành thói quen]] **PREREQUISITE_OF** → [[#Technology: patch, encryption]] — technology chỉ xét sau khi đã xử lý people và processes
- [[#Ví dụ một security policy]] **APPLIES_RULE** → [[#Principle of least privilege]] — policy credentials yêu cầu luôn least privilege
- [[#Ví dụ một security policy]] **EXAMPLE_OF** → [[#Processes: biến security thành thói quen]] — policy ngắn, thực tế là minh họa cho security habit thay vì theater
- [[#Low-level security và internal security research]] **DETAILS** → [[#Processes: biến security thành thói quen]] — internal security research mở rộng active security sang technology
- [[#Logging, monitoring và alerting]] **APPLIES_RULE** → [[#Principle of least privilege]] — giám sát excess permissions để gỡ quyền không dùng
- [[#Network access]] **USES** → [[#Technology: patch, encryption]] — dùng kết nối mã hóa khi truy cập cloud/SaaS

## Key Takeaways
- Security là ưu tiên số một ở mọi stage; nó là nền của privacy, vốn chịu ràng buộc pháp lý (FERPA, HIPAA, GDPR).
- Con người là mắt xích yếu nhất: tư duy tiêu cực, đa nghi với mọi yêu cầu credentials, không ingest dữ liệu nhạy cảm không cần thiết.
- Security habit > security theater; active security thay vì checklist; training/review ít nhất hằng tháng.
- Least privilege cho người và máy, theo thời gian; row/column/cell access control, masking PII, broken glass process.
- Cloud là shared responsibility — phần lớn breach do cấu hình sai của khách hàng; luôn backup và test restore.
- Technology: patch, encryption at rest + in transit (tránh FTP), monitoring access/resources/billing/excess permissions, whitelisting IP, không mở `0.0.0.0/0`.

## Liên quan
- [[de-lifecycle-undercurrents]] — security là một undercurrent của lifecycle; chương 10 đào sâu thêm
- [[data-architecture-principles]] — hardened perimeter vs zero-trust được bàn ở chương 3 (Principle 8: Prioritize Security)

## Nguồn
- [[fundamentals-of-data-engineering]] (silver) — Joe Reis & Matt Housley, *Fundamentals of Data Engineering*, O'Reilly 2022, chương 10
