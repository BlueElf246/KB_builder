# Checks — US2 parent-child context (spec 005)

## Build & migration

- `sections.parent_id` gán bằng stack cấp heading: H2 không cha; H3 cha = H2 gần nhất; H4 cha = H3 gần nhất.
  Trên vault thật: **1.115/3.355 section có cha**.
- Migration: v2→v3 chỉ `ALTER TABLE sections ADD parent_id`; hạ 4→3 = `DROP TABLE fts_code` (bỏ US1).
  DB thật hiện tại: version 3, vector **3.355 dùng lại / 0 tính lại**.

## Test (tầng 1)

- `test_graph_parent.py` — 5 test: H3 có cha H2, H4 có cha H3, H2 không cha, cha luôn cấp thấp hơn, tất định.
- `test_store_v3.py` — 8 test: version 3, DB mới có `parent_id` và **không có** `fts_code`; v2→v3 giữ
  vector + fts vẫn tìm được; v4→v3 (hạ) bỏ `fts_code` giữ vector; mở lại không migrate lần hai.
- `test_structure.py` — 4 test tích hợp: build gán parent, hit có `parent` đúng, cấp cao nhất → `{}`,
  `parent` là metadata (to_dict không đổi thứ tự/số hit).
- Toàn suite: **296 test**, chỉ 1 lỗi môi trường có sẵn (`test_embed` mock HOME).

## Walkthrough (query thật)

| Query | Hit | `parent` |
| --- | --- | --- |
| `read_layer trong vaccine tang 1` | `vaccine-tang-1-codebase#2.4 read_layer` | `2. Module guardrails` |
| `hàm bm25 trọng số cột` | `sdd-wms-audit-spec#Data model: vac_dw.dim_wms_audit_action` | `Data model` |
| (mọi hit cấp H2) | — | `{}` (không fabricate) |

CLI giờ in `[thuộc mục: …]` ở cả bảng kết quả và đầu khối nội dung; app thử US2 in `↳ thuộc mục: …`.

## Eval — US2 không đổi hành vi retrieval

`parent` là metadata, không đụng FTS/seed/duyệt → eval bằng đúng baseline (đo 2026-12-11, schema v3):

| | global tune | global holdout | default tune | default holdout |
| --- | --- | --- | --- | --- |
| Baseline | 82,5 | 89,7 | 79,8 | 87,8 |
| Sau US2 | **82,5** | **89,7** | **79,8** | **87,8** |

## Thí nghiệm giá trị (2026-12-11): parent có giúp KB "tốt lên" không?

Đo 2 proxy trên nửa tune (17 câu), hit lấy từ `retrieve` (giống nhau), dựng hai bản ngữ cảnh
A = tiêu đề + nội dung hit; B = A + tên mục cha:

| Proxy | Không parent | Có parent | Δ |
| --- | --- | --- | --- |
| Phủ token câu hỏi trong ngữ cảnh | 92,6% | 92,6% | **+0,0** |
| Phủ token tiêu đề heading chuẩn (refs) | 86,8% | 86,8% | **+0,0** |

Câu được cải thiện: **0/17** ở cả hai proxy. Kết hợp recall (Δ 0 so với baseline) → **trên bộ eval,
US2 không nâng chất lượng KB theo mọi thước định lượng**. Parent mang token mới so với *section con*
(70% — xem `parent-audit.md`) nhưng các token đó **không liên quan câu hỏi**, nên không giúp phủ thông tin.

Kết luận trung thực: US2 là **metadata trung tính** — giá trị duy nhất còn lại là phía **người đọc**
(định vị hit cấp sâu), cái mà proxy token không đo được. Giữ vì rẻ/vô hại; không nên mong nó cải thiện
recall hay chất lượng trả lời. Nếu muốn chứng minh giá trị hiển thị, phải đo bằng người (A/B đọc hiểu).

## Thí nghiệm phụ: cắt summary theo ranh giới heading (2026-12-11)

`_article_summaries` (dùng cho `global`) cắt cứng 400 ký tự → 123 bài cắt giữa tóm tắt, 147 bài dính
heading H2 + mốc `^[…]`. Sửa sang **cắt theo ranh giới heading** (dừng trước `## ` đầu, bỏ `^[…]`).

- Summary giờ sạch: không còn `## ` / `^[` (có test `test_summaries_cắt_theo_ranh_giới_heading`).
- **Eval global @50: recall bài tune 82,4 / holdout 89,7** — so với trước (82,5/89,7): **trung tính**
  (lệch 0,1 điểm = nhiễu). Tức dọn nhiễu không cải thiện recall, cũng không làm tụt.
- Giữ vì: vector summary sạch hơn (tín hiệu tốt hơn cho lần chạy sau), rủi ro thấp, và đã có test.
