# Constitution — vaccine_dataplatform (repo `poc`)

> **BẢN NHÁP, chưa được team duyệt.** Rút từ code ở commit `e75b6628` (2026-11-13, nhánh `features/DCR-743`).
> Dẫn chứng và số đo: [evidence.md](evidence.md). Luật của riêng một báo cáo không nằm ở đây (đưa vào spec).
>
> Nhãn: **[QUY ƯỚC]** = code đang làm theo phần lớn. **[MỤC TIÊU]** = rút từ lỗi lặp lại hoặc DRD, code chưa làm đều.
> Cột "Máy kiểm tra" là cách đề xuất; repo hiện chưa có lint hay test nào chạy trong CI.

| # | Luật | Nhãn | Máy kiểm tra (đề xuất) |
| --- | --- | --- | --- |
| C1 | Catalog và môi trường | QUY ƯỚC | Lint |
| C2 | Đăng ký bảng, chạy qua `load_table` | Chạy qua `load_table`: QUY ƯỚC. Có trong YAML: MỤC TIÊU | Test đối chiếu YAML với job |
| C3 | Phân tầng đọc | QUY ƯỚC | Lint |
| C4 | Cách ghi và cột kỹ thuật | QUY ƯỚC | Lint + test schema |
| C5 | Khoảng ngày `[fromDate, toDate)` | QUY ƯỚC | Lint + test biên |
| C6 | Landing từ Kafka không bị reset | QUY ƯỚC | Lint + quyền |
| C7 | Secret và danh tính chạy job | QUY ƯỚC | Quét secret + lint YAML |
| C8 | Giờ Việt Nam | MỤC TIÊU | Lint + test biên ngày |
| C9 | Khóa chính duy nhất trước khi ghi | MỤC TIÊU | Data test / assert |
| C10 | Chạy lại cho cùng kết quả | MỤC TIÊU | Test chạy hai lần |

## Luật đang là quy ước

**C1. Catalog và môi trường.** Mọi notebook SHALL lấy catalog bằng `setup_catalog()`. Notebook SHALL NOT ghi cứng catalog theo môi trường. Tham số theo môi trường (tên DB đích, config) SHALL đi qua widget hoặc biến bundle.

**C2. Đăng ký bảng.** WHERE một bảng gold hoặc serving chạy theo lô, bảng đó SHALL chạy qua `transform/<tầng>/load_table` và SHALL có trong `config/gold_config_table_data.yaml` hoặc `config/platinum_config_table_data.yaml`. IF notebook lỗi THEN `load_table` SHALL ghi log lỗi rồi ném lại lỗi.

**C3. Phân tầng.** Gold SHALL NOT đọc `vac_lnd`. Serving SHALL NOT đọc `vac_lnd` hoặc `vac_stg`.

**C4. Cách ghi.** WHEN ghi bảng Delta gold hoặc serving, dữ liệu SHALL có `primary_checksum`, `record_checksum`, `etl_date`, `etl_by`, và notebook SHALL ghi bằng hàm chung (`upsert`, `full_refresh`, `scd_type_*`). IF cần cách ghi khác THEN lý do SHALL được ghi trong DRD. DDL SHALL nằm trong `schema_manager/`.

**C5. Khoảng ngày.** WHERE bảng nạp incremental theo ngày, điều kiện lọc SHALL là `>= fromDate` và `< toDate`.

**C6. Landing.** Bảng `vac_lnd` nạp từ Kafka SHALL đặt `pipelines.reset.allowed = false`. WHEN thay pipeline sở hữu các bảng này, người thực hiện SHALL backup landing trước.

**C7. Secret và danh tính.** Mật khẩu, token SHALL lấy từ secret scope. Job SHALL chạy bằng service principal (`run_as`). Lịch chạy SHALL dùng `${var.is_paused}`.

## Luật mục tiêu

**C8. Giờ Việt Nam.** WHEN tính ngày nghiệp vụ, code SHALL dùng múi giờ Việt Nam tường minh, và SHALL NOT dùng `datetime.now()` không có múi giờ hoặc offset `+00:00`.

**C9. Khóa duy nhất.** IF dữ liệu sắp ghi có khóa chính trùng THEN notebook SHALL báo lỗi và không ghi. WHEN join với dim để lấy thuộc tính, khóa join phía dim SHALL là duy nhất.

**C10. Chạy lại.** WHEN chạy lại cùng khoảng ngày trên cùng dữ liệu nguồn, bảng đích SHALL có cùng kết quả nghiệp vụ (không tính `etl_date`, `etl_by`).

## Việc cần phán đoán

- Chọn `full_load` hay `incremental_load`. Repo dùng `full_load` như lần nạp đầu rồi tự chuyển sang incremental; bảng luôn ghi đè phải ghi rõ và không gọi `update_load_type`.
- Dedup phải ghi lý do: vì sao nguồn trùng và giữ bản nào.

## Câu hỏi mở, cần team chốt

1. Gold có được đọc `vac_serving` không? Hiện 11 file gold đang đọc.
2. Số tiền dùng `decimal` hay `double`? Cả hai kiểu đều đang được dùng.
3. `PRIMARY KEY`, `CLUSTER BY`, `COMMENT` có bắt buộc không? DDL dùng không đều; DRD GORIC-1240 ghi repo chưa dùng PK và CLUSTER BY trong khi DDL đã có một phần.
4. Xóa rồi ghi, hay thay nguyên khoảng trong một giao dịch? 26 notebook đang gọi `delete_data`.
5. Bỏ họ tên, SĐT, mã LCV của khách ở serving là luật chung hay chỉ của GORIC-1240?
6. Retry, timeout, email báo lỗi có bắt buộc cho mọi job không?
7. Agent được ghi schema nào, và ai duyệt lệnh ghi prod? Code không trả lời được câu này.
