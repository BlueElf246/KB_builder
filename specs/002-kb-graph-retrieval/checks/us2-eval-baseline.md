# Số đo nền `eval` (T030)

Chạy ngày 2026-12-08, model MiniLM, tham số mặc định (`seeds` 5, `depth` 2, `limit` 15, `DEFAULTS` chưa chỉnh,
hub 40, `max_chars` 4.000). Báo cáo đầy đủ: `reports/kbgraph-eval-2026-12-08.md`. Thời gian: 79 s cho 28 trang
(2,82 s/trang).

## Kết quả

| Nhóm | Số trang | Recall trung bình | Thấp nhất |
| --- | --- | --- | --- |
| tất cả | 28 | **31,4%** | 0% |
| tune | 14 | 36,4% | 0% |
| holdout | 14 | 26,4% | 0% |

Đề xuất trong SC-001 (trung bình ≥ 60%, không trang nào < 30%): **chưa đạt**. 16/28 trang dưới 30%.

Ref `based_on` không có trong gold: 6 (1 ở `on-tap-module-1`, 5 ở `on-tap-module-2`), không tính vào mẫu số.

## Trần của recall@15

Nhiều trang serving dẫn nhiều hơn 15 heading, nên recall@15 không thể đạt 100%: trang 63 heading tối đa chỉ đạt
15/63 = 24%. Trần trung bình trên 28 trang = trung bình của `min(1, 15 / số heading chuẩn)` = **80%**. Số heading
chuẩn mỗi trang từ 5 đến 63; 13/28 trang có hơn 15.

## Nguyên nhân bỏ sót (405 heading)

| Nguyên nhân | Số | Tỉ lệ | Nấc tuning (R7) |
| --- | --- | --- | --- |
| `beyond_depth` (có đường tới, nhưng sâu hơn `depth` 2 hoặc bị giới hạn 3 section mỗi bài láng giềng) | 214 | 53% | 2, 6 |
| `ranked_below_limit` (đã duyệt tới nhưng xếp dưới hạng 15) | 124 | 31% | 5 |
| `seed_cap` (khớp câu hỏi nhưng không được chọn làm điểm vào) | 62 | 15% | 1, 2 |
| `no_entry_point` (không khớp và không có đường tới) | 5 | 1% | 1, 3, 4 |

Chỉ **5/405** heading bỏ sót không có đường từ điểm vào ở độ sâu bất kỳ. Graph dựng từ `## Liên kết` và
`## Liên quan` gần như luôn nối được tới đáp án; vấn đề nằm ở độ sâu, giới hạn mở rộng và xếp hạng, không ở dữ liệu
liên kết.

## So sánh hub (chỉ đo, không đổi mặc định)

| | Chặn hub (mặc định) | `include_hubs=True` |
| --- | --- | --- |
| Recall trung bình | 31,4% | 30,4% |
| tune / holdout | 36,4% / 26,4% | 34,4% / 26,4% |
| Bỏ sót: no_entry_point / seed_cap / beyond_depth / ranked_below_limit | 5 / 62 / 214 / 124 | 0 / 61 / 199 / 148 |

Đi qua hub nối được thêm 5 heading và giảm `beyond_depth` 15, nhưng 24 heading bị đẩy xuống dưới hạng 15. Chỉ 1 trang
đổi recall (`all-code-is-slop-y-chinh`: 54,5% → 27,3%). Kết quả này ủng hộ việc giữ chặn hub.

## Từng trang

| Trang | Nửa | Recall | Heading chuẩn |
| --- | --- | --- | --- |
| all-code-is-slop-y-chinh | tune | 54,5% | 11 |
| auto-loader-options-va-schema-evolution-trong-read-files | holdout | 0,0% | 25 |
| blueprint-dev-tinh-nang-moi | tune | 34,6% | 26 |
| build-fact-supplier-delivery-leadtime | holdout | 8,7% | 23 |
| de-project-portfolio-nang-tam-senior | tune | 3,8% | 26 |
| de-source-system-keywords | holdout | 33,3% | 21 |
| fode-chuong-1-ke-chuyen | tune | 22,7% | 22 |
| kho-khan-ingest-du-lieu-tu-api | holdout | 50,0% | 12 |
| lineage-serv-supplier-leadtime-baseline | tune | 3,7% | 27 |
| on-tap-module-1-lakeflow-connect | holdout | 7,1% | 28 |
| on-tap-module-2-lakeflow-jobs | tune | 0,0% | 25 |
| on-tap-module-3-spark-declarative-pipelines | holdout | 3,2% | 31 |
| phan-loai-kenh-dau-tu-va-cach-bat-dau | tune | 92,3% | 13 |
| sdd-so-voi-thap-niem-tin | holdout | 57,1% | 14 |
| super-hot-stream-agg-vac-shop-daily | tune | 100,0% | 5 |
| thap-niem-tin-tung-tang | holdout | 50,0% | 8 |
| tong-quan-chung-khoan-nhap-mon | tune | 63,6% | 11 |
| use-case-ingest-object-storage-copy-into-auto-loader | holdout | 6,3% | 63 |
| use-case-lakeflow-connect-postgresql-free-edition | tune | 0,0% | 26 |
| vong-lap-constitution-code-verification | holdout | 25,0% | 24 |
| wms-audit-6-luong-nghiep-vu-non-it | tune | 72,7% | 11 |
| wms-audit-in-lap-lai-nhieu-dong | holdout | 11,1% | 9 |
| wms-audit-root-doc-no-empty | tune | 11,1% | 9 |
| wms-audit-root-doc-no | holdout | 37,5% | 8 |
| wms-audit-root-doc-vs-subject-doc | tune | 25,0% | 12 |
| wms-audit-uat-table-report-readiness | holdout | 30,0% | 10 |
| wms-audit-uat-table-vs-spec | tune | 25,0% | 8 |
| wms-audit-ydc-ycdc | holdout | 50,0% | 8 |

Trang hỏi rộng, dẫn ít heading (đầu tư, tháp niềm tin, WMS 6 luồng) đạt cao. Trang ôn tập và use case dẫn 25–63
heading trải nhiều bài `databricks-docs` thấp nhất.
