# Evaluation v2

Docs: GORIC-2641_DRD_341382952 · text match token-F1 >= 0.5

## strict

### Nodes

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE | 13 | 13 | 13 | 1.00 | 1.00 | 1.00 |
| COLUMN | 57 | 67 | 47 | 0.70 | 0.82 | 0.76 |
| FORMULA | 17 | 11 | 6 | 0.55 | 0.35 | 0.43 |
| BUSINESS | 64 | 47 | 38 | 0.81 | 0.59 | 0.68 |
| **all (micro)** | 151 | 138 | 104 | **0.75** | **0.69** | **0.72** |

- mean text similarity of matched FORMULA: 1.00
- mean text similarity of matched BUSINESS: 1.00

### Edges

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE-HAS-COLUMN | 57 | 67 | 47 | 0.70 | 0.82 | 0.76 |
| TABLE-HAS-BUSINESS | 22 | 9 | 7 | 0.78 | 0.32 | 0.45 |
| COLUMN-HAS-BUSINESS | 42 | 38 | 31 | 0.82 | 0.74 | 0.78 |
| COLUMN-HAS-FORMULA | 21 | 11 | 6 | 0.55 | 0.29 | 0.37 |
| TABLE-JOIN-TABLE | 7 | 4 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-DERIVED_FROM-TABLE | 12 | 108 | 12 | 0.11 | 1.00 | 0.20 |
| **all (micro)** | 161 | 237 | 103 | **0.43** | **0.64** | **0.52** |

| doc | gold | pred | P | R | F1 |
|---|---|---|---|---|---|
| GORIC-2641_DRD_341382952 | 161 | 237 | 0.43 | 0.64 | 0.52 |

## lenient

### Nodes

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE | 13 | 13 | 13 | 1.00 | 1.00 | 1.00 |
| COLUMN | 57 | 67 | 47 | 0.70 | 0.82 | 0.76 |
| FORMULA | 17 | 11 | 6 | 0.55 | 0.35 | 0.43 |
| BUSINESS | 64 | 47 | 38 | 0.81 | 0.59 | 0.68 |
| **all (micro)** | 151 | 138 | 104 | **0.75** | **0.69** | **0.72** |

- mean text similarity of matched FORMULA: 1.00
- mean text similarity of matched BUSINESS: 1.00

### Edges

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE-HAS-COLUMN | 57 | 67 | 47 | 0.70 | 0.82 | 0.76 |
| TABLE-HAS-BUSINESS | 22 | 9 | 7 | 0.78 | 0.32 | 0.45 |
| COLUMN-HAS-BUSINESS | 42 | 38 | 31 | 0.82 | 0.74 | 0.78 |
| COLUMN-HAS-FORMULA | 21 | 11 | 6 | 0.55 | 0.29 | 0.37 |
| TABLE-JOIN-TABLE | 7 | 4 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-DERIVED_FROM-TABLE | 12 | 108 | 12 | 0.11 | 1.00 | 0.20 |
| **all (micro)** | 161 | 237 | 103 | **0.43** | **0.64** | **0.52** |

| doc | gold | pred | P | R | F1 |
|---|---|---|---|---|---|
| GORIC-2641_DRD_341382952 | 161 | 237 | 0.43 | 0.64 | 0.52 |

### Errors (lenient, first 60)

| type | doc | pattern | head | tail / text | line |
|---|---|---|---|---|---|
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.supplier_acronym_name | Tên NCC | 77 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.sku_code | Mã SKU | 80 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.industry_code | Ngành hàng | 81 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.delivery_status | trạng thái | 88 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.etl_by | Metadata | 89 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.checksums | Metadata | 89 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.root_po_code | PO mở lại → PO cha; PO thường → chính nó. Phiếu nhập của PO gốc và PO mở lại là các dòng r | 75 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeIndustry | Leadtime theo Ngành (Level 2: NCC+Ngành+Kho) | 112 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | trả POMS (cột duy nhất Databricks trả POMS) | 110 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeIndustry | simulation, chưa trả POMS | 112 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSupplier | simulation, chưa trả POMS | 114 |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_purchase_order_transaction_flc.status | PO header/detail (ngày PO, NCC, kho đặt, SKU, status, po_detail_id, parent_code) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_stockprice_grpo_grepo_transaction.lot_number | Chứng từ nhập thực tế (GRPO) — ngày nhập, SL nhập, kho, item_group_id, lot_number |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.Sku | Mã SKU |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.dim_date.day_of_week_name | Ngày PO duyệt |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.po_type | trạng thái |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.status | trạng thái |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSku | simulation, chưa trả POMS |  |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.warehouse_id | COALESCE(bill_to_shop_code, shop_code) | 78 |
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.po_created_date | MIN creation_time của root_po_code, cùng SKU (lấy theo PO gốc) | 83 |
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
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_dw.fact_supplier_delivery_leadtime.status | COALESCE(bill_to_shop_code, shop_code) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.sku | P75 theo (warehouse, supplier, sku) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.root_po_code | P75 theo (warehouse, supplier, industry) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-FORMULA | lc_serving.serv_supplier_leadtime_baseline.root_po_code | P75 theo (warehouse, supplier) |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorder | lc_poms_purchaseorderdetails |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorder | lc_poms_goodsreceiptpo |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorder | lc_poms_goodsreceiptpodetails |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorder | lc_dw.fact_purchase_order_transaction_flc |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorder | lc_dw.fact_stockprice_grpo_grepo_transaction |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorder | lc_dw.fact_supplier_delivery_leadtime |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorder | lc_serving.serv_supplier_leadtime_baseline |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorderdetails | lc_poms_purchaseorder |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorderdetails | lc_poms_goodsreceiptpo |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorderdetails | lc_poms_goodsreceiptpodetails |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorderdetails | lc_dw.fact_purchase_order_transaction_flc |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorderdetails | lc_dw.fact_stockprice_grpo_grepo_transaction |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorderdetails | lc_dw.fact_supplier_delivery_leadtime |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_purchaseorderdetails | lc_serving.serv_supplier_leadtime_baseline |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_goodsreceiptpo | lc_poms_purchaseorder |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_goodsreceiptpo | lc_poms_purchaseorderdetails |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_goodsreceiptpo | lc_poms_goodsreceiptpodetails |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_goodsreceiptpo | lc_dw.fact_purchase_order_transaction_flc |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_goodsreceiptpo | lc_dw.fact_stockprice_grpo_grepo_transaction |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_goodsreceiptpo | lc_dw.fact_supplier_delivery_leadtime |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_goodsreceiptpo | lc_serving.serv_supplier_leadtime_baseline |  |
| FP | GORIC-2641_DRD_341382952 | TABLE-DERIVED_FROM-TABLE | lc_poms_goodsreceiptpodetails | lc_poms_purchaseorder |  |
