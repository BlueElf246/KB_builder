---
title: "Case study — Áp vòng lặp constitution → code → verification cho kb-clipper"
source: "Phiên Claude Code 2026-11-30 (research_space/tools/clipper)"
author: "Claude Code"
created: 2026-11-30
description: "Ghi chép thực tế khi áp vòng lặp constitution → tầng 1 codebase → tầng 2 lint → tầng 3 verification cho công cụ clip web vào bronze: lỗi gặp, nơi sửa, bug chỉ tầng 3 bắt được, báo động giả của bộ kiểm, số đo trước/sau."
tags:
  - "case-study"
  - "ai-coding-agents"
  - "verification"
---
# Case study — Áp vòng lặp constitution → code → verification cho kb-clipper

Ngày 2026-11-30, `tools/clipper/clip.mjs` (Node, dùng Defuddle) được dùng để clip 174 trang docs.databricks.com phục vụ ôn đề
Databricks Data Engineer Associate. Sau hai vòng spot check bằng tay, công cụ được dựng lại theo vòng lặp trong trang serving
*vong-lap-constitution-code-verification* (constitution → tầng 1 codebase → tầng 2 lint/CI → tầng 3 verification → lỗi thì
sửa ở tầng rẻ nhất). Đây là lần đầu vòng lặp đó được chạy thật trong vault, trên một công cụ nhỏ thay vì repo dữ liệu.

## Bối cảnh: sửa lỗi bằng spot check tay

Vòng 1 (đọc tay 2 trang, rồi quét 174 file bằng regex) tìm được:

