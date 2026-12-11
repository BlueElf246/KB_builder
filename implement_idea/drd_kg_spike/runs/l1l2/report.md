# Evaluation v2

Docs: GORIC-2641_DRD_341382952 · text match token-F1 >= 0.5

## strict

### Nodes

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE | 13 | 33 | 6 | 0.18 | 0.46 | 0.26 |
| COLUMN | 57 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| FORMULA | 17 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| BUSINESS | 64 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| **all (micro)** | 151 | 33 | 6 | **0.18** | **0.04** | **0.07** |


### Edges

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE-HAS-COLUMN | 57 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-HAS-BUSINESS | 22 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| COLUMN-HAS-BUSINESS | 42 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| COLUMN-HAS-FORMULA | 21 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-JOIN-TABLE | 7 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-DERIVED_FROM-TABLE | 12 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| **all (micro)** | 161 | 0 | 0 | **0.00** | **0.00** | **0.00** |

| doc | gold | pred | P | R | F1 |
|---|---|---|---|---|---|
| GORIC-2641_DRD_341382952 | 161 | 0 | 0.00 | 0.00 | 0.00 |

## lenient

### Nodes

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE | 13 | 33 | 6 | 0.18 | 0.46 | 0.26 |
| COLUMN | 57 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| FORMULA | 17 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| BUSINESS | 64 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| **all (micro)** | 151 | 33 | 6 | **0.18** | **0.04** | **0.07** |


### Edges

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE-HAS-COLUMN | 57 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-HAS-BUSINESS | 22 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| COLUMN-HAS-BUSINESS | 42 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| COLUMN-HAS-FORMULA | 21 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-JOIN-TABLE | 7 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-DERIVED_FROM-TABLE | 12 | 0 | 0 | 0.00 | 0.00 | 0.00 |
| **all (micro)** | 161 | 0 | 0 | **0.00** | **0.00** | **0.00** |

| doc | gold | pred | P | R | F1 |
|---|---|---|---|---|---|
| GORIC-2641_DRD_341382952 | 161 | 0 | 0.00 | 0.00 | 0.00 |

### Errors (lenient, first 60)

| type | doc | pattern | head | tail / text | line |
|---|---|---|---|---|---|
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.po_code | Mã PO | 73 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.po_detail_id | Dòng chi tiết PO (lần vận chuyển) | 74 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.root_po_code | PO gốc của PO logic | 75 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.supplier_code | Mã NCC | 76 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.supplier_name | Tên NCC | 77 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.supplier_acronym_name | Tên NCC | 77 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.warehouse_id | Kho tổng (kho đặt hàng) | 78 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.warehouse_name | Tên kho tổng | 79 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.sku_code | Mã SKU | 80 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.industry_code | Ngành hàng | 81 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.industry_name | Ngành hàng | 81 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.grpo_code | Mã chứng từ nhập | 82 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.po_created_date | Ngày PO duyệt | 83 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.expected_delivery_date | Ngày giao dự kiến cũ | 84 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.actual_delivery_date | Ngày nhập kho thực tế | 85 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.received_qty | SL thực nhận (đã SUM lô) | 86 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.lead_time_days | Số ngày lịch thô | 87 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.po_type | Loại PO | 88 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.delivery_status | trạng thái | 88 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.etl_date | Metadata | 89 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.etl_by | Metadata | 89 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.checksums | Metadata | 89 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.root_po_code | PO mở lại → PO cha; PO thường → chính nó. Phiếu nhập của PO gốc và PO mở lại là các dòng r | 75 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.Sku | Mã SKU (5 ngành) | 103 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.SkuName | Tên sản phẩm | 104 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.CardCode | Mã NCC | 105 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.CardName | Tên NCC | 106 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.ShopCode | Kho tổng (80001/80002) | 107 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.ShopName | Tên kho tổng | 108 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.IndustryCode | Mã ngành hàng | 109 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | Leadtime theo SKU (Level 1: SKU+NCC+Kho) | 110 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountSku | Số PO logic mẫu Level 1 | 111 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeIndustry | Leadtime theo Ngành (Level 2: NCC+Ngành+Kho) | 112 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountIndustry | Số PO logic mẫu Level 2 | 113 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSupplier | Leadtime theo NCC (Level 3: NCC+Kho) | 114 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountSupplier | Số PO logic mẫu Level 3 | 115 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.EffectiveMonth | Tháng hiệu lực | 116 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.SyncedAt | Thời điểm job ghi | 117 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.IndustryCode | dùng cho LeadTimeIndustry | 109 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | trả POMS (cột duy nhất Databricks trả POMS) | 110 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeIndustry | simulation, chưa trả POMS | 112 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSupplier | simulation, chưa trả POMS | 114 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.root_po_code | root_po_code = COALESCE(cha, chính nó) | 132 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.supplier_code | COALESCE(PO, GRPO) | 76 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.warehouse_id | COALESCE(bill_to_shop_code, shop_code) | 78 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.po_created_date | MIN creation_time của root_po_code, cùng SKU (lấy theo PO gốc) | 83 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.expected_delivery_date | theo PO gốc, nullable | 84 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.actual_delivery_date | trans_date GRPO | 85 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.received_qty | SUM(quantity_trans) | 86 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.lead_time_days | actual − po_created (chưa trừ CN/lễ) | 87 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | P75 theo (warehouse, supplier, sku) | 168 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | LT từng PO logic = số ngày làm việc trong (po_created_date của PO gốc, receipt_date], trừ  | 167 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | CEIL(PERCENTILE_CONT(0.75)) của tập LT ngày làm việc (mỗi PO logic 1 giá trị) trong nhóm | 208 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeIndustry | P75 theo (warehouse, supplier, industry) | 169 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeIndustry | LT từng PO logic = số ngày làm việc trong (po_created_date của PO gốc, receipt_date], trừ  | 167 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeIndustry | CEIL(PERCENTILE_CONT(0.75)) của tập LT ngày làm việc (mỗi PO logic 1 giá trị) trong nhóm | 208 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSupplier | P75 theo (warehouse, supplier) | 170 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSupplier | LT từng PO logic = số ngày làm việc trong (po_created_date của PO gốc, receipt_date], trừ  | 167 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSupplier | CEIL(PERCENTILE_CONT(0.75)) của tập LT ngày làm việc (mỗi PO logic 1 giá trị) trong nhóm | 208 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.PoCountSku | COUNT(DISTINCT root_po_code) theo (warehouse, supplier, sku) | 168 |
