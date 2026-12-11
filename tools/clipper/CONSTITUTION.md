# Constitution — kb-clipper

Luật cho một file bronze do `clip.mjs` sinh ra. Theo vòng lặp trong
[[serving/vong-lap-constitution-code-verification]]: luật bằng chữ không cưỡng chế được, nên **mỗi luật
phải ghi "Kiểm bởi"** — hàm tầng 1, lint tầng 2 hoặc verification tầng 3. Luật chưa có máy kiểm thì
nằm ở mục *Chưa quy định*.

| Tầng | Ở đâu | Chạy khi | Làm gì |
| --- | --- | --- | --- |
| 1. Codebase | `lib/extract.mjs`, `patch-defuddle.mjs` | mỗi lần clip | đường đúng là đường mặc định: sửa DOM trước Defuddle, sửa markdown sau Defuddle |
| 2. Lint | `lib/rules.mjs`, `check.mjs`, `lint-baseline.json` | ngay sau khi clip từng trang (như hook); `npm run check` trên cả thư mục | đọc file markdown, không cần mạng; ratchet theo baseline |
| 3. Verification | `verify.mjs` | sau một đợt clip; khi đổi `lib/` | tải lại trang gốc, đếm khối code / callout / ảnh / bảng trong HTML rồi so với file |
| Hồi quy | `test/` (HTML lưu sẵn) | `npm test`, trước khi sửa `lib/` | mỗi bug đã gặp thành một test, chạy không cần mạng |

## Luật

| # | Luật (EARS) | Kiểm bởi |
| --- | --- | --- |
| C1 | File bronze **phải** có front matter `title`, `source`, `created`, `tags` chứa `clippings`. | tầng 1 `frontMatter()`; L01 |
| C2 | `title` **phải** là tên trang, không phải tên site và không còn đuôi ` \| <site>`. | tầng 1 `fixTitle()`; L02 |
| C3 | Nội dung **không được** mất: khối code đóng mở cân bằng, số khối = số `<pre>` ngoài bảng trong trang gốc, trang không bị cắt cụt; code trong ô bảng thành code inline một dòng. | tầng 1 `flattenPrism()`, `isDocusaurus()` (tắt cắt boilerplate); L03, L11; V01 |
| C4 | Khối code **phải** mang ngôn ngữ thật của trang gốc; **không được** gắn `markdown` khi trang không có khối markdown. | tầng 1 `relabelFences()`; L04; V02 |
| C5 | Hộp note/warning **phải** thành callout Obsidian `> [!type]`. | tầng 1 `fixCallouts()`; L05; V03 |
| C6 | Khi trang có tab (SQL/Python/…), **mọi** tab **phải** có trong file, mỗi tab dưới nhãn in đậm; không còn dải nhãn tab trơ. | tầng 1 `unfoldTabs()`; L06; V04 |
| C7 | Danh sách lồng **phải** giữ đúng cấp của trang gốc. | tầng 1 `patch-defuddle.mjs`; L07 (thụt dư ≥ 2 bậc); V06 (thụt dư 1 bậc — markdown không phân biệt được với ý con, cần HTML gốc) |
| C8 | Ảnh **không được** mất (kể cả ảnh lazy-load), phải nằm trong `bronze/attachments/` (kể cả khi clip vào thư mục con) và file ảnh **phải** tồn tại. | tầng 1 `resolveLazyImages()`, `attachmentsDir()`; L08; V07 (cảnh báo, đếm ảnh khác nhau) |
| C9 | Icon giao diện nhúng `data:` **phải** giữ chữ thay thế (`**New Icon**`), không để câu hụt; ảnh chờ lazy-load **không phải** icon. | tầng 1 `inlineIcons()` + `isInlineIcon()` (dùng chung với verify); V05 |
| C10 | Nội dung **không được** còn thẻ HTML hay entity (`&amp;`, `<div>`) ngoài khối code. | L09 |
| C11 | Khi nội dung dưới 150 từ, clipper **phải** cảnh báo (trang có thể cần đăng nhập / dựng bằng JS). | L10 (mức cảnh báo) |

## Vòng lặp khi gặp lỗi

1. Spot check / verification thấy lỗi → lưu HTML trang đó vào `test/fixtures/` và viết test tái hiện.
2. Phân loại:
   - **Riêng một site** (Docusaurus, Medium…) → sửa ở tầng 1 trong `lib/extract.mjs`, chỉ chạy khi DOM có dấu hiệu của site đó.
   - **Mọi trang** → thêm rule tầng 2 (`lib/rules.mjs`); nếu chỉ đếm được khi có HTML gốc thì thêm check tầng 3.
   - **Cần phán đoán** (ví dụ mục lục bị Defuddle bỏ) → ghi vào *Chưa quy định*.
3. Thêm dòng vào bảng luật với "Kiểm bởi". Không thêm luật chỉ bằng chữ.
4. Lint trên bronze cũ: vi phạm cũ ghi vào `lint-baseline.json`; chỉ vi phạm **mới** làm fail. Baseline chỉ được ngắn đi
   (`npm run check -- --update-baseline` từ chối thêm dòng mới).

## Lỗi đã gặp (2026-11-30, 174 trang docs.databricks.com)

