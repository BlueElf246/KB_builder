# Plan: structure-aware retrieval (005)

**Nguyên tắc kế thừa từ 002**: tool chỉ đọc, tất định, không mạng; param mới vào `DEFAULTS` + `PARAM_RANGES`;
đổi hành vi retrieval phải đo eval (SC-001 không tụt); schema migrate có test.

## Kiến trúc

```
BUILD (một lần, tất định):
  gold (kblib.gold.read) ──cites ^[doc_id#sN]──► silver row (content types, lines)
       │                                          │
       ▼                                          ▼
  bronze section text ──tách theo loại──► {code, front, body}   (hàm thuần tầng 1)
       │
       ▼
  SectionNode += parent_id, types            (cây trong bài theo cấp heading)
       ▼
  store.save_graph: FTS v3 (heading, description, article_title, code, front)  — schema migrate 2→3

QUERY (kb_retrieve — chữ ký không đổi, thêm param):
  fts_query(..., w_code=…, w_front=…) ──bm25 cột trọng số──► điểm vào (như cũ, chất hơn)
  Result.hit += parent {id, title}                          (metadata, không tốn slot)
```

## Data model (US2)

| Thay đổi | Chi tiết |
| --- | --- |
| `sections` | + `parent_id TEXT DEFAULT ''` — section cha trực tiếp theo cấp heading |
| `meta.version` | `3` — migrate v2→v3 chỉ ALTER thêm `parent_id` (fts v2 đã 4 cột, không đụng); hạ 4→3 = DROP `fts_code` (bỏ US1) |
| `SectionNode` | + `parent_id: str = ""` |
| `Hit` | + `parent: dict` (`{"id","title"}` hoặc `{}`) — metadata, không tốn slot |

Cha tính bằng **stack cấp heading** khi build (`content_headings` bỏ H1): H2 không cha; H3 cha là H2 gần
nhất; H4 cha là H3 gần nhất. `Hit.parent` điền ở cả hai nhánh tạo hit (`retrieve` + `_retrieve_global`).

## Nguồn & mapping (research — đã kiểm code)

- `kblib.gold.read` trả `GoldArticle` với `h.cites` = `[(doc_id, sN)]` — mapping gold section → silver row có sẵn
  (graph.py dòng 237–246 đã thu `cites` vào node; spec 005 chỉ cần **dùng thêm**).
- Silver file: bảng section có cột `content` (vd `prose, code:text`) và `lines` (L137-153) — đọc bằng
  parser silver riêng (mới, hàm thuần) — `kblib` hiện **chưa đọc silver**.
- FTS populate: `store.save_graph` chèn `fts(id, heading, description, article_title)` — thêm 2 cột tại đây;
  query: `textindex.fts_query` + trọng số qua `bm25(fts, w1..wn)` (store.fts_search đã nhận `w_heading/…`).
- Cha của heading: cấp heading trong gold (H2 > H3 > H4) — stack khi build, gán `parent_id`.

## Tham số mới (đề xuất khởi điểm, chỉnh bằng eval)

| Param | Khởi điểm | Ranges |
| --- | --- | --- |
| `w_code` | 3.0 | (0.0, 100.0) |
| `w_front` | 1.0 | (0.0, 100.0) |

(Lý do khởi điểm: khớp cột `code` với `w_heading` — tên hàm/biến nằm trong code là tín hiệu mạnh;
front matter hiếm trúng nên trọng số thấp.)

## Phân tầng cho Pha 4

| Tầng | Nội dung | Kiểm |
| --- | --- | --- |
| 1. Codebase | (a) `kblib/silverread.py`: đọc bảng section silver (content, lines) — thuần; (b) `kblib/splitsect.py` (tên dự kiến): bronze lines + content types → {code, front, body} — thuần; (c) build: parent_id theo cấp heading + types; (d) store v3 + migration; (e) retrieve: fts thêm cột + weights, hit thêm `parent` | unit test fixture (silver mẫu + bronze mẫu): tách đúng loại, cha đúng cấp, migration v2→v3, fallback khi thiếu silver row, tất định |
| 2. Lint | scanning tĩnh kbgraph hiện có phủ module mới (không mạng, không parse heading tự chế — C5) | `test_kbgraph_static` pass, baseline không tăng |
| 3. Verification | eval trước/sau (tune + holdout, `--limit 50`, global + default) — **SC-001 không tụt**; query walkthrough hiển thị `parent`; migration thật trên DB hiện hành (backup trước) | `checks/us1-structure.md` có số trước/sau từng bảng |

## Rủi ro & biện pháp

| Rủi ro | Biện pháp |
| --- | --- |
| Cột mới làm trôi kết quả hiện tại | eval là cổng nghiệm thu; `w_code`/`w_front` chỉnh bằng eval (R7), không cảm tính |
| Silver thiếu/section không map được | fallback: loại trống, văn bản vẫn nằm trong cột hiện có — không mất nội dung |
| Migration hỏng DB | migration trong transaction + backup DB trước khi chạy thật (tầng 3) |

## Checklist chất lượng (cho Pha 5)

- [ ] Spec có EARS + out of scope, đã duyệt (Pha 1) ✔ 2026-12-10
- [ ] Plan + checklist đã duyệt (Pha 2)
- [ ] Tasks nguyên tử + analyze (Pha 3)
- [ ] Tầng 1: unit test (tách loại, cha, migration, fallback, tất định)
- [ ] Tầng 2: `test_kbgraph_static` pass
- [ ] Tầng 3: eval trước/sau SC-001 không tụt + walkthrough `parent` + migration thật
- [ ] Docs: spec 002 contracts cập nhật (store v3, retrieve params), quickstart
