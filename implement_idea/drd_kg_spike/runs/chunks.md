File     : .\data\GORIC-2641_DRD_341382952.md
Sections : 16
Blocks   : {'quote': 5, 'prose': 19, 'code': 1, 'table': 9}
Units    : 122 {'quote': 9, 'prose': 17, 'code': 11, 'table_row': 85}
Chunks   : 19  words/chunk min=41 max=249 (MAX_WORDS=220)

--- chunk 0 | 4 units | 69 words | lines 15-18
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động]
Ticket: [GORIC-2641](https://reqs.frt.vn/browse/GORIC-2641) (bản đầu) · [GORIC-3378](https://reqs.frt.vn/browse/GORIC-3378) (simulation 3 level + gộp PO mở lại)
Mục đích: Data Requirement Document (DRD) — pipeline tính data leadtime giao hàng NCC phục vụ Booking tự động (NSC-3484) & simulation policy gán leadtime.
Cập nhật lần cuối: 2026-10-28
Nguồn công thức: [Confluence - ANT/339936481](https://confluence.frt.vn/spaces/ANT/pages/339936481) · [Simulation & Policy - ANT/351176874](https://confluence.frt.vn/spaces/ANT/pages/351176874)


--- chunk 1 | 14 units | 101 words | lines 24-44
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 1. Data Flow]
Tần suất: Monthly (chạy đầu mỗi tháng, ngày 1)
Trigger: Auto (job batch Databricks)
Cửa sổ dữ liệu: Rolling 6 tháng gần nhất
POMS (silver)
lc_poms_purchaseorder / lc_poms_purchaseorderdetails
lc_poms_goodsreceiptpo / lc_poms_goodsreceiptpodetails
(gold - đã tồn tại)
lc_dw.fact_purchase_order_transaction_flc
lc_dw.fact_stockprice_grpo_grepo_transaction
(gold - MỚI)
lc_dw.fact_supplier_delivery_leadtime   lịch sử giao hàng NCC theo PO/phiếu nhập (có root_po_code)
(serving - MỚI)
lc_serving.serv_supplier_leadtime_baseline   3 cột leadtime P75 độc lập (SKU / Ngành / NCC)
POMS Core / Booking (nhận 1 cột LeadTimeSku; policy gán leadtime quyết định giá trị áp PO)


--- chunk 2 | 8 units | 216 words | lines 55-62
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 2. Data Modeling > 2.1 Overview]
Name: lc_dw.fact_purchase_order_transaction_flc | Type: fact | Layer: Gold | Load type: Incremental | Meaning: PO header/detail (ngày PO, NCC, kho đặt, SKU, status, po_detail_id, parent_code) | Status: EXIST
Name: lc_dw.fact_stockprice_grpo_grepo_transaction | Type: fact | Layer: Gold | Load type: Incremental | Meaning: Chứng từ nhập thực tế (GRPO) — ngày nhập, SL nhập, kho, item_group_id, lot_number | Status: EXIST
Name: lc_dw.dim_vendor | Type: dim | Layer: Gold | Load type: Fullload | Meaning: Thông tin NCC | Status: EXIST
Name: lc_dw.dim_products_stockprice | Type: dim | Layer: Gold | Load type: Fullload | Meaning: Thông tin SKU + ngành hàng | Status: EXIST
Name: lc_dw.dim_shop | Type: dim | Layer: Gold | Meaning: Thông tin kho tổng / điểm nhận hàng | Status: EXIST
Name: lc_dw.dim_date | Type: dim | Layer: Gold | Meaning: Lịch ngày + cờ Chủ nhật (day_of_week_name) & nghỉ lễ (is_bo_holiday) | Status: EXIST
Name: mrp_dw.config_adhoc | Type: config | Layer: Gold | Meaning: Danh sách NCC nội bộ loại trừ (type=24) | Status: EXIST
Name: lc_dw.fact_supplier_delivery_leadtime | Type: fact | Layer: Gold | Load type: Fullload (overwrite) | Meaning: [MỚI] Lịch sử giao hàng NCC theo PO/phiếu nhập | Status: NOT EXIST


