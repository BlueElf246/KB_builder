# T018 — kiểm tra cuối trên UAT (2026-11-26)

## Notebook đối soát (T017)

- **Notebook:** `unit_test/gold/reconcile_wms_audit_log.py`
- **Bản đã upload:** `/Users/datlm11@fpt.com/wms_audit/reconcile_wms_audit_log`
- **Cluster:** `Dev_Compute` (`0206-043420-rayla6nc`)
- **Run:** `339049895362809`, task run `145762774027274`, SUCCESS
- **Widget:** `fromDate=2026-11-01`, `toDate=2026-12-01`, `sourceTable=lc_test.lc_audit_log_audit_log`
- **Kết quả notebook trả về:** `20 check, 0 không đạt hoặc lỗi`
  - Gồm F1–F5, D1–D6, V1–V7 và W1 (mã kho khác rỗng trong `dim_warehouse` không trùng).
  - Giá trị chi tiết từng check: `run-us1.md`, `run-us2.md`, `run-us3.md`.

## quickstart.md, mục "Kiểm tra"

| Bước | Nội dung | Kết quả |
| --- | --- | --- |
| 1 | Dim D1–D6 | ✅ 60 dòng, 6 luồng, không trùng, fact không thiếu nhãn |
| 2 | Fact F1–F6 | ✅ F6: 2 lần chạy cùng 18 dòng, cùng `sum(hash(record_checksum)) = 13842417428`, `etl_date` không đổi |
| 3 | View V1–V7 | ✅ 18 dòng, 13 cột, mã kho khớp 100% |
| 4 | SC-004: so với MongoDB theo `rootDoc.no` | ⏸ **Chưa làm**: chưa có quyền đọc MongoDB `wms_audit_log` |
| 5 | SC-006: so `action_time` với giờ trên WMS | ⏸ **Chưa làm**: cần người xem màn hình WMS (ví dụ chứng từ `N0025251126001`, Tạo chứng từ lúc 2026-11-25 08:12:41 giờ VN) |
| 6 | Notebook đối soát | ✅ như trên |

## Giới hạn của dữ liệu UAT

- Chỉ có 18 dòng, chỉ luồng `PO_RECEIPT` với 2 thao tác (`CREATE_DOC`, `COMPLETE_COUNT`), chỉ đến từ nguồn A.
- Không có thao tác SYSTEM/JOB, nên V5 đạt nhưng chưa thực sự được kiểm.
- Không có dòng `rootDoc.no` rỗng hay mã kho rỗng, nên các nhánh xử lý NULL hoặc rỗng chưa được dữ liệu thật kiểm.
