---
topic: ai-coding-agents
sources: [skill-authoring-best-practices#s0-s14]
updated: 2026-12-08
---

# Viết Skill: nguyên tắc cốt lõi và cấu trúc

Phần đầu của trang tài liệu chính thức Anthropic "Skill authoring best practices" (nguồn: platform.claude.com). Skill tốt thì ngắn gọn, có cấu trúc rõ và được thử bằng dùng thật. Phần này gồm ba nguyên tắc cốt lõi (ngắn gọn, mức tự do, thử nhiều model) và các quy ước cấu trúc (đặt tên, `description`, progressive disclosure, tham chiếu một cấp, mục lục cho file dài).

## Mở đầu   ^[skill-authoring-best-practices#s0]

Skill tốt thì ngắn gọn, có cấu trúc rõ và được thử bằng dùng thật. Hướng dẫn này đưa ra các quyết định viết skill thực dụng để Claude tìm và dùng skill hiệu quả. Cho phần khái niệm về cách Skill hoạt động, tài liệu trỏ sang trang tổng quan Agent Skills.

## Nguyên tắc cốt lõi   ^[skill-authoring-best-practices#s1]

Ba nguyên tắc: ngắn gọn, đặt mức tự do phù hợp, thử với mọi model định dùng. Chi tiết ở ba mục tiếp theo.

## Ngắn gọn là then chốt   ^[skill-authoring-best-practices#s2]

Cửa sổ ngữ cảnh là tài nguyên chung. Skill dùng chung nó với mọi thứ Claude cần: system prompt, lịch sử hội thoại, metadata của các skill khác và yêu cầu thực tế.

- Không phải token nào của skill cũng tốn ngay. Lúc khởi động chỉ metadata (`name`, `description`) của mọi skill được nạp sẵn. Claude chỉ đọc `SKILL.md` khi skill trở nên liên quan, và chỉ đọc file khác khi cần.
- Nhưng ngắn gọn trong `SKILL.md` vẫn quan trọng: một khi đã nạp, mỗi token cạnh tranh với lịch sử hội thoại và ngữ cảnh khác.

**Giả định mặc định: Claude đã rất thông minh.** Chỉ thêm ngữ cảnh Claude chưa có. Tự hỏi từng đoạn:
- "Claude có thật sự cần lời giải thích này không?"
- "Có thể giả định Claude đã biết điều này không?"
- "Đoạn này có xứng với chi phí token không?"

Ví dụ ngắn gọn (khoảng 50 token):

````
## Extract PDF text

Use pdfplumber for text extraction:

```python
import pdfplumber

with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```
````

Ví dụ quá dài dòng (khoảng 150 token):

```
## Extract PDF text

PDF (Portable Document Format) files are a common file format that contains
text, images, and other content. To extract text from a PDF, you'll need to
use a library. There are many libraries available for PDF processing, but
pdfplumber is recommended because it's easy to use and handles most cases well.
First, you'll need to install it using pip. Then you can use the code below...
```

Bản ngắn giả định Claude đã biết về PDF và cách dùng thư viện.

## Đặt mức tự do phù hợp   ^[skill-authoring-best-practices#s3]

Khớp mức chi tiết của chỉ dẫn với độ mong manh và độ biến thiên của tác vụ.

| Mức | Dùng khi | Dạng chỉ dẫn |
| --- | --- | --- |
| **Cao** | Nhiều cách đều đúng; quyết định phụ thuộc ngữ cảnh; có heuristic dẫn đường | Chỉ dẫn bằng chữ |
| **Vừa** | Có mẫu ưu tiên; chấp nhận một số biến thể; cấu hình ảnh hưởng hành vi | Pseudocode hoặc script có tham số |
| **Thấp** | Thao tác mong manh, dễ lỗi; cần nhất quán; phải theo một trình tự | Script cụ thể, ít hoặc không tham số |

Ví dụ mức cao (quy trình code review):

```
## Code review process

1. Analyze the code structure and organization
2. Check for potential bugs or edge cases
3. Suggest improvements for readability and maintainability
4. Verify adherence to project conventions
```

Ví dụ mức vừa (template báo cáo, tùy chỉnh được):

````
## Generate report

Use this template and customize as needed:

```python
def generate_report(data, format="markdown", include_charts=True):
    # Process data
    # Generate output in specified format
    # Optionally include visualizations
```
````

Ví dụ mức thấp (migration cơ sở dữ liệu, chạy đúng một lệnh):

````
## Database migration

Run exactly this script:

```bash
python scripts/migrate.py --verify --backup
```

Do not modify the command or add additional flags.
````

Phép ẩn dụ: coi Claude như một robot đang khám phá con đường.
- **Cây cầu hẹp, hai bên là vực:** chỉ có một cách đi an toàn, nên đưa rào chắn và chỉ dẫn chính xác (mức tự do thấp), ví dụ migration phải chạy đúng trình tự.
- **Cánh đồng mở, không có hiểm họa:** nhiều đường dẫn tới thành công, nên đưa hướng chung và tin Claude tìm đường tốt nhất (mức tự do cao), ví dụ code review mà ngữ cảnh quyết định cách làm hay nhất.

## Thử với mọi model định dùng   ^[skill-authoring-best-practices#s4]

Skill là phần bổ sung cho model nên hiệu quả phụ thuộc model bên dưới. Hãy thử skill với mọi model định dùng. Câu hỏi kiểm theo model:
- **Claude Haiku** (nhanh, tiết kiệm): skill đã đủ hướng dẫn chưa?
- **Claude Sonnet** (cân bằng): skill có rõ và gọn không?
- **Claude Opus** (suy luận mạnh): skill có tránh được việc giải thích thừa không?

Điều chạy hoàn hảo với Opus có thể cần nhiều chi tiết hơn cho Haiku. Nếu định dùng skill với nhiều model, hãy nhắm tới chỉ dẫn chạy tốt với tất cả.

## Cấu trúc skill   ^[skill-authoring-best-practices#s5]

Gom các quy ước cấu trúc: đặt tên, viết `description`, progressive disclosure, tránh tham chiếu lồng sâu, mục lục cho file tham chiếu dài.

## Quy ước đặt tên   ^[skill-authoring-best-practices#s6]

Dùng mẫu đặt tên nhất quán để dễ tham chiếu và bàn luận. Nên cân nhắc dạng **gerund** (động từ + -ing) vì nó mô tả rõ hoạt động hoặc năng lực mà skill cung cấp. Trường `name` chỉ dùng chữ thường, số và gạch nối.

- **Tên tốt (gerund):** `processing-pdfs`, `analyzing-spreadsheets`, `managing-databases`, `testing-code`, `writing-documentation`.
- **Chấp nhận được:** cụm danh từ (`pdf-processing`, `spreadsheet-analysis`) hoặc dạng hành động (`process-pdfs`, `analyze-spreadsheets`).
- **Tránh:**
  - tên mơ hồ: `helper`, `utils`, `tools`;
  - tên quá chung: `documents`, `data`, `files`;
  - từ dành riêng: `anthropic-helper`, `claude-tools`;
  - mẫu đặt tên không nhất quán trong cùng bộ skill.

Đặt tên nhất quán giúp: tham chiếu skill trong tài liệu và hội thoại, hiểu skill làm gì từ tên, sắp xếp và tìm kiếm trong nhiều skill, duy trì một thư viện skill chuyên nghiệp và gắn kết.

## Viết description hiệu quả   ^[skill-authoring-best-practices#s7]

Trường `description` làm cho việc khám phá skill khả thi. Nó phải nêu skill **làm gì** và **khi nào dùng**, cụ thể và có từ khóa.

- Mỗi skill có đúng một trường description.
- Description quan trọng cho việc chọn skill: Claude dùng nó để chọn đúng skill trong số có thể hơn 100 skill sẵn có. Description phải đủ chi tiết để Claude quyết định khi nào chọn skill này; phần còn lại của `SKILL.md` cho chi tiết triển khai.

Ví dụ tốt:

```
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

```
description: Analyze Excel spreadsheets, create pivot tables, generate charts. Use when analyzing Excel files, spreadsheets, tabular data, or .xlsx files.
```

```
description: Generate descriptive commit messages by analyzing git diffs. Use when the user asks for help writing commit messages or reviewing staged changes.
```

Ví dụ mơ hồ cần tránh:

```
description: Helps with documents
```

```
description: Processes data
```

```
description: Does stuff with files
```

## Mẫu progressive disclosure   ^[skill-authoring-best-practices#s8]

`SKILL.md` đóng vai trò tổng quan, trỏ Claude tới tài liệu chi tiết khi cần, như mục lục của một cẩm nang onboarding. Hướng dẫn thực dụng:
- Giữ thân `SKILL.md` dưới **500 dòng** để đạt hiệu năng tốt nhất.
- Tách nội dung ra file riêng khi gần giới hạn này.
- Dùng các mẫu ở dưới để tổ chức chỉ dẫn, code và tài nguyên.

## Tổng quan hình ảnh: từ đơn giản đến phức tạp   ^[skill-authoring-best-practices#s9]

Skill cơ bản chỉ có một file `SKILL.md` gồm metadata và chỉ dẫn. Ví dụ trong tài liệu: `pdf/SKILL.md` có frontmatter YAML (`name: PDF Processing`, `description`) và thân Markdown (mục Overview, Quick Start với code `pypdf`).

Khi skill lớn dần, có thể đính kèm nội dung bổ sung mà Claude chỉ nạp khi cần. Sơ đồ thứ hai trong tài liệu cho thấy `SKILL.md` trỏ tới `reference.md` (tính năng nâng cao) và `forms.md` (điền form).

Cây thư mục đầy đủ của một skill có thể như sau:

- `pdf/`
  - `SKILL.md`: chỉ dẫn chính (nạp khi được kích hoạt)
  - `FORMS.md`: hướng dẫn điền form (nạp khi cần)
  - `reference.md`: tham chiếu API (nạp khi cần)
  - `examples.md`: ví dụ sử dụng (nạp khi cần)
  - `scripts/`
    - `analyze_form.py`: script tiện ích (chạy, không nạp)
    - `fill_form.py`: script điền form
    - `validate.py`: script kiểm tra

## Mẫu 1: hướng dẫn tổng quan kèm tham chiếu   ^[skill-authoring-best-practices#s10]

`SKILL.md` giữ phần quick start và trỏ tới các file chi tiết:

````
---
name: pdf-processing
description: Extracts text and tables from PDF files, fills forms, and merges documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
---

# PDF Processing

## Quick start

Extract text with pdfplumber:
```python
import pdfplumber
with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```

## Advanced features

**Form filling**: See [FORMS.md](FORMS.md) for complete guide
**API reference**: See [REFERENCE.md](REFERENCE.md) for all methods
**Examples**: See [EXAMPLES.md](EXAMPLES.md) for common patterns
````

Claude chỉ nạp `FORMS.md`, `REFERENCE.md` hoặc `EXAMPLES.md` khi cần.

## Mẫu 2: tổ chức theo miền   ^[skill-authoring-best-practices#s11]

Với skill nhiều miền, tổ chức nội dung theo miền để tránh nạp ngữ cảnh không liên quan. Khi người dùng hỏi về số liệu bán hàng, Claude chỉ cần đọc schema bán hàng, không cần tài chính hay marketing. Cách này giữ token thấp và ngữ cảnh tập trung.

- `bigquery-skill/`
  - `SKILL.md` (tổng quan và điều hướng)
  - `reference/`
    - `finance.md` (doanh thu, chỉ số billing)
    - `sales.md` (cơ hội, pipeline)
    - `product.md` (dùng API, tính năng)
    - `marketing.md` (chiến dịch, attribution)

````
# BigQuery Data Analysis

## Available datasets

**Finance**: Revenue, ARR, billing → See [reference/finance.md](reference/finance.md)
**Sales**: Opportunities, pipeline, accounts → See [reference/sales.md](reference/sales.md)
**Product**: API usage, features, adoption → See [reference/product.md](reference/product.md)
**Marketing**: Campaigns, attribution, email → See [reference/marketing.md](reference/marketing.md)

## Quick search

Find specific metrics using grep:

```bash
grep -i "revenue" reference/finance.md
grep -i "pipeline" reference/sales.md
grep -i "api usage" reference/product.md
```
````

## Mẫu 3: chi tiết có điều kiện   ^[skill-authoring-best-practices#s12]

Hiện nội dung cơ bản và trỏ tới nội dung nâng cao:

```
# DOCX Processing

## Creating documents

Use docx-js for new documents. See [DOCX-JS.md](DOCX-JS.md).

## Editing documents

For simple edits, modify the XML directly.

**For tracked changes**: See [REDLINING.md](REDLINING.md)
**For OOXML details**: See [OOXML.md](OOXML.md)
```

Claude chỉ đọc `REDLINING.md` hoặc `OOXML.md` khi người dùng cần các tính năng đó.

## Tránh tham chiếu lồng sâu   ^[skill-authoring-best-practices#s13]

Claude có thể đọc một phần file khi file đó được tham chiếu từ file khác được tham chiếu. Gặp tham chiếu lồng, Claude có thể dùng lệnh như `head -100` để xem trước thay vì đọc cả file, dẫn tới thông tin không đầy đủ.

**Giữ tham chiếu sâu một cấp từ `SKILL.md`.** Mọi file tham chiếu nên liên kết trực tiếp từ `SKILL.md` để Claude đọc trọn file khi cần.

Ví dụ xấu (quá sâu):

```
# SKILL.md
See [advanced.md](advanced.md)...

# advanced.md
See [details.md](details.md)...

# details.md
Here's the actual information...
```

Ví dụ tốt (sâu một cấp):

```
# SKILL.md

**Basic usage**: [instructions in SKILL.md]
**Advanced features**: See [advanced.md](advanced.md)
**API reference**: See [reference.md](reference.md)
**Examples**: See [examples.md](examples.md)
```

## Mục lục cho file tham chiếu dài   ^[skill-authoring-best-practices#s14]

Với file tham chiếu dài hơn 100 dòng, đặt mục lục ở đầu. Việc này đảm bảo Claude thấy toàn bộ phạm vi thông tin có sẵn ngay cả khi chỉ xem trước một phần. Claude sau đó có thể đọc cả file hoặc nhảy tới phần cần. Ví dụ:

```
# API Reference

## Contents
- Authentication and setup
- Core methods (create, read, update, delete)
- Advanced features (batch operations, webhooks)
- Error handling patterns
- Code examples

## Authentication and setup
...

## Core methods
...
```

Cơ chế hệ thống tệp làm cho progressive disclosure khả thi được giải thích ở mục "Môi trường chạy" của bài [[skill-authoring-skill-co-code-va-checklist]].

## Liên kết
- [[#Ngắn gọn là then chốt]] **EXPLAINS** → [[#Nguyên tắc cốt lõi]] — nguyên tắc thứ nhất trong ba nguyên tắc
- [[#Đặt mức tự do phù hợp]] **EXPLAINS** → [[#Nguyên tắc cốt lõi]] — nguyên tắc thứ hai
- [[#Thử với mọi model định dùng]] **EXPLAINS** → [[#Nguyên tắc cốt lõi]] — nguyên tắc thứ ba
- [[#Quy ước đặt tên]] **DETAILS** → [[#Cấu trúc skill]] — quy ước cấu trúc thứ nhất
- [[#Viết description hiệu quả]] **DETAILS** → [[#Cấu trúc skill]] — quy ước cấu trúc thứ hai
- [[#Mẫu progressive disclosure]] **DETAILS** → [[#Cấu trúc skill]] — giới hạn 500 dòng và cách tách file
- [[#Tổng quan hình ảnh: từ đơn giản đến phức tạp]] **EXAMPLE_OF** → [[#Mẫu progressive disclosure]] — skill lớn dần có file đính kèm
- [[#Mẫu 1: hướng dẫn tổng quan kèm tham chiếu]] **EXAMPLE_OF** → [[#Mẫu progressive disclosure]] — mẫu thứ nhất
- [[#Mẫu 2: tổ chức theo miền]] **EXAMPLE_OF** → [[#Mẫu progressive disclosure]] — mẫu thứ hai
- [[#Mẫu 3: chi tiết có điều kiện]] **EXAMPLE_OF** → [[#Mẫu progressive disclosure]] — mẫu thứ ba
- [[#Tránh tham chiếu lồng sâu]] **DETAILS** → [[#Cấu trúc skill]] — giữ tham chiếu một cấp
- [[#Mục lục cho file tham chiếu dài]] **DETAILS** → [[#Tránh tham chiếu lồng sâu]] — xem trước một phần vẫn thấy toàn phạm vi

## Key Takeaways
- Chỉ thêm điều Claude chưa biết; mỗi đoạn phải xứng chi phí token.
- Mức tự do khớp độ mong manh: cao cho việc tùy ngữ cảnh, thấp cho thao tác dễ lỗi.
- `description` nêu skill làm gì và khi nào dùng, vì Claude chọn skill từ đó.
- Thân `SKILL.md` dưới 500 dòng; tách file theo ba mẫu progressive disclosure, tham chiếu sâu một cấp, file dài có mục lục.

## Liên quan
- [[skill-authoring-workflow-mau-va-danh-gia]] — phần tiếp theo: workflow, vòng phản hồi, mẫu thường gặp, đánh giá lặp
- [[skill-authoring-skill-co-code-va-checklist]] — phần cuối: skill có script, ghi chú kỹ thuật, checklist
- [[claude-md-va-skill-md-best-practices]] — góc nhìn thực hành của một tác giả về `CLAUDE.md` và `SKILL.md`

## Nguồn
- [[skill-authoring-best-practices]] (silver) — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
