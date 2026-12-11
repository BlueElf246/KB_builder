---
question: "Các ý chính của bài nói All Code Is Slop (Except Mine) — Lauren Tan là gì?"
asked: 2026-11-25
topics: [ai-coding-agents]
based_on:
  - ai-coding-agents/trusted-agent-environment#Bài nói và diễn giả  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Luận điểm - đầu tư vào niềm tin  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Tháp niềm tin  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Slide the poteto pyramid  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Kiến trúc cưỡng chế được (Dune)  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Thay comment bằng lint rule  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Runtime verification và feature map  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Formal verification và property-based testing  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Dồn token cho verification  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Kết quả  (2026-12-02)
  - ai-coding-agents/trusted-agent-environment#Nền móng trước software factory  (2026-12-02)
---

# Các ý chính của bài nói *All Code Is Slop (Except Mine)* — Lauren Tan

Muốn AI coding agent viết nhiều code mà không giảm chất lượng thì phải đầu tư vào **môi trường của agent** (kiến trúc, lint rule, verification) trước, tự động hóa sau. Team Grok Bot nêu kết quả 11.000 PR trong một tháng, khoảng 0,5% bị revert.

Nguồn: Lauren Tan (poteto), kênh AI Engineer, 2026-11-15, https://www.youtube.com/watch?v=O_zcc6Xl12g&t=12s. Số liệu và nhận định là của diễn giả.

## Các ý chính

1. **Niềm tin, không phải tin mù quáng.** Việc của kỹ sư là giữ hoặc tăng chất lượng code trong khi tăng mạnh năng suất. Diễn giả tự giao 3.000 PR trong một tháng; mất sáu tháng để giao được hàng nghìn PR.
2. **Tháp niềm tin (tháp ngược).** Hai tầng đầu tất định, nằm trong code: API, kiến trúc, refactoring, lint, type, compiler, test. Tiếp theo là verification, sau đó là một ít văn xuôi (rules, skills, `agents.md`). Slide vẽ thêm tầng đáy human review và mũi tên cost hướng xuống.
3. **Codebase như khu vườn.** Codebase là một trong những đầu vào lớn nhất của agent. Workaround và tech debt dễ bị agent sau sao chép, lan như cỏ dại.
4. **Mỗi lần sửa agent thành một kiểm tra tất định**, hoặc một thiết kế loại bỏ cả loại lỗi. Ví dụ trong Dune: cấm `useEffect` trong code sản phẩm; cấm import chéo giữa hai thư mục renderer và main.
5. **Thay comment bằng lint rule.** Grok Bot cấm 99% comment vì chúng dễ lỗi thời, không cưỡng chế được và cho agent chỗ biện minh. Ở Cursor, agent từng viết comment bào chữa cho các timer vá nhanh, rồi timer lan khắp nơi làm hiệu năng app sa sút.
6. **Review chuyển sang xem bằng chứng:** video, screenshot, sơ đồ, formal verification. Agent tự chạy code và có feature map làm từ vựng chung.
7. **Formal verification:** TLA+ cho luồng người dùng chính, Lean cho một số thuật toán; cùng với Bombadil (property-based testing) cho UI. Đã tìm ra bug, nhưng formal verification vẫn đang thử nghiệm và không phải viên đạn bạc.
8. **Dồn token cho verification.** Cindy dùng 70% token mỗi ngày cho việc này, diễn giả cũng dùng phần lớn. Kỹ thuật không mới; agent giảm mạnh chi phí của chúng.
9. **Nền móng trước software factory.** Tự động hóa một vòng lặp tạo slop chỉ tạo thêm slop. Với nền đủ tốt, mỗi bản phát hành của Grok Bot được tự động fuzz, mở PR sửa bug và tự merge.

| Kết quả của team | Giá trị |
| --- | --- |
| PR lên production (tháng trước) | 11.000 |
| PR bị revert | Khoảng 0,5% |
| Bản stable mới | Khoảng một bản mỗi ngày |
| Người có ít nhất một PR (tháng 10) | Khoảng 227 |
| Hiệu năng so với lúc ra mắt | Khởi động, gõ, mở và chuyển chat đều nhanh hơn |

