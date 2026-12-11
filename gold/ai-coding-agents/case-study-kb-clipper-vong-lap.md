---
topic: ai-coding-agents
sources: [case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s1-s13]
updated: 2026-12-02
---

# Case study: vòng lặp constitution → code → verification cho kb-clipper

Lần chạy thật đầu tiên của vòng lặp constitution → tầng 1 → tầng 2 → tầng 3 trong vault, trên công cụ clip web `tools/clipper`
(Node + Defuddle) khi clip 174 trang docs Databricks. Sau hai vòng spot check tay, công cụ được dựng lại thành 4 lớp: constitution
11 luật, codebase một hàm `extract()`, lint 11 rule có baseline, verification so với HTML gốc, cộng 30 test hồi quy. Tầng 3 bắt
thêm 3 lỗi mất nội dung mà spot check tay bỏ sót; kết quả cuối: 174/174 trang đạt.

## Bối cảnh: sửa lỗi bằng spot check tay   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s1-s2]

Ngày 2026-11-30, `tools/clipper/clip.mjs` (Node, dùng Defuddle) clip 174 trang docs.databricks.com để ôn đề Data Engineer Associate. Công cụ được dựng lại theo
vòng lặp của trang serving *vong-lap-constitution-code-verification*; đây là lần đầu vòng lặp đó chạy thật trong vault, trên một
công cụ nhỏ thay vì repo dữ liệu.

Spot check vòng 1 (đọc tay 2 trang, rồi quét 174 file bằng regex):

