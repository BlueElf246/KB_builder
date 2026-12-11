# Tầng 2 và test (T023, T024)

Chạy ngày 2026-12-08 00:20–00:23, Python 3.12.3 trong WSL, từ gốc vault.

## `python -I -m unittest discover -s tools/test -p "test_*.py"`

**259 test, OK, 6 bỏ qua**, 93,96 s. Gồm toàn bộ test cũ của spec 001 (không hồi quy) và test mới của spec 002.

| File test mới | Số test | Kết quả |
| --- | --- | --- |
| `test_textindex.py` | 11 | OK |
| `test_embed.py` | 12 | OK (dùng `fastembed` giả; `fastembed` thật chưa cài) |
| `test_store.py` | 22 | OK |
| `test_graph.py` | 24 | OK |
| `test_retrieve.py` | 46 | OK (dùng `FakeEmbedder`) |
| `test_kb_graph_cli.py` | 31 | OK |
| `test_eval.py` | 19 | OK |
| `test_kbgraph_static.py` (tầng 2) | 6 | OK |
| `test_kb_mcp_graph.py` | 6 | **bỏ qua**: Python của WSL không có thư viện `mcp`; chạy được trong môi trường `uv` của `kb-tools` |

Cảnh báo `ResourceWarning` duy nhất trong lần chạy đến từ `tools/compile_dbx_docs.py:81` (code có sẵn, không thuộc spec này).

## `python -I tools/kb_audit.py --baseline tools/kb_baseline.json`

**0 vi phạm mới**; 1 vi phạm có mã luật, nằm trong baseline (C4, bronze rỗng
`Kỹ sư IT ngoài 40 tuổi giảm lương để bám nghề.md`, có từ trước). Mã thoát 0.

`gold pages: 262` = 251 bài + 11 `_index.md`: fixture `tools/test/fixtures/kbgraph/` không bị `kb_audit` quét như gold.