--- chunk 3 | 1 units | 49 words | lines 63-63
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 2. Data Modeling > 2.1 Overview]
Name: lc_serving.serv_supplier_leadtime_baseline | Type: serv | Layer: Serving | Load type: Fullload (overwrite) | Meaning: [MỚI] 3 cột leadtime P75 độc lập theo level (SKU/Ngành/NCC) | Status: NOT EXIST


--- chunk 4 | 12 units | 236 words | lines 69-83
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 2. Data Modeling > 2.2 Schema (Gold - MỚI) — lc_dw.fact_supplier_delivery_leadtime]
Lịch sử giao hàng NCC. Grain: 1 dòng = 1 dòng chi tiết PO (lần vận chuyển) giao theo 1 chứng từ nhập.
Column: po_code | Meaning: Mã PO | Data type: string | Note: PK
Column: po_detail_id | Meaning: Dòng chi tiết PO (lần vận chuyển) | Data type: string | Note: PK — map item_group_id GRPO
Column: root_po_code | Meaning: PO gốc của PO logic | Data type: string | Note: [MỚI] PO mở lại → PO cha; PO thường → chính nó
Column: supplier_code | Meaning: Mã NCC | Data type: string | Note: COALESCE(PO, GRPO)
Column: supplier_name / supplier_acronym_name | Meaning: Tên NCC | Data type: string | Note: dim_vendor
Column: warehouse_id | Meaning: Kho tổng (kho đặt hàng) | Data type: string | Note: COALESCE(bill_to_shop_code, shop_code)
Column: warehouse_name | Meaning: Tên kho tổng | Data type: string | Note: dim_shop
Column: sku_code | Meaning: Mã SKU | Data type: string | Note: PK
Column: industry_code / industry_name | Meaning: Ngành hàng | Data type: string | Note: dim_products_stockprice
Column: grpo_code | Meaning: Mã chứng từ nhập | Data type: string | Note: PK
Column: po_created_date | Meaning: Ngày PO duyệt | Data type: date | Note: Lấy theo PO gốc (MIN creation_time của root_po_code, cùng SKU)


--- chunk 5 | 7 units | 151 words | lines 84-91
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 2. Data Modeling > 2.2 Schema (Gold - MỚI) — lc_dw.fact_supplier_delivery_leadtime]
Column: expected_delivery_date | Meaning: Ngày giao dự kiến cũ | Data type: date | Note: theo PO gốc, nullable
Column: actual_delivery_date | Meaning: Ngày nhập kho thực tế | Data type: date | Note: trans_date GRPO
Column: received_qty | Meaning: SL thực nhận (đã SUM lô) | Data type: decimal | Note: SUM(quantity_trans)
Column: lead_time_days | Meaning: Số ngày lịch thô | Data type: int | Note: actual − po_created (chưa trừ CN/lễ)
Column: po_type / delivery_status | Meaning: Loại PO / trạng thái | Data type: string
Column: etl_date / etl_by / checksums | Meaning: Metadata | Note: auto
PK = (po_code, po_detail_id, grpo_code, sku_code) — không đổi. Phiếu nhập của PO gốc và PO mở lại vẫn là các dòng riêng, chỉ chung root_po_code.


--- chunk 6 | 14 units | 243 words | lines 97-114
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 2. Data Modeling > 2.3 Schema (Serving - MỚI) — lc_serving.serv_supplier_leadtime_baseline]
Grain: (Kho tổng, NCC, SKU). 3 cột leadtime độc lập (không fallback gộp). Field PascalCase. Schema không đổi bởi fix PO mở lại.
LeadTimeSku riêng từng SKU; LeadTimeIndustry lặp theo (NCC, Ngành, Kho); LeadTimeSupplier lặp theo (NCC, Kho).
Column: Sku | Meaning: Mã SKU (5 ngành) | Data type: string | Note: PK
Column: SkuName | Meaning: Tên sản phẩm | Data type: string
Column: CardCode | Meaning: Mã NCC | Data type: string | Note: PK
Column: CardName | Meaning: Tên NCC | Data type: string
Column: ShopCode | Meaning: Kho tổng (80001/80002) | Data type: string | Note: PK
Column: ShopName | Meaning: Tên kho tổng | Data type: string
Column: IndustryCode | Meaning: Mã ngành hàng | Data type: string | Note: dùng cho LeadTimeIndustry
Column: LeadTimeSku | Meaning: Leadtime theo SKU (Level 1: SKU+NCC+Kho) | Data type: int | Note: trả POMS
Column: PoCountSku | Meaning: Số PO logic mẫu Level 1 | Data type: int | Note: đếm DISTINCT root_po_code
Column: LeadTimeIndustry | Meaning: Leadtime theo Ngành (Level 2: NCC+Ngành+Kho) | Data type: int | Note: simulation
Column: PoCountIndustry | Meaning: Số PO logic mẫu Level 2 | Data type: int | Note: đếm DISTINCT root_po_code
Column: LeadTimeSupplier | Meaning: Leadtime theo NCC (Level 3: NCC+Kho) | Data type: int | Note: simulation


