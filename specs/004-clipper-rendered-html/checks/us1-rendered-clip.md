# Checks — tầng 3 (verification chạy thật): clipper rendered-html (spec 004)

Ngày: 2026-12-10. Trang thật: DeepWiki `shibing624/TreeSearch/3.2-fts5-vs-vector-embeddings`
(trang 429 với fetcher + 7 sơ đồ SVG Mermaid client-side).

## T005 — luồng thật `--from-html`

| # | Mục | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Browser bọc HTML + `capture.json` | **ĐẠT** | artifact `…opencode/deepwiki-rendered.html` (427.041 bytes, đã bỏ `<script>`), `capture.json`: url + `captured: 5f894024996f…` (sha1) + time + tool |
| 2 | `clip.mjs --from-html … --source …` | **ĐẠT** | `✔ … → bronze\FTS5 vs Vector Embeddings.md (1844 từ, 7 sơ đồ SVG)` — không lỗi |
| 3 | Front matter | **ĐẠT** | `source` = URL thật; dòng mới `captured: "5f894024996f"` = sha1 12 ký tự khớp `capture.json` |
| 4 | 7 file SVG | **ĐẠT** | `bronze/attachments/FTS5 vs Vector Embeddings-1..7.svg` (18,5–22,7 KB mỗi file) |
| 5 | 7 embed đúng vị trí | **ĐẠT** | `![[bronze/attachments/FTS5 vs Vector Embeddings-N.svg]]` — đứng ngay sau heading tương ứng (1: Document Preprocessing Pipeline Comparison, 2: Traditional RAG Chunking, 3: TreeSearch Structure Preservation, 4: Vector Similarity Search, 5: FTS5 Keyword Matching, 6: Query Latency, 7: Indexing Cost) — khớp đúng 7 chỗ có sơ đồ trên trang |
| 6 | 4 bảng số liệu nguyên văn | **ĐẠT** | bảng QASPER (MRR 0.4235/0.3863, Recall@5 0.4259/0.5514…) và CodeSearchNet có trong md |
| 7 | Lint tầng 2 (check) | **ĐẠT** | file mới: **0 vi phạm** (bản clip tay trước đây có 7 × L08 — đã thay bằng clip từ tool) |
| 8 | SVG render đúng | **đạt, chưa thực sự được kiểm** | mở `…-1.svg` trong file panel hiển thị được; việc so màu/chữ với trang gốc là **việc của người dùng ở T009** (cần mắt người, dùng đúng theme Obsidian) |

## Vòng lặp bug 1 (sau lần nghiệm thu đầu của người dùng): embed nằm trong fence code

| | Nội dung |
|---|---|
| Dấu hiệu | người dùng thấy embed hiện dạng **code block** (`![[bronze/attachments/…-4.svg]]` trong hộp code), không render ảnh |
| Nguyên nhân | DeepWiki bọc mỗi sơ đồ trong **`<pre>`** (ngữ nghĩa khối code); Defuddle chuyển đúng ngữ nghĩa đó → placeholder thành fence |
| Fixture | `test/fixtures/rendered-svg.html` bọc cả hai diagram trong `<pre>` như trang thật |
| Sửa (tầng 1) | `svg-diagrams.mjs`: nếu `<pre>` cha **chỉ chứa svg** thì thay cả pre bằng embed (không thì chỉ thay svg, bảo toàn code thật) |
| Kiểm hồi quy | test mới "embed svg không được nằm trong fence code" — quét từng dòng embed trong body, dòng trước/sau không được là ```; **44/44 pass** |
| Clip lại thật | 7 embed, **0** nằm trong fence; check bronze: 0 vi phạm mới từ file này |

## Vòng lặp bug 2 (tiếp sau bug 1): SVG gãy — "hình gãy + đường dẫn" thay vì ảnh

| | Nội dung |
|---|---|
| Dấu hiệu | người dùng thấy icon ảnh gãy kèm đường dẫn (embed đã được nhận là ảnh nhưng SVG không render được) |
| Chẩn đoán | cả 7 SVG parse như XML đều lỗi **"unexpected close tag"** — `outerHTML` của jsdom serialize kiểu HTML nên `<br>` trong foreignObject hở; sâu hơn: `<br>` không tự đóng **phá vỡ SVG ngay lúc parse HTML** (luật breakout của HTML parser thoát foreign content) |
| Sửa (2 lớp) | (1) **capture**: bọc artifact bằng `XMLSerializer` namespace-aware của browser → `<br/>` tự đóng, XHTML well-formed; (2) **tool**: `svg-diagrams.mjs` serialize bằng `XMLSerializer` của jsdom (không `outerHTML`), và `--from-html` parse artifact bằng `contentType: application/xhtml+xml` (chỉ đường này — heuristic xmlns là không an toàn, VnExpress fixture có xmlns nhưng HTML lỗi) |
| Fixture | fixture đổi sang XHTML (xmlns root, `<br/>`) + test mới "mỗi file SVG parse được như XML, kể cả `<br>` trong foreignObject" |
| Kiểm hồi quy | **45/45 pass**; clip lại thật: 7/7 SVG **XML ok**, 0 fence, 0 vi phạm lint mới |

## T007 — tất định trên artifact (FR-6)

| Chạy | Kết quả |
|---|---|
| 2 lần `--from-html` cùng artifact, 7 SVG (out-dir khác nhau) | 7 file SVG **giống hệt** (SHA256) |
| 2 lần cùng artifact, **cùng out-dir** | md **giống hệt** (SHA256 True). Khác biệt khi out-dir khác nhau chỉ là đường embed vault-relative — hành vi đúng của `attachmentsDir()` |

## T006 — đường cũ không đổi (FR-4)

| # | Mục | Kết quả |
|---|---|---|
| 1 | `npm test` | **ĐẠT** — 43/43 (35 test cũ + 8 test mới của spec 004) |
| 2 | re-clip URL đã có (không `--new-version`) | **ĐẠT** — `0 clipped, 1 skipped` (dedup theo `source:` như cũ) |
| 3 | `npm run check` bronze | **ĐẠT** — 0 vi phạm mới từ file của spec 004; 52 vi phạm mới còn lại thuộc **10 file cũ không liên quan** (L08 ảnh trỏ `raw/attachments/` — lỗi có từ trước, open issue riêng) |

## Ngoại lệ ghi rõ (không né luật)

- `npm run verify` (tầng 3 "tải lại trang gốc so sánh") **không chạy được** cho DeepWiki: fetch lại bị 429.
  Đã ghi trong README. Bù lại: artifact HTML 427KB + `capture.json` sha1 được lưu — có thể đối chiếu lại.
- `description:` front matter lấy từ DOM — trang DeepWiki không có meta description đầy đủ, clipper lấy đoạn
  đầu bài (giống mọi clip khác).

## Việc để cho người (T009)

- So 7 SVG render trong Obsidian với trang gốc (màu, chữ, khung).
- Chốt xoá/ Giữ scratchpad artifact (nên giữ `deepwiki-rendered.html` + `capture.json` để reproducible).
