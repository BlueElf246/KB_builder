# Cập nhật DRD GORIC-3687: ô "Ý nghĩa" của `rootDoc` (version 7 → 8)

Nội dung đã được datlm11 duyệt ngày 2026-11-25. Trang **chưa** được sửa.

| Mục | Giá trị |
| --- | --- |
| Trang | https://confluence.frt.vn/spaces/FDP/pages/358385267/DRD+%E2%80%94+Audit+trail+giao+d%E1%BB%8Bch+Kho+T%E1%BB%95ng+Vaccine+GORIC-3687 |
| page_id | 358385267 |
| Bản gốc đã đối chiếu | version 7, sửa 2026-11-25 10:44 (+07:00), Confluence ghi người sửa `nguyennth8` |
| Chỉ sửa 2 chỗ | (1) §4.1 `vac_stg.vac_wms_audit_log`, dòng `rootDoc`, cột "Ý nghĩa (§5.1.2)"; (2) §9 thêm một dòng version 8 |

## Điều kiện trước khi ghi

1. Đọc lại trang: version phải còn là **7** và ô `rootDoc` còn đúng nội dung ở mục "Nội dung hiện tại". Nếu khác thì dừng và báo datlm11.
2. Sửa trên **storage format** (XHTML) lấy từ trang, chỉ thay 2 chỗ trên. **Không** dùng công cụ publish markdown cho cả trang: có nguy cơ mất macro draw.io (`wms_audit_log_flow`) và định dạng.
3. Bản sửa ghi dưới tên tài khoản có token; tài khoản đó cần được chủ tài khoản đồng ý. Không ghi token vào file này, vào chat hay vào log.
4. Sau khi ghi: version là 8, sơ đồ draw.io còn nguyên, mọi ô khác không đổi.

## Nội dung hiện tại của ô `rootDoc` (để đối chiếu)

> Chứng từ gốc: chứng từ chính của giao dịch, gom mọi thao tác của giao dịch (cột "Số chứng từ gốc"); báo cáo theo chứng từ gốc gồm thao tác trên mọi chứng từ thao tác liên quan. Loại chứng từ gốc theo `flow`: `PO_RECEIPT` số chứng từ; `INTERNAL_TRANSFER` số YCĐC; `INTERNAL_TRANSFER_SUBWH` phiếu LCKC; `OTHER_RECEIPT_ISSUE` mã phiếu; `TRANSFER_DISCREPANCY` số YCDC; `SUPPLIER_RETURN` số chứng từ nhập. `no` rỗng khi thao tác xảy ra trước khi chứng từ được tạo, ví dụ Tạo yêu cầu, Chọn shop (RISK-03 design; khóa Kafka khi đó dùng `draftId`)

## Nội dung mới của ô `rootDoc`

### Bản đọc

**Chứng từ gốc:** chứng từ chính của giao dịch, gom mọi thao tác của giao dịch (cột "Số chứng từ gốc").

- Báo cáo theo chứng từ gốc gồm thao tác trên mọi chứng từ thao tác liên quan.
- Loại chứng từ gốc theo `flow`:
  - `PO_RECEIPT` (Nhập hàng NCC): số chứng từ
  - `INTERNAL_TRANSFER` (LCNB): số YCĐC
  - `INTERNAL_TRANSFER_SUBWH` (LCKC): phiếu LCKC
  - `OTHER_RECEIPT_ISSUE` (Nhập khác, xuất khác): mã phiếu
  - `TRANSFER_DISCREPANCY` (Xử lý lệch LCNB): số YCDC
  - `SUPPLIER_RETURN` (Trả hàng NCC): số chứng từ nhập
- `no` rỗng khi thao tác xảy ra trước khi chứng từ được tạo, ví dụ Tạo yêu cầu, Chọn shop (RISK-03 design; khóa Kafka khi đó dùng `draftId`).
- Chữ viết tắt:
  - NCC: Nhà cung cấp
  - LCNB: Luân chuyển nội bộ
  - LCKC: Luân chuyển kho con
  - YCĐC: Yêu cầu điều chuyển (NSC-4653 viết là YĐC)
  - YCDC: chưa có định nghĩa trong design 1.1; NSC-4653 ghi Số YĐC ở luồng này; chờ BA xác nhận

### Storage format (thay phần bên trong `<td>`, giữ nguyên thuộc tính của `<td>`)

```xml
<p><strong>Chứng từ gốc:</strong> chứng từ chính của giao dịch, gom mọi thao tác của giao dịch (cột "Số chứng từ gốc").</p>
<ul>
<li>Báo cáo theo chứng từ gốc gồm thao tác trên mọi chứng từ thao tác liên quan.</li>
<li>Loại chứng từ gốc theo <code>flow</code>:
<ul>
<li><code>PO_RECEIPT</code> (Nhập hàng NCC): số chứng từ</li>
<li><code>INTERNAL_TRANSFER</code> (LCNB): số YCĐC</li>
<li><code>INTERNAL_TRANSFER_SUBWH</code> (LCKC): phiếu LCKC</li>
<li><code>OTHER_RECEIPT_ISSUE</code> (Nhập khác, xuất khác): mã phiếu</li>
<li><code>TRANSFER_DISCREPANCY</code> (Xử lý lệch LCNB): số YCDC</li>
<li><code>SUPPLIER_RETURN</code> (Trả hàng NCC): số chứng từ nhập</li>
</ul>
</li>
<li><code>no</code> rỗng khi thao tác xảy ra trước khi chứng từ được tạo, ví dụ Tạo yêu cầu, Chọn shop (RISK-03 design; khóa Kafka khi đó dùng <code>draftId</code>).</li>
<li>Chữ viết tắt:
<ul>
<li>NCC: Nhà cung cấp</li>
<li>LCNB: Luân chuyển nội bộ</li>
<li>LCKC: Luân chuyển kho con</li>
<li>YCĐC: Yêu cầu điều chuyển (NSC-4653 viết là YĐC)</li>
<li>YCDC: chưa có định nghĩa trong design 1.1; NSC-4653 ghi Số YĐC ở luồng này; chờ BA xác nhận</li>
</ul>
</li>
</ul>
```

## Dòng mới ở §9 "Lịch sử thay đổi" (sau dòng version 7)

| Version | Ngày | Người | Nội dung |
| --- | --- | --- | --- |
| 8 | 2026-11-25 | datlm11 | Viết lại ý nghĩa rootDoc (§4.1) theo gạch đầu dòng, thêm giải nghĩa chữ viết tắt |

```xml
<tr>
<td>8</td>
<td>2026-11-25</td>
<td>datlm11</td>
<td>Viết lại ý nghĩa rootDoc (§4.1) theo gạch đầu dòng, thêm giải nghĩa chữ viết tắt</td>
</tr>
```

Storage format của trang chưa được đọc trực tiếp; nếu `<td>`/`<tr>` ở dòng version 7 có thẻ con hoặc thuộc tính riêng (ví dụ `<p>`, `class`) thì làm theo dòng đó.

## Nguồn nội dung

- `gold/drd-fpt-retail/wms-audit-log-solution-design.md` — `#Thuật ngữ` (NCC, LCNB, LCKC, YCĐC)
- `gold/drd-fpt-retail/wms-audit-action-registry.md` — `#Quy ước` (tên luồng, chứng từ gốc)
- `gold/drd-fpt-retail/wms-audit-requirements-nsc-4653.md` — `#Thuật ngữ`, `#REQ-005 Xử lý lệch LCNB` (YĐC)