--- chunk 7 | 3 units | 70 words | lines 115-117
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 2. Data Modeling > 2.3 Schema (Serving - MỚI) — lc_serving.serv_supplier_leadtime_baseline]
Column: PoCountSupplier | Meaning: Số PO logic mẫu Level 3 | Data type: int | Note: đếm DISTINCT root_po_code
Column: EffectiveMonth | Meaning: Tháng hiệu lực | Data type: date
Column: SyncedAt | Meaning: Thời điểm job ghi | Data type: timestamp | Note: UTC+7


--- chunk 8 | 8 units | 221 words | lines 127-134
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 3. Data Transforming > 3.1 lc_dw.fact_supplier_delivery_leadtime]
CTE: po_base | Logic: Từ fact_purchase_order_transaction_flc, lấy PO ở mọi trạng thái kèm parent_code (rỗng → NULL) và status. Kho đặt hàng = COALESCE(bill_to_shop_code, shop_code).
CTE: po_child | Logic: PO mở lại theo (po_code, sku): PO cha + cờ po_done = mọi dòng có status 4/6 (BOOL_AND).
CTE: po_rel | Logic: Nối con → cha theo parent_code = po_code AND sku = sku (INNER). PO con không có cha cùng SKU thì coi là PO độc lập.
CTE: po_pair | Logic: Theo (root_po_code, sku): pair_done = BOOL_AND(child_done) — chỉ giữ khi tất cả PO con đã Hoàn tất/Đóng (không nhân bản khi có nhiều con).
CTE: po_root_dates | Logic: Ngày tạo / ngày giao dự kiến theo (po_code, sku); PO mở lại kế thừa ngày của PO gốc.
CTE: po_clean | Logic: Dòng PO logic: root_po_code = COALESCE(cha, chính nó), po_created_date lấy theo PO gốc. Điều kiện giữ: cặp cha+con → giữ cả hai chỉ khi pair_done; PO độc lập → status IN (4, 6).
CTE: central_warehouse | Logic: dim_shop WHERE shop_type = '["HO"]' AND code LIKE '8%'.
CTE: grpo_clean | Logic: GRPO grpo_type = 'Receipt', trans_date >= 2025-01-01, quantity_trans > 0; SUM qty gộp các lô cùng 1 lần nhập.


--- chunk 9 | 3 units | 68 words | lines 135-138
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 3. Data Transforming > 3.1 lc_dw.fact_supplier_delivery_leadtime]
CTE: delivery | Logic: JOIN grpo ↔ po_clean theo (po_code, item_group_id = po_detail_id, sku); JOIN kho tổng; loại NCC nội bộ (config_adhoc type=24); lead_time_days >= 0. Mang theo root_po_code.
CTE: vendor / product | Logic: Enrich tên NCC và ngành hàng.
Write: overwrite, PK (po_code, po_detail_id, grpo_code, sku_code).


