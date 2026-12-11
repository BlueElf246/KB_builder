# Contract: `vac_serving.view_wms_audit_trail_report`

Bên dùng: báo cáo / dashboard "Audit trail Kho Tổng Vaccine" (QA). Schema: [data-model.md](../data-model.md#vac_servingview_wms_audit_trail_report).

## Cột cho người dùng (template Excel 7 cột)

Thứ tự cột hiển thị: STT (báo cáo tự tính), `transaction_type`, `doc_no`, `action_name`, `actor`, `action_time`. "Diễn giải cho ISC" không phải dữ liệu.

Thứ tự dòng: `order by occurred_at, trace_seq`.

## Bất biến

| # | Check | SQL | Kỳ vọng | Nguồn |
| --- | --- | --- | --- | --- |
| V1 | 1 dòng / `audit_id` | `count(*) - count(distinct audit_id)` | 0 | FR-013, SC-002 |
| V2 | Không mất dòng khi join | `count(*)` view = `count(*)` fact | Bằng nhau | FR-017 |
| V3 | Không có nhãn trống | `count(*) where transaction_type is null or action_name is null` | 0 | FR-014, US3 |
| V4 | Định dạng giờ | `count(*) where action_time not rlike '^\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}:\\d{2}$'` | 0 | FR-014 |
| V5 | `system` cho SYSTEM/JOB | `count(*) where actor_type in ('SYSTEM','JOB') and actor <> 'system'` (join fact) | 0 | FR-014 |
| V6 | Tỷ lệ kho không khớp | `avg(case when warehouse_code is not null and warehouse_name is null then 1 else 0 end)` | Đo và báo cáo; ngưỡng Q6 | SC-005 |
| V7 | `actor` NULL khi thiếu tên | `count(*) where actor is null` | Đo; nếu > 0, BA chốt cách hiển thị | data-model lưu ý |

## Ví dụ nghiệm thu (spec US1)

| transaction_type | doc_no | action_name | actor | action_time |
| --- | --- | --- | --- | --- |
| Nhập hàng NCC | 12345 | In lại tem QR | 345-Lê Nguyễn Thanh Trúc | 2026-12-01 10:00:00 |

Dòng này lấy từ bản ghi stg có `occurredAt = 2026-12-01T03:00:00.123Z`.
