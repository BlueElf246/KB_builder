# `check-serving` trên 28 trang (T031) — dẫn chứng cho C19

Chạy ngày 2026-12-08, tham số mặc định, cùng DB và model với `us2-eval-baseline.md`. Kiểm mỗi `[[slug#heading]]` trong
`## Dựa trên` có nằm trong 15 heading truy xuất cho `question` của trang không.

**Tổng: 471 ref, 363 không nằm trong kết quả (77%). 27/28 trang có ít nhất một vi phạm.** Không có ref `ambiguous`,
`unknown_article` hay `unknown_heading`: mọi link `## Dựa trên` đều trỏ tới heading có thật.

| Trang | Ref | Vi phạm |
| --- | --- | --- |
| all-code-is-slop-y-chinh | 11 | 5 |
| auto-loader-options-va-schema-evolution-trong-read-files | 25 | 25 |
| blueprint-dev-tinh-nang-moi | 26 | 17 |
| build-fact-supplier-delivery-leadtime | 23 | 21 |
| de-project-portfolio-nang-tam-senior | 26 | 25 |
| de-source-system-keywords | 21 | 14 |
| fode-chuong-1-ke-chuyen | 23 | 18 |
| kho-khan-ingest-du-lieu-tu-api | 12 | 6 |
| lineage-serv-supplier-leadtime-baseline | 27 | 26 |
| on-tap-module-1-lakeflow-connect | 28 | 26 |
| on-tap-module-2-lakeflow-jobs | 25 | 25 |
| on-tap-module-3-spark-declarative-pipelines | 22 | 21 |
| phan-loai-kenh-dau-tu-va-cach-bat-dau | 13 | 1 |
| sdd-so-voi-thap-niem-tin | 14 | 6 |
| super-hot-stream-agg-vac-shop-daily | 5 | 0 |
| thap-niem-tin-tung-tang | 8 | 4 |
| tong-quan-chung-khoan-nhap-mon | 11 | 4 |
| use-case-ingest-object-storage-copy-into-auto-loader | 26 | 25 |
| use-case-lakeflow-connect-postgresql-free-edition | 26 | 26 |
| vong-lap-constitution-code-verification | 24 | 18 |
| wms-audit-6-luong-nghiep-vu-non-it | 11 | 3 |
| wms-audit-in-lap-lai-nhieu-dong | 9 | 8 |
| wms-audit-root-doc-no-empty | 9 | 8 |
| wms-audit-root-doc-no | 8 | 5 |
| wms-audit-root-doc-vs-subject-doc | 12 | 9 |
| wms-audit-uat-table-report-readiness | 10 | 7 |
| wms-audit-uat-table-vs-spec | 8 | 6 |
| wms-audit-ydc-ycdc | 8 | 4 |

Số ref ở đây (`## Dựa trên`) có thể khác số heading chuẩn trong `eval` (`based_on` ở front matter), ví dụ
`use-case-ingest-object-storage…` có 26 link `## Dựa trên` nhưng 63 dòng `based_on`.

## Hệ quả cho C19

Các trang này được viết trước khi có công cụ, nên vi phạm là dự kiến. Với tham số hiện tại, nếu áp C19 như MỤC TIÊU
thì baseline khởi điểm là **363 vi phạm trên 27 trang**. Trang dẫn hơn 15 heading không thể đạt 0 vi phạm với
`limit` 15; C19 cần nói rõ `limit` dùng khi kiểm, hoặc cho phép gọi truy xuất nhiều lần.
