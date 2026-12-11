---
topic: ai-coding-agents
sources: [claude-md-and-skill-md-best-practices-for-claude-code#s1-s11]
updated: 2026-12-08
---

# CLAUDE.md và SKILL.md: best practices cho Claude Code

Bài Medium của Emiliano Viada (đăng 2026-05-19) hướng dẫn dùng hai file Markdown để đưa ngữ cảnh đúng cho Claude Code. `CLAUDE.md` là bộ nhớ dự án bền vững và luật hành vi. `SKILL.md` là quy trình tái sử dụng cho một tác vụ cụ thể. Ý chính của bài: không phải viết nhiều chỉ dẫn hơn, mà là viết đúng chỉ dẫn ở đúng chỗ. Đây là bài quan điểm của một tác giả, trích dẫn tài liệu Anthropic ở vài chỗ.

## Vì sao cần hai file   ^[claude-md-and-skill-md-best-practices-for-claude-code#s1]

- Phát triển có AI hỗ trợ đã thành một phần quy trình kỹ thuật. Một trợ lý code hữu ích hay khó chịu thường tùy vào câu hỏi: *đã đưa đúng ngữ cảnh chưa?*
- Khi người mới vào dự án, ta đưa ghi chú onboarding, quyết định kiến trúc, quy ước code, lệnh cài đặt và cảnh báo lỗi hay gặp. Claude Code cần thứ tương tự.
- Hai file hữu ích nhất:
  - `CLAUDE.md` cho Claude ngữ cảnh dự án bền vững: dự án chạy thế nào, quy ước nào cần theo, chạy lệnh gì, tránh lỗi gì.
  - `SKILL.md` định nghĩa quy trình tái sử dụng: review code, tạo release notes, viết test, tài liệu hóa API hoặc bất kỳ tác vụ kỹ thuật lặp lại nào.
- Điểm mấu chốt: viết **đúng** chỉ dẫn ở **đúng** chỗ, không phải viết nhiều hơn.

## CLAUDE.md là bộ nhớ dự án   ^[claude-md-and-skill-md-best-practices-for-claude-code#s2]

`CLAUDE.md` nên hoạt động như một tài liệu onboarding gọn cho Claude Code. Theo tài liệu Anthropic mà bài trích, bộ nhớ dự án nằm ở `./CLAUDE.md` và dành cho chỉ dẫn dùng chung trong nhóm như kiến trúc dự án, chuẩn code và workflow thường gặp.

Một `CLAUDE.md` tốt trả lời các câu hỏi:

```hs
What does this project do?
How do I run it?
How do I test it?
What architecture patterns should I follow?
What should I never change without permission?
```

Ví dụ trong bài (dự án SaaS dùng Vue 3, Quasar, ExpressJS, MongoDB và serverless APIs):

```hs
# Project Context

This is a SaaS web application built with Vue 3, Quasar, ExpressJS, MongoDB, and serverless APIs.

## Common Commands

Install dependencies:
pnpm install

Run locally:
pnpm dev

Run tests:
pnpm test

Run lint:
pnpm lint

## Architecture Rules

- Controllers handle request and response only.
- Business logic belongs in services.
- Database access must go through repositories.
- Validate all external input.
- Do not edit generated files.
```

Đây là loại ngữ cảnh mà Claude không nên phải tự tìm lại ở mỗi phiên.

## Nên ghi gì vào CLAUDE.md   ^[claude-md-and-skill-md-best-practices-for-claude-code#s3]

`CLAUDE.md` tốt thì ngắn, cụ thể, thực dụng. Anthropic khuyên cụ thể, tổ chức bộ nhớ bằng heading rõ và xem lại định kỳ khi dự án tiến triển. Theo kinh nghiệm tác giả, tám mục đáng giá nhất:

```hs
Project overview
Tech stack
Common commands
Architecture rules
Coding conventions
Testing instructions
Security rules
Known gotchas
```

Quy tắc dễ nhớ:

> Put in `CLAUDE.md` what Claude should remember in almost every session.

Đừng biến file thành bãi đổ tài liệu. Tránh tài liệu API dài, quyết định cũ, changelog và thông tin hiển nhiên mà Claude suy ra được từ codebase. Một `CLAUDE.md` nhỏ và chính xác hữu ích hơn nhiều so với một file lớn và nhiễu.

## Thêm luật hành vi lấy cảm hứng từ Karpathy   ^[claude-md-and-skill-md-best-practices-for-claude-code#s4]

Andrej Karpathy chỉ ra một vấn đề quan trọng: agent code AI hay hỏng theo kiểu dự đoán được. Chúng đưa ra giả định, làm quá tay (over-engineer), sửa file không liên quan và tuyên bố thành công quá sớm. Cách giảm thực dụng là thêm một mục hành vi ngắn gần đầu `CLAUDE.md`. Bốn luật tác giả đề xuất:

```hs
## AI Coding Behavior Rules

1. Think before coding.
   Before making changes, understand the request, inspect the relevant code, identify assumptions, and ask a clarifying question when the goal is ambiguous.

2. Simplicity first.
   Implement the smallest solution that solves the problem. Avoid unnecessary abstractions, extra features, or over-engineered patterns.

3. Make surgical changes.
   Modify only the files and code required for the task. Do not refactor, reformat, rename, or “improve” unrelated code unless explicitly asked.

4. Verify the result.
   Define what success means, run the relevant checks when possible, and clearly report what was changed, tested, and not tested.
```

Bốn luật này mạnh vì nhắm vào các kiểu hỏng phổ biến nhất của code có AI. Chúng cho Claude biết không chỉ dự án là gì mà cả cách cư xử khi làm việc trong dự án, và sự phân biệt đó quan trọng.

## SKILL.md là quy trình tái sử dụng   ^[claude-md-and-skill-md-best-practices-for-claude-code#s5]

Nếu `CLAUDE.md` là bộ nhớ dự án thì `SKILL.md` là một quy trình tái sử dụng. Dùng skill khi muốn Claude làm cùng một việc một cách nhất quán:

```hs
Reviewing a pull request
Generating API documentation
Writing test cases
Creating release notes
Reviewing database migrations
Preparing a commit message
```

Skill dùng file `SKILL.md` gồm YAML frontmatter và chỉ dẫn Markdown. `description` quan trọng vì Claude dùng nó để quyết định khi nào dùng skill.

## Ví dụ skill đơn giản: review-changes   ^[claude-md-and-skill-md-best-practices-for-claude-code#s6]

Một skill đơn giản trong bài (đầu mục này trong bản clip có một dòng quảng cáo đăng ký nhận bài của Medium, không phải nội dung kỹ thuật):

```hs
---
name: review-changes
description: Review uncommitted git changes, identify risks, suggest tests, and generate a conventional commit message.
---

# Review Changes

Use this skill when reviewing local changes before a commit or pull request.

## Workflow

1. Run `git status`.
2. Run `git diff HEAD`.
3. Summarize the main changes.
4. Identify risks or regressions.
5. Suggest tests to run or add.
6. Generate a conventional commit message.

## Output Format

### Summary
Briefly describe what changed.

### Risks
List potential risks.

### Tests
Recommend tests.

### Commit Message
Suggest one conventional commit message.
```

Skill giữ việc lặp lại ra khỏi `CLAUDE.md`. Điều đó quan trọng vì `CLAUDE.md` nên tập trung vào ngữ cảnh dự án chung, không phải workflow chi tiết.

## Chọn CLAUDE.md hay SKILL.md   ^[claude-md-and-skill-md-best-practices-for-claude-code#s7]

```hs
Use CLAUDE.md for:
- Project context
- Architecture rules
- Common commands
- Coding standards
- Security constraints
- Known project gotchas
- General AI behavior rules

Use SKILL.md for:
- Code review workflows
- Release note generation
- API documentation
- Test generation
- Migration review
- PR descriptions
- Repeatable task-specific processes
```

Luật chọn: nếu Claude nên biết điều đó mọi lúc thì để vào `CLAUDE.md`. Nếu Claude chỉ cần nó cho một workflow cụ thể thì làm thành skill.

## File hỗ trợ cho skill phức tạp   ^[claude-md-and-skill-md-best-practices-for-claude-code#s8]

Skill không cần nhét hết vào một file. Tài liệu skill của Anthropic hỗ trợ các file tùy chọn như template, script, ví dụ và tài liệu tham chiếu mà Claude nạp khi cần. Ví dụ:

```hs
.claude/
  skills/
    write-pr-description/
      SKILL.md
      templates/
        pull-request-template.md
      examples/
        good-pr-description.md
```

- Ví dụ giúp tăng độ nhất quán: muốn Claude viết mô tả PR theo một phong cách thì cho nó xem một mô tả tốt trông thế nào.
- Muốn kiểm tra đầu ra thì đính kèm một script.
- Nguyên tắc kỹ thuật trích trong bài:

> Let Claude handle judgment.  
> Let scripts handle deterministic validation.

## Cấu trúc dự án đề xuất   ^[claude-md-and-skill-md-best-practices-for-claude-code#s9]

Với dự án nghiêm túc, tác giả thích cấu trúc sau:

```hs
project-root/
  CLAUDE.md

  .claude/
    skills/
      review-changes/
        SKILL.md

      write-pr-description/
        SKILL.md
        templates/
          pull-request-template.md

      generate-api-docs/
        SKILL.md
        examples/
          endpoint-example.md
```

Cấu trúc này tách bốn thứ:

```hs
Project memory
Behavior rules
Reusable workflows
Templates and examples
```

Tức là bộ nhớ dự án, luật hành vi, workflow tái sử dụng, template và ví dụ. Nó đủ đơn giản cho lập trình viên đơn lẻ và đủ cấu trúc cho một đội.

## Bảo trì như bảo trì code   ^[claude-md-and-skill-md-best-practices-for-claude-code#s10]

Hai file không nên viết một lần rồi quên. Cập nhật `CLAUDE.md` khi:

```hs
Claude repeats the same mistake
A command changes
A new convention becomes standard
The architecture changes
A teammate would need the same context
```

Cập nhật skill khi:

```hs
A workflow changes
Claude skips an important step
The output format needs improvement
A new example would improve quality
A validation script can replace manual checking
```

Hãy coi các file này là tài sản kỹ thuật sống, vì chúng đúng là như vậy.

## Kết luận   ^[claude-md-and-skill-md-best-practices-for-claude-code#s11]

- Claude Code hữu ích hơn nhiều khi ta ngừng coi nó như chatbot và coi nó như công cụ phát triển cần ngữ cảnh đúng.
- `CLAUDE.md` giúp Claude hiểu dự án, `SKILL.md` giúp Claude thực thi workflow lặp lại. Cùng nhau chúng giảm việc giải thích lặp, tăng nhất quán và làm việc với AI giống làm việc với một đồng nghiệp có kỷ luật.
- Bộ thiết lập tốt nhất không phải bộ dài nhất mà là:

```hs
Short enough to stay relevant
Specific enough to guide behavior
Structured enough to scale
Practical enough to use every day
```

- Dùng `CLAUDE.md` cho bộ nhớ dự án và luật hành vi, `SKILL.md` cho workflow tập trung, và bảo trì cả hai.
- Tác giả kết bằng ý rằng năng suất trong kỹ thuật phần mềm hiện đại không chỉ là viết code nhanh hơn mà còn là đưa cho trợ lý AI đúng ngữ cảnh.

## Liên kết
- [[#CLAUDE.md là bộ nhớ dự án]] **DETAILS** → [[#Vì sao cần hai file]] — mở rộng vai trò `CLAUDE.md` đã nêu ở phần đặt vấn đề
- [[#Nên ghi gì vào CLAUDE.md]] **DETAILS** → [[#CLAUDE.md là bộ nhớ dự án]] — nêu 8 mục và nguyên tắc ngắn gọn cho file này
- [[#Thêm luật hành vi lấy cảm hứng từ Karpathy]] **DETAILS** → [[#Nên ghi gì vào CLAUDE.md]] — mục hành vi đặt gần đầu file
- [[#SKILL.md là quy trình tái sử dụng]] **DETAILS** → [[#Vì sao cần hai file]] — mở rộng vai trò `SKILL.md`
- [[#Ví dụ skill đơn giản: review-changes]] **EXAMPLE_OF** → [[#SKILL.md là quy trình tái sử dụng]] — skill mẫu
- [[#Chọn CLAUDE.md hay SKILL.md]] **CONTRASTS_WITH** → [[#CLAUDE.md là bộ nhớ dự án]] — phân loại cái gì thuộc file nào
- [[#File hỗ trợ cho skill phức tạp]] **DETAILS** → [[#SKILL.md là quy trình tái sử dụng]] — template, script, ví dụ đi kèm skill
- [[#Cấu trúc dự án đề xuất]] **USES** → [[#File hỗ trợ cho skill phức tạp]] — thư mục skill có `templates`, `examples`
- [[#Bảo trì như bảo trì code]] **DETAILS** → [[#Chọn CLAUDE.md hay SKILL.md]] — khi nào cập nhật từng file

## Key Takeaways
- `CLAUDE.md` ghi điều Claude nên nhớ gần như mọi phiên: ngắn, cụ thể, có heading rõ.
- Bốn luật hành vi (nghĩ trước, đơn giản trước, sửa có chủ đích, kiểm chứng) đặt gần đầu `CLAUDE.md`.
- `SKILL.md` cho workflow lặp lại; cần biết mọi lúc thì `CLAUDE.md`, chỉ cần cho một workflow thì skill.
- Ví dụ giúp nhất quán, script cho kiểm tra tất định.
- Cập nhật hai file khi Claude lặp lỗi hoặc workflow đổi.

## Liên quan
- [[skill-authoring-nguyen-tac-va-cau-truc]] — hướng dẫn chính thức của Anthropic về viết skill: tên, `description`, progressive disclosure
- [[lauren-tan-bep-michelin]] — nhắc "skill là quy trình" trong cách làm việc với agent

## Nguồn
- [[claude-md-and-skill-md-best-practices-for-claude-code]] (silver) — https://medium.com/@emjovi/claude-md-and-skill-md-best-practices-for-claude-code-d0d08dee439f
