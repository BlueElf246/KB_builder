# Baseline eval: một lần ingest + compile thật (2026-12-11)

Mục đích: đo thời gian compile hiện tại để làm mốc cho SC-001 của `specs/007-fast-compile/spec.md`.

## Dữ liệu

- URL: https://martinfowler.com/articles/data-monolith-to-mesh.html
- Bronze: `bronze/How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh.md` (324 dòng, 6639 từ, 13 ảnh)
- doc_id: `how-to-move-beyond-a-monolithic-data-lake-to-a-distributed-data-mesh`
- Topic: `data-engineering-fundamentals`; bài gold: `gold/data-engineering-fundamentals/data-mesh.md` (23 section, `sources: #s0-s22`)
- Phạm vi đo: **một tài liệu mới**. Đợt compile cũng còn `DeepWiki TreeSearch — Overview.md` (CHANGED) và một bronze rỗng — **không** nằm trong lượt đo này.

## Thởi gian

| Mốc | Thởi gian |
| --- | --- |
| Ingest (clip + tải 13 ảnh) | 29,7 s |
| **Compile: `pending` → `graph build`** | **441,9 s (~7,4 phút)** |
| Trong đó phần tất định (đo riêng trước đó) | ~7 s (pending 0,6 · changed 1,4 · bookkeep 0,8 · audit 2,4 · verify 0,7/bài · graph 1,3) |
| → phần đọc/viết của phiên | ~435 s |

Thởi gian compile đo bằng wall-clock từ lúc gọi `kb_pending` tới lúc `kb_graph_build(apply=true)` xong, kể cả thởi gian
đọc file, viết mô tả, viết bài gold, đọc verify và sửa.

## Cổẩn chất lượng (đều đạt)

- `kb_audit --baseline --changed [...]` → `new_violations: []` (C4 bronze rỗng là baseline cũ).
- `verify_gold --article data-engineering-fundamentals/data-mesh` → `status: pass` (sau một vòng sửa: thêm Figure 10/11/12 và "DevOps").
- Bronze sha1 giữ nguyên: `46eac20092a4…` (C1).
- `bookkeep` điền đủ 23 ô `gold` + 1 dòng `_index.md`.

## Kết luận cho spec

- Một tài liệu mới 23 section tốn ~7,4 phút; phần Python chỉ ~7 s. Muốn về ≤120 s phải cắt phần đọc/viết.
- Chi phí lớn nhất là **viết bài gold** (đọc 324 dòng bronze, viết ~250 dòng gold) và **điền 23 mô tả**; verify chỉ mất ~1 vòng sửa nhỏ.
- Đây là mốc để đo SC-001: cùng quy trình đo, cùng độ lớn tải (20–25 section, ~6–7 nghìn từ), mục tiêu ≤120 s và giữ nguyên các cổẩn trên.
