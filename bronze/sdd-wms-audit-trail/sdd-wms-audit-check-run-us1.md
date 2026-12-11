# US1 — kết quả chạy

## T010 — `bundle validate -t uat`

- **Ngày:** 2026-11-26
- **Profile:** `datlm11`
- **Lệnh:** `databricks bundle validate -t uat --profile datlm11`. Lệnh chỉ kiểm cấu hình, không deploy.
- **Kết quả:** đạt, 1 cảnh báo.
  - Cảnh báo: thư mục `/Workspace/Shared/bundle_share/.bundle/vaccine_dataplatform` cho mọi user ghi được. Cảnh báo này đã có từ trước, không do feature này tạo ra.
  - Job mới `VAC_WAREHOUSE_WMS_AUDIT` không gây lỗi.

## T005 — upload notebook

- **Thư mục:** `/Users/datlm11@fpt.com/wms_audit/` trên UAT.
- **Notebook:** `dim_wms_audit_action`, `fact_wms_audit_log`, `view_wms_audit_trail_report`.
- **Lệnh:** `databricks workspace import --format SOURCE --language PYTHON --overwrite --profile datlm11`.
- Không đụng tới `/Shared/bundle_share/`.

## T011 — chạy tay trên UAT (2026-11-26)

**Cluster:** `Dev_Compute` (`0206-043420-rayla6nc`, USER_ISOLATION, có `shared-udf`).
- Không dùng cluster của bundle `0401-031647-s2mhprty`: cluster này là SINGLE_USER, gán cho `uat-push-data`.

**Cách chạy:** mỗi notebook một lần chạy tạm bằng `databricks jobs submit`, không tạo job.

| # | Notebook | Widget | Run ID | Kết quả |
| --- | --- | --- | --- | --- |
| 1 | dim | `tableName=dim_wms_audit_action`, `primaryKey=flow_code,action_code` | 555746976933580 | SUCCESS |
| 2 | fact | `fromDate=2026-11-01`, `toDate=2026-12-01`, `sourceTable=lc_test.lc_audit_log_audit_log` | 422649721451092 | **FAILED** |
| 3 | fact (sau khi sửa) | như trên | 1114515137713353 | SUCCESS |
| 4 | view | `tableName=view_wms_audit_trail_report` | 782053890212870 | SUCCESS |
| 5 | fact lần 2 (F6) | như trên | 1069767365538514 | SUCCESS |

**Lỗi ở lần chạy 2:** `TypeError: 'str' object is not callable`.
- Nguyên nhân: biến `to_date` (lấy từ widget `toDate`) trùng tên hàm `to_date` của Spark.
- Đã sửa: đổi tên biến thành `window_from` / `window_to`, upload lại.
- Bảng fact được tạo ở lần chạy 2 (DDL chạy trước chỗ lỗi), còn rỗng.

### Kết quả check (sau lần chạy 3–4)

| Check | Giá trị | Kỳ vọng | Đạt |
| --- | --- | --- | --- |
| F1 trùng `audit_id` | 0 (18 dòng / 18 khóa) | 0 | ✅ |
| F2 đủ dòng | stg trong cửa sổ 18, fact khớp 18 | Bằng nhau | ✅ |
| F3 giờ VN = UTC + 7 | 0 dòng lệch | 0 | ✅ |
| F4 cột bắt buộc NULL | 0 | 0 | ✅ |
| F5 mã kho viết hoa | 0 dòng sai | 0 | ✅ |
| F6 chạy lại không đổi | Lần 1 và lần 2: 18 dòng, `sum(hash(record_checksum)) = 13842417428`, `max(etl_date)` không đổi | Bằng nhau | ✅ |
| D1 trùng khóa dim | 0 | 0 | ✅ |
| D2 số dòng dim | 60 | 60 | ✅ |
| D3 số luồng | 6 | 6 | ✅ |
| D4 nhãn NULL | 0 | 0 | ✅ |
| D5 `ref01_stt` NULL | 3 | 3 | ✅ |
| D6 cặp trong fact thiếu ở dim | 0 | 0 | ✅ |
| V1 trùng `audit_id` | 0 | 0 | ✅ |
| V2 số dòng view = fact | 18 = 18 | Bằng nhau | ✅ |
| V3 nhãn trống | 0 | 0 | ✅ |
| V4 sai định dạng giờ | 0 | 0 | ✅ |
| V5 SYSTEM/JOB không hiện `system` | 0 (dữ liệu chưa có SYSTEM/JOB) | 0 | ✅ (chưa có dữ liệu kiểm) |
| V7 `actor` NULL | 0 | Đo | ℹ️ |

### Schema sau khi tạo lại

- **Fact:** 15 cột đúng data-model; có `PRIMARY KEY (audit_id)`; partition `occurred_date_vn`.
- **Dim:** dùng bảng cũ, tạo ngày 2026-11-13, cùng 11 cột với data-model, nhưng **không có ràng buộc PRIMARY KEY**, vì `CREATE TABLE IF NOT EXISTS` bỏ qua bảng đã có. Khóa vẫn được kiểm bằng code (C9). Muốn có PK khai báo thì xóa bảng dim rồi chạy lại notebook.

### Mẫu báo cáo (6 dòng đầu, sắp theo `occurred_at`, `trace_seq`)

| Loại giao dịch | Số chứng từ | Thao tác | Người thao tác | Thời gian thao tác |
| --- | --- | --- | --- | --- |
| Nhập hàng NCC | N0025251126001 | Tạo chứng từ | 54090-Nguyễn Ngọc Yến Nhi | 2026-11-25 08:12:41 |
| Nhập hàng NCC | N0025251126001 | Hoàn tất kiểm đếm | 54090-Nguyễn Ngọc Yến Nhi | 2026-11-25 08:53:25 |
| Nhập hàng NCC | N0025251126005 | Tạo chứng từ | 01649-Thái Hoàng Yến | 2026-11-25 09:25:14 |
| Nhập hàng NCC | N0025251126005 | Hoàn tất kiểm đếm | 01649-Thái Hoàng Yến | 2026-11-25 09:27:53 |
| Nhập hàng NCC | N1915251126001 | Tạo chứng từ | 69841-Nguyễn Thị Bích Ngọc | 2026-11-25 09:41:25 |
| Nhập hàng NCC | N1915251126001 | Hoàn tất kiểm đếm | 69841-Nguyễn Thị Bích Ngọc | 2026-11-25 09:45:53 |

### Chưa kiểm

- **SC-004:** đối chiếu từng dòng với MongoDB theo `rootDoc.no`. Cần quyền đọc MongoDB, chưa có.
- **SC-006:** so `action_time` với giờ thao tác hiển thị trên WMS. Cần người xem màn hình WMS.
