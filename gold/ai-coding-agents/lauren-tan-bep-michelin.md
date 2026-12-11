---
topic: ai-coding-agents
sources: [lauren-tan-30-agents-overnight-prs#s0, lauren-tan-30-agents-overnight-prs#p1-p12]
updated: 2026-12-02
---

# Lauren Tan: từ một agent tới "bếp Michelin" hàng nghìn PR

Buổi hỏi đáp trực tiếp khoảng một giờ (kênh Ai insider, đăng 2026-10-11). Người phỏng vấn là một người dạy TypeScript có thư viện skill riêng (Lauren gọi là "Matt"). Người được hỏi là Lauren Tan (poteto, Cursor / SpaceX AI), xoay quanh bài nói về việc ship 2.500 PR trong một tháng. Nội dung chính: thang niềm tin, ẩn dụ bếp Michelin, verification là skill quan trọng nhất, tách phần tất định ra CLI, codebase ràng buộc, inner loop và outer loop với Grok Bot và coordinator agent, review bằng lấy mẫu để agent tự merge, one-way door và tính kiểm chứng được, skill là quy trình. Mọi số liệu và nhận định là của người nói.

## Bối cảnh buổi phỏng vấn   ^[lauren-tan-30-agents-overnight-prs#s0]

Mô tả video:
- "Đang chạy **30+ agent** trong vòng lặp với `/pstack`. Tháng trước ship **1.000 PR**, tháng này sẽ gấp đôi."
- Có hôm thức dậy thấy **20 pull request** đã land. Việc của bà không còn chỉ là viết code mà là xây và chỉ đạo một đội AI agent.
- Lộ trình: **Skills → Verification → Cloud Agents → Parallel Execution → Overnight PRs**.
- Nội dung hứa hẹn: đóng gói kỹ năng kỹ thuật lặp lại thành skill/playbook bằng pstack; chạy agent với `/goal`, `/loop`, `/swarm`; routine Grok Bot thu bug, phàn nàn người dùng, ý tưởng tính năng; giao việc cho cloud agent chạy tiếp khi offline; bắt agent tự verify trước khi được tin; mở rộng từ một agent đáng tin lên nhiều agent song song. Quy trình: Research → Build → Launch → Improve; mô tả tự quảng cáo "đáng giá hơn mọi khoá agentic engineering $500".
- Then chốt không phải "chạy nhiều agent hơn" mà là **làm một agent đủ đáng tin** để an toàn chạy nhiều việc song song.

Lưu ý con số: mô tả video nói 1.000 PR/tháng, còn trong buổi nói chuyện người phỏng vấn và Lauren nói 2.000–2.500 PR/tháng.

## Leo thang niềm tin   ^[lauren-tan-30-agents-overnight-prs#p1]

- Mở đầu: bài nói khoảng 10 ngày trước về 2.500 PR/tháng được khoảng **3 triệu lượt xem** trên X. Người phỏng vấn hỏi về **trust ladder** (thang niềm tin): càng tin agent thì càng giao được việc tốt hơn và dùng được nhiều agent hơn.
- Hành trình bắt đầu trước khi vào Cursor (nay là SpaceX AI):
  - Sau Meta (team React), nghỉ một tháng vì kiệt sức, rồi làm dự án phụ với AI.
  - Nhận ra mình mất hàng giờ **micromanage một agent**. Đầu năm (tháng 1–2) cộng đồng mê "orchestration" và orchestrator tự viết trên terminal.
  - Tạo skill nhưng khó đo hiệu quả ("bay mù"), dù lặp rất nhanh.
- Dự án đó thành nền của **pstack**. Skill đầu tiên vẫn open source trong repo `noodle` trên GitHub, có các skill và một thư mục "brain". Mục tiêu: chiết xuất năng lực của chính mình cho agent, dạy agent viết code và làm workflow giống mình.
- Vào Cursor tháng 3, khoảng đầu tháng 4 được nhờ xử lý hiệu năng **agents window** (lag) vì có kinh nghiệm React:
  - Làm thủ công: flame graph, heap snapshot.
  - Nhận ra mình là nút cổ chai, là "**meat proxy**" giữa agent và Chrome DevTools.
- Lúc đó bà bỏ skill cá nhân vì nghĩ không còn liên quan. Làm agents window rồi Grok Bot, bà thấy bài học cũ vẫn đúng, nhất là **verification** và sự chặt chẽ: agent (kể cả frontier) hay **đi đường tắt**, làm việc dễ. Nhiều skill vì thế nhằm "**biến việc dễ thành việc đúng**".

## Chuyên môn domain và ngôn ngữ   ^[lauren-tan-30-agents-overnight-prs#p2]

- Chuyên môn domain **quan trọng hơn bao giờ hết**. Model càng mạnh (bà nhắc thích Opus 5.5) thì nút cổ chai không còn là agent mà là **khả năng diễn đạt ý định và mục tiêu** rõ ràng để agent hiểu và làm được.
- Người có chuyên môn sâu ngoài kỹ thuật (bác sĩ, luật sư) mà hơi thạo công nghệ có lợi thế lớn nếu có tầm nhìn rõ và diễn đạt được. Nút cổ chai là **chuyển giao ý định**.
- Người phỏng vấn (học kịch) bị ám ảnh bởi ngôn ngữ: tìm từ mà agent "bám" vào và lặp lại trong thinking trace. Ví dụ TDD: hỏi có nên dùng TDD với agent không không quan trọng, cái chính là khiến agent nghĩ về test và ưu tiên khác đi. "Grilling" hiệu quả vì nó kéo những từ đó ra.
- Lauren dùng mẹo **loại bỏ test tautological** (test vô nghĩa — điều bà ghét ở agent). Một từ như "tautology" nén nhiều ý định. Ngôn ngữ lập trình và ngôn ngữ tự nhiên gặp nhau, "tất cả là giao tiếp".

## Ẩn dụ bếp Michelin   ^[lauren-tan-30-agents-overnight-prs#p3]

- Bà không thích "software factory": đúng nhưng "nhà máy" không gợi **chất lượng hay tay nghề**, điều người làm sản phẩm quan tâm.
- Thay bằng **bếp Michelin**, khát vọng hơn: nấu ăn vừa thực dụng (cho no) vừa có thể thành nghệ thuật.
- Ẩn dụ khớp với thang niềm tin:
  - **Đầu bếp tại gia** tự làm mọi thứ: cắt rau, sơ chế, dọn dẹp.
  - Thêm người nhà vào bếp thì đa số sẽ căng thẳng vì người ta không biết đồ ở đâu, làm bừa.
  - Câu hỏi đúng là chia việc để tổng lớn hơn các phần.
  - **Bếp trưởng** như tech lead, "CEO của bếp": không tự nấu hết mà tổ chức cả bếp — khi nào đặt nguyên liệu, lưu ra sao, sơ chế lúc nào.
- Kỹ sư bây giờ không tự viết code mà có agent, nhưng **người vẫn chịu trách nhiệm kết quả cuối**, tên và uy tín gắn với sản phẩm. Cách dựng bếp (skill, môi trường, codebase) là "**nguyên liệu mới**" của sản phẩm.
- Người phỏng vấn đồng tình: nhiều người nghĩ không cải thiện được agent nên phó mặc harness và model. Thật ra có thể đổi **môi trường** agent hoạt động: sửa codebase và cho công cụ verification để agent tự kiểm tra — đó là đòn bẩy tạo niềm tin.

## Verification là skill quan trọng nhất   ^[lauren-tan-30-agents-overnight-prs#p4]

- Dù không dùng pstack, skill quan trọng nhất trong bộ công cụ là **verification**: cho agent "tay và mắt" — chạy code, tương tác như người dùng thật, debug, lấy trace và snapshot.
- Đây là skill đầu tiên bà xây ở Cursor và là thứ giúp bà leo thang niềm tin. Các skill khác (how, why, unslop) vẫn cần bà làm proxy giữa agent và kết quả; agent không thấy kết quả việc mình làm thì không lặp được.
- "Loop" nghe trừu tượng, nhưng phần làm nên một vòng lặp là **bước verification** — agent tự kiểm việc của mình, đưa người ra khỏi phương trình.
- Use case đầu: tối ưu hiệu năng agents window bằng **hill climbing** (thuật ngữ các lab dùng). Có rubric hoặc cách chấm điểm, có vòng lặp, thì agent liên tục cải thiện. Bà nhắc "auto research" của Andrej Karpathy có ý tương tự.
- Bà dành nhiều thời gian tinh chỉnh skill verification. Nội bộ có rất nhiều skill verification: **mỗi ứng dụng của Cursor/SpaceX AI có một skill verification tự được duy trì**, đã thành hạ tầng trọng yếu vì cả team dùng.

## Tách phần tất định ra CLI   ^[lauren-tan-30-agents-overnight-prs#p5]

- Skill verification có một **CLI tự viết**. Cảm hứng ban đầu là tiết kiệm context window: cuối năm trước compaction và summarization chưa tốt, có meme agent "ngu đi" sau khi compact. Nay harness tóm tắt tốt hơn nhưng context sạch vẫn có lợi.
- Mục đích chính: đưa **phần tất định** của skill vào script/CLI, bớt phán đoán không cần thiết. Công việc là một dải từ cơ học tới cần phán đoán; ví dụ refactor từ pattern này sang pattern khác là cơ học, không cần agent nghĩ mới mỗi lần.
- CLI là wrapper với hướng dẫn nhẹ cách dùng công cụ riêng trong skill; bản thân nó chỉ là "keo" gọi **Playwright** và **Chrome DevTools Protocol** cùng vài API.
- Lý do thực tế: trước khi có CLI, agent nào cũng "**dựng lại thế giới**" — tự viết script, thử, mỗi agent một kiểu, script chạy được thì bị bỏ. Lãng phí context và tốc độ. Đưa CLI vào skill thì mọi agent dùng chung.
- Câu hỏi nên đặt: **bao nhiêu phần skill và rule có thể tất định?** Nguyên tắc: dùng hiệu quả tất định và bất định, để agent tỏa sáng ở phần bất định (thứ chúng được huấn luyện), phần cơ học thì thuần tất định.

## Môi trường và codebase ràng buộc   ^[lauren-tan-30-agents-overnight-prs#p6]

- **Migration** công nghệ (nhất là sang thứ tốt hơn cho agent): làm phần tất định bằng script, CLI, **codemod** duyệt **AST** để biến đổi code cơ học.
- Người phỏng vấn: muốn agent hết sai một lỗi thì làm lỗi đó **không thể xảy ra** trong môi trường. Codebase tốt là codebase **dễ thay đổi** mà không hỏng, nhiều guardrail, ép người và agent đi đường hẹp — cả bằng check tự động (lint, type check) lẫn cách thiết kế abstraction.
- Lauren: **việc mới của kỹ sư là đầu tư vào môi trường**:
  - Không xây niềm tin, skill, công cụ thì kẹt ở bậc thấp của thang niềm tin, chỉ còn cách micromanage, rất tốn thời gian và không còn sức nghĩ chuyện cao hơn.
  - Ví như lập trình viên chỉ biết Notepad, chưa nghe VS Code, Vim, Git; như dao cùn mà hạn chót dí.
  - Hãy dành thời gian "mài dao": cắt tỏi chậm thì có dụng cụ ép tỏi. Bếp Michelin mà đầu bếp không có dụng cụ thì ai cũng tự chế.
- Ràng buộc liên hệ **type narrowing** trong TypeScript (cả hai từng làm nhiều với TypeScript; Lauren từng nói ở TypeScript Conf): từ kiểu rộng, qua type guard và runtime check, thu hẹp không gian khả năng, giống thu hẹp số kiểu khả dĩ trong category theory.
- **Dune**: framework nội bộ (không open source), như "Next.js nội bộ cho ứng dụng Electron".
  - Lint rule rất chặt, codebase thiết kế để **chỉ có một cách làm**.
  - Pattern quy ước: mỗi feature một thư mục riêng, một registry phát hiện feature.
  - Rất khó viết code tồi. Agent thêm feature mới thì chỉ việc tạo thư mục, không nối thêm vào "god file".
- Thư mục feature sinh ra vì các phiên bản đầu của Grok Bot gồm khoảng **tám god file, mỗi file ít nhất 10.000 dòng**.
- Quan trọng: **quan sát cách agent thất bại**. Mỗi lỗi hay việc có thể làm tốt hơn thì lùi lại hỏi: biến nó thành **lint rule** thế nào, làm sao để codebase khiến lỗi đó **không thể xảy ra**.
- Người phỏng vấn tóm: đặt luật vào môi trường thì agent không bị quá tải luật phải nhớ; nó "va" vào luật đúng lúc. (Đùa: TypeScript có một god file kiểu dữ liệu 25.000 dòng.)

## Inner loop, outer loop và 2.500 PR   ^[lauren-tan-30-agents-overnight-prs#p7]

- **Điều kiện tiên quyết** của khối lượng PR lớn là môi trường; không đầu tư "bếp, dao, dụng cụ" thì không làm được.
- Ẩn dụ: đã xây xong một bếp, một nhà hàng, giờ không cần có mặt — như Gordon Ramsay dạy bếp trưởng điều hành mọi mẹo rồi mở nhà hàng thứ hai, thứ ba. Mỗi dự án/chat lớn như một nhà hàng; bà "trực thăng" qua lại tùy mức cần vào vòng lặp.
- **Inner loop** (theo cách bà dùng từ): các "kỹ sư agent" làm code hướng tới một **ảnh chụp ý định** của bà. Ảnh chụp đó có thể cũ đi khi có thông tin mới.
- **Outer loop**: bug report, yêu cầu tính năng, hạn chế backend… nằm ở Slack, Linear, X, không nối vào inner loop. Không có trigger kéo thông tin vào thì người phải làm proxy chở context sang.
- Nối hai vòng lặp → agent **tự lấy context**. Ví dụ Slack MCP hoặc harness tự đăng ký một kênh Slack: mỗi khi có bug report thì đi triage, tái hiện bằng skill verification đã có, kiểm tra bug còn trên `main` chứ không phải do môi trường hay dữ liệu người dùng, thiếu dependency…
- Luôn hỏi: **mình đang là nút cổ chai ở đâu**, vì sao agent cần mình trả lời — rồi dạy agent tự trả lời bằng dữ liệu thật, không ảo giác, không đoán. "Company brain" hay "context graph" nghe phức tạp; với bà chỉ là dạy agent lấy thông tin mà lẽ ra mình phải chuyển, để rút mình khỏi phương trình.
- 2.000–2.500 PR đến từ các vòng lặp đó, không phải mở 2.500 chat. Cursor có tính năng mới **Projects** là các **coordinator agent**: không tự làm mà quản lý danh sách task, sinh sub agent làm.
- Đòn bẩy lớn nhất: bắt đầu từ câu hỏi "**làm sao để agent tự merge code của nó**?" rồi suy ngược. Câu hỏi người ta hay hỏi: review sao nổi chừng đó PR.

## Grok Bot và coordinator agent   ^[lauren-tan-30-agents-overnight-prs#p8]

- **Grok Bot** (hoặc công cụ khác) là **outer loop**: có **connector** tới email, lịch, Slack, Linear, X… — nhiều người gọi là personal agent — là nguồn kéo context vào công việc.
- Liên hệ quản lý người: ở **Netflix**, quản lý hay nói "**context, not control**". Có thể đạt kết quả bằng kiểm soát (micromanage), nhưng nên cung cấp context, dạy agent/kỹ sư tự chủ.
- Cụ thể: vài Grok Bot theo dõi kênh Slack, X, email, Linear của bà bằng **routine** đăng ký theo dõi liên tục, vd canh bug của Grok Bot.
- Grok Bot nối với Cursor. Một **Cursor Project** là coordinator agent trên cloud, có máy tính riêng, như **bếp trưởng điều hành / chief of staff**: không tự làm, chỉ giao việc, điều phối sub agent báo cáo cho nó, đẩy việc tiến lên, chuyển context.
- Ví dụ: một đợt **30 issue** cùng lúc, coordinator nhận payload, sinh sub agent hoặc chọn **topology** agent phù hợp để chia việc hiệu quả.
- **Cursor Projects = inner loop, Grok Bot = outer loop.** Grok Bot gửi context ngoài vào project bằng tin nhắn, không cần mở Cursor; có thể bảo Grok Bot tạo project cho một loạt task liên quan, vd đợt issue cùng về hiệu năng.
- Một agent cho mỗi task thì mất sợi chỉ nối giữa chúng, dễ trùng việc, không thấy vấn đề tầng cao hơn. Nhiều bug report hơi khác nhau giúp lùi lại thấy gốc thật nằm chỗ khác.

## Gardening và hàng đợi pattern   ^[lauren-tan-30-agents-overnight-prs#p9]

- 2.500 PR không phải 2.500 tính năng; phần lớn là **gardening** (chăm vườn code), một phần đến từ việc đọc code.
- Môi trường tốt giúp cả team người: người mới vào, chưa có context về thực hành kỹ thuật, vẫn hiệu quả từ ngày đầu và không mở PR chất lượng thấp.
- Trigger: có các **routine** (giống chia sẻ của người phỏng vấn). Ví dụ React có nhiều "footgun": một agent liên tục tìm pattern xấu nhưng **không sửa ngay** mà **ghi vào một tài liệu**; vài ngày bà xem một lần và thấy "đây đều là cùng một thứ".
- Một **bộ đệm / hàng đợi** đôi khi hiệu quả hơn sinh sub agent sửa từng lỗi: ở chế độ thuần thực thi dễ mất bức tranh lớn. Có artifact để người (hoặc agent) nhận ra pattern. Đó cũng là lợi ích của chief of staff agent: thấy **cả khu rừng** bên cạnh thực thi.

## Review bằng lấy mẫu và full autopilot   ^[lauren-tan-30-agents-overnight-prs#p10]

- Không nếm từng món: không nên đến mức không bao giờ nếm nữa, nhưng ở quy mô nhiều nhà hàng thì **lấy mẫu** và nghĩ về quy trình. Giống **giám sát chất lượng nhà máy**: mỗi ngày xem chất lượng PR, soi kỹ code agent viết, tìm chỗ kém hiệu quả và pattern xấu.
- Một lần lẻ thì có thể không cần sửa. Nhiều agent cùng đi một đường tắt, lan cùng một workaround thì **sửa môi trường** (skill, ràng buộc, lint, type system), không sửa agent đó. Làm đủ nhiều lần thì môi trường ràng buộc và dẫn dắt tốt tới mức có thể rời đi — "giấc mơ".
- Bà nói rất khó đạt và không bán như thứ dễ có bằng pstack; cần nhiều thời gian suy nghĩ có chủ đích về guardrail để agent làm đúng mặc định.
- "Dark factory"? Theo nghĩa agent tự merge và làm 24/7 khi bà ngủ thì có:
  - Hơn **10 chief of staff agent**, mỗi cái một mảng: hiệu năng ứng dụng desktop Grok Bot, sửa bug người dùng báo, thử viết lại thành ứng dụng native bằng ngôn ngữ khác (đồ chơi).
  - Bà **review PR sau khi đã land**.
- **"Full autopilot"** trong pstack kích hoạt vòng verification nghiêm ngặt:
  - Sinh nhiều **verifier agent cho mỗi PR**, chúng **fuzz**: chạy ứng dụng, click như người thật, tìm regression và bug, tự sửa, lặp tới khi PR đủ để land.
  - Tốn token, chỉnh được (10 verifier xuống 1, hoặc chỉ bảo agent tự verify).
- Thứ cho bà tự tin để agent tự merge là **verification + môi trường**. Sáng xem commit history, thấy vấn đề thì revert, sửa, thêm lint rule. Ngày đầu bật rất sợ gây sev qua đêm; nay "ngủ ngon hơn".
- Người phỏng vấn: dark factory theo nghĩa vibe coding gốc của Karpathy là quên code tồn tại. Cách của Lauren ngược lại: code và môi trường thiết yếu, rác vào rác ra. Họ thống nhất giống "**công tắc dimmer**" — chỗ tối, chỗ sáng; ẩn dụ nhà hàng hợp hơn vì chủ nhà hàng vẫn ghé nếm. **Lấy mẫu thay vì chặn (blocking)**.

## One-way door và tính kiểm chứng được   ^[lauren-tan-30-agents-overnight-prs#p11]

- Câu hỏi: với môi trường coi trọng bảo mật (y tế, luật, tài chính), một số PR là **two-way door** (merge rồi revert rẻ), một số là **one-way door** (mất dữ liệu, không quay lại được). Nếu phần lớn PR là one-way door thì sao?
- Trả lời: tất cả quay về **chất lượng verification** lấy được từ agent. Ở domain **kiểm chứng được** thì dễ hơn, one-way door gần như thành two-way door. Domain rất khó kiểm chứng bằng chương trình thì rất khó đạt mức này.
- Software engineering kiểm chứng được trong nhiều trường hợp (không phải tất cả); một phần toán học cũng vậy (vd chứng minh).
- Bà không có câu trả lời đầy đủ, ngành phải tự tìm ra. Hy vọng và dự đoán: thêm nhiều **ngôn ngữ lập trình hướng agent**, như **Bend** — kết hợp lập trình với **chứng minh** (formal verification: chứng minh toán học code đúng, nhất là code viết theo kiểu functional). Trước đây phải viết proof bằng ngôn ngữ riêng như **Lean**, **TLA+** rồi dùng solver kiểm mọi trường hợp (không race condition…).
- Nếu proof cho thấy đúng thì cứ merge. Nhưng không phải domain nào cũng kiểm chứng được.

## Skill là quy trình   ^[lauren-tan-30-agents-overnight-prs#p12]

- Người phỏng vấn: skill là **quy trình biến thành chữ**. Hỏi cách kết hợp pstack với skill của mình thành quy trình riêng.
- Lauren nhắc mẹo của người phỏng vấn: **đọc lại transcript cũ**, tìm chỗ phải sửa hoặc can thiệp agent lặp đi lặp lại, rút bài học thành **skill tái dùng** để agent không lặp lỗi. Hai bộ skill bổ trợ nhau; skill chỉ là tiếng Anh/Markdown, ghép tùy ý.
- "Ai cũng nên có **bộ dao của riêng mình**": đầu bếp đổi nhà hàng mang dao theo. Niềm tin là **tin công cụ của mình**; mài và hiểu thật kỹ thì làm được việc lớn. Mỗi người một bộ khác nhau, vd ghép "Grill Me with Docs" hay "Wayfinder" của người phỏng vấn với các skill thực thi trong pstack.
- Khuyến khích bảo agent rà các pattern, lần phải can thiệp, đề xuất **lint rule hoặc skill mới**. Chat cũ là "kho báu context": quy trình thật đã hiện thực hóa, không phải ý niệm trừu tượng.
- Skill **Recall** trong pstack ra đời như vậy: khi làm virtualization cho ứng dụng Cursor có nhiều bug, mỗi chat mới lại muốn mang context của chat trước. Recall nén workflow "đi đọc các chat này" thành skill.
- Skill năm ngoái nhiều chi tiết cài đặt (script, lệnh cụ thể); với model mới có thể xóa phần đó, tập trung vào **workflow** — skill thành chuỗi bước của một quy trình thật, ngày càng **nhỏ và gọn**.
- Skill rất dễ uốn, "chỉ là ngôn ngữ", vd ghép Wayfinder với "potato mode" thành mode riêng. Người phỏng vấn: nếu có "phép màu" thì nằm ở từ ngữ được chọn và suy nghĩ đã biến quy trình trừu tượng thành ngôn ngữ.

## Liên kết
- [[#Leo thang niềm tin]] **PREREQUISITE_OF** → [[#Inner loop, outer loop và 2.500 PR]] — phải tin agent trước khi mở rộng
- [[#Verification là skill quan trọng nhất]] **PREREQUISITE_OF** → [[#Review bằng lấy mẫu và full autopilot]] — verification + môi trường cho phép agent tự merge
- [[#Tách phần tất định ra CLI]] **DETAILS** → [[#Verification là skill quan trọng nhất]] — CLI bên trong skill verification
- [[#Môi trường và codebase ràng buộc]] **PREREQUISITE_OF** → [[#Inner loop, outer loop và 2.500 PR]] — môi trường là điều kiện tiên quyết của khối lượng PR
- [[#Grok Bot và coordinator agent]] **DETAILS** → [[#Inner loop, outer loop và 2.500 PR]] — công cụ cụ thể cho outer loop và inner loop
- [[#Gardening và hàng đợi pattern]] **DETAILS** → [[#Inner loop, outer loop và 2.500 PR]] — nguồn PR ngoài bug report
- [[#Review bằng lấy mẫu và full autopilot]] **USES** → [[#Môi trường và codebase ràng buộc]] — lỗi lặp lại được sửa bằng cách sửa môi trường
- [[#One-way door và tính kiểm chứng được]] **CONTRASTS_WITH** → [[#Review bằng lấy mẫu và full autopilot]] — tự merge chỉ khả thi khi domain kiểm chứng được
- [[#Skill là quy trình]] **USES** → [[#Môi trường và codebase ràng buộc]] — biến lần can thiệp lặp lại thành lint rule hoặc skill
- [[#Ẩn dụ bếp Michelin]] **EXPLAINS** → [[#Leo thang niềm tin]] — từ đầu bếp tại gia tới bếp trưởng

## Key Takeaways
- Then chốt không phải chạy nhiều agent mà làm một agent đủ đáng tin; verification ("tay và mắt") là skill quan trọng nhất.
- Đưa phần tất định vào CLI/script/codemod, để agent chỉ làm phần cần phán đoán.
- Việc mới của kỹ sư là môi trường: codebase chỉ có một cách làm (Dune), mỗi lỗi agent lặp lại thành lint rule.
- Nối outer loop (Grok Bot, connector, routine) với inner loop (Cursor Projects, coordinator agent) để agent tự lấy context.
- Review bằng lấy mẫu; "full autopilot" sinh verifier agent fuzz từng PR để agent tự merge qua đêm, trong domain kiểm chứng được.
- Skill là quy trình thành chữ; rút từ transcript cũ, ngày càng nhỏ và tập trung vào workflow.

## Liên quan
- [[trusted-agent-environment]] — cùng diễn giả Lauren Tan, cùng các chủ đề Dune, lint rule thay comment, verification và nền móng trước software factory (bài nói *All Code Is Slop*)

## Nguồn
- [[lauren-tan-30-agents-overnight-prs]] (silver) — https://www.youtube.com/watch?v=6hxp0SpGxz8
