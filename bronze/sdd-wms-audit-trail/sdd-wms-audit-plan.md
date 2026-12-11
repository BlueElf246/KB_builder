# Implementation Plan: Audit trail giao dịch Kho Tổng Vaccine — tầng dw và serving

**Branch**: `001-wms-audit-trail` (thư mục spec; code hiện ở nhánh `feature/ssd-constitution`) | **Date**: 2026-11-26 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/001-wms-audit-trail/spec.md`

## Summary

Dựng 3 bảng cho báo cáo audit trail Kho Tổng Vaccine theo template Excel 7 cột:

- **Fact** `vac_dw.fact_wms_audit_log`: đọc bảng stg có sẵn `lc_stg.lc_audit_log_audit_log` theo `ingestedAt [fromDate, toDate)`, giữ 11 cột, đổi giờ UTC sang giờ VN.
- **Dim** `vac_dw.dim_wms_audit_action`: 60 dòng (61 thao tác registry, `INPUT_TEMPERATURE` LCNB gộp 1 dòng), viết thẳng trong notebook như các dim seed hiện có.
- **View** `vac_serving.view_wms_audit_trail_report`: ghép nhãn và tên kho.

Cả 3 bảng chạy qua `load_table`, có dòng trong `config_table` và nằm trong một job mới; chạy tay và kiểm trên workspace UAT. Không đụng tới nạp stg.

## Technical Context

**Language/Version**: PySpark + Spark SQL trên Databricks notebook (`# Databricks notebook source`)

**Primary Dependencies**:
- `shared_udf`: `setup_catalog`, `add_checksums`, `upsert`. Package này không có trong repo.
- `transform/gold/load_table`, `transform/platinum/load_table`.

**Storage**: Delta trong Unity Catalog `frt_<env>_dataplatform_catalog`. Đọc `lc_stg`, `lc_dw`; ghi `vac_dw`, `vac_serving`.

**Testing**: CI chỉ `bundle validate` / `deploy`, không có test tự động. Kiểm tra bằng SQL trên workspace UAT theo [quickstart.md](quickstart.md), cùng notebook đối soát trong `unit_test/gold/`.

**Target Platform**: Workspace UAT, **chạy tay notebook** từ thư mục cá nhân (datlm11, 2026-11-26). Không `bundle deploy` target nào; file job chỉ `bundle validate`, chạy thật khi team deploy qua Jenkins.

**Project Type**: Data pipeline (batch, chạy theo ngày)

**Performance Goals**: Thao tác ngày D có trên báo cáo trong ngày D+1. Giờ chạy phụ thuộc lịch cập nhật stg (Q5).

**Constraints**:
- Idempotent theo `_id`.
- Không mất dòng khi thiếu nhãn hoặc thiếu kho.
- Giờ VN tường minh.
- Không ghi cứng catalog.

