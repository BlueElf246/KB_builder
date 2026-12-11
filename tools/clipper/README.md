# kb-clipper — clip web hàng loạt vào bronze/

Thay cho việc bấm Obsidian Web Clipper từng trang. Dùng **Defuddle** (cùng engine trích nội dung
của Clipper) nên phần chữ ra giống Clipper; front matter theo đúng template mặc định:

```yaml
title / source / author: ["[[Tên]]"] / published / created / description / tags: [clippings]
```

## Cài (một lần)

```powershell
cd C:\Users\DatLM11\Documents\research_space\tools\clipper; npm install
```

## Dùng

```powershell
node tools\clipper\clip.mjs https://a.com/bai-1 https://b.com/bai-2
```

```powershell
node tools\clipper\clip.mjs -f to-clip.txt
```

`to-clip.txt`: mỗi dòng một URL, dòng/đoạn sau `#` là ghi chú.

### Clip trang chặn fetcher / dựng bằng JavaScript (spec 004)

Trang DeepWiki (và một số trang JS-heavy) trả **HTTP 429** cho mọi fetcher và vẽ sơ đồ bằng **SVG client-side**
(không có thẻ `<img>`). Đường clip URL trực tiếp không lấy được — dùng 2 bước:

1. **Browser bọc HTML đã render** ra một file (artifact) — trang mở bằng browser thật, chờ render xong rồi
   lấy `document.documentElement.outerHTML` (bỏ `<script>`), lưu ra scratchpad, kèm `capture.json`:
   `{ url, captured: <sha1 HTML>, time, tool }` (FR-5).
2. **Clipper parse offline** — không fetch mạng:

```powershell
node tools\clipper\clip.mjs --from-html <artifact.html> --source <url gốc> --out bronze --tag clippings
```

Clipper đọc artifact (tất định: cùng artifact + cùng out-dir → output giống hệt), ghi front matter có
`captured: <sha1>`, serialize từng SVG "đáng lưu" (≥200px và có text) thành
`bronze/attachments/<tên bài>-<N>.svg` kèm embed `![[bronze/attachments/…svg]]` đúng vị trí trong markdown.
Id Mermaid ngẫu nhiên (`mermaid-xyz`) được chuẩn hoá thành `mermaid-<N>` — hai lần render khác id vẫn cho
cùng file. Bọc lại trang = **bản version mới của capture** (FR-6), không phải lỗi.

Hạn chế: `npm run verify` (tầng 3 tải lại trang gốc) không chạy được với trang 429 — so sánh bằng mắt với
browser thay thế; ghi lý do vào `checks/` của spec.

| tuỳ chọn | ý nghĩa |
| --- | --- |
| `--dry-run` | chạy thử, không ghi file |
| `--tag <t>` | thêm tag (lặp được), luôn có `clippings` |
| `--no-images` | giữ link ảnh online thay vì tải về |
| `--new-version` | vẫn clip dù bronze đã có file cùng `source` (bản mới của tài liệu) |
| `--out <dir>` | thư mục đích (mặc định `bronze/`) |
| `--concurrency <n>` | số trang tải song song (mặc định 3) |

## Hành vi

- **Chống trùng**: bỏ qua URL đã có trong `bronze/` hoặc `bronze/_superseded/` (so `source:`, bỏ `utm_*`, `#…`, `/` cuối).
- **Ảnh**: tải vào `bronze/attachments/<md5 nội dung>_MD5.<ext>`, chèn `![[...]]` + dòng `[Source](url)` như các clip cũ.
  Ảnh tải lỗi thì giữ link online.
- **Tên file**: theo title, bỏ ký tự Obsidian/Windows không cho phép; trùng tên thì thêm ` 1`, ` 2`.
- **Cảnh báo nội dung mỏng** (< 150 từ): thường là trang cần đăng nhập, paywall, hoặc dựng bằng JavaScript —
  những trang này vẫn nên clip bằng extension.
- Exit code 1 nếu có URL lỗi.

Sau khi clip, task nightly `kb-nightly-compile` (18:00) tự compile bronze → silver → gold, hoặc gõ "compile".

## Kiểm chất lượng — 3 tầng (xem `CONSTITUTION.md`)

Luật cho một file clip nằm ở [CONSTITUTION.md](CONSTITUTION.md); mỗi luật ghi "Kiểm bởi" hàm / lint / check nào.

| Tầng | Lệnh | Khi nào |
| --- | --- | --- |
| 1. Codebase | tự chạy trong `clip.mjs` (`lib/extract.mjs`, `patch-defuddle.mjs`) | mỗi lần clip |
| 2. Lint | tự chạy sau mỗi trang; `npm run check` (cả `bronze/`) hoặc `npm run check -- <thư mục>` | sau khi clip; trước compile |
| 3. Verification | `npm run verify -- <thư mục> [--cache <dir>]` — tải lại trang gốc, so số khối code / callout / tab / icon / cấp danh sách | sau một đợt clip lớn; sau khi sửa `lib/` |
| Hồi quy | `npm test` — mỗi bug đã gặp là một test trên HTML lưu sẵn (`test/fixtures/`), không cần mạng | trước và sau khi sửa `lib/` |

```powershell
cd C:\Users\DatLM11\Documents\research_space\tools\clipper; npm test
```

```powershell
cd C:\Users\DatLM11\Documents\research_space\tools\clipper; npm run verify -- ..\..\bronze\databricks-docs-de-associate
```

- `clip.mjs --strict`: không ghi trang nào vi phạm lint (mặc định vẫn ghi nhưng báo `⚠` và exit 1).
- `lint-baseline.json`: vi phạm cũ của clip trước 2026-11-30 (bronze không được sửa). Chỉ vi phạm **mới** làm fail;
  `npm run check -- --update-baseline` chỉ rút ngắn baseline, không bao giờ thêm.
- `npm install` tự chạy `patch-defuddle.mjs` (vá lỗi thụt lề danh sách lồng của Defuddle 0.19.6).
- Gặp lỗi mới: lưu HTML trang vào `test/fixtures/`, viết test tái hiện, sửa ở tầng rẻ nhất, thêm dòng "Kiểm bởi" vào
  `CONSTITUTION.md` (vòng lặp trong [[serving/vong-lap-constitution-code-verification]]).

## Giới hạn

- Không đăng nhập: Confluence nội bộ, Medium paywall… không lấy được (Confluence nên lấy qua API).
- Không render JavaScript: trang SPA có thể ra rỗng.
- YouTube transcript chưa hỗ trợ.
- Mạng công ty có thể chặn một số site (lỗi dạng `ERR_SSL_PACKET_LENGTH_TOO_LONG` là do proxy, không phải do tool).
