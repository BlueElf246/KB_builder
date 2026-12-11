---
question: "Trong bài All Code Is Slop, từng tầng của tháp ngược (the poteto pyramid) là gì?"
asked: 2026-11-25
topics: [ai-coding-agents]
based_on:
  - ai-coding-agents/trusted-agent-environment#Tháp niềm tin  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Slide the poteto pyramid  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Kiến trúc cưỡng chế được (Dune)  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Thay comment bằng lint rule  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Runtime verification và feature map  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Formal verification và property-based testing  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Dồn token cho verification  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Nền móng trước software factory  (2026-12-02)
---

# Từng tầng của tháp niềm tin (the poteto pyramid)

Tháp ngược cho biết nên dành thời gian ở đâu trong môi trường của agent để tin nó hơn. Từ trên xuống có năm tầng: **codebase → static analysis → verification → prose → human review**. Slide có mũi tên **cost** hướng xuống.

![[bronze/attachments/poteto-pyramid-slide/hinh-1.png]]

| Tầng | Slide ghi | Vai trò theo lời nói |
| --- | --- | --- |
| 1. Codebase | good api design, architecture, refactoring | Tầng 1 và 2 tất định, nằm trong code; cùng nhau giới hạn điều agent làm được và buộc nó mặc định làm đúng |
| 2. Static analysis | lints, types, compilers, tests, ci | Như trên |
| 3. Verification | formal, runtime | Tìm bug, kiểm tra thuộc tính và bất biến, kiểm tra agent có hiểu mục tiêu và ý định không |
| 4. Prose | rules, skills, AGENTS.md | Một ít, cho việc cần phán đoán |
| 5. Human review | (không có) | Lời nói về tháp không nhắc tầng này |

## Tầng 1 và 2: codebase, static analysis

- Codebase là một trong những đầu vào lớn nhất của agent. Workaround, anti-pattern, tech debt dễ bị agent kế tiếp sao chép, lan như cỏ dại trong vườn.
- Mỗi lần sửa agent thành một kiểm tra tất định, thay vì thêm một dòng vào rules hay `agents.md`.
- Ví dụ về Dune: cấm hẳn `useEffect` trong code sản phẩm (chỉ cho phép ở vài chỗ bên trong API của Dune) nên loại bỏ cả loại vấn đề.
- Ví dụ khác: quy ước hai thư mục renderer và main, import chéo bị cấm bằng công cụ phân tích dependency graph và lint rule.
- Grok Bot cấm 99% comment, thay bằng lint rule có thông báo lỗi bảo agent sửa nguyên nhân gốc.

## Tầng 3: verification

- **Runtime:** agent tự chạy code và dùng công cụ debug như Chrome DevTools protocol. Feature map cho hai bên từ vựng chung; CLI riêng giúp giảm token.
- **Formal:** TLA+ cho các luồng người dùng chính, Lean cho một số thuật toán. Còn thử nghiệm, không phải viên đạn bạc.
- Phần lớn token của diễn giả vào verification. Kỹ thuật không mới, trước đây có thể quá đắt; agent giảm mạnh chi phí.

## Tầng 4: prose

- Agent hay dùng tài liệu, comment, rules, skills làm chỗ biện minh cho việc không làm đúng, hoặc coi một lần sửa nhỏ là luật cứng.
- Comment không cưỡng chế được, nên lời dặn kiểu "agent sau đừng làm X" không thành thứ tin được.

## Tầng 5: human review

Gold không miêu tả tầng này. Các phần khác của bài có nói về review:
- Code review của team thu lại thành xem artifact của verification: video, screenshot, sơ đồ, formal verification.
- Phần lớn code sản phẩm không còn cần con người review sâu.

## Chỗ gold không ghi

- Cost là chi phí gì và vì sao mũi tên hướng xuống.
- Ví dụ nào thuộc riêng tầng 1 hay tầng 2 (lời nói gộp thành "hai tầng đầu").
- Mốc thời gian của slide trong video, và vì sao verification tô đen còn các tầng khác xám nhạt.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

AI viết code nhanh tới mức lượng thay đổi cần xem tăng từ 3 lên khoảng 300. Tháp này trả lời nên đầu tư vào đâu để tin được kết quả.

### Từ điển thuật ngữ

| Thuật ngữ | Nghĩa nghiệp vụ |
| --- | --- |
| Agent | Chương trình AI tự viết và sửa code |
| Codebase | Toàn bộ code hiện có của sản phẩm |
| Static analysis | Nhóm kiểm tra trên slide: lint, type, compiler, test, CI |
| Lint rule | Luật để máy tự bắt lỗi khi viết code |
| CI | Hệ thống tự chạy các kiểm tra mỗi khi code thay đổi |
| Kiểm tra tất định | Kiểm tra nằm trong code, tái lập được |
| Bất biến | Điều muốn luôn giữ đúng trong hệ thống |
| Runtime verification | Cho agent tự chạy sản phẩm để kiểm tra |
| Formal verification | Kiểm chứng bằng mô hình hoặc chứng minh, ví dụ luồng thông báo qua nhiều thiết bị |
| Prose | Lời dặn viết bằng văn bản cho agent |
| Human review | Con người xem lại |

### Từng bước bằng lời thường

1. Giữ "khu vườn" code sạch, vì AI sao chép những gì nó thấy, kể cả cái dở.
2. Khi AI sai, đặt luật để máy tự chặn thay vì chỉ dặn thêm, vì kiểm tra trong code đáng tin hơn.
3. Cho AI tự chạy thử và chứng minh kết quả, để tìm lỗi và biết nó có hiểu đúng ý không.
4. Chỉ dặn bằng lời một ít, cho những việc cần phán đoán.
5. Con người ở đáy tháp; theo các phần khác của bài, việc xem lại nay là xem bằng chứng (video, ảnh chụp, sơ đồ).

## Dựa trên
- [[trusted-agent-environment#Tháp niềm tin]] — vai trò các tầng, codebase là đầu vào, khu vườn
- [[trusted-agent-environment#Slide the poteto pyramid]] — tên năm tầng, chữ trong ngoặc, mũi tên cost
- [[trusted-agent-environment#Kiến trúc cưỡng chế được (Dune)]] — ví dụ tầng 1 và 2
- [[trusted-agent-environment#Thay comment bằng lint rule]] — ví dụ tầng 1 và 2, hạn chế của prose
- [[trusted-agent-environment#Runtime verification và feature map]] — tầng 3 (runtime), review thành xem artifact
- [[trusted-agent-environment#Formal verification và property-based testing]] — tầng 3 (formal)
- [[trusted-agent-environment#Dồn token cho verification]] — token và chi phí của tầng 3
- [[trusted-agent-environment#Nền móng trước software factory]] — không còn cần review sâu

## Câu hỏi liên quan
- [[all-code-is-slop-y-chinh]] — các ý chính của cả bài nói
- [[sdd-so-voi-thap-niem-tin]] — so sánh tháp niềm tin với SDD
