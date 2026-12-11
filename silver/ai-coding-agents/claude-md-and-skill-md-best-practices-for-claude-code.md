---
doc_id: claude-md-and-skill-md-best-practices-for-claude-code
title: "CLAUDE.md and SKILL.md Best Practices for Claude Code"
bronze: "bronze/CLAUDE.md and SKILL.md Best Practices for Claude Code.md"
bronze_sha1: b46c2ec4ed75
source_url: https://medium.com/@emjovi/claude-md-and-skill-md-best-practices-for-claude-code-d0d08dee439f
doc_type: article
topic: ai-coding-agents
topics_secondary: []
language: en
indexed: 2026-12-08
---

# CLAUDE.md and SKILL.md Best Practices for Claude Code

Bài Medium của Emiliano Viada (2026-05-19) hướng dẫn dùng `CLAUDE.md` làm bộ nhớ dự án và `SKILL.md` làm quy trình tái sử dụng cho Claude Code. Bài gợi ý nội dung nên ghi vào mỗi file, bốn luật hành vi lấy cảm hứng từ Karpathy, cấu trúc thư mục và cách bảo trì hai file như code.

## Sections

| id | section | lines | content | description | gold |
| --- | --- | --- | --- | --- | --- |
| s1 | A practical guide to using CLAUDE.md and SKILL.md to give Claude Code better context, clearer rules, and reusable engineering workflows. | L12-41 | prose, code:hs, image | Đặt vấn đề: trợ lý code hữu ích hay khó chịu tùy việc có đưa đúng ngữ cảnh hay không, giống onboarding người mới. `CLAUDE.md` là ngữ cảnh dự án bền vững, `SKILL.md` là quy trình tái sử dụng. | [[claude-md-va-skill-md-best-practices#Vì sao cần hai file]] |
| s2 | CLAUDE.md: Your Project Memory | L42-89 | prose, code:hs | `CLAUDE.md` như tài liệu onboarding gọn, nằm ở `./CLAUDE.md`, chứa 5 câu hỏi cần trả lời. Ví dụ cho dự án SaaS Vue 3/Quasar/ExpressJS/MongoDB: lệnh `pnpm` và luật kiến trúc controllers/services/repositories. | [[claude-md-va-skill-md-best-practices#CLAUDE.md là bộ nhớ dự án]] |
| s3 | What to Put in CLAUDE.md | L90-116 | prose, code:hs | File tốt thì ngắn, cụ thể, thực dụng, với 8 mục đáng giá và quy tắc "ghi điều Claude nên nhớ gần như mọi phiên". Tránh đổ tài liệu API dài, quyết định cũ, changelog. | [[claude-md-va-skill-md-best-practices#Nên ghi gì vào CLAUDE.md]] |
| s4 | Add Karpathy-Inspired Behavioral Rules | L117-146 | prose, code:hs | Agent hay giả định, làm quá tay, sửa file không liên quan, tuyên bố xong sớm. Bốn luật đặt gần đầu `CLAUDE.md`: nghĩ trước khi code, đơn giản trước, sửa có chủ đích, kiểm chứng kết quả. | [[claude-md-va-skill-md-best-practices#Thêm luật hành vi lấy cảm hứng từ Karpathy]] |
| s5 | SKILL.md: Reusable Workflows | L147-163 | prose, code:hs | `SKILL.md` là quy trình lặp lại được (review PR, tài liệu API, test, release notes, review migration, commit message). File có YAML frontmatter, và `description` giúp Claude quyết định khi nào dùng skill. | [[claude-md-va-skill-md-best-practices#SKILL.md là quy trình tái sử dụng]] |
| s6 | Get Emiliano Viada’s stories in your inbox | L164-207 | prose, code:hs | Dòng quảng cáo Medium đứng đầu mục, theo sau là skill ví dụ `review-changes` với 6 bước workflow và 4 mục định dạng đầu ra. Skill giữ việc lặp lại ngoài `CLAUDE.md`, vốn chỉ chứa ngữ cảnh chung. | [[claude-md-va-skill-md-best-practices#Ví dụ skill đơn giản: review-changes]] |
| s7 | CLAUDE.md vs SKILL.md | L208-235 | prose, code:hs | Hai danh sách phân loại: `CLAUDE.md` cho ngữ cảnh, kiến trúc, lệnh, chuẩn code, bảo mật, gotcha, luật hành vi; `SKILL.md` cho workflow riêng từng tác vụ. Luật chọn: cần biết mọi lúc thì `CLAUDE.md`, chỉ cần cho một workflow thì skill. | [[claude-md-va-skill-md-best-practices#Chọn CLAUDE.md hay SKILL.md]] |
| s8 | Use Supporting Files for Complex Skills | L236-265 | prose, code:hs | Skill có thể kèm templates, scripts, examples, references mà Claude nạp khi cần, ví dụ thư mục `write-pr-description`. Ví dụ tốt tăng độ nhất quán, và nguyên tắc: Claude lo phán đoán, script lo kiểm tra tất định. | [[claude-md-va-skill-md-best-practices#File hỗ trợ cho skill phức tạp]] |
| s9 | Recommended Project Structure | L266-300 | prose, code:hs | Cấu trúc đề xuất: `CLAUDE.md` ở gốc và `.claude/skills/` gồm ba skill mẫu với thư mục `templates`, `examples`. Cấu trúc tách bộ nhớ dự án, luật hành vi, workflow, template/ví dụ. | [[claude-md-va-skill-md-best-practices#Cấu trúc dự án đề xuất]] |
| s10 | Maintain These Files Like Code | L301-328 | prose, code:hs | Hai danh sách thời điểm cập nhật: `CLAUDE.md` khi Claude lặp lỗi, lệnh đổi, convention mới, kiến trúc đổi; skill khi workflow đổi, Claude bỏ bước, cần ví dụ hay script. Hai file là tài sản kỹ thuật sống. | [[claude-md-va-skill-md-best-practices#Bảo trì như bảo trì code]] |
| s11 | Final Thoughts | L329-358 | prose, code:hs | Kết luận: coi Claude Code như công cụ cần ngữ cảnh đúng, không như chatbot. Bộ thiết lập tốt nhất ngắn, cụ thể, có cấu trúc và dùng được hằng ngày. | [[claude-md-va-skill-md-best-practices#Kết luận]] |