| Lỗi | Số đo |
| --- | --- |
| Trang có tab SQL/Python/R/Scala chỉ còn tab đầu | COPY INTO: HTML 12 khối code, file 3 |
| Hộp ghi chú ra `> [!-secondary] \-secondary` | mọi trang có note/warning |
| Khối text / R gắn nhãn ` ```markdown ` | 43 file |
| Trang tên ngắn (`join`, `GRANT`) có title "Databricks on AWS" | 21 file |
| Ảnh vào `bronze/<thư mục con>/attachments` thay vì `bronze/attachments` | 104 ảnh |

Spot check vòng 2:

| Lỗi | Số đo |
| --- | --- |
| Ý ngang hàng trong danh sách lồng bị thụt thêm một bậc (Defuddle 0.19.6 cộng thụt tuyệt đối với thụt theo ý cha) | trang file arrival, GRANT, CREATE STREAMING TABLE… |
| Icon nhúng `data:` bị bỏ, câu còn "clicking the icon" | 6 chỗ |

Mỗi lần sửa phải clip lại 174 trang và đọc tay lại; không có gì giữ lỗi đã sửa không quay lại, và không biết còn lỗi ở trang
chưa đọc.

## Bốn lớp của clipper   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s3]

| Tầng | File | Chạy khi | Làm gì |
| --- | --- | --- | --- |
| Constitution | `CONSTITUTION.md` | khi thêm luật | 11 luật C1–C11 (EARS), mỗi luật ghi "Kiểm bởi" |
| 1. Codebase | `lib/extract.mjs`, `patch-defuddle.mjs` | mỗi lần clip | hàm `extract(html, url)` không gọi mạng; sửa DOM trước Defuddle, sửa markdown sau |
| 2. Lint | `lib/rules.mjs`, `check.mjs`, `lint-baseline.json` | sau mỗi trang (như hook), `npm run check` | 11 rule L01–L11 đọc markdown, offline, ratchet theo baseline |
| 3. Verification | `verify.mjs` | sau một đợt clip, khi sửa `lib/` | tải lại trang gốc, so V01–V07 |
| Hồi quy | `test/regression.test.mjs`, `test/fixtures/` | `npm test` | mỗi bug một test trên HTML lưu sẵn, offline |

Quyết định chính: clip thật, test và verification cùng đi qua **một** hàm `extract()`, nên cái được kiểm là đúng đường xử lý đang chạy.

## Constitution 11 luật   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s4]

| Luật | Nội dung |
| --- | --- |
| C1 | front matter đủ |
| C2 | title là tên trang |
| C3 | không mất nội dung: code đóng mở cân bằng, số khối = số `<pre>` ngoài bảng |
| C4 | code đúng ngôn ngữ |
| C5 | callout chuẩn Obsidian |
| C6 | đủ mọi tab |
| C7 | danh sách đúng cấp |
| C8 | ảnh trong `bronze/attachments` và tồn tại |
| C9 | icon giữ chữ thay thế |
| C10 | không sót HTML / entity |
| C11 | cảnh báo trang < 150 từ |

Luật chưa có máy kiểm vào mục *Chưa quy định*; không thêm luật chỉ bằng chữ.

## Tầng 1: codebase   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s5]

| Hàm (`lib/extract.mjs`) | Việc |
| --- | --- |
| `unfoldTabs` | gỡ mọi tab, mỗi tab dưới nhãn in đậm |
| `inlineIcons` | icon `data:` → chữ thay thế in đậm |
| `flattenPrism` | dựng lại khối code Prism thành `<pre><code>` sạch; code trong ô bảng → code inline |
| `codeLangs` + `relabelFences` | gắn lại ngôn ngữ thật theo thứ tự khối |
| `fixCallouts` | sửa hộp ghi chú `[!-secondary]` thành callout chuẩn Obsidian (C5) |
| `fixTitle` | dùng `<h1>` khi `<title>` là "tên \| site" |
| `isDocusaurus` | tắt bước cắt boilerplate của Defuddle chỉ trên trang docs |

`patch-defuddle.mjs` vá lỗi thụt lề của Defuddle, chạy nhiều lần không sao, gắn vào `postinstall` để không mất khi `npm install`.
Sửa riêng một loại site (Docusaurus) thì đặt sau điều kiện nhận dạng DOM của site đó.

## Tầng 2: lint và baseline   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s6]

- 11 rule, mỗi rule ứng một luật; thông báo lỗi nói nguyên nhân gốc và chỗ sửa (L07: "lỗi thụt kép của Defuddle; chạy
  `node patch-defuddle.mjs`").
- Chạy ngay sau mỗi trang trong `clip.mjs`; `--strict` không ghi trang vi phạm. Chỉ lint file có tag `clippings`.
- Trên các bản clip lỗi cũ, lint bắt được L02, L05, L06, L07.
- Baseline: lint toàn `bronze/` ra 115 vi phạm cũ (82 khóa) — ảnh trỏ `raw/attachments`, `<svg>`/`<iframe>` sót. Bronze không
  được sửa nên vào `lint-baseline.json`; chỉ vi phạm mới làm fail; `--update-baseline` từ chối thêm (thử: 8 vi phạm mới bị từ
  chối, baseline giữ 82).
- Giới hạn: L07 chỉ bắt thụt dư từ 2 bậc. Thụt dư đúng 1 bậc trông như ý con hợp lệ trong markdown, lint không phân biệt được →
  check đó lên tầng 3 (V06).

## Tầng 3: verification   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s7]

`verify.mjs` tải lại trang gốc (có `--cache`), lấy phần `article` của HTML rồi so với file:

| Check | Luật | So gì |
| --- | --- | --- |
| V01 | C3 | số `<pre>` ngoài bảng = số khối code |
| V02 | C4 | ngôn ngữ từng khối khớp `language-*` |
| V03 | C5 | số hộp ghi chú ≤ số callout |
| V04 | C6 | mọi nhãn tab có trong file |
| V05 | C9 | chữ thay thế của mọi icon có trong file |
| V06 | C7 | mỗi ý danh sách (nội dung duy nhất) đúng độ sâu |
| V07 | C8 | số ảnh (cảnh báo) |

Lần chạy đầu trên 174 file, sau khi đã sửa mọi lỗi spot check tìm được: 16 không đạt (V01 4, V03 4, V04 6, V06 2).

## Bug chỉ tầng 3 bắt được   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s8]

| Bug | Bắt bởi | Nguyên nhân | Sửa ở |
| --- | --- | --- | --- |
| *Declarative Automation Bundles resources* cụt: 106 khối code còn 12, 4/45 mục h2 | V01 | ô bảng chứa đúng chữ `comment` khớp mẫu boilerplate `/^Comments?$/` của Defuddle → cắt toàn bộ phần sau (1.140 phần tử) | tầng 1: `isDocusaurus` → `removeContentPatterns: false` |
| Khối kết quả chỉ có chữ số (`25`) biến mất — trang variant 55 → 52 | V01 | `standardize` của Defuddle đọc dòng chỉ có chữ số trong cấu trúc `token-line` là cột số dòng | tầng 1: `flattenPrism` |
| Code SQL nhiều dòng trong ô bảng thành một dòng có ` ```sql ` — update-schema 48 → 36 | V01 | khối code nằm trong `<td>` | tầng 1: `flattenPrism`; tầng 2: thêm L11 |

Cả ba là mất hoặc hỏng nội dung trên trang spot check tay không mở tới.

## Báo động giả của bộ kiểm   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s9]

Bộ kiểm cũng có bug; sửa check, không nới luật:

| Báo động giả | Nguyên nhân | Sửa |
| --- | --- | --- |
| V04 thiếu nhãn "Catalog Explorer", "Databricks notebook"… (5 trang) | HTML dùng `&nbsp;`, markdown là dấu cách | chuẩn hoá khoảng trắng |
| V06 sai cấp (2 trang) | cùng câu ở hai độ sâu | chỉ đối chiếu ý có nội dung duy nhất |
| V03 thiếu callout (2 trang) | Defuddle bỏ ghi chú pháp lý "subject to the Databricks License / Privacy Notice" | cần phán đoán: chấp nhận, ghi *Chưa quy định*, loại khỏi V03 |
| L02 bắt "DRD — Audit trail…" (5 file) | gạch dài là dấu phân cách bình thường | L02 chỉ bắt ` \| ` |
| L01 bắt DRD / PDF xuất ra (32 vi phạm) | lint áp mọi file bronze | chỉ lint file có tag `clippings` |

