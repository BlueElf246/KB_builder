# Constitution — vaccine_dataplatform

| Mục | Nội dung |
| --- | --- |
| Phiên bản | 1.1.0 |
| Ngày phê duyệt | 2026-11-26 |
| Sửa lần cuối | 2026-11-26 (1.1.0: nới C2, C4) |
| Rút từ | commit `e75b6628` (2026-11-13) |
| Dẫn chứng | [docs/constitution-evidence.md](../../docs/constitution-evidence.md) |

Constitution là luật chung cho mọi spec, plan và thay đổi code trong repo này. Luật của riêng một báo cáo nằm trong spec của báo cáo đó.

Nhãn: **[QUY ƯỚC]** = code đang làm theo phần lớn; mọi thay đổi mới phải theo. **[MỤC TIÊU]** = code chưa làm đều; mọi thay đổi mới phải theo, code cũ sửa dần.

| # | Luật | Nhãn |
| --- | --- | --- |
| C1 | Catalog và môi trường | QUY ƯỚC |
| C2 | Đăng ký bảng, chạy qua `load_table` | QUY ƯỚC |
| C3 | Phân tầng đọc | QUY ƯỚC |
| C4 | Cách ghi và cột kỹ thuật | QUY ƯỚC |
| C5 | Khoảng ngày `[fromDate, toDate)` | QUY ƯỚC |
| C6 | Landing từ Kafka không bị reset | QUY ƯỚC |
| C7 | Secret và danh tính chạy job | QUY ƯỚC |
| C8 | Giờ Việt Nam | MỤC TIÊU |
| C9 | Khóa chính duy nhất trước khi ghi | MỤC TIÊU |
| C10 | Khóa join phía dim duy nhất | MỤC TIÊU |
| C11 | Chạy lại cho cùng kết quả | MỤC TIÊU |

## Luật quy ước

**C1. Catalog và môi trường.** Mọi notebook SHALL lấy catalog bằng `setup_catalog()`. Notebook SHALL NOT ghi cứng catalog theo môi trường. Tham số theo môi trường (tên DB đích, config) SHALL đi qua widget hoặc biến bundle.

**C2. Đăng ký bảng.** WHERE một bảng gold hoặc serving chạy theo lô, bảng đó SHALL chạy qua `transform/<tầng>/load_table` và SHALL có dòng config trong `config_table` mà `load_table` đọc. Không bắt buộc có trong `config/*_config_table_data.yaml`. IF notebook lỗi THEN `load_table` SHALL ghi log lỗi rồi ném lại lỗi.

**C3. Phân tầng.** Gold SHALL NOT đọc `vac_lnd`. Serving SHALL NOT đọc `vac_lnd` hoặc `vac_stg`.

**C4. Cách ghi.** WHEN ghi bảng Delta gold hoặc serving, dữ liệu SHALL có `primary_checksum`, `record_checksum`, `etl_date`, `etl_by`, và notebook SHALL ghi bằng hàm chung (`upsert`, `full_refresh`, `scd_type_*`). IF cần cách ghi khác THEN lý do SHALL được ghi trong DRD. Không bắt buộc DDL nằm trong `schema_manager/`.

**C5. Khoảng ngày.** WHERE bảng nạp incremental theo ngày, điều kiện lọc SHALL là `>= fromDate` và `< toDate`.

**C6. Landing.** Bảng `vac_lnd` nạp từ Kafka SHALL đặt `pipelines.reset.allowed = false`. WHEN thay pipeline sở hữu các bảng này, người thực hiện SHALL backup landing trước.

**C7. Secret và danh tính.** Mật khẩu, token SHALL lấy từ secret scope. Job SHALL chạy bằng service principal (`run_as`). Lịch chạy SHALL dùng `${var.is_paused}`.

## Luật mục tiêu

**C8. Giờ Việt Nam.** WHEN tính ngày nghiệp vụ, code SHALL dùng múi giờ Việt Nam tường minh, và SHALL NOT dùng `datetime.now()` không có múi giờ hoặc offset `+00:00`.

**C9. Khóa chính duy nhất.** IF dữ liệu sắp ghi có khóa chính trùng THEN notebook SHALL báo lỗi và không ghi.

**C10. Khóa join phía dim.** WHEN join với dim để lấy thuộc tính, khóa join phía dim SHALL là duy nhất.

**C11. Chạy lại.** WHEN chạy lại cùng khoảng ngày trên cùng dữ liệu nguồn, bảng đích SHALL có cùng kết quả nghiệp vụ (không tính `etl_date`, `etl_by`).

## Việc cần phán đoán

- Chọn `full_load` hay `incremental_load`. Repo dùng `full_load` như lần nạp đầu rồi tự chuyển sang incremental; bảng luôn ghi đè phải ghi rõ và không gọi `update_load_type`.
- Dedup phải ghi lý do: vì sao nguồn trùng và giữ bản nào.

## Chưa quy định

Các điểm dưới đây chưa thành luật. Gặp các điểm này thì ghi lựa chọn và lý do vào spec, không tự chọn.

1. Gold có được đọc `vac_serving` không.
2. Số tiền dùng `decimal` hay `double`.
3. `PRIMARY KEY`, `CLUSTER BY`, `COMMENT` trong DDL có bắt buộc không.
4. Xóa rồi ghi, hay thay nguyên khoảng trong một giao dịch.
5. Bỏ họ tên, SĐT, mã LCV của khách ở serving là luật chung hay chỉ của GORIC-1240.
6. Retry, timeout, email báo lỗi có bắt buộc cho mọi job không.
7. Agent được ghi schema nào, và ai duyệt lệnh ghi prod.
8. DDL đặt ở đâu: `schema_manager/`, hay notebook tự tạo bảng ở lần chạy đầu (như `stream_agg_vac_shop_daily`).

## Thứ tự ưu tiên

1. Constitution thắng spec, plan và code.
2. IF spec cần làm khác một luật THEN spec SHALL ghi rõ luật bị vượt, lý do, và người duyệt ngoại lệ. Ngoại lệ chỉ áp cho spec đó.
3. Ngoại lệ lặp lại ở nhiều spec là dấu hiệu nên sửa luật.

## Sửa constitution

- Mọi thay đổi đi qua merge request riêng, có tech lead duyệt.
- Thêm luật mới phải kèm dẫn chứng: lỗi đã xảy ra, DRD, hoặc số đo trên code; và ghi cách máy kiểm tra (lint, test, CI, quyền), hoặc ghi rõ là việc cần phán đoán.
- Tăng phiên bản theo mức thay đổi:
  - **MAJOR:** bỏ luật, hoặc đổi nghĩa luật làm code đang đúng thành sai.
  - **MINOR:** thêm luật, hoặc chuyển luật từ MỤC TIÊU sang QUY ƯỚC.
  - **PATCH:** sửa câu chữ, không đổi nghĩa.
- Cập nhật "Sửa lần cuối" và file dẫn chứng cùng lúc.

## Lịch sử thay đổi

| Phiên bản | Ngày | Nội dung |
| --- | --- | --- |
| 1.0.0 | 2026-11-26 | Bản đầu, rút từ commit `e75b6628` |
| 1.1.0 | 2026-11-26 | C2 bỏ yêu cầu có trong YAML `config/`, chỉ cần dòng trong `config_table`. C4 bỏ yêu cầu DDL trong `schema_manager/`. Thêm "Chưa quy định" #8. Theo yêu cầu datlm11; chờ tech lead duyệt qua MR |
