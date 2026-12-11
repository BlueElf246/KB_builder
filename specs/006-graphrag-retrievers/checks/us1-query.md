# US1 — Query processor (T006–T012)

Ngày: 2026-12-11. Model MiniLM, DB `tools/_cache/kbgraph/kbgraph.db` (270 bài, 3.355 section), eval 34 trang, `limit` 50.

## Quyết định (người dùng, 2026-12-11)

`auto=True`, **chỉ chọn `strategy`**; **không tự đặt `kind`** (`kind` do người gọi truyền, mặc định `None`).
Luật `broad` chỉ dùng tín hiệu mạnh (`toàn bộ`, `tất cả`, `tổng quan`, `tổng hợp`, `toàn cục`, `toàn tập`,
`những chủ đề`, `các chủ đề`, `main topics`, `overview`, `whole dataset`, `summary of`).

## Test tầng 1

- `tools/test/test_query.py` — 10 test: broad→global, specific→default, `kind=None`, rỗng, không dấu, tất định,
  merge (người thắng cả strategy lẫn kind), to_dict. **PASS**.
- `test_retrieve.py::test_auto_sets_plan_and_no_auto_does_not` — PASS.
- Toàn suite: **320 test, 1 lỗi môi trường có sẵn (`test_embed`), 6 skip**.

## SC-002 — độ chính xác phân loại `scope` (fixture 7 câu)

```
scope: 7/7 = 100%   (kind không tự đặt nên không đo)
```

## Recall (34 trang, limit 50)

| chế độ | recall TB | recall bài TB | bài tune | bài holdout |
| --- | --- | --- | --- | --- |
| baseline `default` | 56,4% | 83,7% | 79,7% | 87,8% |
| baseline `global` | 55,8% | 86,0% | 82,4% | 89,7% |
| **`auto` (chỉ strategy, mặc định)** | **56,4%** | **83,7%** | **79,7%** | **87,8%** |

`auto` **khớp đúng baseline `default`** → đạt SC-001 (không dưới baseline). Trên 34 trang serving, `broad` = 0
(không câu nào khớp tín hiệu mạnh) nên `auto` đẻ ra `default` cho mọi câu.

## C19 — check-serving (`limit` 25)

| trang | `auto` (mặc định) | `--no-auto` |
| --- | --- | --- |
| `graphrag-retrievers-khi-nao-dung` | **0 missing** | 0 missing |
| `all-code-is-slop-y-chinh` | 5 missing | 5 missing |

Không có trang nào xấu đi so với `default`.

## Biến thể đã bị loại (ghi lại để không làm lại)

| biến thể | recall bài | recall heading | C19 |
| --- | --- | --- | --- |
| `auto` + tự đặt `kind` (mọi tín hiệu) | 85,0% | **48,8%** | 1 trang missing |
| `auto` + kind chỉ `definition`/`comparison` | 85,0% | 50,9% | — |
| `auto` chỉ strategy, tín hiệu rộng (`những retriever`, `những gì`, `all`) | 83,7% | 56,3% | 1 trang missing |

Tự đặt `kind` cho 24/34 câu eval, lọc cạnh làm mất heading; tín hiệu `all` khớp cả "All Code Is Slop".
Nên chọn bản an toàn (chỉ strategy, tín hiệu mạnh).

## Kết luận

US1 đạt SC-001/SC-002 và không phá C19. Trên bộ eval serving hiện tại, query processor **không đổi kết quả**
(không câu nào broad) — giá trị được chứng minh trên fixture (phân loại scope đúng 7/7) và khi có câu hỏi
toàn cục thật. Ghi nhận trung thật: chưa có trang serving nào để lợi ích `global` thể hiện.
