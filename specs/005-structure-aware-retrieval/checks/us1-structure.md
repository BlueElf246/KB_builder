# Checks — tầng 3 (verification): structure-aware retrieval (spec 005)

> **Cập nhật 2026-12-11**: US1 **đã bỏ theo quyết định người dùng** ("bỏ US1 revert như ban đầu"). Ba lần
> đo dưới đây là dấu vết tại sao bỏ — giữ lại để không làm lại. Mốc số cuối: eval sau khi revert = đúng
> baseline (global 82,5/89,7; default 79,8/87,8), xem `checks/us2-parent.md`.

Ngày bắt đầu: 2026-12-10. DB hiện hành: schema v2, graph dựng 2026-12-10 (270 bài, 3.355 section).

## T001 — Số nền "TRƯỚC" (chạy trước mọi thay đổi code)

Corpus đã thay so với SC-001 gốc của 002 (thêm 2 bài TreeSearch + 1 trang serving mới → 34 trang eval),
nên số nền được chụp lại trên corpus hiện hành — cổng so sánh "trước/sau" của spec 005 dùng chính bảng này.

| Strategy | Half | Recall heading TB | Recall bài TB (SC-001) | Thấp nhất (bài) | Trang < 30% (bài) |
| --- | --- | --- | --- | --- | --- |
| global @50 | tune | 56,1% | **82,5%** | 16,7% | 1 |
| global @50 | holdout | 55,5% | **89,7%** | 25,0% | 2 |
| default @50 | tune | 56,0% | **79,8%** | 3,2% | 2 |
| default @50 | holdout | 57,1% | **87,8%** | 0,0% | 1 |

(all: recall bài 86,1% — global; báo cáo gốc: `reports/kbgraph-eval-2026-12-10.md`)

**Cổng merge (T011)**: sau khi thêm cột `code`/`front` + weights mới, recall bài TB của từng hàng trong bảng
này **không được thấp hơn** — tụt bất kỳ hàng nào → chỉnh `w_code`/`w_front` đo lại, không merge khi vẫn tụt.

## T010 — Migration thật

**ĐẠT** — backup `kbgraph.db.bak-v2-2026-12-10` → `build --apply` (migrate 2→3→4): 270 bài / 3.355 section /
1.637 cạnh section — **y nguyên** cấu trúc; **vector 0 tính lại, 3.355 dùng lại** (FR-021); structure_hash
không đổi. Kiểm DB: version 4; `fts` 4 cột (như v2); `fts_code` 3 cột với 753 dòng; `parent_id` có ở
1.115/3.355 section.

## T011 — Eval "SAU" — **ĐẠT cổng**

| | global tune | global holdout | default tune | default holdout |
| --- | --- | --- | --- | --- |
| Trước (v2) | 82,5 | 89,7 | 79,8 | 87,8 |
| **Sau (v4)** | **82,5** | **89,7** | **79,8** | **87,8** |

Bằng đúng baseline — vì `fts` chính giữ nguyên và code chỉ là fallback khi không có seed chính.

**Hai lần đo trước đó (ghi lại vì lý do thiết kế)**:
- Lần 1 — code/front **chung cột** trong `fts`: FTS5 tính doc length trên mọi cột → đổi chuẩn hoá điểm cột
  cũ (global tune 82,5 → 82,1); quét 18 cấu hình `w_code`/`w_heading` không cứu được; `w_code=0` vẫn tụt.
- Lần 2 — bảng riêng `fts_code` + gộp RRF **ngang hạng**: code hit đẩy lệch seed (82,5 → 79,7; 9 trang
  đổi). Thử `code_rrf_k` lớn dần: 100.000 cho ra bằng baseline nhưng là hằng số ma thuật.
- **Lần 3 (này)**: `fts_code` là **fallback cuối cùng** (chỉ khi fts + vector rỗng) → bằng baseline theo
  định nghĩa, không hằng số ma thuật; code-only query vẫn tìm được (xem T012).

## T012 — Walkthrough `parent` + code fallback

**ĐẠT** — query thật trên vault (JSON):
- `startswith` (token **chỉ** có trong code) → `status ok`, trả section `vaccine-tang-1-codebase#2.4 read_layer`.
- `read_layer trong vaccine tang 1` → hit `2.4 read_layer` có `parent = {"id": "…#2. Module guardrails",
  "title": "2. Module guardrails"}`; các hit cấp H2 → `parent: {}` (không fabricate).
- `hàm bm25 trọng số cột` → hit `Data model: vac_dw.dim_wms_audit_action` có parent `Data model`.
