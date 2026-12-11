# Data Model: kb-compile

Mọi thực thể đều đọc từ file Markdown hoặc JSON trong vault. Không có database.

## Doc (bronze đã tách)

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `path` | đường dẫn tương đối vault | `bronze/...md` |
| `meta` | dict | front matter phẳng (`source`, `created`, `title`, `tags`…) |
| `sha1` | 12 hex | sha1 sau khi bỏ CR (C2) |
| `n_lines` | int | số dòng, tính cả front matter |
| `body_start` | int | dòng đầu sau front matter |
| `sections` | list[Section] | theo thứ tự tài liệu |
| `empty` | bool | không có nội dung ngoài front matter (C4) |

**Validation**: các khoảng `[start, end]` của `sections` liên tiếp, phủ từ `body_start` tới `n_lines` (C6).

## Section

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `id` | `s0` / `s<N>` / `p<N>` | `s0` chỉ có khi phần mở đầu có nội dung; `p<N>` chỉ cho file không heading |
| `level` | 0–6 | 0 = phần mở đầu hoặc nhóm đoạn |
| `title` | str | heading đã bỏ `#`, `^[...]`, khoảng trắng |
| `path` | list[str] | chuỗi heading cha → con; hiển thị nối bằng ` › ` |
| `start`, `end` | int | dòng 1-based trong file bronze |
| `kinds` | list[str] | `prose`, `list`, `table`, `callout`, `image`, `code:<lang>` |
| `sha1` | 12 hex | hash nội dung các dòng `start..end` (bỏ CR) |
| `children` | list[id] | heading con trực tiếp (dùng cho `DETAILS`, FR-024) |

## VersionGroup

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `key` | str | `source_key(source)` hoặc doc_id |
| `members` | list[path] | mọi bản bronze ngoài `_superseded/` |
| `latest` | path | `created` mới nhất, hoà thì mtime mới nhất (C3) |
| `older` | list[path] | sẽ chuyển sau khi `latest` có silver |

**Quy tắc**: hai file cùng URL gốc nhưng doc_id silver khác nhau (ví dụ transcript và slide của cùng một video)
**không** cùng nhóm.

## SilverIndex

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| front matter | `doc_id, title, bronze, bronze_sha1, source_url, doc_type, topic, topics_secondary, language, indexed` | `topic` do phiên Claude truyền vào; `doc_type`, `language` có thể là `TODO` khi máy sinh |
| `summary` | str | 1–3 câu, LLM viết |
| `rows` | list[SilverRow] | bảng `## Sections` |
| `superseded` | list[{bronze, bronze_sha1, note}] | khối gọn (C9) |
| `layout` | `standard` / `preamble_in_s1` / `legacy` | cách đọc file cũ (R1); file mới luôn `standard` |
| `superseded` (đường dẫn) | — | dùng `VersionGroup.older` sau khi chuyển |

**SilverRow**: `id, section, lines (L<a>-<b>), content, description, gold`.
- `description`: rỗng hoặc `TODO` khi chờ LLM.
- `gold`: `[[bài#heading]]` hoặc `skip: <lý do>`.

**Merge khi refresh (FR-008)**: các dòng có `sha1` không đổi (so với StateFile) giữ nguyên `description` và `gold`.
Dòng đổi thì giữ text cũ nhưng gắn `⚠ changed` để LLM viết lại.

## StateFile (`silver/_state/<doc_id>.json`)

```json
{
  "doc_id": "NSC-4653",
  "bronze": "bronze/....md",
  "bronze_sha1": "a1b2c3d4e5f6",
  "parser_version": 1,
  "written": "2026-12-01",
  "sections": {"s24": {"start": 194, "end": 197, "sha1": "0f1e2d3c4b5a"}}
}
```

Máy ghi, người không sửa. Hai StateFile khác nhau ở một section → danh sách bài nhà cần sửa (C16).

## GoldArticle

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `key` | `topic/slug` | |
| `sources` | list[(doc_id, sid)] | từ front matter, mở rộng `s1-s10+s26` |
| `headings` | list[{title, cites}] | `cites` = các `^[doc_id#sN]` sau heading |
| `lienket` | list[{from, rel, to}] | dòng trong `## Liên kết` |
| `updated` | date | |

## Finding (đầu ra lint / verify)

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `rule` | `C4`…`C18` | |
| `file` | path | |
| `line` | int \| null | |
| `message` | str | nói nguyên nhân và cách sửa (FR-012) |
| `key` | str | khoá ổn định để so baseline: `rule|file|chi tiết` (không chứa số dòng) |
| `severity` | `fail` / `warn` / `metric` | `metric` dùng cho tỉ lệ heading được liên kết (FR-023) |

## Baseline (`tools/kb_baseline.json`)

`{"version": 1, "created": "2026-12-..", "keys": {"C6": ["C6|silver/...|L196-197", ...], "C18": [...]}}`

**State transition**: một khoá chỉ được **xoá** (vi phạm đã sửa). `--update-baseline` từ chối nếu tập khoá mới
không phải tập con của tập cũ (FR-013).

## VerifyReport (từng bài gold)

| Trường | Ghi chú |
| --- | --- |
| `article` | `topic/slug` |
| `missing` | list[{sid, kind: code\|table_row\|number\|identifier, value}] → **fail** (FR-021) |
| `maybe_invented` | list[{line, kind, value}] → **fail** |
| `desc_drift` | list[{doc_id, sid, value}]: tên hoặc số trong mô tả silver không có trong section |
| `link_ratio` | `linked_headings / content_headings` + danh sách heading mồ côi (metric) |
