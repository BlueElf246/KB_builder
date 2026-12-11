---
feature: 004-clipper-rendered-html
status: Approved (Pha 1) — 2026-12-10, người dùng duyệt
created: 2026-12-10
---

# Feature Specification: clipper đọc HTML đã render — clip được trang chặn fetcher và giữ sơ đồ SVG

**Feature Branch**: `004-clipper-rendered-html`

**Input (người dùng)**: "bạn fix cái này được không (làm sao để lấy được ảnh bằng code)" — bối cảnh: clip
trang DeepWiki (`shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings`) thất bại vì (1) DeepWiki trả
**HTTP 429** cho mọi fetcher không phải browser (webfetch và `tools/clipper/clip.mjs` đều bị), (2) 7 sơ đồ
của trang là **SVG Mermaid vẽ client-side** (`[graphics-document]`, không có thẻ `<img>` nào) nên mọi
clipper trích markdown đều rơi mất. Đã chứng minh bằng browser: nội dung + 7 SVG serialize được
(bronze `DeepWiki TreeSearch — FTS5 vs Vector Embeddings.md` + 7 file SVG) — giờ cần biến cách làm tay đó
thành tính năng của tool.

## Người dùng & bài toán

Người dùng vault clip trang tài liệu/wiki sinh tự động (DeepWiki, JS-heavy docs) vào bronze. Hiện tại:
fetch bị chặn → không clip được; nếu lấy được thì diagram client-side mất. Bronze là nguồn duy nhất của
gold — mất diagram là mất vĩnh viễn nội dung.

## User Story 1 — Clip từ HTML đã render (P1)

WHEN người dùng (hoặc session) đã có **file HTML đã render** của một trang (bọc từ browser) THEN the clipper
SHALL chấp nhận chế độ `--from-html <file.html> --source <url>` và sản xuất clip giống hệt đường cũ
(front matter chuẩn: title, source, author, created, description, tags; nội dung markdown; lint tầng 2 tự
chạy; ảnh vào `bronze/attachments/`).

