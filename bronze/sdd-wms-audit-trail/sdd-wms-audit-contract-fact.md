# Contract: `vac_dw.fact_wms_audit_log`

Bên dùng: view `vac_serving.view_wms_audit_trail_report`. Schema: [data-model.md](../data-model.md#vac_dwfact_wms_audit_log).

## Đầu vào

| Tham số | Kiểu | Ý nghĩa |
| --- | --- | --- |
| `tableName` | string | `fact_wms_audit_log` |
| `primaryKey` | string | `audit_id` |
| `loadType` | string | Có trong config nhưng notebook không dùng; luôn `upsert` (R6) |
| `fromDate`, `toDate` | string `yyyy-MM-dd` | Cửa sổ `ingestedAt [fromDate, toDate)` |
| `sourceTable` | string | Widget riêng của notebook, mặc định `lc_test.lc_audit_log_audit_log`; `load_table` không truyền (R1) |

## Bất biến (kiểm sau mỗi lần chạy)

| # | Check | SQL | Kỳ vọng | Nguồn |
| --- | --- | --- | --- | --- |
| F1 | Không trùng PK | `select count(*) - count(distinct audit_id) from vac_dw.fact_wms_audit_log` | 0 | FR-003, SC-002 |
| F2 | Đủ dòng so với stg trong cửa sổ | `count(*)` stg có `ingestedAt` trong cửa sổ vs `count(*)` fact có `audit_id` thuộc tập `_id` đó | Bằng nhau | FR-001, SC-001 |
| F3 | Giờ VN = UTC + 7 tiếng | `select count(*) from fact f join stg s on f.audit_id = s._id where f.occurred_at <> s.occurredAt + interval 7 hours` | 0 | FR-006 |
| F4 | Cột bắt buộc không NULL | `count(*)` có `flow_code`, `action_code`, `actor_type`, `actor_id`, `occurred_at`, `trace_seq` NULL | 0 | design §5.1.2 |
| F5 | Mã kho viết hoa | `count(*) where warehouse_code <> upper(warehouse_code)` | 0 | FR-005 |
| F6 | Chạy lại không đổi | Chạy lại cùng cửa sổ; so `count(*)` và `sum(hash(record_checksum))` trước / sau | Bằng nhau | FR-008, SC-007 |

## Hành vi lỗi

| Trường hợp | Hành vi |
| --- | --- |
| Trùng `audit_id` trong dữ liệu sắp ghi | `raise`, không ghi (C9) |
| `schemaVersion` khác 1 | In cảnh báo kèm số dòng, vẫn ghi (R10) |
| Cửa sổ rỗng | Không ghi, kết thúc thành công |
