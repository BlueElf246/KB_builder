# US2 — kết quả chạy (2026-11-26)

## T012 — sửa view

- Thêm left join `lc_dw.dim_warehouse W` với điều kiện `W.warehouse_code = F.warehouse_code AND W.warehouse_code <> ''`.
  - Điều kiện `<> ''` cần vì UAT có 15 dòng `warehouse_code` rỗng (xem `precheck.md`); thiếu điều kiện này thì dòng fact có mã kho rỗng bị nhân lên (C10).
- Thêm cột lọc `flow_code`, `action_code`, `actor_id`, `warehouse_code`, `warehouse_name` (FR-015).
- Không dùng `shop_type` (FR-018).

## T013 — chạy tay trên UAT

- **Notebook:** `/Users/datlm11@fpt.com/wms_audit/view_wms_audit_trail_report`, upload lại.
- **Cluster:** `Dev_Compute` (`0206-043420-rayla6nc`).
- **Run ID:** 469682118825807, SUCCESS.
- **Cột view (13):** `audit_id`, `transaction_type`, `doc_no`, `action_name`, `actor`, `action_time`, `flow_code`, `action_code`, `actor_id`, `warehouse_code`, `warehouse_name`, `occurred_at`, `trace_seq`.

| Check | Giá trị | Kỳ vọng | Đạt |
| --- | --- | --- | --- |
| V1 trùng `audit_id` | 0 | 0 | ✅ |
| V2 số dòng view = fact | 18 = 18 | Bằng nhau | ✅ |
| V6 tỷ lệ mã kho không khớp `dim_warehouse` | 0% | Đo (ngưỡng chờ Q6) | ✅ |
| Mã kho NULL hoặc rỗng trong view | 0 | Đo | ℹ️ |
| Lọc kho `57000001` | view 4 = nguồn 4 | Bằng nhau | ✅ |
| Lọc giờ VN 09:00–10:00 ngày 2026-11-25 (UTC 02:00–03:00) | view 4 = nguồn 4 | Bằng nhau | ✅ |
| Lọc thao tác `PO_RECEIPT` / `COMPLETE_COUNT` | view 9 = nguồn 9 | Bằng nhau | ✅ |

**Kho có trong dữ liệu UAT:**

| `warehouse_code` | `warehouse_name` |
| --- | --- |
| 57000001 | KT VAC MN - Kho hàng Nhập |
| 57013001 | HVX13 - Kho hàng Nhập |
| 57051001 | HVX51 - Kho hàng Nhập |
| 57074001 | HVX074 - Kho hàng Nhập |
