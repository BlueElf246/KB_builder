# US1 trên vault thật (T013)

Đo ngày 2026-12-07, Python 3.12.3 trong WSL, đọc vault qua `/mnt/c`. Chỉ đọc: dựng graph trong bộ nhớ
(`graph.build`, tương đương `kb_graph.py stats --from-gold --hash`), không ghi file `.db`.

## Số đếm so với bảng "Bối cảnh" của spec

| Số đo | Spec | Đo được | Khớp |
| --- | --- | --- | --- |
| Bài gold | 251 | 251 | ✅ |
| Section nội dung | 3.208 | 3.208 | ✅ |
| Cạnh section có kiểu | 1.523 | 1.523 | ✅ |
| Cạnh bài ↔ bài | 950 | 950 | ✅ |
| Cạnh bị bỏ | — | **0** | mọi đầu mút và tên quan hệ đều hợp lệ |
| Bài không đọc được | — | 0 | |

Cạnh section theo quan hệ: DETAILS 1.088, USES 79, CONTRASTS_WITH 68, APPLIES_RULE 57, PREREQUISITE_OF 46,
CONSUMES 43, EXAMPLE_OF 32, EXPLAINS 27, TRANSFORMS 27, VERIFIES 27, RECORDS_CHANGE_OF 12, DEFINES_SCHEMA_OF 11,
SCHEDULES 6 (khớp R1).

## Hub

Ngưỡng mặc định: bậc > 40. Hub tìm thấy: **`de-learning-resources/databricks-de-associate-doc-links`** (bậc 190,
190 cạnh bị đánh dấu hub), đúng bài R1 đã nêu. Bậc cao kế tiếp là 19 (`dbx-what-is-delta-lake-in-databricks`,
`dbx-what-is-auto-loader`), 17, 16, nên ngưỡng 40 tách hub rõ ràng.

## Bài không có cạnh bài ↔ bài (tính cả hub)

3 bài: `data-science-use-cases/rut-insight-tu-du-lieu`, `openweathermap-api/owm-one-call-api-4-0`,
`project1-youtube-restaurant/lakebase-endpoint-disabled`. Con số 24 trong R1 là khi bỏ hub; con số 3 ở đây khớp
với đo "có hub" trong R1.

## Mô tả silver và id trùng

- Section không có mô tả silver (không có trích dẫn `^[...]`, không có hàng silver, hoặc mô tả `TODO`): 140/3.208.
  Những section này chỉ được tìm bằng tên heading và tên bài.
- Heading trùng tên trong cùng một bài: 0 (cơ chế `~2` không dùng tới trên vault hiện tại).

## Tất định và không ghi nguồn

- `structure_hash` hai lần dựng: `755da138cb81ee7d95889a24a16a3319f11d03a8` = `755da138cb81ee7d95889a24a16a3319f11d03a8` (SC-003 ✅).
- sha1 trước và sau toàn bộ lần chạy (gồm cả đọc nội dung 3.208 section):

| Thư mục | Số file | sha1 trước = sau |
| --- | --- | --- |
| `bronze/` | 376 | ✅ `3004511d…` |
| `silver/` | 488 | ✅ `bc063bdc…` |
| `gold/` | 263 | ✅ `146fb77d…` |
| `serving/` | 29 | ✅ `3bb4ca6c…` |

SC-006 ✅.

## Thời gian (SC-002: dựng cấu trúc < 10 giây)

| Bước | Thời gian |
| --- | --- |
| `gold.read` 251 bài | 3,39 s |
| `silver.read` 245 file | 4,99 s |
| `graph.build` lần 1 | **9,59 s** |
| `graph.build` lần 2 | 8,20 s |
| đọc nội dung 3.208 section (`section_text`, không cache) | 47,04 s, 0 lỗi |

`graph.build` đạt nhưng **sát ngưỡng 10 giây**; phần lớn thời gian là I/O qua `/mnt/c` (đọc silver chiếm ~5 s).
Nếu vault lớn thêm thì sẽ vượt. Bước đọc nội dung khi truy vấn chỉ đọc ≤ `limit` heading; sau đo này đã thêm
cache theo (bài, mtime) để không đọc lại cùng một bài nhiều lần trong một truy vấn.

## Phân bố độ dài heading (ký tự, gồm heading con)

| Trung vị | p90 | p99 | Lớn nhất | > 4.000 | > 8.000 |
| --- | --- | --- | --- | --- | --- |
| 972 | 3.316 | 11.320 | 56.828 | 233 (7,3%) | 68 (2,1%) |

Với `max_chars` mặc định 4.000, khoảng 7% heading sẽ bị cắt (có cờ `truncated`).

## Quyết định của người dùng (T014, 2026-12-08)

Giữ mặc định: ngưỡng hub 40, `max_chars` 4.000, chấp nhận thời gian dựng hiện tại. Cả hai tham số sẽ được chỉnh
trong vòng tuning (research R7, nấc 6 cho hub) khi có số đo `eval` trên dữ liệu thật.

## Câu hỏi đã đặt ra (T014)

1. Ngưỡng hub 40: giữ? (khoảng cách 190 ↔ 19 cho thấy 40 an toàn.)
2. `max_chars` 4.000: giữ (7% bị cắt, kết quả 15 heading tối đa ~60.000 ký tự), hay hạ / nâng?
3. `graph.build` 9,6 s sát ngưỡng SC-002: chấp nhận, hay cần dựng tăng dần theo bài đổi?