| Lỗi | Số đo |
| --- | --- |
| Trang có tab SQL/Python/R/Scala chỉ còn tab đầu | trang COPY INTO: HTML 12 khối code, file 3 |
| Hộp ghi chú ra `> [!-secondary] \-secondary` | mọi trang có note/warning |
| Khối text / R gắn nhãn ` ```markdown ` | 43 file |
| Trang tên ngắn (`join`, `GRANT`) có title "Databricks on AWS" | 21 file |
| Ảnh vào `bronze/<thư mục con>/attachments` thay vì `bronze/attachments` | 104 ảnh |

Vòng 2 (người dùng yêu cầu spot check thêm) tìm được:

| Lỗi | Số đo |
| --- | --- |
| Ý ngang hàng trong danh sách lồng bị thụt thêm một bậc (lỗi của Defuddle 0.19.6: thụt tuyệt đối cộng thụt theo ý cha) | trang file arrival, GRANT, CREATE STREAMING TABLE… |
| Icon giao diện nhúng `data:` bị bỏ, câu còn "clicking the icon" | 6 chỗ |

Mỗi lỗi sửa xong phải clip lại cả 174 trang và đọc tay lại. Không có gì bảo đảm lỗi đã sửa không quay lại, và không biết
còn lỗi nào ở các trang chưa đọc.

## Ánh xạ khung vào clipper

| Tầng | File | Chạy khi | Làm gì |
| --- | --- | --- | --- |
| Constitution | `CONSTITUTION.md` | khi thêm luật | 11 luật C1–C11 viết theo EARS, mỗi luật ghi "Kiểm bởi" |
| 1. Codebase | `lib/extract.mjs`, `patch-defuddle.mjs` | mỗi lần clip | một hàm `extract(html, url)` không gọi mạng; sửa DOM trước Defuddle, sửa markdown sau Defuddle |
| 2. Lint | `lib/rules.mjs`, `check.mjs`, `lint-baseline.json` | sau mỗi trang (như hook), `npm run check` | 11 rule L01–L11 đọc file markdown, không cần mạng; ratchet theo baseline |
| 3. Verification | `verify.mjs` | sau một đợt clip, khi sửa `lib/` | tải lại trang gốc, đếm trong HTML rồi so với file: V01–V07 |
| Hồi quy | `test/regression.test.mjs`, `test/fixtures/` | `npm test` | mỗi bug đã gặp là một test trên HTML lưu sẵn, chạy offline |

Quyết định thiết kế chính: clip thật, test và verification cùng đi qua **một** hàm `extract()`, nên cái được kiểm là đúng
đường xử lý đang chạy.

## Constitution

11 luật cho một file clip: front matter đủ (C1); title là tên trang (C2); không mất nội dung, code đóng mở cân bằng, số khối =
số `<pre>` ngoài bảng (C3); code mang đúng ngôn ngữ (C4); callout chuẩn Obsidian (C5); đủ mọi tab (C6); danh sách đúng cấp (C7);
ảnh trong `bronze/attachments` và tồn tại (C8); icon giữ chữ thay thế (C9); không sót HTML/entity (C10); cảnh báo trang < 150 từ
(C11). Luật nào chưa có máy kiểm thì vào mục *Chưa quy định*; không thêm luật chỉ bằng chữ.

## Tầng 1 — codebase

Các hàm trong `lib/extract.mjs`: `unfoldTabs` (gỡ mọi tab, mỗi tab dưới nhãn in đậm), `inlineIcons` (icon `data:` → chữ in
đậm), `flattenPrism` (dựng lại khối code Prism thành `<pre><code>` sạch; code trong ô bảng thành code inline), `codeLangs` +
`relabelFences` (gắn lại ngôn ngữ thật theo thứ tự khối), `fixCallouts`, `fixTitle` (dùng `<h1>` khi `<title>` là "tên | site"),
`isDocusaurus` (tắt bước cắt boilerplate của Defuddle chỉ trên trang docs). `patch-defuddle.mjs` vá lỗi thụt lề của Defuddle,
chạy được nhiều lần, gắn vào `postinstall` để không mất khi `npm install` lại.

Sửa riêng một loại site (Docusaurus) thì đặt điều kiện theo dấu hiệu DOM của site đó, không đổi hành vi cho site khác.

## Tầng 2 — lint

11 rule, mỗi rule ứng với một luật và thông báo lỗi nói nguyên nhân gốc + chỗ sửa (ví dụ L07: "lỗi thụt kép của Defuddle;
chạy `node patch-defuddle.mjs`"). Lint chạy ngay sau mỗi trang trong `clip.mjs`; `--strict` không ghi trang vi phạm. Chỉ lint
file có tag `clippings` (DRD, PDF xuất ra không thuộc phạm vi). Chạy trên các bản clip lỗi cũ, lint bắt được L02, L05, L06, L07.

Baseline: lint toàn bộ `bronze/` ra 115 vi phạm cũ (82 khóa) ở clip trước ngày 2026-11-30 — ảnh còn trỏ `raw/attachments`,
`<svg>`/`<iframe>` sót lại. Bronze không được sửa nên toàn bộ vào `lint-baseline.json`; chỉ vi phạm mới làm fail, và
`--update-baseline` từ chối thêm vi phạm mới (đã thử: 8 vi phạm mới bị từ chối, baseline giữ 82).

Giới hạn tìm ra: L07 chỉ bắt được thụt dư từ 2 bậc. Thụt dư đúng 1 bậc (trường hợp phổ biến nhất) trông giống một ý con hợp
lệ trong markdown — lint không phân biệt được, nên check đó phải đẩy lên tầng 3 (V06).

## Tầng 3 — verification

`verify.mjs` tải lại trang gốc (có `--cache`), lấy phần `article` của HTML rồi so với file:

| Check | Luật | So gì |
| --- | --- | --- |
| V01 | C3 | số `<pre>` ngoài bảng = số khối code |
| V02 | C4 | ngôn ngữ từng khối khớp `language-*` của HTML |
| V03 | C5 | số hộp ghi chú ≤ số callout |
| V04 | C6 | mọi nhãn tab có trong file |
| V05 | C9 | chữ thay thế của mọi icon `data:` có trong file |
| V06 | C7 | mỗi ý danh sách (có nội dung duy nhất) ở đúng độ sâu |
| V07 | C8 | số ảnh (cảnh báo) |

Lần chạy đầu trên 174 file (sau khi đã sửa mọi lỗi spot check tìm được): 16 không đạt — V01 4, V03 4, V04 6, V06 2.

## Bug chỉ tầng 3 bắt được

| Bug | Bắt bởi | Nguyên nhân | Sửa ở |
| --- | --- | --- | --- |
| Trang *Declarative Automation Bundles resources* cụt: 106 khối code còn 12, 4/45 mục h2 | V01 | ô bảng chứa đúng chữ `comment` (tên trường cấu hình) khớp mẫu boilerplate `/^Comments?$/` của Defuddle → cắt toàn bộ phần sau (1.140 phần tử) | tầng 1: `isDocusaurus` → `removeContentPatterns: false` |
| Khối kết quả chỉ có chữ số (`25`) biến mất — trang variant 55 → 52 | V01 | bước `standardize` của Defuddle đọc dòng chỉ có chữ số trong cấu trúc `token-line` là cột số dòng | tầng 1: `flattenPrism` |
| Code SQL nhiều dòng trong ô bảng thành một dòng có ` ```sql ` — trang update-schema 48 → 36 | V01 | khối code nằm trong `<td>` | tầng 1: `flattenPrism` (code inline); tầng 2: thêm L11 |

