# Plan: clipper rendered-html (004)

**Nguyên tắc**: tool làm phần tất định; browser (session) làm phần phán đoán. Mọi luật clipper hiện hành
(`tools/clipper/CONSTITUTION.md`, lint-baseline.json) giữ nguyên; tính năng mới không được làm tăng baseline.

## Kiến trúc

```
[Session] browser: open url → wait networkidle → bọc HTML + capture.json ra scratchpad
                    (phán đoán; 429 chỉ vượt được từ browser)
      ↓ artifact cố định (FR-5: sha1, url, thời điểm, UA, viewport)
[Tool] clip.mjs --from-html <artifact> --source <url> --out bronze/… --tag …
      ├─ read file, KHÔNG fetch (FR-1)
      ├─ Defuddle → markdown + front matter (title/description từ DOM đã render)
      ├─ quét <svg> "đáng lưu" → serialize → bronze/attachments/<slug>-N.svg
      │   + chèn ![[…]] đúng vị trí; chuẩn hoá id Mermaid ngẫu nhiên (FR-2, FR-009)
      ├─ <img> thật: đường cũ tải ảnh (FR-3)
      ├─ front matter thêm dòng captured: <sha1> (FR-5)
      └─ lint tầng 2 tự chạy như mọi khi
[Session] npm run check / npm test → compile như thường
```

## Tham gia vào code hiện có

| File | Vai trò trong tính năng |
| --- | --- |
| `tools/clipper/clip.mjs` | thêm cờ `--from-html`/`--source`; tách hàm parse dùng chung cho 2 đường |
| `tools/clipper/lib/svg-diagrams.js` (mới) | hàm thuần: tìm SVG đáng lưu, serialize, chuẩn hoá id, chèn embed |
| `tools/clipper/test/regression.test.mjs` | test tầng 1 + fixture HTML |
| `tools/clipper/check.mjs` | không đổi (tầng 2 tự phủ code mới qua scan chung) |
| `tools/clipper/README.md` | mục cách dùng `--from-html` + luồng browser |

## Quyết định kỹ thuật

| Quyết định | Lý do |
| --- | --- |
| Parse HTML đã render **dùng lại Defuddle + htmlparser2** như đường cũ | một đường parse → một chỗ sửa bug |
| SVG serialize bằng `dom-serializer` (đã có trong node_modules) | không thêm dependency mới |
| Chuẩn hoá id: xoá/đổi id bắt đầu bằng `mermaid-` thành `mermaid-N` theo thứ tự | id gốc sinh ngẫu nhiên mỗi render; cũng giúp SVG ổn định giữa các lần bọc |
| SVG "đáng lưu": `getBoundingClientRect` lúc bọc (browser ghi `data-w/h`) hoặc parse viewBox khi thiếu | browser bọc được số đo thật; artifact thuần chỉ còn viewBox — dùng viewBox làm chuẩn, ngưỡng 200px áp trên viewBox width |
| Embed chèn theo **vị trí DOM** của SVG (giữa các block anh em) | giữ đúng bố cục bài |
| Tên file: slug bài (không slug trang) + `-<N>` | tránh đụng tên khi hai bài trích cùng trang |
| `capture.json` không vào vault — nằm cạnh artifact ở scratchpad | vault chỉ nhận clip; provenance đủ qua dòng `captured:` trong front matter |

## Research tóm tắt (đã chạy thật 2026-12-10 trên trang DeepWiki TreeSearch)

- HTTP 429 cho webfetch lẫn clipper Node → đường `--from-html` là đường duy nhất vào được.
- 7 SVG Mermaid, 20–24KB mỗi cái, `foreignObject` chứa text, `<style>` màu hex cứng
  (#333, #999, …) → serialize standalone render đúng trong Obsidian.
- Mẹo bọc bằng download Blob + `files.get` đã chạy thành công (7/7 file về máy, đúng bytes).
- DOM render: 4 bảng dữ liệu + heading/paragraph/list đầy đủ — Defuddle cần chạy trên DOM này
  chứ không phải HTML thô (vì nội dung nằm trong React tree).

## Phân tầng cho Pha 4

| Tầng | Nội dung | Kiểm |
| --- | --- | --- |
| 1. Codebase | `lib/svg-diagrams.js` thuần + `--from-html` trong `clip.mjs`; test fixture HTML (SVG Mermaid + icon nhỏ + img thường + bảng); test tất định (2 lần chạy → cùng output); test chuẩn hoá id | `npm test` pass, gồm test mới |
| 2. Lint/scan | scan tĩnh: module mới không import mạng; `--from-html` chỉ `readFile`, không `fetch`; baseline không tăng | `npm run check` 0 vi phạm mới |
| 3. Verification | chạy thật trên trang DeepWiki: browser bọc → `--from-html` → bronze md + 7 SVG đúng vị trí + `npm run check` 0 vi phạm + mở SVG trong Obsidian render đúng màu/chữ; ghi `checks/us1-rendered-clip.md`. Ghi rõ ngoại lệ: tầng 3 "tải lại trang gốc so sánh" của `verify.mjs` không chạy được với DeepWiki (429) — không né luật, ghi lý do | `checks/…` có kết quả từng mục |

## Checklist chất lượng (cho Pha 5)

- [x] Spec có EARS + out of scope, đã duyệt (Pha 1) ✔ 2026-12-10
- [x] Plan + checklist đã duyệt (Pha 2) ✔ 2026-12-10
- [x] Tasks nguyên tử + analyze (Pha 3) ✔ 2026-12-10
- [x] Tầng 1: `npm test` pass — 43/43 (8 test mới: fixture SVG Mermaid + icon + img + bảng; tất định; chuẩn hoá id)
- [x] Tầng 2: `npm run check` 0 vi phạm mới từ file của spec 004
- [x] Tầng 3: `checks/us1-rendered-clip.md` — DeepWiki clip thật: 7 SVG đúng vị trí, front matter có `captured:`, 4 bảng nguyên văn
- [x] Đường cũ không đổi: re-clip → skipped; `npm test` 43/43
- [x] README cập nhật cách dùng + luồng browser
- [ ] 🛑 T009 — người dùng nghiệm thu trên Obsidian
