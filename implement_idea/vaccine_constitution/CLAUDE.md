# vaccine_dataplatform

Pipeline dữ liệu vaccine / lab trên Databricks, deploy bằng Databricks Asset Bundle (`databricks.yml`).

## Đọc trước khi làm

1. **`.specify/memory/constitution.md`**: luật chung của repo (C1–C11). Constitution thắng spec, plan và code.
2. **Spec của việc đang làm**: `specs/NNN-<tên>/spec.md`. Chưa có spec thì hỏi trước khi code.
3. Dẫn chứng của từng luật: `docs/constitution-evidence.md`. Chỉ đọc khi cần biết vì sao có luật.

## Bản đồ repo

| Thư mục | Nội dung |
| --- | --- |
| `ingest/` | Nạp nguồn vào `vac_lnd` (landing); `ingest/streaming/` cho Kafka |
| `transform/silver/` | `vac_lnd` → `vac_stg` |
| `transform/gold/<domain>/` | Bảng `vac_dw` (dim, fact); chạy qua `transform/gold/load_table` |
| `transform/platinum/<domain>/` | Bảng `vac_serving` (agg, view, serv); chạy qua `transform/platinum/load_table` |
| `config/*_config_table_data.yaml` | Đăng ký bảng: khóa chính, `load_type`, domain |
| `schema_manager/` | DDL theo tầng |
| `resources/jobs/`, `resources/pipelines/` | Job và pipeline của bundle |
| `serving/` | Đẩy dữ liệu ra hệ thống ngoài (`data_base`, `elastic_search`, `redis`, `starrocks`, `kafka`) và tạo ảnh báo cáo (`report_image`) |
| `common/` | Hàm dùng chung dạng `%run` |

Lưu ý:
- Phần lớn notebook import từ `shared_udf`, package **không nằm trong repo này**. Bản trong `common/` có thể khác bản thật; đừng suy luận hành vi `shared_udf` chỉ từ `common/`.
- Catalog: `frt_<env>_dataplatform_catalog`, `env` lấy từ biến môi trường `MY_ENV` (bundle target `ci`, `uat`, `prod`).

## Quy trình

- Việc mới: spec → plan → tasks → code (skill `/speckit-specify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-implement`). Người duyệt spec và plan trước khi code.
- Gặp điểm thuộc mục "Chưa quy định" của constitution: ghi lựa chọn và lý do vào spec, không tự chọn.
- Spec cần làm khác constitution: ghi luật bị vượt, lý do, người duyệt.
- CI (`Jenkinsfile`) chỉ validate và deploy bundle, chưa có lint hay test. Kiểm tra trên dữ liệu thật phải tự chạy và nộp kết quả (số dòng, trùng khóa, so trước / sau).

## Không được làm

- Không ghi vào catalog prod; không deploy bundle target `uat` hoặc `prod`. Chỉ đọc prod khi được yêu cầu.
- Không chạy `config/insert_gold_config_table.py`, `config/insert_platinum_config_table.py`: script ghi đè toàn bộ `config_table`, trong khi YAML thiếu nhiều bảng đang chạy.
- Không full refresh pipeline có bảng `vac_lnd` khi chưa backup (Kafka chỉ giữ 7 ngày).
- Không commit, push, đổi nhánh khi chưa được yêu cầu.
- Không ghi mật khẩu, token vào code hay config; dùng secret scope.
