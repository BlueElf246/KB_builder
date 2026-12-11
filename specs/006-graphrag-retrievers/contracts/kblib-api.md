# Contract: `tools/kblib` (tầng 1) — query / summaries / organizer

Hàm thuần (không ghi file, không mạng), trừ chỗ ghi rõ **ghi file**. Mọi hàm mới nằm trong
`tools/kblib/`; CLI/MCP chỉ gọi.

## `kblib.query` (US1)

| Hàm | Vào → ra | Luật |
| --- | --- | --- |
| `classify(question: str) -> QueryPlan` | phân loại độ rộng, chọn `strategy`; `kind=None` | FR-001..FR-007 |
| `merge(plan: QueryPlan, *, strategy: str | None, kind: str | None) -> QueryPlan` | người truyền `strategy`/`kind` thắng, đánh dấu `source` | FR-004 |
| `SCOPE_MARKERS` | tập từ tính hiệu rộng (công bố để test) | R1 |

Hợp đồng hành vi:
- Cùng `question` → cùng `QueryPlan`.
- Câu rỗng / không token → `scope="specific"`, `strategy="default"`, `kind=None`.
- Người truyền `kind`/`strategy` → đè; `source="caller"`.

## `kblib.summaries` (US2)

| Hàm | Vào → ra | Luật |
| --- | --- | --- |
| `build(vault, *, embedder, index) -> SummaryLayer` | đọc topic `_index.md` + tóm tắt bài, nhúng | FR-008, FR-009 |
| `rank(layer, question, *, top) -> list[(key, score)]` | xếp hạng cosine, topic + bài | — |
| `best_article(layer, key, question, index) -> str` | trúng topic → bài tốt nhất trong topic | FR-008 |

Hợp đồng:
- Tóm tắt suy từ chữ gold, không LLM; cắt theo ranh giới heading; bỏ mốc `^[…]`.
- Vector cache trên `Index` theo tên model (giống `_art_sum_vecs`).

## `kblib.organizer` (US3)

| Hàm | Vào → ra | Luật |
| --- | --- | --- |
| `organize(result: Result, graph, vault, *, enable=True, max_per_article=3, rerank=False) -> OrganizerOutput` | gộp trùng, đa dạng, đóng gói cha/con | FR-010..FR-012 |

Hợp đồng:
- `enable=False` trả `hits` y hệt đầu vào (không đổi thứ tự, không đổi nội dung).
- Gộp trùng theo nội dung đã chuẩn hoá; giữ hit điểm cao, ghi `merged`.
- Giới hạn `max_per_article` hit mỗi bài; ghi `notes`.
- `rerank=True` chỉ khi được yêu cầu; mặc định tắt.
- Không thêm/sửa nội dung gold; `text` giữ nguyên.

## `retrieve.retrieve` (mở rững, giữ chữ ký)

Thêm tham số có mặc định an toàn:

```
retrieve(con, vault, question, *, embedder, kind=None, seeds=5, depth=2, limit=25,
         include_hubs=False, max_chars=4000, strategy="global", params=None,
         index=None, trace=False, auto=False, organize=False, organize_max_per_article=0)
```

- Mặc định `strategy="global"` (recall bài tốt nhất); `auto=False` (query processor tuỳ chọn).
- `auto=True`: `query.classify` chọn `strategy` khi người không truyền; người truyền `kind`/`strategy` thắng.
- `organize=True`: gọi `organizer.organize` trước khi trả `Result`.
- `Result.plan` (dict | None) và `Result.organized` (bool) thêm vào `to_dict()`.

## Tích hợp MCP (US1/US3)

`kb_retrieve(question, kind=None, ..., strategy="default", auto=True, organize=False)` — hai tham số
mới có mặc định an toàn; `auto`/`organize` truyền thẳng vào `retrieve`. Docstring nói rõ người truyền
`kind`/`strategy` sẽ thắng.
