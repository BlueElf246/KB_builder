# ai-coding-agents

Phát triển phần mềm với AI coding agent: spec-driven development, vibe coding, môi trường và verification cho agent, công cụ và quy trình.

## Bài viết
- [[spec-driven-development]] — SDD là gì, vì sao cần, so với vibe coding / TDD / BDD / waterfall, vòng lặp 4 pha Specify → Plan → Tasks → Implement, EARS, constitution, lỗi thường gặp, best practices.
- [[sdd-tools-and-workflows]] — 8 công cụ SDD (Spec Kit, Kiro, cc-sdd, Cursor, OpenSpec, BMAD, Tessl, Antigravity), cách chọn, quy trình từng bước với Claude Code, GitHub Copilot, Cursor; cập nhật lệnh Spec Kit 1.4.5.dev0 (`--integration`, `/speckit-*`).
- [[trusted-agent-environment]] — Bài nói của Lauren Tan (poteto): tháp niềm tin (kèm slide năm tầng), codebase như khu vườn, kiến trúc cưỡng chế được (Dune), lint rule thay comment, runtime / formal verification (TLA+, Lean, Bombadil), 11.000 PR/tháng với khoảng 0,5% revert, nền móng trước software factory.
- [[lauren-tan-bep-michelin]] — Phỏng vấn Lauren Tan: thang niềm tin, ẩn dụ bếp Michelin, verification là skill quan trọng nhất, CLI cho phần tất định, inner/outer loop (Grok Bot, Cursor Projects), review bằng lấy mẫu, full autopilot để agent tự merge qua đêm, skill là quy trình.
- [[vaccine-dataplatform-constitution]] — Use-case SDD (bước 1): constitution 1.1.0 của repo vaccine_dataplatform, 11 luật C1–C11 viết theo EARS (quy ước / mục tiêu), việc cần phán đoán, 8 điểm chưa quy định, dẫn chứng số đo trên code cho từng luật.
- [[sdd-wms-audit-spec]] — Use-case SDD (Specify): spec feature audit trail WMS (GORIC-3687) với 3 user story, FR theo EARS, SC đo được, data model và 3 contract bất biến bằng SQL (F/D/V).
- [[sdd-wms-audit-plan]] — Use-case SDD (Plan): constitution check hai lần, 11 quyết định thiết kế R1–R11, quickstart chạy tay trên UAT.
- [[sdd-wms-audit-implementation]] — Use-case SDD (Tasks, Implement) và verification trên UAT: 20 task, nhật ký chạy, 3 vấn đề verification bắt được (bảng cũ sai schema, mã kho rỗng trùng, lỗi `to_date`), đối soát 20 check 0 không đạt.
- [[vaccine-tang-1-codebase]] — Draft tầng 1 (codebase) cho vaccine_dataplatform: module `guardrails` (`save_table`, `get_window`, `join_dim`, `read_layer`…) đưa C1–C10 thành đường mặc định, mẫu bundle/job/notebook, ràng buộc `shared_udf`, lộ trình.
- [[vaccine-tang-2-lint-ci]] — Draft tầng 2 (lint/CI): 11 luật L01–L11 kèm số vi phạm hiện có, ratchet theo baseline, script stdlib + ruff F + gitleaks, chạy ở Jenkins / pre-commit / hook agent.
- [[vaccine-tang-3-verification]] — Draft tầng 3 (verification trên UAT): check contract, check constitution K01–K09, so trước/sau cho MR, chạy lại và ghép cửa sổ, hạ tầng và cách nối vào vòng lặp.
- [[case-study-kb-clipper-vong-lap]] — Case study: áp vòng lặp constitution → tầng 1 → tầng 2 → tầng 3 cho công cụ clip web của vault — 11 luật, lint có baseline, verification so HTML gốc, 30 test hồi quy; 3 lỗi mất nội dung chỉ tầng 3 bắt được, 5 báo động giả của bộ kiểm, 174/174 trang đạt.
- [[claude-md-va-skill-md-best-practices]] — Bài Medium (Emiliano Viada): `CLAUDE.md` làm bộ nhớ dự án và `SKILL.md` làm quy trình tái sử dụng, 8 mục nên ghi, bốn luật hành vi lấy cảm hứng từ Karpathy, cấu trúc thư mục, cách bảo trì.
- [[skill-authoring-nguyen-tac-va-cau-truc]] — Hướng dẫn chính thức Anthropic viết Skill (phần 1): ngắn gọn, ba mức tự do, thử Haiku/Sonnet/Opus, tên dạng gerund, `description` nêu làm gì và khi nào dùng, progressive disclosure (ba mẫu, tham chiếu một cấp, thân dưới 500 dòng).
- [[skill-authoring-skill-co-code-va-checklist]] — Hướng dẫn chính thức Anthropic viết Skill (phần 3): skill có script (xử lý lỗi, script tiện ích, plan-validate-execute), gói phụ thuộc, môi trường chạy, tên tool MCP, ràng buộc frontmatter, checklist ba nhóm.
- [[skill-authoring-workflow-mau-va-danh-gia]] — Hướng dẫn chính thức Anthropic viết Skill (phần 2): workflow có checklist, vòng phản hồi, mẫu template / ví dụ / có điều kiện, xây đánh giá trước, vòng lặp Claude A và Claude B, hai anti-pattern.