Ngoài slide tháp niềm tin, gold không có nội dung slide nào khác (ảnh, tweet, video demo) vì bản clip chỉ có lời nói.

## Giải thích theo ngôn ngữ nghiệp vụ (cho người non-IT)

AI viết code nhanh tới mức lượng thay đổi cần xem tăng mạnh (từ 3 lên khoảng 300 gói thay đổi). Câu hỏi là làm sao vẫn giao nhanh mà tin được chất lượng.

### Từ điển thuật ngữ

| Thuật ngữ            | Nghĩa nghiệp vụ                                                                   |
| -------------------- | --------------------------------------------------------------------------------- |
| Coding agent         | Chương trình AI tự viết và sửa code                                               |
| Slop                 | Code kém chất lượng (gold không có định nghĩa riêng)                              |
| Pull request (PR)    | Một gói thay đổi code chờ đưa vào sản phẩm; team giao 11.000 gói trong một tháng  |
| Merge / revert       | Nhận thay đổi vào / rút lại thay đổi đã nhận (khoảng 0,5% bị rút)                 |
| Lint rule            | Luật để máy tự bắt lỗi khi viết code                                              |
| Kiểm tra tất định    | Kiểm tra nằm trong code, tái lập được                                             |
| Runtime verification | Cho agent tự chạy sản phẩm để kiểm tra                                            |
| Formal verification  | Kiểm chứng bằng mô hình hoặc chứng minh, ví dụ luồng thông báo qua nhiều thiết bị |
| Feature map          | Bản đồ mọi tính năng nhìn từ phía người dùng, để người và AI gọi cùng một tên     |
| Token                | Đơn vị đo lượng AI xử lý, gắn với chi phí                                         |
| Software factory     | Cách một số người gọi đích đến: agent tự động làm phần mềm ở quy mô lớn           |

### Từng bước bằng lời thường

1. Dọn sạch "khu vườn" code, vì AI bắt chước những gì nó thấy, kể cả cái dở.
2. Khi AI sai, đừng chỉ dặn dò bằng lời; đặt luật để máy chặn lỗi đó, vì lời dặn không cưỡng chế được.
3. Bắt AI tự chạy thử và nộp bằng chứng (video, ảnh chụp, sơ đồ); người xem bằng chứng.
4. Dành phần lớn chi phí AI cho việc kiểm tra; trước đây các cách kiểm tra này có thể quá đắt, nay AI làm rẻ đi.
5. Khi nền đã vững mới để AI tự làm trọn vòng: tìm lỗi, sửa, nhận bản sửa.

## Dựa trên
- [[trusted-agent-environment#Bài nói và diễn giả]] — nguồn, diễn giả, giới hạn của bản clip
- [[trusted-agent-environment#Luận điểm - đầu tư vào niềm tin]] — ý 1
- [[trusted-agent-environment#Tháp niềm tin]] — ý 2 và 3
- [[trusted-agent-environment#Slide the poteto pyramid]] — ý 2 (tầng human review, mũi tên cost)
- [[trusted-agent-environment#Kiến trúc cưỡng chế được (Dune)]] — ý 4
- [[trusted-agent-environment#Thay comment bằng lint rule]] — ý 4 (nguyên tắc chung) và 5
- [[trusted-agent-environment#Runtime verification và feature map]] — ý 6
- [[trusted-agent-environment#Formal verification và property-based testing]] — ý 7
- [[trusted-agent-environment#Dồn token cho verification]] — ý 8
- [[trusted-agent-environment#Kết quả]] — bảng kết quả
- [[trusted-agent-environment#Nền móng trước software factory]] — ý 9

## Câu hỏi liên quan
- [[thap-niem-tin-tung-tang]] — miêu tả từng tầng của tháp niềm tin (ý 2)
- [[sdd-so-voi-thap-niem-tin]] — so sánh tháp niềm tin với SDD