**Scale/Scope**:
- 3 bảng, 6 luồng, 61 thao tác registry = 60 dòng dim.
- Dữ liệu UAT hiện có 18 dòng (snapshot 2026-11-26).
- Mongo giữ 36 tháng, nên fact tăng dần theo thời gian; partition theo `occurred_date_vn`.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Luật | Trước Phase 0 | Sau Phase 1 (thiết kế) |
| --- | --- | --- |
| C1 Catalog | ✅ FR không ghi cứng catalog | ⚠️ Nguồn là widget `sourceTable`, mặc định `lc_test.lc_audit_log_audit_log` (view UAT). `load_table` không truyền được widget này, nên lên prod phải đổi mặc định ([research R1](research.md#r1-bảng-nguồn-theo-môi-trường)) |
| C2 Đăng ký, `load_table` | ✅ FR-020 | ✅ Dòng config trong `config_table` (C2 1.1.0, không cần YAML), job mới gọi `load_table`. ⚠️ Bảng config chỉ định `vac_test.config_table_1` khác bảng `load_table` đọc ([R2](research.md#r2-vị-trí-code-domain-và-config)) |
| C3 Phân tầng | ✅ Gold đọc `lc_stg`, serving đọc `vac_dw` + `lc_dw` | ✅ Có tiền lệ gold đọc `lc_stg` (`camera_ai`, `customer`) |
| C4 Cách ghi, DDL | ✅ FR-009 | ✅ DDL `CREATE TABLE IF NOT EXISTS` đặt trong notebook (C4 1.1.0, "Chưa quy định" #8, [R6](research.md#r6-ddl)); view tạo trong notebook như `view_dim_employee` |
| C5 `[fromDate, toDate)` | ✅ FR-002 | ✅ |
| C6 Landing | Không áp dụng (không đụng `vac_lnd`) | Không áp dụng |
| C7 Secret, `run_as`, `is_paused` | ✅ Không cần secret | ✅ Job mới dùng `${var.is_paused}`; `run_as` theo target của bundle |
| C8 Giờ VN | ✅ FR-006 | ✅ `from_utc_timestamp(..., 'Asia/Ho_Chi_Minh')` |
| C9 PK duy nhất | ✅ FR-003, FR-012 | ✅ Kiểm `count = count distinct` trước khi ghi, sai thì `raise` |
| C10 Khóa join dim | ✅ | ✅ Dim action PK (`flow_code`, `action_code`); `lc_dw.dim_warehouse` 1 dòng / `warehouse_code` (theo DRD), có kiểm tra trong quickstart |
| C11 Chạy lại | ✅ FR-008 | ✅ `upsert` theo `audit_id`; `record_checksum` không đổi khi stg không đổi |

**Gate: PASS.** Không có ngoại lệ, nên bỏ trống Complexity Tracking.

Các điểm thuộc "Chưa quy định" của constitution, đã ghi lựa chọn ở research:
- #3 PK / partition: [R6](research.md#r6-ddl).
- #5 dữ liệu cá nhân: [R9](research.md#r9-phân-quyền-theo-kho-và-họ-tên-nhân-viên-q3).
- #6 retry / timeout: [R7](research.md#r7-job).

## Project Structure

### Documentation (this feature)

```text
specs/001-wms-audit-trail/
├── spec.md
├── plan.md              # file này
├── research.md          # Phase 0: quyết định thiết kế R1–R11
├── data-model.md        # Phase 1: schema 3 bảng + quan hệ
├── quickstart.md        # Phase 1: cách chạy trên target uat và kiểm tra
├── contracts/           # Phase 1: hợp đồng dữ liệu từng bảng (bất biến phải kiểm)
│   ├── fact_wms_audit_log.md
│   ├── dim_wms_audit_action.md
│   └── view_wms_audit_trail_report.md
└── tasks.md             # Phase 2 (/speckit-tasks), chưa tạo
```

### Source Code (repository root)

```text
transform/gold/wms_audit/
├── dim_wms_audit_action.py          # MỚI: seed 60 dòng, kiểm trùng, upsert
└── fact_wms_audit_log.py            # MỚI: đọc stg, parse 11 cột, đổi giờ VN, kiểm trùng, full_refresh/upsert
transform/platinum/wms_audit/
└── view_wms_audit_trail_report.py   # MỚI: CREATE OR REPLACE VIEW
resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml  # MỚI: dim → fact → view
unit_test/gold/reconcile_wms_audit_log.py   # MỚI: đối soát stg vs fact vs view
```

**Structure Decision**: theo bản đồ repo trong CLAUDE.md. Domain mới `wms_audit` có thư mục riêng ở gold và platinum. Không sửa notebook đang chạy của domain khác.

## Rủi ro thực thi

| Rủi ro | Xử lý |
| --- | --- |
| Hành vi thật của `shared_udf` (`upsert`, `add_checksums`) có thể khác bản trong `common/` | Chạy tay trên UAT, so số dòng và checksum trước / sau (SC-007) |
| Dữ liệu UAT mới có `PO_RECEIPT` (2 thao tác) | SC-004 chỉ kiểm được luồng này; các luồng khác kiểm khi có dữ liệu |
| Nhãn seed chưa chốt (Q10) | Seed theo registry design 1.1; chốt nhãn thì sửa seed và chạy lại dim (upsert) |
| Nguồn A gửi GMT+7 (RISK-02) | SC-006: so 10 thao tác với giờ trên WMS |

## Complexity Tracking

Không có vi phạm constitution.
