---
topic: ai-coding-agents
sources: [skill-authoring-best-practices#s32-s47]
updated: 2026-12-08
---

# Viết Skill có code chạy được, ghi chú kỹ thuật và checklist

Phần cuối của trang tài liệu chính thức Anthropic "Skill authoring best practices". Phần này dành cho skill kèm script: xử lý lỗi trong script, script tiện ích, phân tích bằng thị giác, đầu ra trung gian kiểm được, gói phụ thuộc, môi trường chạy, tên tool MCP. Sau đó là ràng buộc frontmatter, ngân sách token và checklist ba nhóm trước khi chia sẻ skill.

## Skill có code chạy được   ^[skill-authoring-best-practices#s32]

Các mục dưới đây tập trung vào skill có script chạy được. Skill chỉ dùng chỉ dẫn markdown thì bỏ qua và nhảy tới mục [[#Checklist cho skill hiệu quả]].

## Tự giải quyết, đừng đẩy cho Claude   ^[skill-authoring-best-practices#s33]

Khi viết script cho skill, hãy xử lý các điều kiện lỗi thay vì đẩy cho Claude.

Ví dụ tốt (xử lý lỗi tường minh):

```
def process_file(path):
    """Process a file, creating it if it doesn't exist."""
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError:
        # Create file with default content instead of failing
        print(f"File {path} not found, creating default")
        with open(path, "w") as f:
            f.write("")
        return ""
    except PermissionError:
        # Provide alternative instead of failing
        print(f"Cannot access {path}, using default")
        return ""
```

Ví dụ xấu (đẩy cho Claude):

```
def process_file(path):
    # Just fail and let Claude figure it out
    return open(path).read()
```

Cũng cần giải thích và ghi tài liệu cho các tham số cấu hình để tránh "voodoo constants" (luật Ousterhout). Nếu ta không biết giá trị đúng thì Claude xác định bằng cách nào?

Ví dụ tốt (tự giải thích):

```
# HTTP requests typically complete within 30 seconds
# Longer timeout accounts for slow connections
REQUEST_TIMEOUT = 30

# Three retries balances reliability versus speed
# Most intermittent failures resolve by the second retry
MAX_RETRIES = 3
```

Ví dụ xấu (số ma thuật):

```
TIMEOUT = 47  # Why 47?
RETRIES = 5  # Why 5?
```

## Cung cấp script tiện ích   ^[skill-authoring-best-practices#s34]

Dù Claude có thể tự viết script, script dựng sẵn vẫn có lợi thế:
- đáng tin cậy hơn code sinh ra;
- tiết kiệm token (không cần đưa code vào ngữ cảnh);
- tiết kiệm thời gian (không cần sinh code);
- bảo đảm nhất quán giữa các lần dùng.

Sơ đồ trong tài liệu minh họa: file chỉ dẫn `forms.md` tham chiếu script `extract_fields.py`, và Claude chạy script mà không nạp nội dung của nó vào ngữ cảnh.

**Phân biệt quan trọng:** nói rõ trong chỉ dẫn Claude nên:
- **Chạy script** (phổ biến nhất): "Run `analyze_form.py` to extract fields";
- **Đọc làm tham chiếu** (cho logic phức tạp): "See `analyze_form.py` for the field extraction algorithm".

Với đa số script tiện ích nên chạy vì đáng tin và hiệu quả hơn. Chi tiết cách script chạy nằm ở mục [[#Môi trường chạy]].

**Ví dụ:**

````
## Utility scripts

**analyze_form.py**: Extract all form fields from PDF

```bash
python scripts/analyze_form.py input.pdf > fields.json
```

Output format:
```json
{
  "field_name": {"type": "text", "x": 100, "y": 200},
  "signature": {"type": "sig", "x": 150, "y": 500}
}
```

**validate_boxes.py**: Check for overlapping bounding boxes

```bash
python scripts/validate_boxes.py fields.json
# Returns: "OK" or lists conflicts
```

**fill_form.py**: Apply field values to PDF

```bash
python scripts/fill_form.py input.pdf fields.json output.pdf
```
````

## Dùng phân tích bằng thị giác   ^[skill-authoring-best-practices#s35]

Khi đầu vào render được thành ảnh, cho Claude phân tích ảnh:

````
## Form layout analysis

1. Convert PDF to images:
   ```bash
   python scripts/pdf_to_images.py form.pdf
   ```

2. Analyze each page image to identify form fields
3. Claude can see field locations and types visually
````

Khả năng thị giác của Claude giúp phân tích bố cục và cấu trúc.

## Tạo đầu ra trung gian kiểm chứng được   ^[skill-authoring-best-practices#s36]

Với tác vụ phức tạp, mở của, Claude có thể mắc lỗi. Mẫu **plan-validate-execute** bắt lỗi sớm: Claude trước hết tạo kế hoạch ở định dạng có cấu trúc, rồi một script kiểm kế hoạch đó trước khi thực thi.

**Ví dụ:** nhờ Claude cập nhật 50 field trong một PDF dựa trên một bảng tính. Không có kiểm tra, Claude có thể tham chiếu field không tồn tại, tạo giá trị xung đột, bỏ sót field bắt buộc hoặc áp cập nhật sai.

**Giải pháp:** dùng workflow điền form PDF đã nêu ở bài [[skill-authoring-workflow-mau-va-danh-gia]], nhưng thêm một file trung gian `changes.json` được kiểm trước khi áp thay đổi. Workflow thành: phân tích → **tạo file kế hoạch** → **kiểm kế hoạch** → thực thi → xác minh.

**Vì sao mẫu này hiệu quả:**
- **Bắt lỗi sớm:** kiểm tra thấy vấn đề trước khi áp thay đổi.
- **Máy kiểm chứng được:** script cho xác minh khách quan.
- **Lập kế hoạch đảo ngược được:** Claude lặp trên kế hoạch mà không đụng bản gốc.
- **Gỡ lỗi rõ:** thông báo lỗi trỏ vào vấn đề cụ thể.

**Khi nào dùng:** thao tác hàng loạt, thay đổi phá hủy, luật kiểm phức tạp, thao tác rủi ro cao.

**Mẹo triển khai:** làm script kiểm chi tiết, với thông báo lỗi cụ thể như "Field ‘signature\_date’ not found. Available fields: customer\_name, order\_total, signature\_date\_signed" để Claude sửa được lỗi.

## Gói phụ thuộc   ^[skill-authoring-best-practices#s37]

Skill chạy trong môi trường thực thi code có giới hạn theo nền tảng:
- **claude.ai:** cài được gói từ npm và PyPI, và kéo từ kho GitHub.
- **Claude API:** không có mạng và không cài được gói lúc chạy.

Hãy liệt kê gói cần dùng trong `SKILL.md` và kiểm tra chúng có sẵn trong tài liệu Code execution tool.

## Môi trường chạy   ^[skill-authoring-best-practices#s38]

Skill chạy trong môi trường thực thi code có truy cập hệ tệp, lệnh bash và khả năng chạy code. Giải thích khái niệm về kiến trúc này nằm ở mục "The Skills architecture" của trang tổng quan Agent Skills.

**Claude truy cập skill thế nào:**
1. **Metadata nạp sẵn:** lúc khởi động, `name` và `description` từ YAML frontmatter của mọi skill được nạp vào system prompt.
2. **Đọc file theo nhu cầu:** Claude dùng công cụ Read của bash để truy cập `SKILL.md` và file khác từ hệ tệp khi cần.
3. **Script chạy hiệu quả:** script tiện ích chạy qua bash mà không nạp toàn bộ nội dung vào ngữ cảnh; chỉ output của script tốn token.
4. **File lớn không bị phạt ngữ cảnh:** file tham chiếu, dữ liệu hay tài liệu không tốn token ngữ cảnh cho tới khi thật sự được đọc.

**Tác động tới cách viết:**
- **Đường dẫn quan trọng:** Claude duyệt thư mục skill như hệ tệp. Dùng gạch chéo xuôi (`reference/guide.md`), không dùng gạch ngược.
- **Đặt tên file mô tả:** dùng tên chỉ ra nội dung, như `form_validation_rules.md`, không phải `doc2.md`.
- **Tổ chức để dễ khám phá:** chia thư mục theo miền hoặc tính năng.
  - Tốt: `reference/finance.md`, `reference/sales.md`
  - Xấu: `docs/file1.md`, `docs/file2.md`
- **Đính kèm tài nguyên đầy đủ:** gồm tài liệu API đầy đủ, nhiều ví dụ và tập dữ liệu lớn; chúng không bị phạt ngữ cảnh cho tới khi được truy cập.
- **Ưu tiên script cho thao tác tất định:** viết `validate_form.py` thay vì nhờ Claude sinh code kiểm tra.
- **Nói rõ ý định thực thi:**
  - "Run `analyze_form.py` to extract fields" (chạy)
  - "See `analyze_form.py` for the extraction algorithm" (đọc làm tham chiếu)
- **Thử mẫu truy cập file:** xác minh Claude duyệt được cấu trúc thư mục bằng cách thử với yêu cầu thật.

**Ví dụ:**
- `bigquery-skill/`
  - `SKILL.md` (tổng quan, trỏ tới file tham chiếu)
  - `reference/`
    - `finance.md` (chỉ số doanh thu)
    - `sales.md` (dữ liệu pipeline)
    - `product.md` (phân tích sử dụng)

Khi người dùng hỏi về doanh thu, Claude đọc `SKILL.md`, thấy tham chiếu tới `reference/finance.md` và gọi bash để chỉ đọc file đó. `sales.md` và `product.md` vẫn nằm trên hệ tệp, tiêu tốn 0 token ngữ cảnh cho tới khi cần. Mô hình dựa trên hệ tệp này làm cho progressive disclosure khả thi: Claude duyệt và nạp có chọn lọc đúng thứ mỗi tác vụ cần. Chi tiết kiến trúc kỹ thuật nằm ở mục "How Skills work" của trang tổng quan Skills.

## Tham chiếu tool MCP   ^[skill-authoring-best-practices#s39]

Nếu skill dùng tool MCP (Model Context Protocol), luôn dùng tên tool đầy đủ để tránh lỗi "tool not found".

**Định dạng:** `ServerName:tool_name`

Ví dụ:

```
Use the BigQuery:bigquery_schema tool to retrieve table schemas.
Use the GitHub:create_issue tool to create issues.
```

Trong đó:
- `BigQuery` và `GitHub` là tên MCP server;
- `bigquery_schema` và `create_issue` là tên tool trong các server đó.

Thiếu tiền tố server, Claude có thể không tìm được tool, nhất là khi có nhiều MCP server.

## Đừng giả định tool đã cài   ^[skill-authoring-best-practices#s40]

Đừng giả định gói đã có sẵn:

````
**Bad example: Assumes installation**:
"Use the pdf library to process the file."

**Good example: Explicit about dependencies**:
"Install required package: `pip install pypdf`

Then use it:
```python
from pypdf import PdfReader
reader = PdfReader("file.pdf")
```"
````

## Ghi chú kỹ thuật   ^[skill-authoring-best-practices#s41]

Gom các yêu cầu kỹ thuật: ràng buộc frontmatter YAML và ngân sách token.

## Yêu cầu frontmatter YAML   ^[skill-authoring-best-practices#s42]

Frontmatter của `SKILL.md` bắt buộc có hai trường `name` và `description`, với luật kiểm hợp lệ:

| Trường | Ràng buộc |
| --- | --- |
| `name` | Tối đa 64 ký tự; chỉ chữ thường, số, gạch nối; không thẻ XML; không từ dành riêng |
| `description` | Tối đa 1.024 ký tự; không rỗng; không thẻ XML |

Chi tiết cấu trúc đầy đủ nằm ở mục "Skill structure" của trang Agent Skills.

## Ngân sách token   ^[skill-authoring-best-practices#s43]

Giữ thân `SKILL.md` dưới 500 dòng để đạt hiệu năng tốt nhất. Nếu nội dung vượt mức này, tách thành các file riêng theo các mẫu progressive disclosure đã nêu ở bài [[skill-authoring-nguyen-tac-va-cau-truc]]. Chi tiết kiến trúc nằm ở mục "How Skills work" của trang tổng quan.

## Checklist cho skill hiệu quả   ^[skill-authoring-best-practices#s44]

Trước khi chia sẻ skill, hãy kiểm tra ba nhóm: chất lượng cốt lõi, code và script, kiểm thử.

### Chất lượng cốt lõi   ^[skill-authoring-best-practices#s45]

- [ ] Description cụ thể và có từ khóa
- [ ] Description nêu cả skill làm gì và khi nào dùng
- [ ] Thân `SKILL.md` dưới 500 dòng
- [ ] Chi tiết bổ sung nằm ở file riêng (nếu cần)
- [ ] Không có thông tin phụ thuộc thời gian (hoặc nằm ở mục "old patterns")
- [ ] Thuật ngữ nhất quán
- [ ] Ví dụ cụ thể, không trừu tượng
- [ ] Tham chiếu file sâu một cấp
- [ ] Dùng progressive disclosure phù hợp
- [ ] Workflow có bước rõ ràng

### Code và script   ^[skill-authoring-best-practices#s46]

- [ ] Script giải quyết vấn đề thay vì đẩy cho Claude
- [ ] Xử lý lỗi tường minh và hữu ích
- [ ] Không có "voodoo constants" (mọi giá trị đều có lý do)
- [ ] Gói cần thiết được liệt kê trong chỉ dẫn và xác minh là có sẵn
- [ ] Script có tài liệu rõ
- [ ] Không dùng đường dẫn kiểu Windows (toàn gạch chéo xuôi)
- [ ] Có bước kiểm/xác minh cho thao tác quan trọng
- [ ] Có vòng phản hồi cho tác vụ nhạy chất lượng

### Kiểm thử   ^[skill-authoring-best-practices#s47]

- [ ] Tạo ít nhất ba đánh giá
- [ ] Đã thử với Haiku, Sonnet và Opus
- [ ] Đã thử với kịch bản dùng thật
- [ ] Đã đưa phản hồi của đội vào (nếu áp dụng)

## Liên kết
- [[#Tự giải quyết, đừng đẩy cho Claude]] **DETAILS** → [[#Skill có code chạy được]] — script phải xử lý lỗi và giải thích hằng số
- [[#Cung cấp script tiện ích]] **DETAILS** → [[#Skill có code chạy được]] — lợi ích của script dựng sẵn và chạy hay đọc
- [[#Dùng phân tích bằng thị giác]] **DETAILS** → [[#Skill có code chạy được]] — ảnh hóa đầu vào
- [[#Tạo đầu ra trung gian kiểm chứng được]] **DETAILS** → [[#Skill có code chạy được]] — mẫu plan-validate-execute
- [[#Tạo đầu ra trung gian kiểm chứng được]] **USES** → [[#Cung cấp script tiện ích]] — script kiểm kế hoạch
- [[#Gói phụ thuộc]] **PREREQUISITE_OF** → [[#Đừng giả định tool đã cài]] — liệt kê gói trước khi dùng
- [[#Môi trường chạy]] **EXPLAINS** → [[#Cung cấp script tiện ích]] — cách script được chạy qua bash
- [[#Tham chiếu tool MCP]] **DETAILS** → [[#Skill có code chạy được]] — tên tool đầy đủ
- [[#Yêu cầu frontmatter YAML]] **DETAILS** → [[#Ghi chú kỹ thuật]] — ràng buộc `name`, `description`
- [[#Ngân sách token]] **DETAILS** → [[#Ghi chú kỹ thuật]] — giới hạn 500 dòng
- [[#Chất lượng cốt lõi]] **DETAILS** → [[#Checklist cho skill hiệu quả]] — nhóm thứ nhất
- [[#Code và script]] **DETAILS** → [[#Checklist cho skill hiệu quả]] — nhóm thứ hai
- [[#Kiểm thử]] **DETAILS** → [[#Checklist cho skill hiệu quả]] — nhóm thứ ba

## Key Takeaways
- Script nên tự xử lý lỗi, mọi hằng số có lý do, và dựng sẵn thay vì để Claude sinh code.
- Nói rõ Claude chạy script hay đọc làm tham chiếu; chạy thường tốt hơn.
- Plan-validate-execute (kế hoạch kiểm được trước khi thực thi) cho thao tác hàng loạt hoặc phá hủy.
- claude.ai cài được gói, Claude API không có mạng; tool MCP dùng tên `ServerName:tool_name`.
- `name` tối đa 64 ký tự, `description` tối đa 1.024 ký tự; thân `SKILL.md` dưới 500 dòng; checklist có ba nhóm.

## Liên quan
- [[skill-authoring-nguyen-tac-va-cau-truc]] — phần đầu: nguyên tắc và cấu trúc skill
- [[skill-authoring-workflow-mau-va-danh-gia]] — phần giữa: workflow, mẫu, đánh giá lặp

## Nguồn
- [[skill-authoring-best-practices]] (silver) — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
