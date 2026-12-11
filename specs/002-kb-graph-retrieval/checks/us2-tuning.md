# Tuning (T033, T036, T037)

Chạy ngày 2026-12-08 theo research R7, chi tiết từng lần thử: `reports/kbgraph-tuning-2026-12-08.md`.
Thước đo: recall chuẩn hoá (SC-001 đã chốt), nửa `tune` 14 trang, `limit` 15, model MiniLM.

## Làm gì

Một script thử lần lượt từng tham số của nấc 1, 2, 5, 6 (15 tham số, 37 giá trị ở mỗi lượt). Mỗi lần chỉ đổi một
tham số; giữ khi recall `tune` tăng ≥ 0,5 điểm và không trang nào giảm > 10 điểm. Lượt 2 lặp lại từ đầu với tham số
đã giữ. Dừng ở lượt 2 khi các nấc 6, 2, 1, 5 lặp lại đều không cải thiện (quy tắc dừng R7).

Nấc 3 (thêm thân bài vào chuỗi nhúng) và nấc 4 (đổi model) **chưa chạy**: cần dựng lại 3.208 vector (~4 phút) và nấc
4 cần người dùng cho phép tải model.

## Kết quả

| | Nền | Sau tuning |
| --- | --- | --- |
| Tham số giữ | — | `max_seeds_per_article` 2 → 3, `blend_ppr` 0,7 → 0,3 |
| tune, recall chuẩn hoá TB | 39,4% (7 trang < 30%) | **41,8%** (7 trang < 30%) |
| holdout, recall chuẩn hoá TB | — | **29,6%** (5 trang < 30%), đo sau lượt 1 |
| SC-001 (≥ 60%, không trang < 30%) | không đạt | **không đạt** |

## `eval` đầy đủ với `DEFAULTS` mới (T037, 2026-12-08 10:34)

`reports/kbgraph-eval-2026-12-08.md` (ghi đè báo cáo nền cùng ngày; số nền ở `us2-eval-baseline.md`). 261/261 test
qua với `DEFAULTS` mới.

| Nhóm | recall chuẩn hoá TB | trang < 30% | recall@15 nền → mới |
| --- | --- | --- | --- |
| tất cả | 35,7% | 12 | 31,4% → 31,6% |
| tune | 41,8% | 7 | 36,4% → 38,1% |
| holdout | 29,6% | 5 | 26,4% → **25,1%** |

Bỏ sót: `no_entry_point` 5, `seed_cap` 64, `beyond_depth` 216, `ranked_below_limit` 117 (nền: 5 / 62 / 214 / 124).

**Holdout giảm nhẹ** trong khi tune tăng: phần cải thiện từ hai tham số giữ lại có thể chỉ là khớp với nửa tune, không
phải cải thiện thật. Thay đổi nhỏ (≤ 2 điểm), nằm trong mức dao động của mẫu 14 trang.

## Phát hiện

1. **Mở rộng và xếp hạng đánh đổi nhau.** `neighbor_sections` 3 → 10: `beyond_depth` 89 → 47 nhưng
   `ranked_below_limit` 45 → 108. Heading đúng được duyệt tới nhưng không vào top 15. Tổng bỏ sót gần như không đổi.
2. **Trọng số PPR không có tác dụng** khi điểm cuối do RRF quyết định (`blend_ppr` 0,3); `ppr_restart`, 3 trọng số
   cạnh: 0 thay đổi trên 12 lần thử.
3. **Tham số FTS gần như không có tác dụng** (`min_fts`, trọng số cột): điểm vào chủ yếu do vector.
4. Chỉ **5/405** heading bỏ sót không có đường tới trong graph (số đo nền). Liên kết gold đủ; điểm nghẽn là **xếp hạng**
   trong tập ứng viên, mà tín hiệu xếp hạng hiện chỉ là tiêu đề + mô tả silver (không có thân bài).

## Hướng tiếp theo (cần người dùng quyết)

- **Nấc 3**: nhúng thêm 200–500 ký tự đầu thân bài cho mỗi section → xếp hạng có nhiều tín hiệu hơn. Chi phí: dựng lại
  vector ~4 phút, file `.db` lớn hơn chút. Không cần tải gì.
- **Nấc 4**: model lớn hơn (`paraphrase-multilingual-mpnet-base-v2` khoảng 1 GB, `multilingual-e5-large` khoảng 2,2 GB).
  Cần cho phép tải; nhúng chậm hơn MiniLM nhiều lần.
- Xem lại cách đo: trang ôn tập/use case dẫn 25–63 heading trải nhiều bài là câu hỏi tổng hợp rộng; một lần truy xuất
  15 heading không phải cách gom phù hợp cho loại này (có thể gọi nhiều lần theo từng ý).

## Thời gian truy vấn sau thay đổi (SC-002)

0,6–0,8 s mỗi truy vấn trong cùng tiến trình (đo 2026-12-08, `checks/us2-query.md` đo trước là 2,2–3,3 s): **đạt**.