## Kiểm chứng bộ test   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s10]

10 fixture HTML (một trang mỗi bug), 30 test: mỗi fixture chạy lint + verification, cộng một test triệu chứng cho mỗi bug.
Gỡ bản vá Defuddle (khôi phục `markdown.js` gốc) → 5 test fail (2 test C7 riêng, 3 test verification); chạy lại
`patch-defuddle.mjs` → 30/30 đạt, file vá giống hệt bản trước.

## Kết quả   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s11]

| Đo | Trước | Sau |
| --- | --- | --- |
| Cách tìm lỗi | đọc tay vài trang | lint + verification 174 trang |
| Lint trên 174 trang | — | 0 vi phạm |
| Verification V01–V06 | 16 không đạt | 174/174 đạt |
| Trang Bundles resources | 12 khối code, 4 mục h2 | 106 khối code, 45 mục h2 |
| Test hồi quy | 0 | 30, offline |
| Lint toàn bronze | — | 0 vi phạm mới; 82 khóa cũ trong baseline |

Sau đó 174 trang được compile thành topic gold `databricks-docs` (2.119 section, `kb_audit` không có link / citation gãy).

## Bài học   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s12]

- Spot check tay chỉ phủ vài trang; ba lỗi mất nội dung nặng nhất nằm ở trang không ai mở. Verification so với nguồn phủ hết.
- Lint không thấy lỗi mà markdown kết quả trông hợp lệ (thụt dư một bậc, trang bị cắt) — cần tầng có nguồn gốc để so.
- Bộ kiểm cũng sinh lỗi (5 loại báo động giả); vòng lặp áp cho cả check: sửa check, ghi việc cần phán đoán, không nới luật.
- Kiểm chứng test bằng cách gỡ bản sửa rồi xem test có fail không.
- Dữ liệu không được sửa (bronze cũ) thì dùng baseline chỉ được ngắn đi, thay vì tắt luật.
- Sửa riêng một loại site đặt sau điều kiện nhận dạng site, để không đổi hành vi với site khác.

## Áp lại cho công cụ khác   ^[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30#s13]

1. Gom đường xử lý vào một hàm không gọi mạng, để chạy thật, test và verification dùng chung.
2. Viết constitution: mỗi luật một dòng, cột "Kiểm bởi".
3. Lint những gì đọc được từ kết quả; verification những gì cần nguồn gốc.
4. Mỗi bug: lưu input vào fixture, viết test tái hiện, sửa ở tầng rẻ nhất, thêm "Kiểm bởi".
5. Lập baseline cho vi phạm cũ, chỉ cho phép rút ngắn.

## Liên kết
- [[#Bug chỉ tầng 3 bắt được]] **EXAMPLE_OF** → [[#Tầng 3: verification]] — ba lỗi V01 tìm ra sau khi spot check tay đã xong
- [[#Báo động giả của bộ kiểm]] **DETAILS** → [[#Tầng 3: verification]] — lỗi của chính các check V03, V04, V06 và cách sửa
- [[#Kiểm chứng bộ test]] **VERIFIES** → [[#Tầng 1: codebase]] — gỡ `patch-defuddle.mjs` thì 5 test fail
- [[#Constitution 11 luật]] **PREREQUISITE_OF** → [[#Tầng 2: lint và baseline]] — mỗi rule lint ứng với một luật C1–C11
- [[#Bối cảnh: sửa lỗi bằng spot check tay]] **CONTRASTS_WITH** → [[#Kết quả]] — đọc tay vài trang so với kiểm 174 trang

## Key Takeaways
- Ba lỗi mất nội dung nặng nhất (trang cụt 106 → 12 khối code, khối `25` biến mất, code trong ô bảng vỡ) chỉ tầng 3 bắt được.
- Lint (tầng 2) không thấy lỗi khi markdown kết quả trông hợp lệ; check đó phải lên tầng có nguồn gốc.
- Bộ kiểm có 5 loại báo động giả; sửa check chứ không nới luật, việc cần phán đoán ghi vào *Chưa quy định*.
- Baseline chỉ được ngắn đi cho dữ liệu không được sửa; test được kiểm chứng bằng cách gỡ bản sửa.

## Liên quan
- [[trusted-agent-environment]] — tháp niềm tin và "mỗi lần sửa → một kiểm tra tất định" mà case study này áp vào clipper
- [[vaccine-tang-2-lint-ci]] — cùng pattern lint ratchet theo baseline, thông báo lỗi chỉ cách sửa
- [[vaccine-tang-3-verification]] — cùng quy tắc chuyển check xuống tầng rẻ hơn, giữ tầng 3 làm lưới an toàn
- [[de-learning-resources/databricks-de-associate-doc-links]] — bộ 174 link docs được clip trong case study

## Nguồn
- [[case-study-kb-clipper-vong-lap-constitution-code-verification-2026-11-30]] (silver) — ghi chép phiên Claude Code 2026-11-30
