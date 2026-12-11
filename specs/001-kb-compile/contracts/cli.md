# Contract: lệnh dòng lệnh

Chạy từ gốc vault bằng `python -I`. Mặc định **chỉ in kế hoạch**; `--apply` mới ghi. `--json` cho máy đọc.
Mã thoát: `0` đạt / không có gì để làm; `1` có vi phạm mới hoặc check không đạt; `2` lỗi dùng lệnh.

## `tools/kb_compile.py` (tầng 1)

| Lệnh | Làm gì | Ghi khi `--apply` |
| --- | --- | --- |
| `pending` | liệt kê bronze chờ compile (mới / đổi sha1 / rỗng) và nhóm phiên bản | — |
| `silver [<bronze>…] [--topic T]` | sinh silver khung cho bronze mới (cần `--topic`, do phiên Claude chọn trước; thiếu thì chỉ in kế hoạch); refresh bronze đổi bằng `merge` giữ mô tả/ô gold của section không đổi; từ chối bronze rỗng | `silver/<topic>/<doc_id>.md`, `silver/_state/<doc_id>.json` |
| `supersede` | chuyển bản cũ của nhóm mà bản mới nhất đã có silver; cập nhật khối `superseded:` | `bronze/_superseded/…` (chỉ di chuyển), silver |
| `state --init` | sinh StateFile cho silver chưa có, coi bronze hiện tại là mốc | `silver/_state/*.json` |
| `changed` | so StateFile với bronze hiện tại → bảng `doc_id · sid · bài nhà` cần sửa | — |
| `bookkeep` | điền ô gold trống (đúng một bài nhận), thêm dòng index thiếu | silver, `_index.md`, `_master-index.md` |

Tuỳ chọn chung: `--bronze <dir>` và `--out <dir>` thay thư mục `bronze/` và `silver/` (để chạy trên fixture hoặc thư
mục tạm); mặc định là thư mục của vault.

Ví dụ kết quả `pending`:

```text
NEW      bronze/Foo.md                         doc_id=foo
CHANGED  bronze/NSC-4653 ….md                  doc_id=NSC-4653  sha1 9a.. -> 4c..
EMPTY    bronze/Kỹ sư IT ngoài 40 ….md         (C4: bỏ qua, cần clip lại)
VERSIONS GORIC-3687  latest=… Workspace 3.md  older=3
```

## `tools/kb_audit.py` (tầng 2): thêm tuỳ chọn

| Tuỳ chọn | Ý nghĩa |
| --- | --- |
| `--baseline tools/kb_baseline.json` | vi phạm có khoá trong baseline thì không làm fail |
| `--update-baseline` | ghi baseline mới; **từ chối** nếu có khoá mới (chỉ được xoá) |
| `--init-baseline` | chỉ dùng một lần lúc lập; từ chối nếu file đã tồn tại |
| `--changed <file>…` | chỉ kiểm file cho trước (cho hook agent) |

Luật mới (mỗi thông báo: mã luật · file:dòng · cách sửa):

| Mã | Bắt gì | Ví dụ thông báo |
| --- | --- | --- |
| C4 | bronze chờ compile mà rỗng | `C4 bronze/X.md: file rỗng — clip lại hoặc tự xoá; compile bỏ qua` |
| C6 | khoảng dòng silver hở / thiếu đuôi | `C6 silver/…/NSC-4653.md: bronze L197 không thuộc section nào — chạy kb_compile silver NSC-4653` |
| C7 | `topic` ngoài `_topics.md`, `doc_type` ngoài danh sách | `C7 …: doc_type 'design' không có trong CLAUDE.md` |
| C8 | mô tả > 2 câu hoặc trùng nguyên heading | `C8 …#s5: mô tả 4 câu, tối đa 2` |
| C15 | link Markdown tương đối `](x.md…)` trong gold | `C15 gold/…:240: link tương đối ../data-model.md — đổi thành [[bài#heading]]` |
| C18 | bài gold không có `## Liên kết` (không tính `_index.md`, `_master-index.md`) | `C18 gold/databricks-docs/x.md: thiếu ## Liên kết` |

Các check cũ giữ nguyên tên và cách đếm.

## `tools/verify_gold.py` (tầng 3)

| Tuỳ chọn | Ý nghĩa |
| --- | --- |
| (không) | kiểm mọi bài gold có `sources`; ghi `reports/verify-gold-<YYYY-MM-DD>.md` |
| `--article topic/slug` | chỉ một bài |
| `--topic <topic>` | chỉ một topic |
| `--json` | in JSON thay vì ghi báo cáo |

Không bao giờ ghi vào `silver/`, `gold/`, `bronze/`. Định dạng báo cáo: [files.md](files.md).