--- chunk 10 | 7 units | 220 words | lines 142-152
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 3. Data Transforming > 3.1 lc_dw.fact_supplier_delivery_leadtime > 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU)]
Khi PO cũ bị đóng (status 6) và mở 1 PO mới để tiếp tục PO cũ, PO mới có parent_code = po_code của PO cũ và cùng SKU. Hai PO này được tính là MỘT PO logic:
Trường hợp (trạng thái PO con): Hoàn tất (4) / Đóng (6) | Xử lý: Giữ cả PO gốc và PO con; leadtime tính từ ngày tạo PO gốc; phiếu nhập của cả hai gộp vào 1 PO
Trường hợp (trạng thái PO con): Đã xác nhận (2) / Đang xử lí (3) | Xử lý: Loại cả cặp cho đến khi PO con hoàn tất
Trường hợp (trạng thái PO con): Đã hủy (5) | Xử lý: Loại cả cặp
Trường hợp (trạng thái PO con): PO con không có PO gốc cùng SKU | Xử lý: Coi là PO độc lập, áp rule status IN (4, 6)
Trường hợp (trạng thái PO con): PO không có cha/con | Xử lý: Không đổi: status IN (4, 6)
Ví dụ (case BU): PO8000226040056394 (tạo 24/04/2026, đóng 05/05) → mở lại PO8000226050024968 (tạo 11/05, hoàn tất 14/05), SKU 00000976, nhập kho 12/05/2026, SL 630.


--- chunk 11 | 2 units | 90 words | lines 156-157
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 3. Data Transforming > 3.1 lc_dw.fact_supplier_delivery_leadtime > 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU)]
Cách tính: Cũ (từ ngày tạo PO mở lại 11/05) | Ngày lịch: 1 | Ngày nghỉ (CN + lễ): 0 | LT ngày làm việc: 1 | Số PO: 1
Cách tính: Mới (từ ngày tạo PO gốc 24/04) | Ngày lịch: 18 | Ngày nghỉ (CN + lễ): 8 | LT ngày làm việc: 10 | Số PO: 1


--- chunk 12 | 12 units | 226 words | lines 163-175
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 3. Data Transforming > 3.2 lc_serving.serv_supplier_leadtime_baseline]
CTE: params | Logic: window_start = add_months(trunc(current_date,'MM'), -6), effective_month = trunc(current_date,'MM').
CTE: po_leadtime | Logic: Từ fact, lọc window + hợp lệ. Gom theo root_po_code (thay cho po_code) → phiếu nhập của PO gốc và PO mở lại gộp thành 1 ngày nhập BQ gia quyền. po_type lấy MAX để không tách PO logic.
CTE: po_receipt_date | Logic: CEIL ngày nhập BQ → receipt_date.
CTE: non_working_day | Logic: dim_date WHERE day_of_week_name='Sunday' OR is_bo_holiday='Y'.
CTE: po_leadtime_days | Logic: LT từng PO logic = số ngày làm việc trong (po_created_date của PO gốc, receipt_date].
CTE: level_sku | Logic: Level 1 P75 theo (warehouse, supplier, sku); po_count = COUNT(DISTINCT root_po_code).
CTE: level_industry | Logic: Level 2 P75 theo (warehouse, supplier, industry); po_count = COUNT(DISTINCT root_po_code).
CTE: level_supplier | Logic: Level 3 P75 theo (warehouse, supplier); po_count = COUNT(DISTINCT root_po_code).
CTE: dim_supplier / dim_sku / dim_warehouse | Logic: Bộ lọc scope (NCC status=2 không nội bộ; SKU active + 5 ngành; kho tổng) + lấy tên/industry.
CTE: base_keys | Logic: Distinct (warehouse, supplier, sku) có lịch sử giao dịch, INNER JOIN dim lọc scope.
CTE: resolved | Logic: LEFT JOIN cả 3 level → 3 giá trị độc lập + 3 po_count. Không fallback.
Write: overwrite, PK (ShopCode, CardCode, Sku).


--- chunk 13 | 12 units | 249 words | lines 181-193
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 3. Data Transforming > 3.2 lc_serving.serv_supplier_leadtime_baseline > 3.2.1 Kết quả verify trên prod (read-only, fix PO mở lại)]
Check: Case BU | Kết quả: root = PO8000226040056394, ngày tạo 24/04, 10 ngày làm việc, 1 PO
Check: Trùng PK fact | Kết quả: 0
Check: Cặp bị loại (PO con status 2/3) | Kết quả: 169 cặp
Check: Cặp bị loại (PO con status 5) | Kết quả: 356 cặp
Check: Dòng fact | Kết quả: 391,599 → 391,428 (−171 dòng thuộc các cặp bị loại)
Check: PO không có cha/con | Kết quả: Giống hệt bản cũ (384,368 dòng, EXCEPT 2 chiều = 0)
Check: PO logic bị tách do khác NCC/kho/ngày tạo | Kết quả: 0
Check: Chuỗi mở lại nhiều tầng (PO con lại được mở lại) | Kết quả: 0
Check: base_keys serving | Kết quả: 17,253 → 17,247; 0 dòng trống cả 3 level
Check: LT nhóm PO mở lại (ngày làm việc) | Kết quả: 0.63 → 10.24
Check: LeadTimeSku trung bình toàn bảng | Kết quả: 5.83 → 6.04
Giới hạn đã biết: (1) Root chỉ được nối 1 tầng; hiện chưa có chuỗi mở lại nhiều tầng trên prod, nếu xuất hiện cần mở rộng. (2) Nếu PO gốc nhập một phần trước window_start, phần nhập đó không vào ngày nhập BQ, trong khi mốc đầu vẫn là ngày tạo PO gốc (chưa đo số trường hợp).