Cả ba đều là **mất hoặc hỏng nội dung** trên các trang spot check bằng tay không mở tới.

## Báo động giả của bộ kiểm

Bộ kiểm cũng có bug; sửa check, không nới luật:

| Báo động giả | Nguyên nhân | Sửa |
| --- | --- | --- |
| V04 thiếu nhãn "Catalog Explorer", "Databricks notebook"… (5 trang) | HTML dùng `&nbsp;` giữa hai chữ, markdown là dấu cách | chuẩn hoá khoảng trắng trước khi so |
| V06 sai cấp (2 trang) | cùng một câu xuất hiện ở hai độ sâu trong trang | chỉ đối chiếu ý có nội dung duy nhất |
| V03 thiếu callout (2 trang) | Defuddle bỏ ghi chú pháp lý "subject to the Databricks License / Privacy Notice" | việc cần phán đoán: chấp nhận, ghi vào *Chưa quy định* và loại khỏi V03 |
| L02 bắt "DRD — Audit trail…" (5 file) | gạch dài là dấu phân cách bình thường trong title | L02 chỉ bắt ` \| ` |
| L01 bắt DRD / PDF xuất ra (32 vi phạm) | lint áp cho mọi file bronze | chỉ lint file có tag `clippings` |

## Kiểm chứng bộ test

10 fixture HTML (một trang cho mỗi bug), 30 test: mỗi fixture chạy lint + verification, cộng một test triệu chứng riêng cho mỗi
bug. Để chắc bộ test bắt được hồi quy: khôi phục `markdown.js` gốc của Defuddle (gỡ bản vá) → 5 test fail (2 test C7 riêng và
3 test verification); chạy lại `patch-defuddle.mjs` → 30/30 đạt, file vá giống hệt bản trước.

## Kết quả

| Đo | Trước | Sau |
| --- | --- | --- |
| Cách tìm lỗi | đọc tay vài trang | lint 174 trang (offline) + verification 174 trang (so HTML gốc) |
| Lint trên 174 trang | — | 0 vi phạm |
| Verification V01–V06 | 16 không đạt | 174/174 đạt |
| Trang Bundles resources | 12 khối code, 4 mục h2 | 106 khối code, 45 mục h2 |
| Test hồi quy | 0 | 30, chạy offline |
| Lint toàn bronze | — | 0 vi phạm mới; 82 khóa cũ trong baseline |

Sau đó 174 trang được compile thành topic gold `databricks-docs` (2.119 section, `kb_audit` không có link / citation gãy).

## Bài học

- Spot check tay chỉ phủ vài trang; ba lỗi mất nội dung nặng nhất nằm ở trang không ai mở. Verification so với nguồn phủ hết.
- Lint không thấy được lỗi mà markdown kết quả trông hợp lệ (thụt dư một bậc, trang bị cắt) — cần tầng có nguồn gốc để so.
- Bộ kiểm cũng sinh lỗi (5 loại báo động giả); vòng lặp áp cho cả check: sửa check, ghi việc cần phán đoán, không nới luật.
- Kiểm chứng test bằng cách gỡ bản sửa rồi xem test có fail không.
- Dữ liệu không được sửa (bronze cũ) thì dùng baseline chỉ được ngắn đi, thay vì tắt luật.
- Sửa riêng một loại site đặt sau điều kiện nhận dạng site, để không đổi hành vi với site khác.

## Áp lại cho công cụ khác

1. Gom đường xử lý vào một hàm không gọi mạng, để clip thật, test và verification dùng chung.
2. Viết constitution: mỗi luật một dòng, cột "Kiểm bởi".
3. Lint những gì đọc được từ kết quả; verification những gì cần nguồn gốc.
4. Mỗi bug: lưu input vào fixture, viết test tái hiện, sửa ở tầng rẻ nhất, thêm "Kiểm bởi".
5. Lập baseline cho vi phạm cũ, chỉ cho phép rút ngắn.
