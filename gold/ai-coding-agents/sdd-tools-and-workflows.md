---
topic: ai-coding-agents
sources: [spec-driven-development-2026-guide#s14-s34, spec-driven-development-2026-guide#s38, spec-driven-development-2026-guide#s50, spec-kit-cli-init-check-2026-11-25#s1-s5]
updated: 2026-12-02
---

# Công cụ SDD và quy trình với Claude Code, GitHub Copilot, Cursor

Tám công cụ spec-driven development (SDD) năm 2026, cách chọn, và quy trình cụ thể với Claude Code, GitHub Copilot, Cursor theo hướng dẫn trên blog BCMS (Momčilo Popov, 2026-05-11). Khái niệm, vòng lặp 4 pha, EARS và constitution nằm ở [[spec-driven-development]]. Nhận định về từng công cụ là của bài viết nguồn.

## Các công cụ SDD   ^[spec-driven-development-2026-guide#s14] ^[spec-driven-development-2026-guide#s15] ^[spec-driven-development-2026-guide#s16] ^[spec-driven-development-2026-guide#s17] ^[spec-driven-development-2026-guide#s18] ^[spec-driven-development-2026-guide#s19] ^[spec-driven-development-2026-guide#s20] ^[spec-driven-development-2026-guide#s21] ^[spec-driven-development-2026-guide#s22]

Theo bài viết, số công cụ SDD bùng nổ từ tháng 7/2025 (GitHub Spec Kit được công bố) tới đầu 2026. (Cùng bài ghi Spec Kit mở mã nguồn tháng 9/2025.)

| Công cụ | Là gì | Điểm nổi bật | Hợp với | Lưu ý |
| --- | --- | --- | --- | --- |
| **GitHub Spec Kit** | Bản tham chiếu, GitHub mở mã nguồn 9/2025. CLI `specify` + bộ prompt, template, slash command; repo `github/spec-kit` | Không phụ thuộc model (điểm chính). Chạy với Claude Code, GitHub Copilot, Cursor, Codex CLI, Gemini CLI, opencode, Windsurf, Qwen Code | Team muốn một quy trình SDD chuẩn trên nhiều công cụ AI, không bị khóa nhà cung cấp | Slash command: `/constitution`, `/specify`, `/clarify`, `/plan`, `/tasks`, `/analyze`, `/implement`, `/checklist` |
| **AWS Kiro** | Agentic IDE của Amazon, dựng cho SDD từ đầu; IDE riêng (fork VS Code), spec, plan, tasks, code chung một workspace, tích hợp sâu AWS | "Hooks": chốt chặn tự động (test, lint, quét bảo mật) chạy sau mỗi hành động của agent | Team đã ở trên AWS, nhất là làm app serverless | Kém di động hơn Spec Kit; gắn với app Kiro |
| **Claude Code + cc-sdd** | Bộ skill (`/sdd:specify`, `/sdd:plan`, …) biến Claude Code thành quy trình SDD ngay trong terminal; Anthropic hỗ trợ SDD qua hệ skill từ cuối 2025 | Không rời terminal | Developer cá nhân và team nhỏ đã dùng Claude Code | Đi kèm GitHub Spec Kit (prompt của Spec Kit chạy nguyên bản với Claude Code) |
| **Cursor (Plan Mode + AGENTS.md)** | Không có slash command riêng; dựa vào Plan Mode (chế độ chỉ đọc, Cursor khám phá codebase và lập kế hoạch trước khi sửa) và `AGENTS.md` (constitution cấp dự án mà mọi hành động agent tuân theo) | Spec Kit và OpenSpec chạy trong Cursor qua MCP server | Team muốn SDD linh hoạt tối đa, làm việc theo IDE | – |
| **OpenSpec** | Thư viện SDD nhẹ, không phụ thuộc framework, được cộng đồng indie ưa dùng: CLI + định dạng spec (Markdown + YAML frontmatter) mà agent nào cũng đọc được | Nhẹ | Team muốn SDD mà không gắn với bộ công cụ của một nhà cung cấp | – |
| **BMAD-METHOD** | Phương pháp cộng đồng có trước Spec Kit và ảnh hưởng tới thiết kế của nó: bộ quy ước và prompt pack cho phát triển spec-first | Nhấn mạnh constitution và đóng vai nhiều agent (Architect, PM, QA, Dev) trong một quy trình | (bài không ghi) | – |
| **Tessl** | Nền tảng SDD thương mại, tập trung tuân thủ doanh nghiệp | Audit trail, template cho ngành bị quản lý, tích hợp CI | Fintech, healthtech và ngành bị quản lý khác | – |
| **Google Antigravity** | Desktop IDE ra cuối 2025, mô hình "agent first", mọi hành động bắt nguồn từ một spec | Agent rất tự chủ dưới ràng buộc spec | Team khám phá agent tự chủ sâu | – |

## Chọn công cụ   ^[spec-driven-development-2026-guide#s23] ^[spec-driven-development-2026-guide#s50]

| Tình huống                      | Chọn                                                        |
| ------------------------------- | ----------------------------------------------------------- |
| Đang dùng Claude Code           | Spec Kit + cc-sdd skills                                    |
| Đang dùng Cursor                | Plan Mode + `AGENTS.md` + Spec Kit qua MCP                  |
| Dùng AWS                        | Kiro                                                        |
| GitHub Copilot trong VS Code    | Spec Kit (bài gọi đây là lộ trình tham chiếu của Microsoft) |
| Cần audit trail / tuân thủ      | Tessl                                                       |
| Không muốn bị khóa nhà cung cấp | OpenSpec hoặc Spec Kit                                      |

![[raw/attachments/b492a67c3e8ae5a80a82a3966fa3f356_MD5.webp]]

Không có công cụ "tốt nhất" duy nhất, tùy stack: Spec Kit di động và không phụ thuộc model nhất; Kiro là agentic IDE tích hợp nhất; Claude Code với cc-sdd là quy trình terminal ít ma sát nhất; Cursor với Plan Mode và `AGENTS.md` hợp nhất với team IDE-first; Tessl có sẵn audit trail cho ngành bị quản lý.

## Quy trình với Claude Code   ^[spec-driven-development-2026-guide#s24] ^[spec-driven-development-2026-guide#s25] ^[spec-driven-development-2026-guide#s26] ^[spec-driven-development-2026-guide#s27] ^[spec-driven-development-2026-guide#s28] ^[spec-driven-development-2026-guide#s29] ^[spec-driven-development-2026-guide#s30] ^[spec-driven-development-2026-guide#s31]

Quy trình chuẩn với Claude Code + GitHub Spec Kit; theo bài viết là con đường ít ma sát nhất đầu 2026.

**Bước 1 — Khởi tạo** (bản clip gộp hai lệnh trên một dòng, ở đây tách lại):

```
uvx --from git+https://github.com/github/spec-kit.git specify init my-project --ai claude
cd my-project
```

> **Lệnh đã cũ (kiểm tra 2026-11-25):** Spec Kit 1.4.5.dev0 không còn `--ai`; dùng `--integration`. Xem [[#Cập nhật Spec Kit 1.4.5]].

Tạo thư mục `.specify/` với `memory/constitution.md`, `templates/`, `scripts/`.

| Bước | Lệnh | Claude làm gì | Người làm gì |
| --- | --- | --- | --- |
| 2. Viết constitution | `/constitution` | Phỏng vấn về luật toàn dự án (ngôn ngữ, style, testing, dependency), ghi vào `.specify/memory/constitution.md`; thành nền bất biến cho mọi hành động agent sau đó | Trả lời |
| 3. Đặc tả tính năng | (lệnh không có trong bản clip) | Tạo `specs/001-magic-link-auth/spec.md` gồm user story, tiêu chí EARS, ghi chú out-of-scope | Review, sửa bằng Markdown thường |
| 4. Làm rõ | `/clarify` | Hỏi đúng các chỗ mơ hồ, ví dụ magic link dùng một lần hay dùng lại tới khi hết hạn, rate limit theo email hay IP | Trả lời; spec được cập nhật |
| 5. Lập kế hoạch | `/plan` | Tạo `plan.md`: kiến trúc, data model, chọn thư viện | Review, sửa, từ chối và chạy lại nếu cần; lặp rẻ trên plan tốt hơn lặp đắt trên code |
| 6. Chia task | `/tasks` | Chia plan thành checklist đánh số, mỗi task giao độc lập được | – |
| 7. Hiện thực | `/implement` | Làm từng task, chạy test sau mỗi task, commit theo khối hợp lý | Review PR |

Cả vòng lặp cho một tính năng không tầm thường mất 2–6 giờ công của con người, phần lớn là review và làm rõ, không phải gõ code.

## Quy trình với GitHub Copilot   ^[spec-driven-development-2026-guide#s32]

Gần như giống hệt Claude Code vì Spec Kit là lớp chuẩn cho cả hai. Khác ở phần gắn kết: thay `--ai claude` bằng `--ai copilot`, và slash command hiện trong chat panel của VS Code.

```
uvx --from git+https://github.com/github/spec-kit.git specify init my-project --ai copilot
```

> **Lệnh đã cũ (kiểm tra 2026-11-25):** Spec Kit 1.4.5.dev0 không còn `--ai`; dùng `--integration`. Xem [[#Cập nhật Spec Kit 1.4.5]].

Các lệnh tiếp theo trong VS Code không có trong bản clip. Spec Kit chủ đích là lớp SDD **ít áp đặt nhất**; bài viết cho rằng vì vậy Microsoft, Anthropic và Google hội tụ về nó như chuẩn liên thông.

## Quy trình với Cursor   ^[spec-driven-development-2026-guide#s33]

Ba lối đi:

1. **Plan Mode + `AGENTS.md`**: viết `AGENTS.md` ở gốc repo (tên Cursor dùng cho constitution), vào Plan Mode để tạo spec và plan, rồi thoát Plan Mode để hiện thực.
2. **Spec Kit qua MCP**: cài Spec Kit và đưa lệnh của nó vào Cursor qua MCP; có cùng luồng `/specify`, `/plan`, `/tasks`, `/implement`.
3. **OpenSpec**: trỏ Cursor tới file `openspec.yaml`; nhẹ, hợp repo nhỏ.

Lợi thế của Cursor: UX diff inline giúp review PR do agent tạo theo spec nhanh hơn nhiều so với công cụ terminal.

## Cập nhật Spec Kit 1.4.5   ^[spec-kit-cli-init-check-2026-11-25#s1] ^[spec-kit-cli-init-check-2026-11-25#s2] ^[spec-kit-cli-init-check-2026-11-25#s3] ^[spec-kit-cli-init-check-2026-11-25#s4] ^[spec-kit-cli-init-check-2026-11-25#s5]

Kiểm tra ngày 2026-11-25 trên Windows, commit `f61648db96b5ac5eb65a54577865dafc2c830a7c`, `specify 1.4.5.dev0`. Lệnh trong bài viết (`--ai claude`) báo lỗi `No such option: --ai`. Lệnh đã chạy thành công (exit code 0, "Project ready"):

```
uvx --from git+https://github.com/github/spec-kit.git@f61648db96b5ac5eb65a54577865dafc2c830a7c specify init my-project --integration claude --script ps --non-interactive
```

Phiên bản kiểm tra: `specify --version` = `specify 1.4.5.dev0`. Output nguyên văn (đường dẫn dài và viền hộp đã cắt trong bản clip):

Lệnh cũ bị từ chối:

```
> uvx --from git+https://github.com/github/spec-kit.git specify init my-project --ai claude
Usage: specify init [OPTIONS] [project_name]
Try 'specify init --help' for help.
Error: No such option: --ai
```

Tuỳ chọn của `specify init` (từ `--help`):

```
┌─ Options ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│ --script                      <str>        Script type to use: sh, ps, or py                                                                                │
│ --ignore-agent-tools          <bool>       Skip checks for coding agent tools like Claude Code                                                              │
│ --here                        <bool>       Initialize project in the current directory instead of creating a new one                                        │
│ --force                       <bool>       Force merge/overwrite when using --here (skip confirmation)                                                      │
│ --allow-symlinks              <bool>       Persist permission for contained symlinks in migrated FileHelper operations (default: deny).                     │
│ --non-interactive             <bool>       Never prompt. Use documented defaults for unspecified selections and fail instead of hanging when a choice has   │
│                                            no safe default. Required for agent harnesses that allocate a PTY but cannot send arrow-key input.               │
│ --preset                      <str>        Install a preset during initialization (by preset ID)                                                            │
│ --integration                 <str>        AI coding agent integration to use (e.g. --integration copilot). See 'specify check' for available integrations. │
│ --integration-options         <str>        Options for the integration (e.g. --integration-options="--commands-dir .myagent/cmds")                          │
│ --extension                   <list[str]>  Install an extension during initialization (bundled name, local path, or HTTPS URL). Repeatable.                 │
│ --trust-extension-urls        <bool>       Pre-authorize installing extensions from external URLs without the interactive trust prompt (required for        │
│                                            non-interactive URL installs).                                                                                   │
│ --trust-integration           <bool>       Authorize executing a reviewed external integration package without prompting.                                   │
│ --help                        <bool>       Show this message and exit.                                                                                      │
└─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

Lần chạy thử với `--integration claude` (exit code 0):

```
> uvx --from git+https://github.com/github/spec-kit.git@f61648db96b5ac5eb65a54577865dafc2c830a7c specify init my-project --integration claude --script ps --non-interactive
Selected coding agent integration: claude
Selected script type: ps
Initialize Specify Project
  Check required tools (ok)
  Select coding agent integration (claude)
  Select script type (ps)
  Install integration (Claude Code)
  Install shared infrastructure (scripts (ps) + templates)
  Constitution setup (copied from template)
  Install bundled workflow (speckit installed)
  Finalize (project ready)
Project ready.
```

Tạo ra: `.claude/skills/speckit-*/SKILL.md` (9 skill), `.specify/memory/constitution.md`, `.specify/scripts/powershell/`, `.specify/templates/` (checklist, constitution, plan, spec, tasks), `.specify/workflows/`, `.specify/integrations/`, `.specify/init-options.json`.

Không truyền `--integration` thì chọn agent tương tác, hoặc mặc định Copilot khi không tương tác (không có TTY, hoặc `--non-interactive`). Ví dụ khác trong `--help`: `--integration gemini`, `--integration codex --integration-options="--skills"`, `--integration copilot --extension git` (ghi nhận từ `--help`, chưa chạy thử).

| Tùy chọn `specify init` | Ý nghĩa |
| --- | --- |
| `--script` | Loại script: `sh`, `ps` hoặc `py` |
| `--ignore-agent-tools` | Bỏ qua kiểm tra công cụ agent như Claude Code |
| `--here` | Khởi tạo ngay thư mục hiện tại thay vì tạo mới (hoặc dùng `.`) |
| `--force` | Ép merge/ghi đè khi dùng `--here` (bỏ qua xác nhận) |
| `--allow-symlinks` | Lưu quyền cho symlink nằm trong dự án khi FileHelper thao tác (mặc định từ chối) |
| `--non-interactive` | Không hỏi; dùng mặc định có ghi trong tài liệu, lỗi thay vì treo khi không có mặc định an toàn |
| `--preset` | Cài preset theo ID khi khởi tạo |
| `--integration` | Tích hợp AI coding agent cần dùng (xem danh sách bằng `specify check`) |
| `--integration-options` | Tùy chọn cho tích hợp, ví dụ `--commands-dir .myagent/cmds` |
| `--extension` | Cài extension khi khởi tạo (tên có sẵn, đường dẫn hoặc URL HTTPS); lặp lại được |
| `--trust-extension-urls` | Cho phép trước việc cài extension từ URL ngoài, không hỏi |
| `--trust-integration` | Cho phép chạy gói tích hợp ngoài đã review, không hỏi |

Với Claude, lệnh được cài thành skill tên `speckit-*`:

| Skill | Tác dụng | Khi nào |
| --- | --- | --- |
| `/speckit-constitution` | Lập nguyên tắc dự án | Chính |
| `/speckit-specify` | Tạo spec nền | Chính |
| `/speckit-clarify` | Hỏi có cấu trúc để giảm rủi ro ở chỗ mơ hồ | Tùy chọn, trước `/speckit-plan` |
| `/speckit-plan` | Tạo kế hoạch hiện thực | Chính |
| `/speckit-checklist` | Tạo checklist chất lượng kiểm tra yêu cầu đầy đủ, rõ, nhất quán | Tùy chọn, sau `/speckit-plan` |
| `/speckit-tasks` | Sinh task thực hiện được | Chính |
| `/speckit-analyze` | Báo cáo nhất quán giữa các artifact | Tùy chọn, sau `/speckit-tasks`, trước `/speckit-implement` |
| `/speckit-implement` | Thực thi | Chính |
| `/speckit-converge` | Đánh giá codebase, thêm việc còn lại thành task | Chính |

Cảnh báo của CLI: thư mục agent trong dự án có thể chứa credential, token; cân nhắc thêm `.claude/` (hoặc một phần) vào `.gitignore`.

## Ví dụ Save for later   ^[spec-driven-development-2026-guide#s34] ^[spec-driven-development-2026-guide#s38]

Ví dụ end-to-end của bài: thêm tính năng "Save for later" vào trang e-commerce. Bản clip chỉ còn phần kết quả; trích đoạn spec, plan và tasks bị mất (cần xem trang gốc).

**Kết quả:** agent chạy danh sách task trong Claude Code hoặc Cursor tạo một PR duy nhất với khoảng 8 commit, mọi test xanh, diff mà reviewer đọc trong 15 phút, vì reviewer đã xem spec trước.

## Liên kết
- [[#Chọn công cụ]] **USES** → [[#Các công cụ SDD]] — chọn theo điểm mạnh từng công cụ
- [[#Quy trình với Claude Code]] **USES** → [[#Các công cụ SDD]] — dùng CLI và slash command của GitHub Spec Kit
- [[#Quy trình với GitHub Copilot]] **USES** → [[#Các công cụ SDD]] — cùng lớp Spec Kit, đổi `--ai copilot`
- [[#Quy trình với Cursor]] **USES** → [[#Các công cụ SDD]] — Plan Mode, Spec Kit qua MCP, OpenSpec
- [[#Quy trình với GitHub Copilot]] **CONTRASTS_WITH** → [[#Quy trình với Claude Code]] — chỉ khác tham số `--ai` và nơi hiện slash command
- [[#Quy trình với Cursor]] **CONTRASTS_WITH** → [[#Quy trình với Claude Code]] — diff inline trong IDE so với công cụ terminal
- [[#Cập nhật Spec Kit 1.4.5]] **RECORDS_CHANGE_OF** → [[#Quy trình với Claude Code]] — `--ai claude` thay bằng `--integration claude`; lệnh thành skill `speckit-*`
- [[#Cập nhật Spec Kit 1.4.5]] **RECORDS_CHANGE_OF** → [[#Quy trình với GitHub Copilot]] — không còn `--ai`; `--help` ghi `--integration copilot`

## Key Takeaways
- Spec Kit là lớp chung: chạy với 8 công cụ AI coding và không phụ thuộc model.
- Chọn theo nơi đang làm việc: Claude Code → Spec Kit + cc-sdd; Cursor → Plan Mode + `AGENTS.md` + Spec Kit qua MCP; AWS → Kiro; tuân thủ → Tessl; tránh khóa → OpenSpec hoặc Spec Kit.
- Chuỗi với Claude Code: init → `/constitution` → đặc tả → `/clarify` → `/plan` → `/tasks` → `/implement`; khoảng 2–6 giờ công người cho một tính năng không tầm thường.
- Với Spec Kit 1.4.5.dev0 (kiểm tra 2026-11-25): dùng `--integration` thay `--ai`, các lệnh có tên `/speckit-*`.

## Liên quan
- [[spec-driven-development]] — khái niệm SDD, vòng lặp 4 pha, EARS và constitution mà các công cụ này hiện thực, cùng nguồn

## Nguồn
- [[spec-driven-development-2026-guide]] (silver) — https://www.thebcms.com/blog/spec-driven-development/
- [[spec-kit-cli-init-check-2026-11-25]] (silver) — https://github.com/github/spec-kit