**Acceptance**:
1. GIVEN file HTML render của trang DeepWiki TreeSearch, WHEN `clip.mjs --from-html …` THEN file bronze
   mới có front matter đủ trường, `source:` = URL thật (không phải file://), nội dung gồm 4 bảng số liệu.
2. GIVEN trang trả HTTP 429 cho fetcher, THEN đường `--from-html` KHÔNG gọi mạng nào (không fetch URL
   gốc) — chạy offline hoàn toàn.
3. GIVEN cùng file HTML vào hai lần, THEN hai output giống hệt (tất định).

## User Story 2 — Sơ đồ SVG client-side thành attachment (P2)

WHEN HTML đã render chứa **`<svg>` inline có nội dung** (kích thước render ≥ 200px và chứa ít nhất 1
node text/foreignObject — "diagram đáng lưu") THEN the clipper SHALL serialize từng SVG thành file
`bronze/attachments/<slug-bài>-<N>.svg` (N = thứ tự xuất hiện trong bài) và chèn `![[<tên>.svg]]` đúng
vị trí trong markdown.

**Acceptance**:
1. GIVEN 7 SVG Mermaid của trang DeepWiki THEN xuất đủ 7 file, thứ tự file khớp thứ tự xuất hiện trong bài,
   embed đứng đúng chỗ (giữa đoạn văn/bảng lân cận).
2. GIVEN SVG Mermaid với `<style>` màu hex cứng + `foreignObject` THEN file SVG giữ nguyên viewBox,
   style, foreignObject (render đúng khi mở trong Obsidian).
3. GIVEN `<svg>` icon nhỏ (<200px hoặc không có text) THEN KHÔNG xuất file — bỏ qua, không chèn embed.
4. GIVEN trang có `<img src="http…">` thật THEN đi đường cũ (tải ảnh về attachments) — hành vi không đổi.

## User Story 3 — Không phá đường clip cũ (P3)

WHEN clip bằng URL trực tiếp (đường cũ, fetch thành công) THEN hành vi giữ nguyên 100%: không đụng output
hiện có, lint-baseline không tăng.

**Acceptance**: GIVEN chạy lại clip một trang đã có trong bronze (không `--new-version`) THEN vẫn "skipped"
như trước; GIVEN chạy test có sẵn `npm test` THEN pass.

## Yêu cầu chức năng

- **FR-1**: CLI `--from-html <file.html> --source <url>`: clip từ file HTML đã render, không fetch mạng.
- **FR-2**: `<svg>` inline "đáng lưu" (kích thước render ≥ 200px và có ≥ 1 node text/foreignObject) → file
  `bronze/attachments/<slug-bài>-<N>.svg` (N = thứ tự xuất hiện) + chèn `![[<tên>.svg]]` đúng vị trí trong markdown.
- **FR-3**: `<img src="http…">` thật đi đường cũ (tải ảnh về attachments) — hành vi không đổi.
- **FR-4**: đường clip URL trực tiếp giữ nguyên 100% hành vi; `npm test` pass; lint-baseline không tăng.
- **FR-5 (provenance capture)**: bước capture (browser) ghi `capture.json` cạnh artifact HTML — url, thời điểm,
  UA, viewport, **sha1 của HTML**; front matter clip có dòng `captured: <sha1>`.
- **FR-6 (artifact = input)**: tính tất định của clipper được định nghĩa **trên artifact**; bọc lại trang cho ra
  **bản version mới** của capture (khớp luật version bronze/`--new-version`), không phải lỗi tất định.

## Yêu cầu phi chức năng

- **Tất định (FR-009 kế thừa)**: cùng input HTML → cùng output; SVG serialize không sinh id ngẫu nhiên
  (id Mermaid kiểu `mermaid-pva4lkcw1z` phải được chuẩn hoá hoặc bỏ vì nó đổi mỗi lần render).
- **Phân tầng**: phần parse HTML→markdown+SVG là **hàm thuần không gọi mạng** (tầng 1, test bằng fixture);
  CLI chỉ nối file + ghi (tầng 1). Browser bọc HTML là việc của session (phán đoán), không nằm trong tool.
- **Luật clipper hiện hành** (`tools/clipper/CONSTITUTION.md`, lint-baseline) vẫn áp dụng; vi phạm mới = fail.

- **Tất định (FR-009 kế thừa)**: cùng input HTML → cùng output; SVG serialize không sinh id ngẫu nhiên
  (id Mermaid kiểu `mermaid-pva4lkcw1z` phải được chuẩn hoá hoặc bỏ vì nó đổi mỗi lần render).
- **Phân tầng**: phần parse HTML→markdown+SVG là **hàm thuần không gọi mạng** (tầng 1, test bằng fixture);
  CLI chỉ nối file + ghi (tầng 1). Browser bọc HTML là việc của session (phán đoán), không nằm trong tool.
- **Luật clipper hiện hành** (`tools/clipper/CONSTITUTION.md`, lint-baseline) vẫn áp dụng; vi phạm mới = fail.

## Out of scope

- Crawl nhiều trang qua browser (vẫn 1 URL/lần; crawler `link_crawler` không đổi).
- Video, canvas, webGL, screenshot kiểu pixel.
- Tự khởi động browser bên trong clipper (không thêm Playwright/puppeteer vào deps — xem câu clarify 1).
- Sửa file bronze đã clip để "chữa" (vẫn phải clip lại theo luật).

**Quyết định clarify (2026-12-10, người dùng chốt)**:
1. Cách lấy HTML — **(a)**: session/browser bọc HTML ra artifact → clipper nhận `--from-html`; không nhúng
   Playwright vào clipper. Lý do: bypass 429, không thêm dependency, phần parse vẫn tất định trong tool.
2. Ngưỡng SVG "đáng lưu": **≥200px + có text** (như đề xuất).
3. Tên file SVG: **`<slug-bài>-<N>.svg`**.
4. Tầng lấy dữ liệu không tất định theo định nghĩa → xử bằng **artifact + hash + version** (FR-5/FR-6),
   người dùng duyệt "ok hợp lý".

## Ghi chú triển khai (Pha 4)

- **Tầng 1**: `tools/clipper/lib/rendered.js` (tên dự kiến) — hàm thuần: HTML string → { frontmatter, markdown,
  attachments: [{name, svg}] }; test bằng fixture HTML nhỏ (có SVG Mermaid, icon nhỏ, img thường, bảng).
- **Tầng 2**: scan tĩnh thêm case: module mới không import module mạng; CLI `--from-html` chỉ `open`/`read`,
  không fetch.
- **Tầng 3**: verification chạy thật: browser bọc HTML trang DeepWiki → `--from-html` → kiểm file bronze +
  7 SVG + `npm run check` 0 vi phạm mới; ghi `checks/` của spec. Check "tầng 3 verify tải lại trang gốc"
  không làm được với DeepWiki (429) — ghi rõ là ngoại lệ có lý do, không né luật.
