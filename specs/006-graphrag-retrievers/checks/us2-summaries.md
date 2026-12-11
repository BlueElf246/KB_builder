# US2 — Tầng tóm tắt topic + bài (T013–T016)

Ngày: 2026-12-11. Model MiniLM, eval 34 trang, `limit` 50.

## Test tầng 1

- `tools/test/test_summaries.py` — 5 test: build (topic + bài), cắt theo ranh giới heading, bỏ `^[…]`, rank, best_article, key duy nhất. **PASS**.

## Recall

| chế độ | recall TB | recall bài TB | bài tune | bài holdout |
| --- | --- | --- | --- | --- |
| baseline `global` (chỉ tóm tắt bài) | 55,8% | 86,0% | 82,4% | 89,7% |
| `global` + tóm tắt topic (US2) | 55,8% | 86,0% | 82,4% | 89,7% |

**Trung tính** (khớp từng điểm). Đạt SC-003 (giữ ≥ baseline).

## Nhận xét

- Tóm tắt topic tham gia chọn bài bổ sung, nhưng trên 34 trang, topic không tìm thêm được bài nào mới (đã có trong tóm tắt bài).
- Giữ vì: rẻ, không ghi file nguồn, có test, và mở đường cho `global` khi bài không có tóm tắt tốt. Không nói quá: trên bộ eval hiện tại US2 **không tăng recall**.
- Cần đo lại khi có trang/dữ liệu mới (nếu không, US2 nên đổi trạng thái thành "trung tính, giữ vì rẻ").
