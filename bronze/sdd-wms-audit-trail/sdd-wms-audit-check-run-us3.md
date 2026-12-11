# US3 — kết quả chạy (2026-11-26)

## T014 — sửa view

Hai cột đổi sang dùng `coalesce`:
- `transaction_type = coalesce(A.flow_name, F.flow_code)`
- `action_name = coalesce(A.action_name, F.action_code)`

Upload lại notebook và chạy: run `78351141578051`, SUCCESS.

## T015 — kiểm trên UAT

| Bước | Lệnh / run | Kết quả |
| --- | --- | --- |
| 1. Lưu dòng dim trước khi xóa | `select` cặp `PO_RECEIPT` / `COMPLETE_COUNT` | Nhập hàng NCC / Hoàn tất kiểm đếm, `record_checksum = 9ef4d0d52bf774fa15c3d3027e293fe2` |
| 2. Tạm xóa nhãn | `DELETE FROM vac_dw.dim_wms_audit_action WHERE flow_code='PO_RECEIPT' AND action_code='COMPLETE_COUNT'` | 1 dòng bị xóa; dim còn 59 dòng |
| 3. Kiểm view | query | Xem bảng ngay dưới |
| 4. Khôi phục | chạy lại notebook dim, run `429236959135825` | SUCCESS |
| 5. Kiểm sau khôi phục | query | Xem bảng ngay dưới |

**Kết quả kiểm view khi thiếu nhãn (bước 3):**

| Check | Kết quả | Đạt |
| --- | --- | --- |
| Số dòng view | 18, không mất dòng | ✅ |
| V3 nhãn NULL | 0 | ✅ |
| Nhãn hiển thị | `PO_RECEIPT / COMPLETE_COUNT` (mã thô) và `Nhập hàng NCC / Tạo chứng từ` | ✅ |
| D6 cặp trong fact thiếu ở dim | 1 (phát hiện đúng) | ✅ |

**Kết quả sau khôi phục (bước 5):**

| Check | Kết quả | Đạt |
| --- | --- | --- |
| D2 số dòng dim | 60 | ✅ |
| `record_checksum` của dòng khôi phục | Giống trước khi xóa | ✅ |
| D6 | 0 | ✅ |
| Số dòng view | 18 | ✅ |
| Nhãn hiển thị | Nhập hàng NCC / Hoàn tất kiểm đếm; Nhập hàng NCC / Tạo chứng từ | ✅ |

## Nhận xét

- Khi thiếu cặp (`flow`, `action`) trong dim, **cả cột Loại giao dịch** cũng hiện mã thô (`PO_RECEIPT`), dù luồng đó vẫn có nhãn ở các dòng dim khác.
- Nguyên nhân: nhãn luồng lấy từ cùng dòng dim đã join theo cả cặp khóa.
- Cách làm này đúng FR-014 (thiếu nhãn thì hiện mã). Nếu muốn giữ nhãn luồng trong trường hợp này, cần lấy `flow_name` theo riêng `flow_code`. Việc đó là thay đổi spec, chưa làm.
