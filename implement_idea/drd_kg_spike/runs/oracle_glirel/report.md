# Evaluation v2

Docs: GORIC-2641_DRD_341382952 · text match token-F1 >= 0.5

## strict

### Nodes

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE | 13 | 13 | 13 | 1.00 | 1.00 | 1.00 |
| COLUMN | 57 | 65 | 43 | 0.66 | 0.75 | 0.70 |
| FORMULA | 17 | 10 | 5 | 0.50 | 0.29 | 0.37 |
| BUSINESS | 64 | 47 | 15 | 0.32 | 0.23 | 0.27 |
| **all (micro)** | 151 | 135 | 76 | **0.56** | **0.50** | **0.53** |

- mean text similarity of matched FORMULA: 1.00
- mean text similarity of matched BUSINESS: 1.00

### Edges

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE-HAS-COLUMN | 57 | 65 | 43 | 0.66 | 0.75 | 0.70 |
| TABLE-HAS-BUSINESS | 22 | 34 | 8 | 0.24 | 0.36 | 0.29 |
| COLUMN-HAS-BUSINESS | 42 | 13 | 7 | 0.54 | 0.17 | 0.25 |
| COLUMN-HAS-FORMULA | 21 | 10 | 5 | 0.50 | 0.24 | 0.32 |
| TABLE-JOIN-TABLE | 7 | 4 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-DERIVED_FROM-TABLE | 12 | 108 | 12 | 0.11 | 1.00 | 0.20 |
| **all (micro)** | 161 | 234 | 75 | **0.32** | **0.47** | **0.38** |

| doc | gold | pred | P | R | F1 |
|---|---|---|---|---|---|
| GORIC-2641_DRD_341382952 | 161 | 234 | 0.32 | 0.47 | 0.38 |

## lenient

### Nodes

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE | 13 | 13 | 13 | 1.00 | 1.00 | 1.00 |
| COLUMN | 57 | 65 | 43 | 0.66 | 0.75 | 0.70 |
| FORMULA | 17 | 10 | 5 | 0.50 | 0.29 | 0.37 |
| BUSINESS | 64 | 47 | 15 | 0.32 | 0.23 | 0.27 |
| **all (micro)** | 151 | 135 | 76 | **0.56** | **0.50** | **0.53** |

- mean text similarity of matched FORMULA: 1.00
- mean text similarity of matched BUSINESS: 1.00

### Edges

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE-HAS-COLUMN | 57 | 65 | 43 | 0.66 | 0.75 | 0.70 |
| TABLE-HAS-BUSINESS | 22 | 34 | 8 | 0.24 | 0.36 | 0.29 |
| COLUMN-HAS-BUSINESS | 42 | 13 | 7 | 0.54 | 0.17 | 0.25 |
| COLUMN-HAS-FORMULA | 21 | 10 | 5 | 0.50 | 0.24 | 0.32 |
| TABLE-JOIN-TABLE | 7 | 4 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-DERIVED_FROM-TABLE | 12 | 108 | 12 | 0.11 | 1.00 | 0.20 |
| **all (micro)** | 161 | 234 | 75 | **0.32** | **0.47** | **0.38** |

| doc | gold | pred | P | R | F1 |
|---|---|---|---|---|---|
| GORIC-2641_DRD_341382952 | 161 | 234 | 0.32 | 0.47 | 0.38 |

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
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.ShopCode | Kho tổng (80001/80002) | 107 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.IndustryCode | Mã ngành hàng | 109 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | Leadtime theo SKU (Level 1: SKU+NCC+Kho) | 110 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountSku | Số PO logic mẫu Level 1 | 111 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountIndustry | Số PO logic mẫu Level 2 | 113 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountSupplier | Số PO logic mẫu Level 3 | 115 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.EffectiveMonth | Tháng hiệu lực | 116 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.SyncedAt | Thời điểm job ghi | 117 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | trả POMS (cột duy nhất Databricks trả POMS) | 110 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeIndustry | simulation, chưa trả POMS | 112 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSupplier | simulation, chưa trả POMS | 114 |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | mrp_dw.config_adhoc.type | Danh sách NCC nội bộ loại trừ (type=24) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.bill_to_shop_code | Kho tổng (kho đặt hàng) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.root_po_code | Ngày PO duyệt |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.dim_date.day_of_week_name | Ngày PO duyệt |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.delivery_status | Loại PO |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | simulation, chưa trả POMS |  |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.po_created_date | MIN creation_time của root_po_code, cùng SKU (lấy theo PO gốc) | 83 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.actual_delivery_date | trans_date GRPO | 85 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.received_qty | SUM(quantity_trans) | 86 |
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
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.PoCountIndustry | COUNT(DISTINCT root_po_code) theo (warehouse, supplier, industry) | 169 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.PoCountSupplier | COUNT(DISTINCT root_po_code) theo (warehouse, supplier) | 170 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.EffectiveMonth | effective_month = trunc(current_date,'MM') | 163 |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.bill_to_shop_code | COALESCE(bill_to_shop_code, shop_code) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.trans_date | trans_date GRPO |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.root_po_code | P75 theo (warehouse, supplier, sku) |  |
