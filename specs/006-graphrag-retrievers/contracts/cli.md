# Contract: lệnh dòng lệnh và eval (spec 006)

Chạy từ gốc vault bằng `python -I`. Các tham số mới không ghi file nguồn. `--json` cho máy đọc.
Mã thoát: `0` đạt; `1` check không đạt; `2` lỗi dùng lệnh; `3` thiếu dữ liệu.

## `tools/kb_graph.py`

### `query`

| Tham số mới | Ý nghĩa |
| --- | --- |
| `--auto` | bật query processor (tự chọn `strategy`; mặc định tắt, dùng `global`) |
| `--organize` | bật organizer (mặc định tắt) |

`query` in thêm dòng `QueryPlan: scope=… strategy=… kind=… (nguồn: auto|caller)` khi `--json` hoặc
bảng kết quả.

### `eval`

| Tham số mới | Ý nghĩa |
| --- | --- |
| `--set serving\|fixture\|all` | chọn nguồn `based_on`; mặc định `all` |
| `--auto` | bật query processor khi đo (mặc định tắt, dùng `global`) |

`--set fixture` đọc `tools/test/fixtures/eval_query/*.md`; `--set all` gộp serving + fixture (trùng tên
trang thì serving thắng).

### `check-serving`

Giữ nguyên; dùng để kiểm C19 sau mọi thay đổi (mặc định `global`, `auto=False`).

## `tools/kb_mcp.py`

| Tool | Tham số mới | Mặc định |
| --- | --- | --- |
| `kb_retrieve` | `strategy: str`, `auto: bool`, `organize: bool` | `strategy` rỗng=`global`, `auto=False`, `organize=False` |
| `kb_graph_eval` | `set: "serving"\|"fixture"\|"all"` | `all` |

`kb_retrieve` trả thêm `plan` và `organized` trong JSON. `auto`/`organize` truyền thẳng vào `retrieve`.

## Kiểm tham số

- `auto`, `organize`, `set` là cờ/chuỗi hợp lệ; sai giá trị → `ValueError` rõ ràng, mã thoát 2.
- `set` chỉ nhận ba giá trị trên.
