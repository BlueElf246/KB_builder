---
name: ingesting-web-sources
description: Brings web documentation into bronze for the research_space vault: crawl links, select links, clip pages to markdown with tools/clipper, run the three check tiers, then compile. Use when the user asks to clip a URL or page, crawl a docs site, add web pages to the vault, or re-clip a clip that lost content.
---

# Ingesting web sources

Luồng chuẩn: **lấy link** (`tools/link_crawler/`) → **chọn link** → **clip thành markdown** (`tools/clipper/`) →
**kiểm 3 tầng** → **compile**. Chạy lệnh từ gốc vault; script Python chạy với `python -I`.

## 1. Lấy link — `tools/link_crawler/crawl_links.py`

BFS từ một URL, chỉ mở trang cùng domain và dưới path của URL gốc, nhưng ghi lại mọi link tìm thấy.
Tôn trọng `robots.txt`, có delay, ghi dần ra file (Ctrl+C vẫn giữ phần đã crawl).

```
python -I tools/link_crawler/crawl_links.py --url https://docs.databricks.com/aws/en --sitemap --depth 10 --out <scratchpad>/crawl
```

| tuỳ chọn | ý nghĩa |
| --- | --- |
| `--depth N` | độ sâu tối đa (mặc định 10) |
| `--sitemap` | nạp thêm URL từ `sitemap.xml` — lấy được nhiều trang nhất, kể cả trang không ai link tới |
| `--prefix /` | crawl cả domain thay vì chỉ path của `--url` |
| `--max-pages N` | giới hạn số trang (chạy thử: `--max-pages 50 --depth 2`) |
| `--workers`, `--delay` | tốc độ (mặc định 6 luồng, 0.1 s) |

Kết quả trong `--out`: `pages.csv` (url, depth, status, title, parent), `edges.csv` (mọi link), `all_links.txt`.
Ghi ra scratchpad, không ghi vào vault. Site có link đổi ngôn ngữ/cloud dạng tương đối (`/aws/en/gcp/en/...`) đã được bỏ qua;
site khác có kiểu URL ảo tương tự thì hàng đợi phình to — dừng khi trang thật (sitemap) đã tải xong.

`tools/link_crawler/map_exam_links.py --crawl <out> --out <prefix>`: gán trang đã crawl vào các mục tiêu của một đề cương
(bảng `EXAM` trong script, regex trên path) → `<prefix>_links.md` / `.csv`. Muốn dùng cho đề / chủ đề khác: sửa bảng `EXAM`.
Sau đó **chọn lọc** bằng tay (bỏ legacy, Beta, trang quá ngách) trước khi clip.

## 2. Clip thành markdown — `tools/clipper/clip.mjs`

Qua MCP: `kb_clip` (mặc định `dry_run=true`) và `kb_clip_check` — xem bảng tool trong `CLAUDE.md` (mục Tools).
Hướng dẫn đầy đủ: `tools/clipper/README.md`; luật chất lượng: `tools/clipper/CONSTITUTION.md`. Cài một lần:
`cd tools/clipper && npm install` (tự vá Defuddle qua `postinstall`).

```
node tools/clipper/clip.mjs -f urls.txt --out bronze/<collection> --tag <tag>
```

- Front matter giống Obsidian Web Clipper; ảnh luôn vào `bronze/attachments/` (kể cả khi `--out` là thư mục con).
- Bỏ qua URL đã có trong bronze (so `source:`); `--new-version` để clip bản mới; `--dry-run` để thử.
- Lint tầng 2 tự chạy sau mỗi trang (`⚠` + exit 1 khi vi phạm); `--strict` để không ghi trang vi phạm.
- Clip một bộ lớn vào **thư mục con** của bronze (vd `bronze/databricks-docs-de-associate/`).

## 3. Kiểm 3 tầng trước khi compile (bắt buộc với đợt clip lớn)

```
cd tools/clipper && npm run check -- ../../bronze/<collection>
cd tools/clipper && npm run verify -- ../../bronze/<collection> --cache <scratchpad>/htmlcache
cd tools/clipper && npm test
```

- `check` (tầng 2, offline): phải 0 vi phạm mới. Vi phạm cũ nằm trong `lint-baseline.json`, chỉ được rút ngắn.
- `verify` (tầng 3, tải lại trang gốc): so số khối code, callout, tab, icon, cấp danh sách. Đây là tầng bắt được lỗi mất nội dung
  mà spot check bằng tay bỏ sót — chạy trước khi compile.
- Gặp lỗi mới: theo vòng lặp trong `tools/clipper/CONSTITUTION.md` (lưu HTML vào `test/fixtures/`, viết test, sửa ở tầng rẻ nhất,
  ghi "Kiểm bởi"). Case study: [[ai-coding-agents/case-study-kb-clipper-vong-lap]].
- Không sửa file bronze đã clip để "chữa" lỗi format: sửa clipper rồi clip lại (chỉ khi file chưa compile).

## 4. Compile một bộ docs lớn

`python -I tools/compile_dbx_docs.py` — compile `bronze/databricks-docs-de-associate/` thành `silver/databricks-docs/` và
`gold/databricks-docs/` (mỗi trang một bài, giữ nguyên nội dung gốc, heading kèm `^[doc_id#sN]`). Bộ docs khác cùng kiểu có thể
dùng lại script (đổi `BRONZE_DIR`, `TOPIC`, file mapping). Sau đó chạy `python -I tools/kb_audit.py`.
