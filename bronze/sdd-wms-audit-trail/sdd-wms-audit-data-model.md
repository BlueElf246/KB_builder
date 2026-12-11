# Data Model: Audit trail giao dịch Kho Tổng Vaccine

Phase 1 của [plan.md](plan.md). Nguồn: DRD GORIC-3687 v11 §4.1, §4.2, §4.3, §4.4, §4.5; spec FR-001–FR-019.

```mermaid
flowchart LR
  S["lc_stg.lc_audit_log_audit_log<br/>(có sẵn, UTC)"] -->|"ingestedAt [from, to)"| F["vac_dw.fact_wms_audit_log"]
  SEED["60 dòng seed trong notebook"] --> A["vac_dw.dim_wms_audit_action"]
  F --> V["vac_serving.view_wms_audit_trail_report"]
  A -->|"left join flow_code, action_code"| V
  W["lc_dw.dim_warehouse<br/>(có sẵn)"] -->|"left join warehouse_code"| V
```

## Nguồn: `lc_stg.lc_audit_log_audit_log` (chỉ đọc)

Grain 1 dòng / `_id`. Chỉ liệt kê các trường feature dùng.

| Trường | Kiểu | Dùng cho |
| --- | --- | --- |
| `_id` | string | `audit_id` |
| `schemaVersion` | int | Cảnh báo version mới (R10), không lưu |
| `flow`, `action` | string | `flow_code`, `action_code` |
| `rootDoc.no` | string | `root_doc_no` |
| `actor.type`, `actor.id`, `actor.name` | string | `actor_*` |
| `warehouse` | string | `warehouse_code` |
| `trace.seq` | bigint | `trace_seq` |
| `occurredAt` | timestamp (UTC) | `occurred_at` |
| `ingestedAt` | timestamp (UTC) | Lọc cửa sổ, không lưu |

## `vac_dw.fact_wms_audit_log`

- **Grain:** 1 dòng / thao tác.
- **PK:** `audit_id`.
- **Partition:** `occurred_date_vn`.
- **Ghi:** `full_refresh` lần đầu, sau đó `upsert`.

| Cột | Kiểu | Null | Công thức | Ghi chú |
| --- | --- | --- | --- | --- |
| `audit_id` | string | không | `_id` | PK |
| `flow_code` | string | không | `flow` | FK dim action |
| `action_code` | string | không | `action` | FK dim action |
| `root_doc_no` | string | có | `rootDoc.no` | Rỗng khi thao tác trước khi có chứng từ (RISK-03) |
| `actor_type` | string | không | `actor.type` | USER / SYSTEM / JOB |
| `actor_id` | string | không | `actor.id` | Mã NV hoặc `system` |
| `actor_name` | string | có | `actor.name` | Dữ liệu cá nhân |
| `warehouse_code` | string | có | `upper(warehouse)` | FK `lc_dw.dim_warehouse` |
| `occurred_at` | timestamp | không | `from_utc_timestamp(occurredAt,'Asia/Ho_Chi_Minh')` | Giờ VN |
| `occurred_date_vn` | date | không | `to_date(occurred_at)` | Partition |
| `trace_seq` | bigint | không | `trace.seq` | Sắp xếp phụ |
| `primary_checksum` | string | không | `add_checksums(df,'audit_id')` | Kỹ thuật |
| `record_checksum` | string | không | `add_checksums` | Kỹ thuật |
| `etl_date` | timestamp | không | hàm chung | Kỹ thuật |
| `etl_by` | string | không | hàm chung | Kỹ thuật |

Cột "Null = không" theo field bắt buộc của design §5.1.2. DRD không ghi ràng buộc `NOT NULL` cho fact, nên DDL chỉ đặt `NOT NULL` cho `audit_id` và cột checksum. Các cột còn lại được kiểm ở [contract](contracts/fact_wms_audit_log.md).

## `vac_dw.dim_wms_audit_action`

- **Grain:** 1 dòng / luồng × thao tác (60 dòng). (61 thao tác của registry gộp thành 60 cặp (`flow_code`, `action_code`): `INPUT_TEMPERATURE` của `INTERNAL_TRANSFER` có 2 STT REF-01 là 19 và 22; datlm11 chốt 2026-11-26).
- **PK:** (`flow_code`, `action_code`).
- **Ghi:** `upsert`.

| Cột | Kiểu | Ví dụ | Ghi chú |
| --- | --- | --- | --- |
| `flow_code` | string | `PO_RECEIPT` | PK |
| `flow_name` | string | Nhập hàng NCC | Cột "Loại giao dịch" |
| `action_code` | string | `REPRINT_LABEL` | PK; chỉ duy nhất trong một `flow` |
| `action_name` | string | In lại tem QR | Cột "Thao tác" |
| `verb` | string | `PRINT` | 13 giá trị |
| `ref01_stt` | int | 7 | NULL với 3 thao tác bổ sung |
| `is_bu_required` | boolean | true | Thuộc sheet "Audit trail cần show" (R4, Q10) |
| `primary_checksum`, `record_checksum`, `etl_date`, `etl_by` | | | Kỹ thuật |

6 giá trị `flow_code`: `PO_RECEIPT`, `INTERNAL_TRANSFER`, `INTERNAL_TRANSFER_SUBWH`, `OTHER_RECEIPT_ISSUE`, `TRANSFER_DISCREPANCY`, `SUPPLIER_RETURN`.

## `lc_dw.dim_warehouse` (có sẵn, chỉ đọc)

| Cột dùng | Ghi chú |
| --- | --- |
| `warehouse_code` | 8 số = shop 5 + subtype 3; khóa join |
| `warehouse_name` | Hiển thị và lọc |

Không dùng `shop_type`: cột này NULL với 6 Kho tổng vaccine.

## `vac_serving.view_wms_audit_trail_report` (VIEW)

- **Grain:** 1 dòng / `audit_id`.
- **Join:** `F` left join `A` theo (`flow_code`, `action_code`); `F` left join `W` theo `warehouse_code` và `W.warehouse_code <> ''` (UAT có 15 dòng mã rỗng, xem `checks/precheck.md`).

| Cột | Kiểu | Công thức | Cột template |
| --- | --- | --- | --- |
| `audit_id` | string | `F.audit_id` | – |
| `transaction_type` | string | `coalesce(A.flow_name, F.flow_code)` | Loại giao dịch |
| `doc_no` | string | `coalesce(F.root_doc_no, '')` | Số chứng từ |
| `action_name` | string | `coalesce(A.action_name, F.action_code)` | Thao tác |
| `actor` | string | `case when F.actor_type in ('SYSTEM','JOB') then 'system' else concat(F.actor_id,'-',F.actor_name) end` | Người thao tác |
| `action_time` | string | `date_format(F.occurred_at,'yyyy-MM-dd HH:mm:ss')` | Thời gian thao tác |
| `flow_code`, `action_code`, `actor_id`, `warehouse_code` | string | từ F | Lọc |
| `warehouse_name` | string | `W.warehouse_name` | Lọc, hiển thị |
| `occurred_at` | timestamp | `F.occurred_at` | Lọc thời gian, sắp xếp |
| `trace_seq` | bigint | `F.trace_seq` | Sắp xếp |

STT không lưu trong view. Báo cáo tính bằng `row_number() over (order by occurred_at, trace_seq)`.

Lưu ý: `concat` trả NULL khi `actor_name` NULL. DRD không ghi cách xử lý trường hợp này. Plan giữ đúng công thức của DRD và ghi điểm này trong [contract view](contracts/view_wms_audit_trail_report.md) để BA chốt.
