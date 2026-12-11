# Data Model: kblib theo khung GraphRAG retrievers

Mọi thực thể mới đều là giá trị trong bộ nhớ, không lưu trong `.db` (không đổi schema). Nội dung trả về
vẫn đọc nguyên văn từ file gold.

## QueryPlan (US1 — `kblib.query`)

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `question` | str | câu hỏi gốc |
| `normalized` | str | đã chuẩn hoá (`kblib.textindex.normalize`) |
| `tokens` | list[str] | token đã chuẩn hoá, không trùng |
| `scope` | `specific` \| `broad` | phân loại độ rộng (R1) |
| `strategy` | `default` \| `global` | do phân loại hay người truyền |
| `kind` | `None` \| `definition` \| `comparison` \| `example` \| `how_it_works` | mặc định `None` |
| `source` | `auto` \| `caller` | `strategy`/`kind` tới từ đâu (để truy vết) |

**Validation**: `scope` thuộc hai giá trị; `strategy` thuộc `STRATEGIES`; `kind` thuộc `KINDS` hoặc
`None`; `tokens` rỗng khi câu hỏi rỗng (không phân loại).

**Hành vi**: cùng `question` → cùng `QueryPlan` (tất định). Người truyền `kind`/`strategy` → đè lên,
`source="caller"`.

## SummaryLayer (US2 — `kblib.summaries`)

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `entries` | list[LevelSummary] | tóm tắt topic + bài |
| `vectors` | dict[key, list[float]] | vector đã hoá, cache theo model |
| `model` | str | tên model embedding |

**LevelSummary**: `level` (`topic` \| `article`), `key` (topic slug hoặc `topic/slug`), `text`
(chuỗi để nhúng), `articles` (danh sách bài thuộc topic; rỗng với mức bài).

**Validation**: `key` duy nhất theo `(level, key)`; `text` không rỗng; mức bài không trùng mức topic.

**Nguồn**: topic từ `gold/<topic>/_index.md`; bài từ thân bài trước heading `##` đầu (đã dùng ở
`_article_summaries`).

## OrganizerOutput (US3 — `kblib.organizer`)

| Trường | Kiểu | Ghi chú |
| --- | --- | --- |
| `hits` | list[Hit] | đã gộp/đa dạng/đóng gói; giữ nguyên văn `text` |
| `merged` | list[Merged] | các nhóm bị gộp: `{kept, dropped, reason}` |
| `groups` | dict[parent_id, list[section]] | ánh xạ `parent_id` (section cha) → danh sách `section` hit con; dùng `Hit.parent` |
| `notes` | list[str] | ghi chú (số hit gộp, bài bị giới hạn, v.v.) |

**Merged**: `kept` (section id), `dropped` (danh sách), `reason` (`duplicate_text` | `same_section` |
`max_per_article`).

**Validation**: mọi `section` trong `hits` nằm trong kết quả retriever gốc; `text` không đổi; `hits` vẫn
có `path`, `cites`, `score` như cũ.

## Result (mở rộng `retrieve.Result`)

| Trường mới | Kiểu | Ghi chú |
| --- | --- | --- |
| `plan` | dict \| None | `QueryPlan` đã dùng (JSON hoá) |
| `organized` | bool | có đi qua organizer không |

Các trường cũ (`status`, `question`, `params`, `model`, `seeds`, `hits`, `stale`, `notes`, `trace`)
giữ nguyên. `to_dict()` thêm hai trường này.

## Eval fixture (FR-013)

`tools/test/fixtures/eval_query/*.md` — mỗi file một câu hỏi:

```markdown
---
question: "…"
based_on:
  - "topic/slug#Heading  (2026-12-11)"
  - "topic/slug#Heading  (2026-12-11)"
---
```

Định dạng `based_on` giống serving. `evaluate` đọc thêm thư mục này; `recall` tính theo heading chuẩn.

## Trạng thái

Không có state file mới. Không migration. `.db` giữ nguyên schema v3.