--- chunk 14 | 4 units | 104 words | lines 199-202
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 4. Rule Loại trừ Chủ nhật + nghỉ lễ (ngày làm việc)]
LT = số ngày làm việc trong (Ngày PO duyệt, Ngày nhập kho], trừ Chủ nhật (day_of_week_name='Sunday') + nghỉ lễ (is_bo_holiday='Y').
Ngày vừa CN vừa lễ → trừ 1 lần. Mốc đầu không tính, mốc cuối có tính. Thứ Bảy vẫn là ngày làm việc.
Với PO mở lại, "Ngày PO duyệt" là ngày tạo của PO gốc.
Ví dụ: PO duyệt 09/01/2025 (T5), nhập 20/01/2025 (T2): 11 ngày lịch − 2 CN = 9 ngày làm việc.


--- chunk 15 | 2 units | 49 words | lines 208-209
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 5. Rule tính P75]
PERCENTILE_CONT(0.75) của tập LT (ngày làm việc, mỗi PO logic 1 giá trị) trong nhóm, làm tròn lên (CEIL).
Áp dụng độc lập cho từng level (SKU / Ngành / NCC).


--- chunk 16 | 2 units | 68 words | lines 215-216
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 6. Data trả POMS & Policy gán leadtime]
Databricks → POMS: chỉ LeadTimeSku. 2 cột Ngành/NCC phục vụ simulation, chưa trả POMS.
Policy gán leadtime (quyết định sau, không gộp ở Databricks): LeadTimeSku → LeadTimeIndustry → LeadTimeSupplier → mặc định (giữ giá trị tháng trước / leadtime chung kho tổng — chốt với BA).


--- chunk 17 | 2 units | 41 words | lines 222-223
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 7. Lịch chạy & Dependency]
Lịch: đầu mỗi tháng (ngày 1). Thứ tự: fact trước → serving sau.
Nguồn PO/GRPO đủ 6 tháng; dim_date đủ cờ is_bo_holiday.


--- chunk 18 | 5 units | 170 words | lines 231-235
[DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động > 8. Changelog]
Ngày: 2026-10-06 | Thay đổi: Tạo mới document (GORIC-2641) | Người thực hiện: thanghn5@fpt.com
Ngày: 2026-10-06 | Thay đổi: Trừ CN + lễ (ngày làm việc); COALESCE kho đặt hàng; join item_group_id=po_detail_id; grpo SUM lô; po_detail_id vào PK | Người thực hiện: thanghn5@fpt.com
Ngày: 2026-10-14 | Thay đổi: base_keys chỉ tổ hợp có lịch sử giao dịch (bỏ CROSS JOIN) | Người thực hiện: thanghn5@fpt.com
Ngày: 2026-10-27 | Thay đổi: GORIC-3378: 3 level tính độc lập → 3 cột leadtime (SKU/Ngành/NCC) + 3 PoCount; Level 3 = NCC+Kho; thêm IndustryCode; bỏ fallback/CalcLevel | Người thực hiện: thanghn5@fpt.com
Ngày: 2026-10-28 | Thay đổi: GORIC-3378 (feedback BU): gộp PO đóng + PO mở lại (parent_code = po_code AND sku = sku) thành 1 PO logic; thêm root_po_code vào fact; ngày tạo lấy theo PO gốc; loại cả cặp khi PO con status 2/3/5; serving gom theo root_po_code, PoCount đếm PO logic | Người thực hiện: thanghn5@fpt.com


