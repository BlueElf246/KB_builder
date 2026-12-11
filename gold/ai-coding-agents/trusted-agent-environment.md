---
topic: ai-coding-agents
sources: [all-code-is-slop-except-mine#s1-s10, poteto-pyramid-slide#s2-s4]
updated: 2026-12-02
---

# Môi trường đáng tin cho coding agent: kiến trúc, lint rule, verification

Bài nói của Lauren Tan (poteto) về cách team Grok Bot ở SpaceXSI mở rộng việc dùng AI coding agent mà không giảm chất lượng: biến mỗi lần sửa agent thành kiểm tra tất định trong code, thêm runtime và formal verification, rồi mới tự động hóa. Kết quả được nêu: 11.000 pull request trong một tháng, khoảng 0,5% bị revert. Mọi số liệu và nhận định dưới đây là của diễn giả.

## Bài nói và diễn giả   ^[all-code-is-slop-except-mine#s1]

- *All Code Is Slop (Except Mine)*, Lauren Tan (poteto), kênh AI Engineer, đăng 2026-11-15.
- Mô tả video: team Grok Bot ở SpaceXSI mở rộng AI coding agent bằng kiến trúc phần mềm, lint rule, test tự động, runtime verification và formal verification với TLA+ và Lean; Cursor agents và **pstack** biến các nền tảng kỹ thuật đó thành "software factory" đáng tin.
- Link diễn giả: https://x.com/poteto, https://github.com/poteto, https://github.com/cursor/plugins/tree/main/pstack

| Mốc | Phần |
| --- | --- |
| 0:00 | Turning slop into gold |
| 2:03 | The trust pyramid and codebase quality |
| 5:00 | Dune and enforceable architecture |
| 6:56 | Replacing comments with lint rules |
| 9:40 | Runtime verification and feature maps |
| 10:50 | Formal verification and UI testing |
| 11:51 | Spending tokens on verification |
| 13:32 | 11,000 PRs and a 0.5% revert rate |
| 15:11 | Foundations before software factories |

Lưu ý về nguồn: transcript viết tên sản phẩm nhiều cách (Grokbot, Graph Bot, Gulp bot, Grabot, Growth Bot); bài này dùng "Grok Bot" theo phần mô tả video. Hình trên slide (ảnh tòa nhà, comment tô đỏ, tweet, video demo) không có trong bản clip; riêng slide tháp niềm tin có ảnh, xem [[#Slide the poteto pyramid]].

## Luận điểm - đầu tư vào niềm tin   ^[all-code-is-slop-except-mine#s2]

- Diễn giả làm việc trên Grok Bot và tháng trước tự mình đưa **3.000 pull request** lên production.
- Trước khi có agent, khối lượng ít được quan tâm, trừ vài người ngoại lệ. Công ty cũ của diễn giả gọi họ là "coding machine", ví dụ Brett Taylor (viết theo transcript) nổi tiếng vì viết lại toàn bộ Google Maps trong một cuối tuần. Với agent, ai cũng có thể thành coding machine.
- **Luận điểm:** việc của kỹ sư phần mềm là tìm cách giữ, thậm chí cải thiện, chất lượng code trong khi tăng mạnh năng suất.
- Có người gọi đích đến là "software factory"; diễn giả gọi đơn giản là **niềm tin**: không phải tin mù quáng, mà đầu tư vào môi trường của agent để tin rằng agent sẽ làm đúng.
- Mất **sáu tháng** để diễn giả giao được hàng nghìn pull request, nhiều cái trong lúc ngủ; diễn giả cho rằng người khác sẽ mất ít thời gian hơn nhiều.

## Tháp niềm tin   ^[all-code-is-slop-except-mine#s3]

Tháp ngược cho biết nên dành thời gian ở đâu trong môi trường của agent, để đi từ niềm tin thấp lên cao:

| Tầng                                    | Gồm gì                                                                                  | Vai trò                                                                                                              |
| --------------------------------------- | --------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Hai tầng đầu: tất định, dùng chính code | API design tốt, kiến trúc, refactoring; lint rule, type system, compiler, các loại test | Cùng nhau giới hạn điều agent làm được và buộc nó mặc định làm đúng                                                  |
| Verification                            | Runtime verification và formal verification                                             | Tìm bug, kiểm tra các thuộc tính và bất biến muốn giữ đúng, kiểm tra agent có hiểu mục tiêu và ý định của mình không |
| Một ít văn xuôi (prose)                 | Rules, skills, `agents.md`                                                              | Cho những việc cần phán đoán                                                                                         |

### Codebase là đầu vào lớn nhất

- Agent sinh đầu ra từ đầu vào, nên chất lượng đầu vào rất quan trọng; codebase là một trong những đầu vào lớn nhất.
- Mỗi khi sửa agent, nghĩ cách biến lần sửa thành **kiểm tra tất định** thay vì thêm một dòng vào rules hay `agents.md`: nằm trong code thì tái lập được hơn nhiều và đáng tin hơn.

### Codebase như khu vườn

- Trước đây code đến vài pull request một lần: năm 2024 diễn giả đi làm và review **3** pull request của đồng nghiệp; nay con số khoảng **300**. Mỗi kỹ sư giờ là một đội hàng trăm, hàng nghìn agent; code đến gần như một dòng liên tục, giống vật sống.
- Trong ẩn dụ này, codebase, các ràng buộc và guardrail là nền bê tông để code mới của agent mọc quanh. Nghề kỹ sư phần mềm đang giống làm vườn.
- Vì code là đầu vào lớn nhất, mọi workaround, anti-pattern, code deprecated, tech debt dễ bị agent kế tiếp sao chép, vì trông như mẫu đã được chấp nhận. Giống cỏ dại hay sâu bệnh lan khắp vườn trước khi kịp nhận ra.
- Vì vậy phải giữ codebase sạch nhất có thể để agent luôn sao chép cái tốt.

## Slide the poteto pyramid   ^[poteto-pyramid-slide#s2-s4]

Ảnh slide do người dùng gửi ngày 2026-11-25, chưa ghi mốc thời gian của slide trong video. Tiêu đề slide: "how do i trust my agents more?", tiêu đề phụ "the poteto pyramid".

![[bronze/attachments/poteto-pyramid-slide/hinh-1.png]]

| Tầng (từ trên xuống) | Chữ trong ngoặc trên slide |
| --- | --- |
| codebase | good api design, architecture, refactoring |
| static analysis | lints, types, compilers, tests, ci |
| verification | formal, runtime |
| prose | rules, skills, AGENTS.md |
| human review | (không có) |

- Tam giác ngược năm tầng: rộng nhất ở trên (codebase), nhọn ở dưới (human review).
- Bên trái có mũi tên hướng xuống, nhãn "cost". Slide không ghi cost là chi phí gì.
- Chữ ở tầng verification màu đen, bốn tầng còn lại xám nhạt.

## Kiến trúc cưỡng chế được (Dune)   ^[all-code-is-slop-except-mine#s4]

**Dune** là client framework team tạo cho Grok Bot để hiện thực ý tưởng "kiến trúc hữu cơ" (organic architecture). Về kỹ thuật không có gì đặc biệt, có thể hình dung như Next.js cho app Electron. Điểm đáng chú ý là nó mang nhiều ràng buộc và lint rule, mã hóa các bài học từ việc làm ứng dụng desktop.

| Bài học | Vấn đề | Cách xử lý | Kết quả |
| --- | --- | --- | --- |
| Thứ gì cần nhiều tinh tế mới dùng đúng thường dẫn tới slop | `useEffect` trong React có chỗ dùng nhưng hay bị dùng sai (có người đùa cần bằng PhD); agent dùng không tốt | Cấm hẳn trong code sản phẩm; chỉ cho phép ở vài chỗ bên trong API của Dune | Vấn đề bị loại bỏ cả loại, không cần bắt trong code review nữa |
| Ngữ cảnh qua cấu trúc thư mục | Ở Cursor (app Electron), agent hay import code main thread vào renderer thread, gây long task và jank | Quy ước hai thư mục cấp cao đúng tên "Electron renderer" và "Electron main"; import giữa hai bên bị cấm bằng công cụ phân tích dependency graph và lint rule | Lint rule đơn giản nhưng bớt một thứ phải review |

## Thay comment bằng lint rule   ^[all-code-is-slop-except-mine#s5]

**Vấn đề với Markdown và comment.** Agent dùng tài liệu, code comment, rules, skills làm chỗ ghi lời biện minh cho việc không làm đúng; hoặc phản ứng quá mức với một lần sửa nhỏ, coi đó là luật cứng không bao giờ được phá.

**Ví dụ ở Cursor:**
1. Agent rất thích timer kiểu mệnh lệnh: `setTimeout`, `requestAnimationFrame`, `requestIdleCallback`, dùng làm bản vá nhanh.
2. Thật ra chúng che một xung đột kiến trúc giữa phong cách imperative của VS Code và phong cách declarative của React. Lựa chọn kiến trúc đó làm hiệu năng của **cả client lẫn agent** tệ hơn nhiều.
3. Như ai từng làm hiệu năng JavaScript đều biết, rất nhiều timer được tạo và hủy liên tục gây nhiều major garbage collection, dẫn tới lag và jank.
4. Tệ nhất: agent viết hàng loạt comment giải thích vì sao bản vá là hợp lý. Timer lan khắp nơi và hiệu năng app sa sút.

**Cách làm ở Grok Bot:** cấm **99% comment**, vì:
- Comment dễ lỗi thời, và con người cũng không buồn đọc "comment slop".
- Nó cho agent một lối thoát để biện minh không làm điều đúng vì điều đó khó.
- Tệ nhất: comment **không cưỡng chế được**. Ý tốt kiểu "dặn agent sau đừng làm X" không bao giờ thành thứ tin được.

Ở Grok Bot và Dune, thay vào đó là lint rule có thông báo lỗi rõ ràng, hữu ích, bảo agent sửa nguyên nhân gốc thay vì vá quanh.

**Nguyên tắc chung:** mỗi lần sửa agent, lần sửa đó thành một kiểm tra tất định, hoặc tìm cách loại bỏ cả loại vấn đề bằng API design và kiến trúc tốt hơn. Làm đủ nhiều lần thì code review ngày càng ít thứ phải để ý; tới một lúc không còn gì để review và có thể để agent tự merge phần lớn pull request của chúng.

## Runtime verification và feature map   ^[all-code-is-slop-except-mine#s6]

- Verification giúp agent tự chủ hơn và tăng độ tin vào việc chúng làm. Code review của team nay thu lại thành xem **artifact của verification**: video, screenshot, sơ đồ, formal verification.
- **Runtime verification** là ví dụ cơ bản nhất: cho agent cách tự chạy code và dùng các công cụ debug mà lập trình viên cũng dùng, như Chrome DevTools protocol.
- **Feature map** (nằm trong các skill runtime verification): giống sitemap của mọi tính năng trong ứng dụng, nhìn từ phía người dùng. Agent khỏi đoán khi được nói "cái ở sidebar bên trái"; hai bên có từ vựng chung.
- **CLI riêng** trong skill: agent dùng lại cùng CLI và driver mỗi lần, giảm token và kiểm thử được.

## Formal verification và property-based testing   ^[all-code-is-slop-except-mine#s7]

| Công cụ | Dùng cho | Ví dụ |
| --- | --- | --- |
| **TLA+** | Model checking các luồng người dùng chính | Thông báo (notification) qua nhiều thiết bị và nền tảng |
| **Lean** | Chứng minh một số thuật toán | Thư viện virtualization tự viết: kiểm tra không có nhấp nháy (flickering), rung giật (jittering) |
| **Bombadil** | Property-based testing cho UI | Mới bắt đầu dùng; đã bắt được vài bug UI |

Formal verification đã tìm ra khá nhiều bug và rất hứa hẹn, nhưng team vẫn đang thử nghiệm; nó không phải viên đạn bạc, chỉ là thêm một công cụ, một tầng trong môi trường của agent.

## Dồn token cho verification   ^[all-code-is-slop-except-mine#s8]

- Diễn giả dẫn tweet của Cindy: 6 tháng trước Cindy không tin được agent vì các bug tinh vi bị merge; thứ còn thiếu là quy trình verification. Nay **70% token mỗi ngày** của Cindy dành cho verification; diễn giả thấy khớp với mình, phần lớn token cũng vào verification.
- Trong quy trình đó không có kỹ thuật nào mới. Đây là các công cụ kỹ thuật phần mềm tốt nhưng trước đây có thể quá đắt vì khó hiểu, khó viết, khó bảo trì. Agent giảm mạnh chi phí này.
- Nhận định: đang bước vào **thời hoàng kim của test và verification**, vì agent cho phép test mọi thứ ở mức trước đây không kinh tế.
- Formal verification còn giúp suy luận rõ hơn sản phẩm nên hoạt động thế nào và agent có thật sự hiểu ý định, mục tiêu không.
- Skill **state chart** trong plugin **pstack** (potato stack) của diễn giả: trực quan hóa state machine từ góc nhìn người dùng; diễn giả thấy dễ review hơn nhiều, đi cùng video và screenshot.

## Kết quả   ^[all-code-is-slop-except-mine#s9]

| Chỉ số | Giá trị |
| --- | --- |
| Pull request lên production (cả team, tháng trước) | 11.000 |
| Tỷ lệ PR bị revert | Khoảng 0,5%, ổn định; giảm về tương đối |
| Nhịp phát hành client | Khoảng một bản stable mới mỗi ngày |
| Người có ít nhất một PR (tháng 10) | Khoảng 227 |

- Nhóm core giao nhiều hơn, và có thêm nhiều người đóng góp vãng lai (drive-by) không phải lúc nào cũng có nhiều ngữ cảnh.
- Hiệu năng Grok Bot không chỉ ổn định mà cải thiện trên nhiều mặt so với lúc ra mắt: khởi động, gõ, mở chat mới, chuyển chat đều nhanh hơn.
- Grok Bot hiện vẫn là app Electron nên có trần hiệu năng, nhưng theo diễn giả đã nhanh hơn nhiều UI agent khác.

## Nền móng trước software factory   ^[all-code-is-slop-except-mine#s10]

Trước khi dựng software factory và tự động hóa mọi thứ:
1. Mỗi khi sửa agent, thử **cải thiện codebase trước**: bắt đầu bằng lint rule chặn anti-pattern xuất hiện mới, rồi dọn các chỗ cũ.
2. Làm cho phần verification thật mạnh.

Phần lớn việc này dù sao cũng là điều kiện tiên quyết của tự động hóa. Nếu vòng lặp code bên trong (inner loop) tạo ra slop, tự động hóa nó chỉ tạo thêm slop và phải đổ thêm token, rất đắt. Khi đã đầu tư vào codebase, static analysis và verification (transcript ghi "runtime informal verification"), nhiều thứ trở nên khả thi và dễ dựng factory của riêng mình trên nền đó.

**Vòng ngoài (outer loop) với Grok Bot:** nhiều connector; routine khởi chạy Cursor, cloud agent (transcript: "cursor, cloud agents"); project điều phối hàng trăm, thậm chí hàng nghìn agent.

**Ví dụ:** mỗi lần cắt bản phát hành mới, Grok Bot tự tạo một Cursor project để fuzz toàn bộ ứng dụng của bản build đó: tìm bug bằng cách chạy app và dùng như người thật → mở PR sửa từng bug → tự merge. Làm được vì codebase đủ tốt để PR mặc định thường đã tốt; phần lớn code sản phẩm không còn cần con người review sâu.

**Kết luận của diễn giả:** nền móng vững và kiến trúc hữu cơ tốt thì biến được slop thành vàng, giao với tốc độ cao mà không hy sinh chất lượng.

## Liên kết
- [[#Tháp niềm tin]] **DETAILS** → [[#Luận điểm - đầu tư vào niềm tin]] — nơi đầu tư để đi từ niềm tin thấp lên cao
- [[#Slide the poteto pyramid]] **DETAILS** → [[#Tháp niềm tin]] — slide vẽ cùng tháp ngược, đủ năm tầng và mũi tên cost
- [[#Kiến trúc cưỡng chế được (Dune)]] **EXAMPLE_OF** → [[#Tháp niềm tin]] — tầng tất định: kiến trúc, ràng buộc, lint rule
- [[#Thay comment bằng lint rule]] **EXAMPLE_OF** → [[#Tháp niềm tin]] — biến lần sửa agent thành kiểm tra tất định thay vì thêm văn xuôi
- [[#Runtime verification và feature map]] **DETAILS** → [[#Tháp niềm tin]] — tầng verification, phần runtime
- [[#Formal verification và property-based testing]] **DETAILS** → [[#Tháp niềm tin]] — tầng verification, phần formal
- [[#Dồn token cho verification]] **EXPLAINS** → [[#Formal verification và property-based testing]] — vì sao công cụ trước đây quá đắt nay dùng được
- [[#Tháp niềm tin]] **PREREQUISITE_OF** → [[#Nền móng trước software factory]] — codebase và verification là điều kiện tiên quyết của tự động hóa
- [[#Nền móng trước software factory]] **USES** → [[#Thay comment bằng lint rule]] — bước đầu là lint rule chặn anti-pattern rồi dọn chỗ cũ

## Key Takeaways
- Niềm tin vào agent đến từ môi trường: code tất định trước (API, kiến trúc, lint, type, test), rồi verification, cuối cùng mới tới một ít văn xuôi.
- Mỗi lần sửa agent → một kiểm tra tất định hoặc một thiết kế loại bỏ cả loại lỗi, không phải thêm dòng vào `agents.md`.
- Comment không cưỡng chế được và cho agent chỗ biện minh; Grok Bot cấm 99% comment, dùng lint rule có thông báo lỗi chỉ rõ nguyên nhân gốc.
- Phần lớn token của diễn giả vào verification; review chuyển sang xem artifact (video, screenshot, state chart).
- Làm nền móng trước, tự động hóa sau: tự động hóa một vòng lặp tạo slop chỉ tạo thêm slop.

## Liên quan
- [[spec-driven-development]] — cùng bàn cách làm đầu ra của coding agent kiểm chứng được và cùng nhắc `AGENTS.md`: bên đó dựa vào spec có version và con người review ở mọi ranh giới pha, bên này dựa vào kiểm tra tất định và verification để agent tự merge phần lớn PR

## Nguồn
- [[all-code-is-slop-except-mine]] (silver) — https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12s
- [[poteto-pyramid-slide]] (silver) — ảnh slide trong cùng bài nói
