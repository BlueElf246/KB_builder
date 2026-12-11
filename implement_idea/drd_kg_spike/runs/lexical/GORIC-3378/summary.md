# Lexical graph — [Design] GORIC-3378 — DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động

- graph: `lexblocks_GORIC-3378` (FalkorDB localhost:6379), link model: (cached)
- blocks: {'quote': 5, 'prose': 9, 'code': 1, 'table': 9}, table rows: 85
- nodes: {'Block': 24, 'Code': 1, 'Document': 1, 'Prose': 14, 'Section': 16, 'Table': 9, 'TableRow': 85}
- relationships: {'APPLIES_RULE': 5, 'CHILD_OF': 15, 'CONSUMES': 1, 'DEFINES_SCHEMA_OF': 2, 'DETAILS': 3, 'FIRST_BLOCK': 14, 'HAS_SECTION': 1, 'IN_SECTION': 24, 'NEXT_BLOCK': 23, 'NEXT_SECTION': 15, 'RECORDS_CHANGE_OF': 4, 'ROW_OF': 85, 'SCHEDULES': 3, 'TRANSFORMS': 3, 'VERIFIES': 3}

## Sections and their blocks

- **[s1] DRD - Data Lead Time giao hàng NCC phục vụ Booking tự động**
  - _Thông tin chung của DRD: ticket GORIC-2641 (bản đầu) và GORIC-3378 (simulation 3 level + gộp PO mở lại), mục đích là pipeline tính leadtime giao hàng NCC cho Booking tự động (NSC-3484), cập nhật 2026-10-28, kèm link nguồn công thức trên Confluence ANT._
  - `b0` L15-18 Prose: > **Ticket:** [GORIC-2641](https://reqs.frt.vn/browse/GORIC-2641) (bản
  - **[s2] 1. Data Flow**
    - _Pipeline chạy monthly ngày 1, trigger tự động bằng job batch Databricks, cửa sổ rolling 6 tháng; sơ đồ lineage đi từ POMS silver (PO, GRPO) qua 2 bảng gold có sẵn tới lc_dw.fact_supplier_delivery_leadtime và lc_serving.serv_supplier_leadtime_baseline (mới), rồi trả POMS Core / Booking 1 cột LeadTimeSku._
    - `b1` L24-26 Prose: - **Tần suất:** Monthly (chạy đầu mỗi tháng, ngày 1)
    - `b2` L28-45 Code (text) 18 lines
  - **[s3] 2. Data Modeling**
    - _Mô hình dữ liệu của pipeline: danh sách 9 bảng liên quan (2.1) và schema chi tiết của 2 bảng mới là fact gold (2.2) và serving (2.3)._
    - **[s4] 2.1 Overview**
      - _Bảng tổng quan 9 bảng: 7 bảng EXIST (fact_purchase_order_transaction_flc, fact_stockprice_grpo_grepo_transaction, dim_vendor, dim_products_stockprice, dim_shop, dim_date, mrp_dw.config_adhoc) và 2 bảng NOT EXIST cần tạo (fact_supplier_delivery_leadtime, serv_supplier_leadtime_baseline), kèm type, layer, load type và ý nghĩa._
      - `b3` L53-63 Table 9 rows × ['#', 'Name', 'Type', 'Layer', 'Load type', 'Meaning', 'Status']
    - **[s5] 2.2 Schema (Gold - MỚI) — lc_dw.fact_supplier_delivery_leadtime**
      - _Schema 17 cột của bảng fact lịch sử giao hàng NCC, grain 1 dòng chi tiết PO theo 1 chứng từ nhập, PK (po_code, po_detail_id, grpo_code, sku_code); có cột mới root_po_code và po_created_date lấy theo PO gốc, lead_time_days là số ngày lịch thô._
      - `b4` L69-69 Prose: > Lịch sử giao hàng NCC. Grain: 1 dòng = 1 dòng chi tiết PO (lần vận c
      - `b5` L71-89 Table 17 rows × ['#', 'Column', 'Meaning', 'Data type', 'Note']
      - `b6` L91-91 Prose: > **PK = (po\_code, po\_detail\_id, grpo\_code, sku\_code)** — không đ
    - **[s6] 2.3 Schema (Serving - MỚI) — lc_serving.serv_supplier_leadtime_baseline**
      - _Schema 15 cột của bảng serving, grain (Kho tổng, NCC, SKU), field PascalCase, PK (Sku, CardCode, ShopCode); có 3 cột leadtime P75 độc lập LeadTimeSku / LeadTimeIndustry / LeadTimeSupplier kèm 3 PoCount đếm DISTINCT root_po_code, trong đó chỉ LeadTimeSku trả POMS._
      - `b7` L97-99 Prose: > Grain: (Kho tổng, NCC, SKU). 3 cột leadtime **độc lập** (không fallb
      - `b8` L101-117 Table 15 rows × ['#', 'Column', 'Meaning', 'Data type', 'Note']
  - **[s7] 3. Data Transforming**
    - _Logic transform để build 2 bảng mới theo dạng các bước CTE: bảng fact (3.1, kèm rule PO mở lại) và bảng serving (3.2, kèm kết quả verify trên prod)._
    - **[s8] 3.1 lc_dw.fact_supplier_delivery_leadtime**
      - _Chuỗi 10 CTE build lc_dw.fact_supplier_delivery_leadtime: lấy PO mọi trạng thái kèm parent_code, nối PO con với cha theo cùng SKU để ra root_po_code, lọc kho tổng và GRPO Receipt từ 2025-01-01, loại NCC nội bộ, enrich tên NCC và ngành; ghi overwrite theo PK (po_code, po_detail_id, grpo_code, sku_code)._
      - `b9` L125-136 Table 10 rows × ['CTE', 'Logic']
      - `b10` L138-138 Prose: **Write:** overwrite, PK (po\_code, po\_detail\_id, grpo\_code, sku\_c
      - **[s9] 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU)**
        - _Rule gộp PO đóng và PO mở lại (parent_code = po_code, cùng SKU) thành 1 PO logic: PO con status 4/6 thì giữ cả cặp và tính leadtime từ ngày tạo PO gốc, status 2/3/5 thì loại cả cặp; ví dụ case BU đổi leadtime từ 1 lên 10 ngày làm việc._
        - `b11` L142-142 Prose: Khi PO cũ bị **đóng** (status 6) và mở 1 PO mới để tiếp tục PO cũ, PO 
        - `b12` L144-150 Table 5 rows × ['Trường hợp (trạng thái PO con)', 'Xử lý']
        - `b13` L152-152 Prose: **Ví dụ (case BU):** `PO8000226040056394` (tạo 24/04/2026, đóng 05/05)
        - `b14` L154-157 Table 2 rows × ['Cách tính', 'Ngày lịch', 'Ngày nghỉ (CN + lễ)', 'LT ngày làm việc', 'Số PO']
    - **[s10] 3.2 lc_serving.serv_supplier_leadtime_baseline**
      - _Chuỗi CTE build lc_serving.serv_supplier_leadtime_baseline: lọc fact theo window 6 tháng, gom theo root_po_code ra ngày nhập bình quân gia quyền (CEIL), tính leadtime ngày làm việc, P75 cho 3 level SKU / Ngành / NCC, giới hạn scope qua base_keys và LEFT JOIN không fallback; ghi overwrite theo PK (ShopCode, CardCode, Sku)._
      - `b15` L161-173 Table 11 rows × ['CTE', 'Logic']
      - `b16` L175-175 Prose: **Write:** overwrite, PK (ShopCode, CardCode, Sku).
      - **[s11] 3.2.1 Kết quả verify trên prod (read-only, fix PO mở lại)**
        - _Kết quả verify read-only trên prod sau fix PO mở lại: case BU ra 10 ngày làm việc, trùng PK = 0, loại 169 + 356 cặp, fact giảm từ 391,599 xuống 391,428 dòng, PO thường không đổi (EXCEPT 2 chiều = 0), LeadTimeSku trung bình từ 5.83 lên 6.04; kèm 2 giới hạn đã biết._
        - `b17` L179-191 Table 11 rows × ['Check', 'Kết quả']
        - `b18` L193-193 Prose: > **Giới hạn đã biết:** (1) Root chỉ được nối **1 tầng**; hiện chưa có
  - **[s12] 4. Rule Loại trừ Chủ nhật + nghỉ lễ (ngày làm việc)**
    - _Rule tính leadtime theo ngày làm việc trong khoảng (ngày PO duyệt, ngày nhập kho], trừ Chủ nhật và ngày nghỉ lễ (is_bo_holiday), thứ Bảy vẫn tính, PO mở lại lấy mốc đầu là PO gốc; ví dụ 09/01 → 20/01/2025 ra 9 ngày._
    - `b19` L199-202 Prose: - LT = số ngày làm việc trong `(Ngày PO duyệt, Ngày nhập kho]`, trừ Ch
  - **[s13] 5. Rule tính P75**
    - _Leadtime đại diện là PERCENTILE_CONT(0.75) trên leadtime ngày làm việc, mỗi PO logic 1 giá trị, làm tròn lên bằng CEIL, áp dụng độc lập cho từng level SKU / Ngành / NCC._
    - `b20` L208-209 Prose: - `PERCENTILE_CONT(0.75)` của tập LT (ngày làm việc, mỗi PO logic 1 gi
  - **[s14] 6. Data trả POMS & Policy gán leadtime**
    - _Databricks chỉ trả POMS cột LeadTimeSku, còn 2 cột Ngành và NCC dùng cho simulation; policy fallback SKU → Ngành → NCC → mặc định do POMS quyết định sau, không gộp ở Databricks._
    - `b21` L215-216 Prose: - **Databricks → POMS:** chỉ `LeadTimeSku`. 2 cột Ngành/NCC phục vụ si
  - **[s15] 7. Lịch chạy & Dependency**
    - _Lịch chạy đầu mỗi tháng (ngày 1), job fact chạy trước serving; điều kiện phụ thuộc là nguồn PO/GRPO đủ 6 tháng và dim_date đủ cờ is_bo_holiday._
    - `b22` L222-223 Prose: - **Lịch:** đầu mỗi tháng (ngày 1). Thứ tự: fact trước → serving sau.
  - **[s16] 8. Changelog**
    - _Lịch sử 5 lần thay đổi tài liệu từ 06/10 đến 28/10/2026 do thanghn5 thực hiện: tạo mới (GORIC-2641), trừ CN và lễ, sửa base_keys, chuyển sang 3 level độc lập và gộp PO mở lại (GORIC-3378)._
    - `b23` L229-235 Table 5 rows × ['Ngày', 'Thay đổi', 'Người thực hiện']

## LLM section links (24 kept, 0 rejected)

| source | relation | target | conf | evidence |
| --- | --- | --- | --- | --- |
| 3. Data Transforming | TRANSFORMS | 2.1 Overview | high | Từ fact_purchase_order_transaction_flc, lấy PO ở mọi trạng thái kèm parent_code |
| 3.1 lc_dw.fact_supplier_delivery_leadtime | TRANSFORMS | 2.2 Schema (Gold - MỚI) — lc_dw.fact_supplier_delivery_leadtime | high | Write: overwrite, PK (po_code, po_detail_id, grpo_code, sku_code). |
| 3.2 lc_serving.serv_supplier_leadtime_baseline | TRANSFORMS | 2.3 Schema (Serving - MỚI) — lc_serving.serv_supplier_leadtime_baseline | high | Write: overwrite, PK (ShopCode, CardCode, Sku). |
| 2.2 Schema (Gold - MỚI) — lc_dw.fact_supplier_delivery_leadtime | DEFINES_SCHEMA_OF | 2.1 Overview | high | Lịch sử giao hàng NCC. Grain: 1 dòng = 1 dòng chi tiết PO (lần vận chuyển) giao theo 1 chứng từ nhập. |
| 2.3 Schema (Serving - MỚI) — lc_serving.serv_supplier_leadtime_baseline | DEFINES_SCHEMA_OF | 2.1 Overview | high | Grain: (Kho tổng, NCC, SKU). 3 cột leadtime độc lập (không fallback gộp). |
| 3.2 lc_serving.serv_supplier_leadtime_baseline | CONSUMES | 3.1 lc_dw.fact_supplier_delivery_leadtime | high | Từ fact, lọc window + hợp lệ. |
| 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU) | DETAILS | 3.1 lc_dw.fact_supplier_delivery_leadtime | high | Hai PO này được tính là MỘT PO logic |
| 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU) | DETAILS | 2.2 Schema (Gold - MỚI) — lc_dw.fact_supplier_delivery_leadtime | medium | PO mới có parent_code = po_code của PO cũ và cùng SKU |
| 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU) | APPLIES_RULE | 4. Rule Loại trừ Chủ nhật + nghỉ lễ (ngày làm việc) | high | Ngày lịch / Ngày nghỉ (CN + lễ) / LT ngày làm việc |
| 3.2 lc_serving.serv_supplier_leadtime_baseline | APPLIES_RULE | 4. Rule Loại trừ Chủ nhật + nghỉ lễ (ngày làm việc) | high | dim_date WHERE day_of_week_name='Sunday' OR is_bo_holiday='Y' |
| 3.2 lc_serving.serv_supplier_leadtime_baseline | APPLIES_RULE | 5. Rule tính P75 | high | Level 1 P75 theo (warehouse, supplier, sku) |
| 4. Rule Loại trừ Chủ nhật + nghỉ lễ (ngày làm việc) | APPLIES_RULE | 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU) | high | Với PO mở lại, "Ngày PO duyệt" là ngày tạo của PO gốc. |
| 5. Rule tính P75 | APPLIES_RULE | 4. Rule Loại trừ Chủ nhật + nghỉ lễ (ngày làm việc) | high | PERCENTILE_CONT(0.75) của tập LT (ngày làm việc, mỗi PO logic 1 giá trị) trong nhóm |
| 3.2.1 Kết quả verify trên prod (read-only, fix PO mở lại) | VERIFIES | 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU) | high | root = PO8000226040056394, ngày tạo 24/04, 10 ngày làm việc, 1 PO |
| 3.2.1 Kết quả verify trên prod (read-only, fix PO mở lại) | VERIFIES | 3.1 lc_dw.fact_supplier_delivery_leadtime | high | 391,599 → 391,428 (−171 dòng thuộc các cặp bị loại) |
| 3.2.1 Kết quả verify trên prod (read-only, fix PO mở lại) | VERIFIES | 3.2 lc_serving.serv_supplier_leadtime_baseline | high | base_keys serving / 17,253 → 17,247; 0 dòng trống cả 3 level |
| 6. Data trả POMS & Policy gán leadtime | DETAILS | 2.3 Schema (Serving - MỚI) — lc_serving.serv_supplier_leadtime_baseline | high | chỉ LeadTimeSku. 2 cột Ngành/NCC phục vụ simulation, chưa trả POMS. |
| 7. Lịch chạy & Dependency | SCHEDULES | 3.1 lc_dw.fact_supplier_delivery_leadtime | high | Lịch: đầu mỗi tháng (ngày 1). Thứ tự: fact trước → serving sau. |
| 7. Lịch chạy & Dependency | SCHEDULES | 3.2 lc_serving.serv_supplier_leadtime_baseline | high | Lịch: đầu mỗi tháng (ngày 1). Thứ tự: fact trước → serving sau. |
| 7. Lịch chạy & Dependency | SCHEDULES | 2.1 Overview | medium | Nguồn PO/GRPO đủ 6 tháng; dim_date đủ cờ is_bo_holiday. |
| 8. Changelog | RECORDS_CHANGE_OF | 4. Rule Loại trừ Chủ nhật + nghỉ lễ (ngày làm việc) | high | Trừ CN + lễ (ngày làm việc); COALESCE kho đặt hàng |
| 8. Changelog | RECORDS_CHANGE_OF | 3.2 lc_serving.serv_supplier_leadtime_baseline | high | base_keys chỉ tổ hợp có lịch sử giao dịch (bỏ CROSS JOIN) |
| 8. Changelog | RECORDS_CHANGE_OF | 2.3 Schema (Serving - MỚI) — lc_serving.serv_supplier_leadtime_baseline | high | 3 level tính độc lập → 3 cột leadtime (SKU/Ngành/NCC) + 3 PoCount |
| 8. Changelog | RECORDS_CHANGE_OF | 3.1.1 Rule PO mở lại (GORIC-3378, feedback BU) | high | gộp PO đóng + PO mở lại (parent_code = po_code AND sku = sku) thành 1 PO logic |
