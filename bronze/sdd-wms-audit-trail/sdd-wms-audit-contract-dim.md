# Contract: `vac_dw.dim_wms_audit_action`

Bên dùng: view `vac_serving.view_wms_audit_trail_report`. Schema: [data-model.md](../data-model.md#vac_dwdim_wms_audit_action).

## Bất biến

| # | Check | SQL | Kỳ vọng | Nguồn |
| --- | --- | --- | --- | --- |
| D1 | Không trùng PK | `select count(*) - count(distinct flow_code, action_code) from vac_dw.dim_wms_audit_action` | 0 | FR-012, C10 |
| D2 | Đủ 60 dòng | `count(*)` | 60 | SC-003 |
| D3 | 6 luồng | `count(distinct flow_code)` | 6 | spec Key Entities |
| D4 | Có nhãn | `count(*) where flow_name is null or action_name is null` | 0 | FR-011 |
| D5 | Thao tác bổ sung | `count(*) where ref01_stt is null` | 3 | FR-011 |
| D6 | Fact không thiếu nhãn | `select distinct f.flow_code, f.action_code from vac_dw.fact_wms_audit_log f left anti join vac_dw.dim_wms_audit_action a using (flow_code, action_code)` | 0 dòng (nếu > 0: bổ sung seed) | SC-003 |

## Hành vi lỗi

| Trường hợp | Hành vi |
| --- | --- |
| Seed trùng (`flow_code`, `action_code`) | `raise`, không ghi (C9) |
| Seed bỏ một thao tác | `upsert` không xóa dòng cũ; xóa tay (R4) |
