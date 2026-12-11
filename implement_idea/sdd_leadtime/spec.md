# Spec: Leadtime giao hàng NCC cho Booking tự động (GORIC-3378)

| Mục | Nội dung |
| --- | --- |
| Trạng thái | **Nháp, chờ review** (2026-11-26) |
| Ticket | GORIC-3378 (bản đầu GORIC-2641); rule v5 theo NSC-4218, NSC-5041, NSC-5042 |
| Nguồn | DRD [GOR/341382952](https://confluence.frt.vn/spaces/GOR/pages/341382952); công thức nghiệp vụ [ANT/339936481](https://confluence.frt.vn/spaces/ANT/pages/339936481) v5; simulation và policy [ANT/351176874](https://confluence.frt.vn/spaces/ANT/pages/351176874) |
| Repo | `lc`, nhánh `features/thanghn5-GORIC-2641-supplier-leadtime-data`, commit `b4d71d38` + thay đổi 2026-11-17 |
| Loại spec | Viết sau khi đã có code: ghi lại hành vi phải giữ, cộng 2 yêu cầu mới (AC17, AC18) |

Nhãn mỗi tiêu chí: **[CÓ]** = code đã làm và DRD đã mô tả; **[MỚI]** = chưa có trong code, cần duyệt rồi mới làm.

## 1. Bối cảnh

POMS Core / Booking tự động cần biết một NCC thường giao hàng vào kho tổng sau bao nhiêu ngày làm việc kể từ khi PO được duyệt. Pipeline tính con số này hằng tháng từ lịch sử PO và phiếu nhập trong 6 tháng gần nhất, ở 3 mức chi tiết. POMS / policy chọn giá trị theo thứ tự SKU, Ngành, NCC, rồi mặc định `POExpiryDay`.

## 2. User story

Là **POMS Core / Booking tự động**, tôi muốn có leadtime giao hàng thực tế của từng khóa (Kho tổng, NCC, SKU) theo ngày làm việc, kèm mức dự phòng theo Ngành và theo NCC, để đặt ngày nhận hàng sát thực tế.

## 3. Phạm vi

**Trong phạm vi**
- 4 bảng: phiếu nhập → PO logic → level → serving (mục 5).
- Rule R1 (phạm vi PO, gộp PO mở lại), R2 (phiếu test), R3 (nhóm A / B).
- Chạy hằng tháng cho tháng hiện tại; chạy lại trong tháng.

**Ngoài phạm vi**
- Chạy lại một tháng trong quá khứ (backfill). Code không nhận tham số tháng.
- Truy chuỗi mở lại nhiều cấp (A mở B, B mở C): chỉ gộp 1 cấp.
- Logic POMS / policy chọn level nào, và trang simulation ANT/351176874.
- Sửa dữ liệu nguồn POMS, hai job upstream `LC_REPORT_DW`, `LC_STOCKPRICE`.

## 4. Thuật ngữ

| Thuật ngữ | Nghĩa |
| --- | --- |
| Kho tổng | Shop có `shop_type = '["HO"]'` và mã bắt đầu bằng `8` (hiện là 80001, 80002) |
| PO logic | PO đã đóng cộng PO mở lại từ nó, cùng SKU; mã đại diện là PO cha (`root_po_code`) |
| Tháng hiệu lực | Ngày đầu tháng lúc chạy |
| Cửa sổ | 6 tháng trước tháng hiệu lực: từ `tháng hiệu lực - 6 tháng` |
| Ngày không làm việc | Chủ nhật hoặc ngày nghỉ lễ BO (`dim_date.is_bo_holiday = 'Y'`); thứ Bảy là ngày làm việc |
| Phiếu test | Phiếu nhập hoàn tất từ 23:00 đến trước 05:00 |
| Mẫu | Các PO logic dùng để tính P75 (`is_in_sample = TRUE`) |

## 5. Đầu ra

| Bảng | Grain | Khóa chính | Cách ghi |
| --- | --- | --- | --- |
| `lc_dw.fact_supplier_delivery_leadtime` | Dòng chi tiết PO × chứng từ nhập × SKU | `po_code, po_detail_id, grpo_code, sku_code` | Ghi đè toàn bảng |
| `lc_dw.fact_supplier_leadtime_po` | PO logic × (Kho, NCC, SKU) × tháng | `effective_month, warehouse_id, supplier_code, sku_code, root_po_code` | Thay đúng tháng hiện tại |
| `lc_dw.fact_supplier_leadtime_level` | (Kho, NCC, SKU) × tháng | `effective_month, warehouse_id, supplier_code, sku_code` | Thay đúng tháng hiện tại |
| `lc_serving.serv_supplier_leadtime_baseline` | (Kho, NCC, SKU) của tháng hiện tại | `ShopCode, CardCode, Sku` | Ghi đè toàn bảng |

## 6. Tiêu chí nghiệm thu

### 6.1 Phạm vi PO (R1)

**AC1 [CÓ].** THE pipeline SHALL chỉ tính PO của kho tổng (kho đặt hàng) và SHALL loại NCC nằm trong `mrp_dw.config_adhoc` với `type = 24`.

**AC2 [CÓ].** WHERE PO không thuộc cặp mở lại, THE pipeline SHALL chỉ giữ PO có status 3, 4 hoặc 6.

**AC3 [CÓ].** WHERE một PO được mở lại từ PO khác cùng SKU, THE pipeline SHALL coi hai PO là một PO logic; ngày bắt đầu là ngày duyệt của PO cha.

**AC4 [CÓ].** IF một cặp mở lại có PO con mang status khác 4 và 6 THEN THE pipeline SHALL loại cả PO cha lẫn PO con khỏi mẫu với lý do `PAIR_CHILD_NOT_FINISHED`, bất kể status của PO cha.

### 6.2 Phiếu test (R2)

**AC5 [CÓ].** THE phiếu nhập có giờ hoàn tất >= 23:00 hoặc < 05:00 SHALL được coi là phiếu test; giờ hoàn tất NULL SHALL được coi là không phải phiếu test.

**AC6 [CÓ].** IF phiếu nhập cuối của một `po_code` là phiếu test THEN THE pipeline SHALL loại cả `po_code` khỏi mẫu và SHALL NOT thay bằng phiếu liền trước.

**AC7 [CÓ].** IF phiếu test không phải phiếu cuối THEN THE pipeline SHALL chỉ bỏ phiếu đó khỏi phép tính ngày nhập.

### 6.3 Leadtime của một PO logic

**AC8 [CÓ].** THE ngày nhập của một PO logic SHALL là bình quân ngày nhập theo số lượng của các phiếu hợp lệ, làm tròn lên. Phiếu hợp lệ: không phải phiếu test, `po_code` không có phiếu cuối là phiếu test, ngày nhập trong cửa sổ, số lượng > 0.

**AC9 [CÓ].** THE leadtime SHALL là số ngày trong khoảng (ngày duyệt PO, ngày nhập] trừ số ngày không làm việc trong khoảng đó.

**AC10 [CÓ].** THE pipeline SHALL đưa vào tính PO tạo từ đầu cửa sổ, hoặc PO tạo trước cửa sổ nhưng có phiếu nhập trong cửa sổ.

**AC11 [CÓ].** IF phiếu nhập có ngày nhập trước ngày duyệt PO gốc THEN THE pipeline SHALL bỏ phiếu đó.

### 6.4 Lý do loại

**AC12 [CÓ].** THE bảng PO SHALL giữ cả PO bị loại, mỗi PO đúng một lý do theo thứ tự ưu tiên: `PAIR_CHILD_NOT_FINISHED` > `NO_RECEIPT` > `TEST_RECEIPT` > `OUTSIDE_WINDOW` > `NEGATIVE_LT`. PO trong mẫu SHALL có lý do NULL; PO ngoài mẫu SHALL có lý do khác NULL.

### 6.5 Level và nhóm (R3)

**AC13 [CÓ].** THE pipeline SHALL tính 3 level độc lập trên cùng mẫu, mỗi level = `CEIL(PERCENTILE_CONT(0.75))` của leadtime, kèm số PO logic khác nhau:
- Level 1: Kho + NCC + SKU
- Level 2: Kho + NCC + Ngành (ngành hiện tại của SKU)
- Level 3: Kho + NCC

**AC14 [CÓ].** THE mẫu và danh sách khóa đầu ra SHALL chỉ gồm NCC có `vendor_status = 2` và không nội bộ, SKU đang active thuộc ngành 34, 810, 811, 812, 814, 816, 821, và kho tổng.

**AC15 [CÓ].** THE khóa SHALL được xếp như sau:
- Có ít nhất 1 PO trong mẫu: **nhóm A**, có Level 1.
- Không có PO trong mẫu nhưng có PO `NO_RECEIPT`: **nhóm B**, Level 1 = NULL; Level 2, Level 3 lấy từ nhóm tương ứng nếu có.
- Còn lại: **không có dòng** trong đầu ra.

### 6.6 Serving

**AC16 [CÓ].** THE serving SHALL có đúng 14 cột theo thứ tự `Sku, SkuName, CardCode, CardName, ShopCode, ShopName, IndustryCode, LeadTimeSku, PoCountSku, LeadTimeIndustry, PoCountIndustry, LeadTimeSupplier, PoCountSupplier, EffectiveMonth`, cộng `SyncedAt` và 2 cột checksum, và SHALL trả cả khóa trống cả 3 level.

### 6.7 Vận hành

**AC17 [MỚI].** THE 4 bước SHALL chạy tuần tự trong một job, bước sau chỉ chạy khi bước trước thành công, và bước 1 chỉ chạy sau khi `LC_REPORT_DW` và `LC_STOCKPRICE` xong.
*Lý do:* ở commit `b4d71d38` chưa có file job nào gọi 4 notebook này (điểm BA #9).

**AC18 [MỚI].** IF bảng level không có dòng nào của tháng hiện tại THEN THE bước serving SHALL báo lỗi và SHALL NOT ghi đè bảng serving.
*Lý do:* serving ghi đè toàn bảng; nếu chạy trước bảng level hoặc bước trước lỗi, POMS mất toàn bộ dữ liệu (DRD mục Vận hành, "Rủi ro serving rỗng").

**AC19 [CÓ].** WHEN chạy lại trong cùng tháng trên cùng dữ liệu nguồn, THE bảng PO và bảng level SHALL cho cùng kết quả, và SHALL NOT đổi dữ liệu của tháng khác.

**AC20 [CÓ].** IF dữ liệu sắp ghi vào bảng PO hoặc level có nhiều hơn một tháng hiệu lực THEN THE notebook SHALL báo lỗi và không ghi.

## 7. Phi chức năng

| Hạng mục | Yêu cầu |
| --- | --- |
| Lịch | Hằng tháng, ngày 1 |
| Giờ hoàn tất / độ trễ cho POMS | **Chưa xác định** (câu hỏi Q8) |
| Phụ thuộc dữ liệu | `dim_date` đủ cờ `is_bo_holiday` cho mọi ngày trong cửa sổ |
| Dữ liệu cá nhân | Schema trong DRD chỉ có mã và tên NCC, SKU, kho; không thấy cột dữ liệu cá nhân |
| Thay đổi schema | Bảng PO và level không tự đổi schema sau lần chạy đầu; thêm cột phải xử lý riêng |

## 8. Case vàng

| # | Đầu vào | Kết quả bắt buộc |
| --- | --- | --- |
| G1 | PO `PO8000226040056394` mở lại thành `PO8000226050024968`, SKU `00000976`, kho 80002, NCC 121; duyệt 2026-04-24; nhập 630 ngày 2026-05-12, hoàn tất 08:57 | 1 PO logic, 18 ngày lịch − 8 ngày không làm việc = **10 ngày**; nhóm A, `LeadTimeSku = 10`, `PoCountSku = 1` |
| G2 | Leadtime 10 PO: 3, 5, 5, 6, 7, 7, 8, 9, 10, 25 | P75 = 8,75 → **9** (không phải 10 theo trang nghiệp vụ) |
| G3 | Cặp `PO8239325100054280` (đóng) / `PO8239325110034875` (con, đã hủy) | Cả hai không vào mẫu (AC4) |
| G4 | Khóa 80001 / NCC 2112 / SKU 00015048: PO đã nhập duy nhất có phiếu cuối là phiếu test; còn 2 PO chưa nhập | Nhóm B: `LeadTimeSku` NULL, Level 2 = 7, Level 3 = 7 |
| G5 | PO có 2 phiếu: 800 đơn vị ngày thứ 9 và 200 đơn vị ngày thứ 24 kể từ 01/01/2025 | Ngày nhập = ngày thứ 12 = 13/01/2025 |
| G6 | PO duyệt 09/01/2025, nhập 20/01/2025, không có lễ | 11 − 2 Chủ nhật = **9 ngày** |

## 9. Kiểm tra sau mỗi lần chạy

| Kiểm tra | Kỳ vọng |
| --- | --- |
| Trùng khóa chính ở cả 4 bảng | 0 |
| Nhóm A thiếu `LeadTimeSku` | 0 |
| Nhóm B có `LeadTimeSku` hoặc `PoCountSku` khác NULL | 0 |
| PO ngoài mẫu không có lý do; PO trong mẫu có lý do | 0 |
| Số dòng serving = số dòng bảng level của tháng hiện tại | Bằng nhau, > 0 |
| Khi đổi logic: khóa không bị thay đổi ảnh hưởng | Lệch 0 so với bản trước |

Lần verify prod gần nhất (2026-11-25): 19.551 dòng level, 0 trùng; nhóm A 17.471, nhóm B 2.080.

## 10. Quyết định đã chốt

| # | Quyết định |
| --- | --- |
| D1 | Giữ công thức P75 của Spark (vị trí `0,75 × (n − 1)`); BA cập nhật trang nghiệp vụ |
| D2 | 9 khóa mất Level 1 do R2 chuyển sang nhóm B |
| D3 | Serving trả đủ 3 level và 3 cột `PoCount`; POMS / policy tự chọn |
| D4 | PO bị loại chỉ bị bỏ khỏi mẫu, không kéo SKU bị loại theo |
| D5 | Lọc mẫu theo phạm vi NCC, SKU, kho (từ 2026-11-17) |

## 11. Câu hỏi mở

| # | Câu hỏi | Hỏi ai | Ảnh hưởng nếu sai |
| --- | --- | --- | --- |
| Q1 | `last_modification_time` là giờ Việt Nam hay UTC? Code coi là giờ VN | Đội nguồn POMS | Sai toàn bộ R2 |
| Q2 | "Phiếu nhập cuối" xếp theo thời điểm hoàn tất (code) hay ngày chứng từ? | BA | 10 `po_code` đổi kết quả |
| Q3 | PO Đang xử lý (status 3) tính theo phiếu đã có lúc chạy, có thể thấp hơn thực tế. Có chấp nhận? | BA | Thêm 1.609 dòng mẫu, LT TB 4,29 so với 4,88 |
| Q4 | Có chuỗi mở lại nhiều cấp không? | BA | Đếm sai PO logic |
| Q5 | PO cha có phiếu trước cửa sổ: ngày nhập chỉ tính phiếu trong cửa sổ nhưng ngày bắt đầu vẫn là ngày gốc. Có đúng ý? | BA | Leadtime lệch |
| Q6 | Danh sách NCC loại trừ trong `config_adhoc` có khớp danh sách trên trang nghiệp vụ? | BA + DE | Sai phạm vi NCC |
| Q7 | Nhóm A / B theo code khác câu chữ trang nghiệp vụ ở khóa chỉ có PO bị loại. Theo code? | BA | Khóa thiếu trong đầu ra |
| Q8 | POMS cần dữ liệu tháng mới trước giờ nào ngày 1? | POMS | Không đặt được lịch, cảnh báo |
| Q9 | AC18: khi serving không có dữ liệu mới, POMS dùng tiếp bảng cũ có ổn không? | POMS | Có thể dùng số tháng trước |

## 12. Áp dụng constitution

Repo `lc` **chưa có constitution**. Bản nháp hiện có viết cho repo vaccine (`poc`), không áp thẳng được. Nguyên tắc chung vẫn dùng: idempotent, không ghi đè bảng bằng 0 dòng, khóa chính không trùng, tham số tháng rõ ràng. Riêng cách ghi khác bản vaccine: bảng PO và level dùng `replaceWhere` theo tháng, không dùng upsert.

## Spec đạt khi

- [ ] BA duyệt mục 6, 10 và trả lời Q1–Q7.
- [ ] POMS trả lời Q8, Q9 và duyệt AC18.
- [ ] Tech lead duyệt AC17, AC18 trước khi viết plan.
