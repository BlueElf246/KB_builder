# Quickstart: chạy tay notebook trên workspace UAT

Chạy tay 3 notebook trên workspace UAT (datlm11, 2026-11-26). **Không** `bundle deploy`: deploy ghi đè thư mục chung `/Shared/bundle_share/...` và job của người khác. Không ghi `prod`. Câu SQL cụ thể nằm trong [contracts/](contracts/).

## Điều kiện trước

1. View nguồn đọc được trên UAT:

   ```sql
   select count(*), min(ingestedAt), max(ingestedAt)
   from frt_uat_dataplatform_catalog.lc_test.lc_audit_log_audit_log;
   ```

2. `lc_dw.dim_warehouse` có 1 dòng / `warehouse_code` (C10):

   ```sql
   select count(*) - count(distinct warehouse_code) from frt_uat_dataplatform_catalog.lc_dw.dim_warehouse;  -- 0
   ```

3. Cluster chạy notebook cài sẵn `shared_udf` (ví dụ cluster của bundle `0401-031647-s2mhprty`; cần kiểm).

## Chạy

1. Upload 3 notebook vào thư mục cá nhân trên UAT, từng file một:

   ```powershell
   databricks workspace import /Users/<email>/wms_audit/dim_wms_audit_action --file transform/gold/wms_audit/dim_wms_audit_action.py --language PYTHON --format SOURCE --overwrite --profile <profile-uat>
   ```

   Làm tương tự với `fact_wms_audit_log` và `view_wms_audit_trail_report`.

2. Mở từng notebook trên UAT, gắn cluster, nhập widget rồi Run all, theo thứ tự:

   | Notebook | Widget |
   | --- | --- |
   | `dim_wms_audit_action` | `tableName=dim_wms_audit_action`, `primaryKey=flow_code,action_code` |
   | `fact_wms_audit_log` | `tableName=fact_wms_audit_log`, `primaryKey=audit_id`, `fromDate=2026-11-01`, `toDate=2026-12-01`, `sourceTable=lc_test.lc_audit_log_audit_log` |
   | `view_wms_audit_trail_report` | `tableName=view_wms_audit_trail_report` |

   Bảng fact và dim tự tạo ở lần chạy đầu bằng DDL trong notebook (R6).

3. Chạy lại `fact_wms_audit_log` cùng widget lần hai, để có kết quả check F6.

## Kiểm tra

| Bước | Check | Kỳ vọng |
| --- | --- | --- |
| 1 | D1–D6 ([dim](contracts/dim_wms_audit_action.md)) | 60 dòng, không trùng, fact không thiếu nhãn |
| 2 | F1–F6 ([fact](contracts/fact_wms_audit_log.md)) | Không trùng, đủ dòng, giờ + 7, chạy lại không đổi |
| 3 | V1–V7 ([view](contracts/view_wms_audit_trail_report.md)) | Đủ dòng, đúng định dạng |
| 4 | Lọc view theo một `doc_no` có trong UAT, so với MongoDB `wms_audit_log` theo `rootDoc.no` | Khớp từng dòng ở 6 cột dữ liệu (SC-004) |
| 5 | Chọn 10 thao tác, so `action_time` với giờ trên màn hình WMS | Bằng nhau (SC-006, RISK-02) |
| 6 | Chạy `unit_test/gold/reconcile_wms_audit_log.py` | In đủ kết quả các check trên |

Snapshot ngày 2026-11-26: UAT mới có `PO_RECEIPT` với `CREATE_DOC` và `COMPLETE_COUNT`, tổng 18 dòng. Bước 4 và 5 chỉ kiểm được 2 thao tác này.

## Nộp kèm merge request

Số dòng dim, fact, view; kết quả F1–F6, D1–D6, V1–V7; bảng so sánh 2 lần chạy (F6).
