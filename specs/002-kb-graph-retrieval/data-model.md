# Data Model: kb-graph-retrieval

Mọi thực thể là cấu trúc trong bộ nhớ; chỉ `Graph` được ghi ra file (`graph.json`, xem `contracts/files.md`).
Không thực thể nào chứa văn bản gold: văn bản đọc lại từ file gold lúc truy vấn.

## ArticleNode

| Trường | Kiểu | Nguồn |
| --- | --- | --- |
| `id` | `topic/slug` | thư mục + tên file của bài (`GoldArticle.key`) |
| `topic` | str | thư mục cha |
| `title` | str | dòng `# ` đầu tiên |
| `updated` | str `YYYY-MM-DD` | front matter `updated` |
| `mtime` | float | thời gian sửa file, dùng khi `updated` trống |
| `article_degree` | int | số cạnh bài ↔ bài (vào + ra), tính sau khi dựng |
| `hub` | bool | `article_degree` > ngưỡng hub, hoặc nằm trong danh sách hub tường minh |

## SectionNode

| Trường | Kiểu | Nguồn |
| --- | --- | --- |
| `id` | `topic/slug#<heading>` | heading nội dung (`content_headings`); trùng tên trong một bài thì thêm `~2`, `~3` theo thứ tự |
| `article` | `topic/slug` | bài chứa |
| `title` | str | `Heading.title` |
| `level` | int | cấp heading (≥ 2) |
| `line` | int | dòng heading trong file gold (1-based) |
| `cites` | list[`doc_id#sN`] | `Heading.cites` |
| `desc` | str | mô tả silver của các section nguồn, nối bằng khoảng trắng; rỗng nếu silver không có |
| `body_lead` | str | phần đầu thân bài (`BODY_STORE` ký tự, gộp khoảng trắng, dừng ở heading kế tiếp bất kỳ cấp); dùng cho `embed_text` (T034) |

Heading `META_HEADINGS` (`Liên kết`, `Key Takeaways`, `Liên quan`, `Nguồn`) và heading cấp 1 không là node.

## Edge

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `src`, `dst` | node id | cùng loại ở hai đầu, trừ `HAS_SECTION` |
| `kind` | str | `SECTION_REL`, `ARTICLE_REL` hoặc `HAS_SECTION` |
| `rel` | str | chỉ với `SECTION_REL`: tên quan hệ trong từ vựng `CLAUDE.md`; `ARTICLE_REL` dùng `RELATED`; `HAS_SECTION` để trống |
| `reason` | str | câu lý do gốc sau `—` với `ARTICLE_REL`, và với `SECTION_REL` nếu có |
| `line` | int | dòng trong file gold nơi cạnh được ghi |
| `hub` | bool | `ARTICLE_REL` có một đầu là hub |

Hướng: `SECTION_REL` và `ARTICLE_REL` giữ hướng như gold ghi (từ → tới); khi duyệt, cả hai hướng đều đi được, và
ghi lại hướng thật trong đường đi. `HAS_SECTION` đi từ bài tới section.

**Từ vựng `rel`** (từ `CLAUDE.md`): `TRANSFORMS, DEFINES_SCHEMA_OF, APPLIES_RULE, DETAILS, VERIFIES, CONSUMES,
SCHEDULES, RECORDS_CHANGE_OF, EXPLAINS, EXAMPLE_OF, CONTRASTS_WITH, PREREQUISITE_OF, USES`. Tên ngoài danh sách: bỏ
cạnh, ghi vào `dropped` với lý do `bad_relation_name` (FR-003).

## DroppedEdge

`{from, to, rel, line, article, reason}`; `reason` ∈ `endpoint_not_heading`, `bad_relation_name`,
`article_not_found`, `article_ambiguous`, `self_link`, `topic_link`.

## Graph (trong bộ nhớ) và cách lưu

`Graph` trong bộ nhớ gồm: `articles` (dict id → ArticleNode), `sections` (dict id → SectionNode), `edges` (list Edge),
`dropped` (list DroppedEdge), `report`, `params` (`hub_degree`, danh sách hub tường minh). Khi mở file, toàn bộ nạp vào
dict (khoảng 3.500 node, 2.500 cạnh) rồi duyệt trong Python.

Lưu trong một file SQLite `kbgraph.db`:

