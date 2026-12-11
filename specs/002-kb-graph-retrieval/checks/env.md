# Môi trường (T002, T003)

## Python hệ thống của WSL (T002, đo 2026-12-07)

| Mục | Kết quả |
| --- | --- |
| Python | 3.12.3 |
| Nền tảng | Linux 6.6.87.2 WSL2 x86_64, glibc 2.39 |
| SQLite | 3.45.1, FTS5 có |
| PEP 668 | `/usr/lib/python3.12/EXTERNALLY-MANAGED` có: `pip install` vào Python này cần `--break-system-packages`, nên **không cài vào đây** |
| `fastembed`, `numpy`, `onnxruntime`, `mcp` | không có |

## Môi trường chạy `kb_graph.py` (T003, 2026-12-08)

Người dùng duyệt cài `fastembed` ngày 2026-12-08. Cài qua **uv** (0.11.7, `~/.local/bin/uv`), cùng cách `kb-tools`
đang chạy. Không đụng Python hệ thống, không tạo venv riêng. Phiên bản ghim ở một chỗ:
`tools/requirements-kbgraph.txt` (`fastembed==0.9.1`).

```
uv run --no-project --with-requirements tools/requirements-kbgraph.txt python3 -I tools/kb_graph.py <lệnh>
```

| Mục | Kết quả |
| --- | --- |
| Python uv chọn | **3.14.4** (do uv quản lý, không phải 3.12 hệ thống) |
| SQLite trong Python đó | 3.50.4, FTS5 có |
| `fastembed` | 0.9.1 |
| Kéo theo | `onnxruntime` 1.32.0, `numpy` 2.5.5, `tokenizers` 0.23.3, `huggingface-hub` 1.33.0; 28 gói |
| Thời gian cài lần đầu | 30 s |
| Dung lượng | cache uv tăng từ 622 MB lên 818 MB (≈ 196 MB) |
| Mạng trong WSL | tải được từ PyPI |

## Kiểm sau khi cài

- `model --status` không gọi mạng (fastembed in "local_files_only=True") và trả mã 3 vì model chưa tải.
- **Lỗi thật tìm được:** khi model chưa tải, fastembed 0.9.1 ném `ValueError("Could not load model … from any source")`,
  bị `embed.get_embedder` báo nhầm là "fastembed không hỗ trợ model". Đã lưu thành test hồi quy
  `test_embed.test_not_downloaded_valueerror_is_reported_as_not_downloaded`, sửa bằng cách kiểm model có trong
  `TextEmbedding.list_supported_models()` trước khi nạp; mọi lỗi nạp sau đó báo "chưa tải, chạy model --download".
- Test MCP (`test_kb_mcp_graph.py`, 6 test) lần đầu chạy được khi có `mcp~=1.0`: 6/6 OK.

## Việc còn lại

- `mcp.json`: Kiro không cho agent ghi vào `~/.kiro/settings/`; người dùng tự thêm
  `--no-project --with-requirements /mnt/c/Users/DatLM11/Documents/research_space/tools/requirements-kbgraph.txt`
  vào `args` của `kb-tools` (và cấu hình Claude Code tương ứng).
- T018: tải model MiniLM (khoảng 0,22 GB theo danh sách fastembed) — chờ người dùng cho phép.
