# Tasks: clipper rendered-html (004)

Mỗi task: một mục tiêu, đầu vào, đầu ra và **một phép kiểm nghiệm thu**. Đánh dấu `[x]` kèm ngày + số đo khi xong.

## Pha 4a — Tầng 1 (codebase + unit test)

- [x] T001 [tầng 1] Viết test trước `tools/clipper/test/rendered.test.mjs`: fixture HTML nhỏ gồm (a) SVG Mermaid
  lớn có id `mermaid-xyz` + `foreignObject` + `<style>` màu hex, (b) icon `<svg>` 16px không text, (c) `<img
  src="http…">` thường, (d) 1 bảng markdown-hoá được; khẳng định: SVG lớn → file + embed đúng vị trí, icon → bỏ,
  img → đường cũ, id chuẩn hoá thành `mermaid-1`, 2 lần parse → output giống hệt
  (kiểm: `npm test`) — **xong 2026-12-10**, 8 test (6 unit/integration + 2 scan tĩnh), ban đầu fail đúng cách
- [x] T002 [tầng 1] Viết `tools/clipper/lib/svg-diagrams.mjs`: hàm thuần `extractDiagrams(doc, {slug})` — tìm `<svg>`
  theo ngưỡng (viewBox width ≥ 200 + có text/foreignObject), serialize giữ style/foreignObject/viewBox, chuẩn hoá
  mọi token `mermaid-*` → `mermaid-<N>`, **thay svg trong DOM bằng `<p>![[…]]</p>` trước Defuddle** (giữ vị trí
  markdown); `lib/extract.mjs` gọi trước Defuddle và trả `files` — bug Defuddle escape `!\[\[…\]\]` đã bắt được
  bằng test tích hợp, sửa bằng 1 dòng bỏ escape
  (kiểm: `npm test` — **xong 2026-12-10**, 43/43 pass)
- [x] T003 [tầng 1] Nối `--from-html <file> --source <url>` vào `clip.mjs`: đọc file thay fetch, bỏ qua bước
  HTTP; front matter có `captured: <sha1(file)>`; ảnh thường (`<img>`) đi đường cũ; lint tầng 2 tự chạy như
  đường cũ; dùng lại Defuddle — **không** viết parser thứ hai; rename `kb-svg-N` → `<tên bài>-N.svg` +
  prefix `bronze/attachments/` (L08/C8) ở `clip.mjs` (nơi biết vault root)
  (kiểm: dry-run + clip ra thư mục thử — **xong 2026-12-10**, md + 2 SVG + `captured:` đúng)

## Pha 4b — Tầng 2 (scan/lint)

- [x] T004 [tầng 2] Scan: `lib/svg-diagrams.mjs` + `lib/extract.mjs` không gọi mạng (không `fetch`, không import
  http/https/undici/axios/got); nhánh `--from-html` của `clip.mjs` không `fetch` (fetch cũ vẫn ở lại cho đường
  URL trực tiếp); chạy trong `test/rendered.test.mjs`
  (kiểm: `npm test` — **xong 2026-12-10**; `npm run check` bronze: file mới 0 vi phạm mới, baseline không tăng)

## Pha 4c — Tầng 3 (verification chạy thật)

- [x] T005 [tầng 3] Luồng thật trên trang DeepWiki TreeSearch: browser bọc HTML (427.041 bytes) + `capture.json`
  (sha1 `5f894024996f…`) ra scratchpad → `clip.mjs --from-html … --source <url> --out bronze --tag clippings` →
  bronze `FTS5 vs Vector Embeddings.md` (1844 từ) + 7 SVG `bronze/attachments/FTS5 vs Vector Embeddings-1..7.svg`
  + 7 embed đúng vị trí + 4 bảng nguyên văn + `captured:` khớp; file clip tay cũ (có 7 × L08) đã thay bằng clip
  từ tool (0 vi phạm); SVG mở được trong file panel
  (kiểm: `checks/us1-rendered-clip.md` — **xong 2026-12-10**, 8/8 mục; mục "SVG render đúng màu/chữ" để người
  dùng kiểm ở T009)