| Bảng | Cột | Ghi chú |
| --- | --- | --- |
| `meta` | `key` PK, `value` | `version`, `built`, `hub_degree`, `hubs` (JSON), `model`, `dim` |
| `articles` | `id` PK, `topic`, `title`, `updated`, `mtime`, `article_degree`, `hub` | |
| `sections` | `id` PK, `article`, `title`, `level`, `line`, `cites` (JSON), `desc`, `embed_sha1`, `body_lead` | `embed_sha1` = sha1 của chuỗi đã nhúng; `body_lead` để dựng lại chuỗi nhúng (T034) |
| `edges` | `src`, `dst`, `kind`, `rel`, `reason`, `line`, `hub` | chỉ mục theo `src` và theo `dst` |
| `dropped` | `from_id`, `to_id`, `rel`, `line`, `article`, `reason` | |
| `fts` | bảng ảo FTS5: `id` (không lập chỉ mục), `heading`, `desc`, `article_title` | chữ đã qua `normalize()` |
| `vectors` | `section_id` PK, `model`, `dim`, `sha1`, `vec` BLOB | `float32` đóng gói bằng `array('f')`; dùng lại khi `sha1` và `model` không đổi |

**Mã băm cấu trúc** (SC-003): sha1 của nội dung các bảng `articles`, `sections` (trừ `embed_sha1`), `edges`, `dropped`,
`fts`, sắp theo khoá. Không gồm `meta.built` và `vectors`. In bằng `kb_graph.py stats --hash`.

Không bảng nào chứa văn bản thân bài gold. `desc` là mô tả silver, không phải văn bản gold.

## Bảng `kind` câu hỏi → tập `rel` được theo

Dùng khi truy vấn có `kind` (FR-013). Không có `kind` thì theo mọi `rel`. Cạnh `ARTICLE_REL` và `HAS_SECTION` không
phụ thuộc `kind`.

| `kind` | Theo các `rel` |
| --- | --- |
| `definition` | `DETAILS`, `EXPLAINS`, `PREREQUISITE_OF`, `DEFINES_SCHEMA_OF` |
| `comparison` | `CONTRASTS_WITH`, `DETAILS` |
| `example` | `EXAMPLE_OF`, `DETAILS` |
| `how_it_works` | `USES`, `CONSUMES`, `TRANSFORMS`, `APPLIES_RULE`, `SCHEDULES`, `VERIFIES`, `RECORDS_CHANGE_OF`, `DETAILS` |

Bảng này là lựa chọn thiết kế (kiểu nào hợp với dạng câu hỏi nào), không phải điều gold nêu. Nó chỉ lọc cạnh để duyệt,
không thêm cạnh nào.

## Query

| Trường | Mặc định | Giới hạn |
| --- | --- | --- |
| `question` | bắt buộc | không rỗng, tối đa 1.000 ký tự |
| `kind` | `None` | một trong 4 giá trị trên |
| `seeds` | 5 | 1–20 |
| `depth` | 2 | 0–4 |
| `limit` | 15 | 1–50 |
| `include_hubs` | `False` | |
| `max_chars` | 4000 | 200–20000 |

## Hit

| Trường | Ghi chú |
| --- | --- |
| `section` | id SectionNode |
| `article`, `topic`, `heading`, `updated` | sao từ node |
| `score`, `rrf`, `ppr` | điểm cuối và hai thành phần |
| `is_seed` | bool |
| `path` | list bước `{from, to, kind, rel, reason, direction}`; rỗng với điểm vào |
| `cites` | list `doc_id#sN` |
| `text` | nội dung nguyên văn từ gold |
| `truncated` | bool; `text_chars` là độ dài đầy đủ |

## Result

| Trường | Ghi chú |
| --- | --- |
| `status` | `ok` hoặc `no_entry_point` |
| `question`, `params` | echo lại để tái lập |
| `seeds` | list `{section, fts_rank, cos, rrf}` đã dùng; `fts_rank` hoặc `cos` có thể rỗng nếu section chỉ có ở một trong hai bảng xếp hạng |
| `model` | tên model embedding đã dùng |
| `hits` | list Hit đã xếp hạng |
| `stale` | list bài có `updated` mới hơn graph (FR-014); rỗng nếu graph mới |
| `notes` | list chuỗi: điểm vào không mở rộng được, cạnh hub bị bỏ qua, bài không có cạnh |

## EvalRow

| Trường | Ghi chú |
| --- | --- |
| `page` | `serving/<slug>.md` |
| `question` | từ front matter |
| `gold_set` | tập heading chuẩn hợp lệ (có trong gold) |
| `invalid_refs` | dòng `based_on` không tìm thấy trong gold, không tính vào mẫu số |
| `recall` | số heading chuẩn có trong `hits` / `len(gold_set)` |
| `missing` | heading chuẩn không có trong kết quả, mỗi mục kèm `cause` |
| `cause` | `no_entry_point`, `seed_cap`, `beyond_depth` hoặc `ranked_below_limit` (xem R5), kèm `connected`; `invalid_ref` nằm ở `invalid_refs` |
| `split` | `tune` hoặc `holdout` (R5) |
