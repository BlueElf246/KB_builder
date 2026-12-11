# US3 — Organizer (T017–T020)

Ngày: 2026-12-11. Model MiniLM, eval 34 trang, `limit` 50.

## Test tầng 1

- `tools/test/test_organizer.py` — 7 test: `enable=False` y hệt, gộp cùng section, gộp trùng nội dung, `max_per_article`, đóng gói cha/con, giữ nguyên `text`, rerank điểm vào trước. **PASS**.

## Recall (organizer bật, `auto` tắt)

| chế độ | recall TB | recall bài TB | bài tune | bài holdout |
| --- | --- | --- | --- | --- |
| baseline `global` | 55,8% | 86,0% | 82,4% | 89,7% |
| `global` + `--organize` | 55,8% | 86,0% | 82,4% | 89,7% |

**Trung tính**: organizer gộp **0 hit** trên 34 trang (không có hit trùng nội dung/section), nên không đổi kết quả.

## Nhận xét

- `max_per_article=3` (bản đầu) **giảm mạnh recall heading** (55,8 → 32,7) vì nhiều câu cần >3 heading của một bài. Đã đổi mặc định `max_per_article=0` (không giới hạn) — chỉ gộp trùng + đóng gói.
- Organizer mặc định **tắt** (`organize=False`), nên không đổi hành vi hiện có.
- Trên bộ eval hiện tại, US3 **không tăng recall**; giá trị còn lại là metadata (`merged`, `groups`) cho người đọc. Cần đo bằng người (A/B đọc hiểu) nếu muốn chứng minh giá trị hiển thị.
