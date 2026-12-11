# Contract: `tools/kblib` (tầng 1)

Mọi tool của vault import từ đây; không tool nào tự tách heading, tự tính hash hay tự đọc bảng silver.
Hàm thuần (không ghi file, không mạng), trừ chỗ ghi rõ **ghi file**.

## `kblib.ids`

| Hàm | Vào → ra | Luật |
| --- | --- | --- |
| `sha12(path_or_text) -> str` | 12 hex của sha1 sau khi bỏ mọi `\r` | C2 |
| `slug(s) -> str` | ASCII kebab-case (bỏ dấu tiếng Việt) | — |
| `doc_id(bronze_path, meta) -> str` | mã ticket `[A-Z][A-Z0-9]+-\d+` trong tên file hoặc `title`; nếu không có thì `slug(tên file)` | FR-004 |
| `source_key(url) -> str` | chuẩn hoá: bỏ fragment, `&t=`; Confluence `viewpage.action?pageId=N` và `/pages/N/…` → `host#N` | C3 |

## `kblib.parse`

| Hàm | Vào → ra | Luật |
| --- | --- | --- |
| `parse(text, *, layout="standard") -> Doc` | xem data-model; `layout="preamble_in_s1"` chỉ dùng để đọc 4 silver cũ | C5, C6 |
| `PARSER_VERSION: int` | tăng khi đổi cách tách; StateFile ghi lại số này | C16 |

Hợp đồng hành vi (mỗi dòng là một test):
- Heading = dòng `#{1,6} text` ngoài khối code. Khối code mở bằng ```` ``` ```` chỉ đóng bằng ```` ``` ````, mở bằng `~~~`
  chỉ đóng bằng `~~~`. Fence có thể có tiền tố `>` hoặc thụt lề.
- Heading rỗng (`#` không chữ) không tạo section.
- Khoảng dòng các section liên tiếp và phủ tới dòng cuối file.
- File không có heading → `p1…` mỗi nhóm khoảng 300 từ, cắt ở ranh giới đoạn.
- `section.sha1` chỉ phụ thuộc nội dung `start..end`. Thêm dòng ở section khác chỉ đổi `start/end`, không đổi `sha1`.
- Cùng đầu vào → cùng đầu ra (chạy lại không đổi).

## `kblib.versions`

| Hàm | Vào → ra | Luật |
| --- | --- | --- |
| `group_versions(bronze_files, silver_index) -> list[VersionGroup]` | nhóm theo `source_key` hoặc doc_id; không nhóm hai doc_id silver khác nhau | C3 |
| `pick_latest(paths) -> path` | `created` mới nhất, hoà thì mtime | C3 |
| `superseded_target(root, doc_id, path) -> path` | `<root>/bronze/_superseded/<doc_id>/<tên>`, thêm ` (2)`… khi trùng | C1 |
| `move_superseded(root, path, doc_id, *, apply) -> Move` | **ghi file** khi `apply=True`: chỉ `os.replace` sang đích, không đọc-ghi nội dung; từ chối file ngoài `<root>/bronze/`, trong `bronze/attachments/` hoặc đã ở `bronze/_superseded/` | C1 |

## `kblib.silver`

| Hàm | Vào → ra | Luật |
| --- | --- | --- |
| `read(path) -> SilverIndex` | đọc front matter, bảng, `superseded:`; tự nhận `layout` | — |
| `skeleton(doc, *, doc_id, topic, today) -> SilverIndex` | trường tất định điền đủ; `topic` từ tham số; `doc_type/language/description` = `TODO` | FR-006, FR-008 |
| `merge(old, new, old_state, new_state) -> SilverIndex` | giữ `description`/`gold` của section có sha1 không đổi; gắn `⚠ changed` cho section đổi | FR-008 |
| `render(index) -> str` | Markdown đúng format CLAUDE.md; khối `superseded:` gọn | C9 |
| `write(path, index, *, apply)` | **ghi file** | — |

## `kblib.gold`

| Hàm | Vào → ra |
| --- | --- |
| `read(path) -> GoldArticle` | `sources` (mở rộng `s1-s3+s5`), heading kèm `^[...]`, dòng `## Liên kết`, `updated` |
| `content_headings(article) -> list` | bỏ `Liên kết`, `Key Takeaways`, `Liên quan`, `Nguồn` |

## `kblib.state`

| Hàm | Vào → ra |
| --- | --- |
| `build(doc, doc_id) -> dict` | StateFile từ `Doc` |
| `load(doc_id) -> dict \| None`, `save(state, *, apply)` | `silver/_state/<doc_id>.json`; **ghi file** |
| `diff(old, new) -> list[sid]` | section có `sha1` đổi, thêm mới hoặc mất |
