# `checks/final.md` — tổng kết spec 006 (kblib theo khung GraphRAG retrievers)

Ngày: 2026-12-11. Windows + `uv` + fastembed 0.9.1, model MiniLM, DB `tools/_cache/kbgraph/kbgraph.db`
(schema v3, 270 bài, 3.355 section, 1.637 cạnh section, 992 cạnh bài↔bài, 1 hub).

**Mặc định hiện tại:** `strategy="global"` (recall bài tốt nhất), `auto=False` (query processor tuỳ chọn `--auto`),
`organize=False`. Người dùng chọn 2026-12-11.

## Kết quả theo user story

| US | Trạng thái | Bằng chứng |
| --- | --- | --- |
| US1 query processor (`--auto`, chỉ strategy) | **Đạt** — khi bật, khớp baseline `default`; scope 7/7; không phá C19 | `checks/us1-query.md` |
| US2 tóm tắt topic + bài | **Đạt** — trung tính tuyệt đối so baseline `global` | `checks/us2-summaries.md` |
| US3 organizer | **Đạt** — trung tính; mặc định tắt; `max_per_article` mặc định 0 | `checks/us3-organizer.md` |

## Đo trên 34 trang serving, `limit` 50

| chế độ | recall TB | recall bài | bài tune | bài holdout |
| --- | --- | --- | --- | --- |
| baseline `default` | 56,4% | 83,7% | 79,7% | 87,8% |
| **`global` (mặc định)** | 55,8% | **86,0%** | 82,4% | 89,7% |
| US2 `global` + topic | 55,8% | 86,0% | 82,4% | 89,7% |
| US3 `global` + organizer | 55,8% | 86,0% | 82,4% | 89,7% |
| US1 `--auto` | 56,4% | 83,7% | 79,7% | 87,8% |

SC-001 (mặc định global ≥ 82,5/89,7): **đạt**. SC-002 (scope ≥ 80%): **đạt 100%**. SC-003 (global ≥ baseline):
**đạt**. SC-004 (organizer không giảm recall bài): **đạt**.

## C19

- `check-serving` (limit 50): trang `graphrag-retrievers-khi-nao-dung` **0 missing**; `all-code-is-slop-y-chinh` 1 missing
  (đúng baseline `global` 90,9%).
- Ở `limit` mặc định 25, trang `graphrag-retrievers-khi-nao-dung` còn 1 missing (`StructRAG`) — do `global` bổ sung
  tóm tắt đẩy hit ra khỏi top 25; ở limit 50 thì hết. Đây là giới hạn `limit`, không phải luật mới.

## Test & audit

- `python -I -X utf8 -m unittest discover -s tools/test`: **320 test, 1 lỗi môi trường có sẵn**
  (`test_embed` — `mock` xoá HOME), 6 skip. Test mới: `test_query` 10, `test_summaries` 5, `test_organizer` 7.
- `python -I -X utf8 tools/kb_audit.py --baseline tools/kb_baseline.json`: **exit 0 — 0 vi phạm mới**
  (C4 baseline 1; dup_candidates là metric). Bằng chứng: `checks/audit.txt`.

## Latency (SC-005)

Đo 2026-12-11 trên vault thật, câu "logic bảng level", `limit` 25, dùng lại `Index` (như MCP):

| lần | thời gian |
| --- | --- |
| lần 1 (còn nhúng tóm tắt) | 13,84 s |
| lần 2 | 0,77 s |
| lần 3 | 0,71 s |
| lần 4 | 0,53 s |

Đường nóng **0,5–0,8 s** (< 2 s). Lần đầu trong một tiến trình ~14 s vì nhúng ~300 tóm tắt (topic + bài) — đã biết từ
spec 002 (~13 s cho tóm tắt bài), không phải hồi quy. Mỗi tiến trình CLI mới (không dùng lại Index) đều trả phí
này. Cân nhắc cache vector tóm tắt trong `.db` ở lần sau (ngoài phạm vi spec này).

## Nhận xét trung thật

- Mặc định `global` cho recall bài tốt nhất (86,0 vs 83,7) — đúng lựa chọn của người dùng. Recall heading giảm
  nhẹ (55,8 vs 56,4), nhưng `global` luôn đúng nghịch lý này.
- US1 khi bật (`--auto`) không đổi kết quả trên 34 trang serving (không câu nào `broad` theo tín hiệu mạnh);
  giá trị chứng minh trên fixture (scope 7/7). Giữ như một tuỳ chọn.
- US2/US3 trung tính trên bộ eval hiện tại; giữ vì rẻ, có test, không ghi file nguồn, mở đường cho dữ liệu mới.

## Việc còn mở

- Người dùng nghiệm thu với vài câu hỏi toàn cục thật.
- (Ngoài phạm vi) cache vector tóm tắt trong `.db` để lần đầu không mất ~14 s.
