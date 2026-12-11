---
topic: ai-coding-agents
sources: [spec-driven-development-2026-guide#s1-s13, spec-driven-development-2026-guide#s39-s41, spec-driven-development-2026-guide#s43-s49, spec-driven-development-2026-guide#s51-s52]
updated: 2026-11-25
---

# Spec-driven development (SDD): khái niệm và cách làm

Spec-driven development (SDD) là phương pháp phát triển phần mềm trong đó bản đặc tả (spec) có version, thực thi được, là nguồn sự thật duy nhất; code là sản phẩm sinh ra từ spec. Bài này tổng hợp phần khái niệm của hướng dẫn trên blog BCMS (Momčilo Popov, 2026-05-11): định nghĩa, so sánh với vibe coding / TDD / BDD / waterfall, vòng lặp 4 pha, EARS, constitution, lỗi thường gặp và best practices. Công cụ và quy trình từng công cụ nằm ở [[sdd-tools-and-workflows]]. Các số liệu và nhận định dưới đây là của bài viết nguồn.

## Tóm tắt nhanh   ^[spec-driven-development-2026-guide#s1]

- Trình tự: team (hoặc AI coding agent) viết spec chi tiết mô tả hệ thống phải làm **gì** → rút ra kế hoạch hiện thực → chia thành các task nguyên tử → sau đó mới sinh code. Spec luôn "sống": khi yêu cầu đổi, sửa spec rồi sinh lại phần code liên quan.
- SDD xuất hiện năm 2025, phản ứng với kiểu thất bại của "vibe coding" bằng LLM: agent tạo code trông hợp lý nhưng lệch ý định, bịa API và xuống cấp khi dự án lớn lên. Đến 2026, các công cụ lớn đều có phiên bản SDD riêng: GitHub Spec Kit, AWS Kiro, Claude Code, Cursor, OpenSpec, BMAD, Tessl, Google Antigravity.

| Ý               | Nội dung                                                                                                                                         |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Là gì           | Spec là artifact, code là kết quả build, giống file `.c` biên dịch ra binary                                                                     |
| Vì sao lúc này  | AI coding agent mạnh nhưng không biết ngữ cảnh; spec chính xác cho chúng ràng buộc để ra code chạy được mà không lệch                            |
| 4 pha           | Specify → Plan → Tasks → Implement, mỗi pha có điểm kiểm của con người                                                                           |
| Công cụ dẫn đầu | GitHub Spec Kit (mã nguồn mở, không phụ thuộc model), AWS Kiro (agentic IDE), Claude Code skills, Cursor Plan Mode, OpenSpec, BMAD-METHOD, Tessl |
| Ký pháp         | EARS (Easy Approach to Requirements Syntax): 5 mẫu câu biến yêu cầu mơ hồ thành phát biểu kiểm thử được, AI đọc được                             |
| Kết quả         | Tỷ lệ agent làm đúng ngay lần đầu trên task không tầm thường cao hơn khoảng 3–10×, theo báo cáo của người dùng sớm từ GitHub và AWS              |

## Định nghĩa   ^[spec-driven-development-2026-guide#s2] ^[spec-driven-development-2026-guide#s3] ^[spec-driven-development-2026-guide#s43]

SDD coi bản đặc tả viết ra là artifact chính, thực thi được của dự án; code là đầu ra có thể sinh lại từ spec bởi con người, AI agent hoặc cả hai. Spec ghi **ý định, hành vi, edge case và yêu cầu phi chức năng** dưới dạng có cấu trúc mà cả người và mô hình ngôn ngữ đọc và hành động được. Bài viết so sánh với nguyên tắc structured content: thông tin dễ tái sử dụng và đáng tin hơn khi theo một mô hình rõ ràng.

Trong quy trình SDD, spec:

1. **Có version**, nằm cạnh code, thường trong thư mục `specs/` hoặc `.specify/` cùng repo.
2. **Là nguồn sự thật.** Khi có bug hoặc yêu cầu tính năng, sửa spec trước; code được sinh lại hoặc chỉnh theo.
3. **Có cấu trúc.** Dùng schema cố định: user story, acceptance criteria theo EARS, ràng buộc kiến trúc, "constitution" gồm luật toàn dự án; không phải văn xuôi tự do.
4. **Thực thi được** theo nghĩa agent chạy được từ nó: đọc spec, sinh kế hoạch, chia task, viết code và kiểm tra kết quả theo acceptance criteria ban đầu.

Cách này đảo ngược luồng truyền thống: yêu cầu là file Word bị ném qua tường, code trở thành sự thật, spec mục nát trong một sprint. Trong SDD, spec sống trong repo, tiến hóa cùng dự án, và code có thể bị dỡ bỏ rồi dựng lại từ spec.

**Bản ngắn:** phương pháp phần mềm trong đó đặc tả có version, có cấu trúc (không phải code) là nguồn sự thật; con người và AI coding agent sinh hoặc bảo trì code theo đặc tả đó.

**Trong bối cảnh AI:** viết spec có cấu trúc, có version **trước khi** gọi AI coding agent để agent có mục tiêu, ràng buộc và acceptance criteria rõ ràng. Nó thay kiểu prompt tùy hứng ("vibe coding") bằng vòng lặp Spec → Plan → Tasks → Implement, chạy bằng công cụ như GitHub Spec Kit, AWS Kiro hoặc Claude Code skills.

## Vì sao SDD quan trọng   ^[spec-driven-development-2026-guide#s4] ^[spec-driven-development-2026-guide#s5]

SDD phản ứng trực tiếp với ba kiểu thất bại lộ ra khi LLM coding agent phổ biến trong 2024–2025:

| Kiểu thất bại | Mô tả |
| --- | --- |
| Intent drift (lệch ý định) | Prompt như "add login" thiếu đặc tả trầm trọng; model chọn mặc định hợp lý nhưng hiếm khi đúng điều team muốn |
| Context decay (phai ngữ cảnh) | Khi codebase vượt context window hiệu dụng của agent, nó quên quyết định cũ và âm thầm mâu thuẫn với chúng |
| Unverifiable output (không kiểm chứng được) | Không có acceptance criteria rõ ràng thì không biết code "đúng" hay chưa; code review kéo dài vô tận |

Một spec chính xác xử lý cả ba: nó là lớp còn thiếu giữa ý định con người và việc máy thực thi. Câu lặp lại trong các bài của GitHub và AWS 2025–2026: *"the spec is the prompt."*

Số liệu bài viết dẫn:

- **GitHub**: team dùng Spec Kit trong dự án nội bộ có ít hơn khoảng một bậc độ lớn (order of magnitude) các chu kỳ "regenerate from scratch" so với prompt tùy hứng.
- **AWS Kiro**: có case khách hàng thật, tính năng 40 giờ được giao trong dưới 8 giờ công của con người khi viết spec trước.
- **DeepLearning.AI**: ra khóa ngắn "Spec-Driven Development with Coding Agents" cuối 2025, do Sandeep Dinesh dạy; bài viết coi đây là dấu hiệu phương pháp đã từ thử nghiệm thành phổ biến.

## SDD và vibe coding   ^[spec-driven-development-2026-guide#s6] ^[spec-driven-development-2026-guide#s51]

"Vibe coding" (thuật ngữ Andrej Karpathy phổ biến đầu 2025) là prompt agent bằng ngôn ngữ tự nhiên rồi nhận mọi thứ nó tạo ra. Nhanh với prototype, tệ khi mở rộng quy mô.

| | Vibe coding | SDD |
| --- | --- | --- |
| Nguồn sự thật | Code sinh ra | Spec có version |
| Hợp nhất với | Script dùng một lần, prototype, demo | Code production, dự án nhiều tháng, làm theo team |
| Kiểu thất bại | Lệch âm thầm, API bịa, mất ngữ cảnh | Đặc tả quá mức, khởi động chậm, spec mục nếu không bảo trì |
| Khả năng review | Diff code (người không viết) | Diff spec (người viết) |
| Mức tự chủ của agent | Cao nhưng dễ vỡ | Cao và có giới hạn |
| Onboard kỹ sư mới | Đọc code, chúc may mắn | Đọc spec, rồi đọc code |

- Ví von: vibe coding so với SDD giống "gõ thẳng vào terminal" so với shell script và triển khai tự động có version.
- **SDD không thay vibe coding; hai cách bổ sung nhau.** Vibe coding cho prototype, script bỏ đi, khám phá. SDD cho code production, dự án nhiều tháng và mọi thứ nhiều người bảo trì.
- Mẫu hình đa số team đi tới: vibe-code một spike, chắt lọc kết quả thành spec, rồi làm bản production theo spec.
- Bài viết cho rằng đây cũng là lý do các team so sánh nền tảng AI coding với page builder truyền thống khi chọn công cụ cho quy trình sẵn sàng production.

## SDD, TDD và BDD   ^[spec-driven-development-2026-guide#s7] ^[spec-driven-development-2026-guide#s44]

| | TDD | BDD | SDD |
| --- | --- | --- | --- |
| Artifact chuẩn | Unit test đang fail | Kịch bản Gherkin (Given/When/Then) | Spec có version + tiêu chí EARS |
| Trình tự | Test → Code → Refactor | Scenario → Step defs → Code | Spec → Plan → Tasks → Code (thường do agent) |
| Người thực thi chính | Developer | Developer + QA | Developer + agent |
| Trọng tâm | Đúng đắn của code ở mức unit | Hành vi và cộng tác từ góc nhìn người dùng | Yêu cầu rõ ràng và truy vết được trước khi code |

- TDD: "viết test trước". BDD: "viết hành vi trước, bằng ngôn ngữ nghiệp vụ". SDD: "viết toàn bộ spec trước (hành vi, kiến trúc, edge case, ràng buộc) và để agent tạo code, test, tài liệu từ đó".
- SDD bao trùm một phần BDD: acceptance criteria kiểu EARS về bản chất là người anh em chặt chẽ hơn của Gherkin.
- Quy trình SDD tốt vẫn sinh unit test và integration test, nhưng sinh **từ** spec chứ không ngược lại; đa số quy trình SDD vẫn cho ra test kiểu TDD.
- SDD rộng hơn TDD (gồm kiến trúc, NFR, ràng buộc) và được thiết kế để AI agent thực thi; TDD là vòng lặp gọn chỉ của developer.

## SDD và waterfall   ^[spec-driven-development-2026-guide#s45]

SDD **không phải** waterfall. Waterfall khóa spec ở đầu một pha nhiều tháng và không khuyến khích thay đổi. SDD coi spec là artifact sống, có version, được sửa liên tục và sinh lại code khi thay đổi. Spec nằm cùng repo với code, trong cùng các PR.

## Vòng lặp 4 pha   ^[spec-driven-development-2026-guide#s8] ^[spec-driven-development-2026-guide#s9] ^[spec-driven-development-2026-guide#s10] ^[spec-driven-development-2026-guide#s11] ^[spec-driven-development-2026-guide#s12]

![[raw/attachments/2c5d7c0e788c696e652ba2d0ac2483bc_MD5.webp]]

GitHub Spec Kit, Kiro, OpenSpec, BMAD đều hội tụ về cùng vòng lặp 4 pha; tên khác nhau, cấu trúc giống hệt.

**Pha 1 — Specify ("cái gì" và "vì sao").** Bạn (hoặc agent ở chế độ phỏng vấn) viết spec gồm:
- **User story**: *"As a [role], I want [capability], so that [outcome]."*
- **Acceptance criteria theo EARS**: phát biểu kiểm thử được, không mơ hồ.
- **Yêu cầu chức năng**: hệ thống phải làm gì.
- **Yêu cầu phi chức năng**: ngân sách hiệu năng, mục tiêu accessibility, ràng buộc bảo mật, observability.
- **Ngoài phạm vi (out-of-scope)**: hệ thống **không** làm gì, để giới hạn agent.

Đây là pha chậm nhất và quan trọng nhất; thời gian bỏ ra được hoàn lại 10× về sau.

**Pha 2 — Plan ("làm thế nào").** Agent (hoặc người + agent) dịch spec thành kế hoạch kỹ thuật:
- Lựa chọn kiến trúc và lý do.
- Data model và schema.
- API contract.
- Chọn thư viện, framework, theo ràng buộc của constitution (ví dụ *"no new runtime dependencies without an ADR"*).
- Chiến lược migration nếu động tới code có sẵn.

Đầu ra là `plan.md` (hoặc tương đương) commit cạnh spec.

**Pha 3 — Tasks ("theo thứ tự nào").** Kế hoạch được chia thành task nguyên tử, giao độc lập được. Mỗi task có:
- Một mục tiêu duy nhất.
- Đầu vào (file cần đọc, spec liên quan).
- Đầu ra (file tạo/sửa, test phải viết).
- Một phép kiểm nghiệm thu.

Danh sách task tốt giống checklist mà kỹ sư junior làm được, vì agent về thực chất là một kỹ sư junior nhanh.

**Pha 4 — Implement ("bắt đầu").** Agent làm lần lượt từng task. Mỗi task kết thúc bằng bước kiểm chứng: code có thỏa acceptance criteria không? Nếu chưa, agent lặp lại, **trong giới hạn của spec**, không chạy tự do.

**Con người review ở mọi ranh giới pha:** spec được review trước plan, plan trước tasks, tasks trước implementation. Điều này làm SDD dự đoán được.

## EARS notation   ^[spec-driven-development-2026-guide#s13] ^[spec-driven-development-2026-guide#s47]

EARS (Easy Approach to Requirements Syntax) do Alistair Mavin và cộng sự tạo ra ở Rolls-Royce năm 2009. Nó tạo yêu cầu đủ rõ ràng để LLM hành động. Mọi công cụ SDD lớn dùng EARS (hoặc bản gần giống) cho acceptance criteria, vì cấu trúc dễ phân tích và kiểm chứng cho cả người và LLM.

| Mẫu | Cú pháp | Ví dụ |
| --- | --- | --- |
| Ubiquitous (luôn đúng) | (bài không ghi cú pháp, chỉ ghi "always true") | *"The system shall log every authentication attempt."* |
| Event-driven (theo sự kiện) | WHEN [trigger] THE [system] SHALL [response] | *"WHEN a user submits the login form THE system SHALL validate credentials against the auth provider."* |
| State-driven (theo trạng thái) | WHILE [state] THE [system] SHALL [behavior] | *"WHILE a sync is in progress THE system SHALL display a non-dismissable progress indicator."* |
| Unwanted behavior (hành vi không mong muốn) | IF [condition] THEN THE [system] SHALL [response] | *"IF credential validation fails three times in 60 seconds THEN THE system SHALL lock the account for 15 minutes."* |
| Optional features (tính năng tùy chọn) | WHERE [feature is included] THE [system] SHALL [behavior] | *"WHERE multi-factor authentication is enabled THE system SHALL require a TOTP code after password validation."* |

Vì sao quan trọng với AI agent: mỗi mẫu rút về một khẳng định duy nhất, kiểm thử được, không mơ hồ về phạm vi, trigger hay phản hồi. Agent đọc một yêu cầu EARS, sinh code và viết test kiểm chứng mà không phải đoán.

File "constitution" ở trung tâm của GitHub Spec Kit và BMAD về bản chất là danh sách câu EARS dạng ubiquitous về chính dự án: *"The system shall use TypeScript strict mode. The system shall reject PRs that lower test coverage. The system shall avoid runtime dependencies on unmaintained packages."*

## Constitution   ^[spec-driven-development-2026-guide#s48]

Constitution là tài liệu luật cấp dự án mà mọi spec, plan và hành động của agent phải tuân theo. Nó chứa các quyết định bền vững của team (ngôn ngữ, framework, testing, accessibility, bảo mật, chính sách dependency), viết dưới dạng câu EARS ubiquitous. Thường lưu ở `AGENTS.md` tại gốc repo hoặc `.specify/memory/constitution.md`, và commit vào version control.

## Nguồn gốc   ^[spec-driven-development-2026-guide#s46]

Không có một người phát minh duy nhất. SDD hiện đại hướng AI hình thành năm 2025 quanh:
- GitHub Spec Kit (mở mã nguồn tháng 9/2025).
- AWS Kiro (ra mắt tháng 7/2025).
- Framework cộng đồng BMAD-METHOD.
- Các bài viết trước đó về intent-based programming.

EARS do Alistair Mavin tạo ra ở Rolls-Royce năm 2009. Loạt bài "Exploring Gen AI" của Martin Fowler cho lĩnh vực này bộ từ vựng hiện đại.

## Áp dụng cho dự án có sẵn   ^[spec-driven-development-2026-guide#s49]

Dùng được:
1. Viết constitution ghi lại quy ước hiện có của dự án (bài tập một giờ với agent ở chế độ phỏng vấn).
2. Áp SDD cho tính năng mới, để nguyên code cũ.
3. Dần dần bổ sung spec cho các vùng code giá trị cao.

## Lỗi thường gặp   ^[spec-driven-development-2026-guide#s39]

| Lỗi | Cách tránh |
| --- | --- |
| Đặc tả quá mức | Không đặc tả chi tiết hiện thực ("use a Map instead of an Object"); đặc tả **hành vi và ràng buộc**, để pha plan lo hiện thực |
| Đặc tả thiếu | "It should work well" không phải yêu cầu; không viết theo EARS thì không tính |
| Bỏ qua constitution | Thiếu luật cấp dự án thì mỗi spec lại bàn lại cùng những quyết định |
| Coi spec là bất biến | Spec tiến hóa: khi đổi hành vi, sửa spec trước, code sau |
| Không có điểm kiểm của con người | Để agent đi từ prompt tới PR đã merge mà không ai review là vibe coding đội lốt |
| Spec ở Notion, code ở Git | Spec phải nằm trong repo, version cùng code, nếu không sẽ mục |

## Best practices   ^[spec-driven-development-2026-guide#s40]

1. **Một tính năng = một thư mục spec**: `specs/NNN-feature-name/{spec.md, plan.md, tasks.md}`.
2. **Constitution trước**: commit `AGENTS.md` (hoặc `.specify/memory/constitution.md`) trước khi viết spec đầu tiên.
3. **Dùng EARS cho acceptance criteria**, mọi lần.
4. **Review ở ranh giới pha**: không nhảy từ spec sang code.
5. **Giữ spec ngắn**: 1–3 trang; dài hơn thì tách.
6. **Đặc tả cả phần không làm**: "out of scope" quan trọng như "in scope".
7. **Dẫn spec trong commit và PR**: `feat(auth): magic link, refs specs/004-magic-link/spec.md`.
8. **Chạy một lượt `/clarify`**: để agent nêu chỗ mơ hồ trước khi nó đoán.
9. **Dùng checklist**: lệnh `/checklist` của Spec Kit tạo kiểm tra trước khi làm (bảo mật, accessibility, observability) theo spec của bạn.
10. **Coi spec là tài liệu bền**: nó sống lâu hơn code sinh ra từ nó; agent và người sau này đọc nó như tài liệu tham chiếu chuẩn.

## Tương lai của SDD   ^[spec-driven-development-2026-guide#s41]

Câu trả lời của tác giả: **đúng với một số phần mềm, không phải tất cả**.

- Với code production (cho người dùng, khách hàng, môi trường bị quản lý), tác giả dự báo SDD thành mặc định trong 24 tháng. Lý do kinh tế: thêm một giờ viết spec tiết kiệm ba ngày agent loay hoay và ba tuần code review.
- Với code khám phá, bỏ đi hoặc dùng một lần, vibe coding vẫn nhanh và vui hơn; SDD bổ sung chứ không thay thế. Kỹ sư trưởng thành năm 2027 sẽ vibe-code prototype và spec-drive mọi thứ được giao.
- SDD là cầu nối biến AI coding agent từ demo ấn tượng thành đồng đội đáng tin. Bài dẫn lời một kỹ sư GitHub: *"You can't ship the spec we don't have."*

## Bước tiếp theo   ^[spec-driven-development-2026-guide#s52]

Chọn một tính năng nhỏ định giao trong tuần, dành 30 phút viết thành spec kiểu Spec Kit với acceptance criteria EARS, rồi chạy qua Claude Code hoặc Cursor; so với trải nghiệm vibe-code tương đương. Phần còn lại của mục này là link tới các bài khác của BCMS (workflow AI với MCP, structured content, tối ưu Next.js) và giới thiệu sản phẩm.

## Liên kết
- [[#EARS notation]] **DETAILS** → [[#Vòng lặp 4 pha]] — cú pháp của acceptance criteria viết ở pha Specify
- [[#Constitution]] **USES** → [[#EARS notation]] — constitution viết bằng câu EARS ubiquitous
- [[#Vòng lặp 4 pha]] **USES** → [[#Constitution]] — pha Plan chọn thư viện, framework theo ràng buộc của constitution
- [[#Vòng lặp 4 pha]] **EXPLAINS** → [[#Định nghĩa]] — cách agent chạy từ spec: spec → plan → tasks → code
- [[#SDD và vibe coding]] **CONTRASTS_WITH** → [[#Định nghĩa]] — nguồn sự thật là code so với spec
- [[#SDD, TDD và BDD]] **CONTRASTS_WITH** → [[#Định nghĩa]] — artifact chuẩn khác nhau
- [[#SDD và waterfall]] **CONTRASTS_WITH** → [[#Định nghĩa]] — spec khóa so với spec sống
- [[#Áp dụng cho dự án có sẵn]] **USES** → [[#Constitution]] — bước đầu là viết constitution từ quy ước hiện có
- [[#Constitution]] **PREREQUISITE_OF** → [[#Best practices]] — constitution phải commit trước spec đầu tiên
- [[#Best practices]] **DETAILS** → [[#Vòng lặp 4 pha]] — cấu trúc thư mục, review ở ranh giới pha
- [[#Lỗi thường gặp]] **CONTRASTS_WITH** → [[#Best practices]] — bỏ constitution, bỏ review, spec bất biến là mặt trái của các practice

## Key Takeaways
- Spec (có version, có cấu trúc, cùng repo) là nguồn sự thật; đổi yêu cầu thì sửa spec trước, code sau.
- Bốn pha Specify → Plan → Tasks → Implement, con người review ở mọi ranh giới pha.
- EARS có 5 mẫu câu, mỗi mẫu là một khẳng định kiểm thử được; constitution là tập câu EARS ubiquitous cấp dự án.
- SDD và vibe coding bổ sung nhau: vibe-code spike → chắt lọc thành spec → làm production theo spec.
- Spec ngắn 1–3 trang, đặc tả hành vi và ràng buộc, ghi rõ ngoài phạm vi, không đặc tả chi tiết hiện thực.

## Liên quan
- [[sdd-tools-and-workflows]] — công cụ SDD và quy trình cụ thể với Claude Code, GitHub Copilot, Cursor, cùng nguồn
- [[trusted-agent-environment]] — cùng bàn cách làm đầu ra của coding agent kiểm chứng được và cùng nhắc `AGENTS.md`: bên đó dùng kiểm tra tất định (lint, kiến trúc) và verification thay cho review sâu của con người

## Nguồn
- [[spec-driven-development-2026-guide]] (silver) — https://www.thebcms.com/blog/spec-driven-development/
