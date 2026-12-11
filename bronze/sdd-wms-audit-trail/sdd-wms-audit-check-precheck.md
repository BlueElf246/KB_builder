# T002 — Kiểm điều kiện trước trên UAT

- **Ngày:** 2026-11-26
- **Người chạy:** datlm11, qua Claude
- **Workspace:** UAT `adb-1561963850706808` (profile `datlm11`)
- **Warehouse:** `3b9aa14f9a51b940` (Serverless Starter Warehouse)
- **Cách chạy:** chỉ đọc (SELECT / DESCRIBE / SHOW); không ghi gì

## Kết quả

| # | Check | Kết quả | Đạt? |
| --- | --- | --- | --- |
| 1 | View nguồn `lc_test.lc_audit_log_audit_log` đọc được | 18 dòng; trùng `_id`: 0. `ingestedAt` từ 2026-11-25 01:12:45 đến 2026-11-25 09:02:30; `occurredAt` nhỏ nhất 2026-11-25 01:12:41 | ✅ |
| 1b | Schema nguồn | 20 cột, khớp DRD v10. Fact cần các trường `_id`, `flow`, `action`, `rootDoc.no`, `actor.*`, `warehouse`, `occurredAt`, `ingestedAt`, `trace.seq`, `schemaVersion`: đều có | ✅ |
| 2 | `lc_dw.dim_warehouse` không trùng `warehouse_code` (C10) | 30.498 dòng. Trùng 15: **chỉ ở `warehouse_code` rỗng** (`''`), gồm 15 kho `L80`, `L2001`…`L2014`. Mã khác đều duy nhất | ⚠️ |
| 3 | Múi giờ phiên của SQL warehouse | `Etc/UTC` | ℹ️ |
| 4 | Bảng đích đã có trên UAT? | **Đã có**, đều 0 dòng: `vac_dw.fact_wms_audit_log`, `vac_dw.dim_wms_audit_action`, `vac_serving.view_wms_audit_trail_report` | ⚠️ |

## Chi tiết các điểm ⚠️

**Check 2: mã kho rỗng bị trùng.**
- Nếu fact có `warehouse_code = ''` thì left join ở US2 (T012) sẽ nhân dòng lên 15 lần, và check V1, V2 sai.
- Đề xuất: điều kiện join thêm `W.warehouse_code <> ''`.

**Check 4: bảng tạo từ bản nháp cũ.**
- Fact được tạo ngày 2026-11-13, owner `datlm11@fpt.com`, comment "GORIC-3861…". Có **37 cột theo schema cũ** (`subject_*`, `change_*`, `reason`, `origin_*`, `data_json`, `barcode_count`, `ingested_at`…).
- Schema dim cũ giống schema mới (11 cột).
- Vì vậy notebook fact mới (`CREATE TABLE IF NOT EXISTS`) sẽ **không** tạo lại bảng.
  - `upsert` vẫn chạy được: MERGE chỉ ghi các cột có trong nguồn, các cột thừa để NULL.
  - Nhưng bảng không đúng data-model, vẫn giữ comment cũ, và khai báo PK theo DDL mới không được áp dụng.
- Đề xuất: xóa bảng fact cũ (0 dòng) rồi để notebook tạo lại. Việc này cần datlm11 duyệt. Dim cũ có thể giữ.

## Xử lý sau precheck

| Thời điểm | Lệnh | Người duyệt | Kết quả |
| --- | --- | --- | --- |
| 2026-11-26 | `select count(*)` trên `vac_dw.fact_wms_audit_log`, rồi `DROP TABLE frt_uat_dataplatform_catalog.vac_dw.fact_wms_audit_log` | datlm11 ("Xóa, tạo lại") | Trước khi xóa: 0 dòng. Sau khi xóa: `vac_dw` chỉ còn `dim_wms_audit_action`. Notebook fact sẽ tạo lại bảng theo data-model ở lần chạy đầu (T011) |
