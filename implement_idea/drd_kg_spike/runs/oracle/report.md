# Evaluation v2

Docs: GORIC-2641_DRD_341382952 · text match token-F1 >= 0.5

## strict

### Nodes

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE | 13 | 13 | 13 | 1.00 | 1.00 | 1.00 |
| COLUMN | 57 | 84 | 38 | 0.45 | 0.67 | 0.54 |
| FORMULA | 17 | 11 | 0 | 0.00 | 0.00 | 0.00 |
| BUSINESS | 64 | 53 | 2 | 0.04 | 0.03 | 0.03 |
| **all (micro)** | 151 | 161 | 53 | **0.33** | **0.35** | **0.34** |

- mean text similarity of matched BUSINESS: 1.00

### Edges

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE-HAS-COLUMN | 57 | 84 | 38 | 0.45 | 0.67 | 0.54 |
| TABLE-HAS-BUSINESS | 22 | 10 | 1 | 0.10 | 0.05 | 0.06 |
| COLUMN-HAS-BUSINESS | 42 | 43 | 1 | 0.02 | 0.02 | 0.02 |
| COLUMN-HAS-FORMULA | 21 | 11 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-JOIN-TABLE | 7 | 35 | 1 | 0.03 | 0.14 | 0.05 |
| TABLE-DERIVED_FROM-TABLE | 12 | 58 | 7 | 0.12 | 0.58 | 0.20 |
| **all (micro)** | 161 | 241 | 48 | **0.20** | **0.30** | **0.24** |

| doc | gold | pred | P | R | F1 |
|---|---|---|---|---|---|
| GORIC-2641_DRD_341382952 | 161 | 241 | 0.20 | 0.30 | 0.24 |

## lenient

### Nodes

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE | 13 | 13 | 13 | 1.00 | 1.00 | 1.00 |
| COLUMN | 57 | 84 | 38 | 0.45 | 0.67 | 0.54 |
| FORMULA | 17 | 11 | 0 | 0.00 | 0.00 | 0.00 |
| BUSINESS | 64 | 53 | 2 | 0.04 | 0.03 | 0.03 |
| **all (micro)** | 151 | 161 | 53 | **0.33** | **0.35** | **0.34** |

- mean text similarity of matched BUSINESS: 1.00

### Edges

| type | gold | pred | TP | P | R | F1 |
|---|---|---|---|---|---|---|
| TABLE-HAS-COLUMN | 57 | 84 | 38 | 0.45 | 0.67 | 0.54 |
| TABLE-HAS-BUSINESS | 22 | 10 | 1 | 0.10 | 0.05 | 0.06 |
| COLUMN-HAS-BUSINESS | 42 | 43 | 1 | 0.02 | 0.02 | 0.02 |
| COLUMN-HAS-FORMULA | 21 | 11 | 0 | 0.00 | 0.00 | 0.00 |
| TABLE-JOIN-TABLE | 7 | 35 | 1 | 0.03 | 0.14 | 0.05 |
| TABLE-DERIVED_FROM-TABLE | 12 | 58 | 7 | 0.12 | 0.58 | 0.20 |
| **all (micro)** | 161 | 241 | 48 | **0.20** | **0.30** | **0.24** |

| doc | gold | pred | P | R | F1 |
|---|---|---|---|---|---|
| GORIC-2641_DRD_341382952 | 161 | 241 | 0.20 | 0.30 | 0.24 |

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
| FN | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.LeadTimeSupplier | simulation, chưa trả POMS | 114 |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.dim_date.parent_code | Thông tin NCC |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.dim_date.parent_code | Thông tin SKU + ngành hàng |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.dim_date.parent_code | Thông tin kho tổng / điểm nhận hàng |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.dim_date.po_detail_id | Lịch ngày + cờ Chủ nhật (day_of_week_name) & nghỉ lễ (is_bo_holiday) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.dim_date.item_group_id | Danh sách NCC nội bộ loại trừ (type=24) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.dim_date.parent_code | Lịch sử giao hàng NCC theo PO/phiếu nhập |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.item_group_id | Mã PO |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.bill_to_shop_code | Dòng chi tiết PO (lần vận chuyển) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.item_group_id | PO gốc của PO logic |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.item_group_id | Mã NCC |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountIndustry | Mã NCC |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.item_group_id | Tên NCC |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountIndustry | Tên NCC |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.item_group_id | Kho tổng (kho đặt hàng) |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.item_group_id | Tên kho tổng |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountIndustry | Tên kho tổng |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_serving.serv_supplier_leadtime_baseline.PoCountIndustry | Mã SKU |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.item_group_id | Ngành hàng |  |
| FP | GORIC-2641_DRD_341382952 | COLUMN-HAS-BUSINESS | lc_dw.fact_supplier_delivery_leadtime.item_group_id | Mã chứng từ nhập |  |