| Lỗi | Bắt bởi | Sửa ở |
| --- | --- | --- |
| Chỉ còn tab đầu (SQL), mất Python/R/Scala | V01, V04 | tầng 1 `unfoldTabs` |
| `> [!-secondary] \-secondary` | L05 | tầng 1 `fixCallouts` |
| Khối R / text gắn ` ```markdown ` | L04, V02 | tầng 1 `codeLangs` + `relabelFences` |
| 21 trang tên ngắn ra tiêu đề "Databricks on AWS" | L02 | tầng 1 `fixTitle` (dùng `<h1>`) |
| Ý ngang hàng trong danh sách lồng bị thụt thêm một bậc | L07 | tầng 1 `patch-defuddle.mjs` |
| "clicking the icon" mất tên icon | V05 | tầng 1 `inlineIcons` |
| Ảnh vào `bronze/<thư mục con>/attachments` | L08 | tầng 1 `attachmentsDir` |
| *Bundles resources* cụt ở mục `catalogs` (106 khối code còn 12): ô bảng `comment` khớp mẫu boilerplate "Comments" của Defuddle, cắt toàn bộ phần sau | V01 (spot check tay không thấy) | tầng 1 `isDocusaurus` → `removeContentPatterns: false` |
| Khối kết quả chỉ có chữ số (`25`) bị Defuddle coi là cột số dòng và xoá | V01 | tầng 1 `flattenPrism` |
| Code SQL nhiều dòng trong ô bảng thành `` ```sql MERGE … `` một dòng | V01 → thêm L11 | tầng 1 `flattenPrism` (code inline) |

Site thứ hai — vnexpress.net (2026-12-01, 4 bài, không phải Docusaurus):

| Lỗi | Bắt bởi | Sửa ở |
| --- | --- | --- |
| Ảnh lazy-load (`src` = GIF 1×1 `data:`, URL thật ở `data-src`) bị mất | V07 + đọc tay | tầng 1 `resolveLazyImages` (data-src / data-original / data-lazy-src / data-srcset / `<picture><source>`) |
| `inlineIcons` (viết cho Docusaurus) coi ảnh chờ lazy-load là icon → chú thích ảnh lặp, in đậm | đọc tay (V05 dùng cùng điều kiện sai nên không bắt được) | tầng 1 `isInlineIcon` — export, verify dùng chung |
| V07 đếm trùng ảnh gallery (27 thẻ, 17 ảnh khác nhau) | — | V07 đếm URL ảnh duy nhất |

Test: `vnexpress-lazy-images` (fixture) + 3 test; tắt bản sửa thì 2 test fail. Bài học: một check tầng 3 dùng chung điều kiện với
tầng 1 sẽ sai cùng tầng 1 — V05 không bắt được lỗi icon vì cùng điều kiện; site mới vẫn cần đọc tay vài bài đầu.

Lỗi của **chính bộ kiểm** (báo động giả) cũng đi qua vòng lặp — sửa check, không nới luật:

| Báo động giả | Sửa |
| --- | --- |
| V04 thiếu nhãn "Catalog Explorer": HTML dùng `&nbsp;` | chuẩn hoá khoảng trắng trước khi so |
| V06 sai cấp: cùng một câu xuất hiện ở hai độ sâu | chỉ đối chiếu ý có nội dung duy nhất |
| L02 bắt "DRD — Audit trail…": gạch dài là dấu phân cách bình thường | L02 chỉ bắt ` \| ` |
| Lint áp cả DRD / PDF xuất ra trong bronze | `check.mjs` chỉ lint file có tag `clippings` |

Kết quả sau vòng lặp (174 trang): lint 0 lỗi; verification V01–V06 đạt 174/174; `npm test` 30/30;
gỡ `patch-defuddle.mjs` thì 5 test fail (test bắt được hồi quy).

## Chưa quy định

- Defuddle bỏ danh sách mục lục (link `#neo`) ở tab đầu của vài tutorial — không ảnh hưởng nội dung chính.
- Video YouTube ra dạng `![](https://www.youtube.com/watch?v=…)` — Obsidian nhúng được, giữ nguyên.
- Trang API rất ngắn (< 150 từ) là đúng nội dung, không phải lỗi; L10 chỉ cảnh báo.
- Ghi chú pháp lý *"… subject to the Databricks License / Privacy Notice"* bị Defuddle bỏ như boilerplate. Không phải nội dung
  kỹ thuật → chấp nhận; V03 không tính hộp ghi chú này (quyết định ghi trong `verify.mjs`).
- Widget gallery của vnexpress (`item_slide_show` / `item_gallery_new`): Defuddle bỏ một phần ảnh (bài Long Thành: 17 ảnh, file
  14). V07 chỉ cảnh báo; chưa viết bản sửa riêng cho widget này.
- Tiêu đề phụ của vnexpress là đoạn in đậm (`<p><strong>`), không phải heading — đúng như trang gốc, nên khi compile một bài báo
  thường chỉ có `s0` (không chia section theo heading).
- Clip cũ (trước 2026-11-30) có ảnh ở `raw/attachments/` và `<svg>`/`<iframe>` sót lại: bronze không được sửa → nằm trong
  `lint-baseline.json` (82 mục), chỉ được ngắn đi.
