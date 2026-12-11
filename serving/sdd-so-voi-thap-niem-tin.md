---
question: "Spec-driven development (SDD) và tháp niềm tin (the poteto pyramid) giống và khác nhau ở đâu?"
asked: 2026-11-25
topics: [ai-coding-agents]
based_on:
  - ai-coding-agents/spec-driven-development#Tóm tắt nhanh  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Định nghĩa  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Vì sao SDD quan trọng  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Vòng lặp 4 pha  (2026-11-25)
  - ai-coding-agents/spec-driven-development#EARS notation  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Constitution  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Lỗi thường gặp  (2026-11-25)
  - ai-coding-agents/spec-driven-development#Best practices  (2026-11-25)
  - ai-coding-agents/trusted-agent-environment#Tháp niềm tin  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Slide the poteto pyramid  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Thay comment bằng lint rule  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Runtime verification và feature map  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Kết quả  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Nền móng trước software factory  (2026-12-02)
---

# SDD và tháp niềm tin: giống và khác

Cả hai đều giới hạn agent và kiểm tra nó có làm đúng ý định không. Khác ở chỗ **SDD lấy spec làm nguồn sự thật và cho người review ở mọi ranh giới pha**, còn **tháp niềm tin ưu tiên kiểm tra tất định trong code và verification, tiến tới để agent tự merge phần lớn PR**.

Số liệu và nhận định là của từng nguồn: bài blog BCMS (SDD) và bài nói của Lauren Tan (tháp niềm tin).

## Giống nhau

| Điểm chung | SDD | Tháp niềm tin |
| --- | --- | --- |
| Vấn đề | Agent tạo code trông hợp lý nhưng lệch ý định, xuống cấp khi dự án lớn | Code đến liên tục; workaround, tech debt dễ bị agent kế tiếp sao chép |
| Giới hạn agent | Agent lặp lại trong giới hạn của spec | Codebase và static analysis giới hạn điều agent làm được, buộc nó mặc định làm đúng |
| Kiểm chứng ý định | Mỗi task kết thúc bằng bước kiểm theo acceptance criteria | Verification kiểm tra agent có hiểu mục tiêu và ý định không |
| Làm nền trước | Constitution trước spec đầu tiên, spec trước code | Cải thiện codebase và verification trước khi tự động hóa |
| `AGENTS.md` | Một nơi thường lưu constitution | Thuộc tầng prose |

## Khác nhau

| | SDD | Tháp niềm tin |
| --- | --- | --- |
| Trọng tâm | Spec là nguồn sự thật, code sinh lại được từ spec | Codebase là một trong những đầu vào lớn nhất, phải giữ sạch nhất có thể |
| Luật nằm ở đâu | Constitution, viết bằng câu EARS ubiquitous | Ưu tiên kiểm tra tất định trong code; prose một ít, cho việc cần phán đoán |
| Khi phải sửa | Có bug hoặc yêu cầu tính năng: sửa spec trước | Mỗi lần sửa agent: thành kiểm tra tất định, hoặc loại bỏ cả loại vấn đề bằng API design và kiến trúc |
| Con người review | Ở mọi ranh giới pha (spec, plan, tasks, implementation) | Review thu lại thành xem artifact của verification; phần lớn code sản phẩm không còn cần review sâu |
| Merge | Để agent đi từ prompt tới PR đã merge mà không ai review là vibe coding đội lốt | Làm đủ nhiều kiểm tra thì có thể để agent tự merge phần lớn PR |
| Số liệu nêu ra | Làm đúng ngay lần đầu trên task không tầm thường cao hơn khoảng 3–10× | 11.000 PR trong một tháng, khoảng 0,5% bị revert |

Hai số liệu đo hai thứ khác nhau.

## Chỗ gold không ghi

- Cách kết hợp hai phương pháp.
- Spec của SDD thuộc tầng nào của tháp (slide chỉ xếp rules, skills, AGENTS.md vào prose).
- Nguồn nào so sánh trực tiếp hai phương pháp; bảng trên đặt các ý trong gold cạnh nhau.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

