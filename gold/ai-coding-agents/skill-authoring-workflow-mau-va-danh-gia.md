---
topic: ai-coding-agents
sources: [skill-authoring-best-practices#s15-s31]
updated: 2026-12-08
---

# Viết Skill: workflow, vòng phản hồi, mẫu thường gặp và đánh giá lặp

Phần giữa của trang tài liệu chính thức Anthropic "Skill authoring best practices". Phần này nói cách chia tác vụ thành workflow có checklist, dựng vòng phản hồi kiểm - sửa - lặp, các hướng dẫn về nội dung, ba mẫu thường gặp, quy trình đánh giá và phát triển skill lặp với "Claude A" và "Claude B", cùng hai anti-pattern.

## Workflow và vòng phản hồi   ^[skill-authoring-best-practices#s15]

Gom hai kỹ thuật: workflow theo bước có checklist, và vòng phản hồi kiểm - sửa - lặp.

## Dùng workflow cho tác vụ phức tạp   ^[skill-authoring-best-practices#s16]

Chia thao tác phức tạp thành các bước tuần tự rõ ràng. Với workflow đặc biệt phức tạp, cung cấp một checklist để Claude chép vào câu trả lời và đánh dấu dần.

**Ví dụ 1: workflow tổng hợp nghiên cứu** (skill không có code):

````
## Research synthesis workflow

Copy this checklist and track your progress:

```
Research Progress:
- [ ] Step 1: Read all source documents
- [ ] Step 2: Identify key themes
- [ ] Step 3: Cross-reference claims
- [ ] Step 4: Create structured summary
- [ ] Step 5: Verify citations
```

**Step 1: Read all source documents**

Review each document in the `sources/` directory. Note the main arguments and supporting evidence.

**Step 2: Identify key themes**

Look for patterns across sources. What themes appear repeatedly? Where do sources agree or disagree?

**Step 3: Cross-reference claims**

For each major claim, verify it appears in the source material. Note which source supports each point.

**Step 4: Create structured summary**

Organize findings by theme. Include:
- Main claim
- Supporting evidence from sources
- Conflicting viewpoints (if any)

**Step 5: Verify citations**

Check that every claim references the correct source document. If citations are incomplete, return to Step 3.
````

Ví dụ này cho thấy workflow áp dụng được cho tác vụ phân tích không cần code. Mẫu checklist hợp với mọi quy trình nhiều bước phức tạp.

**Ví dụ 2: workflow điền form PDF** (skill có code):

````
## PDF form filling workflow

Copy this checklist and check off items as you complete them:

```
Task Progress:
- [ ] Step 1: Analyze the form (run analyze_form.py)
- [ ] Step 2: Create field mapping (edit fields.json)
- [ ] Step 3: Validate mapping (run validate_fields.py)
- [ ] Step 4: Fill the form (run fill_form.py)
- [ ] Step 5: Verify output (run verify_output.py)
```

**Step 1: Analyze the form**

Run: `python scripts/analyze_form.py input.pdf`

This extracts form fields and their locations, saving to `fields.json`.

**Step 2: Create field mapping**

Edit `fields.json` to add values for each field.

**Step 3: Validate mapping**

Run: `python scripts/validate_fields.py fields.json`

Fix any validation errors before continuing.

**Step 4: Fill the form**

Run: `python scripts/fill_form.py input.pdf fields.json output.pdf`

**Step 5: Verify output**

Run: `python scripts/verify_output.py output.pdf`

If verification fails, return to Step 2.
````

Các bước rõ ràng ngăn Claude bỏ qua bước kiểm quan trọng. Checklist giúp cả Claude và bạn theo dõi tiến độ qua quy trình nhiều bước.

## Dựng vòng phản hồi   ^[skill-authoring-best-practices#s17]

**Mẫu phổ biến:** chạy validator → sửa lỗi → lặp. Mẫu này tăng chất lượng đầu ra rất nhiều.

**Ví dụ 1: tuân thủ style guide** (không code):

```
## Content review process

1. Draft your content following the guidelines in STYLE_GUIDE.md
2. Review against the checklist:
   - Check terminology consistency
   - Verify examples follow the standard format
   - Confirm all required sections are present
3. If issues found:
   - Note each issue with specific section reference
   - Revise the content
   - Review the checklist again
4. Only proceed when all requirements are met
5. Finalize and save the document
```

Ví dụ này cho thấy mẫu vòng kiểm bằng tài liệu tham chiếu thay vì script. "Validator" là `STYLE_GUIDE.md`, và Claude kiểm bằng cách đọc rồi so sánh.

**Ví dụ 2: quy trình sửa tài liệu** (có code):

```
## Document editing process

1. Make your edits to `word/document.xml`
2. **Validate immediately**: `python ooxml/scripts/validate.py unpacked_dir/`
3. If validation fails:
   - Review the error message carefully
   - Fix the issues in the XML
   - Run validation again
4. **Only proceed when validation passes**
5. Rebuild: `python ooxml/scripts/pack.py unpacked_dir/ output.docx`
6. Test the output document
```

Vòng kiểm bắt lỗi sớm.

## Hướng dẫn về nội dung   ^[skill-authoring-best-practices#s18]

Gom hai hướng dẫn: tránh thông tin hết hạn và dùng thuật ngữ nhất quán.

## Tránh thông tin phụ thuộc thời gian   ^[skill-authoring-best-practices#s19]

Không ghi thông tin sẽ lỗi thời.

Ví dụ xấu (sẽ sai theo thời gian):

```
If you're doing this before August 2025, use the old API.
After August 2025, use the new API.
```

Ví dụ tốt (dùng mục "old patterns"):

```
## Current method

Use the v2 API endpoint: `api.example.com/v2/messages`

## Old patterns

<details>
<summary>Legacy v1 API (deprecated 2025-08)</summary>

The v1 API used: `api.example.com/v1/messages`

This endpoint is no longer supported.
</details>
```

Mục "old patterns" cho bối cảnh lịch sử mà không làm rối nội dung chính.

## Dùng thuật ngữ nhất quán   ^[skill-authoring-best-practices#s20]

Chọn một thuật ngữ và dùng xuyên suốt skill.

- **Nhất quán (tốt):** luôn "API endpoint", luôn "field", luôn "extract".
- **Không nhất quán (xấu):** trộn "API endpoint", "URL", "API route", "path"; trộn "field", "box", "element", "control"; trộn "extract", "pull", "get", "retrieve".

Nhất quán giúp Claude phân tích và theo chỉ dẫn.

## Mẫu thường gặp   ^[skill-authoring-best-practices#s21]

Gom ba mẫu hay gặp: template, ví dụ vào-ra, workflow có điều kiện.

## Mẫu template   ^[skill-authoring-best-practices#s22]

Cung cấp template cho định dạng đầu ra, chọn độ chặt theo nhu cầu.

**Yêu cầu chặt** (như phản hồi API hoặc định dạng dữ liệu):

````
## Report structure

ALWAYS use this exact template structure:

```markdown
# [Analysis Title]

## Executive summary
[One-paragraph overview of key findings]

## Key findings
- Finding 1 with supporting data
- Finding 2 with supporting data
- Finding 3 with supporting data

## Recommendations
1. Specific actionable recommendation
2. Specific actionable recommendation
```
````

**Hướng dẫn linh hoạt** (khi cần thích ứng):

````
## Report structure

Here is a sensible default format, but use your best judgment based on the analysis:

```markdown
# [Analysis Title]

## Executive summary
[Overview]

## Key findings
[Adapt sections based on what you discover]

## Recommendations
[Tailor to the specific context]
```

Adjust sections as needed for the specific analysis type.
````

## Mẫu ví dụ   ^[skill-authoring-best-practices#s23]

Với skill mà chất lượng đầu ra phụ thuộc việc thấy ví dụ, đưa các cặp input/output như khi prompt thông thường:

````
## Commit message format

Generate commit messages following these examples:

**Example 1:**
Input: Added user authentication with JWT tokens
Output:
```
feat(auth): implement JWT-based authentication

Add login endpoint and token validation middleware
```

**Example 2:**
Input: Fixed bug where dates displayed incorrectly in reports
Output:
```
fix(reports): correct date formatting in timezone conversion

Use UTC timestamps consistently across report generation
```

**Example 3:**
Input: Updated dependencies and refactored error handling
Output:
```
chore: update dependencies and refactor error handling

- Upgrade lodash to 4.17.21
- Standardize error response format across endpoints
```

Follow this style: type(scope): brief description, then detailed explanation.
````

Ví dụ truyền đạt phong cách và mức chi tiết mong muốn cho Claude rõ hơn so với chỉ mô tả.

## Mẫu workflow có điều kiện   ^[skill-authoring-best-practices#s24]

Dẫn Claude qua các điểm quyết định:

```
## Document modification workflow

1. Determine the modification type:

   **Creating new content?** → Follow "Creation workflow" below
   **Editing existing content?** → Follow "Editing workflow" below

2. Creation workflow:
   - Use docx-js library
   - Build document from scratch
   - Export to .docx format

3. Editing workflow:
   - Unpack existing document
   - Modify XML directly
   - Validate after each change
   - Repack when complete
```

## Đánh giá và lặp   ^[skill-authoring-best-practices#s25]

Gom ba cách cải tiến skill: xây đánh giá trước, phát triển lặp với Claude, quan sát Claude đi qua skill.

## Xây đánh giá trước   ^[skill-authoring-best-practices#s26]

**Tạo đánh giá TRƯỚC khi viết tài liệu dài.** Cách này bảo đảm skill giải quyết vấn đề thật thay vì ghi lại vấn đề tưởng tượng.

**Phát triển theo đánh giá (5 bước):**
1. **Tìm khoảng trống:** chạy Claude trên các tác vụ đại diện mà không có skill, ghi lại các thất bại hoặc thiếu ngữ cảnh cụ thể.
2. **Tạo đánh giá:** dựng ba kịch bản kiểm các khoảng trống đó.
3. **Lập baseline:** đo hiệu năng của Claude khi không có skill.
4. **Viết chỉ dẫn tối thiểu:** chỉ viết đủ nội dung để vá khoảng trống và qua đánh giá.
5. **Lặp:** chạy đánh giá, so với baseline, rồi tinh chỉnh.

Cách này bảo đảm ta giải quyết vấn đề thực, không đoán trước yêu cầu có thể không bao giờ xuất hiện.

**Cấu trúc một đánh giá:**

```
{
  "skills": ["pdf-processing"],
  "query": "Extract all text from this PDF file and save it to output.txt",
  "files": ["test-files/document.pdf"],
  "expected_behavior": [
    "Successfully reads the PDF file using an appropriate PDF processing library or command-line tool",
    "Extracts text content from all pages in the document without missing any pages",
    "Saves the extracted text to a file named output.txt in a clear, readable format"
  ]
}
```

## Phát triển skill lặp cùng Claude   ^[skill-authoring-best-practices#s27]

Quy trình hiệu quả nhất có chính Claude tham gia. Làm việc với một phiên bản Claude ("Claude A") để tạo skill mà các phiên bản khác ("Claude B") sẽ dùng. Claude A giúp thiết kế và tinh chỉnh chỉ dẫn, còn Claude B thử chúng trên việc thật. Cách này hiệu quả vì model Claude vừa viết được chỉ dẫn agent hiệu quả vừa nhận ra agent cần thông tin gì.

**Tạo skill mới (7 bước):**
1. **Hoàn thành một tác vụ không có skill:** giải một vấn đề cùng Claude A bằng prompt thường. Khi làm, ta tự nhiên đưa ngữ cảnh, giải thích sở thích và chia sẻ kiến thức quy trình. Chú ý thông tin nào ta lặp đi lặp lại.
2. **Xác định mẫu tái sử dụng:** sau khi xong, xác định ngữ cảnh đã đưa mà hữu ích cho các tác vụ tương tự.
   - *Ví dụ:* sau một phân tích BigQuery, ta có thể đã đưa tên bảng, định nghĩa field, luật lọc (như "luôn loại tài khoản test") và các mẫu query thường gặp.
3. **Nhờ Claude A tạo skill:** "Create a Skill that captures this BigQuery analysis pattern we just used. Include the table schemas, naming conventions, and the rule about filtering test accounts."
4. **Rà soát độ gọn:** kiểm Claude A không thêm giải thích thừa, ví dụ: "Remove the explanation about what win rate means - Claude already knows that."
5. **Cải thiện kiến trúc thông tin:** nhờ Claude A tổ chức nội dung tốt hơn, ví dụ: "Organize this so the table schema is in a separate reference file. We might add more tables later."
6. **Thử trên tác vụ tương tự:** dùng skill với Claude B (phiên bản mới có nạp skill) trên các ca liên quan. Quan sát Claude B có tìm đúng thông tin, áp dụng đúng luật và xử lý được tác vụ không.
7. **Lặp theo quan sát:** nếu Claude B gặp khó hoặc bỏ sót, quay lại Claude A với chi tiết cụ thể: "When Claude used this Skill, it forgot to filter by date for Q4. Should we add a section about date filtering patterns?"

**Lặp trên skill hiện có:** cùng mô hình phân cấp tiếp tục khi cải thiện skill. Ta xen kẽ giữa:
- **Làm việc với Claude A** (chuyên gia giúp tinh chỉnh skill);
- **Thử với Claude B** (agent dùng skill làm việc thật);
- **Quan sát hành vi Claude B** và mang hiểu biết quay lại Claude A.

Sáu bước lặp:
1. **Dùng skill trong workflow thật:** đưa Claude B (có nạp skill) các tác vụ thật, không phải kịch bản thử.
2. **Quan sát hành vi Claude B:** ghi lại chỗ nó vướng, thành công hoặc chọn bất ngờ.
   - *Ví dụ quan sát:* "When I asked Claude B for a regional sales report, it wrote the query but forgot to filter out test accounts, even though the Skill mentions this rule."
3. **Quay lại Claude A để cải thiện:** chia sẻ `SKILL.md` hiện tại và mô tả điều đã quan sát: "I noticed Claude B forgot to filter test accounts when I asked for a regional report. The Skill mentions filtering, but maybe it’s not prominent enough?"
4. **Xem đề xuất của Claude A:** có thể gợi ý sắp xếp lại để luật nổi bật hơn, dùng ngôn ngữ mạnh hơn như "MUST filter" thay vì "always filter", hoặc cấu trúc lại phần workflow.
5. **Áp dụng và thử thay đổi:** cập nhật skill theo tinh chỉnh của Claude A, rồi thử lại với Claude B trên yêu cầu tương tự.
6. **Lặp theo cách dùng:** tiếp tục vòng quan sát - tinh chỉnh - thử khi gặp kịch bản mới. Mỗi vòng cải thiện skill dựa trên hành vi agent thật, không phải giả định.

**Thu thập phản hồi của đội:**
1. Chia sẻ skill cho đồng nghiệp và quan sát cách họ dùng.
2. Hỏi: skill có kích hoạt đúng lúc không? Chỉ dẫn có rõ không? Còn thiếu gì?
3. Đưa phản hồi vào để vá các khoảng trống trong cách dùng của chính ta.

**Vì sao cách này hiệu quả:** Claude A nhận ra nhu cầu của agent, ta cung cấp chuyên môn miền, Claude B bộc lộ khoảng trống qua dùng thật, và lặp tinh chỉnh cải thiện skill theo hành vi quan sát được thay vì giả định.

## Quan sát cách Claude đi qua skill   ^[skill-authoring-best-practices#s28]

Khi lặp trên skill, chú ý cách Claude thật sự dùng chúng. Theo dõi:
- **Đường khám phá bất ngờ:** Claude đọc file theo thứ tự ta không lường trước? Có thể cấu trúc chưa trực quan như ta nghĩ.
- **Bỏ lỡ liên kết:** Claude không theo tham chiếu tới file quan trọng? Liên kết có thể cần rõ hoặc nổi bật hơn.
- **Phụ thuộc quá mức vào một mục:** nếu Claude đọc lại cùng một file nhiều lần, cân nhắc đưa nội dung đó vào `SKILL.md` chính.
- **Nội dung bị bỏ qua:** nếu Claude không bao giờ mở một file đính kèm, file đó có thể thừa hoặc chưa được báo hiệu tốt trong chỉ dẫn chính.

Hãy lặp theo các quan sát này thay vì giả định. `name` và `description` trong metadata đặc biệt quan trọng, vì Claude dùng chúng để quyết định có kích hoạt skill cho tác vụ hiện tại không. Cần chắc chúng mô tả rõ skill làm gì và khi nào nên dùng.

## Anti-pattern cần tránh   ^[skill-authoring-best-practices#s29]

Gom hai điều cần tránh: đường dẫn kiểu Windows và đưa quá nhiều lựa chọn.

## Tránh đường dẫn kiểu Windows   ^[skill-authoring-best-practices#s30]

Luôn dùng dấu gạch chéo xuôi trong đường dẫn, kể cả trên Windows:
- ✓ **Tốt:** `scripts/helper.py`, `reference/guide.md`
- ✗ **Tránh:** `scripts\helper.py`, `reference\guide.md`

Đường dẫn kiểu Unix chạy trên mọi nền tảng, còn đường dẫn kiểu Windows gây lỗi trên hệ Unix.

## Tránh đưa quá nhiều lựa chọn   ^[skill-authoring-best-practices#s31]

Đừng trình bày nhiều cách tiếp cận nếu không cần:

````
**Bad example: Too many choices** (confusing):
"You can use pypdf, or pdfplumber, or PyMuPDF, or pdf2image, or..."

**Good example: Provide a default** (with escape hatch):
"Use pdfplumber for text extraction:
```python
import pdfplumber
```

For scanned PDFs requiring OCR, use pdf2image with pytesseract instead."
````

## Liên kết
- [[#Dùng workflow cho tác vụ phức tạp]] **DETAILS** → [[#Workflow và vòng phản hồi]] — kỹ thuật thứ nhất
- [[#Dựng vòng phản hồi]] **DETAILS** → [[#Workflow và vòng phản hồi]] — kỹ thuật thứ hai
- [[#Dựng vòng phản hồi]] **USES** → [[#Dùng workflow cho tác vụ phức tạp]] — vòng kiểm gắn vào bước của workflow
- [[#Tránh thông tin phụ thuộc thời gian]] **DETAILS** → [[#Hướng dẫn về nội dung]] — hướng dẫn thứ nhất
- [[#Dùng thuật ngữ nhất quán]] **DETAILS** → [[#Hướng dẫn về nội dung]] — hướng dẫn thứ hai
- [[#Mẫu template]] **DETAILS** → [[#Mẫu thường gặp]] — mẫu thứ nhất
- [[#Mẫu ví dụ]] **DETAILS** → [[#Mẫu thường gặp]] — mẫu thứ hai
- [[#Mẫu workflow có điều kiện]] **DETAILS** → [[#Mẫu thường gặp]] — mẫu thứ ba
- [[#Xây đánh giá trước]] **DETAILS** → [[#Đánh giá và lặp]] — cách thứ nhất
- [[#Phát triển skill lặp cùng Claude]] **DETAILS** → [[#Đánh giá và lặp]] — cách thứ hai
- [[#Quan sát cách Claude đi qua skill]] **DETAILS** → [[#Đánh giá và lặp]] — cách thứ ba
- [[#Phát triển skill lặp cùng Claude]] **PREREQUISITE_OF** → [[#Quan sát cách Claude đi qua skill]] — quan sát Claude B là bước của vòng lặp
- [[#Tránh đường dẫn kiểu Windows]] **DETAILS** → [[#Anti-pattern cần tránh]] — điều cần tránh thứ nhất
- [[#Tránh đưa quá nhiều lựa chọn]] **DETAILS** → [[#Anti-pattern cần tránh]] — điều cần tránh thứ hai

## Key Takeaways
- Workflow dạng checklist ngăn Claude bỏ bước kiểm; vòng phản hồi là chạy validator, sửa, lặp.
- Không ghi thông tin phụ thuộc thời gian; dùng một thuật ngữ nhất quán.
- Ba mẫu: template (chặt hoặc linh hoạt), cặp ví dụ vào-ra, workflow có điều kiện.
- Tạo đánh giá trước khi viết tài liệu dài, rồi lặp với Claude A (thiết kế) và Claude B (thử trên việc thật).
- Dùng gạch chéo xuôi và đưa một mặc định kèm lối thoát thay vì nhiều lựa chọn.

## Liên quan
- [[skill-authoring-nguyen-tac-va-cau-truc]] — phần trước: nguyên tắc cốt lõi và cấu trúc skill
- [[skill-authoring-skill-co-code-va-checklist]] — phần sau: skill có script, ghi chú kỹ thuật, checklist

## Nguồn
- [[skill-authoring-best-practices]] (silver) — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
