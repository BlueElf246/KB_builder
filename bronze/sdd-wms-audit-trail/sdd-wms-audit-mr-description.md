# GORIC-3687: audit trail giao dịch Kho Tổng Vaccine — fact, dim, view

## Tóm tắt

Thêm 3 bảng cho báo cáo audit trail Kho Tổng Vaccine theo template Excel 7 cột:

| Bảng | Notebook | Nội dung |
| --- | --- | --- |
| `vac_dw.dim_wms_audit_action` | `transform/gold/wms_audit/dim_wms_audit_action.py` | 60 nhãn luồng × thao tác, seed theo registry design `lc-wms-audit-log` 1.1 |
| `vac_dw.fact_wms_audit_log` | `transform/gold/wms_audit/fact_wms_audit_log.py` | 1 dòng / thao tác, đọc `lc_test.lc_audit_log_audit_log` theo `ingestedAt [fromDate, toDate)`, giờ UTC → VN |
| `vac_serving.view_wms_audit_trail_report` | `transform/platinum/wms_audit/view_wms_audit_trail_report.py` | Cột template + cột lọc; thiếu nhãn thì hiện mã thô |

Kèm theo:
- Job `resources/jobs/VAC_WAREHOUSE_WMS_AUDIT.yml`, chưa chạy thật.
- Notebook đối soát `unit_test/gold/reconcile_wms_audit_log.py`.
- `docs/constitution-evidence.md`.

## Tài liệu

- **Spec, plan, tasks:** `specs/001-wms-audit-trail/` (`spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `tasks.md`).
- **Nguồn nghiệp vụ:**
  - DRD GORIC-3687 v11 (Confluence FDP 358385267).
  - File Excel "Mô tả yêu cầu report audit trail".
  - Design `lc-wms-audit-log` 1.1 (Confluence 356385910).

## Thay đổi constitution (cần tech lead duyệt riêng)

`.specify/memory/constitution.md` lên **1.1.0**:
- C2 bỏ yêu cầu khai báo bảng trong YAML `config/`.
- C4 bỏ yêu cầu DDL trong `schema_manager/`.
- Thêm mục "Chưa quy định" #8 (DDL đặt ở đâu).

Theo mục "Sửa constitution", thay đổi này nên tách thành MR riêng.

## Kiểm tra trên UAT (chạy tay, không `bundle deploy`)

- **Cách chạy:** chạy tay notebook từ `/Users/datlm11@fpt.com/wms_audit/` trên cluster `Dev_Compute`.
- **Kết quả:** chi tiết ở `specs/001-wms-audit-trail/checks/`.

| Nhóm | Kết quả |
| --- | --- |
| Fact F1–F6 | ✅ 18/18 dòng, không trùng, giờ VN = UTC + 7, chạy lại không đổi checksum |
| Dim D1–D6 | ✅ 60 dòng, 6 luồng |
| View V1–V7, lọc theo kho / giờ / thao tác | ✅ |
| US3: thiếu nhãn vẫn hiện dòng | ✅ đã thử xóa tạm một nhãn rồi khôi phục |
| Notebook đối soát | ✅ 20 check, 0 không đạt |
| SC-004 (so MongoDB), SC-006 (so giờ trên WMS) | ⏸ chưa làm |

**Thao tác ghi đã làm trên UAT (đều được datlm11 duyệt):**
- `DROP TABLE vac_dw.fact_wms_audit_log` bản nháp cũ, 0 dòng, 37 cột.
- Ghi 3 bảng mới.
- Xóa tạm 1 dòng dim cho test US3 rồi khôi phục.

## Chưa làm / còn mở

- **Dòng config `config_table`** (tasks T003, T004): hoãn tới khi deploy qua Jenkins. Thiếu config thì job lỗi ở `load_table`.
- **Nguồn khi lên prod** (research R1):
  - Notebook fact mặc định đọc `lc_test.lc_audit_log_audit_log`, còn prod cần `lc_stg.lc_audit_log_audit_log`.
  - `load_table` không truyền được widget `sourceTable`, nên trước khi lên prod phải đổi giá trị mặc định hoặc sửa `load_table`.
- **Dim UAT dùng lại bảng cũ** nên không có ràng buộc PRIMARY KEY khai báo. Khóa vẫn được kiểm trùng trong code.
- **Câu hỏi mở của spec:**
  - Q2 `draftId`.
  - Q3 phân quyền theo kho / dữ liệu cá nhân. FR-019 hoãn theo R9.
  - Q4 YCDC.
  - Q5 giờ chạy (lịch tạm 06:00).
  - Q6 ngưỡng mã kho không khớp.
  - Q7 thời hạn lưu.
  - Q9 kênh cảnh báo `schemaVersion`.
  - Q10 nhãn và cờ BU: 16 thao tác `is_bu_required = true`, nhãn theo registry.
- **`email_notifications.on_failure`** của job đang để trống.
- **Ngoài phạm vi, nhưng cần xử lý:** token API ghi cứng ở `transform/gold/promotion/dim_voucher_code_series_map.py:51`. Cần chuyển sang secret scope và thu hồi token.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