Khi AI viết phần lớn code, cần cách để nó làm đúng điều mình muốn. Hai phương pháp trả lời theo hai hướng: một bên viết rõ yêu cầu và cho người duyệt từng bước; một bên đặt luật cho máy tự chặn lỗi và bắt AI chứng minh kết quả.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Agent | Chương trình AI tự viết và sửa code |
| SDD | Cách làm phần mềm trong đó bản đặc tả có version là nguồn sự thật |
| Spec | Bản đặc tả: hệ thống phải làm gì, giới hạn gì, lưu cùng code |
| EARS | Các mẫu câu để viết yêu cầu kiểm thử được, ví dụ "Hệ thống phải ghi lại mọi lần đăng nhập" |
| Constitution | Luật chung cấp dự án mà mọi spec và hành động của agent phải theo |
| Acceptance criteria | Phát biểu kiểm thử được mà code phải thỏa |
| Kiểm tra tất định | Kiểm tra nằm trong code, tái lập được |
| Lint rule | Luật để máy tự bắt lỗi khi viết code |
| Verification | Chạy thử hoặc kiểm chứng để tìm lỗi và xem agent có hiểu đúng ý không |
| Prose | Lời dặn viết bằng văn bản cho agent |
| PR / merge / revert | Gói thay đổi code / nhận vào sản phẩm / rút lại |
| Vibe coding | Ra lệnh bằng lời rồi nhận mọi thứ AI tạo ra |

### Từng bước bằng lời thường

1. Giống: cả hai không để AI tự do, đều đặt giới hạn và có bước kiểm tra AI làm đúng ý chưa.
2. Giống: cả hai bảo làm nền trước (luật và yêu cầu, hoặc code sạch và cách kiểm tra) rồi mới để AI làm nhiều.
3. Khác: SDD coi bản yêu cầu là gốc, đổi gì thì sửa bản yêu cầu trước. Tháp niềm tin chú trọng giữ code sạch, vì AI sao chép những gì nó thấy.
4. Khác: SDD viết luật thành câu chữ theo mẫu. Tháp niềm tin ưu tiên luật máy tự kiểm tra, vì nằm trong code thì đáng tin hơn.
5. Khác: SDD cần người duyệt ở mọi bước. Tháp niềm tin để người xem bằng chứng, và khi nền đủ tốt thì cho AI tự đưa phần lớn thay đổi vào sản phẩm.

## Dựa trên
- [[spec-driven-development#Tóm tắt nhanh]] — vấn đề SDD phản ứng, số liệu 3–10×
- [[spec-driven-development#Định nghĩa]] — spec là nguồn sự thật, sửa spec trước
- [[spec-driven-development#Vì sao SDD quan trọng]] — lệch ý định, không kiểm chứng được
- [[spec-driven-development#Vòng lặp 4 pha]] — kiểm chứng mỗi task, review ở ranh giới pha
- [[spec-driven-development#EARS notation]] — constitution viết bằng EARS, ví dụ câu EARS
- [[spec-driven-development#Constitution]] — nơi lưu, phạm vi áp dụng
- [[spec-driven-development#Lỗi thường gặp]] — không có điểm kiểm của con người
- [[spec-driven-development#Best practices]] — constitution trước
- [[trusted-agent-environment#Tháp niềm tin]] — vai trò các tầng, codebase là đầu vào
- [[trusted-agent-environment#Slide the poteto pyramid]] — AGENTS.md ở tầng prose
- [[trusted-agent-environment#Thay comment bằng lint rule]] — sửa agent thành kiểm tra tất định, tự merge
- [[trusted-agent-environment#Runtime verification và feature map]] — review thu lại thành xem artifact
- [[trusted-agent-environment#Kết quả]] — 11.000 PR, khoảng 0,5% revert
- [[trusted-agent-environment#Nền móng trước software factory]] — làm nền trước, không cần review sâu

## Câu hỏi liên quan
- [[thap-niem-tin-tung-tang]] — từng tầng của tháp niềm tin
- [[all-code-is-slop-y-chinh]] — các ý chính của bài nói