- [x] T006 [tầng 3] Đường cũ không đổi: re-clip URL đã có → "skipped"; `npm test` 43/43; `npm run check` file
  mới 0 vi phạm mới; 52 vi phạm còn lại thuộc 10 file cũ (L08 `raw/attachments/` — có từ trước, open issue)
  (kiểm: `checks/us1-rendered-clip.md` mục T006 — **xong 2026-12-10**)
- [x] T007 [tầng 3] Tất định trên artifact: 2 lần `--from-html` cùng artifact → 7 SVG giống hệt (SHA256); cùng
  out-dir → md giống hệt (SHA256); khác out-dir chỉ khác đường embed vault-relative (hành vi `attachmentsDir`)
  (kiểm: `checks/us1-rendered-clip.md` mục T007 — **xong 2026-12-10**)
- [x] T008 Cập nhật `README.md` mục "Clip trang chặn fetcher / JS-render": luồng browser + `--from-html` +
  `capture.json` + hạn chế (verify.mjs không tải lại được trang gốc — 429)
  (kiểm: lệnh trong README chạy đúng như đã chạy ở T005 — **xong 2026-12-10**)

## Nghiệm thu

- [x] T009 🛑 **DỪNG — người dùng nghiệm thu**: đọc file bronze + 7 SVG trong Obsidian, duyệt hoặc yêu cầu sửa —
  **xong 2026-12-10, người dùng duyệt sau khi fix bug 1 + 2** ("ok thấy được hình rồi á")

## Vòng lặp bug

### Bug 1 — embed SVG nằm trong fence code (người dùng báo sau lần nghiệm thu đầu, 2026-12-10)

1. Fixture: `test/fixtures/rendered-svg.html` bọc diagram trong `<pre>` (như DeepWiki thật).
2. Test hồi quy: "embed svg không được nằm trong fence code" (tích hợp, qua `extract()`).
3. Phân loại: **cả repo clipper** → sửa ở tầng rẻ nhất (tầng 1, `svg-diagrams.mjs`).
4. Kiểm chứng: gỡ sửa → test fail; thêm sửa lại → 44/44 pass. Không nới luật.

### Bug 2 — SVG gãy khi nạp qua `<img>` (người dùng báo tiếp, 2026-12-10)

1. Fixture: đổi sang XHTML + `<br/>` trong foreignObject (mô phỏng artifact XMLSerializer).
2. Test hồi quy: "mỗi file SVG parse được như XML (không parsererror), kể cả `<br>` trong foreignObject".
3. Phân loại: **cả repo clipper + luồng capture** → 2 lớp: capture dùng XMLSerializer (phán đoán, session);
   tool parse XHTML cho `--from-html` + serialize bằng XMLSerializer (tầng 1). Heuristic xmlns **bị bỏ**
   (fixture VnExpress chứng minh nó sai) — bật XHTML chỉ qua cờ `--from-html`.
4. Kiểm chứng: gỡ sửa → test fail; 45/45 pass sau sửa. Không nới luật.

## Phân tích (tasks ↔ spec)


| Yêu cầu | Task |
| --- | --- |
| FR-1 (`--from-html`, không mạng) | T002, T003, T004, T005 |
| FR-2 (SVG → attachment + embed đúng vị trí, chuẩn hoá id) | T001, T002, T005 |
| FR-3 (`<img>` đường cũ) | T001, T003 |
| FR-4 (đường cũ không đổi) | T006 |
| FR-5 (captured sha1 + capture.json) | T003, T005 |
| FR-6 (artifact = input, tất định) | T007 |
| Phi chức năng (tất định, không mạng ở tool) | T001, T004, T007 |
| Docs | T008 |

Phủ đủ FR-1…FR-6, không task nào không cắm được vào yêu cầu.
