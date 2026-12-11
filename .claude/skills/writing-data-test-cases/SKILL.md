---
name: writing-data-test-cases
description: Viết test case cho repo data-testing framework (C:\Users\DatLM11\Documents\testing_framwork\data-testing-datdev) — dựng lại logic transform của một bảng theo ticket/DRD, so df_end với bảng thật df_dest trên UAT theo primary key và logic columns, chốt PASS/FAIL và ghi test_results.md. Dùng khi người dùng nói tester, viết test case, kiểm thử bảng, test GORIC-xxxx / LCR25-xxxx, so sánh dữ liệu bảng dev với bảng đã build, hoặc nhắc tới GORIC-2279.
---

# Writing data test cases

Repo đích: `C:\Users\DatLM11\Documents\testing_framwork\data-testing-datdev`.
Mẫu chuẩn để copy: `notebooks/datlm11/GORIC-2279/` (3 bảng gold + 1 bảng serving).

Mỗi bảng là một folder 4 file: `PARAM.py`, `params_config.json`, `IMPORT_+_FUNCTIONS.py`, `transform.py`
(+ `test_results.md` sau khi chạy). `transform.py` **dựng lại logic** của bảng rồi so với bảng thật.
Đây là test so sánh, **không sửa dữ liệu đích**.

## Checklist

```
Test Progress:
- [ ] 1. Chốt input (ticket, layer, bảng, PK, cột logic, cửa sổ ngày, nguồn logic)
- [ ] 2. Tìm hoặc tạo folder đích
- [ ] 3. Lấy logic thật từ code hoặc DRD
- [ ] 4. Viết 4 file theo test-notebook-format.md
- [ ] 5. Chạy trên Databricks, đọc kết quả
- [ ] 6. Ghi test_results.md
- [ ] 7. Báo cáo PASS/FAIL và file đã tạo
```

## 1. Chốt input

| Cần | Ghi chú |
| --- | --- |
| ticket | `GORIC-2279`, `LCR25-1945`… = tên folder |
| layer | `gold_layer` / `serving_layer` / `silver_layer` |
| bảng | tên đầy đủ `<schema>.<table>`; catalog UAT thường là `frt_uat_dataplatform_catalog` |
| primary_keys | bắt buộc, **không tự đoán** — lấy từ config yaml repo dev hoặc DRD |
| logic_columns | cột nghiệp vụ cần so; bỏ metadata (`etl_*`, checksum, `current_flag`…) |
| cửa sổ | cột ngày + giá trị, ví dụ `effective_month = TRUNC(CURRENT_DATE,'MM')` |
| nguồn logic | notebook dev trong repo `poc`, hoặc DRD |

Thiếu PK hoặc cửa sổ ngày thì **hỏi user** trước khi viết.

## 2. Folder đích

`notebooks/datlm11/<TICKET>/<layer>/<schema.table>/`

Có sẵn thì sửa tại chỗ. Không tạo `_bk`, `_v2`, `New folder`.

## 3. Lấy logic thật

Thứ tự ưu tiên:

1. Notebook dev: `C:\Users\DatLM11\Documents\poc\transform\<gold|platinum|silver>\<domain>\<table>.py`.
2. DRD: `poc/docs/` hoặc gold của vault (`kb_retrieve`).
3. Hỏi user.

Chép đúng join, filter, công thức, tên cột. Chỗ nguồn không nói rõ thì ghi thành block `ASSUMPTIONS`
trong `transform.py` (mẫu GORIC-2279 có block này) — không lặng lẽ đoán.

## 4. Viết 4 file

Skeleton đầy đủ, gồm 6 cell test, ở [test-notebook-format.md](test-notebook-format.md).

- `params_config.json`: `primary_keys`, `logic_columns`, `match_cols` (= PK), `table_full_name`,
  `from_date`, `to_date`, `run_date`.
- `PARAM.py`: đọc JSON, `reload_params()` / `save_params()`, dựng `match_condition` (cột ngày so bằng
  `to_date`, cột khác `eqNullSafe`).
- `IMPORT_+_FUNCTIONS.py`: chỉ import và helper thật sự dùng.
- `transform.py`: `%run "./PARAM"` → `%run "./IMPORT_+_FUNCTIONS"` → load nguồn + `df_dest` → transform →
  `df_end` → rule check → 6 cell test → cell debug.

## Hard rules

- **Chỉ đọc bảng đích** (`SELECT`, temp view). Không ghi, không overwrite, không `MERGE`.
- Lọc **cả `df_end` và `df_dest`** về cùng cửa sổ trước khi so, nếu không count sẽ lệch vô nghĩa.
- Thứ tự so: row count → PK missing/extra → duplicate PK → logic trên dòng cùng PK → diff từng cột.
- Dùng `eqNullSafe`; cột số dùng `IGNORE_SMALL_DIFF` (abs < 1) để bỏ sai số float.
- `config_path` trong `PARAM.py` là đường dẫn **workspace**, phải khớp nơi upload.
- Không hardcode token/mật khẩu; quyền đọc catalog do cluster cấp.

## 5. Chạy

Upload giữ nguyên cấu trúc (file là Databricks notebook source):

```bash
databricks workspace import-dir "notebooks/datlm11/<TICKET>" \
  "/Workspace/Users/datlm11@fpt.com/data-testing-datlm11/notebooks/datlm11/<TICKET>" \
  --format SOURCE --language PYTHON --overwrite
```

Hoặc mở từng file trên workspace, chạy `transform.py` (Run all). Cần cluster đọc được catalog UAT.
Nếu không có quyền chạy, nói rõ là chưa chạy và bàn giao notebook.

## 6. test_results.md

Ghi tại `<TICKET>/<layer>/<table>/test_results.md`, theo mẫu ở
[test-notebook-format.md](test-notebook-format.md) → mục "test_results.md":
header (Ticket, Layer, Table, Run date, PK, row count) + bảng PASS/FAIL từng check + ghi chú dòng
NULL/lệch đáng kể.

## 7. Báo cáo

Nêu: số dòng hai bên, missing/extra PK, duplicate, cột FAIL kèm số dòng lệch, file đã tạo.
`git add` các file đã tạo nếu user muốn, nhưng **không `git commit`** — để user tự commit.

## Chỉ khi user yêu cầu quản lý test case trên Jira/GX

Repo có pipeline `core/utils/` và hướng dẫn gốc `.kiro/steering/skill_lc_write_test_cases.md`:
`register_table` → `gen_csv_tcs` → `add_cr_lable_csv` → `upload_testcases` → `gen_schema_yaml` →
`generate_test_script` → `gen_transformation_register` → `gen_transform_tests` → `finalize_testcases`.

Chỉ chạy `upload_testcases` / `transition_tickets` khi user xác nhận rõ ràng (chúng đụng Jira thật).
Đường notebook ở trên là mặc định; pipeline này là tuỳ chọn.
