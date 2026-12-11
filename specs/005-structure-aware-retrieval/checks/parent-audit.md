# Audit: bài có heading phân cấp & parent_id có thật không (spec 005 US2)

Ngày: 2026-12-11. DB schema v3, 270 bài / 3.355 section.

## Số liệu

| | |
| --- | --- |
| Bài có phân cấp (có H3+, ≥1 section có parent) | **105 / 270** |
| Bài phẳng (toàn H2) | 165 |
| Bài có H3+ nhưng KHÔNG có parent (nghi lỗi) | **0** |
| Section có `parent_id` | 1.115 / 3.355 (33%) |

## Kiểm 1 — parent_id vs chính cấu trúc heading của gold (đối chiếu theo thứ tự)

**0 lệch.** Kể cả bài `rag-retrieval/graphrag-retrievers` có **3 section trùng tên** "Bối cảnh và cách làm" — mỗi cái nằm dưới một H2 khác nhau (Hypothetical Question / Graph-Enhanced Vector / Global Community Summary), DB gán đúng từng cha. (Audit bằng map-theo-tên sẽ báo giả 2 dòng — phải đối chiếu theo thứ tự.)

## Kiểm 2 — bronze (nguồn thô)

| Tình trạng | Số bài |
| --- | --- |
| Bài phân cấp & bronze có heading sâu (H3+) | **102** |
| Bài phân cấp nhưng bronze chỉ H1/H2 | **3** |
| Bài phẳng & bronze phẳng | 107 |
| Bài phẳng nhưng bronze có heading sâu (gold viết nông lại) | 58 |

3 bài "gold phân cấp / bronze phẳng": `ai-coding-agents/sdd-wms-audit-implementation`, `ai-coding-agents/vaccine-dataplatform-constitution`, `rag-retrieval/graphrag-retrievers` → **gold tự tổ chức thành H3** (gộp các silver section lại), không phải copy từ nguồn.

## Kiểm 3 — web URL (mẫu)

| URL nguồn | Heading thật của trang | Gold |
| --- | --- | --- |
| `graphrag.com/reference/graphrag/hypothetical-question-retriever` | các mục **H2** (Required Graph Shape, Context, Description, Usage, …) | `graphrag-retrievers` gộp nhiều trang như vậy thành H2 từng retriever + **H3** "Bối cảnh và cách làm"… → H3 do gold đặt |
| `tuoitre.vn/gia-vang-hom-nay-3-12…` | mục **H2** (Giá vàng thế giới tăng 74 USD…, Giá dầu…, Dòng sự kiện) | `gia-vang-ngay-3-12-2026` phẳng H2 — khớp |
| `file:///…/poc/specs/001-wms-audit-trail/tasks.md`, `…/.specify/memory/constitution.md` | file gốc **đã không còn** trong repo poc (clip cũ) | bronze (snapshot) xác nhận nguồn phẳng H1/H2 |

## Kết luận

- `parent_id` = **cấu trúc heading của chính bài gold**, khớp 100% (0 lệch) — đúng thiết kế, không phải sao
  chép từ bronze/web.
- "Thật" theo nghĩa nào: gold là tầng wiki do người viết — heading cấp của nó là có thật **trong gold**; bronze
  là nguồn thô, không phải khuôn bắt buộc (102 bài khớp nguồn, 3 bài gold tự gộp nhóm, 58 bài gold chọn viết phẳng).
- Bài phẳng (165) nghĩa là **trong gold bài đó không có mục con** — nguồn gốc có thể có heading sâu hơn nhưng
  người viết gold đã chọn cấu trúc phẳng.
