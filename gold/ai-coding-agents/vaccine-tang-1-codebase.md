---
topic: ai-coding-agents
sources: [vaccine-tang-1-codebase-draft#s1-s13]
updated: 2026-11-27
---

# Tầng 1 cho vaccine_dataplatform: đưa constitution vào code (draft)

Draft thiết kế tầng 1 (codebase) của tháp niềm tin cho repo vaccine_dataplatform (`poc`), viết sau constitution 1.1.0. Thiết kế đề xuất module `common/guardrails.py` với các hàm chung `save_table`, `get_window`, `filter_window`, `join_dim`, `read_layer`, `now_vn`, `table_path`: notebook gọi các hàm này là tự theo C1–C10, khỏi phải chép tay các đoạn kiểm tra. Draft còn gồm mẫu bundle / job / notebook, những luật tầng 1 không giải được (C2, C11, C3 trong SQL chuỗi), ràng buộc `shared_udf` nằm ngoài repo, lộ trình 6 bước và 4 câu hỏi cho người duyệt. Trạng thái: draft, chưa duyệt (2026-11-26).

## Mục tiêu và nguyên tắc   ^[vaccine-tang-1-codebase-draft#s1]

| Mục | Nội dung |
| --- | --- |
| Trạng thái | Draft, chưa duyệt |
| Đi kèm | `.specify/memory/constitution.md` 1.1.0 (C1–C11), `docs/constitution-evidence.md` |
| Ngày | 2026-11-26 |

**Mục tiêu tầng 1:** đường đúng là đường dễ nhất. Notebook gọi một hàm chung là tự theo luật; không phải nhớ luật, không phải chép lại đoạn kiểm tra. Tầng 2 (lint, CI) đến sau, để chặn ai đi đường vòng quanh các hàm này.

Nguyên tắc chọn việc:
- Chỉ làm luật mà một hàm / mẫu / cấu hình có thể làm thay người viết. Luật không làm được ở tầng 1 thì ghi rõ và đẩy sang tầng 2 hoặc 3.
- Không đổi hành vi code cũ khi chưa có người duyệt. Code mới dùng hàm mới; code cũ chuyển dần (luật MỤC TIÊU).
- Không động vào mục "Chưa quy định" của constitution: hàm chỉ đưa ra lựa chọn khi đã có quyết định.

## 1. Vì sao cần   ^[vaccine-tang-1-codebase-draft#s2]

`transform/gold/wms_audit/fact_wms_audit_log.py` (notebook mới nhất, viết theo constitution) phải tự chép tay:

| Đoạn tự viết | Luật | Rủi ro khi notebook khác chép lại |
| --- | --- | --- |
| Đọc widget `fromDate`/`toDate`, mặc định hôm qua → hôm nay giờ VN, báo lỗi khi thiếu một bên | C5, C8 | Đặt tên biến `to_date` che hàm Spark (lỗi thật ở lần chạy đầu); quên default; dùng `datetime.now()` |
| `filter(>= from) & (< to)` | C5 | 15 file đang dùng `<=` |
| `groupBy(pk).count() > 1` → raise | C9 | Chỉ 1 notebook transform có kiểm tra này |
| `withColumn("etl_date")`, `withColumn("etl_by")`, `add_checksums`, `upsert` | C4 | Quên `etl_by` / `etl_date` (9–14 notebook mỗi tầng) |
| `from_utc_timestamp(..., "Asia/Ho_Chi_Minh")` | C8 | `get_current_timestamp` mặc định `Asia/Bangkok`; có commit sửa `+00:00`, `datetime.now()` sai ngày |

Ngoài ra view của cùng feature phải tự thêm `W.warehouse_code <> ''` vì `lc_dw.dim_warehouse` có 15 mã rỗng làm nhân dòng (C10).

→ Năm đoạn này là ứng viên số một của tầng 1.

## 2. Module guardrails   ^[vaccine-tang-1-codebase-draft#s3]

Một module mới, các notebook dùng qua `%run` hoặc `from shared_udf import ...`. Tên gợi ý, chưa chốt.

| Hàm | Thay cho | Luật cưỡng chế |
| --- | --- | --- |
| `table_path(schema, table)` | `f"{setup_catalog()}.vac_dw.{t}"` tự ghép | C1 |
| `get_window(dbutils)` | đọc widget + default + validate | C5, C8 |
| `filter_window(df, column, window)` | `filter(>=) & (<)` tự viết | C5 |
| `now_vn()`, `today_vn()`, `VN_TZ` | `datetime.now()`, `get_current_timestamp()` mặc định Bangkok | C8 |
| `assert_unique(df, keys, name)` | `groupBy().count()` tự viết | C9, C10 |
| `join_dim(df, dim, keys, ...)` | `join` trực tiếp với dim | C10 |
| `read_layer(current_layer, schema, table)` | `spark.table(...)` đọc bất kỳ schema | C3 |
| `save_table(df, path, primary_key, mode)` | `withColumn(etl_*)` + `add_checksums` + `upsert`/`full_refresh` | C4, C9 |

### 2.1 save_table   ^[vaccine-tang-1-codebase-draft#s4]

```python
VN_TZ = "Asia/Ho_Chi_Minh"
WRITE_MODES = ("upsert", "full_refresh")   # scd_type_* thêm sau, cùng chữ ký

def save_table(df, path, primary_key, mode="upsert", etl_by=None):
    """Ghi bảng gold/serving theo C4 + C9. Mọi notebook bảng ghi qua hàm này."""
    if mode not in WRITE_MODES:
        raise ValueError(f"mode={mode} không thuộc {WRITE_MODES}. Cách ghi khác phải ghi lý do trong DRD (C4).")
    assert_unique(df, primary_key, path)                          # C9: trùng khóa thì không ghi
    df = (df.withColumn("etl_date", lit(now_vn()))
            .withColumn("etl_by", lit(etl_by or current_user())))
    df = add_checksums(df, primary_key)                           # primary_checksum, record_checksum
    if mode == "upsert":
        upsert(df, path, primary_key)
    else:
        full_refresh(df, path)
    return df.count()
```

Điểm thiết kế:
- Notebook không còn tự gọi `upsert` / `full_refresh` / `add_checksums`. Thiếu cột kỹ thuật không thể xảy ra nữa.
- Kiểm trùng khóa nằm trong đường ghi, không phải đoạn notebook "nhớ thì thêm" → C9 đi từ MỤC TIÊU lên QUY ƯỚC khi đủ notebook chuyển.
- Thông báo lỗi chỉ thẳng luật và cách sửa (bài học "lint rule có thông báo lỗi chỉ nguyên nhân gốc").
- **Không** tự chọn "xóa rồi ghi" hay `replaceWhere`: đó là "Chưa quy định" #4.

### 2.2 get_window và filter_window   ^[vaccine-tang-1-codebase-draft#s5]

```python
def get_window(dbutils, from_widget="fromDate", to_widget="toDate"):
    """Trả Window(start, end) nửa mở [start, end). Cả hai rỗng = hôm qua → hôm nay giờ VN."""
    start = dbutils.widgets.get(from_widget).strip()
    end = dbutils.widgets.get(to_widget).strip()
    if not start and not end:
        today = today_vn()
        return Window(today - timedelta(days=1), today)
    if not start or not end:
        raise ValueError("Cần nhập cả fromDate và toDate (yyyy-MM-dd), hoặc để trống cả hai (C5)")
    w = Window(date.fromisoformat(start), date.fromisoformat(end))
    if w.start >= w.end:
        raise ValueError(f"fromDate {w.start} phải nhỏ hơn toDate {w.end} (khoảng [from, to))")
    return w

def filter_window(df, column, window):
    return df.filter((col(column) >= lit(str(window.start))) & (col(column) < lit(str(window.end))))
```

- Notebook không có biến `from_date` / `to_date` nữa → hết loại lỗi che hàm `to_date` của Spark.
- Không có tham số "inclusive": muốn `<=` thì phải tự viết, và tầng 2 sẽ bắt.

### 2.3 join_dim   ^[vaccine-tang-1-codebase-draft#s6]

```python
def join_dim(df, dim, keys, how="left", drop_empty_keys=True, dim_name="dim"):
    """Join lấy thuộc tính dim; khóa phía dim phải duy nhất (C10)."""
    if drop_empty_keys:
        for k in keys:
            dim = dim.filter(col(k).isNotNull() & (trim(col(k)) != ""))
    assert_unique(dim, keys, dim_name)
    return df.join(dim, on=keys, how=how)
```

- Ca thật: 15 dòng `warehouse_code` rỗng ở `lc_dw.dim_warehouse` (UAT) làm nhân dòng view audit.
- `drop_empty_keys=True` là mặc định; muốn giữ khóa rỗng phải viết `False` rõ ràng (dễ thấy khi review).
- Chi phí: `assert_unique` trên dim chạy thêm một aggregation. Dim nhỏ nên chấp nhận được; dim lớn cần đo.

### 2.4 read_layer   ^[vaccine-tang-1-codebase-draft#s7]

```python
ALLOWED_READS = {
    "gold":    {"vac_stg", "vac_dw"},            # + "vac_serving"? → Chưa quy định #1
    "serving": {"vac_dw", "vac_serving"},
}

def read_layer(current_layer, schema, table):
    if schema.startswith("vac_") and schema not in ALLOWED_READS[current_layer]:
        raise ValueError(f"{current_layer} không được đọc {schema} (C3)")
    return spark.table(table_path(schema, table))
```

Chỉ chặn được notebook gọi qua hàm; SQL trong `spark.sql("... vac_lnd ...")` vẫn lọt → phần còn lại là việc của tầng 2 (quét chữ `vac_lnd` / `vac_stg` theo thư mục).

### 2.5 Thời gian và catalog   ^[vaccine-tang-1-codebase-draft#s8]

```python
def now_vn():   return datetime.now(ZoneInfo(VN_TZ)).replace(tzinfo=None)
def today_vn(): return datetime.now(ZoneInfo(VN_TZ)).date()

def table_path(schema, table):
    return f"{setup_catalog()}.{schema}.{table}"
```

- Đổi mặc định `get_current_timestamp(timezone_str="Asia/Bangkok")` sang `Asia/Ho_Chi_Minh`: cùng +07:00 nên không đổi kết quả, chỉ làm tường minh (PATCH, không đổi hành vi).

## 3. Bundle và cấu hình   ^[vaccine-tang-1-codebase-draft#s9]

| Việc | Luật | Thay đổi đề xuất |
| --- | --- | --- |
| `run_as` cấp target cho `uat` trong `databricks.yml` (ci, prod đã có) | C7 | 5 job không có `run_as` sẽ tự nhận từ target; không phải sửa từng job |
| Mẫu job yml (`resources/jobs/_template.yml`) có sẵn `run_as`, `${var.is_paused}`, `max_retries`, `timeout_seconds` | C7 (+ "Chưa quy định" #6) | Job mới copy từ mẫu; retry/timeout để trống chờ quyết định #6 |
| Mẫu pipeline Kafka có sẵn `pipelines.reset.allowed = false` | C6 | Như `kafka_to_stg` / `kafka_to_landing` hiện tại |
| `get_secret(key)` bọc `dbutils.secrets.get(scope, key)` với scope cố định theo env | C7 | Thay token ghi cứng (`dim_voucher_code_series_map.py:51`) |
| Mẫu notebook bảng (`transform/_templates/gold_table.py`) | C1–C5, C8, C9 | Khung có sẵn: `get_window` → `read_layer` → transform → `save_table`; speckit / agent bắt đầu từ mẫu |

## 4. Luật tầng 1 không giải được   ^[vaccine-tang-1-codebase-draft#s10]

| Luật | Vì sao | Đẩy sang |
| --- | --- | --- |
| C2 đăng ký bảng | Từ 1.1.0, nguồn sự thật là `config_table` trên Databricks, không phải YAML. Code trong repo không thấy được bảng này | Tầng 3: job kiểm mỗi task `load_table` có dòng trong `config_table` (xem draft tầng 2) |
| C11 chạy lại | Cần chạy thật hai lần và so kết quả | Tầng 3; tầng 1 chỉ giúp gián tiếp qua `save_table` |
| C3 trong SQL chuỗi | Hàm không thấy được SQL tự viết | Tầng 2 |

## 5. Ràng buộc shared_udf   ^[vaccine-tang-1-codebase-draft#s11]

- 108/112 gold, 129/129 platinum import từ `shared_udf`; bản trong `common/` có thể khác bản thật.
- Hai lựa chọn, **cần tech lead chọn**:
  - **A.** Đặt `guardrails` trong `shared_udf` (một nguồn, mọi repo dùng chung). Phải phát hành bản mới của package; không làm được trong repo này.
  - **B.** Đặt trong `common/guardrails.py` của repo này, `%run` vào notebook. Làm ngay được, nhưng thêm một bản copy nữa cạnh `shared_udf`.
- Gợi ý: làm **B** để thử trên feature `wms_audit`, đo, rồi chuyển sang **A**.
- Trước khi viết `save_table`, cần đọc bản thật của `upsert`, `add_checksums`, `load_table` trong `shared_udf` (evidence mục "Chỗ nghi là lỗi" #1, #6).

## 6. Lộ trình tầng 1   ^[vaccine-tang-1-codebase-draft#s12]

| Bước | Việc | Xong khi |
| --- | --- | --- |
| 1 | Chọn A/B; đọc `shared_udf` thật | Có quyết định ghi trong MR |
| 2 | Viết `guardrails` + unit test trong `unit_test/` (chạy local với Spark, không cần Databricks) | Test pass cho: trùng khóa raise, khóa rỗng bị loại, window sai raise, thiếu cột etl không thể xảy ra |
| 3 | Thử trên `fact_wms_audit_log`, `dim_wms_audit_action`, view audit | Chạy UAT cho cùng kết quả với bản hiện tại (20 check đối soát vẫn 0 fail) |
| 4 | Mẫu notebook + mẫu job; `run_as` cho target `uat` | Spec mới (speckit) bắt đầu từ mẫu |
| 5 | Sửa constitution (MINOR): mỗi luật thêm dòng **"Kiểm bởi: …"** | C4, C5, C8, C9, C10 ghi "`save_table` / `get_window` / `join_dim`" |
| 6 | Chuyển tiếp sang tầng 2: lint chặn gọi `upsert(`, `full_refresh(`, `datetime.now()`, `<= to` ngoài `guardrails` | Xem draft tầng 2 |

Số đo theo dõi (lặp lại cách đếm của evidence): số notebook bảng gọi `save_table`; số file còn `<=` trên cột ngày; số notebook có kiểm trùng khóa.

## 7. Câu hỏi cho người duyệt   ^[vaccine-tang-1-codebase-draft#s13]

1. Đặt `guardrails` ở `shared_udf` hay `common/` (mục 5)?
2. `save_table` có nên bắt buộc với cả notebook platinum `view_*` (không ghi Delta) không?
3. `join_dim` mặc định bỏ khóa rỗng — có bảng nào khóa rỗng là hợp lệ không?
4. `save_table` có nhận thêm bước `CREATE TABLE IF NOT EXISTS` không? Phụ thuộc "Chưa quy định" #8 (DDL đặt ở đâu).

## Liên kết
- [[#1. Vì sao cần]] **EXPLAINS** → [[#2. Module guardrails]] — 5 đoạn chép tay trong `fact_wms_audit_log` là lý do có module
- [[#2.1 save_table]] **DETAILS** → [[#2. Module guardrails]] — hàm ghi gold / serving (C4, C9)
- [[#2.2 get_window và filter_window]] **DETAILS** → [[#2. Module guardrails]] — khoảng ngày (C5, C8)
- [[#2.3 join_dim]] **DETAILS** → [[#2. Module guardrails]] — khóa dim (C10)
- [[#2.4 read_layer]] **DETAILS** → [[#2. Module guardrails]] — phân tầng đọc (C3)
- [[#2.5 Thời gian và catalog]] **DETAILS** → [[#2. Module guardrails]] — giờ VN, catalog (C1, C8)
- [[#2.1 save_table]] **USES** → [[#2.3 join_dim]] — cùng dùng `assert_unique`
- [[#2.4 read_layer]] **CONTRASTS_WITH** → [[#4. Luật tầng 1 không giải được]] — hàm không bắt được SQL chuỗi
- [[#5. Ràng buộc shared_udf]] **PREREQUISITE_OF** → [[#6. Lộ trình tầng 1]] — bước 1 là chọn nơi đặt module
- [[#6. Lộ trình tầng 1]] **SCHEDULES** → [[#2. Module guardrails]] — viết, thử trên `wms_audit`, rồi lan ra

## Key Takeaways
- Tầng 1 = đường đúng là đường dễ nhất: một hàm chung làm thay phần luật mà notebook đang phải tự nhớ.
- `save_table` gom kiểm trùng khóa, cột `etl_*`, checksum và hàm ghi vào một cửa, nên C9 có thể đi từ MỤC TIÊU lên QUY ƯỚC.
- `get_window` bỏ hẳn biến `to_date`, nên loại lỗi che hàm Spark biến mất; `join_dim` mặc định bỏ khóa rỗng (ca 15 mã kho rỗng).
- Luật nằm ngoài code (C2 `config_table`, C11 chạy lại) để cho tầng 3; SQL chuỗi để cho tầng 2.
- Ràng buộc lớn nhất: `shared_udf` không nằm trong repo; draft gợi ý thử trong `common/` trước.

## Liên quan
- [[vaccine-dataplatform-constitution]] — luật C1–C11 và số đo dẫn chứng mà tầng 1 đưa vào code
- [[vaccine-tang-2-lint-ci]] — tầng 2 chặn đi vòng quanh các hàm của tầng 1 (L05, L06 chờ `save_table`, `join_dim`)
- [[vaccine-tang-3-verification]] — tầng 3 nhận C2, C11 mà tầng 1 không giải được
- [[trusted-agent-environment]] — tháp niềm tin: tầng codebase (API design, kiến trúc, refactoring)
- [[sdd-wms-audit-implementation]] — các bug (`to_date`, mã kho rỗng) mà thiết kế muốn loại cả loại

## Nguồn
- [[vaccine-tang-1-codebase-draft]] (silver) — `poc/docs/tang-1-codebase.draft.md`
